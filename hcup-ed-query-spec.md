# ED Utilization in Endometriosis & Adenomyosis — HCUP Query Spec

**Purpose:** Quantify emergency department utilization associated with endometriosis
and adenomyosis, and the trend over time, for EndEndo market sizing, payer ROI
arguments, and the diagnostic-delay narrative.

**Status:** Method **plus results**, last updated **2026-12-28**. Results added after
16 Dec 2026 (the principal-diagnosis check of 22–23 Dec and the ovarian-cyst comparison of
26 Dec) are in `final-analysis.md`, which wins on results; §11 and §12 were corrected on
28 Dec to agree with them. Code lists are verified
against CMS primary sources (§5.1, §5.2) — the three named draft errors are fixed.
Query A is complete. Query B is permanently blocked on purchased NEDS (§5.3).

**"Endometriosis" in every result includes adenomyosis.** `GEN019` holds all of `N80`,
including `N80.0-` (endometriosis of the uterus; `N80.03` adenomyosis of the uterus since
Oct 2022). HCUPnet cannot query below the CCSR category, so there is no separate adenomyosis
finding anywhere in this project.

**Results now live in this document and may be cited**, with the §8 limitations attached:
§10.1 holds the trend results. **§7.1, the 2023 access gradient, is unresolved and is not to
be cited as a finding**: it is unstandardized for age and sex, and §8.2 shows age alone could
produce it.

### Companion files

| File | What it holds |
|---|---|
| `data/reference/icd10-n80-codes.csv` | All 178 FY2023 N80 codes with site, depth, laterality, pre-FY2023 flag |
| `data/reference/icd10-pain-comparison-codes.csv` | 37 comparison pain codes with validity windows |
| `data/reference/ccsr-categories-of-interest.csv` | Per-code CCSR mapping for the five candidate categories |
| `data/reference/census-denominators-women.csv` | Women 18–44, 45–64, 15–49 by year, 2016–2023 |
| `data/processed/endo-women-18-44-full-series.csv` · `final-analysis.md` | The headline series and rates |
| `analysis/trends.py` · `data/processed/trend-results.csv` | Recomputes every trend statistic in §10.1 |
| `tr-payer-2023.{md,csv}` | Treat-and-release payer mix (§7.1) |
| `tr-income-2023.{md,csv}` | Community-level income (§7.1) |
| `tr-urbanrural-2023.{md,csv}` | Urban/rural residence (§7.1) |
| `data/processed/age-composition-2016-2023.{xlsx,csv}` | **Age composition of all four CCSR categories, 2016–2023**, both visit types, with standard errors and rates per 100,000 (§8.2) |
| `notes/payer-comparison-warning.md` | Why the admitted-only payer cut must not be read alone |
| `charts/chart1-ed-rate-trend.html` | **Chart 1**, built — ED rate 2016–2023, treat-and-release vs admitted, breaks marked |
| `charts/chart2-gap-and-ratio.html` | **Chart 2**, built — the pain-pool gap and the flat ratio across the Oct 2022 code expansion |
| `charts/chart3-access-gradient.html` | **Chart 3**, built — the §7.1 access gradient, all three measures in one panel |

---

## 1. The two questions — pick deliberately

| | Question | Unit | Data needed | Cost |
|---|---|---|---|---|
| **Q1** | How many ED visits per year carry an endo/adeno diagnosis? What's the trend? | Visit | HCUP NEDS | Free–$ |
| **Q2** | How many ED visits does a *person* with endo/adeno make per year? | Person | Longitudinal claims w/ patient IDs | $$$$ |

**NEDS cannot answer Q2.** It is a visit-level sample with no reliable patient linkage
across visits or across years. There is no person identifier to follow.

Run Q1 first. It is free and fast, and the result tells you whether Q2 is worth paying
for. If Q1 shows a large and growing volume, that is the business case for buying
longitudinal data later.

**For Q2 when you get there — corrected 2026-11-18.** There is a cheaper path than the
commercial licenses, and it sits inside HCUP:

1. **HCUP SEDD + Supplemental Variables for Revisit Analyses** — `VisitLink` (synthetic
   person id, verified on DOB and sex) and `DaysToEvent` track a patient **across ED
   visits, inpatient stays and ambulatory surgery, across facilities, within a state**.
   Select states from 2003; in the Core file from 2009 where possible. Bought through the
   Central Distributor as state data, so far cheaper than commercial claims. Trade-off:
   one state at a time, no cross-state linkage. Two or three large, demographically
   different states give a defensible per-person rate.
   <https://hcup-us.ahrq.gov/toolssoftware/revisit/revisit.jsp>
2. **HCUP NRD** — has patient linkage, but **inpatient only**, one state, one calendar
   year. Since 74% of endo ED visits are treat-and-release (Query A), NRD cannot see most
   of the population. Use it for readmission questions, not utilization rates.
3. Merative MarketScan (commercial claims, five figures), CMS Medicaid TAF via ResDAC
   (cheaper, slower, Medicaid-only), or a state APCD — only if 1 and 2 prove insufficient.

**NEDS still cannot answer Q2 under any budget.** It has no person identifier at all.

---

## 2. Data source

**HCUP NEDS** — Nationwide Emergency Department Sample (AHRQ).

- Largest all-payer ED database in the US; ~1,000 hospitals weighted to national estimates
- Captures **both** treat-and-release visits **and** visits admitted through the ED
  (built from SEDD + SID), so it does not undercount the sickest presentations
- All-payer, so it includes Medicaid and uninsured — important for this population
- ICD-10-CM coding from Q4 2015 onward; ICD-9-CM before that

**Access tiers:**
- **HCUPnet** (`hcupnet.ahrq.gov`) — free web query tool, no DUA, no purchase. Start here.
- **NEDS year-files** — purchase from the HCUP Central Distributor, roughly a few hundred
  dollars per year of data (verify current pricing). Required if you need any-listed
  diagnosis logic or custom age bands. Requires completing the HCUP Data Use Agreement
  training.

**Do not use NHAMCS** (CDC's ED survey) for this. The sample is small enough that
endo-coded visits will likely fall below the reliability threshold for national estimates.

---

## 3. Query A — Endo/adeno ED visits

| Parameter | Value |
|---|---|
| Database | NEDS (national ED) |
| Years | 2016–most recent available, run as separate years |
| Diagnosis | Endometriosis + adenomyosis (§5.1) |
| Diagnosis field | **Any-listed**, not principal only — see §3.1 |
| Sex | Female |
| Age | 18–44 primary; also run 45–64 and all-ages |
| Outputs | Weighted visit count, SE/CI, % admitted, payer mix, mean charges |

### 3.1 Diagnosis position — the single biggest methodological trap

Endometriosis is almost never the **principal** ED diagnosis. These patients are coded
as abdominal pain, pelvic pain, or dysmenorrhea; the endo code, if present at all, sits
in a secondary field.

**Querying principal diagnosis only will undercount by a large and unknown margin.**

Query any-listed diagnosis fields. NEDS carries many diagnosis fields per record (the
count has grown over the years — confirm per year-file). If HCUPnet restricts you to
principal diagnosis for a given table, that is the signal to move to Track B (§9.2).

---

## 4. Query B — The diagnostic-delay gap

This is the analysis that is actually original. **It is not free** — corrected 2026-12-13.
The original draft assumed HCUPnet could query raw ICD-10-CM codes. It cannot, and the
tool says so on the page (§5.3). Query B at the code level requires purchased NEDS.

**A CCSR-level approximation is free and has been run**, but it is a different and much
weaker thing: only 3 of the 16 codes in `GEN021` (19%) are dysmenorrhea and only 14 of the 76
in `SYM006` (18%) are pelvic pain (§5.3). Those are shares of *codes*, not of visits: the
share of visits is unknown, because HCUPnet cannot count below the category. The "pain
series" is diluted by unrelated conditions to an extent that cannot be measured here. Results are in
`data/processed/tr-women-18-44-series.csv` and `notes/trend-women-18-44.md`. Treat those ratios as an
order-of-magnitude bound, not as the diagnostic-delay measure.

Run a second series in parallel:

| Parameter | Value |
|---|---|
| Diagnosis | Pelvic/abdominal pain + dysmenorrhea in women (§5.2) |
| Sex | Female |
| Age | 18–44 |
| Everything else | Identical to Query A |

**The gap between the two series is the diagnostic delay made visible.**

Any endo-coded count is a **floor**, because it captures only women already diagnosed.
The entire premise of EndEndo is that diagnosis takes years — so the undiagnosed are
invisible to the N80 code by definition. The pain-coded series is the pool those women
are sitting in.

Report as: pain-coded visits, endo-coded visits, ratio, and trend in the ratio.

**Age- and sex-restrict before computing the ratio.** Unrestricted, the admitted
`SYM006`:`GEN019` ratio is 68:1; restricted to women 18–44 it is ~8.8:1. The unrestricted
figure overstates the gap roughly eightfold and is the single easiest way to discredit
this analysis (§8).

**Framing discipline:** you cannot claim the gap *is* undiagnosed endometriosis. Pelvic
pain has many causes. The honest claim is that the pain series bounds the population in
which undiagnosed endo is concentrated, and that the ratio is large. Overclaiming here
will get the stat torn apart by the first clinician who reads it.

---

## 5. Code lists

**§5.1 (endometriosis / adenomyosis) is verified** — generated directly from the CMS
ICD-10-CM tabular order files for FY2022, FY2023 and FY2026, not transcribed by hand.
The machine-readable output is `data/reference/icd10-n80-codes.csv` in this folder.

**§5.2 (the pain comparison series) is also verified** — same method, against FY2016,
FY2017, FY2019–FY2026. Output: `data/reference/icd10-pain-comparison-codes.csv`.

Both lists were generated from the files, not transcribed. Aggregator code-lookup sites
disagreed with each other and with CMS during this check; prefer the CMS files.

### 5.1 Endometriosis & adenomyosis

**ICD-10-CM, FY2023 onward (Oct 1 2022 →)** — *verified against the CMS tabular order
files for FY2022, FY2023 and FY2026.*

This was not a tweak. The N80 category went from **10 codes (9 billable)** in FY2022 to
**178 codes (138 billable)** in FY2023, and the structure is byte-identical through
FY2026 — it landed in one update and has not moved since.

Three axes were added at once: **anatomic site**, **depth** (superficial vs deep vs
unspecified), and **laterality** (right / left / bilateral / unspecified). Every FY2022
code except `N80.6`, `N80.8` and `N80.9` became a non-billable header with children
underneath it.

**Full machine-readable list: `data/reference/icd10-n80-codes.csv`** in this folder — all 178 codes with
billable flag, official description, organ group, depth, laterality, and whether the code
existed before FY2023. Use that file to build the query, not a hand-typed list.

**Organ structure (billable code counts in parentheses):**

| Branch | Site | Detail added in FY2023 |
|---|---|---|
| `N80.0-` | Uterus **(4)** | depth; **`N80.03` = adenomyosis**, its first dedicated code |
| `N80.1-` | Ovary **(12)** | depth × laterality |
| `N80.2-` | Fallopian tube **(12)** | depth × laterality |
| `N80.3-` | Pelvic peritoneum **(46)** | anterior/posterior cul-de-sac, pelvic sidewall, pelvic brim, **uterosacral ligaments** (`N80.3A-`/`3B-`/`3C-`), each × depth × laterality |
| `N80.4-` | Rectovaginal septum / vagina **(3)** | with / without vaginal involvement |
| `N80.5-` | Intestine **(19)** | rectum, sigmoid, cecum, appendix, other colon, small intestine, each × depth |
| `N80.6` | Cutaneous scar **(1)** | unchanged |
| `N80.A-` | **Bladder & ureters (15)** | bladder × depth; ureter × depth × laterality |
| `N80.B-` | **Cardiothoracic space (8)** | pleura, lung, diaphragm (× depth), pericardium, mediastinum |
| `N80.C-` | **Abdomen, extrapelvic (8)** | anterior abdominal wall (by layer), umbilicus, inguinal canal, extra-pelvic peritoneum |
| `N80.D-` | **Pelvic nerves (8)** | sciatic, obturator, pudendal, femoral, sacral nerve roots, sacral splanchnic |
| `N80.8` | Other specified site **(1)** | unchanged |
| `N80.9` | Endometriosis, unspecified **(1)** | unchanged |

Note the letter branches sit **between** `N80.6` and `N80.8` in the tabular, and the
uterosacral codes use letters *inside* `N80.3` (`N80.3A1`, `N80.3B2`, …). A naive
`N80.0`–`N80.9` numeric range or a `LIKE 'N80[0-9]%'` pattern **silently drops all 39
billable codes in the four letter branches** (15 + 8 + 8 + 8; the CSV flags 31 of them as
extrapelvic, and the 8 pelvic-nerve codes are not). Neither pattern drops the 12 uterosacral
codes, which begin `N80.3`; a stricter digits-only pattern such as `^N80\.[0-9]+$` drops
those as well. Match on the `N80` prefix, or join to the CSV.
*(Corrected 28 Dec 2026: this previously said 32 codes and included the uterosacral ones.)*

**The letter branches are the ED story.** `N80.A-`, `N80.B-`, `N80.C-` and `N80.D-`
are exactly the disease that presents to an emergency department as something else:
diaphragmatic and pleural endo as chest pain or recurrent pneumothorax, bowel endo as
obstruction, ureteral endo as flank pain or hydronephrosis, bladder endo as hematuria or
recurrent "UTI," sciatic-nerve endo as back and leg pain. A woman arriving with
catamenial chest pain is not getting an `N80` code — she is getting a chest-pain code and
a workup. Run these as a named sub-series; it is the sharpest version of the
diagnostic-delay argument.

**But expect suppression.** With 138 billable codes slicing a condition that is
under-coded in EDs to begin with, the granular cells will be small, and HCUP suppresses
small cells. Plan to analyze at the **branch level** (uterus / ovary / tube / peritoneum
/ intestine / bladder-ureter / thorax / abdomen / nerve) rather than the individual code
level, and report the full `N80` rollup as the headline.

**Consequences for the trend:**
- **Combined trend:** roll everything up to `N80` across all years. This is the only
  series that is continuous.
- **Adenomyosis alone (`N80.03`), depth, laterality, and every extrapelvic site:**
  available **only from FY2023 forward**. Earlier years physically cannot express them.
  State the start date in the footnote, and confirm the most recent NEDS year-file
  actually covers FY2023+ before promising any of these cuts.

**ICD-10-CM, Oct 2015 – Sep 2022**

| Code | Description |
|---|---|
| N80.0 | Endometriosis of uterus (**includes adenomyosis** in this era — no separate code) |
| N80.1 | Endometriosis of ovary |
| N80.2 | Endometriosis of fallopian tube |
| N80.3 | Endometriosis of pelvic peritoneum |
| N80.4 | Endometriosis of rectovaginal septum and vagina |
| N80.5 | Endometriosis of intestine |
| N80.6 | Endometriosis in cutaneous scar |
| N80.8 | Other endometriosis |
| N80.9 | Endometriosis, unspecified |

**ICD-9-CM (before Oct 1 2015)** — `617.0`–`617.9`, same anatomic structure
(`617.0` = uterus = adenomyosis).

### 5.2 Comparison series — pelvic/abdominal pain in women — *verified*

Checked against the CMS tabular order files for FY2016, FY2017, FY2019–FY2026. The draft
version of this section had three errors; they are corrected below and flagged so they
don't get reintroduced.

**Full list with validity windows: `data/reference/icd10-pain-comparison-codes.csv`** in this folder,
including the codes to deliberately exclude and why.

**Tier 1 — core pelvic** (the defensible narrow definition)

| Code | Description | Valid |
|---|---|---|
| `R10.2` | Pelvic and perineal pain | FY2016 – **FY2025 only** |
| `R10.20`–`R10.24` | Pelvic and perineal pain by side; suprapubic pain | **FY2026+** |
| `N94.4` | Primary dysmenorrhea | all years |
| `N94.5` | Secondary dysmenorrhea | all years |
| `N94.6` | Dysmenorrhea, unspecified | all years |

`N94.5` deserves attention on its own. Secondary dysmenorrhea *means* painful periods
from an underlying pelvic condition — it is the code a clinician reaches for when they
suspect exactly what EndEndo exists to find, without naming it.

**Tier 2 — lower abdominal**: `R10.30`, `R10.31`, `R10.32`, `R10.33`. Stable all years.

**Tier 3 — nonspecific abdominal**: `R10.84`, `R10.9`, optionally `R10.0` (acute abdomen)
and `R10.85` (multiple sites, FY2026+). `R10.9` is enormous and will swamp everything
else; include it only in a clearly labeled outer tier.

**Tier 4 — endo-adjacent symptom**: `N94.10`–`N94.19` (dyspareunia), `N94.89`, `N94.9`,
optionally `N94.0`. **`N94.12` deep dyspareunia is a cardinal endometriosis symptom** and
was missing from the draft list entirely.

**Tier 5 — extrapelvic match, FY2026+ only**: `R10.A0`–`R10.A3` flank pain. Pairs
directly with ureteral endo (`N80.A-`). Too new for any NEDS file you can buy today;
note it for later years.

**Deliberately excluded** (stated so the choice is visible, not accidental): upper
abdominal and epigastric pain `R10.1-`; all tenderness codes `R10.81-`, `R10.82-`,
`R10.8A-` (clinician exam findings, not presenting complaints); `R10.83` colic;
vaginismus `N94.2`; PMS `N94.3`; vulvodynia `N94.81-` (a distinct condition, frequently
comorbid — count it separately if it interests you, don't fold it in).

#### The three draft errors, named

1. **`R10.2` is not usable as a single code past Sep 30 2025.** It became a non-billable
   header in FY2026 and split into `R10.20`–`R10.24`. It is still correct for every NEDS
   year currently purchasable, so this is a forward-compatibility problem, not a
   today problem — but a query written as `R10.2` only will return nothing once the 2026
   file exists.
2. **Dyspareunia was omitted.** `N94.1` was a single billable code in FY2016 and split
   into `N94.10`–`N94.19` on **Oct 1 2016**. Calendar-year NEDS 2016 therefore straddles
   that split: Jan–Sep 2016 discharges carry `N94.1`, Oct–Dec carry `N94.1x`. Capture
   both for 2016.
3. **Flank pain had no code until FY2026.** There was no way to express it as a distinct
   presenting complaint before Oct 1 2025 — relevant because it is how ureteral endo
   actually arrives in an ED.

**Tiering discipline.** Report Tier 1 as the headline comparison and add outer tiers as
labeled sensitivity ranges. Decide the tier boundary before you see the numbers and state
it in every chart footnote. Both narrow and broad are defensible; moving the boundary
after seeing results is not.

### 5.3 CCSR — *verified, and it splits the project in two*

Checked against **CCSR for ICD-10-CM Diagnoses v2027.1** (FY2027, released Nov 2026),
downloaded from HCUP. Per-code mapping saved as `data/reference/ccsr-categories-of-interest.csv`
(default assignments only, so cross-listed codes are not in it).

**v2027.1 is the file this list was checked against, not the version HCUPnet applied.**
HCUPnet built 2016–2019 with v2021.2, 2020 with v2022.1 and 2021 with v2023.1, and does
not state the version for 2022–2023. `GEN019` and `GEN021` hold the same codes in each;
see [`notes/ccsr-version-check.md`](notes/ccsr-version-check.md).

| CCSR | Category | Codes in it | How many are ours | Usable? |
|---|---|---|---|---|
| **`GEN019`** | **Endometriosis** | 144 | **144 — all of N80, nothing else** | **Yes. Clean.** |
| `GEN021` | Menstrual disorders | 16 | 3 (`N94.4`/`.5`/`.6`) | **No — 19% of codes** |
| `SYM006` | Abdominal pain and other digestive/abdomen signs and symptoms | 76 | 14 | **No — 18% of codes** |
| `SYM019` | Flank pain and tenderness | 7 | 4 | Marginal; FY2026+ anyway |
| `GEN025` | Other specified female genital disorders | 109 | dyspareunia sits here | No |

**`GEN019` is a gift.** Every one of the 144 N80 codes maps to it and nothing else does.
One CCSR category = the entire endometriosis family, expansion handled, no code list to
maintain. Query A is a free HCUPnet query, today.

**The comparison series cannot be done with CCSR.** Not "less precisely" — not at all:

- `GEN021` would count amenorrhea, oligomenorrhea, heavy and irregular bleeding and
  hematocolpos alongside dysmenorrhea. Dysmenorrhea is 3 of 16 codes. **`N94.5` secondary
  dysmenorrhea cannot be isolated.**
- `SYM006` buries pelvic pain in a digestive bucket with hepatomegaly, ascites, jaundice,
  flatulence and fecal incontinence. Pelvic and lower-abdominal pain is 14 of 76 codes.
- Dyspareunia lands in `GEN025` with 109 codes of unrelated gynecologic conditions.

**So the two queries now have different price tags:**

| | Query A — endo ED visits | Query B — the diagnostic-delay gap |
|---|---|---|
| Source | HCUPnet, `GEN019` | NEDS year-files, raw ICD codes |
| Cost | Free | DUA training + purchase |
| Effort | An afternoon | Weeks, incl. approval |
| Status | **Go** | Blocked on Track B |

**That open question is now closed — and the answer is no.** *(resolved 2026-12-13)*

The HCUPnet Diagnoses dashboard states it outright, on the page:

> HCUPnet no longer offers the option to query individual ICD-9-CM or ICD-10-CM codes.
> ... For analyses performed at the level of individual ICD-9-CM or ICD-10-CM codes,
> please purchase HCUP data through the Central Distributor.

So HCUPnet is **CCSR-only, permanently**. There is no setting, no workaround, no amount
of query effort that produces code-level counts. Query B is blocked on Track B purchase
and always was. Stop looking for a free route to it.

AHRQ does publish annual per-code discharge counts in the 'Data Elements' section of the
[NEDS documentation](https://hcup-us.ahrq.gov/db/nation/neds/nedsdbdocumentation.jsp),
which is worth a look — but those are national totals with no stratification by age, sex,
payer or visit type, so they cannot carry Query B either.

## 6. Trend breaks — two discontinuities that will fake a finding

**1. FY2023 ICD-10-CM expansion (Oct 1 2022).** N80 went from **9 billable codes to 138**
overnight (§5.1). Trending any individual subcode across this boundary manufactures a
cliff that is pure coding artifact — the FY2022 side of the line is a structural zero,
not a real one. **Roll up to the `N80` category** for trend continuity. Adenomyosis
(`N80.03`), depth, laterality and all extrapelvic sites are FY2023-forward only; report
them as their own short series and say so in the footnote.

A second-order effect worth watching: a 178-code structure invites more specific coding,
so part of any post-2022 rise in `N80` capture may be **coding behavior rather than
incidence**. Do not attribute a 2023 uptick to disease trend without saying this out
loud.

**2. ICD-9 → ICD-10 transition (Oct 1 2015).** Do not splice `617.x` and `N80.x` into one
continuous line. Treat pre- and post-2015 as two series, plotted with a visible break.

**2b. Pain-code changes on the comparison side (Oct 1 2016 and Oct 1 2025).** The
comparison series has its own breaks, independent of N80: dyspareunia split on Oct 1 2016
(mid-way through calendar 2016), and `R10.2` split into `R10.20`–`R10.24` plus new flank
pain codes on Oct 1 2025. Handle them in the code list (§5.2), not in the chart.

**3. COVID (2020–2021).** ED volumes collapsed across all causes in 2020 and recovered
unevenly. Any 2020 datapoint is an outlier for reasons unrelated to endometriosis. Label
it; do not fit a trendline through it.

---

## 7. Denominators — report rates, not just counts

Raw visit counts rise with population growth. A rising count alone proves nothing.

Report **both**:
- Absolute weighted visit count
- **Rate per 100,000 women aged 18–44**, using Census/ACS population denominators for the
  matching year and age band

If HCUPnet's age bands don't match your denominator's bands exactly, say which bands you
used. HCUP canned tables commonly use 18–44 / 45–64 / 65–84 / 85+, which makes 18–44 the
practical reproductive-age proxy even though clinically you might prefer 15–49.

---

## 7.1 Access gradient — three independent measures *(results, 2023)*

Pulled 2026-12-13 from HCUPnet, treat-and-release ED visits, 2023, all-listed, **all ages
and both sexes**. Full tables in `notes/tr-payer-2023.md`, `notes/tr-income-2023.md`,
`notes/tr-urbanrural-2023.md`; raw values in the matching `.csv` files.

The question each answers: *is endometriosis distributed differently from other
gynecologic presentations seen in the same setting?*

### The three measures, as endometriosis ÷ menstrual disorders

| Measure | Ratio | Direction |
|---|---|---|
| High income (ZIP Q4) | **1.67×** | endo skews higher |
| Private insurance | **1.38×** | endo skews higher |
| Metropolitan | 1.04× | ceiling-limited, uninformative |
| Rural | **0.80×** | endo skews lower |
| Low income (ZIP Q1) | **0.72×** | endo skews lower |
| Medicaid | **0.72×** | endo skews lower |

Endometriosis has the **highest private-payer share and the highest high-income share**
of all four comparison categories, and the lowest Medicaid and low-income shares.

### Why three measures and not one

Each fails in a different way, which is the whole point of running all three.
**Correction (16 Dec 2026):** the income row below previously read "largely immune to that
age mechanism." That overstated it. See §8.2 — the measured age composition shows a
twelvefold difference in adolescent share between endometriosis and menstrual disorders,
which moves every one of the three measures, income included. All three share the
confounder; they do not fail independently.

| Measure | Its specific weakness |
|---|---|
| **Payer** | Confounded by age composition — menstrual disorders skew younger, and adolescents skew Medicaid/CHIP. The gap may be age, not access. |
| **Community income** | ZIP-code attribute rather than an entitlement, so it is not tied to age the way payer is — but it is **not** immune to age composition, as an earlier draft of this table claimed. Adolescents live in their parents' ZIPs, and a 13-point difference in adolescent share shifts the income mix too. Strongest effect of the three, and still unstandardized. |
| **Urban/rural** | Immune to both, but metropolitan is 82–87% for every category, so only the rural side discriminates. Weakest of the three. |

The urban/rural result also reads differently against the population baseline (~86%
metropolitan): endometriosis sits essentially *at* baseline, while abdominal pain and
menstrual disorders are *more rural* than baseline. So it is less "endo is urban" than
"the controls are rural" — a softer claim, and it should not lead.

### Also: the gradient survives in treat-and-release

The payer gradient was first found in **admitted visits only**, which are 23% of the
total. Re-running it in treat-and-release — the other 74% — reproduces it, and the
private skew is *larger* there (1.38× vs 1.25× admitted). The Medicaid deficit is
essentially unchanged (0.72× vs 0.75×). This was the stress test the finding needed.

### What is and is not defensible

> **Superseded by §8.2 (16 Dec 2026).** The gradient is unresolved and is out of the lead
> paper. The three measures share one confounder, so their agreement is not independent
> support. The text below is kept as a record.

**Defensible:** *endometriosis ED visits are distributed toward higher-income communities
and private coverage, relative to other gynecologic presentations seen in the same
setting.* Three measures, three failure modes, same direction.

**Not defensible on this evidence:** any causal claim about diagnostic access; any
age-standardized effect size; any statement of the form "N women are misdiagnosed."
Frame it as *diagnosis is distributed along insurance and income lines* — which is what
the data shows — and nothing stronger.

---

## 8. Known limitations — state these before anyone asks

- **Visits, not people.** Cannot produce per-patient rates. A single high-utilizing
  patient with twelve visits is indistinguishable from twelve patients with one each.
- **Diagnosed population only.** Undiagnosed endo is invisible. All counts are floors.
- **Coding completeness varies.** Whether a secondary endo code gets recorded in a busy
  ED is inconsistent across hospitals and years.
- **Race/ethnicity is limited or absent in NEDS** depending on year — a real constraint
  if you want to speak to disparities, which matters for this condition. Check the
  variable availability for each year-file before promising an equity cut.
- **Weighted survey estimates.** Must be reported with standard errors or confidence
  intervals. HCUP suppresses small cells; expect gaps in granular breakdowns.
- **HCUPnet allows exactly one Characteristic per query.** Age, sex, payer, income and
  urban/rural cannot be crossed with each other. This is architectural, not a UI
  annoyance. **Every §7.1 result is therefore unstandardized for age and sex**, and no
  amount of querying fixes it — a payer × age cross-tab requires purchased NEDS.
- **Unstratified ratios mislead, badly.** The unrestricted admitted `SYM006`:`GEN019`
  ratio is 68:1; age- and sex-restricted it is ~8.8:1. The unstratified rate decline is
  −4.8% against −16.4% restricted. Errors of this kind have run in the direction that
  flatters the argument. Restrict before comparing, every time.
- **`GEN023` Menopausal disorders is defective and is excluded from all analysis.**
  It runs 97,268 → 360,753 → 490,541 → 31,240 across 2018–2021 — a 9× rise then a 94%
  collapse. That is a classification artifact, not a finding.
- **HCUPnet does not always display a residual row.** For urban/rural the two shown
  levels sum to 98.6–99.5%; the unreported remainder is invisible. Always cross-check
  category totals across pulls — that is how the §7.1 numbers were validated.

---

## 8.1 What NEDS records about insurance — and what it does not

*Verified 2026-12-14 against the full NEDS data-element list,
[hcup-us.ahrq.gov/db/nation/neds/nedsdde.jsp](https://hcup-us.ahrq.gov/db/nation/neds/nedsdde.jsp).*

**There is no dependent / policyholder-relationship field in NEDS. There never has been.**
The complete alphabetical data-element list, 2006 to current, contains exactly two
insurance variables:

| Element | Meaning | Years | File |
|---|---|---|---|
| `PAY1` | Expected **primary** payer, uniform | 2006+ | Core |
| `PAY2` | Expected **secondary** payer, uniform | 2006+ | Core |

Both are coded as payer *category* — Medicare, Medicaid, private insurance, self-pay,
no charge, other. Neither carries subscriber-versus-dependent status, relationship to
policyholder, plan type, group number, or employer. The field that would answer the
question — `EMPREL` in Merative MarketScan, the patient-relationship code in Optum
Clinformatics — is a **commercial claims** variable. NEDS is an all-payer *discharge*
abstract built from state billing records, and that field is not in it at any tier,
including purchased year-files. Buying NEDS does not fix this.

**Can dependent status be assumed from age? No — and the ambiguity is the reason.**
"Dependent" collapses three different things:

1. **A child on a parent's plan.** The ACA permits this to age 26, so a privately
   insured 18–25-year-old is *often* one. Plausible, but it is an inference about a
   distribution, not a fact about a visit.
2. **A spouse or partner on someone else's plan.** Common at every adult age, invisible
   to any age rule, and the group most likely to be mislabelled by one.
3. **A policyholder in their own right.** The default assumption above ~26, also wrong
   a meaningful share of the time.

An age-based assumption is only defensible for group 1, only for ages 18–25, and only
as a bound rather than a classification. **Do not label individual visits.** If the
analysis needs the distinction, the data source has to change — MarketScan, Optum, or
an all-payer claims database — not the inference.

### Why this question was asked, and the part of it that *is* answerable

The motive is the §7.1 age confounder: if endometriosis patients are older than
menstrual-disorder patients, the private-insurance gap may be age composition rather
than access. Dependent status was a proxy for that. It is unavailable — but the
confounder itself is partly measurable, free, today:

1. **Pull `Patient Age Group` as the Characteristic** for all four categories,
   treat-and-release, 2023. **Four HCUPnet queries** — one per category, because the
   Diagnoses multi-select cannot be trusted across pulls (§9.1). Four more if the
   admitted side is wanted too. This gives the age *composition* of each category — the size of the confounder, stated rather than
   feared. The Medicare shares (endo 6.4%, menstrual 2.2%, abdominal pain 18.5%) already
   prove the compositions differ; this measures by how much.
2. **Then indirect standardization**, if an external age × payer reference for ED visits
   can be sourced (HCUP Statistical Briefs, or NHAMCS). Apply the national payer mix for
   each age band to each category's age distribution, producing the payer mix you would
   *expect* from age alone, and compare it to the observed one. The residual is the part
   age cannot explain. This is a real method, not a patch — but it is only as good as
   the reference table, and HCUPnet cannot supply that table itself (§8, one
   Characteristic per query).
3. **The clean answer stays Track B.** In purchased NEDS, `PAY1` × `AGE` is a two-line
   cross-tab and the question evaporates.

### Three other things the data-element list settled

- **`RACE` exists in NEDS Core for 2019–2022 only** — not 2023+, and not before 2019.
  An equity cut by race is possible, but on a four-year window that excludes the most
  recent data and straddles COVID. Check before promising it (§8 already warns that
  variable availability shifts by year-file; this is the concrete instance).
- **`PL_NCHS` ran 2013–2022 and was replaced by `PL_NCHS2` (collapsed) in 2023+.** This
  is *why* the 2023 urban/rural pull returned only two levels (§7.1) — it is a genuine
  change in the source variable, not an HCUPnet display choice. A longer urban/rural
  series will cross this break and must be treated like any other coding discontinuity
  (§6).
- **`ZIPINC_QRTL` is a true quartile in the raw data.** HCUPnet collapses it to
  Low / Middle / High; purchased NEDS gives all four quartiles. The §7.1 income result
  is therefore coarser than the underlying data, and Q1-versus-Q4 on real quartiles is
  available on Track B.

---

## 8.2 Age composition — the confounder, measured *(2026-12-16)*

§7.1 named age composition as the payer gradient's specific weakness but never measured
it. It is now measured, and it is material.

### Where the data came from

No new HCUPnet queries were needed. Sixteen exports already on disk from the 18 Nov
session carry **all four CCSR categories crossed with Patient Age Group**, for both
treat-and-release and admitted visits, across **2016–2023** — eight years, not the single
year originally planned. They are merged into `data/processed/age-composition-2016-2023.xlsx` (357 rows,
tidy, one sheet plus a readme) and the matching CSV.

Three independent checks, all passed:

- Percent shares sum to 100 within every (year, visit type, category) group — 0 of 64
  groups out of range; the shortfall from 100 is exactly the suppressed 85+ cell.
- 2023 treat-and-release band sums reconcile to known totals: endometriosis 54,938 vs
  54,987 (gap 49), menstrual disorders 262,979 vs 263,032 (gap 53) — both gaps equal to
  the suppressed cell.
- Every cell of the 14 Dec standalone GEN019 export reproduces exactly in the merged
  file, from a different source export.

The exports also carry **standard errors on every cell** and rate per 100,000 alongside
counts — neither of which the on-screen tables showed. §8 has always required intervals;
they are now available, and Charts 1 and 2 can carry real confidence bands.

### The result (2023, treat-and-release)

| Age band | Endometriosis | Menstrual disorders |
|---|---|---|
| 1–17 | **1.13%** | **14.18%** |
| 18–44 | 80.72% | 76.26% |
| 45–64 | 16.37% | 9.47% |
| 65–84 | 1.69% | 0.07% |
| 85+ | suppressed | suppressed |

A **twelvefold difference in adolescent share**, and endometriosis also runs older at the
top end.

### Why this is decisive for §7.1

The age difference points in the **same direction as both headline gradient claims**.
Adolescents are disproportionately Medicaid/CHIP, inflating menstrual disorders' Medicaid
share. Older adults carry employer-private and Medicare, inflating endometriosis's private
and Medicare shares — consistent with the observed Medicare 6.4% vs 2.2%. An entirely
innocent age story reproduces the *sign* of the whole §7.1 finding, and HCUPnet cannot
cross two characteristics, so it cannot be standardized away here.

§12 set the rule before this data was seen: *if they diverge sharply, it stays out until
Track B.* They diverge sharply. **The access gradient comes out of the lead paper.** It
is not retracted — it is unresolved, and resolving it needs the year-files (§9.2), where
age and payer can be crossed directly.

This also forces the §7.1 correction now recorded there: community income is not immune
to the mechanism either.

### Note on the source files

The sixteen exports are in `sources/hcupnet-exports/`. They are the provenance for the
merged workbook, and `analysis/check.py` compares the two cell by cell. The 14 Dec standalone
`GEN019` export used in the third check above is not in the repository.

---

## 9. How to run it

### 9.0 Division of labor and links

The split is not about capability, it's about identity and consent. Anything that
requires **you** — your name on an agreement, your account, your card, your signature —
is yours. Everything mechanical is mine.

| # | Step | Link | Who |
|---|---|---|---|
| 1 | Open HCUPnet, read and **accept the Data Use Agreement** | [datatools.ahrq.gov/hcupnet](https://datatools.ahrq.gov/hcupnet) | **You** — accepting an agreement is yours, not mine. *(2026-12-13: you explicitly authorised me to accept it in the in-app browser, a separate session from your Chrome. Recorded here because that authorisation was per-session and does not carry forward.)* |
| 2 | Go straight to the Diagnoses dashboard | [`?tab=emergency-department-setting&dash=44`](https://datatools.ahrq.gov/hcupnet?tab=emergency-department-setting&dash=44) | Either — this URL skips the setting picker |
| 3 | Run each year × series × filter combination | same | **Me**, driving the dashboard directly. See the §9.1 automation warning first |
| 4 | Build the code lists | — | **Done** — `data/reference/icd10-n80-codes.csv`, `data/reference/icd10-pain-comparison-codes.csv` |
| 5 | Verify codes against primary source | [CMS ICD-10-CM files](https://www.cms.gov/medicare/coding-billing/icd-10-codes) | **Done** — FY2016, FY2017, FY2019–FY2026 |
| 6 | Look up the CCSR category id for endometriosis | [HCUP CCSR for diagnoses](https://hcup-us.ahrq.gov/toolssoftware/ccsr/dxccsr.jsp) | **Me** |
| 7 | Confirm the newest NEDS data year released | [NEDS overview](https://hcup-us.ahrq.gov/nedsoverview.jsp) | **Me** |
| 8 | Pull Census/ACS denominators (women 18–44 by year) | [data.census.gov](https://data.census.gov) · [Population estimates](https://www.census.gov/programs-surveys/popest.html) | **Me** |
| 9 | Stack CSVs, compute rates, SEs, ratios, charts | — | **Me** |
| 10 | Write the limitations and footnotes | — | **Me** (§8 is the draft) |
| 11 | Pull the access-gradient characteristics (payer, income, urban/rural) | same | **Done 2026-12-13** — §7.1 |

**Only if HCUPnet proves too coarse (Track B):**

| # | Step | Link | Who |
|---|---|---|---|
| 12 | Complete the **HCUP DUA training** (~15 min, free) — record your certification code and date | [HCUP DUA training](https://hcup-us.ahrq.gov/tech_assist/dua.jsp) | **You** — it certifies a person |
| 13 | Create a Central Distributor / CDORS account, **sign the DUA** | [cdors.ahrq.gov](https://cdors.ahrq.gov) · [User guide (PDF)](https://cdors.ahrq.gov/HCUP/pdf/AHRQ_HCUP_Central_Distributor_User_Guide.pdf) | **You** — account creation and signature |
| 14 | **Purchase** the NEDS year-files | same | **You** — payment |
| 15 | Load, weight with `DISCWT`, aggregate with survey variance | — | **Me** |
| 16 | Questions to AHRQ | `HCUPDistributor@ahrq.gov` | **You** — it should come from you; I can draft it |

**What I will not do, so you're not waiting on it:** create accounts, accept or sign
agreements on your behalf, complete training that certifies you, enter your name, email,
affiliation or payment details into any form, or make a purchase. Ask and I'll draft the
text, prefill nothing, and hand it to you.

---

### 9.1 Track A — HCUPnet (start here, free, today)

**Direct link to the right dashboard**, skipping the setting picker:
[`datatools.ahrq.gov/hcupnet?tab=emergency-department-setting&dash=44`](https://datatools.ahrq.gov/hcupnet?tab=emergency-department-setting&dash=44)

1. Click **Cross-Sectional** in the left panel. *(The default **Trends** tab gives a year
   range but locks Characteristics to `Overall` — it cannot do any of the §7.1 cuts.
   Cross-Sectional gives the Characteristics dropdown but **one year at a time**. That
   trade-off is why every series here was pulled year by year.)*
2. Set **Diagnoses** first, before anything else — see the warning below
3. Set **Year** (one year per query)
4. **Principal/First-listed or All-listed** → `All-Listed` (§3.1)
5. **Type of ED Visit** → `Treat-and-release` or `ED visits resulting in hospital
   admission`. These are separate pulls; there is no combined option
6. **Characteristic** → one of `Overall`, `Patient Age Group`, `Patient Sex`,
   `Patient Urban/Rural Residence`, `Patient Community-level Income`, `Expected Payer`,
   `Hospital Ownership`, `Hospital Urban/Rural Location`, `Hospital Trauma Level`.
   **Only one.** They cannot be crossed (§8)
7. Read the table, or use **Download Data** for an .xlsx
8. Stack into one long table: `year, series, visit_type, characteristic, level, visits, pct`

#### Automation warning — the Diagnoses multi-select is unreliable

Learned the hard way on 2026-12-13. The filter is a Tableau widget, not real DOM, so it
is invisible to accessibility-tree tools and must be driven by coordinates:

- **The in-filter search box does not clear between queries.** Typing a second code
  appends, producing `GEN019GEN021` and "No matches". Select the existing text with a
  triple-click *on the input itself* before typing — the input sits ~10 px above the first
  result row, and missing it by a few pixels silently types into nothing.
- **Closing the dropdown by clicking the chart area silently resets prior selections.**
  Close it by clicking the Diagnoses field itself.
- **The field label lies.** It shows `(None)` or `(All)` while boxes are visibly ticked.
  Trust the rendered table, never the label.
- **Reliable method: one category per pull.** Slower, but it does not drop selections.
  Then cross-check category totals across pulls — if the same category totals the same
  number under two different Characteristics, nothing was lost. That check is what
  validated every §7.1 figure.

Row geometry shifts with page scroll position, so re-measure coordinates after scrolling
rather than reusing them.

**Budget:** an afternoon per characteristic × visit-type × year set. Zero dollars.

### 9.2 Track B — NEDS year-files (when HCUPnet is too coarse)

Move here if HCUPnet locks you to principal diagnosis, won't give you the age bands you
need, or suppresses the cells you care about.

1. Complete the **HCUP Data Use Agreement training** (online, free, required)
2. Purchase NEDS year-files from the **HCUP Central Distributor**
3. Load the core file plus the ED diagnosis file per year
4. Filter: `FEMALE = 1`, age in range, **any** diagnosis field matching the code list
5. **Apply the discharge weight (`DISCWT`)** — unweighted counts are simply wrong, and
   this is the most common error in amateur HCUP analysis
6. Use the stratum and cluster design variables for correct variance estimation; do not
   compute naive standard errors on a complex survey sample
7. Aggregate to year × series × age band

Python (`pandas` + `samplics` or `statsmodels`) or R (`survey` package) both work. R's
`survey` package handles the complex design more cleanly if you're unsure.

---

## 10. Deliverable

One table and two charts:

- **Table:** year × series (endo-coded / pain-coded) × age band → visits, rate per 100k, CI
- **Chart 1 (from §6, §7) — built:** `charts/chart1-ed-rate-trend.html`. Two panels on a
  shared year axis: the treat-and-release and admitted rates per 100,000 women 18–44 as two
  lines, each with a 95% confidence ribbon, and below them the admitted share. *(Rewritten
  28 Dec 2026. This paragraph still described the stacked-area and indexed panels that
  §10.1 replaced on 16 Dec.)* The Oct 2022 N80 expansion is marked at three-quarters through calendar 2022,
  2020–21 is shaded as COVID-affected with *do not fit a trend through these points* on
  the chart, and the left edge carries a break marker stating that the series starts in
  2016 because AHRQ excludes 2015 and `617.x` is never spliced on.

  The two dispositions are parts of one entity, so they take two steps of one blue ramp
  rather than separate categorical hues. That keeps blue
  meaning *endometriosis* across all three charts — in Chart 3 a second hue would have
  meant *menstrual disorders*, and reusing it here for *admitted* would have been a trap.

- **Chart 2 (from §4) — built:** `charts/chart2-gap-and-ratio.html`. Endometriosis against
  menstrual disorders, treat-and-release, per 100,000 women 18–44, with the ratio below it
  plotted **from zero** — because the claim being made is that the ratio is flat, and a
  zoomed axis would turn survey noise into a trend. The Oct 2022 expansion is marked and
  the ratio shows no detectable step across it: 4.87× in 2016, 4.52× in 2023.

  The chart carries **PROXY SERIES — NOT THE DIAGNOSTIC-DELAY MEASURE** inside the plot
  area, for the same reason Chart 3 carries its age/sex warning there: a cropped screenshot
  must not be able to shed it. Abdominal pain (`SYM006`) is deliberately absent — HCUPnet
  reports it for both sexes, so it cannot go on a per-100,000-women axis, and mis-scaling
  it would have been worse than omitting it.
- **Chart 3 (from §7.1) — built:** `charts/chart3-access-gradient.html`. The access
  gradient — endometriosis vs the three control categories across payer, community income
  and urban/rural, grouped horizontal bars on one shared 0–90% axis, in one panel.
  Carries *Unstandardized for age and sex* as a visible annotation inside the plot, not
  only in the footnote. Self-contained HTML, no network dependencies: hover and keyboard
  tooltips, a data-table view holding every plotted value as both percent and weighted
  visit count, a light/dark toggle, and the full source footnote. Only the endometriosis
  bar is direct-labelled in each group — the axis, tooltip and table carry the rest.

  Two things the chart deliberately does **not** do: it does not plot the ratios from the
  §7.1 table (a ratio of two unstandardized shares invites the effect-size reading §8
  forbids), and it does not rank or re-colour categories by value — colour follows the
  category, fixed, in every panel.

Every chart gets a footnote naming the database, years, diagnosis-field logic, code
version, and denominator source.

---

### 10.1 Confidence intervals, and the claim they withdrew *(2026-12-16)*

HCUPnet's Excel exports carry standard errors on every cell. They were added to Charts 1
and 2 on 16 Dec 2026 as 95% confidence ribbons, computed as `1.96 × SE ÷ Census
denominator` (the denominator treated as known). Attaching them changed a headline.

Weighted least-squares trends on the 2016–2023 series, women 18–44:

| Series | Trend | _p_ | Excluding 2020–21 |
|---|---|---|---|
| Treat-and-release rate | −2.87 per 100,000/yr | **0.0001** | −2.69, _p_ = 0.0002 |
| Admitted rate | +0.27 per 100,000/yr | 0.11 — **not significant** | +0.29, _p_ = 0.098 |
| Admitted share | +0.81 points/yr | **< 0.0001** | +0.76, _p_ = 0.0002 |

**The claim that the admitted rate rose ~15% does not survive its own error bars and is
withdrawn.** It was an endpoint-to-endpoint reading (19.3 → 22.1) of a series whose yearly
intervals all overlap. What survives is that the treat-and-release rate fell, no significant change was detected in
the admitted rate, and the **share** admitted rose from 18.0% to 23.1%.

**Not significant is not the same as unchanged.** The admitted-rate interval is −0.06 to +0.60
per 100,000 per year, and the admitted *count* rose 21% (11,078 → 13,370, _p_ = 0.011). The
pattern is consistent with the milder end of the distribution leaving the ED, but these data
cannot show that directly.

**The result depends on the test, and the paper must say so.** The _p_-values above treat
HCUPnet's standard errors as known. Rescaling by residual scatter, the default in most
software, gives 0.0095, **0.044** and 0.0011 for the three rows. Known-SE is preferred because
the admitted points scatter less than their own survey errors (χ²/df = 0.40), so rescaling
understates the uncertainty.

**The decline is a step, not a slope.** Split at 2020, neither period shows a trend:

| Series | 2016–19 mean | 2020–23 mean | Change (95% CI) | Slope _p_ within each |
|---|---|---|---|---|
| Treat-and-release rate | 86.9 | 72.2 | −14.7 (−21.0 to −8.4) | 0.99, 0.72 |
| Admitted rate | 20.0 | 21.1 | +1.0 (−0.5 to +2.6) | 0.41, 0.64 |
| Admitted share | 18.7% | 22.6% | +3.9 pp (+2.1 to +5.6) | 0.58, 0.65 |

Excluding 2020–21 does not address this, because 2022–23 stay at the lower level. The split
was chosen after seeing the data: describe it, do not present it as pre-specified.

**The comparison categories do not show this to be specific to gynecology.** The admitted
share rose in all three gynecologic categories under both tests. For abdominal pain the
evidence is weaker and depends on the test (_p_ = 0.002 known-SE, 0.065 rescaled; χ²/df = 1.88,
so the known-SE test may overstate it), but its trend does not differ significantly from
endometriosis's (_p_ = 0.16). The admitted rate did not rise significantly in any gynecologic
category under the known-SE test. Every figure here is recomputed by `analysis/trends.py`.

Consequences applied the same day: Chart 1's second panel was changed from "indexed to
2016 = 100" (which implied both series moved) to the admitted share; Chart 1's first panel
was unstacked, because a confidence ribbon on a stacked band is meaningless; and the public
carousel and all three captions in the (unpublished) communication materials were
corrected, with the withdrawn claim recorded in their claims ledger so it cannot creep back.

The admitted-share interval uses the delta method assuming independence of the two counts.
They come from the same sample and are positively correlated, so the ribbon is conservative
— the result is, if anything, stronger than drawn.

---

## 11. Where this feeds EndEndo

- **Problem sizing** — investor deck, grant applications, press. Size it on the
  principal-diagnosis count, not the all-listed one. In 2023 (all ages) about 14,200 ED visits
  had endometriosis as the principal diagnosis (12,465 treat-and-release + 1,755 admitted),
  against about 73,900 that listed it anywhere (54,986 + 18,916): roughly one in five.
  Principal coding misses visits coded as pain, so 14,200 is a conservative figure, and the
  all-listed count is women who have endometriosis on the record, not visits made for it.
  *(Added 28 Dec 2026.)*
- **Payer ROI** — "faster specialist matching reduces avoidable ED utilization" is the
  argument an insurer will actually evaluate. **It is a hypothesis. Nothing in this project
  tests it**: these data describe ED use and cannot show that matching, or earlier care of
  any kind, reduces visits. Present it as a question to test, never as a finding. The SAS Episode Analytics framing
  (episodes of care, potentially avoidable complications, cost variation) is the
  vocabulary to use when presenting it.
- **Advocacy / content** — the diagnostic-delay gap is a citable, original stat
- **Equity framing (§7.1)** — **on hold.** Endometriosis ED visits do skew private-insured and
  higher-income relative to other gynecologic presentations, but age composition alone could
  produce that (§8.2). Do not use it as a finding until age and payer can be crossed (§9.2).
  Do **not** say *N women are misdiagnosed*, claim causation, or quote an effect size

---

## 12. Publication approach — *recommendation, 2026-12-14*

The project now holds two bodies of evidence of **very different strength**, and the
single biggest mistake available is to publish them together under one claim. Separate
them.

| | Trend findings (§6–§7, Charts 1–2) | Access gradient (§7.1, Chart 3) |
|---|---|---|
| Age-restricted | **Yes**, 18–44 | No — all ages |
| Sex-correct | **Yes for the gynecologic categories** (100% female in the 2023 sex cut; age cells are not split by sex) | No — both sexes |
| Denominator-matched | **Yes**, Census PEP | No — within-category shares |
| Controlled | **Yes**, three comparison categories | Yes, same three |
| Standardized | n/a | **No, and HCUPnet cannot** (§8) |
| Survives peer review as-is | **Probably** | **No** |

### The recommendation, in order

**1. Run the age-composition pull first. It is free and it is a decision point.**
Four HCUPnet queries — `Patient Age Group`, treat-and-release, 2023, one per category
(§8.1). If the age compositions of endometriosis and the controls are close, the payer
gradient is far more defensible and can go into the paper as a secondary finding. If
they diverge sharply, it stays out until Track B. **Do not decide this by argument when
it can be measured in one session.** *Done 16 Dec 2026: they diverge sharply, so it is out
(§8.2).*

**2. Preprint to medRxiv.** Free, timestamped, citable immediately, and every journal
named below accepts prior medRxiv posting. It establishes priority while the paper is
under review and gives EndEndo something to cite today instead of citing a local file.

**3. Submit as a Research Letter, not a full original-research article.** This is a
deliberate downsizing and it is the right call. Full articles in health-services
journals are expected to handle the NEDS complex survey design explicitly — strata,
clusters, `DISCWT`, design-corrected variance (§9.2). HCUPnet *hides* all of that behind
pre-computed estimates. A Research Letter — roughly 600 words, one figure, five
references — is exactly the size of what this evidence actually supports, and the format
reviewers accept for HCUP-derived descriptive findings.

Targets, ordered by fit rather than prestige:

| Venue | Format | Note |
|---|---|---|
| *Annals of Emergency Medicine* | Research Letter | Arguably the best fit — the finding is an **ED-utilization** finding as much as a gynecologic one, and the admitted-share divergence is squarely their subject |
| *Obstetrics & Gynecology* | Research Letter | The gynecologic framing; strong readership for this condition |
| *JAMA Network Open* | Research Letter | Highest visibility, lowest odds; HCUP research letters are an established genre there, so worth one attempt before stepping down |
| *Journal of Women's Health* | Original article | More attainable, and receptive to the equity framing if §7.1 is included |
| *AJOG Global Reports* / *F&S Reports* | Original article | Open access, attainable, fast |

**4. Lead with the 2020 step, not the gradient.** *(Rewritten 16 Dec 2026; the earlier text
led with the withdrawn ~15% rise. Corrected 28 Dec 2026 for the principal-diagnosis check.)*
The headline that survives scrutiny: among women 18–44, treat-and-release ED visits with
endometriosis on the record averaged 86.9 per 100,000 in 2016–19 and 72.2 in 2020–23, with
no recovery by 2023 on that all-listed definition, while no significant change was detected in the admitted
rate, so the share admitted rose from 18.7% to 22.6%. Present the comparison categories as
evidence that this is **not** specific to endometriosis: the admitted share rose in all
three gynecologic categories. Do not claim an established rise for abdominal pain, where the
result depends on the test (§10.1). **Say in the same breath what the principal-diagnosis
check found** (`final-analysis.md`, all ages): visits made *for* endometriosis were back at
their 2016 level in 2023, and their admitted share stayed near 14%, so the rising share is
in visits where endometriosis is a secondary diagnosis. Never write "visits for
endometriosis" about the all-listed series.

**5. The code-expansion null is the second strongest thing here and is undersold.** A
pre-specified comparison, a predicted effect, and a null: the FY2023 expansion from
9 billable `N80` codes to 138 produced no detectable change in the
menstrual-to-endometriosis ratio (4.87× → 4.52×, no step across the break). Report it with its
interval: 2022 → 2023 is −0.00 (95% CI −0.73 to +0.73), so say *no detectable change*, never
*did not expand diagnosis*. A shift of up to about 16% could have been missed. Nulls are
hard to publish alone and easy to publish as a second result. Keep it in.

**6. Make reproducibility the selling point.** Every number came from free public
HCUPnet. Publish the query log, the CSVs and §9.1's verified workflow as supplementary
material or a public repository — a reviewer can re-run the entire analysis without
buying anything. That is unusual, and it is the strongest answer available to "this is
just a canned-table analysis."

### Housekeeping that blocks submission if left to the end

- **Human-subjects determination.** HCUPnet output is publicly available, de-identified,
  pre-suppressed aggregate data, which is normally *not human subjects research* — but
  journals ask for the determination, not the argument. Get it in writing, or be ready to
  state the basis precisely.
- **Required citation wording — captured 2026-12-14** from the HCUPnet Diagnoses page
  itself, so it no longer needs reconstructing:

  > **Suggested Citation:** HCUPnet, Healthcare Cost and Utilization Project. Agency for
  > Healthcare Research and Quality, Rockville, MD. https://datatools.ahrq.gov/hcupnet.

  And the per-table source line HCUPnet prints beneath every result:

  > **Source:** Weighted national estimates from HCUP Nationwide Emergency Department
  > Sample (NEDS), 2023, Agency for Healthcare Research and Quality (AHRQ), based on data
  > collected by individual State Partners and provided to AHRQ.

  Re-check it at submission time in case AHRQ revises it.
- **The DUA governs use, not publication.** It prohibits re-identification and
  small-cell targeting; it does not restrict publishing aggregate statistics, which is
  the intended use. Note that the acceptance logged in §9.0 was **per-session** and does
  not carry forward.
- **Suppressed cells must be disclosed, not quietly dropped** — the endometriosis
  "Missing payer" cell among them (§7.1).

### The parallel track — EndEndo materials, starting now

The deck, grant applications, payer conversations and advocacy content run on a
different evidentiary bar and need not wait for peer review. But impose language
discipline now, because a public claim that later has to be softened costs more than it
earned:

- **Do not use §7.1 in any of these materials.** *(Corrected 28 Dec 2026. This list
  previously supplied wording for the gradient, written on 14 Dec before the age data; §8.2
  and §11 have barred it since 16 Dec, and they win.)* It comes back only if Track B shows it
  survives age standardisation.
- Never the form *"N women are misdiagnosed"*, and never a causal claim.
- Do not present the payer-ROI argument (§11) as supported by this data.

### What a Track B purchase actually buys (§9.2)

Worth stating plainly, since it is the only thing that unblocks the rest: purchased NEDS
year-files give `PAY1` × `AGE` cross-tabulation (killing the §7.1 confounder outright),
true `ZIPINC_QRTL` quartiles instead of HCUPnet's three collapsed levels, Query B at
ICD-code level (§4 — the actual diagnostic-delay measure rather than the menstrual-disorders
proxy), design-correct confidence intervals, and `PAY2`. It does **not** buy
dependent-versus-policyholder status, which is not in NEDS at any tier (§8.1).
