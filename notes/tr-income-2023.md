# Community-level income, treat-and-release, 2023

> **Status: the access gradient this supports was pulled from the lead paper.**
>
> Not retracted — unresolved, for the reason in §7.1 and §8.2 of `hcup-ed-query-spec.md`.
> Note the dated correction in §7.1: community-level income was once described here as
> largely immune to the age mechanism. **It is not** — adolescents live in their parents'
> ZIP codes, so the same confounder applies.

Pulled 2026-12-13 from HCUPnet (NEDS 2023, Diagnoses dashboard, Cross-Sectional,
All-Listed, Treat-and-release, Characteristic = Patient Community-level Income).
All ages, both sexes.

HCUPnet collapses the ZIP-code median-household-income quartiles into three
levels: Low (~Q1), Middle (~Q2+Q3), High (~Q4). The structural expectation for a
category with no income skew is therefore roughly **25 / 50 / 25**.

## The numbers

| Income level | Endometriosis | Menstrual dis. | Oth fem genital | Abdominal pain |
|---|---|---|---|---|
| Low | **28.91%** | 40.15% | 38.77% | 34.36% |
| Middle | 50.02% | 46.80% | 46.86% | 49.84% |
| High | **19.95%** | 11.94% | 12.39% | 14.62% |
| Missing | 1.12% | 1.10% | 1.98% | 1.18% |
| **Total visits** | **54,987** | **263,032** | **1,146,606** | **12,485,000** |

Endometriosis is the **highest-income of all four categories**, by a clear margin,
and it is the only one whose Middle share sits at the structural ~50%. Every
other category is pulled down out of High and into Low.

## Internal validation

Category totals match the payer pull exactly — GEN021 263,032 in both,
SYM006 12,485,000 vs 12,484,999 (rounding). GEN019 54,987 against the 54,990
back-solved from the suppressed payer cell. Both tables were read correctly.

## Why this matters more than the payer table

Endometriosis ÷ menstrual disorders:

| Measure | Ratio |
|---|---|
| High income | **1.67×** |
| Private insurance | 1.38× |
| Low income | **0.72×** |
| Medicaid | **0.72×** |
| Self-pay | 0.60× |

The Medicaid ratio and the Low-income ratio are **identical to two decimals
(0.72)**, and the High-income skew is *larger* than the private-insurance skew.

The important part: community-level income is a property of the patient's ZIP
code, not of their entitlement. It is not derived from the payer field. So this
is the same gradient reproduced on an independent variable.

**It also partly answers the age confounder from the payer table.** That worry
was: menstrual disorders skew younger, adolescents skew Medicaid/CHIP, so the
insurance gap may be age rather than access. But a 15-year-old and a 35-year-old
living in the same ZIP code carry the same community-income value. Income-by-ZIP
is far less mechanically coupled to age than Medicaid eligibility is, so the
gradient surviving here is much harder to explain as age composition.

**Partly, not fully.** Lower-income areas have younger age structures, and
adolescent presentation patterns differ. This is not age-standardized, and
HCUPnet's one-characteristic-per-query limit means it cannot be. The honest
statement is that the gradient now rests on two variables that fail in different
ways, not on one.

## Where this leaves the claim

Defensible: *endometriosis ED visits are distributed toward higher-income
communities and private coverage, relative to other gynecologic presentations
seen in the same setting.* Two independent measures, same direction, consistent
magnitudes.

Not yet defensible: any causal claim about diagnostic access, and any
age-standardized effect size. That still needs purchased NEDS.
