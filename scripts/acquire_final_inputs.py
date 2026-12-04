"""Fetch only exact-period original publisher inputs, preserving every existing file."""
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw'


def fetch(name,url,expected):
    target=RAW/name
    if target.exists():
        digest=hashlib.sha256(target.read_bytes()).hexdigest()
        if digest!=expected:
            return {'file':name,'status':'existing hash mismatch; preserved','sha256':digest}
        return {'file':name,'status':'existing verified','sha256':digest}
    try:
        request=urllib.request.Request(url,headers={'User-Agent':'NurseMarketExplorer-DSO576/1.0 (academic data verification; contact michael.duffy.2027@marshall.usc.edu)'})
        with urllib.request.urlopen(request,timeout=90) as response:
            data=response.read()
        digest=hashlib.sha256(data).hexdigest()
        if digest!=expected:
            return {'file':name,'status':'publisher response hash differs; not substituted','bytes':len(data),'sha256':digest,'url':url}
        target.write_bytes(data)
        return {'file':name,'status':'downloaded verified original','bytes':len(data),'sha256':digest,'url':url}
    except Exception as e:
        return {'file':name,'url':url,'status':'failed','error':str(e)}


def main():
    RAW.mkdir(exist_ok=True)
    baseline=ROOT/'deployment/0900d1a2accd16690f8f1aaa4b259a907b9501eb36406a72ef657dad4e8b8cf2/source_manifest.json'
    sources=json.loads(baseline.read_text())['sources']
    jobs=[]
    for source in sources:
        if source['source_id'].startswith('pbj_'):
            continue
        jobs.append((source['filename'],source['url'],source['sha256']))
        if source['source_id']=='labor':
            jobs.append((source['filename'],'https://download.bls.gov/pub/special.requests/oes/oesm25ma.zip',source['sha256']))
        if source['source_id']=='county_area':
            jobs.append((source['filename'],'https://download.bls.gov/pub/special.requests/oes/area_definitions_m2025.xlsx',source['sha256']))
    results=[]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(fetch,*job) for job in jobs]):
            result=future.result()
            results.append(result)
            print(json.dumps(result),flush=True)
    (ROOT/'evidence/final-integration/original-input-acquisition.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
