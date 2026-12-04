"""Record original-file dates from retained filesystem evidence, without guesses."""
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
audit_path=ROOT/'evidence/final-integration/original-results-check.json'
audit=json.loads(audit_path.read_text())
records=[]
for original in audit['original_files']:
    name=original['file']
    path=(ROOT.parent/'pbj-r2-facility-identities/data/raw'/name if name.startswith('PBJ_') else ROOT/'data/raw'/name)
    stat=path.stat()
    with path.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
    assert stat.st_size==original['bytes'] and digest==original['sha256']
    created=datetime.fromtimestamp(stat.st_ctime,timezone.utc).isoformat()
    modified=datetime.fromtimestamp(stat.st_mtime,timezone.utc).isoformat()
    basis=('Retained original CSV filesystem creation time; local acquisition/copy date, not a claimed publisher release date.' if name.startswith('PBJ_') else 'Final-integration original-file filesystem creation time; retained download receipt and matching hash corroborate acquisition.')
    record=dict(file=name,downloaded_or_retained_at_utc=created,filesystem_created_at_utc=created,
        filesystem_modified_at_utc=modified,date_basis=basis,bytes=stat.st_size,sha256=digest)
    records.append(record)
    original.update(downloaded_or_retained_at_utc=created,date_basis=basis)
audit_path.write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
(ROOT/'evidence/final-integration/original-download-dates.json').write_text(json.dumps({'method':'Retained Windows filesystem creation times; full hashes rechecked against original-file ledger. Dates identify retained acquisition copies, not inferred source publication dates.','files':records},indent=2),encoding='utf-8')
print(json.dumps(records,indent=2))
