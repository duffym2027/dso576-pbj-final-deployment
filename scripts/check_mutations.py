"""Prove calculation tests reject intentional errors in isolated source copies."""
from concurrent.futures import ThreadPoolExecutor,as_completed
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence/final-integration/mutations'
MUTATIONS=[
    ('count_observed_instead_of_valid_homes','metrics.py','reporting_homes=len(valid)','reporting_homes=len(rows)','tests/test_piece5.py::test_sums_coverage_missing_and_movers'),
    ('omit_resident_days','metrics.py','fsum(census) r','fsum(census)+1 r','tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division'),
    ('count_zero_hour_homes_as_buyers','views.py',"f['contract_hours']>0]","f['contract_hours']>=0]",'tests/test_screening_calculations.py::test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours'),
    ('divide_buyer_share_by_home_count','views.py','100*largest/total_hours','100*largest/len(homes)','tests/test_screening_calculations.py::test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours'),
    ('omit_CNA_hours','metrics.py','fsum(rn_ctr)+fsum(lpn_ctr)+fsum(cna_ctr) h','fsum(rn_ctr)+fsum(lpn_ctr) h','tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division'),
    ('omit_LPN_hours','metrics.py','fsum(rn_ctr)+fsum(lpn_ctr)+fsum(cna_ctr) h','fsum(rn_ctr)+fsum(cna_ctr) h','tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division'),
    ('wrong_HPRD_denominator','metrics.py','hprd=h/r if r else None','hprd=h/(r+1) if r else None','tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division'),
    ('higher_instead_of_lower_quarter','metrics.py','return current-prior,min(prior,current)','return current-prior,max(prior,current)','tests/test_screening_calculations.py::test_persistent_demand_uses_lower_unequal_quarter'),
    ('omit_supply_component','scoring.py','row[target]=math.fsum(values) if all(v is not None for v in values) else None','row[target]=math.fsum(values[:2]) if all(v is not None for v in values) else None','tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores'),
    ('arithmetic_instead_of_geometric_score','scoring.py','return math.sqrt(demand_percentile*supply_percentile)','return (demand_percentile+supply_percentile)/2','tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores'),
    ('wrong_percentile_denominator','scoring.py','/(n-1) for v in values]','/n for v in values]','tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores'),
    ('reverse_ranked_order','scoring.py',"-(r['score'] if r['score'] is not None else -1)","(r['score'] if r['score'] is not None else -1)",'tests/test_screening_calculations.py::test_rank_order_uses_score_then_current_rate_then_fips'),
    ('replace_filtered_scores','views.py',"return ranked([r for r in records(screening) if r['county_fips'] in eligible_ids])", "return [dict(r,score=50.) for r in ranked([r for r in records(screening) if r['county_fips'] in eligible_ids])]",'tests/test_screening_calculations.py::test_displayed_scores_are_not_recomputed_for_filtered_subset'),
]


def check(entry):
    name,module,before,after,test=entry
    with tempfile.TemporaryDirectory(prefix='nme-mutation-') as temporary:
        work=Path(temporary)
        shutil.copytree(ROOT/'src',work/'src',ignore=shutil.ignore_patterns('__pycache__'))
        (work/'tests').mkdir()
        for filename in ('test_piece5.py','test_screening_calculations.py'):
            shutil.copyfile(ROOT/'tests'/filename,work/'tests'/filename)
        shutil.copyfile(ROOT/'pyproject.toml',work/'pyproject.toml')
        target=work/'src'/module
        source=target.read_text(encoding='utf-8')
        assert source.count(before)==1,(name,'Mutation target must match exactly once')
        target.write_text(source.replace(before,after),encoding='utf-8')
        result=subprocess.run([sys.executable,'-X','utf8','-m','pytest','-q',test,'--tb=short','-p','no:cacheprovider'],cwd=work,capture_output=True,text=True,encoding='utf-8')
        output=result.stdout+result.stderr
        detected=result.returncode==1 and 'FAILED' in output and not any(x in output for x in ('SyntaxError','ImportError','ModuleNotFoundError','ERROR collecting'))
        (OUT/(name+'.txt')).write_text(output,encoding='utf-8')
        return {'mutation':name,'test':test,'rejected_wrong_calculation':detected,'exit_code':result.returncode}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    results=[]
    with ThreadPoolExecutor(max_workers=2) as pool:
        for future in as_completed(pool.submit(check,x) for x in MUTATIONS):
            result=future.result();results.append(result);print(json.dumps(result),flush=True)
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    assert all(r['rejected_wrong_calculation'] for r in results)
    print(f'PASS: all {len(results)} deliberately wrong calculations were rejected; production source was never modified.')


if __name__=='__main__':main()
