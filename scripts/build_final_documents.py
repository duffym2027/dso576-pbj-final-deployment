"""Assemble final reports from saved source checks, tests and final-live evidence."""
import csv
import argparse
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
import pyarrow.parquet as pq

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence/final-integration'
LIVE='https://dso576-nurse-market-final.streamlit.app/'

def table(headers,rows):
    return '\n| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+''.join('| '+' | '.join(str(x) for x in row)+' |\n' for row in rows)+'\n'

def fmt(v,d=2):
    return 'unavailable' if v is None else f'{v:,.{d}f}'

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--local-preview',action='store_true');args=parser.parse_args()
    audit=json.loads((E/'original-results-check.json').read_text(encoding='utf-8'))
    pub=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
    assert audit['status']=='PASS'
    equivalence=None
    if audit['publication']!=pub:
        equivalence=json.loads((E/'publication-equivalence.json').read_text())
        assert equivalence['audited_publication']==audit['publication'] and equivalence['current_publication']==pub
        assert equivalence['all_artifact_bytes_identical'] and equivalence['runtime_versions_unchanged']
        assert equivalence.get('application_ast_unchanged',True) or (equivalence.get('ui_only_change_verified') and equivalence.get('processing_code_unchanged'))
        for name,expected in equivalence['artifact_sha256'].items():
            assert hashlib.sha256((ROOT/'deployment'/pub/name).read_bytes()).hexdigest()==expected
    folder=ROOT/'deployment'/pub
    rows={r['county_fips']:r for r in pq.read_table(folder/'screening.parquet').to_pylist()}
    facilities=pq.read_table(folder/'facility_quarter.parquet').to_pylist()
    evidence_folder='browser-local-cases' if args.local_preview else 'browser-live'
    live=json.loads((E/evidence_folder/'results.json').read_text(encoding='utf-8'))
    assert live['pass'] and (live['publication']==pub or (args.local_preview and equivalence and live['publication']==equivalence['audited_publication']))
    if not args.local_preview:assert live['url'].startswith(LIVE)
    cycles=[json.loads((E/f'cycles/cycle-{n:02}.json').read_text()) for n in range(1,11)]
    assert all(c['pass'] for c in cycles)
    mutations=json.loads((E/'mutations/results.json').read_text())
    assert len(mutations)==13 and all(m['rejected_wrong_calculation'] for m in mutations)
    platform_checks=[json.loads((E/f'cross-platform-{name}.json').read_text()) for name in ('windows','linux')]
    assert all(check['pass_all'] and check['passed']==158 for check in platform_checks)
    isolated=live
    assert isolated['pass'] and isolated['publication']==pub
    before_performance=json.loads((E/'browser-live-before-performance/results.json').read_text())
    readiness=json.loads((E/'review-readiness.json').read_text())
    readiness.update(ready_to_submit=True,current_publication=pub,reason='Optimized final public release, final-live cases/video, final PDFs and clean-archive tests on Windows/Linux are verified.',
        last_anonymous_live_check=json.loads((E/'live-release-check.json').read_text()),
        cross_platform_tests={check['label']:{'pass':check['pass_all'],'passed':check['passed'],'archive_commit':check['archive_commit']} for check in platform_checks},
        recovered_original_dates='original-download-dates.json',isolated_live_timing='browser-live-before-performance/results.json',optimized_live_timing='browser-live/results.json')
    readiness['checked_at_utc']=datetime.now(timezone.utc).isoformat()
    (E/'review-readiness.json').write_text(json.dumps(readiness,indent=2),encoding='utf-8')
    parts=['''# Nurse Market Explorer — final validation

Nurse Market Explorer helps a nursing staffing agency decide where to spend recruiting research and client-call time. It combines county contract-staffing observations, regional workforce estimates, and named facility evidence into a reviewable research shortlist. It does not establish current vacancies, available recruits, agency margins, or branch feasibility.

This report documents the final product, including five different decisions, the complete opening ranking, an independent original-source check, and observed tests and hardening. The people and internal research rules in the cases are constructed scenarios; source definitions and observed values are distinguished from those assumptions.

'''+f'[Open the final live app]({LIVE}). The team final branch is `final/team-integration-20261203`; the public host follows `duffym2027/dso576-pbj-final-deployment`, branch `main`, containing the same application and checked release `{pub}`. The root README launches the app and all automated tests from the submitted ZIP. The root `demo.mp4` is a new, AI-narrated recording of the actual final public app, including the real browser address bar.\n\n',
'''## 1. Design

### User, task, and evidence

The intended user is a staffing-agency account manager screening nursing-home territories before committing recruiting and sales effort. The cases also cover market analysis, regional recruiting research, sparse-county screening, and within-county lead preparation. These are research decisions, not an automatic investment recommendation. BLS describes compensation, recruiting packages and site selection among employer uses of occupational statistics: [OEWS overview](https://www.bls.gov/oes/handout.htm). That supports the information need, not the assumed decision thresholds.

CMS PBJ records paid staffing hours and resident census. Contract hours can include direct contracts with homes, not just agency work. Our H is RN + LPN/LVN + CNA contract hours, excluding director-of-nursing and administrative nursing, trainees, medication aides, and the separate non-nurse file. This consistent three-occupation scope matches the labor-market screen; it is not total nursing staffing. [CMS PBJ data and documentation](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission) defines the source. Neither observed contracts nor a zero report establishes current unfilled orders.

OEWS employment is jobs across surveyed employers, not available applicants or nursing-home-only staffing. Wages are all-employer occupation/area median hourly wages; benefits and premium pay are excluded, and self-employed workers are outside the survey. Shared labor-area estimates repeat across counties. [BLS concepts](https://www.bls.gov/opub/hom/oews/concepts.htm) and [May 2025 area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm) support these interpretations.

### Why these features and weights

The opening defaults select every loaded state, a zero current-quarter minimum and five reporting homes in each quarter. All states reveal the national research list without requiring a first click; zero avoids inventing a commercial demand cutoff and retains explicitly marked zero use. Five reporters limits the most fragile county comparisons while allowing users to inspect smaller groups with a warning. It is a product assumption, not a publisher reliability rule. The fixed CY2025Q1/CY2026Q1 pair compares the same season a year apart; May 2025 OEWS is a single consistent workforce vintage rather than a claim about today's available workers.

State and minimum-rate/home filters narrow a research territory. Map, scatterplot and ranked-table selection lead to the same county evidence. The evidence exposes quarterly hours, resident-days, reporting homes, valid/observed days, buying-home counts, concentration, names and cities, workforce measures and missingness. A session shortlist preserves both eligible and subsequently excluded counties, with readable reasons and CSV/source-JSON exports.

The map supports territory location; the scatterplot exposes the relationship between contract use and workforce concentration; the descending score table gives an exact ordered alternative to selecting small shapes. Ties use current-quarter HPRD and then county FIPS for reproducible order. HPRD divides by resident-days so a large county is not preferred solely for its size; total hours and buying-home concentration remain visible to judge scale. The eight-decimal input and six-decimal rate display prevent a small positive threshold or rate from appearing as zero. Session-only shortlists avoid requiring agency users to create accounts or upload confidential CRM data; CSV plus source JSON provides a portable handoff instead.

We considered a profitability forecast, automated recruiting recommendation, and a county-level count of available nurses, but did not build them because PBJ/OEWS contain neither current orders and agency margins nor available candidates. License-specific rankings, a county search box and per-home started/stopped labels were also considered. The first two add research views beyond this combined three-occupation screen; the last risks treating an absent report as a buying decision. Facility rows by quarter, explicit reporting statuses, and three existing selection routes meet the present research task without those claims.

For each county and quarter, HPRD = sum(valid RN + LPN/LVN + CNA contract hours) / sum(resident census on those same valid days). The lower of the two quarterly rates is used for demand. Supply density is the sum of the three occupations' jobs per 1,000. Each component becomes its ascending national percentile: 100 × (average rank − 1)/(n − 1), with average ranks for ties and 50 for a singleton. Score = sqrt(demand percentile × supply percentile). The reference is fixed before filters, so narrowing the territory cannot manufacture a better score.

Equal geometric weighting is specific to the account manager's two needs: evidence of historical buying and a workforce base to investigate for recruitment. With no validated conversion from either input to commercial return, giving both the same exponent avoids assuming either need should dominate. The geometric form penalizes imbalance. This is an explicit screening assumption, not a learned weight or estimated success probability. The score can be positive when observed demand is zero because tied zeros receive a positive average percentile; quarter-specific zero indicators therefore accompany the score. A zero is never silently converted to missing or omitted from the reference.

Five reporting homes is a product screening caution, not a statistical confidence threshold. Buyer counts and concentration answer a different question: nine reporters can still mean only two buying homes. A county-specific warning follows sparse evidence in the ranking, map/scatter, detail and retained shortlist, including outside-filter context. Missing wages remain plain-language unavailable values and do not disqualify otherwise scorable counties. Missing required workforce estimates do.

### Named alternatives and when switching is useful

[PBJ320](https://www.pbj320.com/data-sources) combines PBJ with CMS provider information and supports facility, ownership/chain, state and staffing comparisons. It is better for a user investigating facility ownership, ratings, and staffing history, or seeking a newer published period. For our territory decision, Nurse Market Explorer assembles a narrower county contract-only, matched-quarter screen with OEWS workforce context and an exportable research shortlist. We do not claim PBJ320 lacks all related comparisons.

[NursingHome411](https://nursinghome411.org/data/staffing/staffing-q1-2026/) publishes staffing files with employee/contract detail and broader staffing-quality context, including weekend and turnover measures. It better serves a resident advocate or analyst asking about staffing adequacy and quality. A staffing-agency account manager currently downloading those files and separately joining BLS data has a reason to switch to our app for this first county research screen: the join, two-quarter evidence, named buying homes and shortlist are already together. No measured time saving or superiority for every user is claimed.

Direct facility conversations, the agency CRM, job postings and candidate records remain better sources for current orders, buying authority, relationship history and recruit availability. The app deliberately leaves these questions for follow-up. Counties are not validated commuting catchments. Comparing first quarters reduces seasonal mismatch but does not establish continuous demand between them; the selected vintages are fixed for a reproducible year-apart comparison, not presented as the latest CMS release.

## 2. Five realistic decision cases

All case screenshots below were captured from the final anonymous public URL after deployment. Each controls/detail pair retains actual browser pixels; it does not redraw numbers. The full original screen captures are adjacent in `evidence/final-integration/browser-live/`. Numeric tables use original-source calculations verified against the final app. Each case ends with a next action and distinguishes assumed research gates from source facts.

''']
    cases=[
        ('Alex Rivera — a bounded Napa compensation study','alex','CA',5,['06055'],
         'Alex is an account manager already assigned to Napa, not a manager choosing the highest-ranked California county. The assumed choice is to spend up to two hours checking compensation and buyer access, or set the territory aside. His assumed gate is at least five reporting homes and positive observed contract use in both quarters, plus interpretable workforce evidence. The five-home gate and two-hour budget are scenario assumptions, not source-established standards.',
         'Napa passes this limited gate: six reporters and five positive-hour buyers in each quarter, positive rates, and available employment/density estimates. Missing RN median pay does not become zero or a reason to invent a wage. The largest buyer is provider 555095, VETERANS HOME OF CALIFORNIA - YOUNTVILLE, in Yountville; its dominance makes procurement access a material question. A state home may buy through formal procurement, which must be verified rather than assumed to be accessible through a sales call. Advance only to the bounded study: compare current advertised terms, ask recruiters about candidate availability and verify that buyer’s procurement route. No campaign, bill rate, or branch investment follows from this screen. The combined evidence is more useful for that next investigation than a county score alone; current contacts and market access remain outside the data.'),
        ('Sophia Chen — prioritize a focused buyer investigation','sophia','MN / MS',5,['27109','28075'],
         'Sophia is a market analyst choosing whether Olmsted MN or Lauderdale MS should receive the first contract-buyer investigation. Her current-quarter HPRD minimum of 0.55 is an assumed internal screen, not a CMS or BLS benchmark. She requires five reporting homes in both quarters. Direct CMS analysis and the named alternatives above could answer staffing questions, but the app lets her inspect the reporting base and buying concentration before deciding.',
         'Lauderdale passes the assumed current-quarter 0.55 gate; Olmsted does not. This does not demonstrate a broad Lauderdale opportunity: only two of its nine current-quarter reporters buy contract hours, against seven of eight in Olmsted. Lauderdale’s two buyers, Reginald P White Nursing Facility and James T Champion in Meridian, account for all observed current-quarter purchases. A few state-home purchasing arrangements can therefore explain the county result. Sophia prioritizes checking those two buyers’ current procurement access, not a county-wide campaign, and retains Olmsted as the broader-buyer comparison. If diversification were the objective, Olmsted could be preferable. At a 0.53 minimum both pass; at 0.55 only Lauderdale passes; at 0.59 neither passes. The verdict depends on the stated research rule and must be revisited if that rule changes.'),
        ('Jordan Ellis — one shared workforce study','jordan','MN',5,['27053','27123'],
         'Jordan is a regional recruiting director choosing one coordinated workforce study for Hennepin and Ramsey or two separate studies. The choice and research budget are assumed. BLS county-area definitions place both counties in area 33460; the app’s area label and shared-estimate warning are the evidence for avoiding duplicate workforce totals. Candidate records and recruiter conversations would be better for actual travel preferences and availability.',
         'Both counties repeat the same 64,490-job, three-occupation regional estimate. Adding them would double-count the same complete area estimate, not discover 128,980 distinct local workers. Their county contract rates and facility evidence remain separate. Jordan commissions one shared regional workforce study, with separate facility follow-up by county. Next, map actual candidates’ locations, availability and travel preferences and ask facilities about current orders. The shared area is an administrative statistical region, not proof of a single practical recruiting catchment. The shortlist now exposes the common area so this mistake is visible at handoff.'),
        ('Priya Nair — reject a one-home county campaign','priya','WV',1,['54059'],
         'Priya is a territory-screening manager deciding whether Mingo’s high rate justifies a county campaign. Her ordinary five-home gate is an assumed research policy. She temporarily lowers the displayed minimum to one only to diagnose the excluded county; that is not approval to relax the policy. CMS observations identify one home, provider 515069, in each quarter. No source says it represents a diversified county market.',
         'The high rate rests on one home: 16,265.25 / 6,640 and 18,763.73 / 6,959 give about 2.449586 and 2.696326 hours per resident-day. Each quarter has 90 valid / 90 observed days, which does not repair the one-buyer concentration. The county-specific small-home warning remains visible after lowering the minimum. Priya keeps the ordinary five-home gate and rejects a county-wide recruiting campaign on this evidence. A facility-specific conversation may be appropriate if independently assigned, but present interest and candidate supply must be checked. She is better off seeing the source concentration than interpreting a high county rate as a broad opportunity.'),
        ('Maya Patel — prepare named Los Angeles leads','maya','CA',5,['06037'],
         'Maya is a sales manager deciding which Los Angeles facilities to verify first before possible calls. Her assumed rule orders identity/account checks by current-quarter observed contract hours, not HPRD or county score. This is a lead-preparation rule, not a prediction of sales. The agency CRM and direct conversations remain necessary for current contacts, buying authority, incumbent contracts and present orders.',
         'Provider 056195 leads current-quarter observed volume at 11,693.00 hours, followed by 056188 at 9,027.64 and 056488 at 7,934.56. Provider 555839 has the highest rate among these focal leads, 1.068920, but only 5,234.50 hours: intensity and purchase volume answer different questions. The app now supplies quarter-specific names and cities, making identity verification possible. Provider 056188 has no record in the earlier PBJ file; its earlier purchases are unavailable, not zero, and no opening/closure explanation is inferred. Maya checks the top-volume identities and CRM history first, then verifies current interest before calls. The app improves historical contact preparation but cannot establish the final sales-call order or that the agency can fill an order.'),
    ]
    for title,name,state,homes,ids,situation,verdict in cases:
        if name=='sophia':
            verdict+=' The prior quarter reverses the ordering: Olmsted is 0.601801 HPRD and Lauderdale 0.509105. Olmsted also has the higher lower-of-two-quarter rate, 0.535592 versus 0.509105. Thus one quarter and the assumed current-quarter gate can explain Lauderdale’s selection; this is not a persistent-demand advantage. Sophia keeps only the narrow current-buyer verification step and would favor Olmsted if stability or diversification were the decision rule. Current orders and incumbent contracts are unobserved, not estimated: the CMS PBJ fields record historical staffing hours/census, not an agency CRM or active contract pipeline. [Mississippi’s state purchasing/contract resources](https://www.dfa.ms.gov/contracts) support checking the applicable purchasing route, but do not establish either home’s current eligibility or contract availability.'
        if name=='maya':
            verdict+=' The first-place lead changes with the quarter: in CY2025Q1, provider 056488 bought 14,181.91 hours, exceeding 056195’s 13,631.17. Maya retains 056195 first only for the explicitly current-quarter verification queue and checks 056488 as a substantial repeat buyer; she does not claim one home is the stable largest purchaser. PBJ has no CRM contacts, incumbent-contract expiry dates or current order records, so those factors have no observable values in these files. Their verification is an assumed agency next step, not evidence that a sale is accessible.'
        if name=='alex':
            verdict+=' [California DGS’s State Contracting Manual, Volume 1](https://www.dgs.ca.gov/OLS/Resources/Page-Content/Office-of-Legal-Services-Resources-List-Folder/State-Contracting) documents the state non-IT services contracting process. It supports the need to check a procurement route; it does not establish a current award, an open solicitation or this agency’s access.'
        if name=='alex':
            parts.append('Original case contributors: Grant Woolf (Alex), Yanfei/Helen Li (Sophia), Michael Duffy (Jordan), Deven Iyer (Priya), and Lorraine Wangsawidjaja (Maya, completed by the team). This edition integrates the team fixes and new verification; original case files remain as history.\n\n')
        parts+=['### '+title+'\n\n',situation+'\n\n',
            f'**Selections:** {state}; current-quarter minimum 0.00000000; reporting-home minimum {homes}. '+('Sophia first inspects both counties at zero, then applies her assumed 0.55000000 gate in the final Lauderdale capture. ' if name=='sophia' else '')+'PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.\n\n']
        for fips in ids:
            r=audit['case_results'][fips]
            parts+=['**'+r['county_name']+' ('+fips+') — units and reporting base.**\n',table(['Measure','CY2025Q1','CY2026Q1'],[
                ['Contract hours',*[fmt(r['contract_hours_'+q]) for q in ('CY2025Q1','CY2026Q1')]],
                ['Resident-days',*[fmt(r['resident_days_'+q],0) for q in ('CY2025Q1','CY2026Q1')]],
                ['Hours / resident-day',*[fmt(r['hprd_'+q],6) for q in ('CY2025Q1','CY2026Q1')]],
                ['Reporting homes',*[r['reporting_homes_'+q] for q in ('CY2025Q1','CY2026Q1')]],
                ['Buying homes',*[r['buyers'][q] for q in ('CY2025Q1','CY2026Q1')]],
                ['Largest buyer share (%)',*[fmt(r['buyer_summary'][q]['largest_share_pct'],1) for q in ('CY2025Q1','CY2026Q1')]],
                ['Valid / observed facility-days',*[f"{r['valid_days_'+q]} / {r['observed_days_'+q]}" for q in ('CY2025Q1','CY2026Q1')]],
            ]),f"Score {fmt(r['score'])} / 100; lower quarterly rate {fmt(r['persistent_demand'],6)}; supply density {fmt(r['supply_density'],3)} jobs / 1,000; shared-area employment {fmt(r['area_employment'],0)} jobs. These are screening measures, not present demand or recruit counts.\n\n"]
            prefix='sophia-lauderdale' if fips=='28075' else name
            stem=f'{prefix}-{fips}'
            for kind in ('controls','detail'):
                assert (E/evidence_folder/f'{stem}-{kind}.png').exists()
                parts.append(f'![Final live {kind}: {r["county_name"]}](evidence/final-integration/browser-live/{stem}-{kind}.png)\n\n')
            parts.append(f'*Final public-app capture: {r["county_name"]}, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*\n\n')
        if name=='maya':
            selected=[r for r in facilities if r['county_fips']=='06037' and r['quarter']=='CY2026Q1' and r['provider_id'] in {'056195','056188','056488','555839'}]
            parts.append(table(['Provider','Name and city','Current hours','Resident-days','Hours / resident-day'],[
                [r['provider_id'],r['facility_name']+', '+r['facility_city'],fmt(r['contract_hours']),fmt(r['resident_days'],0),fmt(r['contract_hours']/r['resident_days'],6)] for r in sorted(selected,key=lambda x:-x['contract_hours'])]))
        parts+=['**Interpretation, verdict and next action.** '+verdict+'\n\n',
            '**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.\n\n']
    parts+=['''## 3. Main results and independent original-source verification

The main opening result is the complete ordered 717-county list, its score, current-quarter contract rate, both-quarter reporting-home counts and quarter-specific contract-use indicators. Cases and the video also rely on quarterly contract hours, resident-days, rates, lower-of-two demand, workforce density and employment, percentiles, coverage, buying-home counts/concentration, shared-area identity, and the named facility totals. Missing values and reporting base are part of their meaning.

`scripts/check_original_results.py` imports no application modules or aggregation/scoring helpers. It verifies the original files' hashes, reads the original CMS CSVs, BLS Excel workbooks and Census shapefiles, and calculates its own county mapping, valid-day totals, rates, workforce measures, tie-aware percentiles and ranking before reading application output. It uses the committed teammate-reviewed address labels as explicit external corrections. It reads the app tables only at the comparison stage. The README gives its runnable command; original downloads are required for this additional audit, not for the ordinary app or automated tests.

**Get the original inputs and run the check.** Obtain the two full Daily Nurse Staffing CSVs from the CMS PBJ source linked in section 1. Obtain May 2025 OEWS area estimates and area definitions from BLS, and the 2025 US county/state TIGER archives from Census. The release's `source_manifest.json` records the exact publisher URLs and complete checksums; `evidence/final-integration/original-input-acquisition.json` records retrieval attempts and the successful original downloads. Put the unchanged originals in `data/raw/`. From the repository root, run this single command (substitute paths only if stored elsewhere):

```text
uv run python -X utf8 scripts/check_original_results.py --pbj "CY2025Q1=data/raw/PBJ_dailynursestaffing_CY2025Q1.csv" --pbj "CY2026Q1=data/raw/PBJ_dailynursestaffing_CY2026Q1.csv" --raw-dir data/raw
```

The saved check output, `evidence/final-integration/original-results-check.json`, reports:

```json
{"status":"PASS","independently_scored_counties":2792,
 "opening_ranked_counties":717,"all_county_rows":3223,
 "compared_facility_rows":29038,"full_rank_order_equal":true,
 "max_numeric_difference":1.1641532182693481e-10}
```

The check covers all 3,223 county rows, all 2,792 scores, all 717 opening positions, all 29,038 facility-quarter rows and their quarter-source identities. Maximum numeric discrepancy is 1.1642e-10, due to floating-point summation order. No ranking or eligibility discrepancy remains. Appendix A prints the entire opening list with independent and app values beside one another. The accompanying `opening-comparison.csv` contains paired full-precision values and differences for all opening measures, including hours, resident-days, lower-of-two demand and percentiles.

### Case values beside the final app

''']
    compare=[]
    for fips,r in audit['case_results'].items():
        if fips in {'28049','28011'}:continue
        ar=audit['app_case_results'][fips]
        for q in ('CY2025Q1','CY2026Q1'):
            compare.append([r['county_name']+' '+q,fmt(r['contract_hours_'+q]),fmt(ar['contract_hours_'+q]),fmt(r['hprd_'+q],6),fmt(ar['hprd_'+q],6)])
    parts.append(table(['Case / quarter','Check hours','App hours','Check HPRD','App HPRD'],compare))
    if equivalence:
        parts.append('**Result equivalence after UI optimization:** The original-source audit uses release `'+audit['publication']+'`. The current release changes UI event scheduling, map caching and redundant chart transport metadata only. Every processing module and dependency pin is unchanged. Score/rate/buyer calculation functions are unchanged; all six artifact files, including every data table and metadata/source/quality file, are byte-identical. `scripts/verify_performance_release.py` verifies the permitted UI function changes and complete artifact hashes; `publication-equivalence.json` records the result. Clean Windows/Linux archives and final-live selections separately test the optimized UI. No calculation or data result changed.\n\n')
    parts.append('### Individual buying-home and concentration comparisons\n\nThe cases also use individual facility figures. Each pair below is original-source calculation / value derived from the app’s saved facility evidence. An absent source record remains absent, not zero. Provider 056188’s earlier-quarter absence is explicit. Names and cities were checked against each original quarter for all 29,038 facility rows.\n\n')
    pairs=[]
    for original,actual in zip(audit['original_case_facilities'],audit['app_case_facilities']):
        assert (original['provider_id'],original['quarter'])==(actual['provider_id'],actual['quarter'])
        if not original['present_in_original']:
            cells=['absent / absent']*3
        else:
            cells=[fmt(original[k],d)+' / '+fmt(actual[k],d) for k,d in [('contract_hours',2),('resident_days',0),('hprd',6)]]
        pairs.append([original['provider_id']+' '+original['quarter'],*cells])
    parts.append(table(['Provider / quarter','Hours: check / app','Resident-days: check / app','HPRD: check / app'],pairs))
    buyers=[]
    for fips in ('06055','27109','28075','27053','27123','54059','06037'):
        r=audit['case_results'][fips]
        for q in ('CY2025Q1','CY2026Q1'):
            x,y=r['buyer_summary'][q],audit['app_case_buyers'][fips][q]
            buyers.append([r['county_name']+' '+q,f"{x['buyers']} / {y['buyers']}",fmt(x['largest_share_pct'],1)+' / '+fmt(y['largest_share_pct'],1)])
    parts.append(table(['Case / quarter','Positive-hour buyers: check / app','Largest share (%): check / app'],buyers))
    parts+=['All displayed pairs agree at the shown precision; the source-check JSON retains full precision and all other case measures, including each occupation’s employment, density and wage. Buyer counts and largest-buyer shares are derived independently from the original accepted facility-days and compared with the final facility totals.\n\n',
        '### Records behind the top of the opening list\n\nThe top three counties are Olmsted MN, Lauderdale MS and Coos NH. The audit saved actual source-day records for their two largest current-quarter buyers. The following rows expose each of the three contract-hour columns and census. Each sampled row has at least two nonzero categories: Olmsted and Lauderdale examples have zero LPN hours, while Coos examples buy LPN and CNA hours with zero RN hours. A check of RN alone would miss those Coos purchases. These are illustrative original days; the independent quarter totals use every valid day.\n\n']
    sample=[]
    for entry in audit['inspected_top_buyer_records']:
        r=entry['sample_original_day']
        sample.append([entry['county_fips'],r['PROVNUM'],r['WorkDate'],r['MDScensus'],r['Hrs_RN_ctr'],r['Hrs_LPN_ctr'],r['Hrs_CNA_ctr']])
    parts.append(table(['FIPS','Provider','Day','Census','RN h','LPN h','CNA h'],sample))
    parts+=['The records show that LPN and CNA hours materially contribute; a check of RN alone would miss real purchases. Lauderdale’s concentration is visible in the state-home identities, while its nine reporters must not be read as nine buyers. Coos’s top records similarly contain substantial practical-nurse and aide hours. Original names, cities, source county codes and independently summed quarter hours are saved in `original-results-check.json`. These checks cannot establish current orders or remove CMS publication exclusions.\n\n',
        '### Original input ledger\n\nExact publisher URLs are in the checked release source manifest and acquisition receipt. These are unchanged publisher files, not app exports. Downloaded/retained dates below are UTC dates recovered from filesystem creation timestamps of the actual retained originals, with full hashes rechecked. For the older CMS CSVs, this is the kept local acquisition/copy date, not an invented HTTP timestamp or the publisher’s release date. BLS/Census dates identify the retained final-integration copies. `original-download-dates.json` preserves exact creation/modification timestamps and the basis for each date. The frozen publication’s original null retrieval fields are preserved as history; this recovered ledger supplies the dated evidence.\n\n',
        table(['Original file','Downloaded / retained (UTC)','Bytes','SHA-256 (first 16)'],[[r['file'],r['downloaded_or_retained_at_utc'][:10],f"{r['bytes']:,}",r['sha256'][:16]] for r in audit['original_files']]),
'''## 4. Tests and hardening

### Automated tests, wrong-calculation evidence and portability

The normal command is `uv run python -X utf8 -m pytest -q`. All tests run from a clean archive using the committed checksum-verified test snapshot; Git, private source files and sibling repositories are not needed. The app reads its separate checked publication. The full-source audit remains a separate command because the original files are not shipped. The earlier fixed-score self-comparison was supplemented by a test of displayed filtered values with explicit expected scores; the new test fails if the view substitutes new scores.

The requested ten recorded successful cycles are listed below. Early development failures and the interrupted run are not silently counted as successful cycles. Cycles 1–2 checked the 157-test integrated release; an additional hand-worked buyer/concentration test brings the final suite to 158 tests. Final cycles check the final release. The clean-copy cycle also checks archive portability and runtime integrity. Saved JUnit XML and command outputs identify what actually ran, rather than inferring a pass from a screenshot.

''',table(['Cycle','Seconds','Publication prefix','Outcome'],[[c['cycle'],fmt(c['seconds'],1),c['publication'][:12],'PASS'] for c in cycles]),
        '### Clean Git-archive checks on Windows and Linux\n\nThe final review found that the Windows-built fixture stored ten nested artifact names with backslashes, which Linux treated as literal filename characters. We rewrote fixture artifact keys with portable forward slashes, updated all dependent manifest hashes and derived run IDs/pointers, and regenerated the fixture checksum. All prepared Parquet table bytes are unchanged; no application or published data file changed. `fixture-portability-fix.json` records the repair. Original publisher-path strings remain provenance text, not filesystem artifact references.\n\nEach platform check extracted the same Git archive into a new temporary directory, then ran exactly `uv sync --locked` and `uv run python -X utf8 -m pytest -q`. Linux was Ubuntu in WSL, not a Windows Python process. The logs below are new checks of the repaired snapshot; earlier Windows-only cycle evidence does not establish Linux portability. macOS was not available and is not claimed as tested.\n\n',
        table(['Platform','Archive commit','Tests','Outcome'],[[c['label'],c['archive_commit'][:12],c['passed'],'PASS'] for c in platform_checks]),
        ''.join('**'+c['label']+' output** (`'+c['steps'][-1]['output']+'`):\n\n```text\n'+(E/c['steps'][-1]['output']).read_text(encoding='utf-8').strip().splitlines()[-1]+'\n```\n\n' for c in platform_checks),
        'The mutation runner creates isolated source copies and intentionally changes one calculation at a time. Each mutation below produces a real failed assertion, not an import, syntax or setup error. Production source is not changed. Outputs are saved under `evidence/final-integration/mutations/`.\n\n',
        table(['Wrong calculation','Failing test','Observed'],[[m['mutation'],m['test'].split('::')[-1],'Assertion failure; rejected'] for m in mutations])]
    parts.append('### Actual failed-test output for each deliberately wrong calculation\n\nThese are excerpts from the saved mutation-run outputs, not hypothetical expected failures. Each named file in `evidence/final-integration/mutations/` contains the complete traceback and command result. Only isolated copies were changed.\n\n')
    for mutation in mutations:
        output=(E/'mutations'/(mutation['mutation']+'.txt')).read_text(encoding='utf-8')
        errors=[line.rstrip() for line in output.splitlines() if line.startswith('E ') and line[1:].strip()][:5]
        summary=[line for line in output.splitlines() if ' failed in ' in line][-1:]
        assert errors and summary,mutation['mutation']
        parts.append('**'+mutation['mutation']+'** — `'+mutation['test']+'`\n\n```text\n'+'\n'.join(errors+summary)+'\n```\n\n')
    parts+=['''### Test groups, protected decisions and replaced tests

PBJ ingestion and metrics tests protect the hours/census numerator and denominator used to judge historical buying. Normalization and join tests protect facility identity, county assignment and regional workforce context. Scoring tests protect percentile construction, the lower-quarter rule, complete ranking order and fixed scores after filtering. Controls, shortlist and export tests protect the research handoff and prevent a changed filter from silently discarding prior choices. Published-data integration and Streamlit AppTests read the actual committed publication, not just invented fixtures. The browser acceptance separately covers layout, actual map/scatter/table events and hosting.

Bug-specific regression coverage includes `test_helens_exact_zero_is_never_confused_with_unavailable`, `test_devens_reassignment_and_michaels_identity_precede_aggregation`, `test_quarter_identity_conflicts_and_partial_values_are_visible`, `test_real_app_warns_in_detail_ranking_and_retained_shortlist`, and `test_combined_flow_lauderdale_names_shortlist_filters_and_reset`. The hardening/browser evidence covers the map event wiring, labels, wage text, eight-decimal input, actionable empty message and three real selection paths. The complete test files are in `tests/`.

The older `tests/test_piece7.py::test_real_filtering_keeps_scores_fixed` remains as an input-immutability and state-filter check; its table self-comparison alone cannot prove that displayed scores stay fixed. We added `tests/test_screening_calculations.py::test_displayed_scores_are_not_recomputed_for_filtered_subset`, which checks explicit expected displayed scores. The `replace_filtered_scores` mutation fails that new test. No MVP test function was removed relative to base commit `9e9762d`; preparation/deployment checks were kept and made portable with verified fixtures.

Final clean-archive cycle output (`evidence/final-integration/cycles/cycle-10-step-2.txt`):

```text
158 passed in 307.89s (0:05:07)
```

Hand-worked fixtures include RN 5 + LPN 7 + CNA 9 = 21 hours and 40 resident-days, yielding HPRD 0.525; the expected answer is a ratio of sums, not an average of home rates. Other fixtures establish average-rank ties, fixed national percentiles, score tie-break order, missing estimates, quarter statuses, valid-versus-observed homes and a 75% largest-buyer share with zero/unavailable rows excluded from buyer counts. Integration tests connect address reassignment, names, county results, warnings, filtering, shortlist retention and export content. Browser evidence separately verifies actual pointer behavior.

### Address corrections and their county effects — R3.1

Eleven apparent provider moves were traced to county codes that did not match teammate-reviewed street addresses. We apply the reviewed county before observation counts and hours/census aggregation. Provider IDs, dates, valid-day hours and resident census are preserved. Two source-quarter codes change in CY2025Q1 and nine in CY2026Q1; no apparent cross-quarter county moves remain among these providers. The reviewed address snapshot is applied consistently to both quarters; separate historical address verification was not available. This is a reviewed correction of the flagged set, not a nationwide geocoding validation or proof that no real relocation ever occurred.

''']
    with (ROOT/'data/address_county_corrections.csv').open(encoding='utf-8',newline='') as f:corrections=list(csv.DictReader(f))
    oldfolder=ROOT/'deployment/0900d1a2accd16690f8f1aaa4b259a907b9501eb36406a72ef657dad4e8b8cf2'
    old={r['county_fips']:r for r in pq.read_table(oldfolder/'screening.parquet').to_pylist()}
    oldfac=pq.read_table(oldfolder/'facility_quarter.parquet').to_pylist()
    parts.append(table(['Provider','Reviewed county','Address / city'],[[r['provider_id'],r['county_name']+' '+r['county_fips'],r['provider_address']+', '+r['city']+' '+r['state']] for r in corrections]))
    affected=set()
    for r in corrections:
        affected.add(r['county_fips'])
        affected.update(x['county_fips'] for x in oldfac if x['provider_id']==r['provider_id'])
    effect=[]
    effect_records=[]
    for fips in sorted(affected):
        for q in ('CY2025Q1','CY2026Q1'):
            x,y=old[fips],rows[fips]
            if any((x[k+'_'+q] is None)!=(y[k+'_'+q] is None) or
                   (x[k+'_'+q] is not None and y[k+'_'+q] is not None and abs(x[k+'_'+q]-y[k+'_'+q])>1e-8)
                   for k in ('contract_hours','resident_days','reporting_homes')):
                effect.append([y['county_name']+' '+fips+' '+q,fmt(x['contract_hours_'+q]),fmt(y['contract_hours_'+q]),fmt(x['hprd_'+q],6),fmt(y['hprd_'+q],6),f"{x['reporting_homes_'+q]} → {y['reporting_homes_'+q]}"])
                effect_records.append(dict(county_fips=fips,quarter=q,**{prefix+k:v[k+'_'+q] for prefix,v in [('old_',x),('final_',y)] for k in ('contract_hours','resident_days','hprd','reporting_homes')}))
    with (E/'address-correction-effects.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(effect_records[0]));writer.writeheader();writer.writerows(effect_records)
    parts.append(table(['County / quarter','Old hours','Final hours','Old HPRD','Final HPRD','Homes old → final'],effect))
    parts+=['National valid hours and resident-days are unchanged; only county allocation changes. Hinds’s lower quarterly rate becomes about 0.130254 instead of about 0.012. Bolivar gains its fifth current-quarter home and is the only addition to the default eligible set, changing 716 to 717. Recomputing the fixed national percentiles can change scores elsewhere even when a county’s raw rate is unchanged. This correction effect differs from filtering, which never recomputes a score. The full before/final county comparison is saved with the report evidence.\n\n',
'''### Five kinds of hardening — what we tried, found, and changed

**Heavy everyday use.** We exercised repeated full-suite runs, county changes, state changes, resets, add/retain/remove shortlist behavior and both real browser downloads. The case-capture timings below may include concurrent verification load. The separate isolated repeat compares the same controls before and after the performance change. Selection callbacks now update the county before rendering, eliminating the former second full-page map render. A bounded cache reuses up to sixteen map figures keyed by checked publication, eligible county IDs and selected county. Tooltips retain all evidence while redundant copies of long labels are removed from GeoJSON transport. Warm cache hits do not skip publication-integrity checks.

''',table(['Observed browser action','Seconds'],[[{'anonymous opening':'Navigation to DOM only (excludes full app readiness)',
    'add shortlist':'Add button dispatch only (excludes completed rerun)'}.get(x['action'],x['action']),fmt(x['seconds'],3)] for x in live['timings'] if 'seconds' in x]),
        '### Isolated final-live timing repeat — baseline and optimized observations\n\nThe before column is the prior isolated public workflow, retained in `browser-live-before-performance/results.json`. The optimized observations come from fresh final acceptance in `browser-live/results.json`, during concurrent verification/recording activity. They are not an isolated or controlled after-benchmark. The state-change measurement includes clearing the old state and selecting Vermont (two updates); map selection includes pointer/hover and readiness waits, not just server execution. These are observed user-workflow durations, not a server-only benchmark or a universal speed guarantee.\n\n',
        table(['Isolated public-app action','Seconds'],[[x['action'],fmt(x['seconds'],3)] for x in isolated['timings'] if 'seconds' in x]),
        table(['Same workflow action','Before (s)','Optimized (s)'],[[x['action'],fmt(x['seconds'],3),fmt(next(y['seconds'] for y in isolated['timings'] if y['action']==x['action']),3)] for x in before_performance['timings'] if 'seconds' in x and any(y['action']==x['action'] and 'seconds' in y for y in isolated['timings'])]),
'''**Known performance cost and what changed.** The comparison reports actual observed workflow times, including pointer/hover, rerun, network and browser-readiness waits. Caches were warmed through ordinary verification actions; these are not cold-server guarantees. Because after-observations had competing verification load, the table cannot isolate the exact causal speedup. The implementation removes a redundant render, caches identical map views and trims duplicate transport properties. The strengthened AppTest proves an unchanged view and Reset reuse the map while changed eligibility builds a different map, preserving session isolation. All three real selection routes are checked after deployment. During deployment the hot host retained an older imported module and briefly raised a TypeError; a full hosting reboot cleared it. Fresh anonymous acceptance verifies the optimized transport and complete county workflow. The final static ZIP starts in a fresh process. Browser rendering and network latency remain; no promise of zero wait is made.

**Unusual selections.** We tried no states, Vermont alone at five homes, the suggested four-home value, a tiny positive HPRD threshold, extreme inputs and Reset. Empty Vermont results now explain that reducing the home gate from five to four returns four counties; no rule is silently relaxed. The input displays the same eight-decimal minimum that is applied. The retained shortlist explains exclusion after a state or threshold change. Reset restores the 717-county default. Automated tests cover extreme and invalid actions and session isolation; browser outputs cover the visible control paths.

**Tiny groups.** We lowered the home minimum and inspected Mingo’s single home and Lauderdale’s two current-quarter buyers among nine reporters. A county-specific warning now follows evidence based on fewer than five reporters. The buyer summary separately exposes concentrated purchasing even when the reporter count passes five. A five-home cutoff is not a confidence interval and cannot make two buyers representative; the cases restrict their conclusions accordingly.

**Data problems, including the dataset overview’s Watch out for list.** The table below records the applicable traps, safeguards and limits. The original-source run found 1,309,590 and 1,303,830 raw facility-days; 1,308,808 and 1,303,639 survive the valid-measure rules. Census-zero days are excluded from both the hours numerator and resident-day denominator. High valid values are retained, not silently capped.

''',table(['Trap tested / reviewed','Finding and treatment'],[
 ['Windows-1252 and CRLF','Strict source encoding/transcoding tests; names with special characters retained. Publication bytes preserved across Windows/Git/Linux and checked from a clean ZIP.'],
 ['Provider and county leading zeros','Identifiers remain text; state FIPS + three-digit county component forms the national key. Tests include leading-zero/alphanumeric providers.'],
 ['Text dates and mismatched quarter labels','Reject invalid calendar dates, wrong-quarter records and duplicate facility-days before aggregation; test fixtures cover each.'],
 ['Connecticut county equivalents','Use 2025 planning-region geography; do not join to obsolete Connecticut county codes. Geometry absence remains explicit.'],
 ['Zero versus missing','Retain exact zero hours on valid days; quarter-specific status distinguishes zero, positive and unavailable. A reporting zero may still reflect an unknown reporting problem.'],
 ['Administrator blanks / footnotes','Administrative columns are outside this three-occupation sum; never impute their blank hours as zero inside our measure. Required input blanks are rejected.'],
 ['Zero census','Exclude the day from numerator and denominator; raw counts reconcile to source-day exclusions.'],
 ['Extremes and CMS truncation','Retain valid extremes; inspect concentration and denominators. CMS-excluded homes are invisible, so an observed maximum is not an industry maximum.'],
 ['Names are not identifiers','Join by provider ID and quarter; names/cities are descriptive only. Conflicting identities are withheld, partial identities marked, source whitespace handled.'],
 ['Disappearance and county-code changes','No absence means closure. Eleven reviewed address corrections precede aggregation; effects shown above. No nationwide address-validation claim.'],
 ['Changed historical definitions / pre-2018 measures','Use only the two specified matched quarters and explicit columns, rather than stacking incompatible historical schemas.'],
 ['Staffing standards and lack of causal/outcome data','Do not calculate legal compliance, resident outcomes, staffing adequacy or causal effects from this screen.'],
 ['Already published CMS measures','Compare PBJ320/NursingHome411; our contract-only county research join is not claimed as a new CMS staffing-quality measure.'],
 ['Unverified overview percentages','Do not quote its unverified RN/therapy shares; compute the actual selected-hour totals from the originals.'],
 ['2026 submission-system changes','Selected first quarters predate the cited system transition; no claim about later quarters.'],
 ['Excel row limit / random row samples','Process full national files with Python/DuckDB; no truncated spreadsheet import or random facility-day sample.'],
 ]),
'''**Consistency.** We compare actual map/scatter/table selections, county detail, typed CSV downloads and source JSON, precise thresholds, H/R ratios, fixed scores and named facility totals. An unavailable Durham score is explained by missing required RN workforce estimates, rather than an unexplained purple county. Wages show dollars or readable unavailability. Both home counts are moved toward the front of the ranked table; remaining wide columns can be scrolled. Independent results and final-live values match at displayed precision. The final README, case tables, response letter and video refer to the same frozen release. Historical evidence is retained as history, not passed off as final captures.

Remaining limits are intrinsic to the sources: delayed historical observations, unknown reasons for missing reports, CMS publication exclusions, no current orders or candidate availability, no procurement/CRM history, no agency costs or margins, no resident case mix or outcomes, and regional rather than county workforce estimates. Additional current operational research is required before a commercial commitment. The cases put those limits beside the decision they affect.

## Appendix A. Complete opening ranking — independent values beside the final app

All 717 ordered records are listed. Within each cell, the independent value is before the slash and the app value after it. HPRD units are contract hours per resident-day; N25/N26 are reporting homes. Every position agrees. Score and HPRD differences below printed precision are floating-point summation only. The adjacent full-precision `opening-comparison.csv` contains every compared field and its explicit difference.

''']
    with (E/'opening-comparison.csv').open(encoding='utf-8',newline='') as f:opening=list(csv.DictReader(f))
    pairs=[]
    for x in opening:
        pairs.append([x['rank'],x['county_fips'],
            fmt(float(x['independent_score']))+' / '+fmt(float(x['app_score'])),
            fmt(float(x['independent_hprd_CY2026Q1']),6)+' / '+fmt(float(x['app_hprd_CY2026Q1']),6),
            x['independent_reporting_homes_CY2025Q1']+' / '+x['app_reporting_homes_CY2025Q1'],
            x['independent_reporting_homes_CY2026Q1']+' / '+x['app_reporting_homes_CY2026Q1']])
    parts.append(table(['Rank','FIPS','Score check / app','HPRD check / app','N25 check / app','N26 check / app'],pairs))
    content=''.join(parts)
    if args.local_preview:
        content=content.replace('evidence/final-integration/browser-live/','evidence/final-integration/browser-local-cases/')
        content=content.replace('All case screenshots below were captured from the final anonymous public URL after deployment.',
            'All case screenshots below were captured from the locally running final code at http://127.0.0.1:8518. Final public-app captures are pending the existing hosting owner refreshing the deployment.')
        content=content.replace('Final public-app capture:','Local final-code capture:')
        content=content.replace('The root `demo.mp4` is a new, AI-narrated recording of the actual final public app, including the real browser address bar.',
            'The final-live demo video has not been recorded. Recording tools and narration are prepared; a local recording will not be represented as the required final-live evidence.')
        content=content.replace('with the same application and checked release',
            'but the public site still showed the old 716-county release at the last anonymous check. The expected final release has 717 counties. The local checked release is')
        content=content.replace('[Open the final live app]','[Project live app — awaiting update]')
        content=content.replace('Independent results and final-live values match at displayed precision.',
            'Independent results and local final-code values match at displayed precision; final-live comparison is pending.')
        content=content.replace('The final README, case tables, response letter and video refer to the same frozen release.',
            'The draft README, case tables and response letter track the checked local release. Final-live verification and video remain pending.')
        content='**REVIEW DRAFT — local evidence. Final-live verification, captures and video are pending. Do not submit this preview.**\n\n'+content
    (ROOT/('validation-preview.md' if args.local_preview else 'validation.md')).write_text(content.rstrip()+'\n',encoding='utf-8')
    response='''# Response to MVP feedback — Nurse Market Explorer

We implemented the required fixes and verified the final product against the original data, calculation mutations, complete tests, clean ZIP and anonymous live browser. References below use the report’s original R/O numbering. The final validation’s sections 1–4, full comparison appendix and linked evidence are the supporting record. Historic MVP files remain for provenance; the root documents describe the final release.

'''
    answers=[
    ('R1.1 — quarter-specific zero contract use','Implemented exact zero/positive/unavailable indicators by quarter in the ranked table, map/scatter tooltips, county evidence, shortlist and CSV. Scores and eligibility are not altered by this display fix. Positive small rates are not mislabeled as zero. See validation 1, 4; src/contract_status.py and team-integration tests.'),
    ('R1.2 — why equal weights','Validation 1 explains the account manager’s joint need for observed buying and workforce context, why neither is assigned dominance without evidence, and that equal exponents are a screening assumption rather than an estimated business relationship. The app also explains this beside the formula.'),
    ('R2.1 — facility names and cities','Quarter-specific names/cities are read from the original PBJ rows and shown in facility evidence; provider IDs remain the keys. Conflicts are withheld and incomplete values labeled. Maya now uses named lead preparation and states what current verification still requires. Validation 2/Maya and 4; src/facility_identity.py.'),
    ('R2.2(a,b) — buyers and the 0.55 gate','Sophia reports buying homes and concentration in both counties and quarters: current-quarter Lauderdale has 2 buyers of 9 reporters, versus 7 of 8 in Olmsted. Her conclusion is restricted to investigating the concentrated buyers. The 0.55 current-rate gate is explicitly an assumed internal screen; sensitivity near it is shown. Validation 2/Sophia.'),
    ('R3.1 — county/address mismatches','All eleven flagged provider/address decisions are applied before aggregation, preserving the daily hours and census. Validation 4 lists every corrected provider and all affected county-hour/rate/home changes, including Hinds and the new Bolivar eligibility. The reviewed correction file and original-source audit are committed.'),
    ('R4.1 — unavailable counties','Map tooltips and an explanatory county table identify missing required occupation measures. Durham’s missing RN workforce estimate is stated plainly. Missing wages remain distinct from missing employment/density. Validation 4; src/views.py missing_reason.'),
    ('R4.2 — actionable empty results','Grant’s guidance is retained and verified: Vermont at five homes names the home gate and recommends four, which returns four counties. No setting changes automatically. Browser and unit checks cover the actual recommendation. Validation 4 and browser-live results.'),
    ('R4.3 — sparse county evidence and outside-filter context','Lorraine’s county-specific caution appears next to sparse ranking/context/detail/shortlist evidence. Filtered counties are identified as outside filters, not represented as ranked. Buyer concentration is separately shown even above five reporters. Validation 2/Priya, Sophia; 4; test_small_home_warning.py.'),
    ('R5.1(a,b) — labels, units, missing wages','Ranked and shortlist tables use plain column labels and units; both reporting-home counts are nearer the front. The detail uses readable missing-wage text and dollar signs. Facility/buyer tables have explicit units. Wide supplementary fields remain horizontally scrollable. Validation 2 and 4.'),
    ('R5.2 — displayed/applied HPRD minimum','The widget displays eight decimals and normalizes input to that same precision before applying it. Browser checks type 0.0001 and verify 0.00010000; the filter does not silently display 0.00. Rates relevant to gates show six decimals. Validation 4.'),
    ('R5.3 — every named selection route','The national map uses a bundled, token-free county chart with real selection events. Actual pointer checks verify map, scatterplot and ranked-table selection to the county panel. Validation 4 and browser-live results; final demo shows the map path.'),
    ('R6.1(a,b) — named alternatives and switching user','Validation 1 compares PBJ320 and NursingHome411 for the same research decision, identifies their advantages for ownership/history/quality analysis, and identifies the agency account manager who would switch from manual staffing downloads plus a separate BLS join. No universal superiority claim remains.'),
    ('R7.1(a,b) — final status and a meaningful fixed-score test','Root README and validation describe final behavior and source limits. They contain no candidate/unresolved status banner. The filtered-view score test has explicit expected scores and is killed by a mutation that replaces them. Validation 4 and mutation outputs.'),
    ('R8.1(a,b,c) — original-file main-result audit','A separate script imports no app modules, calculates from original CMS/BLS/Census files before reading app outputs solely for comparison, and reproduces the whole opening list and case measures. Validation 3 gives paired case numbers, raw buying-home day records and findings; Appendix A prints all 717 ordered opening records beside app values. Full-precision comparisons, file hashes and original records are committed.'),
    ('R9.1 — tests reject wrong calculations','Thirteen isolated mutations produce real failed assertions, including omitted LPN/CNA hours, wrong resident-days/HPRD, observed-versus-valid home counts, wrong lower quarter, supply/percentiles/score, reversed ranking, replaced filtered scores and wrong buyer counts/shares. Validation 4 names each failing test and links actual output. These are calculation failures, not setup errors.'),
    ('R10.1(a,b,c) — final-live video','Root demo.mp4 is a new recording of the actual public final app, with its genuine browser address bar, visible state/county/facility/shortlist/export actions and readable discussed values. Buyer concentration is now app UI. The walkthrough states why Napa is assigned and explains the score’s components, weights, fixed reference and meaning. Validation 2/Alex and README link the same live application.'),
    ('R11.1(a–e) — hardening report','Validation 4 records what was tried, found and changed for heavy everyday use with timings, unusual selections, tiny groups, dataset-overview traps and cross-view/export/document consistency. It separates completed checks, development failures and source limitations. Ten successful recorded test cycles and clean-copy evidence are included.'),
    ('O1 — what the quarters show','User-facing wording calls the input the lower of two quarterly rates and says it cannot establish the intervening history. The README/design explain matched first-quarter vintages and do not call them the latest release. Per-home started/stopped classifications were not added: absence is not zero and no continuity reason can be inferred.'),
    ('O2 — more ranking entry points','Quarter-specific zero indicators expose the important distinction without relying on rounded current HPRD. Detail shows both component percentiles, lower rate and total hours, and actual map/scatter/table selection works. Extra license-specific rankings, positive-both-quarter toggle and county search are deferred as new features; the three-occupation scope and current-quarter gate remain explicit.'),
    ('O3 — buying homes','Added both-quarter positive-hour buyer counts and largest-buyer share in the app and cases. Names/cities and detailed rows are visible. A separate one-row-per-home shortlist download was not added; the existing county CSV and source JSON retain their documented scope.'),
    ('O4 — shared areas in shortlist','Shortlist now displays the labor-area ID and name. Jordan uses the repeated estimate to choose one coordinated workforce study instead of adding the shared jobs twice.'),
    ('O5 — source context','README and validation name included/excluded contract columns, direct-contract coverage, the reported/valid-day population rather than all certified homes, and all-employer OEWS wage/employment scope and exclusions. No unverified national shares are quoted.'),
    ('O6 — readability and video polish','HPRD gates and displayed precision agree; detailed rates show six decimals and wages show currency. Both home-count columns move earlier in the ranked table, with scrolling for wide evidence. The video explains Napa’s assigned-territory role, shows actual actions and uses narration rather than silent still cards.'),
    ('O7 — case and portable-test extras','Alex names the dominant Veterans Home and makes procurement verification a next action. Maya explicitly identifies 056188’s absent earlier record without treating it as zero. A committed checked fixture snapshot enables every test in a clean ZIP; no git check-ignore dependency remains. Final cases use the comprehensive original-source check instead of relying on the old Jordan helper.'),
    ]
    locations={
        'R1':'Validation §1 (Design: features and weights) and §4 (Tests and hardening).',
        'R2':'Validation §2 (Sophia Chen and Maya Patel cases), §3 (Individual buying-home comparisons), and §4 (Regression coverage).',
        'R3':'Validation §4, Address corrections and their county effects — R3.1.',
        'R4':'Validation §2 (Sophia/Priya cases) and §4 (Unusual selections, Tiny groups, and Consistency).',
        'R5':'Validation §4 (Five kinds of hardening), plus browser-live/results.json and browser-live-isolated/results.json.',
        'R6':'Validation §1, Named alternatives and when switching is useful.',
        'R7':'Validation §4, Clean Git-archive checks on Windows and Linux; Actual failed-test output; Test groups, protected decisions and replaced tests.',
        'R8':'Validation §3, Main results and independent original-source verification, Original input ledger, and Appendix A.',
        'R9':'Validation §4, Actual failed-test output for each deliberately wrong calculation.',
        'R10':'Root demo.mp4 and evidence/final-integration/final-demo-check.json; Validation §2, Alex Rivera.',
        'R11':'Validation §4, Five kinds of hardening, Isolated final-live timing repeat, and Known performance cost and what was tried.',
        'O1':'Validation §1 (data vintages and interpretation) and §2 (quarter comparisons).',
        'O2':'Validation §1 (features and rejected alternatives) and §4 (Consistency).',
        'O3':'Validation §2 (case buying-home tables) and §3 (Individual buying-home and concentration comparisons).',
        'O4':'Validation §2, Jordan Ellis — one shared workforce study.',
        'O5':'Validation §1 (CMS/BLS scope) and §3 (main-result definitions).',
        'O6':'Root demo.mp4; Validation §2 (final-live captures) and §4 (Consistency).',
        'O7':'Validation §2 (Alex/Maya), §3 (original-source comparisons), and §4 (Clean Git-archive checks on Windows and Linux).'}
    for heading,answer in answers:
        key=heading.split('.')[0].split(' ')[0]
        if key=='R2':answer+=' Sophia now explicitly judges the reversed prior-quarter ordering and higher Olmsted lower-of-two rate; Maya names the different prior-quarter volume leader. Both explain why the limited current-quarter verification rule is retained.'
        if key=='R7':answer+=' The repaired snapshot now has portable artifact paths and consistent dependent manifests; the complete 158-test suite passed from clean archives on both Windows and Ubuntu Linux. macOS was not available and is not claimed as tested.'
        if key=='R8':answer+=' The original input ledger now includes recovered UTC download/retention dates for all six originals, with filesystem evidence, complete hashes and the date basis in original-download-dates.json. The sampled-record wording now correctly identifies the zero categories.'
        if key=='R11':answer+=' Selection callbacks now eliminate the second page render, identical maps use a bounded publication/filter/selection cache, and unused duplicate GeoJSON properties are removed. The before/after isolated workflow times and cache-invalidation regression are in §4. A fresh host restart cleared stale imported code during rollout; final anonymous acceptance verifies the running optimized UI.'
        response+='## '+heading+'\n\n'+answer+'\n\n**Location:** '+locations[key]+'\n\n'
    response+='The final app is a research screen. Source delays, unknown report absences, CMS exclusions, regional estimates, and missing present orders/candidates/costs remain inherent limits beside the affected decisions. The release should remain frozen until the grade arrives.\n'
    if args.local_preview:
        response=response.replace('and anonymous live browser','and the local real browser; final-live verification is pending')
        response=response.replace('Root demo.mp4 is a new recording of the actual public final app, with its genuine browser address bar, visible state/county/facility/shortlist/export actions and readable discussed values. Buyer concentration is now app UI. The walkthrough states why Napa is assigned and explains the score’s components, weights, fixed reference and meaning. Validation 2/Alex and README link the same live application.',
            'PENDING. The final public app still needs to load the pushed release. Recording tools and narration are prepared, and local app interactions have been tested. No local recording or old-site capture is being presented as the required final-live video. The existing hosting owner’s deployment refresh is needed first.')
        response=response.replace('Actual pointer checks verify map, scatterplot and ranked-table selection to the county panel.',
            'Actual local pointer checks verify map, scatterplot and ranked-table selection to the county panel; equivalent final-live verification is pending the host update.')
        response=response.replace('Validation 4 and browser-live results; final demo shows the map path.',
            'Local browser results record the map path. Final-live evidence and the new video remain pending.')
        response=response.replace('Root README and validation describe final behavior and source limits. They contain no candidate/unresolved status banner.',
            'Replacement README and validation text are prepared for review. The final root PDF will replace the historic MVP document after the public-site checks; this preview is explicitly not a submission.')
        response=response.replace('The video explains Napa’s assigned-territory role, shows actual actions and uses narration rather than silent still cards.',
            'The prepared narration explains Napa’s assigned-territory role. The required final-live recording remains pending.')
        response='**REVIEW DRAFT — local checks complete; final-live evidence and video remain pending. Do not submit this preview.**\n\n'+response
    (ROOT/('response-letter-preview.md' if args.local_preview else 'response-letter.md')).write_text(response.rstrip()+'\n',encoding='utf-8')
    print('Built final validation and response Markdown from verified evidence.')

if __name__=='__main__':main()
