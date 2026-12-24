# CCSR version check — does the endometriosis category mean the same thing in every year?

> **Status: current. A method check, not a finding.**
>
> Run 24 Dec 2026. It answers one question: HCUPnet built its yearly statistics with
> different versions of the CCSR mapping, so is `GEN019` the same set of codes throughout
> 2016–2023? For the versions HCUPnet names, yes. The version used for 2022 and 2023 is
> not published and is the one open point.

## Why this was checked

Earlier wording in this repository said the analysis used "CCSR v2027.1". That was wrong.
v2027.1 is the file the N80 code list was checked against. It is not what HCUPnet applied
to the data. The HCUPnet methodology page (<https://datatools.ahrq.gov/hcupnet/methodology>,
read 24 Dec 2026) states:

| Data year | Diagnosis CCSR version HCUPnet used |
|---|---|
| 2016–2019 | v2021.2 |
| 2020 | v2022.1 |
| 2021 | v2023.1 |
| 2022, 2023 | not stated |

The same page states that HCUPnet uses the **default** CCSR category for a principal or
first-listed diagnosis, and the cross-listed categories for all-listed results.

## What was compared

The mapping files for v2021.2, v2022.1 and v2023.1, and the change log v2022.1 → v2023.1,
from the HCUP archive (<https://hcup-us.ahrq.gov/toolssoftware/ccsr/ccsr_archive.jsp>),
plus the v2027.1 reference file from the current CCSR page. The files are not kept in
this repository.

## Result for `GEN019` Endometriosis

| Version | N80 codes in the tool | All in `GEN019`? | Non-N80 codes in `GEN019` | Default category for every N80 code |
|---|---|---|---|---|
| v2021.2 | 9 | yes | none | `GEN019`, inpatient and outpatient |
| v2022.1 | 9 | yes | none | `GEN019`, inpatient and outpatient |
| v2023.1 | 144 | yes | none | `GEN019`, inpatient and outpatient |
| v2027.1 | 144 | yes | none | `GEN019`, inpatient and outpatient |

- The nine codes in the two early versions are the pre-expansion set: N80.0–N80.6, N80.8
  and N80.9.
- The change log v2022.1 → v2023.1 lists exactly 135 added N80 codes, each assigned to
  `GEN019` as its only category and as its default.
- The 144 codes in v2023.1 are the same 144 as in v2027.1.

So the all-listed series and the principal-diagnosis series each count one category with
one meaning across the versions HCUPnet names. The mapping does not explain the 2023 rise
in principal-diagnosis treat-and-release visits. It says nothing about which code a coder
chooses or lists first.

## Result for the comparison categories

| Category | v2021.2 | v2022.1 | v2023.1 | v2027.1 | Change |
|---|---|---|---|---|---|
| `GEN021` Menstrual disorders | 16 | 16 | 16 | 16 | none |
| `GEN025` Other specified female genital disorders | 112 | 112 | 115 | 115 | three codes new in FY2023 (B37.31, B37.32, N85.A) |
| `SYM006` Abdominal pain and other digestive/abdomen signs | 73 | 73 | 73 | 79 | seven codes new after FY2023 added; R19.6 removed in v2027.1 |

Counts are codes with the category in any position, which is what an all-listed query
uses. `GEN021`, the denominator of the endometriosis-to-menstrual ratio, is unchanged.
No code was moved into or out of any of the four categories between the versions used
for 2016–2021; every addition is a code that did not exist before.

## Two things this turned up

- **N80.1 is cross-listed to `GEN022` Benign ovarian cyst** in all four versions. The
  twelve ovarian codes that replaced it in October 2022 are not. Ovarian endometriosis
  therefore stops counting toward `GEN022` after the expansion. `GEN022` is not used in
  this repository.
- **`data/reference/ccsr-categories-of-interest.csv` lists default assignments only.** It
  gives 76 codes for `SYM006` and 109 for `GEN025`; with cross-listed codes the v2027.1
  totals are 79 and 115. The `GEN019` and `GEN021` rows are complete.

## Open point

If the version applied to 2022 predates v2023.1, visits coded with the new N80 codes in
October–December 2022 would be missing from `GEN019`, which would lower 2022 and inflate
the 2022 → 2023 change. That is unlikely: each stated version is at least two fiscal
years ahead of its data year, and the all-ages 2022 counts show no dip against 2021
(all-listed treat-and-release 50,564 → 51,756; principal 10,367 → 10,491). Only HCUP can confirm it (hcup@ahrq.gov).
