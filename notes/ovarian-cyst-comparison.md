# Comparison condition — benign ovarian cyst, 2016–2023

> **Status: current. One comparison condition, added after the main analysis.**
>
> Benign ovarian cyst (`GEN022`) had no code changes in the years studied. Its
> principal-diagnosis visits rose in 2023 by a similar proportion to endometriosis's. The
> 2023 rise in endometriosis visits therefore does not need a coding explanation, though
> one is not excluded. One comparison condition is thin evidence.

Source: HCUPnet, Emergency Department Setting, National — Diagnoses, Trends view, read
26 Dec 2026 and typed into `sources/hcupnet-gen022-2016-2023.csv`, not downloaded. The
`GEN019` figures shown on the same screen matched this repository's files. All ages, both
sexes, counts not rates. Recomputed by `analysis/cyst_comparison.py`.

## Why this condition

`GEN022` holds the same 17 codes in CCSR v2021.2, v2022.1 and v2023.1
([`ccsr-version-check.md`](ccsr-version-check.md)). Sixteen are N83 ovarian-cyst codes.
The seventeenth is the retired code N80.1, endometriosis of ovary, which is cross-listed
here and is far too small to see in a category of about 650,000 visits a year. So `GEN022`
shows what a gynecologic emergency series did across October 2022 with no change in its
codes.

## The series

| Year | Cyst, principal, treat-and-release | Cyst, principal, admitted | Cyst, all-listed, treat-and-release | Cyst, all-listed, admitted |
|---|---|---|---|---|
| 2016 | 331,556 | 7,921 | 663,842 | 57,207 |
| 2017 | 322,717 | 7,666 | 661,620 | 61,165 |
| 2018 | 318,797 | 7,153 | 664,387 | 60,299 |
| 2019 | 316,417 | 6,843 | 675,899 | 62,896 |
| 2020 | 274,716 | 6,365 | 611,307 | 61,902 |
| 2021 | 268,631 | 5,733 | 591,284 | 60,253 |
| 2022 | 280,624 | 6,108 | 613,230 | 60,699 |
| 2023 | 313,263 | 6,397 | 668,875 | 65,404 |

## What it shows

**1. Both conditions fell in 2020, stayed low, and came back in 2023.**

| Treat-and-release, principal diagnosis | 2016–19 mean | 2020–23 mean | 2022 → 2023 | 2023 against 2016–19 mean |
|---|---|---|---|---|
| Endometriosis | 12,080 | 10,819 | +18.8% (95% CI +559 to +3,389 visits) | +3.2%, not distinguishable |
| Benign ovarian cyst | 321,760 | 281,813 | +11.6% (95% CI +8,438 to +56,840 visits) | −2.6%, not distinguishable |

Endometriosis visits per 100 ovarian-cyst visits: 3.74 in 2022 and 3.98 in 2023, a change
of +0.24 (95% CI −0.33 to +0.81). The two rises cannot be told apart.

**2. The admitted share rose for both, and only where the condition is a secondary
diagnosis.**

| Admitted share | 2016–19 | 2020–23 | Change, points |
|---|---|---|---|
| Endometriosis, all-listed | 21.5% | 25.3% | +3.7 (95% CI +1.8 to +5.7) |
| Endometriosis, principal | 13.8% | 13.7% | −0.1 (95% CI −1.7 to +1.5) |
| Ovarian cyst, all-listed | 8.3% | 9.1% | +0.8 (95% CI +0.2 to +1.4) |
| Ovarian cyst, principal | 2.2% | 2.1% | −0.1 (95% CI −0.3 to +0.1) |

The rise is larger for endometriosis: about a sixth of its starting level, against about a
tenth for ovarian cyst. The shape is the same.

**3. The level differs sharply.** A visit made for endometriosis ends in admission about
one time in seven. A visit made for an ovarian cyst does so about one time in fifty.

**4. It does not identify the CCSR version used for 2022.** Ovarian endometriosis stopped
counting toward `GEN022` when N80.1 was retired, but the expected drop is a few thousand
visits against a standard error near 20,000.

## What this means downstream

This section is interpretation. It is offered to a reader who prices or plans care, such
as an actuary, and it does not go beyond what the tables above support.

A count of visits can move for three reasons: more illness, more people seeking care, or
a change in how visits are recorded. They call for different responses, and the same
number can come from any of them.

- **The 2023 rise looks like a return, not growth.** Both conditions are back within their
  2016–19 range. A trend fitted from 2022 to 2023 would project an increase that this data
  does not support. A trend fitted through 2020–22 would project too little. The steadier
  baseline is 2016–19.
- **"Admissions with endometriosis" and "admissions for endometriosis" have moved apart.**
  Admitted visits with endometriosis anywhere on the record were 16% above their 2016–19
  mean in 2023. Admitted visits with endometriosis as the principal diagnosis were not
  above it. A measure built on any-listed diagnoses would show a growing burden that the
  principal-diagnosis measure does not.
- **Part of that gap may be recording.** Ovarian cyst shows a milder version of the same
  pattern, with no coding change. That is what more complete recording of existing
  conditions in admitted patients would look like. It is also what a sicker mix of
  patients would look like. This data cannot separate the two.
- **Recording still matters to the women concerned.** A condition that is written down can
  be counted, planned for and followed up. A rise that comes from better recording is not
  a rise in disease, but it is a rise in what the system can see.
- **Code-level history breaks in October 2022; category-level history does not.** From
  that date a claim can say where the disease is and how deep. Before it, a claim could
  not. An experience study by individual code would show conditions that seem new. They
  are the same patients described in more detail.
- **Where the money goes depends on which reading is right.** If the numbers are read as
  rising emergency demand, the natural response is emergency capacity. If they are read as
  a stable number of emergencies among women whose condition is being recorded more
  often, the natural response is earlier, primary-care-led management, with the emergency
  department kept for the acute cases. This data fits the second reading better than the
  first. It does not prove it.

## Limits

- One comparison condition. A second, such as menstrual disorders by principal diagnosis,
  would test whether the 2023 return is general.
- All ages and both sexes, counts not rates. Not comparable in level with the ages 18–44
  series.
- 2023 is one year.
- The comparison was chosen after the endometriosis result was known.
- Figures were typed from the screen, not downloaded.
