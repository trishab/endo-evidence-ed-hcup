# Endometriosis ED utilization, women 18–44, 2016–2023 — final

Sixteen HCUPnet cross-sectional exports by patient age group (`sources/hcupnet-exports/`),
both dispositions, all eight years. Rates use Census PEP women 18–44. The exports are not
split by sex; see "Scope and limits".
Data: `data/processed/endo-women-18-44-full-series.csv`, `data/processed/tr-women-18-44-series.csv`.
Trend statistics: `analysis/trends.py`, output in `data/processed/trend-results.csv`.

> **Corrected 16 Dec 2026.** Earlier versions of this file claimed the admitted rate rose
> ~15% and called it defensible. That was an endpoint-to-endpoint reading that does not
> survive its confidence intervals, and it is withdrawn (spec §10.1).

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
| Admitted rate | 19.3 → 22.1; **trend not significant** (_p_ = 0.11) |
| Admitted share | **+5.1 pp** (18.0% → 23.1%) |

These are endpoint comparisons. The shape between them matters more:

| | 2016–19 mean | 2020–23 mean | Change (95% CI) | Trend within each period |
|---|---|---|---|---|
| Treat-and-release / 100k | 86.9 | 72.2 | −14.7 (−21.0 to −8.4) | none detected (_p_ = 0.99, 0.72) |
| Admitted / 100k | 20.0 | 21.1 | +1.0 (−0.5 to +2.6) | none detected (_p_ = 0.41, 0.64) |
| Admitted share | 18.7% | 22.6% | +3.9 pp (+2.1 to +5.6) | none detected (_p_ = 0.58, 0.65) |

**Treat-and-release dropped around 2020 and has not recovered; admissions did not drop with
it.** That is a step, not a steady decline. The split was chosen after seeing the data, so it
describes the shape rather than testing a prior hypothesis.

## Control: is any of this specific to endometriosis?

Ages 18–44, 2016–2023, weighted trends:

| Category | Treat-and-release rate, 2016 → 2023 | Admitted rate trend | Admitted share |
|---|---|---|---|
| **Endometriosis** | −16.4% | not significant (_p_ = 0.11) | 18.0% → 23.1% (_p_ < 0.0001) |
| Menstrual disorders | −22.4% | not significant (_p_ = 0.28) | 11.3% → 15.9% (_p_ < 0.0001) |
| Other female genital | −12.7% | not significant (_p_ = 0.37) | 5.0% → 6.3% (_p_ = 0.0001) |
| Abdominal pain* | −16.5% | borderline fall (_p_ = 0.044; 0.056†) | 3.2% → 3.7%, not established (_p_ = 0.002; 0.065†) |

\* both sexes; 64.7–66.6% female across all years, all ages, treat-and-release. That range
comes from sex exports that are not in this repository, so it cannot be re-checked here. Its
treat-and-release change is per 100,000 women; its trends use HCUPnet's both-sex rates.

† Under the alternative, residual-scaled test. Shown where the two tests disagree at 0.05,
except for the endometriosis admitted rate (0.044 under the alternative), which is covered in
the README's "Statistical method" section.

**The pattern is not specific to endometriosis, and has not been shown to be specific to
gynecology.** Treat-and-release fell in all four categories. The admitted share rose in all
three gynecologic categories under both tests. For abdominal pain the evidence of a rise is
weaker: its yearly points scatter more than their survey errors (χ²/df = 1.88), and the result
does not hold at 0.05 under the alternative test.

**Abdominal pain differs significantly from endometriosis on one measure only.** Its admitted-rate trend is lower than
endometriosis's (_p_ = 0.013), but its own fall is borderline (_p_ = 0.056 under the
alternative test), it includes men, and the difference in admitted-_share_ trend is not
significant (_p_ = 0.16). Treat it as a lead, not a result.

## What can be claimed

**Defensible:**

> Among women aged 18–44, treat-and-release emergency department visits with an endometriosis
> diagnosis
> averaged 86.9 per 100,000 in 2016–19 and 72.2 in 2020–23, with no recovery by 2023. No
> significant change was detected in the rate of visits ending in hospital admission, so
> the share admitted rose from 18.7% to 22.6%. The admitted share also rose for other
> gynecologic conditions; for abdominal pain, the evidence of a rise was weaker. When
> endometriosis is the principal diagnosis, the admitted share did not rise.

Every endometriosis number is age-restricted and denominator-matched, and the category is
100% female in the one sex cut available (2023, admitted visits).

**Not defensible:** that the admitted rate rose ~15%; that it is proven unchanged (the 95%
interval runs from −0.06 to +0.60 per 100,000 per year); that endometriosis is worsening;
that visits made for endometriosis became more likely to end in admission (see
[the principal-diagnosis check](#sensitivity-principal-diagnosis)); that this is unique to endometriosis or to gynecology; that the abdominal pain share is
established to have risen; that it demonstrates failures of outpatient endometriosis care
specifically.

**Three live explanations**, none excluded by this data:
1. **Outpatient substitution.** Lower-acuity visits moved to telehealth and urgent care
   after 2020 and did not come back, leaving a sicker residual presenting to EDs.
   Consistent with the treat-and-release collapse.
2. **Admission-threshold change.** EDs became more willing to admit gynecologic cases, or
   boarding and triage practices changed post-COVID.
3. **Coding intensity.** All-listed capture means admitted patients generate more
   diagnosis fields; some of the rise in admitted share may be better recording rather than
   more admissions.

Explanation 3 cannot be separated from 1 and 2 in this data. State the finding; name the
explanations; do not pick one.

## The diagnostic-capture null

Menstrual-disorder to endometriosis ED visits, women 18–44: **4.87 : 1 (2016) →
4.52 : 1 (2023)**. Essentially flat, with the FY2023 code expansion — 9 billable `N80`
codes to 138, effective October 2022 — producing no detectable change (4.52 → 4.52).

A predicted effect, a pre-specified comparison, and a null. **Expanding the code set produced
no detectable change in how often endometriosis is recorded relative to menstrual disorders.**

That is not proof of no effect. The 2022 → 2023 change is −0.00 with a 95% interval of −0.73
to +0.73, so a shift of up to about 16% in either direction could go undetected. 2023 is also
the only full year after the expansion, and 2022 already contains one quarter of it.

## Sensitivity: principal diagnosis

Added 23 Dec 2026. Everything above counts a visit if endometriosis appears in any diagnosis
field. This section counts only visits with endometriosis as the principal (first-listed)
diagnosis. HCUPnet's trend tables are not age-restricted, so these are **all ages, counts not
rates**, and their level is not comparable with the series above.

| Year | Principal, treat-and-release | Principal, admitted | Principal admitted share | Principal as % of all-listed admitted |
|---|---|---|---|---|
| 2016 | 12,624 | 2,039 | 13.9% | 13.2% |
| 2017 | 11,720 | 2,060 | 14.9% | 12.7% |
| 2018 | 12,116 | 1,901 | 13.6% | 11.5% |
| 2019 | 11,880 | 1,815 | 13.3% | 10.6% |
| 2020 | 10,631 | 1,813 | 14.6% | 10.2% |
| 2021 | 10,367 | 1,635 | 13.6% | 9.4% |
| 2022 | 10,491 | 1,779 | 14.5% | 10.2% |
| 2023 | 12,465 | 1,755 | 12.3% | 9.3% |

**The admitted share did not rise.** It averaged 13.8% in 2016–19 and 13.7% in 2020–23:
−0.1 points (95% CI −1.7 to +1.5), _p_ = 0.87. Admitted visits averaged 1,940 and 1,738:
−201 (95% CI −426 to +24), _p_ = 0.08.

**Treat-and-release visits fell by a similar proportion, then recovered.** Mean 12,080 in
2016–19 and 10,819 in 2020–23 (−10.4%; all-listed, all ages: −11.3%). These are
inverse-variance weighted means, like every period mean here; the simple averages are 12,085
and 10,988 (−9.1%), because 2023, the highest year of the second period, also has the
largest standard error. Then 10,491 in 2022
to 12,465 in 2023: +1,974 (95% CI +559 to +3,389), _p_ = 0.006, which is not distinguishable
from 2016 (−159; 95% CI −1,694 to +1,376).

What this changes:

- The rising admitted share is confined to visits where endometriosis is a secondary
  diagnosis. It reflects admissions for other conditions in women who have endometriosis
  recorded, or more complete recording in admitted patients. This strengthens explanation 3
  above without excluding 1 or 2.
- "No recovery by 2023" holds for all-listed visits at ages 18–44. It does not hold for
  principal-diagnosis visits.
- The 2023 rise in principal-diagnosis visits came in the first full year of the expanded
  `N80` code set. It may be a real recovery, or the new site-specific codes may be listed
  first more often. The ratio in the section above measures how often endometriosis is
  recorded at all and would not detect a change in diagnosis order. The comparison below
  favours a real recovery without excluding the other.

Limits: one year is not a trend; the series is all ages; the comparison was added after the
main analysis; the admitted figures were read from HCUPnet's Trends view on 22 Dec 2026 and
typed into `sources/hcupnet-principal-admitted-2016-2023.csv`, not downloaded. Recomputed by
`analysis/principal_sensitivity.py`.

## Comparison condition: benign ovarian cyst

Added 26 Dec 2026. Benign ovarian cyst (`GEN022`) holds the same codes in every CCSR
version HCUPnet names, so it shows a gynecologic series across October 2022 with no coding
change. All ages, counts not rates.

- **It rose in 2023 as well.** Principal diagnosis, treat-and-release:
  280,624 (2022) → 313,263 (2023): +32,639 (95% CI +8,438 to +56,840), _p_ = 0.008.
  Endometriosis visits per 100 ovarian-cyst visits: 3.74 (2022) → 3.98 (2023): +0.24 (95% CI −0.33 to +0.81).
- **Both are back within their 2016–19 range.** 2023 against the 2016–19 mean:
  endometriosis +3.2%, ovarian cyst −2.6%, neither distinguishable from zero.
- **Its admitted share shows the same shape.** All-listed 8.3% → 9.1%: +0.8 points (95% CI
  +0.2 to +1.4). Principal 2.2% → 2.1%. For endometriosis at all ages the all-listed share
  went 21.5% → 25.3%: +3.7 points (95% CI +1.8 to +5.7).

What this changes: the 2023 rise in visits made for endometriosis reads as a return to the
pre-2020 level shared with another gynecologic condition, and does not need a coding
explanation. The rise in admitted share among secondary-diagnosis visits is larger for
endometriosis but is not confined to it, which fits more complete recording in admitted
patients or a sicker mix, and this data cannot separate those.

Limits: one comparison condition, chosen after the endometriosis result was known; one
year; figures read from HCUPnet's Trends view and typed into
`sources/hcupnet-gen022-2016-2023.csv`. Recomputed by `analysis/cyst_comparison.py`. The
reasoning for a reader who prices or plans care is in
[`notes/ovarian-cyst-comparison.md`](notes/ovarian-cyst-comparison.md).

## Scope and limits

- **Visits, not people.** No patient linkage in NEDS. A woman with six ED visits is six
  visits. The per-person question needs SEDD plus revisit variables (spec §1).
- **Diagnosed population only.** Every count is a floor.
- **2015 excluded** by AHRQ (ICD-9→ICD-10 transition); series begins 2016.
- **`GEN023` excluded** — classification artifact, see `notes/findings-2026-11-18.md` §4.
- **Weighted estimates.** Standard errors are in the source CSVs; relative SE on the
  treat-and-release series runs 5–7%. Report intervals, not point estimates alone.
- **Age cells are not split by sex.** HCUPnet allows one characteristic per query, so the
  18–44 counts include any male records. For the three gynecologic categories that is
  negligible: each is 100% female in the 2023 admitted-visit sex cut
  (`data/cross-sections-2023/ed-admitted-by-sex-2023.csv`), the only sex export kept here.
- **The insurance gradient is unresolved.** Treat-and-release payer data was pulled later
  (`notes/tr-payer-2023.md`), but the gradient is confounded by age and is not a finding here
  (spec §8.2).

## Deliverables

| File | Contents |
|---|---|
| `data/processed/endo-women-18-44-full-series.csv` | The headline series |
| `data/processed/trend-results.csv` | Every trend statistic, from `analysis/trends.py` |
| `data/processed/tr-women-18-44-series.csv` | Treat-and-release, all 4 categories |
| `data/processed/ed-2023-age18-44-complete.csv` | 2023 cross-section |
| `data/reference/census-denominators-women.csv` | Denominators, PEP vintages noted |
| `data/reference/icd10-n80-codes.csv` | All 178 N80 codes, verified |
| `data/reference/icd10-pain-comparison-codes.csv` | Comparison codes with validity windows |
| `data/reference/ccsr-categories-of-interest.csv` | CCSR mapping |
