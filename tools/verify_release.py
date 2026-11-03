"""Verify release checksums, record identities, asset links and GT separation.

    python tools/verify_release.py
    python tools/verify_release.py --assets present --data-root ../my-dataset
    python tools/verify_release.py --assets all --data-root ../my-dataset

The CLI default checks the lightweight repository without requiring scores.
Use --assets present to verify every file in the downloaded province directories,
or --assets all to require the complete dataset. Integrity is not OCR accuracy.
This uses only Python's standard library and does not modify the repository.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import time

try:
    from .read_metadata import iter_records, load_index, safe_path
except ImportError:
    from read_metadata import iter_records, load_index, safe_path

FIELDS = ('locality', 'subtitle', 'tonic', 'meter', 'tempo_text', 'metronome',
          'category', 'ethnicity', 'cultural_region')
HEADER_FIELDS = FIELDS[:6]


def validate_asset_path(relative):
    """Check an inventory reference without touching an optional score filesystem."""
    if not isinstance(relative, str) or not relative or '\\' in relative:
        raise ValueError('Invalid asset path')
    posix, windows = PurePosixPath(relative), PureWindowsPath(relative)
    if (posix.is_absolute() or windows.drive or windows.is_absolute()
            or any(p in ('', '.', '..') for p in relative.split('/'))
            or any(ord(c) < 32 for c in relative)
            or not relative.startswith('lyrics-included/')):
        raise ValueError('Unsafe asset path: ' + relative)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def read_checksums(root: Path) -> dict[str, str]:
    entries = {}
    for number, line in enumerate((root / 'SHA256SUMS').read_text('utf-8').splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r'([0-9a-fA-F]{64})  (.+)', line)
        if not match:
            raise ValueError(f'Invalid SHA256SUMS entry on line {number}')
        digest, relative = match.groups()
        safe_path(root, relative)
        if relative in entries or relative == 'SHA256SUMS':
            raise ValueError('Duplicate or recursive checksum path: ' + relative)
        entries[relative] = digest.lower()
    if not entries:
        raise ValueError('SHA256SUMS is empty')
    return entries


def verify(root: str | Path, metadata_only: bool = False, *,
           assets_mode: str = 'all', data_root: str | Path | None = None) -> dict:
    root = Path(root).resolve()
    data_root = Path(data_root).resolve() if data_root is not None else root
    if assets_mode not in ('none', 'present', 'all'):
        raise ValueError('assets_mode must be none, present or all')
    started = time.monotonic()
    errors = []
    hashes, skipped = 0, 0
    volumes_report = {}
    asset_exists = {}
    checked_asset_paths = set()
    asset_owners = {}
    seen_global = {'model': set(), 'curated': set()}
    empty_global = {'model': set(), 'curated': set()}
    selected_dirs = set()
    physical_assets = 0

    def check(condition, message):
        if not condition:
            errors.append(message)

    try:
        checksums = read_checksums(root)
        for relative, expected in checksums.items():
            # Score hashes are anchored by the checksummed asset inventory and
            # checked below, possibly at a separate extraction root.
            if relative.startswith('lyrics-included/'):
                continue
            path = safe_path(root, relative)
            if not path.is_file():
                errors.append('Missing checksum file: ' + relative)
                continue
            check(file_sha256(path) == expected, 'Checksum mismatch: ' + relative)
            hashes += 1
        index = load_index(root)
        check('metadata/index.json' in checksums, 'Index has no release checksum')
        check(type(index.get('records')) is int, 'Index records must be an integer')
        check(type(index.get('nonempty_scores')) is int, 'Index nonempty_scores must be an integer')
        inventory_path = safe_path(root, index['assets_path'])
        inventory = {}
        for line in inventory_path.read_text('utf-8').splitlines():
            if not line.strip():
                continue
            asset = json.loads(line)
            relative = asset['path']
            validate_asset_path(relative)
            if relative in inventory or not relative.startswith('lyrics-included/'):
                raise ValueError('Duplicate or invalid asset inventory path: ' + relative)
            if not re.fullmatch('[0-9a-f]{64}', asset['sha256']) or type(asset['bytes']) is not int or asset['bytes'] < 0:
                raise ValueError('Invalid asset digest/size: ' + relative)
            if relative in checksums:
                check(checksums[relative] == asset['sha256'], 'Inventory/checksum disagreement: ' + relative)
            inventory[relative] = asset
        all_dirs = {p.split('/')[1] for p in inventory}
        if assets_mode == 'all':
            selected_dirs = all_dirs
        elif assets_mode == 'present':
            selected_dirs = {name for name in all_dirs if (data_root / 'lyrics-included' / name).exists()}
            check(bool(selected_dirs), 'No downloaded score directories found; use --assets none for metadata alone')
        for relative, asset in inventory.items():
            if relative.split('/')[1] not in selected_dirs:
                skipped += 1
                continue
            path = safe_path(data_root, relative)
            asset_exists[relative] = path.is_file()
            check(asset_exists[relative], 'Missing inventory asset: ' + relative)
            if asset_exists[relative]:
                physical_assets += 1
                check(path.stat().st_size == asset['bytes'], 'Inventory/asset size disagreement: ' + relative)
                if not metadata_only:
                    check(file_sha256(path) == asset['sha256'], 'Checksum mismatch: ' + relative)
                    hashes += 1
            if metadata_only:
                skipped += 1
        if assets_mode != 'none':
            disk_assets = {p.relative_to(data_root).as_posix() for p in (data_root / 'lyrics-included').rglob('*') if p.is_file()}
            expected_disk = {p for p in inventory if p.split('/')[1] in selected_dirs}
            check(disk_assets == expected_disk, 'Inventory differs from actual score asset file set in selected directories')
        catalogue = json.loads(safe_path(root, index['catalog_path']).read_text('utf-8'))
        nodes = {}
        for node in catalogue['nodes']:
            if node['id'] in nodes:
                raise ValueError('Duplicate catalogue node: ' + node['id'])
            nodes[node['id']] = node
        for node_id, node in nodes.items():
            check(node.get('parent_id') is None or node['parent_id'] in nodes,
                  'Missing catalogue parent node: ' + node_id)
            check(all(child in nodes for child in node.get('children', [])),
                  'Missing catalogue child node: ' + node_id)
        for descriptor in ('assets_path', 'catalog_path', 'schema_path', 'quality_path', 'provenance_path'):
            if descriptor in index:
                check(index[descriptor] in checksums, 'Index-linked artifact has no checksum: ' + index[descriptor])
        for volume, spec in index['volumes'].items():
            records_by_view = {}
            volume_summary = {}
            for view in ('model', 'curated'):
                entry = spec['files'][view]
                path = safe_path(root, entry['path'])
                check(checksums.get(entry['path']) == entry['sha256'],
                      f'Index/checksum disagreement: {volume}/{view}')
                check(path.stat().st_size == entry['bytes'],
                      f'Index/file byte-size disagreement: {volume}/{view}')
                rows = {}
                for record in iter_records(root, view=view, volume=volume):
                    rid = record.get('id')
                    try:
                        if not (isinstance(rid, str) and isinstance(record.get('song_id'), str)
                                and rid == volume + ':' + record['song_id']):
                            raise ValueError('record ID, volume ID and song ID disagree')
                        if rid in rows or rid in seen_global[view]:
                            raise ValueError('duplicate record ID')
                        if type(record.get('empty_score')) is not bool:
                            raise ValueError('empty_score is not a boolean')
                        if record.get('view') != view:
                            raise ValueError('record view disagrees with selected file')
                        for version_key in ('dataset_version', 'score_source_version'):
                            if record.get(version_key) != index.get(version_key):
                                raise ValueError('record/index version disagreement: ' + version_key)
                        if type(record.get('ocr_skipped')) is not bool or record['ocr_skipped'] != record['empty_score']:
                            raise ValueError('OCR skipped/empty-score status disagreement')
                        if view == 'model' and record.get('human_review') is not None:
                            raise ValueError('human annotation object leaked into model view')
                        fields = record['fields']
                        masks = record['human_supervision_mask']
                        labels = record['human_supervision_labels']
                        states = record['human_annotation_states']
                        if not all(set(FIELDS).issubset(obj) for obj in (fields, masks, labels)):
                            raise ValueError('missing metadata fields or human supervision entries')
                        for name in FIELDS:
                            field = fields[name]
                            value = field['value']
                            if value is not None and not isinstance(value, str):
                                raise ValueError(name + ': value must be null or string')
                            for text_key in ('source', 'review_status', 'presence'):
                                if not isinstance(field.get(text_key), str):
                                    raise ValueError(name + ': missing ' + text_key)
                            if type(field.get('human_label_available')) is not bool or type(masks[name]) is not bool:
                                raise ValueError(name + ': supervision indicator must be boolean')
                            if masks[name]:
                                if (not isinstance(labels[name], str) or not labels[name]
                                        or value != labels[name] or field['source'] != 'human_review'
                                        or field['review_status'] not in ('accepted', 'corrected')):
                                    raise ValueError(name + ': human label/value/status inconsistency')
                            elif labels[name] is not None:
                                raise ValueError(name + ': unmasked human label must be null')
                            if masks[name] != field['human_label_available']:
                                raise ValueError(name + ': field and supervision mask disagree')
                            state = states[name]
                            if state['value_supervision_mask'] != masks[name] or state['status'] != field['review_status']:
                                raise ValueError(name + ': annotation state and field status/mask disagree')
                            explicit_absence = field['review_status'] == 'absent' and field['source'] == 'human_review'
                            if type(state['source_absence_explicit']) is not bool or state['source_absence_explicit'] != explicit_absence:
                                raise ValueError(name + ': explicit absence state/field disagreement')
                            if field['review_status'] == 'absent' and field['source'] == 'human_review':
                                if value is not None or masks[name]:
                                    raise ValueError(name + ': explicit source absence was converted to a value')
                            if view == 'model' and (masks[name] or field['source'] == 'human_review'):
                                raise ValueError(name + ': human annotation leaked into model view')
                            if view == 'model' and (state['status'] != 'not_reviewed' or state['source_absence_explicit']):
                                raise ValueError(name + ': human review state leaked into model view')
                            if record['empty_score'] and view == 'model' and name in HEADER_FIELDS and value is not None:
                                raise ValueError(name + ': empty score has an automatic header prediction')
                        catalogue = record['catalogue']
                        if catalogue.get('record_id') != rid:
                            raise ValueError('catalogue identity mismatch')
                        node_id = catalogue['assignment_node_id']
                        if node_id not in nodes:
                            raise ValueError('catalogue assignment node does not exist')
                        if catalogue.get('raw_path') != nodes[node_id].get('raw_path'):
                            raise ValueError('catalogue assignment hierarchy differs from its source node')
                        for key in ('category_path_raw', 'category_path_display'):
                            if not isinstance(catalogue.get(key), list):
                                raise ValueError('missing full catalogue path: ' + key)
                        assets = record['assets']
                        for key, suffix in (('musicxml', '.musicxml'), ('midi', '.mid'), ('preview', '.png')):
                            relative = assets[key]
                            if key == 'midi' and relative is None and record['empty_score']:
                                continue
                            if not isinstance(relative, str) or not relative.startswith('lyrics-included/') or not relative.endswith(suffix):
                                raise ValueError('invalid asset link: ' + key)
                            if relative.split('/')[1] in selected_dirs and not asset_exists.get(relative):
                                raise ValueError('missing asset: ' + relative)
                            if relative not in inventory:
                                raise ValueError('asset link is absent from inventory: ' + relative)
                            if view == 'model':
                                if relative in asset_owners and asset_owners[relative] != rid:
                                    raise ValueError('asset belongs to multiple metadata records: ' + relative)
                                asset_owners[relative] = rid
                            checked_asset_paths.add(relative)
                        rows[rid] = record
                        seen_global[view].add(rid)
                        if record['empty_score']:
                            empty_global[view].add(rid)
                    except (KeyError, TypeError, ValueError) as exc:
                        errors.append(f'{volume}/{view}/{rid}: {exc}')
                records_by_view[view] = rows
                nonempty = sum(not row['empty_score'] for row in rows.values())
                check(len(rows) == spec['records'], f'Volume record-count mismatch: {volume}/{view}')
                check(nonempty == spec['nonempty_scores'], f'Volume nonempty-count mismatch: {volume}/{view}')
                volume_summary[view] = {'records': len(rows), 'nonempty_scores': nonempty}
            model, curated = records_by_view['model'], records_by_view['curated']
            check(set(model) == set(curated), 'Model/curated IDs differ: ' + volume)
            for rid in set(model) & set(curated):
                for key in ('volume_id', 'song_id', 'title', 'assets', 'empty_score', 'catalogue'):
                    check(model[rid].get(key) == curated[rid].get(key), f'Model/curated {key} differs: {rid}')
            volumes_report[volume] = volume_summary
        for view in ('model', 'curated'):
            check(len(seen_global[view]) == index['records'], 'Global record-count mismatch: ' + view)
            check(len(seen_global[view] - empty_global[view]) == index['nonempty_scores'],
                  'Global nonempty-count mismatch: ' + view)
            if 'empty_score_ids' in index:
                check(empty_global[view] == set(index['empty_score_ids']), 'Empty record IDs mismatch: ' + view)
        check(seen_global['model'] == seen_global['curated'], 'Global model/curated ID mismatch')
        check(empty_global['model'] == empty_global['curated'], 'Global empty-score identity mismatch')
        check(checked_asset_paths == set(inventory), 'Not all inventory assets are linked to records')
    except (OSError, ValueError, TypeError, KeyError) as exc:
        errors.append(f'{type(exc).__name__}: {exc}')
    return {
        'schema': 'folkmeta-release-verification/1',
        'checked_at': datetime.now(timezone.utc).isoformat(),
        'mode': assets_mode, 'score_hashes_skipped_by_request': metadata_only,
        'passed': not errors, 'errors': errors,
        'hashed_files': hashes, 'skipped_asset_hashes': skipped,
        'distinct_asset_paths_checked': len(checked_asset_paths),
        'physical_asset_files_checked': physical_assets,
        'score_directories_checked': sorted(selected_dirs),
        'records_by_view': {view: len(ids) for view, ids in seen_global.items()},
        'empty_record_ids': {view: sorted(ids) for view, ids in empty_global.items()},
        'by_volume': volumes_report,
        'elapsed_seconds': round(time.monotonic() - started, 3),
        'scope': 'Published-file integrity, metadata structure, identifiers, asset links and human/model separation; not OCR accuracy.'
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--assets', choices=('none', 'present', 'all'), default='none',
                        help='none: repository only (default); present: downloaded directories; all: complete dataset')
    parser.add_argument('--data-root', type=Path,
                        help='Extraction root containing lyrics-included/; defaults to --root')
    parser.add_argument('--metadata-only', action='store_true',
                        help='Legacy quick option: with --assets present/all, check score existence/size but skip score hashes')
    parser.add_argument('--report', type=Path,
                        help='Optional JSON report path outside the checked release')
    args = parser.parse_args()
    if args.report:
        resolved_root, report = args.root.resolve(), args.report.resolve()
        if report == resolved_root or resolved_root in report.parents:
            parser.error('--report must be outside the release to keep verification read-only')
    result = verify(args.root, args.metadata_only, assets_mode=args.assets, data_root=args.data_root)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text + '\n', encoding='utf-8')
    print(text)
    if not result['passed']:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
