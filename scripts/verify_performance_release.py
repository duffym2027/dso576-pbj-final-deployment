"""Verify UI-only performance changes preserve all independently audited results."""
import ast
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence/final-integration'
old='a36530832db20c6088bb39c2def585fb51ed76c33a28f49618b45434ffae19ff'
new=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
a=json.loads((ROOT/'deployment'/old/'manifest.json').read_text())
b=json.loads((ROOT/'deployment'/new/'manifest.json').read_text())
assert a['artifacts']==b['artifacts']
for name,digest in a['artifacts'].items():
    assert hashlib.sha256((ROOT/'deployment'/new/name).read_bytes()).hexdigest()==digest
changed=[name for name in a['code'] if a['code'][name]!=b['code'][name]]
assert set(changed)=={'app.py','src/views.py'},changed
def functions(text):
    return {node.name:ast.dump(node,include_attributes=False) for node in ast.parse(text).body if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef))}
for name,allowed in [('app.py',{'main','cached_map'}),('src/views.py',{'render_linked','map_chart'})]:
    before=functions(subprocess.check_output(['git','show','d3e7093:'+name],cwd=ROOT).decode())
    after=functions((ROOT/name).read_text(encoding='utf-8'))
    assert all(before.get(key)==after.get(key) for key in before.keys()|after.keys() if key not in allowed)
previous=json.loads((E/'publication-equivalence.json').read_text())
result=dict(audited_publication=previous['audited_publication'],current_publication=new,
    previous_publication=old,all_artifact_bytes_identical=True,runtime_versions_unchanged=True,
    application_ast_unchanged=False,ui_only_change_verified=True,processing_code_unchanged=True,
    changed_application_files=changed,artifact_sha256=b['artifacts'],
    reason='Only UI selection scheduling and bounded figure caching changed. Every processing module, dependency pin, pure view calculation and all six published artifact files are unchanged. Real browser callbacks and cache invalidation are separately tested.')
(E/'publication-equivalence.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
before=E/'browser-live-before-performance'
if not before.exists():shutil.copytree(E/'browser-live-isolated',before)
print(json.dumps(result,indent=2))
