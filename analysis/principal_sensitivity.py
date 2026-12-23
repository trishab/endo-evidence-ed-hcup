"""Sensitivity analysis: principal-diagnosis against all-listed endometriosis ED visits.

Run:  python3 analysis/principal_sensitivity.py

Reads sources/hcupnet-query-a-results.csv and, for principal-diagnosis admitted visits,
sources/hcupnet-principal-admitted-2016-2023.csv (HCUPnet Trends view, read 22 Dec 2026).
Both are CCSR GEN019, ALL AGES, both sexes, with HCUPnet's own standard errors. These are
counts, not rates, and are not restricted to ages 18-44, so their level is not comparable
with the main analysis.

Uses the same methods as trends.py: inverse-variance pooling within 2016-19 and 2020-23,
and differences that treat the estimates as independent.
"""
import math

import trends as T

Y = T.YEARS
ROWS = [r for f in ("sources/hcupnet-query-a-results.csv",
                    "sources/hcupnet-principal-admitted-2016-2023.csv")
        for r in T.rows(f)
        if r["ccsr"] == "GEN019" and r["outcome"] == "Number of ED Visits" and r["level"] == "Overall"]


def series(position, visit="Treat"):
    return {int(r["year"]): (float(r["estimate"]), float(r["std_error"]))
            for r in ROWS if r["dx_position"] == position and r["ed_visit_type"].startswith(visit)}


def share(a, t):
    """Admitted share in percent, delta method, counts treated as independent (as in trends.py)."""
    n = a[0] + t[0]
    return 100 * a[0] / n, 100 * math.hypot(t[0] * a[1], a[0] * t[1]) / n ** 2


def line(label, d, base=None, nd=0):
    lo, hi = d["est"] - 1.96 * d["se"], d["est"] + 1.96 * d["se"]
    pct = f" ({100 * d['est'] / base:+.1f}%)" if base else ""
    print(f"  {label}: {d['est']:+,.{nd}f}{pct}  95% CI {lo:+,.{nd}f} to {hi:+,.{nd}f}  p = {d['p_known']:.4f}")


def main():
    P, A = series("Principal/First-listed"), series("All-Listed")
    print("YEAR  principal  all-listed  principal as % of all-listed")
    for y in Y:
        print(f"{y}  {P[y][0]:>9,.0f}  {A[y][0]:>10,.0f}  {100 * P[y][0] / A[y][0]:.1f}%")
    for name, S in (("PRINCIPAL DIAGNOSIS", P), ("ALL-LISTED", A)):
        pre, post = T.pooled([S[y] for y in T.PRE]), T.pooled([S[y] for y in T.POST])
        print(f"\n{name}, treat-and-release visits, all ages")
        print(f"  mean 2016-19 {pre[0]:,.0f}; mean 2020-23 {post[0]:,.0f}")
        line("2020-23 minus 2016-19", T.difference(pre, post), pre[0])
        line("2023 minus 2022", T.difference(S[2022], S[2023]), S[2022][0])
        line("2023 minus 2016", T.difference(S[2016], S[2023]), S[2016][0])
        line("2023 minus 2016-19 mean", T.difference(pre, S[2023]), pre[0])
    PA, AA = series("Principal/First-listed", "ED visits"), series("All-Listed", "ED visits")
    SH = {y: share(PA[y], P[y]) for y in Y}
    print("\nPRINCIPAL DIAGNOSIS, admitted visits, all ages")
    print("YEAR  admitted (SE)  admitted share (SE)  % of all-listed admitted")
    for y in Y:
        print(f"{y}  {PA[y][0]:>6,.0f} ({PA[y][1]:.0f})  {SH[y][0]:.1f}% ({SH[y][1]:.1f})"
              f"  {100 * PA[y][0] / AA[y][0]:.1f}%")
    for name, S, nd in (("admitted count", PA, 0), ("admitted share, points", SH, 1)):
        pre, post = T.pooled([S[y] for y in T.PRE]), T.pooled([S[y] for y in T.POST])
        w = T.wls(Y, [S[y] for y in Y])
        print(f"  {name}: mean 2016-19 {pre[0]:,.{nd}f}; mean 2020-23 {post[0]:,.{nd}f}")
        line("  2020-23 minus 2016-19", T.difference(pre, post), nd=nd)
        line("  2023 minus 2022", T.difference(S[2022], S[2023]), nd=nd)
        print(f"    slope per year {w['est']:+.{nd + 1}f}  p = {w['p_known']:.3f}"
              f"  p_scaled = {w['p_scaled']:.3f}  chi2/df = {w['chi2'] / w['df']:.2f}")

    pre = T.pooled([T.rate("GEN019", y, "treat_release") for y in T.PRE])
    d = T.difference(pre, T.rate("GEN019", 2023, "treat_release"))
    lo, hi = d["est"] - 1.96 * d["se"], d["est"] + 1.96 * d["se"]
    print("\nMAIN ANALYSIS (all-listed, ages 18-44, rate per 100,000 women)")
    print(f"  2023 minus 2016-19 mean: {d['est']:+.1f}  95% CI {lo:+.1f} to {hi:+.1f}  p = {d['p_known']:.4f}")


if __name__ == "__main__":
    main()
