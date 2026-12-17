# Payer mix — endometriosis ED visits, 2023

> **Status: current, with a confounder that is not controlled here.**
>
> These are all-ages, both-sexes figures. The age composition measured in §8.2 of
> `hcup-ed-query-spec.md` can reproduce a payer gradient on its own, so do not read this
> as evidence of an access difference. See `notes/tr-payer-2023.md`.

Source: HCUPnet / NEDS, CCSR `GEN019`, **all-listed** diagnosis, 2023.
Data: `data/cross-sections-2023/endo-payer-2023.csv`.

## The numbers

| Payer | Visits | SE | Share | SE |
|---|---|---|---|---|
| **Private** | 9,395 | 473 | **49.7%** | 1.3 |
| **Medicaid** | 5,340 | 405 | **28.2%** | 1.3 |
| Medicare | 2,317 | 158 | 12.2% | 0.7 |
| Self-pay / no charge | 1,380 | 145 | 7.3% | 0.7 |
| Other | 449 | 61 | 2.4% | 0.3 |
| Missing | suppressed | — | — | — |

Reported categories sum to 18,881 against a 2023 admitted total of 18,916 — the residual
of 35 is the suppressed Missing cell. The table is internally consistent.

## The limitation that governs how this can be used

**This covers only ED visits resulting in hospital admission — 18,916 of 73,902 total
endometriosis ED visits in 2023. It describes 26% of the population.**

The other 74% is treat-and-release, and its payer mix is **not in this pull and is
probably different**. Treat-and-release ED use skews more heavily toward Medicaid and
self-pay across most conditions, because admission is partly a function of having a
clinician who can arrange alternatives. If that holds here, the true all-visit mix has
*more* Medicaid and *more* self-pay than the table above.

So: this is the payer mix of the **admitted** subset. Labeling it "the payer mix of
endometriosis ED visits" is wrong, and the error runs in the direction that understates
the public-payer share — the opposite of the advocacy case.

**Fix:** re-run the same query with Type of ED Visit = *Treat-and-release*. One pull.

## What it supports today

**The commercial argument.** Half of admitted endometriosis ED visits are
privately insured. These are employed, commercially covered women being hospitalized
through an emergency department for a condition with a known care pathway. That is the
population an employer benefits team or a commercial plan can act on, and the group where
an avoidable-admission argument has a direct financial owner.

**The public argument.** More than a quarter are Medicaid, against 12% Medicare —
consistent with a reproductive-age population, and the figure to lead with for state
Medicaid offices and public-health framing.

**Self-pay at 7.3%** is roughly 1,380 hospital admissions a year entered through an ED
with no coverage. Small in count, heavy in narrative weight, and real — the SE is 145.

## What this cannot support yet

**Any claim that endometriosis is unusually concentrated in one payer.** A payer mix is
only interpretable against a baseline. 28% Medicaid is high or low *relative to all ED
visits by women 18–44*, and that baseline is not in this pull. Without it, every
comparative statement is unanchored.

**Fix:** run the same payer query with no diagnosis filter, restricted to female 18–44.
The difference between the two mixes is the actual finding. One pull.

## Two pulls that would finish this

1. Payer mix for **treat-and-release** `GEN019` → completes the 74% that is missing
2. Payer mix for **all ED visits, female 18–44, no diagnosis filter** → gives the baseline

With both, the payer section becomes a real comparative result instead of a description
of a quarter of the population.
