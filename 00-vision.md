# County screening for a nursing home staffing branch

## 1. What are you proposing, and for whom?

I propose a county screening tool for an account manager at a travel nurse staffing agency such as Aya Healthcare. The decision is where to put recruiting effort and eventually a branch office. It comes up when a quarter lands below plan, a large client opens or closes a building, or at the annual territory review, so a handful of times a year. Each one is expensive to reverse.

The tool ranks counties on two things at once: how much contract nursing work the homes there already buy, and how big the local pool of nurses and aides is. The user opens a map, filters to the states the agency can staff, and sets a demand minimum, which shades counties by a screening score. Clicking one opens a detail panel with its contract hours per resident day in two quarters a year apart, the reporting homes behind it, and local employment and median wage for the three nursing occupations. A second view plots demand against labor supply, separating real demand with a workforce to recruit from demand that is high because nobody can hire. The user exports a shortlist. The tool supports that investigation, it does not decide to open a branch.

## 2. Why is it relevant?

The agency makes money by placing nurses it can recruit into facilities that will pay. Those two conditions fail independently, and a county can look good on either alone. Heavy contract use with a thin local workforce loses money, because the agency relocates travelers into a wage environment it never priced. A deep workforce with no demand has nobody to sell to. Right now the agency follows existing clients and inbound requests, which never surfaces a county where it has no client.

The account manager will raise two objections. The journal comes out about four months after the quarter it covers and the labor statistics are annual, so every screen states its period and the tool picks which markets are worth a call, not a live feed. And realized hours are not addressable demand, because a shift a home never filled reports nothing, so demand is reported as a floor.

## 3. Why is it feasible?

One row is one certified nursing home on one calendar day, with a resident count and paid hours in eight nursing categories, each split into employee and contract columns. It uses `PROVNUM`, `STATE`, `COUNTY_FIPS`, `WorkDate`, `MDScensus` and the `_ctr` columns of `Hrs_RN`, `Hrs_LPN` and `Hrs_CNA`, across CY2025Q1 and CY2026Q1, which holds the season fixed and helps distinguish a standing pattern from one hard winter.

I ran this against the repository's 280-home sample. Every field is there, and 37 homes and 50 `COUNTY_FIPS` values carry a leading zero, so both have to be read as text or the joins fail silently. Zero-census days get dropped because the rate is undefined. The sample files use UTF-8, while the full CMS files use Windows-1252 and must be opened with `encoding="cp1252"`. The sample also turned up a limit: those homes spread across 247 counties, and plenty hold very few. A county rate resting on one facility is that facility, not a market, so the tool requires a minimum number of reporting homes and shows that count next to each score.

The rest of the limits are structural. The file has no wages, headcount, shifts or unfilled orders, so the agency's cost and the real opportunity size sit outside it. Its population is homes that reported plausible staffing, because CMS drops a home whose staffing falls outside set bounds and never says which. A zero cannot be told apart from a reporting gap.

The auxiliary source is the Bureau of Labor Statistics Occupational Employment and Wage Statistics area files, which are public and free. They give employment, jobs per thousand and median hourly wage for occupations `29-1141`, `29-2061` and `31-1131` by area. Connecting them takes one deliberate step. `COUNTY_FIPS` holds only the county part and `STATE` a postal abbreviation, so the five-digit code has to be built from a postal-to-FIPS lookup and mapped to an OEWS area with the BLS workbook. Counties in one area share an estimate, so both identifiers stay in the table.

The tooling is small. Pandas does the aggregation, DuckDB or Parquet keeps two quarters fast to join, and Streamlit gives the map, plot and export. No model is needed. A transparent ranking is right because the user has to defend the shortlist.

## 4. What is novel?

Several tools already publish the contract side of this file. PBJ320 reports it by home, state and owner across 33 quarters, the Long Term Care Community Coalition publishes per-facility ratios, and several 2026 repositories reproduce agency-reliance dashboards. All of them answer where agency hours are bought.

This asks where they are bought relative to the workforce available to supply them, which needs an outside dataset. Two counties with the same contract share are opposite propositions if one has four times the nurses per thousand jobs, and none of the tools above can separate them, because none carries a labor supply measure.

Two smaller choices back that up. The screen is built at county level, not state or facility level, because a branch serves a commuting area and neither published grain matches one. Demand is measured across the same quarter a year apart instead of the latest alone, which separates a standing shortage from one bad season. Neither is a new method. Both are adaptations aimed at a decision the existing tools were not built for.

## References

- Payroll-Based Journal Daily Nurse Staffing, CMS: https://data.cms.gov/quality-of-care/payroll-based-journal-daily-nurse-staffing
- Payroll-Based Journal public use file specifications: https://data.cms.gov/sites/default/files/2023-06/PBJ_PUF_Documentation_July_2023.pdf
- Payroll-Based Journal methodology: https://data.cms.gov/resources/payroll-based-journal-methodology-0
- Staffing data submission, CMS: https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission
- Occupational Employment and Wage Statistics data tables, BLS: https://www.bls.gov/oes/tables.htm
- OEWS area definitions and estimates, May 2025: https://www.bls.gov/OES/current/oessrcma.htm
- OEWS survey methods, May 2025: https://www.bls.gov/oes/methods_25.pdf
- PBJ320 dashboard: https://www.pbj320.com/data-sources
- NursingHome411 staffing data, Long Term Care Community Coalition: https://nursinghome411.org/data/staffing/staffing-q1-2026/
- Change to county equivalents in Connecticut, Federal Register: https://www.federalregister.gov/documents/2022/06/06/2022-12063/change-to-county-equivalents-in-the-state-of-connecticut
