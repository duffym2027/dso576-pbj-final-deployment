"""Verify a host rebuild marker changes no runtime versions or checked artifacts."""
import hashlib
import ast
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
audited='87e7d082a3f7cc0e94d1bba7d8b4ff0feee90a5dea17502eab1ec4a960e3cf5e'
current=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
assert current!=audited
before=subprocess.check_output(['git','show','f8c4d8c:requirements.txt'],cwd=ROOT).decode('utf-8')
after=(ROOT/'requirements.txt').read_text(encoding='utf-8')
def versions(text):return [x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith('#')]
assert versions(before)==versions(after),'Runtime versions or hashes changed'
old_app=subprocess.check_output(['git','show','f8c4d8c:app.py'],cwd=ROOT).decode('utf-8')
new_app=(ROOT/'app.py').read_text(encoding='utf-8')
assert ast.dump(ast.parse(old_app))==ast.dump(ast.parse(new_app)),'Application behavior changed'
original=ROOT/'deployment'/audited
target=ROOT/'deployment'/current
old=json.loads((original/'manifest.json').read_text())
new=json.loads((target/'manifest.json').read_text())
assert old['artifacts']==new['artifacts'],'Checked artifacts changed'
assert {k:v for k,v in old['code'].items() if k not in ('app.py','requirements.txt')}=={k:v for k,v in new['code'].items() if k not in ('app.py','requirements.txt')},'Other application code changed'
checked={}
for name,expected in old['artifacts'].items():
    left=hashlib.sha256((original/name).read_bytes()).hexdigest()
    right=hashlib.sha256((target/name).read_bytes()).hexdigest()
    assert left==right==expected,(name,'Artifact bytes differ')
    checked[name]=expected
result={'audited_publication':audited,'current_publication':current,'all_artifact_bytes_identical':True,
    'runtime_versions_unchanged':True,'application_ast_unchanged':True,'artifact_sha256':checked,
    'reason':'Comment-only application and requirements headers request a fresh build of the existing host. The application AST, all package pins/hashes, all other application modules, and all six checked artifact files are unchanged.'}
(ROOT/'evidence/final-integration/publication-equivalence.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2),flush=True)
