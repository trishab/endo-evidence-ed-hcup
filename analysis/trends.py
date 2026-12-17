#!/usr/bin/env python3
"""Recompute every trend statistic quoted in this repository. Standard library only.

    python3 analysis/trends.py            # print the results
    python3 analysis/trends.py --write    # also write data/processed/trend-results.csv

Inputs:  data/processed/age-composition-2016-2023.csv (counts and HCUPnet's own standard errors)
         data/reference/census-denominators-women.csv (women 18-44, Census PEP)

Method
------
Women 18-44, all-listed. Rate SE = count SE / denominator, denominator treated as known.
Admitted share and ratio SEs use the delta method, assuming the two counts are independent.

Trends are weighted least squares on year, weights 1/SE^2. Two p-values are reported:

  p_known   PRIMARY. Treats HCUPnet's SEs as the known sampling error (normal test).
  p_scaled  SENSITIVITY. Rescales the slope SE by the residual scatter and uses t(n-2).
            This is what most regression software prints by default for weighted fits.
            When chi2/df < 1 it makes the slope SE SMALLER than the survey SEs support.

SYM006 (abdominal pain) covers both sexes, so it never gets a women-only denominator here:
its rates are HCUPnet's published ones, whose denominator is also both sexes.

The 2016-19 / 2020-23 split was chosen after seeing the data. It is descriptive.
"""
import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS = list(range(2016, 2024))
NO_COVID = [y for y in YEARS if y not in (2020, 2021)]
PRE, POST = YEARS[:4], YEARS[4:]
NAMES = {"GEN019": "Endometriosis", "GEN021": "Menstrual disorders",
         "GEN025": "Other female genital", "SYM006": "Abdominal pain (both sexes)"}


def rows(name):
    with open(ROOT / name, newline="") as f:
        return list(csv.DictReader(f))


WOMEN = {int(r["year"]): int(r["women_18_44"]) for r in rows("data/reference/census-denominators-women.csv")}
CELLS = {(r["ccsr"][:6], int(r["year"]), r["visit_type"]): r
         for r in rows("data/processed/age-composition-2016-2023.csv") if r["age_band"] == "Age 18-44 years"}


# ---------- distributions ----------
def p_normal(z):
    return math.erfc(abs(z) / math.sqrt(2))


def p_t(t, df):
    """Two-sided Student t p-value, by Simpson integration of the density."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    n, b = 20000, abs(t)
    h = b / n
    s = sum((1 if i in (0, n) else 4 if i % 2 else 2) * (1 + (i * h) ** 2 / df) ** (-(df + 1) / 2)
            for i in range(n + 1))
    return max(0.0, 1 - 2 * c * s * h / 3)


# ---------- series: each returns (value, standard error) ----------
def count(c, y, v):
    r = CELLS[c, y, v]
    return float(r["visits"]), float(r["visits_se"])


def rate(c, y, v):
    if c == "SYM006":
        r = CELLS[c, y, v]
        return float(r["rate_100k"]), float(r["rate_100k_se"])
    n, se = count(c, y, v)
    return n / WOMEN[y] * 1e5, se / WOMEN[y] * 1e5


def share(c, y):
    (a, sa), (t, st) = count(c, y, "admitted"), count(c, y, "treat_release")
    return 100 * a / (a + t), 100 * math.hypot(t * sa, a * st) / (a + t) ** 2


def ratio(y):
    (m, sm), (e, se) = count("GEN021", y, "treat_release"), count("GEN019", y, "treat_release")
    return m / e, m / e * math.hypot(sm / m, se / e)


# ---------- estimators ----------
def wls(years, pts):
    w = [1 / s ** 2 for _, s in pts]
    W = sum(w)
    xb = sum(a * x for a, x in zip(w, years)) / W
    yb = sum(a * v for a, (v, _) in zip(w, pts)) / W
    sxx = sum(a * (x - xb) ** 2 for a, x in zip(w, years))
    b = sum(a * (x - xb) * (v - yb) for a, x, (v, _) in zip(w, years, pts)) / sxx
    df = len(years) - 2
    chi2 = sum(a * (v - yb - b * (x - xb)) ** 2 for a, x, (v, _) in zip(w, years, pts))
    se = 1 / math.sqrt(sxx)
    return dict(est=b, se=se, p_known=p_normal(b / se),
                p_scaled=p_t(b / (se * math.sqrt(chi2 / df)), df), chi2=chi2, df=df)


def pooled(pts):
    w = [1 / s ** 2 for _, s in pts]
    return sum(a * v for a, (v, _) in zip(w, pts)) / sum(w), 1 / math.sqrt(sum(w))


def difference(a, b):
    """b minus a, for independent estimates."""
    d, se = b[0] - a[0], math.hypot(a[1], b[1])
    return dict(est=d, se=se, p_known=p_normal(d / se))


OUT = []


def emit(section, series, r, unit):
    lo, hi = r["est"] - 1.96 * r["se"], r["est"] + 1.96 * r["se"]
    extra = f"  p_scaled={r['p_scaled']:.4f}  chi2/df={r['chi2'] / r['df']:.2f}" if "p_scaled" in r else ""
    print(f"  {series:44s} {r['est']:+9.3f} ({lo:+.3f} to {hi:+.3f})  p={r['p_known']:.5f}{extra}")
    OUT.append([section, series, unit, f"{r['est']:.4f}", f"{lo:.4f}", f"{hi:.4f}",
                f"{r['p_known']:.6f}", f"{r['p_scaled']:.6f}" if "p_scaled" in r else ""])


def main():
    measures = [("treat-and-release rate", "per 100k/yr", lambda c, y: rate(c, y, "treat_release")),
                ("admitted rate", "per 100k/yr", lambda c, y: rate(c, y, "admitted")),
                ("admitted share", "points/yr", share)]

    for title, years in (("trend 2016-2023", YEARS), ("trend excluding 2020-21", NO_COVID)):
        print(f"\n{title.upper()} (slope per year, 95% CI)")
        for c in NAMES if years is YEARS else ["GEN019"]:
            for m, unit, f in measures:
                emit(title, f"{NAMES[c]}: {m}", wls(years, [f(c, y) for y in years]), unit)

    print("\nSTEP: endometriosis, 2016-19 against 2020-23")
    for m, unit, f in measures:
        unit = unit.replace("/yr", "")
        pre, post = [f("GEN019", y) for y in PRE], [f("GEN019", y) for y in POST]
        a, b = pooled(pre), pooled(post)
        chi_step = (sum(((v - a[0]) / s) ** 2 for v, s in pre)
                    + sum(((v - b[0]) / s) ** 2 for v, s in post))
        chi_line = wls(YEARS, pre + post)["chi2"]
        print(f"  {m}: mean {a[0]:.1f} -> {b[0]:.1f}; misfit chi2 (6 df) step {chi_step:.2f}, line {chi_line:.2f}")
        emit("step", f"{m}: change in mean", difference(a, b), unit)
        emit("step", f"{m}: slope within 2016-19", wls(PRE, pre), unit + "/yr")
        emit("step", f"{m}: slope within 2020-23", wls(POST, post), unit + "/yr")

    print("\nCONTRAST: endometriosis minus comparison, log-linear slopes (% per year)")
    for m, _, f in measures[1:]:
        s = {}
        for c in NAMES:
            r = wls(YEARS, [(math.log(v), se / v) for v, se in (f(c, y) for y in YEARS)])
            s[c] = (100 * r["est"], 100 * r["se"])
        for c in list(NAMES)[1:]:
            emit("contrast", f"{m}: vs {NAMES[c]}", difference(s[c], s["GEN019"]), "log-% per year")

    print("\nENDPOINTS: endometriosis admitted, 2023 minus 2016")
    emit("endpoint", "admitted count", difference(count("GEN019", 2016, "admitted"),
                                                  count("GEN019", 2023, "admitted")), "visits")
    emit("endpoint", "admitted rate", difference(rate("GEN019", 2016, "admitted"),
                                                 rate("GEN019", 2023, "admitted")), "per 100k")

    print("\nCODE EXPANSION: menstrual-to-endometriosis ratio, treat-and-release")
    for y in YEARS:
        v, s = ratio(y)
        print(f"  {y}  {v:.2f} ({v - 1.96 * s:.2f} to {v + 1.96 * s:.2f})")
    emit("ratio", "trend 2016-2023", wls(YEARS, [ratio(y) for y in YEARS]), "ratio/yr")
    emit("ratio", "2023 minus 2022", difference(ratio(2022), ratio(2023)), "ratio")

    if "--write" in sys.argv[1:]:
        with open(ROOT / "data/processed/trend-results.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["section", "series", "unit", "estimate", "ci_low", "ci_high",
                        "p_known_se", "p_residual_scaled"])
            w.writerows(OUT)
        print("\nwrote data/processed/trend-results.csv")


if __name__ == "__main__":
    main()
