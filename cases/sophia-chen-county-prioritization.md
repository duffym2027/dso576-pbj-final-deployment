# Case: Sophia Chen — County prioritization

> **Individual. Hand in one PDF file**, not this Markdown file: one case for **your team's
> app**, one specific person using it for one real decision, with screenshots of your team's
> **live app**. Upload the PDF to **Brightspace → Hand In Work** before Quiz 11. Your team also
> puts it in Section 2 (*Cases*) of its MVP `validation.pdf`, graded by MVP criteria 6 and 7 in
> `mvp.md` (in your section's repo). Full instructions: Module 11 handout, 11.7 and *What to hand in*. The four
> questions are in 11.1, and how to make the PDF is in 11.4.
>
> **Where to write.** Copy this file into your team's private repo, in any folder your team
> chooses, and rename it for your person, such as `ana-orders.md`. Save screenshots in a folder
> `screenshots/` next to it. Push as you go, so teammates can see your case.
>
> **In class, for Mei,** use `mei-case.md` in your section's repo instead: it is set up for
> copying in your `/class` answers.
>
> **Claim your person first.** Agree as a team who takes which person and decision, or fill in
> part 1, push this file and tell your teammates: the earlier claim keeps it. A case for the same
> person and decision as a teammate's earlier claim does not count. Together, the team's cases
> should cover your main kinds of users and at least one difficult case.
>
> Five parts: **1** the person and the decision; **2** their real situation and their
> alternatives, from at least two sources; **3** the app in use, with live-app screenshots; **4**
> reading the result for their decision; **5** the verdict: prove the app is as good as it gets
> for this person, or break it with a change request. Codex can find sources, take screenshots
> and make the PDF. What the result means for this person, and the verdict, are yours.

<!--
  How to fill it in:
  - All five parts are required. Replace every placeholder that says "Write" or "Paste",
    including the title. Keep the headings. The boxed lines,
    which start with >, may stay in the PDF; these comments do not show in it.
  - Show what you did and what you saw, not only a conclusion: the selections, the numbers on
    the screen, the source and what it says, the check you ran and its result.
  - Make the PDF as in handout 11.4, with the Markdown Preview Enhanced extension installed in
    VS Code: right-click in the file, "Markdown Preview Enhanced: Open Preview to the Side",
    then right-click in the preview, "Export -> Chrome (Puppeteer) -> PDF". Name it for your
    person, such as case-ana-orders.pdf. Open it and check that every screenshot is readable.
    If the export fails, ask Codex to fix it.
-->

## 1. The person and the decision

> **Enough:** a specific person and one decision your app is for, so that a reader who has never
> seen your project can picture it.

<!-- Who they are, with a name you make up and their job or situation; the decision; when it comes up;
     and what they lose if they decide badly. "A store manager" is too general; "Ana, who
     manages a grocery store and decides each Thursday how much fresh produce to order for the
     next week" is a person. A difficult case is welcome: a user the app serves badly, or one at
     the edge of what it is for. Two to four sentences. -->

Sophia Chen is a market research analyst at a healthcare staffing agency that supplies nurses to skilled nursing facilities. Each month, she identifies counties where her agency should investigate potential staffing opportunities. In November 2026, she must decide whether to prioritize Olmsted County, Minnesota, or Lauderdale County, Mississippi, for further market research. Choosing poorly could waste her team's limited research time on a market that does not meet the agency's staffing-demand criteria.


## 2. Their real situation and alternatives

> **Enough:** how this kind of person makes this decision today, what they are trying to
> achieve and what matters to them, and the alternatives they have to your app, from at least
> two sources you read.

<!-- Sources you can open free online: an official rule or government page, job postings, a news
     or trade article, the alternatives' own websites, or a forum where people in that role
     discuss the decision. Say which source each claim comes from.
     Say what matters to this decision that your app's data do not contain, such as a rule, a
     cost, the person's own circumstances or a recent change. Then name their alternatives: other tools or
     websites, other public data, people they can ask, or how they decide now. Part 5 compares
     your app with these. One or two paragraphs. -->

As a market research analyst at a healthcare staffing agency, Sophia needs to identify counties where nursing homes may have unmet staffing needs and where her agency could find potential clients. According to the Centers for Medicare & Medicaid Services (CMS), nursing homes report daily staffing hours and resident counts through the Payroll-Based Journal (PBJ) system. Sophia can use hours per resident day (HPRD) to compare staffing levels across counties. However, CMS notes that PBJ data may not fully represent actual hours worked, so lower HPRD does not necessarily mean a facility is looking to hire temporary staff (Source 1).

Without the team's app, Sophia could download and analyze CMS PBJ data herself or use Medicare Care Compare to review individual nursing homes' staffing levels and turnover rates (Source 2). These alternatives provide useful information but require additional work to compare counties and identify potential opportunities. Beyond staffing levels, Sophia would also need to consider local nurse availability, labor costs, and whether facilities are actually willing to contract with staffing agencies. These factors are important for deciding which county to pursue but cannot be determined from HPRD alone.

**Sources:**

- **Source 1:** Payroll Based Journal Methodology — Centers for Medicare & Medicaid Services (CMS). https://data.cms.gov/resources/payroll-based-journal-methodology

- **Source 2:** Staffing for Nursing Homes — Medicare.gov, Centers for Medicare & Medicaid Services (CMS). https://www.medicare.gov/care-compare/resources/nursing-home/staffing


## 3. The app in use

> **Enough:** your team's live link, what the person selects, at least one screenshot **of the
> live app** with the selections visible, and what they see, in your own words.

<!-- Take every screenshot from the live app at its public link, not from the app running on
     your laptop. (Mei's case in class is the exception: its screenshots are of the H-1B
     explorer on your laptop.) One block per screen,
     in the order the person would use them. Insert each screenshot with
     ![what it shows](screenshots/file-name.png). If a selection does not show in the
     screenshot, write it in the line above the image. If a table is cut off, enlarge the window
     or take a second screenshot of the rest. -->

**Live link:** https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/

> **Step 1: Compare the two counties**

**What they select:** Sophia sets the minimum contract HPRD to 0.00 and minimum reporting homes to 5, then selects Olmsted County.

**Screenshot 1:** Olmsted County evidence
![Sophia case: olmsted evidence](screenshots/sophia-olmsted-evidence.png)
![Sophia case: olmsted labor supply](screenshots/sophia-olmsted-labor-supply.png)
![Sophia case: olmsted ranking](screenshots/sophia-olmsted-ranking.png)

**What they see:** Olmsted has a score of 96.09 and current contract HPRD of 0.5356, based on eight reporting nursing homes.

> **Step 2: Examine Lauderdale County**

**What they select:** Sophia selects Lauderdale County while keeping the same filters.

**Screenshot 2:** Lauderdale County evidence
![Sophia case: lauderdale evidence](screenshots/sophia-lauderdale-evidence.png)
![Sophia case: lauderdale labor supply](screenshots/sophia-lauderdale-labor-supply.png)
![Sophia case: lauderdale ranking](screenshots/sophia-lauderdale-ranking.png)

**What they see:** Lauderdale has a score of 93.50 and current contract HPRD of 0.5850, based on nine reporting nursing homes.

> **Step 3: Apply the screening threshold**

**What they select:** Sophia raises the minimum current-quarter contract HPRD to 0.55.

**Screenshot 3:** Updated ranked counties
![Sophia case: threshold filters](screenshots/sophia-threshold-filters.png)
![Sophia case: threshold labor supply](screenshots/sophia-threshold-labor-supply.png)
![Sophia case: threshold ranking](screenshots/sophia-threshold-ranking.png)

**What they see:** Lauderdale remains in the eligible ranking, while Olmsted no longer appears.

> **Step 4: Review the shortlist**

**What they select:** Sophia scrolls to her shortlist containing both counties.

**Screenshot 4:** Shortlist and eligibility results
![Sophia case: shortlist eligibility](screenshots/sophia-shortlist-eligibility.png)

**What they see:** Olmsted is marked ineligible because its HPRD of 0.5356 is below 0.55. Lauderdale remains eligible.

## 4. Reading the result for their decision

> **Enough:** an answer to each question below, each backed by evidence: a number from the
> data, a rule, a source, or a check you ran.

<!-- Handout 11.1 gives the questions. Questions 1-3 are answered here; question 4 (better off
     than with the alternatives, and what not to use the app for) is part 5. The fourth prompt
     below asks how the person could misread the result, which part 5 then rules out. Handout 11.5 lists nine kinds of number that answer a
     different question: 1 one row per what, 2 which rows belong, 3 the real thing or a stand-in,
     4 a total or a rate, 5 which dates belong, 6 share of whom, 7 same mix, 8 were the groups
     alike before, 9 could it be luck. If a number the person relies on is one of these, name
     the kind, show the evidence, such as the line of code or a count from the data, and say
     what the right number is. For a rate from a small group (kind 9), say how many rows
     stand behind it. Then check whether it holds: compare it with the overall rate, or split
     the data by year. Or say that there are too few rows to tell. Codex can find the code
     behind a number and compute another
     version in a file you run; paste its code and output in the box. -->

**Does the number measure what this person cares about?** Partially. Sophia wants to identify counties with potential demand for contract nursing staff. The app measures existing contract staffing hours per resident day (HPRD), which is a useful indicator of contract staffing use but not a direct measure of unmet demand (Kind 3: a stand-in). Olmsted has a higher opportunity score (96.09) than Lauderdale (93.50), but its current HPRD of 0.5356 falls below Sophia's selected threshold of 0.55. Lauderdale meets the threshold at 0.585. This supports prioritizing Lauderdale under her screening rule, but does not prove it has more unfilled staffing positions.

**Who is in the rows, and who is not?** The app uses CMS Payroll-Based Journal (PBJ) data from CY2025Q1 and CY2026Q1. Olmsted has 8 reporting nursing homes and Lauderdale has 9. The app shows 720/720 valid observed facility-days for Olmsted and 810/810 for Lauderdale in each quarter, with no excluded days. However, the PBJ public-use data exclude certain facilities with incomplete or abnormal staffing reports, and do not cover nursing facilities outside the reporting population (Source 1). Therefore, the comparison represents the reporting facilities in the dataset rather than every possible staffing customer.

**What outside the data matters to this decision?** Sophia also needs information about current nursing vacancies, agency contract opportunities, local labor costs, and whether facilities are willing to hire outside staffing agencies. The dashboard includes May 2025 occupational wage and employment estimates, but these are based on broader labor areas rather than individual counties. For example, Olmsted uses the Rochester, MN labor area, while Lauderdale uses the Lower East Mississippi nonmetropolitan area. These estimates cannot establish the exact number of nurses available in either county (Source 2).

**What could they wrongly conclude from it?** Sophia might assume that Olmsted is the better opportunity simply because its overall score is higher. However, it fails her current-quarter HPRD requirement and is marked ineligible in the shortlist. She might also interpret Lauderdale's higher HPRD as proof of greater unmet staffing demand. In reality, the number measures contract staffing already used, not vacancies or future contracts. The dashboard should guide where she investigates first, not determine where the agency should expand without additional research.

**Sources:**
- CMS — Payroll Based Journal Methodology: https://data.cms.gov/resources/payroll-based-journal-methodology
- BLS — Occupational Employment and Wage Statistics Concepts: https://www.bls.gov/opub/hom/oews/concepts.htm

## 5. The verdict: prove or break

> **Enough:** whether this person is better off with the app than with the alternatives in
> part 2, the app's place among them, and what they must not use it for. Then **either**
> compelling evidence that, for this person, the app is as good as it gets with the data
> available, **or** a change request that makes it better for this case without being made
> only for this case or making other users' answers worse.

<!-- Saying plainly that the app should not be used for some decision is a finding, and counts in
     your favor. So is showing that it holds up: say what you checked and why nothing better is
     possible with the data. A change request can be a new number or view, a label, a warning,
     or removing something misleading; say whom else it affects, such as your teammates' cases
     and the app's other users, and why it does not hurt them. Paste it as it appears in
     change-requests.md, or delete the box if you prove the app. -->

**Verdict: Prove — the app is useful for Sophia's initial county screening decision.**

Sophia is better off using the Nurse Market Explorer than manually downloading and comparing CMS PBJ data. The app combines county rankings, contract HPRD, reporting-home counts, and labor market information in one place, allowing her to quickly identify potential opportunities and investigate the supporting evidence.

The comparison demonstrates why this is useful. Olmsted has a higher opportunity score of 96.09 than Lauderdale's 93.50, but it fails Sophia's minimum current-quarter contract HPRD requirement of 0.55. When she applies the filter, the app removes Olmsted from the eligible rankings while retaining it in her shortlist with the specific exclusion reason. Lauderdale remains eligible. This helps Sophia avoid choosing a county based only on its overall score.

The app should only be used to **prioritize counties for further research**, not to make final expansion or hiring decisions. Contract HPRD measures existing staffing use rather than unfilled positions, and the labor supply estimates represent broader geographic areas. Sophia still needs to investigate facility vacancies, contract opportunities, and local labor costs before committing resources.

For this initial screening decision, the app provides the relevant available indicators and makes its limitations visible. I would therefore keep the current approach rather than request a change specifically for this case. It helps Sophia narrow her options while leaving the final business decision to further investigation.
