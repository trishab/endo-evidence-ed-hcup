"""Comparison condition: benign ovarian cyst (CCSR GEN022) against endometriosis (GEN019).

Run:  python3 analysis/cyst_comparison.py

GEN022 had no code changes between the CCSR versions HCUPnet used (notes/ccsr-version-check.md),
so it shows what a gynecologic ED series did across October 2022 without a coding change.

Reads sources/hcupnet-gen022-2016-2023.csv (HCUPnet Trends view, read 26 Dec 2026, typed in,
not downloaded) and the GEN019 series through principal_sensitivity.py. ALL AGES, both sexes,
counts not rates. Same methods as trends.py: inverse-variance pooling within 2016-19 and
2020-23, differences and ratios that treat the estimates as independent.
"""
import math

import principal_sensitivity as PS
import trends as T

Y = T.YEARS
CYST = [r for r in T.rows("sources/hcupnet-gen022-2016-2023.csv") if r["ccsr"] == "GEN022"]
PRIN, ALL = "Principal/First-listed", "All-Listed"


def cyst(position, visit="Treat"):
    return {int(r["year"]): (float(r["estimate"]), float(r["std_error"]))
            for r in CYST if r["dx_position"] == position and r["ed_visit_type"].startswith(visit)}


def ratio(e, c):
    """Endometriosis visits per 100 ovarian-cyst visits, delta method."""
    r = 100 * e[0] / c[0]
    return r, r * math.hypot(e[1] / e[0], c[1] / c[0])


def change(S):
    """2022 to 2023, and 2023 against the 2016-19 pooled mean."""
    pre = T.pooled([S[y] for y in T.PRE])
    return T.difference(S[2022], S[2023]), pre, T.difference(pre, S[2023])


def main():
    sets = (("ENDOMETRIOSIS", PS.series), ("BENIGN OVARIAN CYST", cyst))
    for pos in (PRIN, ALL):
        for visit, vname in (("Treat", "treat-and-release"), ("ED visits", "admitted")):
            print(f"\n{pos}, {vname}, all ages")
            for name, f in sets:
                S = f(pos, visit)
                step, pre, back = change(S)
                post = T.pooled([S[y] for y in T.POST])
                print(f"  {name}: mean 2016-19 {pre[0]:,.0f}; mean 2020-23 {post[0]:,.0f}"
                      f" ({100 * (post[0] / pre[0] - 1):+.1f}%)")
                PS.line("  2023 minus 2022", step, S[2022][0])
                PS.line("  2023 minus 2016-19 mean", back, pre[0])
    print("\nADMITTED SHARE, percent")
    print("YEAR  endo all  endo principal  cyst all  cyst principal")
    SH = {(n, p): {y: PS.share(f(p, "ED visits")[y], f(p)[y]) for y in Y}
          for n, f in sets for p in (ALL, PRIN)}
    for y in Y:
        print(f"{y}  " + "  ".join(f"{SH[(n, p)][y][0]:>6.1f}" for n, _ in sets for p in (ALL, PRIN)))
    for (n, p), S in SH.items():
        pre, post = T.pooled([S[y] for y in T.PRE]), T.pooled([S[y] for y in T.POST])
        print(f"  {n}, {p}: {pre[0]:.1f}% -> {post[0]:.1f}%")
        PS.line("  2020-23 minus 2016-19, points", T.difference(pre, post), nd=1)
    print("\nENDOMETRIOSIS PER 100 OVARIAN-CYST VISITS, principal diagnosis, treat-and-release")
    R = {y: ratio(PS.series(PRIN)[y], cyst(PRIN)[y]) for y in Y}
    print("  " + "  ".join(f"{y}: {R[y][0]:.2f}" for y in Y))
    PS.line("2023 minus 2022", T.difference(R[2022], R[2023]), nd=2)


if __name__ == "__main__":
    main()
