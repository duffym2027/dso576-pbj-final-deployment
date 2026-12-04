"""Make the verified test snapshot portable; preserve all prepared table bytes."""
import hashlib
import json
from pathlib import Path,PurePosixPath
from zipfile import ZipFile,ZIP_DEFLATED

ROOT=Path(__file__).resolve().parents[1]
target=ROOT/'tests/fixtures/prepared-release.zip'
with ZipFile(target) as source:
    members={name:source.read(name) for name in source.namelist()}
original_tables={name:hashlib.sha256(data).hexdigest() for name,data in members.items() if name.endswith('.parquet')}
def encoded(value):return (json.dumps(value,indent=2,sort_keys=True)+'\n').encode()
updated={};changes=[]
for stage in ('pbj','normalized','measures','screening'):
    base=f'data/processed/full/{stage}/'
    pointer=base+'current.json'
    old_run=json.loads(members[pointer])['run']
    prefix=base+old_run+'/'
    manifest=json.loads(members[prefix+'run_manifest.json'])
    manifest['artifacts']={name.replace('\\','/'):digest for name,digest in manifest['artifacts'].items()}
    if 'details' in manifest:
        for dependency,digest in updated.items():
            if dependency in manifest['details']['inputs']:
                manifest['details']['inputs'][dependency]=digest
        run=hashlib.sha256(json.dumps(manifest['details'],sort_keys=True).encode()).hexdigest()
    else:run=old_run
    manifest['run_key']=run
    data=encoded(manifest)
    members[prefix+'run_manifest.json']=data
    if run!=old_run:
        for name in list(members):
            if name.startswith(prefix):members[base+run+'/'+name[len(prefix):]]=members.pop(name)
    members[pointer]=encoded({'run':run})
    updated[stage]=hashlib.sha256(data).hexdigest()
    changes.append({'stage':stage,'old_run':old_run,'run':run,'manifest_sha256':updated[stage]})
    for name,digest in manifest['artifacts'].items():
        assert '\\' not in name and not PurePosixPath(name).is_absolute() and '..' not in PurePosixPath(name).parts
        assert hashlib.sha256(members[base+run+'/'+name]).hexdigest()==digest
assert sorted(original_tables.values())==sorted(hashlib.sha256(data).hexdigest() for name,data in members.items() if name.endswith('.parquet'))
temporary=target.with_suffix('.portable.zip')
with ZipFile(temporary,'w',compression=ZIP_DEFLATED,compresslevel=6) as archive:
    for name,data in sorted(members.items()):archive.writestr(name,data)
temporary.replace(target)
sha=hashlib.sha256(target.read_bytes()).hexdigest()
target.with_suffix('.sha256').write_text(sha+'\n',encoding='ascii')
(ROOT/'evidence/final-integration/fixture-portability-fix.json').write_text(json.dumps({'sha256':sha,'prepared_table_bytes_unchanged':True,'stages':changes},indent=2),encoding='utf-8')
print('Portable snapshot verified; all prepared table bytes unchanged:',sha)
