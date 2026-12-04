"""Package checked preparation artifacts so all tests also run from a Git archive.

No original source files are included. Runtime uses deployment/, while these exact
preparation outputs allow the existing stage/build tests to run without raw data.
"""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from src.artifacts import current,verify
from src.config import load_config
from src.runtime import load_prepared_bundle

ROOT=Path(__file__).resolve().parents[1]


def main():
    config_path=ROOT/'config.yaml'
    config=load_config(config_path)
    load_prepared_bundle(config_path)
    files=[ROOT/'data/source_manifest.json']
    for name in ('pbj','normalized','measures','screening'):
        run=current(config,config_path,name)
        manifest=verify(run)
        files.append(run/'run_manifest.json')
        files.extend(run/relative for relative in manifest['artifacts'])
        files.append(run.parent/'current.json')
    target=ROOT/'tests/fixtures/prepared-release.zip'
    target.parent.mkdir(exist_ok=True)
    with ZipFile(target,'w',ZIP_DEFLATED,compresslevel=6) as archive:
        for p in sorted(set(files)):
            archive.write(p,p.relative_to(ROOT).as_posix())
    checksum=hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix('.sha256').write_text(checksum+'\n',encoding='ascii')
    print(json.dumps({'file':str(target.relative_to(ROOT)),'bytes':target.stat().st_size,'files':len(set(files)),'sha256':checksum}),flush=True)


if __name__=='__main__':main()
