"""Record requested full-suite stability cycles with immutable release checks."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--first',type=int,default=1)
p.add_argument('--last',type=int,default=9)
a=p.parse_args()
out=ROOT/'evidence/final-integration/cycles'
out.mkdir(parents=True,exist_ok=True)
for cycle in range(a.first,a.last+1):
    stamp=datetime.now(timezone.utc).isoformat()
    start=time.perf_counter()
    commands=[
        [sys.executable,'-X','utf8','-m','src.deployment','--config','config.yaml','--verify'],
        [sys.executable,'-X','utf8','-m','pytest','-q','--tb=short',f'--junitxml={out}/cycle-{cycle:02}.xml'],
    ]
    records=[]
    for n,command in enumerate(commands):
        result=subprocess.run(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace')
        log=out/f'cycle-{cycle:02}-step-{n+1}.txt'
        log.write_text(result.stdout,encoding='utf-8')
        records.append({'command':command[3:],'exit_code':result.returncode,'output':str(log.relative_to(ROOT))})
        if result.returncode:
            break
    receipt={'cycle':cycle,'started_utc':stamp,'seconds':time.perf_counter()-start,
        'publication':json.loads((ROOT/'deployment/current.json').read_text())['bundle_id'],
        'scope':'Complete automated suite and deployment integrity; browser/source/hardening evidence is separately recorded.',
        'steps':records,'pass':all(r['exit_code']==0 for r in records)}
    (out/f'cycle-{cycle:02}.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
    print(json.dumps(receipt),flush=True)
    if not receipt['pass']:
        sys.exit(1)
