# Endometriosis ED utilization, women 18–44, 2016–2023 — final

Thirty HCUPnet cross-sectional exports, fully age- and sex-resolved, both dispositions,
all eight years. Rates use Census PEP women 18–44.
Data: `endo-women-18-44-full-series.csv`, `tr-women-18-44-series.csv`.

## The complete series

| Year | Treat & release | Admitted | Total | Rate / 100k | Admitted share |
|---|---|---|---|---|---|
| 2016 | 50,485 | 11,078 | 61,563 | **107.2** | 18.0% |
| 2017 | 48,483 | 11,659 | 60,142 | 104.3 | 19.4% |
| 2018 | 51,748 | 11,556 | 63,304 | 109.2 | 18.3% |
| 2019 | 50,337 | 12,103 | 62,440 | 107.2 | 19.4% |
| 2020 | 44,687 | 12,796 | 57,483 | 97.5 | 22.3% |
| 2021 | 41,274 | 11,985 | 53,259 | 90.0 | 22.5% |
| 2022 | 42,144 | 12,177 | 54,321 | 91.0 | 22.4% |
| 2023 | 44,387 | 13,370 | 57,757 | **95.7** | **23.1%** |

| 2016 → 2023 | |
|---|---|
| Total ED rate | **−10.7%** (107.2 → 95.7) |
| Treat-and-release rate | **−16.4%** |
| **Admitted rate** | **+14.8%** (19.3 → 22.1) |
| Admitted share | **+5.1 pp** (18.0% → 23.1%) |

The two dispositions move in opposite directions. Treat-and-release falls; admissions
rise. That divergence is the structure of the whole result.

## Control: is any of this specific to endometriosis?

Rate change per 100,000 women 18–44, 2016 → 2023:

| Category | Treat-and-release | Admitted |
|---|---|---|
| **Endometriosis** | **−16.4%** | **+14.8%** |
| Menstrual disorders | −22.4% | +14.5% |
| Other female genital | −12.7% | +11.3% |
| Abdominal pain* | −16.5% | −2.7% |

\* both sexes; 64.7–66.6% female across all years.

**The pattern is not specific to endometriosis.** All three gynecologic categories show
the same signature — treat-and-release down double digits, admissions up 11–15%.
Endometriosis is the largest of the three on both measures but not by much, and
menstrual disorders is within half a percentage point on the admitted side.

**Abdominal pain is the informative exception.** Its treat-and-release rate fell as much
as endometriosis (−16.5%) but its admitted rate **fell** (−2.7%). So this is not a blanket
rise in ED admissions. Something distinguishes gynecologic presentations from general
abdominal pain over this period.

## What can be claimed

**Defensible:**

> Between 2016 and 2023, emergency department use for endometriosis among women aged
> 18–44 fell 11% overall, but the rate of ED visits ending in hospital admission rose
> 15%. Nearly one in four endometriosis ED visits now results in admission, up from
> roughly one in six. The same divergence appears across gynecologic conditions
> generally, but not for abdominal pain, where admission rates were flat.

Every number is age-restricted, sex-correct, denominator-matched and controlled.

**Not defensible:** that endometriosis is worsening; that this is unique to
endometriosis; that it demonstrates failures of outpatient endometriosis care
specifically. The controls rule out the first two and do not support the third.

**Three live explanations**, none excluded by this data:
1. **Outpatient substitution.** Lower-acuity visits moved to telehealth and urgent care
   after 2020 and did not come back, leaving a sicker residual presenting to EDs.
   Consistent with the treat-and-release collapse.
2. **Admission-threshold change.** EDs became more willing to admit gynecologic cases, or
   boarding and triage practices changed post-COVID.
3. **Coding intensity.** All-listed capture means admitted patients generate more
   diagnosis fields; some of the admitted-side rise may be better recording rather than
   more admissions.

Explanation 3 cannot be separated from 1 and 2 in this data. State the finding; name the
explanations; do not pick one.

## The diagnostic-capture null

Menstrual-disorder to endometriosis ED visits, women 18–44: **4.87 : 1 (2016) →
4.52 : 1 (2023)**. Essentially flat, with the FY2023 code expansion — 9 billable `N80`
codes to 138, effective October 2022 — producing no detectable change (4.52 → 4.52).

This is the cleanest result in the project: a predicted effect, a pre-specified
comparison, and a null. **Expanding the code set did not expand diagnosis.**

## Scope and limits

- **Visits, not people.** No patient linkage in NEDS. A woman with six ED visits is six
  visits. The per-person question needs SEDD plus revisit variables (spec §1).
- **Diagnosed population only.** Every count is a floor.
- **2015 excluded** by AHRQ (ICD-9→ICD-10 transition); series begins 2016.
- **`GEN023` excluded** — classification artifact, see `findings-2026-11-18.md` §4.
- **Weighted estimates.** Standard errors are in the source CSVs; relative SE on the
  treat-and-release series runs ~6–7%. Report intervals, not point estimates alone.
- **Payer data is 2023 and admitted-only.** The treat-and-release payer mix — 74% of
  visits — was never pulled and the insurance-gradient finding in
  `findings-2026-11-18.md` §1 rests on admitted visits alone.

## Deliverables

| File | Contents |
|---|---|
| `endo-women-18-44-full-series.csv` | The headline series |
| `tr-women-18-44-series.csv` | Treat-and-release, all 4 categories |
| `ed-2023-age18-44-complete.csv` | 2023 cross-section |
| `census-denominators-women.csv` | Denominators, PEP vintages noted |
| `icd10-n80-codes.csv` | All 178 N80 codes, verified |
| `icd10-pain-comparison-codes.csv` | Comparison codes with validity windows |
| `ccsr-categories-of-interest.csv` | CCSR mapping |
