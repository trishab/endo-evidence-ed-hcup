# The readmissions pull — what it is, and the door it opens

> **Status: current, and out of scope for the main analysis.**
>
> This pull is from the Nationwide Readmissions Database (NRD), a different database from
> NEDS with a different unit of analysis. It is not comparable with anything else in this
> repository and is kept as a scoping note for possible future work.

Source: HCUPnet, **Readmissions** setting. This is the **Nationwide Readmissions Database
(NRD)**, not NEDS. Different database, different unit, different limits.
Pulled 2026-11-18. 2023, adults 18+, **principal diagnosis** CCSR `GEN019`.

## What it says

| Measure | Value | SE |
|---|---|---|
| Index stays — average hospital cost per stay | **$19,612** | 589 |
| Readmissions within 30 days, **any cause** — number | **584** | 50 |
| Readmissions within 30 days, any cause — avg cost | **$14,324** | 1,003 |
| Readmissions within 30 days, **same cause** | suppressed | — |
| Readmissions within 7 days, any cause | suppressed | — |
| Readmissions within 7 days, same cause | suppressed | — |

## Three readings

**1. The denominator is missing.** You pulled average cost per index stay but not the
**number of index stays**. Without it there is no readmission *rate* — only a raw count
of 584 against an unknown base. That is one more HCUPnet pull and it is the single most
valuable number still outstanding on this table.

**2. The suppressions are themselves informative — carefully.** AHRQ suppresses cells
under 500 weighted cases. Any-cause 30-day readmissions = 584; same-cause 30-day is
suppressed, so it is **under 500**. That means **a majority of readmissions after an
endometriosis index stay carry a different principal diagnosis.**

That is consistent with the EndEndo thesis — patients returning with pain recorded as
something else. It is not evidence for it. "Different principal diagnosis" also covers
surgical complications, infection, and unrelated illness. Treat it as a hypothesis the
data is compatible with, not a result. Stated as a finding it will not survive review.

**3. The cost figures are real but the scope is narrow.** 584 × $14,324 ≈ **$8.4M** in
national 30-day readmission costs. That number is small, and the reason matters: this
tool is **principal diagnosis only**. Query A established that principal diagnosis
captures just 23% of endometriosis ED visits. Index stays here are the narrow surgical
and acute slice — not the burden. Publish $8.4M as "the cost of endometriosis
readmissions" and it understates by an unknown but large factor. It is a floor on a
fragment.

## The part that actually matters

**NRD has patient linkage. NEDS does not.** That is the capability gap §1 of the spec was
built around.

But NRD links **inpatient stays only**, within one state, within one calendar year. Your
ED population is **74% treat-and-release** (Query A). NRD cannot see three-quarters of it.
So NRD does not answer "how many ER visits does a person with endometriosis make per
year" — it answers "do endometriosis *inpatients* come back," which is a narrower
question you did not ask.

## This corrects §1 of the spec

The spec said Q2 — the per-person question — requires MarketScan, Medicaid TAF, or a
state APCD, at five figures. **There is a cheaper path I missed:**

**HCUP SEDD + Supplemental Variables for Revisit Analyses.** Two variables:
- `VisitLink` — a synthetic person-level identifier, verified against date of birth and sex
- `DaysToEvent` — days between events, without exposing real dates

They track the same patient **across ED visits, inpatient stays and ambulatory surgery**,
across facilities, **within a state**. Available in select states from 2003; included in
the Core file from 2009 onward where possible. Purchased through the HCUP Central
Distributor — state data, so materially cheaper than MarketScan.

**Trade-off:** state-level, not national, and no cross-state linkage (states use different
synthetic identifiers). Pick two or three large, demographically different participating
states and you get a defensible per-person ED utilization rate for endometriosis — the
original question — without a five-figure commercial license.

Participating states are listed in Appendix A of the Revisit Variables User Guide:
<https://hcup-us.ahrq.gov/toolssoftware/revisit/revisit.jsp>

## Next pull, when you're back in HCUPnet

1. **Number of index stays**, 2023, `GEN019` — completes the readmission rate
2. Same for a few prior years — is the readmission rate moving?
3. Query A re-run with **female, 18–44** — unlocks the rate-per-100,000 series
