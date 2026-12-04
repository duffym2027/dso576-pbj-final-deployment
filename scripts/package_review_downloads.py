"""Create and verify a clearly labeled review archive, not a final submission."""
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
target=downloads/'DSO576_Final_Review_Package.zip'
subprocess.run(['git','archive','--format=zip','-o',str(target),'HEAD'],cwd=ROOT,check=True)
for source,dest in [('validation-preview.pdf','DSO576_Validation_Review_Draft.pdf'),
                    ('response-letter-preview.pdf','DSO576_Response_Letter_Review_Draft.pdf'),
                    ('SUBMISSION.md','DSO576_Review_Status.md')]:
    shutil.copyfile(ROOT/source,downloads/dest)
copy=Path(tempfile.mkdtemp(prefix='final-review-archive-',dir=ROOT.parent))
with ZipFile(target) as archive:
    names=archive.namelist()
    for name in names:
        assert (copy/name).resolve().is_relative_to(copy.resolve()),'Unsafe archive path'
        assert not name.startswith(('data/raw/','.venv/','evidence/final-integration/final-demo/'))
        assert not any(x in name for x in ('hosting-signin','inspect_hosting_session','manage_hosting_ui','secrets.toml'))
    for required in ('README.md','SUBMISSION.md','app.py','validation-preview.pdf','response-letter-preview.pdf','tests/fixtures/prepared-release.zip'):
        assert required in names,required
    archive.extractall(copy)
result=subprocess.run([sys.executable,'-X','utf8','-m','src.deployment','--config','config.yaml','--verify'],cwd=copy,capture_output=True,text=True,encoding='utf-8')
assert result.returncode==0,result.stdout+result.stderr
receipt={'archive':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
    'bytes':target.stat().st_size,'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip(),
    'files':len(names),'extracted_copy':str(copy),'archive_runtime_integrity':'PASS',
    'verification_output':result.stdout.strip(),'ready_to_submit':False,
    'remaining':'Existing public-host refresh, final-live captures/video, and final root report files.'}
(downloads/'DSO576_Review_Package_Check.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2),flush=True)
