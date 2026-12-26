#!/usr/bin/env python3
"""Check that the repository agrees with itself.

    python3 analysis/check.py

Exits 0 if every check passes, 1 otherwise. Five groups of checks:

  1. RAW -> MERGED   Rebuilds the merged table from the 16 raw HCUPnet exports in
                     sources/hcupnet-exports/ and compares every cell with
                     data/processed/age-composition-2016-2023.csv. Needs openpyxl.
  2. MERGED TABLE    Percent shares sum to 100 within every year x visit type x category.
  3. DERIVED FILES   The headline series CSVs and trend-results.csv match what the
                     merged table and analysis/trends.py produce.
  4. CODE LISTS      The N80 and CCSR counts quoted in the text.
  5. QUOTED NUMBERS  Each figure quoted in README.md and final-analysis.md is recomputed
                     from the data, formatted, and searched for in the text. If a number
                     changes in the data, or is edited in the text, this fails.

Group 5 checks numbers, not sentences. It cannot tell whether the words around a number
describe it correctly.
"""
import contextlib
import csv
import glob
import io
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import trends as T
import principal_sensitivity as PS  # noqa: E402
import cyst_comparison as CC  # noqa: E402

FAILS = []
COUNT = 0


def check(ok, label, detail=""):
    global COUNT
    COUNT += 1
    if not ok:
        FAILS.append(label)
        print(f"  FAIL  {label}" + (f"  [{detail}]" if detail else ""))


def section(title):
    print(f"\n{title}")


def done(n_before, what):
    print(f"  {COUNT - n_before} checks: {what}")


MERGED = T.rows("data/processed/age-composition-2016-2023.csv")
MINUS = "\u2212"  # the text uses a true minus sign


def signed(x, nd):
    return ("+" if x > 0 else MINUS) + f"{abs(x):.{nd}f}"


# ---------- 1. raw exports -> merged table ----------
def raw_to_merged():
    section("1. Raw exports -> merged table")
    n0 = COUNT
    try:
        import openpyxl
    except ImportError:
        check(False, "openpyxl is not installed, so the raw exports were not read",
              "pip3 install openpyxl")
        return
    files = sorted(glob.glob(str(ROOT / "sources/hcupnet-exports/age-*.xlsx")))
    check(len(files) == 16, "16 raw exports present", f"found {len(files)}")
    column = {("Number of ED Visits", "Estimate"): "visits",
              ("Number of ED Visits", "Std. Error"): "visits_se",
              ("Percent of ED Visits by Characteristic", "Estimate"): "pct",
              ("Percent of ED Visits by Characteristic", "Std. Error"): "pct_se",
              ("Percent of ED Visits", "Estimate"): "pct",  # the 2023 exports' label
              ("Percent of ED Visits", "Std. Error"): "pct_se",
              ("Rate of ED Visits per 100,000 Population", "Estimate"): "rate_100k",
              ("Rate of ED Visits per 100,000 Population", "Std. Error"): "rate_100k_se"}
    raw = {}
    for f in files:
        year, visit = re.search(r"age-(\d{4})-(\w+)\.xlsx", f).groups()
        sheet = openpyxl.load_workbook(f, read_only=True)["Table Data"]
        it = sheet.iter_rows(values_only=True)
        head = next(it)
        for row in it:
            d = dict(zip(head, row))
            ok = (str(d["Year"]) == year and d["All Listed or Principal"] == "All-Listed"
                  and ("admission" in d["Type of ED Visit"]) == (visit == "admitted"))
            if not ok:
                check(False, f"{Path(f).name}: file name matches its contents")
                break
            col = column.get((d["Outcome"], d["Measure Names"]))
            if col is None:
                check(False, f"{Path(f).name}: unknown outcome {d['Outcome']!r}")
                break
            raw[int(year), visit, d["Diagnoses"], d["Characteristic Levels"], col] = d["Measure Values"]
    merged = {}
    for r in MERGED:
        for col in set(column.values()):
            merged[int(r["year"]), r["visit_type"], r["ccsr"], r["age_band"], col] = r[col]
    check(set(raw) == set(merged), "raw and merged hold the same cells",
          f"{len(set(raw) ^ set(merged))} cells in only one of them")
    bad = 0
    for k in set(raw) & set(merged):
        r, m = raw[k], merged[k]
        if (r is None) != (m == "") or (r is not None and abs(float(r) - float(m)) > 1e-9):
            bad += 1
    check(bad == 0, "every merged cell equals its raw cell", f"{bad} differ")
    check(len(MERGED) == 357, "merged table has 357 rows", str(len(MERGED)))
    done(n0, f"{len(raw)} cells compared")


# ---------- 2. merged table ----------
def merged_table():
    section("2. Merged table")
    n0 = COUNT
    sums = {}
    for r in MERGED:
        k = (r["year"], r["visit_type"], r["ccsr"])
        sums[k] = sums.get(k, 0) + (float(r["pct"]) if r["pct"] else 0)
    check(len(sums) == 64, "64 year x visit type x category groups", str(len(sums)))
    off = [k for k, v in sums.items() if abs(v - 100) > 0.6]
    check(not off, "percent shares sum to 100 in every group", str(off[:3]))
    done(n0, "shares")


# ---------- 3. derived files ----------
def derived_files():
    section("3. Derived files")
    n0 = COUNT
    for r in T.rows("data/processed/endo-women-18-44-full-series.csv"):
        y = int(r["year"])
        t, a = T.count("GEN019", y, "treat_release")[0], T.count("GEN019", y, "admitted")[0]
        want = [t, a, t + a, (t + a) / T.WOMEN[y] * 1e5, a / T.WOMEN[y] * 1e5, 100 * a / (a + t)]
        got = [float(r[c]) for c in ("treat_release", "admitted", "total", "rate_per_100k",
                                     "admitted_rate_per_100k", "admitted_share_pct")]
        check(all(abs(w - g) < 0.051 for w, g in zip(want, got)), f"endo full series, {y}")
    for r in T.rows("data/processed/tr-women-18-44-series.csv"):
        y = int(r["year"])
        pairs = [("endo_18_44", "GEN019"), ("menstrual_18_44", "GEN021"),
                 ("oth_fem_gen_18_44", "GEN025"), ("abd_pain_18_44_bothsex", "SYM006")]
        ok = all(float(r[col]) == T.count(c, y, "treat_release")[0] for col, c in pairs)
        ok = ok and abs(float(r["ratio_menstrual"]) - T.ratio(y)[0]) < 0.0051
        check(ok, f"treat-and-release series, {y}")
    T.OUT.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        argv, sys.argv = sys.argv, ["trends.py"]
        try:
            T.main()
        finally:
            sys.argv = argv
    with open(ROOT / "data/processed/trend-results.csv", newline="") as f:
        saved = list(csv.reader(f))[1:]
    check(saved == [list(r) for r in T.OUT], "trend-results.csv is what trends.py produces now",
          "run: python3 analysis/trends.py --write")
    done(n0, "series and trend results")


# ---------- 4. code lists ----------
def code_lists():
    section("4. Code lists")
    n0 = COUNT
    n80 = T.rows("data/reference/icd10-n80-codes.csv")
    check(len(n80) == 178, "178 N80 codes", str(len(n80)))
    check(sum(r["billable"] == "Y" for r in n80) == 138, "138 billable from FY2023")
    was = sum("was billable through FY2022" in r["notes"] for r in n80)
    kept = sum(r["existed_pre_fy2023"] == "Y" and r["billable"] == "Y" for r in n80)
    check(was + kept == 9, "9 billable before FY2023", f"{was} retired + {kept} kept")
    ccsr = [r for r in T.rows("data/reference/ccsr-categories-of-interest.csv")
            if r["ccsr_category"] == "GEN019"]
    check(len(ccsr) == 144 and all(r["icd10_code"].startswith("N80") for r in ccsr),
          "GEN019 holds 144 codes, all N80")
    done(n0, "code counts")


# ---------- 5. quoted numbers ----------
def quoted_numbers():
    section("5. Numbers quoted in README.md and final-analysis.md")
    n0 = COUNT
    text = {f: (ROOT / f).read_text() for f in ("README.md", "final-analysis.md", "notes/ovarian-cyst-comparison.md")}

    def quoted(files, string, what):
        for f in files.split():
            check(string in text[f], f"{f}: {what} = {string!r}")

    both = "README.md final-analysis.md"
    series = {m: [f("GEN019", y) for y in T.YEARS] for m, f in (
        ("tr", lambda c, y: T.rate(c, y, "treat_release")),
        ("adm", lambda c, y: T.rate(c, y, "admitted")),
        ("share", T.share))}

    # the 2020 step
    for m, nd, pct in (("tr", 1, ""), ("share", 1, "%")):
        a, b = T.pooled(series[m][:4]), T.pooled(series[m][4:])
        d = T.difference(a, b)
        lo, hi = d["est"] - 1.96 * d["se"], d["est"] + 1.96 * d["se"]
        quoted(both, f"{a[0]:.{nd}f}{pct}", f"{m} mean 2016-19")
        quoted(both, f"{b[0]:.{nd}f}{pct}", f"{m} mean 2020-23")
        quoted(both, f"{signed(d['est'], 1)}", f"{m} step")
        if m == "tr":
            quoted(both, f"{signed(lo, 1)} to {signed(hi, 1)}", "tr step interval")
        else:
            quoted("README.md", f"{lo:.1f} to {hi:.1f}", "share step interval")
            quoted("final-analysis.md", f"+{lo:.1f} to +{hi:.1f}", "share step interval")
        within = [T.wls(yrs, pts)["p_known"] for yrs, pts in
                  ((T.PRE, series[m][:4]), (T.POST, series[m][4:]))]
        quoted(both, f"= {within[0]:.2f}, {within[1]:.2f}", f"{m} within-period p-values")

    # trends
    tr, adm, sh = (T.wls(T.YEARS, series[m]) for m in ("tr", "adm", "share"))
    lo, hi = adm["est"] - 1.96 * adm["se"], adm["est"] + 1.96 * adm["se"]
    quoted("README.md", f"+{adm['est']:.2f} per 100,000 per year", "admitted-rate slope")
    quoted("README.md", f"{signed(lo, 2)} to {signed(hi, 2)}", "admitted-rate interval")
    quoted(both, f"= {adm['p_known']:.2f}", "admitted-rate p")
    quoted("README.md", f"**{adm['p_scaled']:.3f}**", "admitted-rate p, rescaled")
    quoted("README.md", f"{signed(tr['est'], 2)} per 100,000 per year", "treat-and-release slope")
    quoted("README.md", f"| {tr['p_known']:.4f} | {tr['p_scaled']:.4f} |", "treat-and-release p pair")
    quoted("README.md", f"| {sh['p_scaled']:.4f} |", "share p, rescaled")
    quoted("README.md", f"= {adm['chi2'] / adm['df']:.2f})", "admitted-rate chi2/df")
    no_covid = T.wls(T.NO_COVID, [T.rate("GEN019", y, "treat_release") for y in T.NO_COVID])
    quoted("README.md", f"{signed(no_covid['est'], 2)}, _p_ = {no_covid['p_known']:.4f}",
           "slope excluding 2020-21")

    # abdominal pain and the contrasts
    ab_sh = T.wls(T.YEARS, [T.share("SYM006", y) for y in T.YEARS])
    ab_adm = T.wls(T.YEARS, [T.rate("SYM006", y, "admitted") for y in T.YEARS])
    quoted(both, f"{ab_sh['p_known']:.3f}", "abdominal share p")
    quoted(both, f"{ab_sh['p_scaled']:.3f}", "abdominal share p, rescaled")
    quoted(both, f"{ab_adm['p_known']:.3f}", "abdominal admitted-rate p")
    quoted(both, f"{ab_adm['p_scaled']:.3f}", "abdominal admitted-rate p, rescaled")
    quoted(both, f"= {ab_sh['chi2'] / ab_sh['df']:.2f})", "abdominal share chi2/df")
    for m, f in (("admitted rate", lambda c, y: T.rate(c, y, "admitted")), ("share", T.share)):
        s = {}
        for c in ("GEN019", "SYM006"):
            r = T.wls(T.YEARS, [(math.log(v), se / v) for v, se in (f(c, y) for y in T.YEARS)])
            s[c] = (100 * r["est"], 100 * r["se"])
        p = T.difference(s["SYM006"], s["GEN019"])["p_known"]
        quoted(both, f"= {p:.3f})" if p < 0.1 else f"= {p:.2f})", f"contrast, {m}")

    # comparison table in final-analysis.md
    for c in T.NAMES:
        a16, a23 = T.share(c, 2016)[0], T.share(c, 2023)[0]
        quoted("final-analysis.md", f"{a16:.1f}% \u2192 {a23:.1f}%", f"{c} share endpoints")
        t16, t23 = (T.count(c, y, "treat_release")[0] / T.WOMEN[y] for y in (2016, 2023))
        quoted("final-analysis.md", f"{MINUS}{100 * (1 - t23 / t16):.1f}%", f"{c} treat-and-release change")
    for c in ("GEN021", "GEN025"):
        p = T.wls(T.YEARS, [T.rate(c, y, "admitted") for y in T.YEARS])["p_known"]
        quoted("final-analysis.md", f"not significant (_p_ = {p:.2f})", f"{c} admitted-rate p")

    # year-by-year table
    for y in T.YEARS:
        t, a = T.count("GEN019", y, "treat_release")[0], T.count("GEN019", y, "admitted")[0]
        row = f"| {y} | {t:,.0f} | {a:,.0f} | {t + a:,.0f} |"
        quoted("final-analysis.md", row, f"series row {y}")

    # principal-diagnosis check (all ages)
    P, A = PS.series("Principal/First-listed"), PS.series("All-Listed")
    PA, AA = PS.series("Principal/First-listed", "ED visits"), PS.series("All-Listed", "ED visits")
    SH = {y: PS.share(PA[y], P[y]) for y in T.YEARS}
    for y in T.YEARS:
        row = (f"| {y} | {P[y][0]:,.0f} | {PA[y][0]:,.0f} | {SH[y][0]:.1f}% |"
               f" {100 * PA[y][0] / AA[y][0]:.1f}% |")
        quoted("final-analysis.md", row, f"principal-diagnosis row {y}")
    for S, nd, what in ((SH, 1, "principal admitted share"), (PA, 0, "principal admitted count"),
                        (P, 0, "principal treat-and-release")):
        pre, post = T.pooled([S[y] for y in T.PRE]), T.pooled([S[y] for y in T.POST])
        d = T.difference(pre, post)
        lo, hi = d["est"] - 1.96 * d["se"], d["est"] + 1.96 * d["se"]
        quoted(both if nd else "final-analysis.md", f"{pre[0]:,.{nd}f}", f"{what} mean 2016-19")
        quoted(both if nd else "final-analysis.md", f"{post[0]:,.{nd}f}", f"{what} mean 2020-23")
        if S is P:
            quoted(both, f"{MINUS}{-100 * d['est'] / pre[0]:.1f}%", f"{what} change")
        else:
            iv = f"{MINUS}{-d['est']:,.{nd}f}{' points' if nd else ''} (95% CI {MINUS}{-lo:,.{nd}f} to +{hi:,.{nd}f}), _p_ = {d['p_known']:.2f}"
            quoted(both if nd else "final-analysis.md", iv, f"{what} step")
    d = T.difference(P[2022], P[2023])
    quoted(both, f"+{d['est']:,.0f} (95% CI +{d['est'] - 1.96 * d['se']:,.0f} to +{d['est'] + 1.96 * d['se']:,.0f}), _p_ = {d['p_known']:.3f}",
           "principal treat-and-release 2022 to 2023")
    quoted("README.md", f"{100 * PA[2016][0] / AA[2016][0]:.1f}% of the admitted visits that carried it in 2016, and {100 * PA[2023][0] / AA[2023][0]:.1f}% in 2023",
           "principal as share of all-listed admitted")

    # ovarian-cyst comparison (all ages)
    CP, CA = CC.cyst(CC.PRIN), CC.cyst(CC.ALL)
    CPA, CAA = CC.cyst(CC.PRIN, "ED visits"), CC.cyst(CC.ALL, "ED visits")
    d = T.difference(CP[2022], CP[2023])
    quoted(both, f"{CP[2022][0]:,.0f} (2022) \u2192 {CP[2023][0]:,.0f} (2023): +{d['est']:,.0f} (95% CI +{d['est'] - 1.96 * d['se']:,.0f} to +{d['est'] + 1.96 * d['se']:,.0f}), _p_ = {d['p_known']:.3f}",
           "ovarian cyst principal 2022 to 2023")
    r22, r23 = CC.ratio(P[2022], CP[2022]), CC.ratio(P[2023], CP[2023])
    d = T.difference(r22, r23)
    quoted(both, f"{r22[0]:.2f} (2022) \u2192 {r23[0]:.2f} (2023): +{d['est']:.2f} (95% CI {MINUS}{-(d['est'] - 1.96 * d['se']):.2f} to +{d['est'] + 1.96 * d['se']:.2f})",
           "endometriosis per 100 ovarian-cyst visits")
    for S, fmt, what in (({y: PS.share(CAA[y], CA[y]) for y in T.YEARS}, "{:.1f}% \u2192 {:.1f}%", "cyst all-listed share"),
                         ({y: PS.share(CPA[y], CP[y]) for y in T.YEARS}, "{:.1f}% \u2192 {:.1f}%", "cyst principal share"),
                         ({y: PS.share(AA[y], A[y]) for y in T.YEARS}, "{:.1f}% \u2192 {:.1f}%", "endometriosis all-listed share, all ages")):
        pre, post = T.pooled([S[y] for y in T.PRE]), T.pooled([S[y] for y in T.POST])
        quoted("final-analysis.md" if "endometriosis" in what else both, fmt.format(pre[0], post[0]), what)
        if "principal" not in what:
            d = T.difference(pre, post)
            quoted("final-analysis.md", f"+{d['est']:.1f} points (95% CI\n  +{d['est'] - 1.96 * d['se']:.1f} to +{d['est'] + 1.96 * d['se']:.1f})" if "cyst" in what
                   else f"+{d['est']:.1f} points (95% CI +{d['est'] - 1.96 * d['se']:.1f} to +{d['est'] + 1.96 * d['se']:.1f})", what + " step")
    for name, S in (("endometriosis", P), ("ovarian cyst", CP)):
        pre = T.pooled([S[y] for y in T.PRE])
        quoted("final-analysis.md", f"{name} {signed(100 * (S[2023][0] / pre[0] - 1), 1)}%", f"{name} 2023 against 2016-19 mean")
    for y in T.YEARS:
        quoted("notes/ovarian-cyst-comparison.md", f"| {y} | {CP[y][0]:,.0f} | {CPA[y][0]:,.0f} | {CA[y][0]:,.0f} | {CAA[y][0]:,.0f} |", f"ovarian cyst row {y}")

    # counts, population, ratio
    a16, a23 = T.count("GEN019", 2016, "admitted"), T.count("GEN019", 2023, "admitted")
    d = T.difference(a16, a23)
    quoted("README.md", f"{a16[0]:,.0f} \u2192 {a23[0]:,.0f} (+{100 * (a23[0] / a16[0] - 1):.0f}%, _p_ = {d['p_known']:.3f})",
           "admitted count change")
    quoted("README.md", f"grew {100 * (T.WOMEN[2023] / T.WOMEN[2016] - 1):.0f}%", "population growth")
    quoted("README.md", f"{T.ratio(2016)[0]:.2f}\u00d7 (2016) \u2192 {T.ratio(2023)[0]:.2f}\u00d7 (2023)", "ratio")
    quoted("final-analysis.md", f"{T.ratio(2016)[0]:.2f} : 1 (2016)", "ratio 2016")
    quoted("final-analysis.md", f"{T.ratio(2023)[0]:.2f} : 1 (2023)", "ratio 2023")
    d = T.difference(T.ratio(2022), T.ratio(2023))
    hw = 1.96 * d["se"]
    quoted("README.md", f"{MINUS}{hw:.2f} to +{hw:.2f}", "ratio step interval")
    quoted("final-analysis.md", f"{MINUS}{hw:.2f}\nto +{hw:.2f}", "ratio step interval")
    quoted(both, f"about {100 * hw / T.ratio(2022)[0]:.0f}%", "largest shift that could be missed")

    # age composition table (2023, treat-and-release)
    cell = {(r["ccsr"][:6], r["age_band"]): r["pct"] for r in MERGED
            if r["year"] == "2023" and r["visit_type"] == "treat_release"}
    for band in ("1-17", "18-44", "45-64", "65-84"):
        e, m = (float(cell[c, f"Age {band} years"]) for c in ("GEN019", "GEN021"))
        quoted("README.md", f"{e:.2f}%", f"endometriosis age share {band}")
        quoted("README.md", f"{m:.2f}%", f"menstrual age share {band}")

    # relative standard error range
    rse = [100 * s / v for v, s in (T.count("GEN019", y, "treat_release") for y in T.YEARS)]
    check(5 <= round(min(rse)) and round(max(rse)) <= 7, "treat-and-release relative SE is 5-7%",
          f"{min(rse):.1f} to {max(rse):.1f}")
    quoted("final-analysis.md", "5\u20137%", "relative SE range")
    done(n0, "quoted figures")


def main():
    raw_to_merged()
    merged_table()
    derived_files()
    code_lists()
    quoted_numbers()
    print(f"\n{COUNT - len(FAILS)} of {COUNT} checks passed.")
    if FAILS:
        print(f"{len(FAILS)} FAILED.")
        sys.exit(1)


if __name__ == "__main__":
    main()
