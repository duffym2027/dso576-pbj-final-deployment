"""Full-data first-load and warm server-side timings; no preparation rebuilds."""
import argparse
from pathlib import Path
import platform
try:
    import resource
except ImportError:  # Windows still supports all timing measurements.
    resource=None
import statistics
import subprocess
import sys
import time

from streamlit.testing.v1 import AppTest

from src.config import load_config
from src.contracts import Action
from src.controls import defaults,resolve
from src.runtime import load_bundle
from src.views import detail_model
from src.sources import atomic_json


def summary(values):
    ordered=sorted(values)
    return dict(samples=len(values),median=statistics.median(values),p95=ordered[min(len(values)-1,int(.95*len(values)))],maximum=max(values))


def benchmark(config_path,runs=10):
    start=time.perf_counter()
    bundle=load_bundle(config_path)
    first_load=time.perf_counter()-start
    state=defaults(bundle.screening)
    timings=[]
    for i in range(runs):
        start=time.perf_counter()
        controls=resolve(bundle.screening,state,Action(kind='set_filters',demand_min=.01*(i%2)))
        selected=resolve(bundle.screening,controls.state,Action(kind='select',county_fips='27109'))
        assert detail_model(bundle.screening,bundle.facilities,selected.state.selected_county) is not None
        timings.append(time.perf_counter()-start)
    app_path=config_path.resolve().parent/'app.py'
    start=time.perf_counter()
    app=AppTest.from_file(str(app_path),default_timeout=30).run()
    assert not app.exception
    first_app=time.perf_counter()-start
    app.session_state['business']=resolve(bundle.screening,app.session_state['business'],Action(kind='select',county_fips='27109')).state
    app.run()
    warm=[]
    for i in range(runs):
        start=time.perf_counter()
        app.number_input[0].set_value(.01*(i%2)).run()
        assert not app.exception
        assert app.session_state['business'].selected_county=='27109'
        warm.append(time.perf_counter()-start)
    cpu=platform.processor()
    ram=None
    if sys.platform=='darwin':
        cpu=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip()
        ram=int(subprocess.check_output(['sysctl','-n','hw.memsize'],text=True))
    memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=='darwin' else 1024) if resource else None
    result=dict(method='perf_counter; actual full artifacts; pure filter/detail and Streamlit AppTest reruns; excludes browser paint/network',
        hardware=dict(os=platform.platform(),machine=platform.machine(),cpu=cpu,ram_bytes=ram,python=platform.python_version()),
        mode=bundle.metadata.mode,raw_pbj_rows=sum(q['raw_rows'] for q in bundle.quality['pbj']['quarters'].values()),
        valid_pbj_days=sum(q['valid_days'] for q in bundle.quality['pbj']['quarters'].values()),counties=len(bundle.screening),reference_n=bundle.metadata.reference_n,
        first_bundle_load_seconds=first_load,first_app_test_seconds=first_app,
        warm_filter_detail_seconds=summary(timings),warm_app_test_rerun_seconds=summary(warm),
        benchmark_process_peak_rss_bytes=memory,warm_under_two_seconds=max(warm)<2,
        cold_complete_preparation_memory='NOT MEASURED; expensive valid stages reused per user instruction. Piece 3 cold PBJ measurement is recorded in PIECE3.md.')
    cfg=load_config(config_path)
    path=cfg.resolve_path(cfg.storage.processed,config_path)/cfg.mode/'performance.json'
    atomic_json(path,result)
    import json
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,default=Path('config.yaml'))
    p.add_argument('--runs',type=int,default=10)
    args=p.parse_args()
    if args.runs<1:
        p.error('--runs must be positive')
    benchmark(args.config,args.runs)
