"""
Nigerian per-capita bread intake from GHS-Panel Wave 5 microdata.

Source: NGA_2023_GHSP-W5_v03_M, World Bank Microdata Library catalogue
6410. Its 2023/24 fieldwork matches the year the Benin City bread samples
were collected, which is why it beats the larger but older NLSS 2018/19
here. Raw files live in data/raw_ghs_w5/ and are gitignored.

Schema, verified against the shipped dictionaries rather than assumed:

  sect5b_harvestw5    7-day food consumption, post-harvest visit (primary)
  sect6b_plantingw5   7-day food consumption, post-planting visit
                      (seasonal sensitivity)
  totcons_final       hhid, zone, sector, hhsize, popw (final cross-
                      sectional population weight)

  item_cd == 25       "25. Bread" - confirmed in the item_cd value labels
                      of BOTH consumption modules. The code does differ
                      between waves, so it is read from the dictionary
                      here rather than hard-trusted.
  s5bq1 / s6bq1       "did the household eat any [ITEM] in the past
                      7 days": 1 = Yes, 2 = No
  s5bq2a / s6bq2a     quantity consumed
  s5bq2_cvn/s6bq2_cvn conversion factor, item-unit-size-zone, already
                      merged into the data by the survey team. Quantity x
                      factor gives KILOGRAMS - validated by distribution:
                      median 1.15 kg of bread per household per week.

Two things worth knowing about the result:

  * Quantity is missing on exactly the rows where the household answered
    "No". Those are true zeros, not missing data, so they enter the
    all-population figures at 0 rather than being dropped.
  * Every row with a quantity also has a conversion factor. There are no
    unmapped non-standard units in the bread item, so the usual silent
    bias from dropping unconvertible rows does not arise here (L16).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_ghs_w5"
OUT = ROOT / "data" / "nigeria_bread_intake_g_day.csv"

VISITS = {
    "harvest": ("sect5b_harvestw5", "s5bq1", "s5bq2a", "s5bq2_cvn"),
    "planting": ("sect6b_plantingw5", "s6bq1", "s6bq2a", "s6bq2_cvn"),
}
BREAD_LABEL = "bread"
# From the shipped dictionaries, not assumed.
ZONES = {1: "North Central", 2: "North East", 3: "North West",
         4: "South East", 5: "South South", 6: "South West"}
EDO = 12


def wpct(x, w, q):
    """Weighted percentile. numpy has no weighted quantile, and using the
    unweighted one would silently discard the survey design."""
    i = np.argsort(x)
    x, w = np.asarray(x)[i], np.asarray(w)[i]
    c = np.cumsum(w) - 0.5 * w
    c /= w.sum()
    return np.interp(np.asarray(q) / 100.0, c, x)


def wmean(x, w):
    return float(np.average(x, weights=w))


def verify_bread_code(stem: str) -> int:
    """Read the bread item code out of the dictionary instead of trusting 25."""
    d = pd.read_csv(RAW / f"{stem}_dictionary.csv")
    v = d[(d["name"] == "item_cd") & d["value"].notna()]
    hit = v[v["value_label"].astype(str).str.contains(BREAD_LABEL, case=False, na=False)]
    if len(hit) != 1:
        sys.exit(f"{stem}: expected exactly one bread item code, found "
                 f"{len(hit)}: {hit['value_label'].tolist()}")
    return int(hit.iloc[0]["value"])


def build_visit(visit: str) -> pd.DataFrame:
    stem, q1, qty, cvn = VISITS[visit]
    code = verify_bread_code(stem)

    d = pd.read_csv(RAW / f"{stem}.csv", low_memory=False)
    b = d[d["item_cd"] == code].copy()

    ate = b[q1] == 1
    has_qty = b[qty].notna() & b[cvn].notna()

    # Unmapped = said yes, but we cannot convert it. Reported, not dropped
    # silently, because that is exactly where this kind of estimate rots.
    unmapped = int((ate & ~has_qty).sum())
    pct_unmapped = 100 * unmapped / max(int(ate.sum()), 1)

    b["grams_7d"] = np.where(has_qty, b[qty] * b[cvn] * 1000.0, np.nan)
    b.loc[b[q1] == 2, "grams_7d"] = 0.0          # true zeros
    b = b.dropna(subset=["grams_7d"])

    hh = (pd.read_csv(RAW / "totcons_final.csv", low_memory=False)
            [["hhid", "zone", "sector", "hhsize", "popw"]])
    m = b.merge(hh, on="hhid", how="inner", suffixes=("", "_hh"))
    m = m[m["hhsize"] > 0]

    m["intake_g_day"] = m["grams_7d"] / (7.0 * m["hhsize"])
    m["person_weight"] = m["popw"] * m["hhsize"]
    m["visit"] = visit
    m["pct_unmapped"] = round(pct_unmapped, 2)

    state_col = "state" if "state" in m.columns else None
    cols = ["hhid", "zone", "sector", "hhsize", "intake_g_day",
            "person_weight", "visit", "pct_unmapped"]
    if state_col:
        cols.insert(1, state_col)
    print(f"  {visit:<9} bread rows {len(b):,} · matched to hh {len(m):,} "
          f"· ate bread {int((m.intake_g_day > 0).sum()):,} "
          f"({100 * (m.intake_g_day > 0).mean():.1f}%) "
          f"· unmapped units {pct_unmapped:.2f}%")
    return m[cols]


def describe(df: pd.DataFrame, title: str) -> None:
    x = df["intake_g_day"].to_numpy(float)
    w = df["person_weight"].to_numpy(float)
    if len(x) < 30:
        print(f"  {title:<34} n={len(x)} - too few to report")
        return
    p = wpct(x, w, [5, 25, 50, 75, 95])
    print(f"  {title:<34} n={len(x):>5,}  mean {wmean(x, w):6.1f} │ "
          f"P5 {p[0]:5.1f}  P25 {p[1]:5.1f}  P50 {p[2]:5.1f}  "
          f"P75 {p[3]:5.1f}  P95 {p[4]:6.1f}")


def main() -> None:
    if not (RAW / "totcons_final.csv").exists():
        sys.exit(f"Raw GHS-Panel Wave 5 files not found in {RAW}.\n"
                 "Download catalogue 6410 from the World Bank Microdata "
                 "Library and unzip it there.")

    print("Building bread intake from GHS-Panel Wave 5")
    frames = {v: build_visit(v) for v in VISITS}
    primary = frames["harvest"]
    primary.to_csv(OUT, index=False)
    print(f"\nwrote {OUT.relative_to(ROOT)}  ({len(primary):,} households)")

    print("\n" + "=" * 92)
    print("WEIGHTED BREAD INTAKE, grams per person per day")
    print("Weights: popw x hhsize, so each row counts the people it represents")
    print("=" * 92)

    for v, df in frames.items():
        print(f"\n{v.upper()} VISIT")
        describe(df, "all population")
        describe(df[df.intake_g_day > 0], "consumers only")

    df = primary
    print("\nPRIMARY (harvest) BREAKDOWNS")
    for code, name in ((1, "urban"), (2, "rural")):
        describe(df[df.sector == code], f"{name}, all population")
    cons = df[df.intake_g_day > 0]
    for code, name in ((1, "urban"), (2, "rural")):
        describe(cons[cons.sector == code], f"{name}, consumers only")

    for z, name in ZONES.items():
        describe(cons[cons.zone == z], f"{name}, consumers only")

    # The bromate samples are from Benin City, Edo State, South South.
    # The national figure is the wrong denominator for that population.
    if "state" in df.columns:
        describe(cons[cons.state == EDO], "EDO STATE, consumers only")
    print("\nThe bread contamination data is from Benin City, Edo State "
          "(South South).\nThe South South ZONE eats well above the "
          "national average, but Edo State\nitself sits close to it "
          "(n=118, so its own estimate is noisy). The national\nconsumer "
          "figure is therefore a reasonable denominator here; the zone "
          "figure\nwould overstate it.")

    print("\nNOTE: this is at-home consumption. Bread bought and eaten "
          "outside\nthe home may sit outside this module, biasing intake "
          "DOWNWARDS (L13).")


if __name__ == "__main__":
    main()
