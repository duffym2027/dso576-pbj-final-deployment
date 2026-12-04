# /// script
# requires-python = ">=3.12"
# dependencies = ["pymupdf>=1.24"]
# ///
"""Inspect the actual final ZIP and its embedded final PDFs, not working copies."""
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile
import pymupdf

downloads=Path.home()/'Downloads'
path=downloads/'DSO576_Team_Final_Submission.zip'
receipt=json.loads((downloads/'DSO576_Final_Submission_Check.json').read_text())
assert hashlib.sha256(path.read_bytes()).hexdigest()==receipt['sha256']
with ZipFile(path) as archive:
    assert archive.testzip() is None,'Corrupt ZIP member'
    names=archive.namelist()
    assert archive.comment.decode()==receipt['git_commit'],'ZIP commit does not match receipt'
    for required in ('README.md','validation.pdf','response-letter.pdf','demo.mp4','SUBMISSION-AUDIT.md','app.py','pyproject.toml','uv.lock'):
        assert required in names,required
    assert not any('-preview.' in name for name in names)
    assert not any(name.startswith(('cases/','screenshots/','evidence/demo/','evidence/mvp/')) for name in names)
    readme=archive.read('README.md').decode('utf-8')
    assert 'https://dso576-nurse-market-final.streamlit.app/' in readme
    for command in ('uv sync --locked','uv run streamlit run app.py','uv run python -X utf8 -m pytest -q'):
        assert command in readme,command
    reports={};texts={}
    for name in ('validation.pdf','response-letter.pdf'):
        pdf=pymupdf.open(stream=archive.read(name),filetype='pdf')
        text='\n'.join(page.get_text() for page in pdf)
        assert not re.search(r'REVIEW DRAFT|Recording pending|submission candidate',text,re.I),(name,'Stale draft content')
        texts[name]=text
        reports[name]={'pages':len(pdf),'preview_or_draft_banner':False}
    validation=texts['validation.pdf']
    for item in ('1. Design','2. Five realistic decision cases','3. Main results','4. Tests and hardening','Alex Rivera','Sophia Chen','Jordan Ellis','Priya Nair','Maya Patel','check_original_results.py','uv run python','Actual failed-test output','158 passed'):
        assert item in validation,('Validation missing required evidence',item)
    for item in ('R1.1','R1.2','R2.1','R2.2','R3.1','R4.1','R4.2','R4.3','R5.1','R5.2','R5.3','R6.1','R7.1','R8.1','R9.1','R10.1','R11.1',*[f'O{i}' for i in range(1,8)]):
        assert item in texts['response-letter.pdf'],('Missing response',item)
    credential=re.compile(rb'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----')
    for name in names:
        if Path(name).suffix in ('.py','.md','.json','.toml','.yaml','.yml','.txt','.ps1'):
            assert not credential.search(archive.read(name)),('Possible credential',name)
    video=json.loads(archive.read('evidence/final-integration/final-demo-check.json'))
    assert video['bytes']==archive.getinfo('demo.mp4').file_size and 240<=video['duration_seconds']<=420
    assert hashlib.sha256(archive.read('demo.mp4')).hexdigest()==video['sha256'],'ZIP does not contain the checked video'
    live=json.loads(archive.read('evidence/final-integration/browser-live/results.json'))
    assert live['pass'] and live['publication']==receipt['publication']
    for label in ('windows','linux'):
        platform_check=json.loads(archive.read(f'evidence/final-integration/cross-platform-{label}.json'))
        assert platform_check['pass_all'] and platform_check['passed']==158,('Platform check failed',label)
    fixture=archive.read('tests/fixtures/prepared-release.zip')
    fixture_digest=hashlib.sha256(fixture).hexdigest()
    assert fixture_digest==archive.read('tests/fixtures/prepared-release.sha256').decode().strip()
    assert fixture_digest==json.loads(archive.read('evidence/final-integration/fixture-portability-fix.json'))['sha256']
    dates=json.loads(archive.read('evidence/final-integration/original-download-dates.json'))['files']
    assert len(dates)==6 and all(row['downloaded_or_retained_at_utc'] and row['date_basis'] for row in dates)
    readiness=json.loads(archive.read('evidence/final-integration/review-readiness.json'))
    assert readiness['ready_to_submit'] and readiness['last_anonymous_live_check']['opening_eligible']==717
    assert readiness['last_anonymous_live_check']['url']==live['url']
    validation_md=archive.read('validation.md').decode('utf-8')
    for phrase in ('Olmsted is 0.601801','14,181.91','Known performance cost','Isolated final-live timing repeat','Downloaded / retained (UTC)'):
        assert phrase in validation_md,('Missing review fix',phrase)
    assert 'expose the three nonzero contract-hour categories' not in validation_md
result={'archive':str(path),'sha256':receipt['sha256'],'git_commit':receipt['git_commit'],
    'required_root_files':'PASS','zip_crc':'PASS','embedded_final_pdfs':reports,'obsolete_previews_and_MVP_deliverables':'EXCLUDED',
    'readme_commands_present':'PASS','all_feedback_numbers_in_response':'PASS','credential_pattern_check':'PASS',
    'live_acceptance_and_publication_match':'PASS','video_duration_seconds':video['duration_seconds'],
    'cross_platform_windows_linux':'158 passed on each','original_file_dates':'6 filesystem-backed dates',
    'case_quarter_reversals_and_timing_disclosure':'PASS','stale_readiness_replaced':'PASS',
    'rubric_criteria_indexed':12,'rubric_index':'SUBMISSION-AUDIT.md',
    'grade_note':'Structural/evidence audit only; presentation, usability and adoption judgments remain for the professor.'}
(downloads/'DSO576_Rubric_Audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
