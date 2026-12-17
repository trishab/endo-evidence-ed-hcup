# Census denominators and provisional rates

> **The denominators are current; the rates below are superseded.** They use an all-ages
> numerator, and their rising admitted rate (+16.5%) is an endpoint reading of the kind since
> withdrawn. Use `final-analysis.md`.

Pulled 2026-11-18 from the Census Bureau Population Estimates Program (PEP), national
resident population by single year of age and sex:

- 2016–2019: `nc-est2020-agesex-res.csv` (**Vintage 2020**)
- 2020–2023: `nc-est2025-agesex-res.csv` (**Vintage 2025**)

<https://www.census.gov/programs-surveys/popest.html>

Files: `data/reference/census-denominators-women.csv` (denominators), `data/processed/endo-ed-rates.csv` (rates).

## Denominators — US women

| Year | Vintage | 18–44 | 45–64 | 15–49 |
|---|---|---|---|---|
| 2016 | V2020 | 57,434,921 | 43,068,581 | 74,185,546 |
| 2017 | V2020 | 57,684,778 | 43,065,374 | 74,410,042 |
| 2018 | V2020 | 57,990,475 | 42,902,821 | 74,583,054 |
| 2019 | V2020 | 58,266,188 | 42,636,262 | 74,686,630 |
| 2020 | V2025 | 58,954,915 | 42,985,128 | 75,414,267 |
| 2021 | V2025 | 59,146,587 | 42,599,893 | 75,371,922 |
| 2022 | V2025 | 59,679,709 | 42,272,657 | 75,928,053 |
| 2023 | V2025 | 60,368,909 | 42,039,323 | 76,785,509 |

15–49 is included because it is the WHO/clinical reproductive-age band. HCUP's canned age
bands force 18–44 for the numerator, so **use 18–44** and note the mismatch rather than
mixing bands.

**Vintage discontinuity.** Vintage 2025 only reaches back to 2020, so 2016–2019 must come
from Vintage 2020. Measured on the overlap year: 2020 women 18–44 is 58,406,670 in V2020
vs 58,954,915 in V2025, **+0.94%**. That creates a small artificial step between 2019 and
2020. It is well inside the ~6–7% relative standard error on the visit estimates, so it
does not affect conclusions — but state it in the methods note.

## Provisional rates — READ THE CAVEAT

**The numerator is not yet age/sex filtered.** The Query A pulls are unrestricted: all
ages, both sexes. Dividing them by women 18–44 produces an **upper bound**, not a rate.
Every figure below is provisional until Query A is re-run with female, 18–44.

| Year | Total visits | Per 100k | Admitted | Admitted per 100k | Admitted share |
|---|---|---|---|---|---|
| 2016 | 73,862 | 128.6 | 15,447 | 26.9 | 20.9% |
| 2017 | 73,125 | 126.8 | 16,194 | 28.1 | 22.1% |
| 2018 | 78,391 | 135.2 | 16,507 | 28.5 | 21.1% |
| 2019 | 77,388 | 132.8 | 17,094 | 29.3 | 22.1% |
| 2020 | 71,722 | 121.7 | 17,740 | 30.1 | 24.7% |
| 2021 | 67,871 | 114.8 | 17,307 | 29.3 | 25.5% |
| 2022 | 69,245 | 116.0 | 17,489 | 29.3 | 25.3% |
| 2023 | 73,902 | 122.4 | 18,916 | 31.3 | 25.6% |

## What the denominators change

**Flat counts are a falling rate.** Total endometriosis ED visits were 73,862 in 2016 and
73,902 in 2023 — **+0.1%, indistinguishable from flat**. But the population of women
18–44 grew **+5.1%** over the same period. So:

- **Overall ED rate: −4.8%** (128.6 → 122.4 per 100,000)
- **Admitted-via-ED rate: +16.5%** (26.9 → 31.3 per 100,000)

This sharpens the Query A finding and changes its direction. The story is not "endo ED
visits are rising." It is:

> **Fewer women with endometriosis are going to the ED per capita, but a rising share of
> those who go are sick enough to be admitted.**

That is a more specific and more defensible claim than a raw count trend, and it is only
visible once the denominator is applied.

**The competing explanations from `notes/query-a-results.md` still apply** and are not resolved
by this: worse disease, better inpatient coding, or outpatient substitution. The rate
data is consistent with all three. Outpatient substitution in particular would produce
exactly this pattern — milder cases moving to urgent care and telehealth, leaving a
sicker residual. Do not assert worsening disease.

## Next step

Re-run Query A in HCUPnet with **sex = female** and **age 18–44**, both treat-and-release
and admitted, all-listed, 2016–2023. Send the export and these become real rates in a
few minutes. Expect the filtered numerator to come in **below** the unrestricted one, so
every rate above should fall.
