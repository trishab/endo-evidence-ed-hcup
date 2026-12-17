# Urban/rural residence, treat-and-release, 2023

> **Status: the access gradient this supports was pulled from the lead paper.**
>
> Not retracted — unresolved, for the reason in §7.1 and §8.2 of `hcup-ed-query-spec.md`.
> All ages, both sexes, and not age-standardised; HCUPnet cannot cross two characteristics.

Pulled 2026-12-13 from HCUPnet (NEDS 2023, Diagnoses dashboard, Cross-Sectional,
All-Listed, Treat-and-release, Characteristic = Patient Urban/Rural Residence).
All ages, both sexes.

HCUPnet collapses this to two levels and shows **no missing/unreported row**, so the
percentages sum to 98.6–99.5% rather than 100%. The residual is real but invisible here.

## The numbers

| Category | Rural (micropolitan & noncore) | Metropolitan | Shown total |
|---|---|---|---|
| Endometriosis | **12.60%** (6,927) | **86.78%** (47,714) | 99.38% |
| Menstrual disorders | 15.76% (41,460) | 83.68% (220,112) | 99.44% |
| Oth fem genital | 13.21% (151,479) | 85.40% (979,152) | 98.61% |
| Abdominal pain | 17.91% (2,236,049) | 81.57% (10,183,575) | 99.48% |

Cross-check against the income pull's category totals: 54,641/54,987 · 261,572/263,032 ·
1,130,631/1,146,606 · 12,419,624/12,485,000. Every gap matches the unreported residual.

## Same direction, weaker signal — and the interesting part is the controls

Endometriosis ÷ menstrual disorders:

| Measure | Ratio |
|---|---|
| High income | 1.67× |
| Private insurance | 1.38× |
| **Metropolitan** | **1.04×** |
| **Rural** | **0.80×** |
| Low income | 0.72× |
| Medicaid | 0.72× |

The rural deficit (0.80×) points the same way as the Medicaid and low-income deficits,
but it is the weakest of the three. The metropolitan ratio is nearly 1.0 because
metropolitan is ~82–87% for *everything* — there is a ceiling, so that side of the
split cannot discriminate. Only the rural side carries information.

**The more useful reading is against the population baseline.** The US resident
population is roughly 86% metropolitan / 14% nonmetropolitan. Against that:

- Endometriosis (86.78% metro) sits almost exactly **at** the population baseline.
- Abdominal pain (81.57% metro, 17.91% rural) is markedly **more rural** than baseline.
- Menstrual disorders (15.76% rural) is also more rural than baseline.

So this is less "endometriosis presents unusually often in cities" and more "the
comparison conditions present unusually often outside them." That is a weaker and
more ambiguous finding than the income result, and it should be reported that way.

## Where the three variables leave the claim

Three measures, three different failure modes, all pointing the same direction:

- **Payer** — confounded by age composition via Medicaid/CHIP eligibility.
- **Community income** — ZIP-level, so largely immune to that age mechanism; strongest effect.
- **Urban/rural** — immune to both, but ceiling-limited and weak, and driven as much
  by the controls being rural as by endometriosis being urban.

None is age-standardized, and HCUPnet's one-characteristic-per-query limit means none
can be. The convergence across three independent axes is the argument; no single one
of them is sufficient, and the urban/rural result is the thinnest of the three.

## Method note

The Diagnoses multi-select in this dashboard is unreliable under automation: the
in-filter search box does not clear between queries, and closing the dropdown by
clicking the visualization silently resets prior selections. These figures were
collected with **one category selected at a time**, which is slower but did not
drop selections. The totals cross-check above is what confirms nothing was lost.
