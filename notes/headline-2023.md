# 2023 cross-section — complete

> **Status: current as a 2023 cross-section. Not a trend source.**
>
> The counts and rates here are a single-year snapshot and still stand. Any year-over-year
> reading belongs to `final-analysis.md` and §10.1 of `hcup-ed-query-spec.md`, which apply
> HCUPnet's standard errors; this file does not.

Both visit types, both stratifications, age- and sex-resolved. Women 18–44 unless noted.
Sources: HCUPnet/NEDS exports (8)–(13). Data: `data/processed/ed-2023-age18-44-complete.csv`.

Rates use Census PEP women 18–44 (60,368,909 in 2023), **not** HCUPnet's rate column,
which divides by both sexes (see `notes/findings-2026-11-18.md` §7).

## Headline

> **In 2023, there were 57,757 emergency department visits by women aged 18–44 carrying an
> endometriosis diagnosis — 95.7 per 100,000 women, roughly 1 in every 1,045 women in that
> age group — and 23.1% of them ended in hospital admission.**

Every element of that sentence is age-restricted, sex-correct, all-listed, and drawn from
a weighted national sample. It can be quoted.

| | Treat-and-release | Admitted | Total | Per 100k women |
|---|---|---|---|---|
| **Endometriosis** | 44,387 | 13,370 | **57,757** | **95.7** |
| Menstrual disorders | 200,586 | 37,807 | 238,393 | 394.9 |
| Other female genital | 855,929 | 57,988 | 913,917 | 1,513.9 |
| Abdominal pain *(both sexes)* | 5,837,889 | 222,010 | 6,059,899 | — |

## The severity finding, now age-matched

| Category (women 18–44) | Admitted share |
|---|---|
| **Endometriosis** | **23.1%** |
| Menstrual disorders | 15.9% |
| Other female genital | 6.3% |
| Abdominal pain *(both sexes)* | 3.7% |

**An ED visit with an endometriosis diagnosis is 1.5× more likely to end in admission
than one for a menstrual disorder, 3.6× more than other female genital conditions, and
6.3× more than abdominal pain — within the same age band.**

This is the strongest quantitative result in the project. It is age-matched, so the
confound that wrecked the earlier unrestricted comparisons is gone. Two readings are
available and the honest one has to be stated:

- Women reaching an ED with endometriosis are genuinely sicker on arrival, or
- An endometriosis diagnosis is more often *present in the chart* for women who get
  admitted — because admission produces a thorough workup, and a thorough workup is how
  endometriosis gets named at all.

**The second explanation is partly circular and cannot be dismissed.** All-listed coding
means the diagnosis need only appear somewhere on the record; admitted patients generate
more diagnosis fields. Report the number with that caveat attached and it holds. Report
it as pure severity and it does not.

## Query B — the defensible version

| Ratio to endometriosis, women 18–44, all ED visits | |
|---|---|
| Menstrual disorders | **4.1 : 1** |
| Other female genital | **15.8 : 1** |
| Abdominal pain *(both sexes, upper bound)* | 104.9 : 1 |

**For every ED visit by a woman 18–44 coded for endometriosis, roughly four are coded for
a menstrual disorder.** That is the diagnostic-delay gap stated in a form that survives
scrutiny — same sex, same age band, same year, same database, same diagnosis-position
rule.

The abdominal-pain ratio remains mixed-sex. `SYM006` is **65% female** in
treat-and-release and 53% in admitted visits, so a female-only figure would land near
65–70:1 — but the female share at 18–44 specifically is unknown and likely higher than
the all-ages figure. Do not quote 104.9:1.

## Secondary observations

- **Endometriosis in girls 1–17:** 623 treat-and-release + 204 admitted = **827 ED visits**.
  Small, real, and the age group where diagnostic delay begins. Worth its own sentence.
- **Endometriosis at 45–64:** 9,001 + 4,429 = 13,430 visits. Not negligible — endometriosis
  does not end at menopause, and a quarter of the disease's ED burden sits outside the
  reproductive-age band.
- **Abdominal pain is 65% female in treat-and-release but only 53% in admitted visits.**
  Women presenting to EDs with abdominal pain are *less* likely to be admitted than men
  with the same category. That disparity is well documented in the literature and this
  data is consistent with it — but establishing it properly needs an age × sex cross this
  tool may not support.

## What remains

**Every figure here is 2023 only.** The multi-year version — same queries with Start Year
2016, End Year 2023 — would turn each of these into a trend and show whether the 4.1:1
gap and the 23.1% admitted share are moving. That is the last pull.
