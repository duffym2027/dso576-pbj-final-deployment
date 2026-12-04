"""Michael's R2.1: preserve quarter-specific identity without changing staffing sums."""
from src.sources import SourceError

FIELDS=('facility_name','facility_city','identity_status')
MISSING='Unavailable in quarter source'


def attach_identities(facilities,identities):
    lookup={}
    for row in identities:
        key=(row['provider_id'],row['quarter'])
        if key in lookup:
            raise SourceError('Ambiguous provider-quarter identity join')
        lookup[key]={k:row[k] for k in FIELDS}
    return [dict(row,**lookup.get((row['provider_id'],row['quarter']),
                                  dict(facility_name=None,facility_city=None,identity_status=MISSING))) for row in facilities]


def identity_sql(columns):
    whitespace="' ' || chr(9) || chr(10) || chr(13) || chr(11) || chr(12) || chr(160)"
    name=f"nullif(trim(PROVNAME, {whitespace}),'')" if 'PROVNAME' in columns else 'NULL::VARCHAR'
    city=f"nullif(trim(CITY, {whitespace}),'')" if 'CITY' in columns else 'NULL::VARCHAR'
    return f'''WITH variants AS (
        SELECT DISTINCT PROVNUM provider_id, {name} facility_name, {city} facility_city
        FROM unique_raw WHERE length(PROVNUM)=6 AND trim(PROVNUM)=PROVNUM),
        grouped AS (SELECT provider_id,count(*) n,min(facility_name) name,min(facility_city) city FROM variants GROUP BY 1)
        SELECT provider_id,CASE WHEN n=1 THEN name END facility_name,
        CASE WHEN n=1 THEN city END facility_city,
        CASE WHEN n>1 THEN 'Conflicting identities in quarter source'
             WHEN name IS NOT NULL AND city IS NOT NULL THEN 'Reported in quarter source'
             WHEN name IS NOT NULL OR city IS NOT NULL THEN 'Incomplete identity in quarter source'
             ELSE '{MISSING}' END identity_status FROM grouped ORDER BY provider_id'''
