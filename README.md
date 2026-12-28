# Endometriosis in the US emergency department, 2016–2023

An open reanalysis of emergency department utilisation for endometriosis and related
gynecologic conditions, built entirely from the **free** public HCUPnet tool — no data
purchase, no restricted-use agreement, reproducible from the exports and
the [analysis script](analysis/trends.py) in this repo.

It is also, deliberately, a record of **what did not hold up**. Two findings that looked
strong were withdrawn after further testing. Both withdrawals are documented below and in
the spec, with the evidence that killed them. If you only want the headline, skip to
[What holds](#what-holds).

---

## What holds

Women aged 18–44, all-listed diagnoses, CCSR category `GEN019` as applied by HCUPnet, weighted national estimates.

| Finding | Evidence |
|---|---|
| **The treat-and-release ED rate for endometriosis dropped around 2020 and has not recovered** | Mean **86.9 per 100,000 women 18–44 in 2016–19, 72.2 in 2020–23**: −14.7 (95% CI −21.0 to −8.4), _p_ < 0.0001. No trend detected within either period (_p_ = 0.99, 0.72) |
| **The share of visits ending in hospital admission rose with it** | Mean **18.7% → 22.6%**: +3.9 points (95% CI 2.1 to 5.6), _p_ < 0.0001. No trend detected within either period (_p_ = 0.58, 0.65) |
| **No significant change was detected in the admitted rate** | +0.27 per 100,000 per year (95% CI −0.06 to +0.60), _p_ = 0.11. The interval does not rule out a modest rise, and the result depends on the test ([below](#statistical-method)) |
| **Expanding the endometriosis code set produced no detectable change in how often it is recorded** | On 1 Oct 2022 ICD-10-CM N80 went from **9 billable codes to 138**. Menstrual-disorder visits per endometriosis visit: 4.87× (2016) → 4.52× (2023). 2022 to 2023, across the boundary: −0.00 (95% CI −0.73 to +0.73). That rules out a large shift, not one of up to about 16%, and 2023 is the only full year after the change |
| **The rise in admitted share is not seen when endometriosis is the principal diagnosis** | All ages, principal diagnosis only: admitted share **13.8% in 2016–19, 13.7% in 2020–23**: −0.1 points (95% CI −1.7 to +1.5), _p_ = 0.87. Endometriosis was the principal diagnosis in 13.2% of the admitted visits that carried it in 2016, and 9.3% in 2023 |
| **Visits with endometriosis as the principal diagnosis fell after 2019, then returned to their 2016 level in 2023** | All ages, treat-and-release: mean 12,080 a year in 2016–19, 10,819 in 2020–23 (−10.4%). Then 10,491 (2022) → 12,465 (2023): +1,974 (95% CI +559 to +3,389), _p_ = 0.006. 2023 is the first full year of the expanded code set, so an effect on which diagnosis is listed first cannot be ruled out, but the comparison below makes one unnecessary |
| **A condition with no coding change rose in 2023 too** | Benign ovarian cyst, all ages, principal diagnosis, treat-and-release: 280,624 (2022) → 313,263 (2023): +32,639 (95% CI +8,438 to +56,840), _p_ = 0.008. Endometriosis visits per 100 ovarian-cyst visits: 3.74 (2022) → 3.98 (2023): +0.24 (95% CI −0.33 to +0.81). Its admitted share also rose only where it is a secondary diagnosis: all-listed 8.3% → 9.1%, principal 2.2% → 2.1%. One comparison condition, chosen after the fact ([`notes/ovarian-cyst-comparison.md`](notes/ovarian-cyst-comparison.md)) |
| **The rising admitted share is _not_ specific to endometriosis, and has not been shown to be specific to gynecology** | It rose in all three gynecologic categories, whichever test is used. For abdominal pain (3.2% → 3.7%) the evidence is weaker and [depends on the test](#statistical-method) (_p_ = 0.002 or 0.065), but its trend does not differ significantly from endometriosis's (_p_ = 0.16). The admitted _rate_ shows no significant rise in any gynecologic category. Endometriosis and abdominal pain do differ on the admitted-rate trend (_p_ = 0.013), but abdominal pain covers both sexes |

Read together: treat-and-release visits dropped around 2020, admissions did not drop with
them, and so admitted visits became a larger share of what remains. That is consistent with
milder cases leaving the ED, but these data cannot show it directly. The admitted _count_ did
rise, 11,078 → 13,370 (+21%, _p_ = 0.011), while the population of women 18–44 grew 5%. And
fifteen times more vocabulary for the disease produced no detectable change in how often it
is recorded.

**These are visits by women who have endometriosis on the record, not only visits made for
it.** A check added on 23 Dec 2026 counted visits with endometriosis as the principal
diagnosis. On that definition the admitted share is flat at about 14%, and treat-and-release
visits were back at their 2016 level in 2023. So the rising admitted share comes from visits
where endometriosis is a secondary diagnosis: admissions for other conditions in women who
have it recorded, or more complete recording in admitted patients. It is not evidence that
visits made for endometriosis became more likely to end in admission. The principal-diagnosis
figures cover all ages and are counts, so their level is not comparable with the rows above;
see [`analysis/principal_sensitivity.py`](analysis/principal_sensitivity.py).

The 2016–19 / 2020–23 split was chosen after seeing the data, so read it as a description of
the shape, not a pre-specified test. A straight line through all eight years also gives a
significant decline (−2.87 per 100,000 per year, _p_ = 0.0001; −2.69, _p_ = 0.0002 excluding
2020–21), but it implies a steady fall that neither period shows. The change of Census vintage
between 2019 and 2020 lowers rates by about 1%, a small part of the 17% drop.

## What was withdrawn

**1. "Admissions rose ~15%."** An endpoint-to-endpoint reading of the admitted rate
(19.3 → 22.1 per 100,000). When HCUPnet's own standard errors were attached, every year's
confidence interval overlapped every other, and the weighted trend gave _p_ = 0.11. The
*share* rose; a rise in the *rate* was not established. Withdrawn 16 Dec 2026.

**2. The access gradient.** Endometriosis ED visits skew toward private coverage
(1.38× vs menstrual disorders), higher-income ZIPs (0.72× in the lowest income band) and
metropolitan residence. Three measures, same direction — it looked robust. Then the age
composition was measured:

| Age band | Endometriosis | Menstrual disorders |
|---|---|---|
| 1–17 | **1.13%** | **14.18%** |
| 18–44 | 80.72% | 76.26% |
| 45–64 | 16.37% | 9.47% |
| 65–84 | 1.69% | 0.07% |

A **twelvefold difference in adolescent share**. Adolescents skew Medicaid/CHIP; older
adults carry employer-private and Medicare. An entirely innocent age story reproduces the
*sign* of the whole gradient. HCUPnet permits only one characteristic per query and cannot
cross age with payer, so it cannot be standardised away here. The finding is **not
retracted — it is unresolved**, and resolving it needs the purchased NEDS year-files.

The decision rule for this was written into the spec (§12) *before* the age data was seen.

---

## Reproducing it

Everything needed is here. No account, no purchase.

```bash
python3 analysis/check.py
```

That one command rebuilds the merged table from the raw exports, recomputes every figure
quoted in this README and in `final-analysis.md`, and fails if any of them disagree. It needs
`openpyxl` to read the raw exports (`pip3 install openpyxl`); everything else is standard
library.

- `sources/hcupnet-exports/` — the 16 raw HCUPnet Excel exports, named `age-<year>-<visit_type>.xlsx`. Each carries all four CCSR categories crossed with Patient Age Group, with standard errors.
- `data/processed/age-composition-2016-2023.{xlsx,csv}` — those 16 files merged into one tidy table, 357 rows.
- `analysis/trends.py` — recomputes every trend statistic quoted here, from that CSV and `data/reference/census-denominators-women.csv`. Standard library only.
- `analysis/cyst_comparison.py` — the ovarian-cyst comparison, from `sources/hcupnet-gen022-2016-2023.csv`, read from HCUPnet's Trends view on 26 Dec 2026 and typed in, not downloaded.
- `analysis/principal_sensitivity.py` — the principal-diagnosis check, from `sources/hcupnet-query-a-results.csv` and `sources/hcupnet-principal-admitted-2016-2023.csv`. The second file was read from HCUPnet's Trends view on 22 Dec 2026 and typed in, not downloaded.
- `analysis/check.py` — checks the repository against itself: raw exports against the merged table, derived files against the merged table, and the quoted numbers against the data.
- `hcup-ed-query-spec.md` — the full method: query design, code lists, every trap and how it was avoided.

`check.py` re-runs two validations of the merge: every cell of the merged table equals its
cell in the raw exports, and percent shares sum to 100 within every year × visit-type ×
category group. Two further checks were done by hand on 16 Dec 2026 and cannot be re-run from
this repo, because the files they used are not in it: 2023 band sums reconciled to HCUPnet's
published totals with gaps equal to the suppressed cells, and a separately downloaded export
reproduced every endometriosis cell (spec §8.2).

`check.py` checks numbers, not sentences. It cannot tell whether the words around a figure
describe it correctly.

```bash
python3 analysis/trends.py            # print
python3 analysis/trends.py --write    # also regenerate data/processed/trend-results.csv
```

### Statistical method

Trends are weighted least squares on year, weighted by 1/SE². The quoted _p_-values treat
HCUPnet's published standard errors as the known sampling error. Most regression software
instead rescales by the residual scatter by default, which here gives:

| Endometriosis, 2016–2023 | Known SE (quoted) | Residual-scaled |
|---|---|---|
| Treat-and-release rate | 0.0001 | 0.0095 |
| Admitted rate | **0.11** | **0.044** |
| Admitted share | < 0.0001 | 0.0011 |

Period means (2016–19 and 2020–23) are inverse-variance weighted in the same way, not simple
averages. It matters most for principal-diagnosis treat-and-release visits: 12,080 and 10,819
weighted (−10.4%), 12,085 and 10,988 unweighted (−9.1%).

Of these three, only the admitted rate changes conclusion. The known-SE test is preferred because
the yearly points scatter _less_ than their own survey errors (χ²/df = 0.40), so rescaling
shrinks the standard error below what the survey supports. Both are reported so a reader can
disagree.

Among the comparison categories, the abdominal pain results also depend on the test: the
admitted share (_p_ = 0.002 known-SE, 0.065 rescaled) and the admitted rate (0.044, 0.056).
For the share, the yearly points scatter _more_ than their survey errors (χ²/df = 1.88), so
the known-SE test may overstate the evidence. Do not cite it as an established rise.

## Charts

Self-contained HTML — no build step, no network. Open in a browser. Each has a hover layer,
a full data table, light and dark modes, and its caveats printed inside the plot area so a
screenshot cannot shed them.

| | |
|---|---|
| `charts/chart1-ed-rate-trend.html` | The rate, with 95% confidence ribbons, and the admitted share |
| `charts/chart2-gap-and-ratio.html` | The pain pool and the flat ratio across the Oct 2022 code expansion |
| `charts/chart3-access-gradient.html` | The access gradient and the age block that undermines it |

## Repository layout

```
README.md                     you are here
CITATION.cff                  how to cite this repository
hcup-ed-query-spec.md         METHOD OF RECORD — query design, traps, decisions, limitations
final-analysis.md             RESULTS OF RECORD — what holds and what was withdrawn

analysis/trends.py            recomputes every trend statistic (standard library only)
analysis/principal_sensitivity.py   principal-diagnosis check (all ages)
analysis/cyst_comparison.py         benign ovarian cyst as a comparison condition (all ages)
analysis/check.py             checks raw exports, derived files and quoted numbers against each other
charts/                       three self-contained HTML charts

data/processed/               analysis-ready tables
  age-composition-2016-2023.{xlsx,csv}   the 16 exports merged, 357 rows, with SEs
  trend-results.csv                      output of analysis/trends.py
  *-series.csv                           the headline year-by-year series
data/cross-sections-2023/     single-year cuts: payer, income, urban/rural, age, sex
data/reference/               lookup tables: CCSR, ICD-10 N80, Census denominators

notes/                        dated working notes — see notes/README.md for the status of each
sources/                      raw HCUPnet exports, unmodified (provenance)
```

**Precedence.** Where anything disagrees, `hcup-ed-query-spec.md` wins on method and
`final-analysis.md` wins on results. Everything in `notes/` is a dated working document
and carries a status header saying whether it still stands — read that header first. The
notes are kept rather than deleted so the reasoning, including the reasoning that turned
out to be wrong, stays auditable.

---

## How to cite this repository

> Black T. _Endometriosis in the US emergency department, 2016–2023: an open reanalysis from
> HCUPnet._ Version 1.1.3, 2026. Zenodo. https://doi.org/10.5281/zenodo.25585106

Each release is archived on Zenodo. The DOI above is for version 1.1.3. To cite the project
whatever its version, use https://doi.org/10.5281/zenodo.25585105, which always resolves to the
latest release. The source is at https://github.com/trishab/endo-evidence-ed-hcup.

Machine-readable details are in [`CITATION.cff`](CITATION.cff); GitHub's "Cite this
repository" button reads it. Cite the tagged version you used, and cite HCUPnet as well, as
set out below.

## Data source and required citation

> **Suggested Citation:** HCUPnet, Healthcare Cost and Utilization Project. Agency for
> Healthcare Research and Quality, Rockville, MD. https://datatools.ahrq.gov/hcupnet.
>
> **Source:** Weighted national estimates from HCUP Nationwide Emergency Department Sample
> (NEDS), Agency for Healthcare Research and Quality (AHRQ), based on data collected by
> individual State Partners and provided to AHRQ.

Population denominators are from the US Census Bureau Population Estimates Program
(Vintage 2020 for 2016–2019, Vintage 2025 for 2020–2023).

## Limitations — read before quoting anything

- **These are visits, not people.** NEDS has no patient linkage. A woman with six visits is six visits.
- **All-listed, not principal.** A visit counts if endometriosis appears in any diagnosis field. Most of these visits, and about nine in ten of the admitted ones, were not coded as being for endometriosis.
- **"Endometriosis" here includes adenomyosis.** `GEN019` holds every N80 code, including `N80.0-` (endometriosis of the uterus; `N80.03` adenomyosis of the uterus since October 2022). HCUPnet cannot query below the category, so nothing here is a finding about adenomyosis on its own.
- **Every count is a floor.** Only women already carrying the diagnosis are counted. The undiagnosed are, by construction, invisible.
- **Nothing is age-standardised.** HCUPnet allows one characteristic per query. This is a structural limit of the free tool, not an oversight.
- **2020–21 is not trend.** ED volumes collapsed across all causes.
- **Two coding breaks matter.** ICD-9 → ICD-10 (Oct 2015, before this window — pre-2016 counts use `617.x` and must never be spliced on) and the FY2023 N80 expansion (Oct 2022).
- **The CCSR version varies by year.** HCUPnet built 2016–2019 with CCSR v2021.2, 2020 with v2022.1 and 2021 with v2023.1, and does not state the version for 2022–2023. `GEN019` holds every N80 code valid at the time, and nothing else, in each of those versions ([`notes/ccsr-version-check.md`](notes/ccsr-version-check.md)).
- **`GEN023` is excluded.** The menopausal-disorders series is defective: 97,268 → 360,753 → 490,541 → 31,240 across 2018–2021.
- **`SYM006` covers both sexes** (~65% female among treat-and-release visits, from sex exports not kept in this repo) and cannot go on a per-100,000-women axis.
- **Age cells are not split by sex.** The 18–44 counts are by age only. The three gynecologic categories are 100% female in the 2023 admitted-visit sex cut, the only sex export kept here.
- **This is not medical advice**, and nothing here describes any individual patient.

## Contributing

Corrections are more welcome than agreement. If a number here is wrong, open an issue with
the file and line — the raw exports are in the repo, so any claim can be checked against
its source. Replication attempts, alternative specifications and methodological objections
are all in scope.

Particularly wanted: anyone with access to purchased NEDS year-files who can cross age with
payer and settle whether the access gradient is real.
