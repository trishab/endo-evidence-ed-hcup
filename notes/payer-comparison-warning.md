# Three-category payer comparison, 2023 — one win and one trap

> **Status: current. This is a caveat document, not a findings document.**
>
> It records what the three-category payer comparison can and cannot support. Nothing here
> was withdrawn; it is the warning that stopped a stronger claim being made.

Source: HCUPnet / NEDS, all-listed, 2023, **ED visits resulting in hospital admission**.
Data: `data/cross-sections-2023/payer-mix-3categories-2023.csv`.

## The win: Query B is runnable for free

`SYM006` (Abdominal pain & other digestive/abdomen signs) and `GEN025` (Other specified
female genital disorders) **are both offered in HCUPnet's category list.** The footnote
warning that the available set is restricted "based on clinical relevance" does not
exclude them.

This answers the §5.3 open question. **Query B does not require purchasing NEDS
year-files.** It can be run in HCUPnet today, subject to the dilution limits already
documented (`SYM006` is 18% signal, `GEN025` buries dyspareunia among 109 codes).

Still worth checking: whether `GEN021` (Menstrual disorders) is also offered — that is
where dysmenorrhea lives, and it is the closer comparator.

## The trap: this payer comparison is confounded by age

| Payer | GEN019 Endometriosis | SYM006 Abdominal pain | GEN025 Other female genital |
|---|---|---|---|
| Private | 9,395 (**49.7%**) | 293,562 (22.9%) | 43,678 (28.7%) |
| Medicaid | 5,340 (**28.2%**) | 227,033 (17.7%) | 39,860 (26.2%) |
| Medicare | 2,317 (**12.2%**) | 668,314 (**52.0%**) | 56,256 (37.0%) |
| Self-pay | 1,380 (7.3%) | 57,064 (4.4%) | 9,266 (6.1%) |
| Other | 449 (2.4%) | 35,073 (2.7%) | 2,904 (1.9%) |
| **Total** | **18,881** | **1,281,046** | **151,964** |

It is tempting to read this as "endometriosis patients are far more likely to be
privately insured." **That reading is wrong.**

`SYM006` is **52% Medicare**. Abdominal-pain admissions skew heavily elderly — bowel
obstruction, diverticulitis, biliary disease. `GEN019` is 12% Medicare because
endometriosis is a reproductive-age condition. **The payer differences across these
columns are almost entirely an age artifact, not a coverage or access finding.**

This is precisely the unanchored-comparison problem flagged in `notes/payer-mix-2023.md`. The
comparison categories do not fix it — they make it worse, because they differ from
endometriosis on the one variable that drives payer mix most strongly.

**Do not use this table to make any claim about insurance, access or disparity.**

## What would fix it

Restrict every series to **female, age 18–44**. Within that band, Medicare largely drops
out of all three categories and the remaining differences are interpretable. Until then
the only defensible statement from this table is a description of each column on its own
terms — not a comparison between them.

## This also makes the Query B ratio premature

Unrestricted, `SYM006` admitted visits outnumber `GEN019` admitted visits roughly **68 to
1**. That number is not the diagnostic-delay gap and should not be quoted. It is inflated
by the entire elderly abdominal-pain population, who are not candidates for an
undiagnosed-endometriosis explanation.

The ratio only becomes meaningful restricted to women 18–44 — and even then it bounds a
population rather than measuring one (§4).

## The one pull that now does everything

**`GEN019` + `SYM006` + `GEN025` (+ `GEN021` if offered), Characteristics = Age and Sex,
female 18–44, all-listed, both visit types, 2016–2023.**

That single query specification produces:
- the filtered Query A rate series
- the Query B comparison on a defensible basis
- the age-corrected payer comparison, if payer is crossed in

Everything currently provisional in this project resolves with it.
