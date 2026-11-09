# Alex/Napa individual case — final review

Reviewed November 9, 2026 against `my-case.md`, the individual-case review prompts in `sample-prompts.md`, and MVP rubric criteria 6 and 7.

- Template: all five required headings are preserved. The final memo omits template instructions and working-file audit notes. The bottom line gives the advance decision, its limited scope and the proposed next step.
- Part 1: specific constructed persona, decision and consequences; scenario rule and budget explicitly distinguished from industry standards.
- Part 2: situation and alternatives supported by six accessible sources with titles, publishers, URLs and supporting excerpts. Source definitions do not claim current Napa recruitment feasibility.
- Part 3 / criterion 6: public live link, actual selections and results, with the three supplied screenshots represented in four readable crops. Figure 1 preserves CA, HPRD minimum 0 and reporting-home minimum 5 alongside Napa totals; Figure 2 preserves labor/wage evidence; Figures 3a–b preserve every facility row and column. Originals are unchanged. This is a difficult missing-wage case. Team-wide coverage of main user types cannot be established from this individual case.
- Part 4 / criterion 7: all interpretation questions answered; facility-day versus county/area grain, included/excluded rows, timing, occupational supply proxy, missing wage, provider concentration and outside factors addressed. The advance table has four passing conditions. The CSV arithmetic reconciles to live totals; this is consistency within prepared evidence, not an independent raw-CMS audit. Original BLS workbook values establish the supply rounding explanation.
- Part 5 / prove-or-break: defends the app for the narrow constructed gate, compares alternatives and identifies uses it cannot support. No claim of proven commercial feasibility or completed calls/research. No change request is asserted without an observed defect. This is an argument for sufficient available historical evidence for this limited decision, not an empirical claim of universal product optimality.
- PDF: equivalent direct export authorized by the user; all eight pages rendered and visually inspected. Screenshots, captions, both tables, code and output are readable; no clipping or overlaps found. The table label stays with its table. Four crop placements and 20 PDF hyperlinks are present. Local check-script links are rendered as text in the PDF because they have not been published; its calculation code is embedded.

## Remaining scope limits

No known missing item in the individual PDF after the page review. The team-wide persona coverage and inclusion in the team's `validation.pdf` were not checked. Sources do not establish current compensation or facility interest; those are explicitly proposed next actions, outside this case's endpoint. Final author review and Brightspace submission remain the student's actions. No commit or push was requested or performed for this finalization.

## Reproduction

In the team repository:

```text
uv run python cases/check_alex_napa.py cases/evidence/alex-napa-facilities.csv
```

Previously verified output:

```text
CY2025Q1: homes=6; hours=17175.46; resident_days=43544; HPRD=0.394439187948
provider 555095 share=71.1%; valid/observed=540/540; excluded=0
CY2026Q1: homes=6; hours=22744.63; resident_days=44362; HPRD=0.512705243226
provider 555095 share=77.9%; valid/observed=540/540; excluded=0
```

Original-workbook precision: 20.648 + 3.549 + 5.966 = 30.163, displayed as 30.16. Individually displayed components sum to 30.17.

## Figure 3c removal

Replaced Figure 3c and its caption with the requested sentence. All original and cropped screenshot files remain unchanged. The revised PDF has eight pages and four screenshot placements; facility totals and coverage share a page. Rendered page contents were visually inspected for readability, clipping, whitespace and awkward page breaks; none remain.
