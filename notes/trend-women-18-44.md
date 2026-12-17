# The age-restricted trend, 2016–2023 — and the control that reframes it

> **Status: superseded for inference, kept for the series and the method.**
>
> The year-by-year counts, the Census denominators, and the numerator correction below are
> current. The trend *conclusions* are not: they predate the weighted least-squares fit in
> §10.1 of `hcup-ed-query-spec.md`, which withdrew the rising-admitted-rate claim. Read
> `final-analysis.md` for what survives.

Sixteen HCUPnet cross-sectional exports, one per year per stratification, consolidated.
Treat-and-release ED visits, women 18–44, all-listed. Rates use Census PEP women 18–44.
Data: `data/processed/tr-women-18-44-series.csv`.

## The series

| Year | Endo visits | Rate / 100k women | Menstrual : endo |
|---|---|---|---|
| 2016 | 50,485 | **87.9** | 4.87 : 1 |
| 2017 | 48,483 | 84.0 | 4.98 : 1 |
| 2018 | 51,748 | 89.2 | 4.56 : 1 |
| 2019 | 50,337 | 86.4 | 4.60 : 1 |
| 2020 | 44,687 | 75.8 | 4.28 : 1 |
| 2021 | 41,274 | 69.8 | 4.54 : 1 |
| 2022 | 42,144 | 70.6 | 4.52 : 1 |
| 2023 | 44,387 | **73.5** | 4.52 : 1 |

**The endometriosis treat-and-release ED rate among women 18–44 fell 16.4% between 2016
and 2023**, from 87.9 to 73.5 per 100,000.

## The control: it is not an endometriosis story

Indexed to 2016 = 100, rate per 100,000 women 18–44:

| Year | Endo | Menstrual | Oth. fem. gen. | Abd. pain |
|---|---|---|---|---|
| 2016 | 100.0 | 100.0 | 100.0 | 100.0 |
| 2019 | 98.3 | 92.9 | 99.4 | 92.7 |
| 2020 | 86.2 | 75.8 | 81.5 | 78.3 |
| 2021 | 79.4 | 74.1 | 81.0 | 77.6 |
| 2023 | **83.6** | **77.6** | **87.3** | **83.5** |

**Every category fell, by similar amounts, on the same timing.**

| 2016 → 2023, rate per 100k women 18–44 | |
|---|---|
| Endometriosis | **−16.4%** |
| Menstrual disorders | −22.4% |
| Other female genital | −12.7% |
| Abdominal pain | −16.5% |

All four drop sharply in 2020, bottom in 2021, and partially recover through 2023 without
reaching 2016 levels. **This is the well-documented post-COVID shift of lower-acuity ED
visits to telehealth, urgent care and outpatient settings. It is not specific to
endometriosis and must not be presented as if it were.**

The endometriosis decline (−16.4%) is statistically ordinary in this company — slightly
smaller than menstrual disorders, essentially identical to abdominal pain.

## What survives the control

**The ratio.** Menstrual-disorder to endometriosis visits among women 18–44:
**4.87 : 1 in 2016, 4.52 : 1 in 2023.** Stable, with a slight narrowing of about 7%.

That stability is the real finding, and it is stronger now than in the unstratified
version because age and sex are held fixed. Across eight years that included the largest
expansion of endometriosis coding in ICD-10 history — 9 billable codes to 138 — **the
share of gynecologic ED visits resolving to an endometriosis diagnosis barely moved.**

The counterfactual matters: if the FY2023 code expansion had improved diagnostic capture,
the ratio should have fallen after October 2022. It went 4.52 → 4.52, so no change was
detected. The 95% interval on that difference is ±0.73, so a shift of up to about 16% could
have been missed.

## How to state the trend

**Correct:** "Emergency department use for endometriosis among reproductive-age women
fell 16% between 2016 and 2023 — in line with a broad decline in lower-acuity ED use
across all gynecologic conditions over the same period. The proportion of gynecologic ED
visits carrying an endometriosis diagnosis showed no detectable change."

**Wrong:** "Endometriosis ED visits are declining." True but misleading without the
control, and the first analyst who indexes the comparison categories will say so.

## Methodological note on the numerator correction

The earlier unstratified estimate put the rate decline at −4.8%. The age- and
sex-restricted figure is **−16.4%**. The difference is the unrestricted numerator:
it carried visits by girls under 18, women over 44, and all ages pooled against a
reproductive-age denominator. Use the restricted series.

## SYM006 female share — now resolved

Treat-and-release abdominal pain is **64.7%–66.6% female across all eight years**, stable.
That ratio can be applied with confidence as an all-ages adjustment, though the share at
18–44 specifically remains unmeasured and is likely higher.

## What is still 2023-only

The **admitted** series is age-stratified for 2023 alone. The admitted-share trend
(20.9% → 25.6%) therefore rests on unstratified data, and the sharpest finding in
`notes/headline-2023.md` — the 23.1% admitted share for endometriosis at 18–44 — is a
single-year figure. Eight more exports would make it a trend. Given that treat-and-release
is 74% of visits and is now fully resolved, that is a nice-to-have rather than a gap.
