# Query A — Results (HCUPnet / NEDS, CCSR GEN019, 2016–2023)

Source: HCUPnet, Emergency Department Setting. Weighted national estimates from the
HCUP Nationwide Emergency Department Sample (NEDS), AHRQ. Pulled 2026-11-18.
Raw extract: `sources/hcupnet-query-a-results.csv`.

> **Status: partly superseded — read with care. Flagged 16 Dec 2026.**
>
> This file is the 18 Nov 2026 first-pass snapshot. Two things in it do not meet the
> standard the rest of the repository was later held to:
>
> 1. **The "+22% admitted" figure below is an endpoint-to-endpoint reading of raw counts
>    with no standard errors attached.** When HCUPnet's standard errors were applied to
>    the comparable women-18–44 series, an equivalent claim did not survive — see
>    §10.1 of `hcup-ed-query-spec.md` and the "What was withdrawn" section of `README.md`.
>    This cut is all-ages and both sexes, so it is not the same series and is not
>    retracted; it has simply never been tested the same way. Do not cite it as a trend.
> 2. **"No visible FY2023 coding-expansion effect" is a null that was never powered.**
>    Read it as *no detectable change*, not as evidence of no change.
>
> The method of record is `hcup-ed-query-spec.md`. Where this file and the spec disagree,
> the spec wins.

**Data availability confirmed: 2016–2023.** 2023 is the newest NEDS year in HCUPnet.
CCSR series begin in 2016 (ICD-10 era); 2015 counts are suppressed by AHRQ because of the
ICD-9→ICD-10 transition. That resolves §9.0 step 7 and removes the Oct-2015 trend break
from scope — there is no ICD-9 series to splice.

## Headline

| Year | Treat-and-release | Admitted via ED | **Total** | Principal-only | Admitted share |
|---|---|---|---|---|---|
| 2016 | 58,415 | 15,447 | **73,862** | 12,624 | 20.9% |
| 2017 | 56,931 | 16,194 | **73,125** | 11,720 | 22.1% |
| 2018 | 61,884 | 16,507 | **78,391** | 12,116 | 21.1% |
| 2019 | 60,294 | 17,094 | **77,388** | 11,880 | 22.1% |
| 2020 | 53,982 | 17,740 | **71,722** | 10,631 | 24.7% |
| 2021 | 50,564 | 17,307 | **67,871** | 10,367 | 25.5% |
| 2022 | 51,756 | 17,489 | **69,245** | 10,491 | 25.3% |
| 2023 | 54,986 | 18,916 | **73,902** | 12,465 | 25.6% |

All figures are all-listed diagnosis except the principal-only column. Standard errors
are in the CSV; relative SE on the treat-and-release series runs ~6–7%.

## Three findings

**1. The any-listed trap was real, and it is large.** In 2023, all-listed treat-and-release
was 54,986 against 12,465 principal-only — **principal diagnosis captures 23% of the
visits.** Anyone who runs this query on principal diagnosis publishes a number that is
77% too low. §3.1 predicted this; the data confirms it at a bigger magnitude than
expected.

**2. Total volume is flat, but severity is shifting.** Total ED visits sat at ~74,000 in
both 2016 and 2023 — no growth. Underneath that, treat-and-release **fell 6%** while
visits admitted to hospital **rose 22%** (15,447 → 18,916). The admitted share went from
20.9% to **25.6%**. One in four ED visits carrying an endo diagnosis now ends in
admission.

This is the most interesting thing in the dataset and it needs a careful reading. At
least three explanations fit: genuinely worse disease at presentation; better inpatient
coding of a known comorbidity; or outpatient substitution, where milder cases moved to
urgent care and telehealth, leaving a sicker residual in the ED. **The data here cannot
distinguish them.** Do not claim the first without addressing the other two.

**3. No visible FY2023 coding-expansion effect.** 2023 rose from 2022 (+6.7%) but only
back to the 2016–2019 band. The N80 expansion from 9 to 138 billable codes did not
produce a step change in CCSR-level capture — which makes sense, since `GEN019` absorbs
all 144 codes either way. The §6 concern about expansion artifact applies to subcode-level
work, not to this series.

## 2023 payer mix (admitted via ED, all-listed)

| Payer | Visits | Share |
|---|---|---|
| Private | 9,395 | 49.7% |
| Medicaid | 5,340 | 28.2% |
| Medicare | 2,317 | 12.2% |
| Self-pay / no charge | 1,380 | 7.3% |
| Other | 449 | 2.4% |

Both payer arguments are available: half the admitted burden is commercial (employer and
insurer ROI), and more than a quarter is Medicaid (state budget and public-health framing).

## Still missing

- **Sex and age filters.** The pulls above are unrestricted. Re-run with female,
  18–44 to get the denominator-matched series (§7). GEN019 is effectively female-only
  already, but the age band matters for rates.
- **Rates per 100,000.** Needs Census/ACS denominators — §9.0 step 8, mine to do.
- **The comparison series.** See the sourcing question in §5.3.

## Note on GEN014

The pulls include `GEN014: Erectile dysfunction` alongside endometriosis. As an ED-volume
comparison it does not say what it might appear to: endometriosis visits are *higher*
(54,986 vs 39,000–50,000 all-listed). If the intended contrast is research funding or
treatment-pathway maturity against disease burden, that argument needs a funding
denominator, not this table. Used as-is it invites an easy rebuttal.
