"""Piece 10: pure shortlist membership and lossless, provenance-rich exports."""
import csv
from datetime import timezone
import io
import json

import pyarrow as pa

from src.contracts import Action,UIState,EXPORT_SCHEMA,EXPORT_COLUMNS,ExportResult
from src.controls import records
from src.scoring import ranked
from src.provenance import public_source,public_quality
from src.contract_status import status_fields


def update_shortlist(state,action,eligible_ids):
    state=UIState.model_validate(state.model_dump())
    action=Action.model_validate(action.model_dump())
    selected=set(state.shortlist)
    if action.kind=='add' and action.county_fips in eligible_ids:
        selected.add(action.county_fips)
    elif action.kind=='remove':
        selected.discard(action.county_fips)
    elif action.kind=='clear':
        selected.clear()
    return UIState.model_validate(state.model_dump()|dict(shortlist=frozenset(selected)))


def export_shortlist(state,screening,controls,metadata,source_manifest,quality_report,exported_at_utc):
    if exported_at_utc.tzinfo is None:
        raise ValueError('Export time must be timezone-aware UTC')
    exported_at_utc=exported_at_utc.astimezone(timezone.utc)
    rows=ranked([r for r in records(screening) if r['county_fips'] in state.shortlist])
    if len(rows)!=len(state.shortlist):
        raise ValueError('A shortlisted county is absent from this artifact set; remove it before export.')
    settings=dict(active_states=sorted(state.states),demand_min=state.demand_min,min_homes=state.min_homes)
    output=[r|status_fields(r)|dict(current_filter_eligible=r['county_fips'] in controls.eligible_ids,
        exclusion_reasons=list(controls.exclusion_reasons[r['county_fips']]),**settings,mode=metadata.mode,
        source_manifest_hash=metadata.source_manifest_hash,exported_at_utc=exported_at_utc) for r in rows]
    table=pa.Table.from_pylist(output,schema=EXPORT_SCHEMA)
    if not output:
        return ExportResult(table,None,None)
    text=io.StringIO(newline='')
    writer=csv.DictWriter(text,fieldnames=EXPORT_COLUMNS,lineterminator='\n')
    writer.writeheader()
    for row in table.to_pylist():
        cells={}
        for key,value in row.items():
            if value is None:
                cells[key]=''
            elif isinstance(value,list):
                cells[key]=json.dumps(value,ensure_ascii=False,separators=(',',':'))
            elif hasattr(value,'isoformat'):
                cells[key]=value.isoformat()
            elif isinstance(value,bool):
                cells[key]='true' if value else 'false'
            else:
                cells[key]=value
        writer.writerow(cells)
    adjacent=dict(run=metadata.model_dump(mode='json'),source_manifest=public_source(source_manifest),quality_report=public_quality(quality_report),
        settings=settings,exported_at_utc=exported_at_utc.isoformat(),county_fips=[r['county_fips'] for r in rows],
        csv_columns=list(EXPORT_COLUMNS),csv_list_encoding='JSON array',identifier_import='Import county_fips/area_id as text; do not let spreadsheet software strip zeros.')
    return ExportResult(table,text.getvalue().encode('utf-8'),json.dumps(adjacent,sort_keys=True,ensure_ascii=False,indent=2).encode('utf-8'))
