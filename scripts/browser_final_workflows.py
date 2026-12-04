"""Exercise real browser controls and capture final case evidence; never inject state."""
import argparse
import csv
import io
import json
from pathlib import Path
import time

import pyarrow.parquet as pq
from shapely.geometry import shape
from playwright.sync_api import sync_playwright
from streamlit.proto.ForwardMsg_pb2 import ForwardMsg

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--url',default='http://127.0.0.1:8518')
p.add_argument('--output',default='evidence/final-integration/browser-local')
p.add_argument('--cases',action='store_true')
p.add_argument('--require-optimized',action='store_true')
a=p.parse_args()
out=ROOT/a.output;out.mkdir(parents=True,exist_ok=True)
release=ROOT/'deployment'/json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
counties={r['county_fips']:r for r in pq.read_table(release/'counties.parquet').to_pylist()}
rows={r['county_fips']:r for r in pq.read_table(release/'screening.parquet').to_pylist()}
times=[]

with sync_playwright() as pl:
    browser=pl.chromium.launch(channel='msedge',headless=True,args=['--enable-unsafe-swiftshader','--use-angle=swiftshader'])
    context=browser.new_context(viewport={'width':1600,'height':1200},accept_downloads=True)
    page=context.new_page();errors=[]
    ui=page.main_frame
    finished=[0]
    def received(payload):
        if isinstance(payload,bytes):
            message=ForwardMsg()
            try:message.ParseFromString(payload)
            except Exception:return
            if message.WhichOneof('type')=='script_finished' and message.script_finished in (0,3):
                finished[0]+=1
    page.on('websocket',lambda ws:ws.on('framereceived',received))
    page.on('pageerror',lambda e:errors.append(str(e)))
    def timed(name,fn):
        start=time.perf_counter();fn();times.append({'action':name,'seconds':round(time.perf_counter()-start,3)})
        print(name,times[-1]['seconds'],flush=True)
    def idle():
        page.wait_for_timeout(1300)
        ui.get_by_test_id('stStatusWidget').wait_for(state='hidden',timeout=120000)
        page.wait_for_timeout(400)
    def completed(before):
        deadline=time.perf_counter()+120
        while finished[0]<=before:
            assert time.perf_counter()<deadline,'No successful Streamlit completion after the action'
            page.wait_for_timeout(100)
        idle()
    def state(code):
        control=ui.get_by_test_id('stMultiSelect')
        before=finished[0]
        control.get_by_role('button',name='Clear all',exact=True).click()
        completed(before)
        box=control.get_by_role('combobox')
        box.fill(code)
        before=finished[0]
        ui.get_by_role('option',name=code,exact=True).click()
        box.press('Escape');completed(before)
        assert control.get_by_role('button',name='Remove '+code,exact=True).count()==1
    def number(label,value):
        field=ui.get_by_role('spinbutton',name=label,exact=True)
        if float(field.input_value())==float(value):return
        before=finished[0]
        field.fill(str(value));field.press('Enter');completed(before)
        assert float(field.input_value())==float(value)
    def reset():
        before=finished[0]
        ui.get_by_role('button',name='Reset filters',exact=True).click()
        completed(before)
        ui.get_by_text('eligible 717',exact=False).first.wait_for(timeout=120000)
    def select(fips):
        chart=ui.get_by_test_id('stPlotlyChart').first
        chart.scroll_into_view_if_needed();page.wait_for_timeout(600)
        ui.wait_for_function("()=>{let e=document.querySelector('.js-plotly-plot');return !!e?._fullLayout?.map?._subplot?.map?.loaded();}",timeout=120000)
        point=shape(json.loads(counties[fips]['geometry'])).representative_point()
        coords=chart.locator('.js-plotly-plot').evaluate('(e,c)=>{let p=e._fullLayout.map._subplot.map.project(c);return {x:p.x,y:p.y};}',[point.x,point.y])
        canvas=chart.locator('canvas.maplibregl-canvas')
        canvas.hover(position=coords);page.wait_for_timeout(800)
        canvas.click(position=coords,delay=120)
        ui.get_by_text(f"{counties[fips]['county_name']}, {counties[fips]['state']} · {fips}",exact=True).wait_for(timeout=120000)
        idle()
    def capture(name):
        heading=ui.get_by_role('heading',name='County opportunity screen',exact=True)
        heading.evaluate("e=>{let m=document.querySelector('[data-testid=stMain]');m.scrollTop+=e.getBoundingClientRect().top-90;}")
        page.wait_for_timeout(500)
        page.screenshot(path=str(out/f'{name}-screen.png'))
        # These are unaltered browser-region captures, not redrawn interface images.
        sidebar=ui.get_by_test_id('stSidebar').bounding_box()
        page.screenshot(path=str(out/f'{name}-controls.png'),clip={'x':0,'y':70,'width':sidebar['width'],'height':1000})
        box=ui.get_by_role('heading',name='County evidence',exact=True).bounding_box()
        page.screenshot(path=str(out/f'{name}-detail.png'),clip={'x':box['x']-8,'y':max(60,box['y']-8),'width':1600-box['x']-55,'height':min(1000,1190-max(60,box['y']-8))})
    opening_started=time.perf_counter()
    timed('navigation to DOM (not app ready)',lambda:page.goto(a.url,wait_until='domcontentloaded',timeout=120000))
    if 'streamlit.app' in a.url:
        deadline=time.perf_counter()+120
        while not any('/~/+/' in f.url for f in page.frames):
            assert time.perf_counter()<deadline,'Public app iframe did not attach'
            page.wait_for_timeout(100)
        ui=next(f for f in page.frames if '/~/+/' in f.url)
    ui.get_by_text('eligible 717',exact=False).first.wait_for(timeout=120000)
    ui.get_by_text('Shortlist (0)',exact=True).wait_for(timeout=120000);idle()
    optimized=ui.locator('.js-plotly-plot').first.evaluate("e=>!!e.data?.[0]?.geojson?.features?.[0] && !('area_name' in e.data[0].geojson.features[0].properties)")
    if a.require_optimized:assert optimized,'The host has not loaded the optimized UI yet'
    times.append({'action':'full opening app ready','seconds':round(time.perf_counter()-opening_started,3)})
    timed('map selects Lauderdale',lambda:select('28075'))
    add_started=time.perf_counter()
    ui.get_by_role('button',name='Add to shortlist',exact=True).click()
    ui.get_by_text('Shortlist (1)',exact=True).wait_for(timeout=120000);idle()
    times.append({'action':'shortlist add completed','seconds':round(time.perf_counter()-add_started,3)})
    with page.expect_download(timeout=120000) as download:
        ui.get_by_role('button',name='Export shortlist CSV',exact=True).click()
    csv_path=out/'nurse-market-shortlist.csv';download.value.save_as(csv_path)
    downloaded=list(csv.DictReader(io.StringIO(csv_path.read_text(encoding='utf-8-sig'))))
    assert downloaded[0]['county_fips']=='28075'
    assert abs(float(downloaded[0]['hprd_CY2026Q1'])-rows['28075']['hprd_CY2026Q1'])<1e-12
    with page.expect_download(timeout=120000) as download:
        ui.get_by_role('button',name='Export source and quality JSON',exact=True).click()
    download.value.save_as(out/'nurse-market-sources.json')
    exported_run=json.loads((out/'nurse-market-sources.json').read_text(encoding='utf-8'))['run']
    expected_run=json.loads((release/'metadata.json').read_text(encoding='utf-8'))
    for field in ('artifact_hash','geometry_hash','config_hash','source_manifest_hash','code_version','schema_version'):
        assert exported_run[field]==expected_run[field],f'Hosted release mismatch: {field}'
    timed('Vermont empty-result guidance',lambda:state('VT'))
    body=ui.locator('body').inner_text()
    assert '4' in body and 'reporting homes' in body and 'No eligible counties' in body
    assert 'outside current filters' in body.lower()
    page.screenshot(path=str(out/'vermont-empty.png'))
    timed('Vermont home gate 4',lambda:number('Minimum reporting homes',4))
    ui.get_by_text('eligible 4',exact=False).first.wait_for(timeout=120000)
    timed('reset restores defaults',reset)
    timed('small positive HPRD threshold',lambda:number('Minimum current-quarter contract HPRD (CY2026Q1)',.0001))
    assert ui.get_by_role('spinbutton',name='Minimum current-quarter contract HPRD (CY2026Q1)',exact=True).input_value()=='0.00010000'
    timed('reset after precise threshold',reset)
    # Select an actual ranked row through its visible grid, rather than setting business state.
    grid=ui.get_by_test_id('stDataFrame').first
    grid.scroll_into_view_if_needed();page.wait_for_timeout(700)
    box=grid.locator('canvas').first.bounding_box()
    page.mouse.move(box['x']+12,box['y']+55)
    page.wait_for_timeout(700)
    page.mouse.click(box['x']+12,box['y']+55,delay=150)
    ui.get_by_text('Olmsted, MN · 27109',exact=True).wait_for(timeout=120000);idle()
    times.append({'action':'ranked table selected Olmsted','pass':True})
    # Select Lauderdale from the scatterplot using its rendered axes to locate the pixel.
    scatter=ui.get_by_test_id('stPlotlyChart').nth(1)
    scatter.scroll_into_view_if_needed();page.wait_for_timeout(700)
    coords=scatter.locator('.js-plotly-plot').evaluate('''e=>{let i=e.data[0].customdata.findIndex(p=>p[0]==='28075');let l=e._fullLayout;return {x:l.xaxis._offset+l.xaxis.l2p(e.data[0].x[i]),y:l.yaxis._offset+l.yaxis.l2p(e.data[0].y[i])};}''')
    scatter.locator('.js-plotly-plot').click(position=coords,delay=100)
    ui.get_by_text('Lauderdale, MS · 28075',exact=True).wait_for(timeout=120000);idle()
    times.append({'action':'scatter selected Lauderdale','pass':True})
    if a.cases:
        scenarios=[('alex','CA',5,['06055']),('sophia','MN',5,['27109']),('sophia-lauderdale','MS',5,['28075']),
            ('jordan','MN',5,['27053','27123']),('priya','WV',1,['54059']),('maya','CA',5,['06037'])]
        for name,code,homes,fipses in scenarios:
            timed(name+' state filter',lambda code=code:state(code))
            number('Minimum current-quarter contract HPRD (CY2026Q1)',.55 if name=='sophia-lauderdale' else 0.)
            number('Minimum reporting homes',homes)
            for fips in fipses:
                timed(name+' county '+fips,lambda fips=fips:select(fips))
                capture(name+'-'+fips)
                ui.get_by_text('Buyer counts are homes',exact=False).scroll_into_view_if_needed()
                page.screenshot(path=str(out/f'{name}-{fips}-buyers.png'))
                expander=ui.get_by_text('Facility evidence by quarter',exact=True)
                expander.click();expander.scroll_into_view_if_needed();idle()
                page.screenshot(path=str(out/f'{name}-{fips}-facilities.png'))
    assert not errors,errors
    (out/'results.json').write_text(json.dumps({'url':page.url,'pass':True,'timings':times,'page_errors':errors,
        'downloaded_county':'28075','publication':release.name,'optimized_map_transport':optimized},indent=2),encoding='utf-8')
    browser.close()
    print('PASS: anonymous access, all three selection routes, filters, precise threshold, shortlist retention and both browser downloads.',flush=True)
