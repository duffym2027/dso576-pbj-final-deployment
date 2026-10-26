from pathlib import Path
import math
import pytest
import pyarrow.parquet as pq
from src.artifacts import current
from src.config import load_config
from src.contracts import Action,UIState
from src.controls import defaults,resolve


def row():
    r=dict(county_fips='01001',state='AL',hprd_CY2025Q1=.25,hprd_CY2026Q1=.35,reporting_homes_CY2025Q1=5,reporting_homes_CY2026Q1=5,geography_status='mapped',score=50.)
    for o in ('rn','lpn','cna'):
        r[o+'_employment']=10.
        r[o+'_jobs_per_1000']=1.
        r[o+'_median_hourly_wage']=None
    return r


def test_boundaries_missing_wage_and_supply():
    r=row();s=UIState(states=frozenset({'AL'}),demand_min=.35)
    assert resolve([r],s).eligible_ids=={'01001'}
    r['reporting_homes_CY2025Q1']=4
    assert not resolve([r],s).eligible_ids
    r['rn_employment']=None
    assert len(resolve([r],s).exclusion_reasons['01001'])==2


@pytest.mark.parametrize('patch',[{'demand_min':-1.},{'demand_min':math.inf},{'demand_min':math.nan},{'min_homes':0},{'min_homes':1.5}])
def test_invalid_inputs(patch):
    with pytest.raises(ValueError):
        UIState(states=frozenset({'AL'}),**patch)


def test_transitions_empty_reset_and_stale_selection():
    rows=[row()];s=defaults(rows,frozenset({'01001'}))
    s=resolve(rows,s,Action(kind='select',county_fips='01001')).state
    s=resolve(rows,s,Action(kind='select',county_fips='01999')).state
    assert s.selected_county=='01001'
    c=resolve(rows,s,Action(kind='set_filters',states=frozenset()))
    assert not c.eligible_ids and c.state.selected_county is None and c.state.shortlist=={'01001'}
    reset=resolve(rows,c.state,Action(kind='reset'))
    assert reset.state.states=={'AL'} and reset.state.shortlist=={'01001'} and reset.state.min_homes==5


def test_real_filtering_keeps_scores_fixed():
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
    t=pq.read_table(run/'screening.parquet');before=t.to_pylist()
    c=resolve(t,defaults(t))
    assert c.eligible_ids
    s=resolve(t,c.state,Action(kind='set_filters',states=frozenset({'AL'}),min_homes=1,demand_min=.5))
    assert all(r['state']=='AL' for r in before if r['county_fips'] in s.eligible_ids)
    assert t.to_pylist()==before
    assert defaults(t).shortlist==frozenset()  # new session is independent
