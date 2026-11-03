"""Verify or extract downloaded province ZIPs, using only Python's standard library.

    python tools/manage_assets.py verify --archives ../downloads --province beijing
    python tools/manage_assets.py extract --archives ../downloads --province beijing --dest ../dataset

No network access. Existing identical files are skipped; changed files are never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import uuid
import zipfile
try:
    from .read_metadata import safe_path
    from .verify_release import validate_asset_path
except ImportError:
    from read_metadata import safe_path
    from verify_release import validate_asset_path


def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(4*1024*1024), b''): h.update(chunk)
    return h.hexdigest()


def process(root, archives, provinces=None, destination=None):
    root, archives=Path(root).resolve(),Path(archives).resolve()
    manifest=json.loads((root/'release-assets.json').read_text('utf-8'))
    packages={p['province_id']:p for p in manifest['packages']}
    chosen=list(provinces) if provinces else list(packages)
    if len(chosen)!=len(set(chosen)) or set(chosen)-set(packages):
        raise ValueError('Unknown or duplicate province; available: '+', '.join(packages))
    inventory=[json.loads(s) for s in (root/'metadata/assets.jsonl').read_text('utf-8').splitlines() if s]
    report=[]
    for province in chosen:
        package=packages[province]
        archive=safe_path(archives,package['filename'])
        if archive.stat().st_size!=package['bytes'] or digest(archive)!=package['sha256']:
            raise ValueError('Archive checksum/size mismatch: '+archive.name)
        expected={r['path']:r for r in inventory if r['path'].split('/')[1].split(' ')[0] in package['volumes']}
        if len(expected)!=package['archive_members']:
            raise ValueError('Package/inventory count mismatch')
        written=skipped=0
        with zipfile.ZipFile(archive) as z:
            names=z.namelist()
            if len(names)!=len(set(names)) or set(names)!=set(expected):
                raise ValueError('Unexpected or duplicate ZIP paths: '+archive.name)
            if destination is not None:
                # Refuse conflicting existing files before writing anything in this province.
                for name in names:
                    target=safe_path(destination,name)
                    if target.exists() and (not target.is_file() or digest(target)!=expected[name]['sha256']):
                        raise FileExistsError('Refusing to replace changed file: '+str(target))
            for name in names:
                validate_asset_path(name)
                value=z.read(name)  # Also verifies ZIP CRC.
                if len(value)!=expected[name]['bytes'] or hashlib.sha256(value).hexdigest()!=expected[name]['sha256']:
                    raise ValueError('ZIP member differs from asset inventory: '+name)
                if destination is not None:
                    target=safe_path(destination,name)
                    if target.exists():
                        skipped+=1
                        continue
                    target.parent.mkdir(parents=True,exist_ok=True)
                    temporary=target.with_name(target.name+'.'+uuid.uuid4().hex+'.extracting')
                    try:
                        with temporary.open('xb') as f: f.write(value)
                        if digest(temporary)!=expected[name]['sha256']:
                            raise OSError('Written file failed verification: '+name)
                        if target.exists(): raise FileExistsError('Target appeared during extraction: '+str(target))
                        temporary.rename(target)
                    finally:
                        if temporary.exists(): temporary.unlink()
                    written+=1
        report.append(dict(province=province,verified_members=len(expected),extracted_files=written,identical_files_skipped=skipped))
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('action',choices=['verify','extract'])
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--archives',type=Path,required=True,help='Directory containing downloaded ACFS-v261103-scores-*.zip')
    parser.add_argument('--province',nargs='+',help='Province IDs (default: all 11)')
    parser.add_argument('--dest',type=Path,help='Extraction root, containing lyrics-included/ afterwards')
    args=parser.parse_args()
    if args.action=='extract' and args.dest is None: parser.error('extract requires --dest')
    if args.action=='verify' and args.dest is not None: parser.error('--dest is only used with extract')
    try:
        result=process(args.root,args.archives,args.province,args.dest if args.action=='extract' else None)
    except (OSError,ValueError,KeyError,zipfile.BadZipFile) as error:
        parser.exit(2,str(error)+'\n')
    print(json.dumps({'passed':True,'packages':result},ensure_ascii=False,indent=2))


if __name__=='__main__': main()
