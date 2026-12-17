# Treat-and-release payer mix, 2023 — does the insurance gradient hold?

> **Status: the access gradient this supports was pulled from the lead paper.**
>
> Not retracted — unresolved. Endometriosis and menstrual-disorder ED visits differ
> twelvefold in adolescent share (§8.2 of `hcup-ed-query-spec.md`), and that age difference
> points the same direction as the gradient, so an innocent age story reproduces the whole
> finding. Separating them needs NEDS year-files, not HCUPnet. See §7.1.

Pulled 2026-12-13 from HCUPnet (NEDS 2023, Diagnoses dashboard, Cross-Sectional,
All-Listed, Treat-and-release, Characteristic = Expected Payer).
**All ages, both sexes** — see the confounder section, which matters.

## The numbers

Percent of treat-and-release ED visits, by expected payer:

| Payer | Endometriosis | Menstrual dis. | Oth fem genital | Abdominal pain |
|---|---|---|---|---|
| Private | **48.86%** | 35.39% | 32.87% | 34.65% |
| Medicaid | **32.66%** | 45.27% | 44.09% | 34.27% |
| Medicare | 6.38% | 2.24% | 7.96% | 18.52% |
| Self-pay/no charge | **8.41%** | 14.13% | 12.18% | 9.18% |
| Other | 3.47% | 2.81% | 2.74% | 3.18% |
| Missing | * | 0.17% | * | 0.19% |
| **Visits (sum of shown)** | **54,867** | **263,032** | **1,144,867** | **12,484,999** |

`*` = suppressed by HCUPnet. Endometriosis "Missing" back-solves to ~120 visits.

Endometriosis has the **highest private share and the lowest Medicaid share of all
four categories.**

## The gradient holds — and on the private axis it is stronger

Endometriosis share ÷ menstrual-disorders share:

| Payer | Admitted (pulled earlier) | Treat-and-release (new) |
|---|---|---|
| Private | 1.25× | **1.38×** |
| Medicaid | 0.75× | **0.72×** |
| Self-pay | 0.53× | **0.60×** |

Same direction in all three, in the 74% of visits that were never tested.
The private skew is larger in treat-and-release, not smaller. The Medicaid
deficit is essentially unchanged. The self-pay deficit is a little weaker but
still large.

This was the stress test the finding needed, and it passed.

Note the level shift: Medicaid share is higher in treat-and-release than in
admitted visits for *both* categories (endo 32.7% vs 28.2%; menstrual 45.3% vs
37.7%). That is why the ratio, not the raw share, is the comparison that carries.

## The confounder I cannot remove, and it is a real one

**These figures are all-ages, both-sexes. They are not age-standardized.**

HCUPnet allows exactly one Characteristic per query. Payer and age cannot be
crossed. So the endo-vs-menstrual contrast is confounded by age composition,
and the Medicare shares prove the compositions genuinely differ (endo 6.4%,
menstrual 2.2%, abdominal pain 18.5%).

The specific worry: menstrual disorders skew younger than endometriosis —
adolescents, who are disproportionately covered by Medicaid/CHIP. Some unknown
share of the "endo is more private, less Medicaid" gap is therefore age, not
diagnostic access.

This is the same failure mode as the unrestricted-ratio error earlier in the
project, and it runs in the same direction: it flatters the argument. Do not
publish the gradient as a clean access finding on this evidence.

What would settle it: payer × age cross-tabulation, which requires purchasing
NEDS. Nothing in HCUPnet can do it.

## Also learned

The Diagnoses dashboard states plainly: **"HCUPnet no longer offers the option to
query individual ICD-9-CM or ICD-10-CM codes."** Raw N80 code-level analysis is
impossible in HCUPnet at any effort. Closes the §5.3 question.

Unused Characteristics that bear on the access story and cost one pull each:
**Patient Community-level Income** and **Patient Urban/Rural Residence**.
Both are subject to the same single-characteristic limit.
