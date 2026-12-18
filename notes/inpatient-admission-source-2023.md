# Inpatient stays for endometriosis by admission source, 2023

> **Status: current, and out of scope for the main analysis.**
>
> This pull is from the National Inpatient Sample (NIS), a different database from NEDS,
> and it counts **principal** diagnosis, not all-listed. It is not comparable with the ED
> series in this repository. It is kept to answer one question: what a hospital stay for
> endometriosis costs, and how many of those stays start in the ED.

Source: HCUPnet, **Inpatient Setting**, National Inpatient — Diagnoses and Procedures,
Cross-Sectional view. 2023, CCSR `GEN019`, **principal diagnosis**, Characteristic =
Admission Source. All ages, both sexes (the tool allows one characteristic per query, so
there is no age or sex restriction). Read from the screen on 2026-12-18, with standard
errors; the tool's own export was not downloaded. Data:
`data/cross-sections-2023/inpatient-admission-source-2023.csv`.

## What it says

Estimate (95% CI, as estimate ± 1.96 × SE).

| Measure | Admitted from the ED | Not admitted from the ED |
|---|---|---|
| Stays | **1,705** (1,503 to 1,907) | **6,645** (5,661 to 7,629) |
| Share of stays | 20.4% (17.5 to 23.3) | 79.6% (76.7 to 82.5) |
| Average hospital cost per stay | $15,341 (14,065 to 16,617) | $19,786 (18,730 to 20,842) |
| Average hospital charges per stay | $75,887 (68,016 to 83,758) | $83,424 (76,221 to 90,627) |
| Average length of stay, days | 3.8 (3.4 to 4.2) | 2.3 (2.1 to 2.5) |
| Aggregate hospital cost | $26.2M (22.4M to 29.9M) | $131.5M (110.8M to 152.1M) |

Total: 8,350 stays, about $158M in hospital costs.

Differences, ED route minus non-ED route, treating the two estimates as independent:

- Average cost: −$4,445 (95% CI −6,102 to −2,788), _p_ < 0.0001.
- Length of stay: +1.5 days (95% CI +1.1 to +1.9), _p_ < 0.0001.
- Average charges: −$7,537 (95% CI −18,207 to +3,133), _p_ = 0.17. Not significant.

## Three readings

**1. Most stays for endometriosis are not ED admissions.** Four in five do not come
through the ED. The $19,331 average cost in `findings-2026-11-18.md` (NRD, 18–44) is
therefore mostly the cost of stays that did not start in the ED (planned admissions and
transfers; the tool does not separate them). Do not attach it to ED admissions.

**2. ED-route stays cost less per stay and last longer.** That is consistent with pain
or complication management more than elective surgery, but this tool does not report
procedures, so that is a reading, not a result.

**3. Most ED admissions in the main analysis are not admissions _for_ endometriosis.**
NEDS 2023 has 18,916 ED visits ending in admission with endometriosis anywhere on the
record (all ages, female; `ed-admitted-by-sex-2023.csv`). Only about 1,705 inpatient stays
have it as the principal diagnosis and came through the ED: roughly one in eleven. The two
figures come from different samples, so the ratio is rough. This data cannot price the
other ten in eleven, and cannot say whether endometriosis contributed to them.

## Limits

- All ages and both sexes; not restricted to women 18–44.
- Principal diagnosis only. The main analysis uses all-listed.
- "Cost" is the hospital's estimated cost (charges × cost-to-charge ratio). It is not
  what an insurer pays and excludes physician fees.
- One year. No trend.
- Never multiply these costs by NEDS visit counts.
