"""Run the README's complete setup/tests in a fresh archive extraction."""
import argparse
import json
from pathlib import Path
import platform
import re
import subprocess
import tempfile
import time
from zipfile import ZipFile

p=argparse.ArgumentParser()
p.add_argument('--archive',required=True);p.add_argument('--output',required=True)
p.add_argument('--label',required=True);p.add_argument('--uv',default='uv')
a=p.parse_args()
out=Path(a.output).resolve();out.mkdir(parents=True,exist_ok=True)
copy=Path(tempfile.mkdtemp(prefix='dso576-platform-'))
with ZipFile(a.archive) as archive:
    commit=archive.comment.decode()
    for name in archive.namelist():assert (copy/name).resolve().is_relative_to(copy)
    archive.extractall(copy)
started=time.perf_counter();steps=[]
for name,command in [('setup',[a.uv,'sync','--locked']),('tests',[a.uv,'run','python','-X','utf8','-m','pytest','-q'])]:
    log=out/f'cross-platform-{a.label}-{name}.txt'
    print(a.label,name,'started',flush=True)
    with log.open('w',encoding='utf-8') as stream:
        run=subprocess.run(command,cwd=copy,stdout=stream,stderr=subprocess.STDOUT,text=True)
    steps.append(dict(name=name,command=command,returncode=run.returncode,output=log.name))
    if run.returncode:break
output=(out/f'cross-platform-{a.label}-tests.txt')
text=output.read_text(encoding='utf-8') if output.exists() else ''
match=re.search(r'(\d+) passed in ([\d.]+)s',text)
result=dict(platform=platform.platform(),label=a.label,archive_commit=commit,extracted_copy=str(copy),
    pass_all=all(s['returncode']==0 for s in steps) and len(steps)==2 and bool(match),
    passed=int(match.group(1)) if match else 0,seconds=round(time.perf_counter()-started,2),steps=steps)
(out/f'cross-platform-{a.label}.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2),flush=True)
raise SystemExit(0 if result['pass_all'] else 1)
