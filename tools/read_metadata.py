"""Read portable per-song metadata using only the Python standard library.

Examples from the repository root:
    python tools/read_metadata.py --id beijing:1
    python tools/read_metadata.py --id beijing:1 --view model

Python:
    from tools.read_metadata import iter_records, get_record
    record = get_record('.', 'beijing:1')
    for record in iter_records('.', volume='jiangsu1'):
        print(record['id'], record['fields']['meter']['value'])
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Iterator

VIEWS = ('curated', 'model')


def safe_path(root: str | Path, relative: str) -> Path:
    """Resolve a portable repository path and reject traversal/absolute paths."""
    if not isinstance(relative, str) or not relative or '\\' in relative:
        raise ValueError('Expected a nonempty relative path with forward slashes')
    posix, windows = PurePosixPath(relative), PureWindowsPath(relative)
    if (posix.is_absolute() or windows.drive or windows.is_absolute()
            or any(part in ('.', '..') for part in relative.split('/'))
            or any(ord(char) < 32 for char in relative)):
        raise ValueError('Unsafe repository path: ' + relative)
    base = Path(root).resolve()
    result = (base / posix).resolve()
    if result == base or base not in result.parents:
        raise ValueError('Repository path escapes its root: ' + relative)
    return result


def load_index(root: str | Path) -> dict:
    index = json.loads((Path(root) / 'metadata/index.json').read_text('utf-8'))
    if index.get('schema') != 'folkmeta-release-index/1':
        raise ValueError('Unsupported metadata index schema')
    if not isinstance(index.get('volumes'), dict):
        raise ValueError('Metadata index must map volume IDs to file entries')
    return index


def iter_records(root: str | Path, view: str = 'curated',
                 volume: str | None = None) -> Iterator[dict]:
    """Yield one record at a time, by volume ID; no optional packages required.

    Curated records include confirmed human corrections where available. Most
    fields remain machine candidates; consult each field's source/review status.
    Model records preserve independent predictions for evaluation.
    """
    if view not in VIEWS:
        raise ValueError('view must be curated or model')
    index = load_index(root)
    volumes = index['volumes']
    if volume is not None and volume not in volumes:
        raise KeyError('Unknown volume ID: ' + volume)
    selected = [volume] if volume is not None else sorted(volumes)
    for volume_id in selected:
        path = safe_path(root, volumes[volume_id]['files'][view]['path'])
        with path.open(encoding='utf-8') as stream:
            for line_number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                record = json.loads(line)
                if (record.get('schema') != 'folkmeta-release-song/1'
                        or record.get('volume_id') != volume_id):
                    raise ValueError(f'Invalid record identity/schema: {path}:{line_number}')
                yield record


def get_record(root: str | Path, record_id: str, view: str = 'curated') -> dict:
    """Find a stable string ID such as beijing:1; compound song IDs stay strings."""
    if not isinstance(record_id, str) or ':' not in record_id:
        raise ValueError('record_id must use the form volume:song_id')
    volume, song_id = record_id.split(':', 1)
    if not volume or not song_id:
        raise ValueError('record_id must use the form volume:song_id')
    found = None
    for record in iter_records(root, view=view, volume=volume):
        if record.get('id') == record_id:
            if found is not None:
                raise ValueError('Duplicate metadata record ID: ' + record_id)
            found = record
    if found is None:
        raise KeyError('No metadata record: ' + record_id)
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1],
                        help='Repository root (defaults to the parent of tools/)')
    parser.add_argument('--id', required=True, help='Stable volume:song_id identifier')
    parser.add_argument('--view', choices=VIEWS, default='curated')
    args = parser.parse_args()
    try:
        record = get_record(args.root, args.id, args.view)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f'{error}\n')
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
