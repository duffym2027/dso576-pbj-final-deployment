"""Package the committed final submission and verify its extracted runtime."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
downloads=Path.home()/'Downloads'
target=downloads/'DSO576_Team_Final_Submission.zip'
assert subprocess.check_output(['git','diff','--name-only','HEAD','--','README.md','SUBMISSION.md','app.py','src','deployment','validation.pdf','response-letter.pdf','demo.mp4'],cwd=ROOT).strip()==b'', 'Commit final files before packaging'
subprocess.run(['git','archive','--format=zip','-o',str(target),'HEAD'],cwd=ROOT,check=True)
copy=Path(tempfile.mkdtemp(prefix='verified-final-submission-',dir=ROOT.parent))
with ZipFile(target) as archive:
    names=archive.namelist()
    assert not any('/' not in name and '-preview.' in name for name in names),'Obsolete preview document in submission root'
    assert 'BUILD-STATUS.md' not in names and 'jordan-final.pdf' not in names
    assert not any(name.startswith(('cases/','screenshots/','evidence/demo/','evidence/mvp/','evidence/browser-acceptance/')) for name in names),'Superseded MVP deliverables in final archive'
    for name in names:
        assert (copy/name).resolve().is_relative_to(copy.resolve()),'Unsafe archive path'
        assert not name.startswith(('data/raw/','.venv/','evidence/final-integration/final-demo/'))
        assert not any(x in name for x in ('hosting-signin','inspect_hosting_session','manage_hosting_ui','secrets.toml'))
    for required in ('README.md','validation.pdf','response-letter.pdf','demo.mp4','app.py','tests/fixtures/prepared-release.zip','evidence/final-integration/browser-live/results.json','evidence/final-integration/final-pdf-check.json'):
        assert required in names,required
    archive.extractall(copy)
publication=json.loads((copy/'deployment/current.json').read_text())['bundle_id']
live=json.loads((copy/'evidence/final-integration/browser-live/results.json').read_text())
assert live['pass'] and live['publication']==publication
assert 'dso576-nurse-market-final.streamlit.app' in live['url']
assert 0<(copy/'demo.mp4').stat().st_size<100_000_000
assert 'REVIEW DRAFT' not in (copy/'validation.md').read_text(encoding='utf-8')
result=subprocess.run([sys.executable,'-X','utf8','-m','src.deployment','--config','config.yaml','--verify'],cwd=copy,capture_output=True,text=True,encoding='utf-8')
assert result.returncode==0,result.stdout+result.stderr
for source,dest in [('validation.pdf','DSO576_Final_Validation.pdf'),('response-letter.pdf','DSO576_Final_Response_Letter.pdf'),('demo.mp4','DSO576_Final_Demo.mp4')]:
    shutil.copyfile(copy/source,downloads/dest)
receipt={'archive':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size,
    'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip(),'publication':publication,
    'files':len(names),'extracted_copy':str(copy),'archive_runtime_integrity':'PASS','verification_output':result.stdout.strip(),
    'live_url':live['url'],'ready_to_submit':True}
(downloads/'DSO576_Final_Submission_Check.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2),flush=True)
