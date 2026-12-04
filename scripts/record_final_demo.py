"""Record the real final live app in Edge, including its actual address bar."""
import argparse
import json
from pathlib import Path
import subprocess
import ctypes
import time
import wave
ctypes.windll.user32.SetProcessDPIAware()

import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
LIVE='https://dso576-nurse-market-final.streamlit.app/'
OUT=ROOT/'evidence/final-integration/final-demo'
OUT.mkdir(parents=True,exist_ok=True)
NARRATION=[
('opening','A staffing agency has limited time for market research. This walkthrough uses Nurse Market Explorer to decide whether Napa County deserves a short compensation study before recruiting begins. The address bar shows the public application linked in the readme. These are historical staffing and labor-market data, so the decision is whether to investigate, not whether to open a branch.'),
('territory','Alex is already assigned to Napa. This is an assigned-territory check, rather than a claim that Napa is the highest-ranked county in California. First, clear the state selection and choose California. Keep the current-quarter contract rate minimum at zero and require at least five reporting homes in each quarter. These gates are assumptions for this research decision, not industry standards.'),
('selection_transition','Now I am opening Napa’s county evidence. While it loads, the question is whether this is enough evidence for a limited research step. We need to check the reporting base, compare the two quarters, and inspect who bought the hours before generalizing from the county result.'),
('napa','Select Napa on the map. The same county can also be opened from the scatterplot or ranked table. The right panel now names Napa, California, and county code zero six zero five five. The two quarters are the first quarters of twenty twenty-five and twenty twenty-six. Matching seasons helps the comparison, but we do not observe what happened between them.'),
('quarters','Napa has six reporting homes in each quarter, meeting the five-home gate. The earlier quarter has seventeen thousand one hundred seventy-five point four six contract hours and forty-three thousand five hundred forty-four resident-days, giving zero point three nine four four hours per resident-day. The later rate is about zero point five one two seven. Both rates are positive. All five hundred forty observed facility-days are valid in each quarter. That is observed-file coverage, not proof that every possible report is present.'),
('score','The score is thirty-seven point eight out of one hundred. It is the geometric mean of two percentile ranks: the lower quarterly contract rate, and workforce concentration across registered nurses, practical nurses, and nursing assistants. Each side has equal weight because the account manager needs to investigate both historical buying and recruitment context. The reference population is fixed before filters. A score is relative screening priority, not a return or a probability of success.'),
('labor','Napa uses labor area three four nine zero zero. The three occupations total two thousand three hundred fifty jobs across surveyed employers. Those jobs are already held, not a list of available applicants. The registered nurse median wage is unavailable, while practical nurse and nursing assistant medians are shown in dollars per hour. A missing wage does not become zero. This gap is why current compensation research is the proposed next step.'),
('buyers','Reporting homes and buying homes are different. Five homes bought positive contract hours in each quarter, and the buyer summary shows how much the largest buyer contributes. The facility table provides names and cities from each quarter. The Veterans Home of California at Yountville is the dominant buyer. Its identity matters: a state home may have procurement arrangements that an ordinary sales call cannot resolve. Historical purchases do not establish access to a current contract.'),
('shortlist','Add Napa to the research shortlist. The table preserves its county and shared labor-area identifiers, its score, and whether it still meets the filters. Download the shortlist CSV and the adjacent source and quality JSON. The handoff contains the observations and settings needed to question this screening decision. It does not contain verified contacts, present orders, candidate availability, agency costs, or margins.'),
('conclusion','The choice is to advance Napa to a bounded compensation and buyer-access study, rather than launch recruiting immediately. Alex should check current advertised pay, speak with recruiters about candidate availability, and verify the dominant buyer’s procurement route before committing more resources. The app makes that research choice easier to review by keeping the county rates, reporting base, labor limits, and named buying homes together. It supports the next investigation; it does not establish commercial feasibility.'),
]

def prepare():
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    (OUT/'tools.json').write_text(json.dumps({'ffmpeg':ffmpeg},indent=2),encoding='utf-8')
    for name,text in NARRATION:
        (OUT/f'{name}.txt').write_text(text,encoding='utf-8')
    ps=OUT/'synthesize.ps1'
    ps.write_text("Add-Type -AssemblyName System.Speech\n$speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer\n$speaker.Rate = 1\n"+
        '\n'.join("$speaker.SetOutputToWaveFile('"+str(OUT/f'{name}.wav').replace("'","''")+"')\n$speaker.Speak([System.IO.File]::ReadAllText('"+str(OUT/f'{name}.txt').replace("'","''")+"', [System.Text.Encoding]::UTF8))\n$speaker.SetOutputToNull()" for name,_ in NARRATION)+
        '\n$speaker.Dispose()\n',encoding='utf-8-sig')
    subprocess.run(['powershell','-NoProfile','-File',str(ps)],check=True)
    result=subprocess.run([ffmpeg,'-hide_banner','-h','demuxer=gdigrab'],capture_output=True,text=True)
    print(result.stdout+result.stderr,flush=True)
    print('Prepared narration and recorder.',flush=True)

def window_title():
    found=[]
    user=ctypes.windll.user32
    callback=ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_void_p,ctypes.c_void_p)
    def collect(hwnd,_):
        buf=ctypes.create_unicode_buffer(1024);user.GetWindowTextW(hwnd,buf,1024)
        if user.IsWindowVisible(hwnd) and 'Nurse Market Explorer' in buf.value and 'Edge' in buf.value:
            found.append((hwnd,buf.value))
        return True
    user.EnumWindows(callback(collect),0)
    assert found,'Cannot find the visible app browser window'
    return found[0]

def capture_region(hwnd):
    from ctypes import wintypes
    user=ctypes.windll.user32
    user.ShowWindow(hwnd,3)
    user.SetWindowPos(hwnd,-1,0,0,0,0,0x0001|0x0002)
    user.SetForegroundWindow(hwnd)
    time.sleep(2)
    rect=wintypes.RECT();user.GetWindowRect(hwnd,ctypes.byref(rect))
    x,y=max(0,rect.left),max(0,rect.top)
    w=(min(user.GetSystemMetrics(0),rect.right)-x)//2*2
    h=(min(user.GetSystemMetrics(1),rect.bottom)-y)//2*2
    return ['-offset_x',str(x),'-offset_y',str(y),'-video_size',f'{w}x{h}']

def probe():
    from playwright.sync_api import sync_playwright
    ffmpeg=json.loads((OUT/'tools.json').read_text())['ffmpeg']
    with sync_playwright() as pl:
        b=pl.chromium.launch(channel='msedge',headless=False,args=['--window-position=0,0','--window-size=1600,1080','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
        page=b.new_page(no_viewport=True)
        page.goto(LIVE,wait_until='domcontentloaded',timeout=120000)
        deadline=time.perf_counter()+90
        while not any('/~/+/' in f.url for f in page.frames):
            assert time.perf_counter()<deadline
            page.wait_for_timeout(100)
        ui=next(f for f in page.frames if '/~/+/' in f.url)
        ui.get_by_role('heading',name='Nurse Market Explorer',exact=True).wait_for(timeout=120000)
        page.wait_for_timeout(3000)
        hwnd,title=window_title()
        ctypes.windll.user32.SetForegroundWindow(hwnd)
        page.bring_to_front()
        region=capture_region(hwnd)
        result=subprocess.run([ffmpeg,'-y','-f','gdigrab','-framerate','5',*region,'-i','desktop','-frames:v','1',str(OUT/'real-browser-probe.png')],capture_output=True,text=True)
        print(result.stderr[-2500:],flush=True)
        assert result.returncode==0
        (OUT/'window-probe.json').write_text(json.dumps({'title':title,'url':page.url,'actual_viewport':page.viewport_size},indent=2),encoding='utf-8')
        b.close()

def record():
    from playwright.sync_api import sync_playwright
    from shapely.geometry import shape
    import pyarrow.parquet as pq
    ffmpeg=json.loads((OUT/'tools.json').read_text())['ffmpeg']
    current=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
    county=next(r for r in pq.read_table(ROOT/'deployment'/current/'counties.parquet').to_pylist() if r['county_fips']=='06055')
    location=shape(json.loads(county['geometry'])).representative_point()
    segments=[]
    with sync_playwright() as pl:
        b=pl.chromium.launch(channel='msedge',headless=False,args=['--window-position=0,0','--window-size=1600,1080','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
        context=b.new_context(no_viewport=True,accept_downloads=True)
        page=context.new_page()
        page.goto(LIVE,wait_until='domcontentloaded',timeout=120000)
        deadline=time.perf_counter()+120
        while not any('/~/+/' in f.url for f in page.frames):
            assert time.perf_counter()<deadline
            page.wait_for_timeout(100)
        ui=next(f for f in page.frames if '/~/+/' in f.url)
        ui.get_by_text('eligible 717',exact=False).first.wait_for(timeout=180000)
        ui.get_by_text('Shortlist (0)',exact=True).wait_for(timeout=120000)
        ui.wait_for_function("()=>{let e=document.querySelector('.js-plotly-plot');return !!e?._fullLayout?.map?._subplot?.map?.loaded();}",timeout=120000)
        assert ui.locator('.js-plotly-plot').first.evaluate("e=>!('area_name' in e.data[0].geojson.features[0].properties)"),'Wait for the optimized live UI before recording'
        page.wait_for_timeout(1500);page.bring_to_front()
        hwnd,title=window_title();ctypes.windll.user32.SetForegroundWindow(hwnd)
        log=(OUT/'capture-log.txt').open('w',encoding='utf-8')
        raw=OUT/'continuous-live-screen.mp4'
        page.bring_to_front();region=capture_region(hwnd)
        recorder=subprocess.Popen([ffmpeg,'-y','-f','gdigrab','-framerate','10','-draw_mouse','1',*region,'-i','desktop',
            '-c:v','libx264','-preset','veryfast','-crf','25','-pix_fmt','yuv420p','-an',str(raw)],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=log)
        started=time.perf_counter()
        def narrate(name,action=None):
            with wave.open(str(OUT/f'{name}.wav'),'rb') as f:duration=f.getnframes()/f.getframerate()
            offset=time.perf_counter()-started
            segments.append({'name':name,'start':offset,'duration':duration})
            print('Recording segment:',name,round(offset,1),flush=True)
            if action:action()
            remaining=duration-(time.perf_counter()-started-offset)
            if remaining>0:page.wait_for_timeout(remaining*1000)
        def scroll(locator,top=95):
            locator.evaluate('(e,y)=>{let m=document.querySelector("[data-testid=stMain]");m.scrollTop+=e.getBoundingClientRect().top-y;}',top)
            page.wait_for_timeout(700)
        def filters():
            control=ui.get_by_test_id('stMultiSelect')
            control.get_by_role('button',name='Clear all',exact=True).click()
            ui.get_by_text('eligible 0',exact=False).first.wait_for(timeout=120000)
            page.wait_for_timeout(1500)
            box=control.get_by_role('combobox');box.fill('CA')
            ui.get_by_role('option',name='CA',exact=True).click();box.press('Escape')
            page.wait_for_timeout(6000)
        def napa():
            chart=ui.get_by_test_id('stPlotlyChart').first
            chart.scroll_into_view_if_needed();page.wait_for_timeout(800)
            coords=chart.locator('.js-plotly-plot').evaluate('(e,c)=>{let p=e._fullLayout.map._subplot.map.project(c);return {x:p.x,y:p.y};}',[location.x,location.y])
            canvas=chart.locator('canvas.maplibregl-canvas');canvas.hover(position=coords);page.wait_for_timeout(700)
            canvas.click(position=coords,delay=150)
            ui.get_by_text('Napa, CA · 06055',exact=True).wait_for(timeout=120000)
            page.wait_for_timeout(1800);page.mouse.move(1080,200)
            scroll(ui.get_by_role('heading',name='County evidence',exact=True))
        def score():
            page.wait_for_timeout(2800)
            label=ui.get_by_text('Score formula and interpretation',exact=True)
            scroll(label);label.click();page.wait_for_timeout(1000)
        def buyers():
            page.wait_for_timeout(10500)
            panel=ui.get_by_test_id('stExpander').filter(has=ui.get_by_text('Facility evidence by quarter',exact=True))
            panel.locator('summary').click()
            frame=panel.get_by_test_id('stDataFrame')
            frame.scroll_into_view_if_needed();frame.hover()
            frame.get_by_role('button',name='Fullscreen',exact=True).click()
            page.wait_for_timeout(1500)
        def shortlist():
            page.wait_for_timeout(10000)
            for label,file in [('Export shortlist CSV','nurse-market-shortlist.csv'),('Export source and quality JSON','nurse-market-sources.json')]:
                with page.expect_download(timeout=120000) as d:ui.get_by_role('button',name=label,exact=True).click()
                d.value.save_as(OUT/file)
        try:
            narrate('opening')
            narrate('territory',filters)
            narrate('selection_transition',napa);narrate('napa')
            scroll(ui.get_by_text('CY2025Q1',exact=True).first);narrate('quarters')
            scroll(ui.get_by_text('Score 37.8 / 100',exact=False).first)
            narrate('score',score)
            scroll(ui.get_by_text('Labor area 34900: Napa, CA',exact=True));narrate('labor')
            scroll(ui.get_by_text('Buyer counts are homes',exact=False),450);narrate('buyers',buyers)
            page.keyboard.press('Escape');page.wait_for_timeout(700)
            ui.get_by_role('button',name='Add to shortlist',exact=True).click()
            ui.get_by_text('Shortlist (1)',exact=True).wait_for(timeout=120000)
            scroll(ui.get_by_role('heading',name='Shortlist (1)',exact=True));narrate('shortlist',shortlist)
            narrate('conclusion');page.wait_for_timeout(1000)
        finally:
            recorder.communicate(b'q',timeout=90);log.close()
            (OUT/'timeline.json').write_text(json.dumps({'url':page.url,'window_title':title,'publication':current,'segments':segments,'duration':time.perf_counter()-started},indent=2),encoding='utf-8')
            b.close()
        assert len(segments)==10 and recorder.returncode==0
    command=[ffmpeg,'-y','-i',str(raw)]
    for segment in segments:command+=['-i',str(OUT/(segment['name']+'.wav'))]
    filters=[]
    for i,segment in enumerate(segments,1):filters.append(f'[{i}:a]adelay={round(segment["start"]*1000)}:all=1[a{i}]')
    filters.append(''.join(f'[a{i}]' for i in range(1,len(segments)+1))+f'amix=inputs={len(segments)}:normalize=0,apad[voice]')
    command+=['-filter_complex',';'.join(filters),'-map','0:v','-map','[voice]','-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',str(ROOT/'demo.mp4')]
    subprocess.run(command,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    assert (ROOT/'demo.mp4').stat().st_size<100_000_000
    import csv
    with (OUT/'nurse-market-shortlist.csv').open(encoding='utf-8-sig',newline='') as stream:exported=list(csv.DictReader(stream))
    assert len(exported)==1 and exported[0]['county_fips']=='06055'
    expected=json.loads((ROOT/'deployment'/current/'metadata.json').read_text())
    actual=json.loads((OUT/'nurse-market-sources.json').read_text())['run']
    assert all(actual[k]==expected[k] for k in ('artifact_hash','geometry_hash','config_hash','source_manifest_hash','code_version','schema_version'))
    print('Completed final real-browser demo:',(ROOT/'demo.mp4').stat().st_size,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--probe',action='store_true');args=p.parse_args()
    if args.prepare:prepare()
    elif args.probe:probe()
    else:record()
