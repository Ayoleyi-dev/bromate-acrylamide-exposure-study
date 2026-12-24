"""
Put bromate and acrylamide on ONE framework (margin of exposure), and run
the sensitivity analyses the data-quality problems demand.

You cannot compare an MOE to a slope-factor risk estimate. They rest on
different assumptions about low-dose behaviour. To compare the two
compounds at all, both must be expressed the same way.

Reference points
----------------
acrylamide  BMDL10 = 0.17 mg/kg bw/day   EFSA 2015, Harderian gland
                                          adenomas/adenocarcinomas,
                                          male B6C3F1 mice, 2 yr.
                                          CANONICAL regulatory value.

bromate     hBMDL10 = 0.65 mg/kg bw/day  Derived from Kurokawa renal
                                          tumour data via allometric
                                          factor 4 in a POOL-WATER
                                          assessment. NOT a canonical
                                          food-regulatory value - it is
                                          the only bromate reference
                                          point expressed as a dose that
                                          we have sourced. Treat every
                                          bromate MOE below as
                                          provisional and label it as
                                          such in any write-up.
"""
from pathlib import Path

import pandas as pd

from exposure import LOD_UGG, impute, load

BMDL_ACRYLAMIDE = 0.17
BMDL_BROMATE = 0.65
CONCERN = 10_000
BW = 60.0


def dose(conc_ugg: float, intake_g: float, bw: float = BW) -> float:
    """mg/kg bw/day from ug/g and g/day."""
    return conc_ugg * intake_g / 1000.0 / bw


def moe(bmdl: float, d: float) -> float:
    return bmdl / d


def common_framework(df: pd.DataFrame) -> pd.DataFrame:
    ng = impute(df[df["country"] == "Nigeria"], "half")
    ng_no_censor = impute(
        df[(df["country"] == "Nigeria") & (df["censor_ki"] != "right")], "half"
    )

    scenarios = [
        ("acrylamide", "UK retail bread (FSA 2020 mean)", 83.4 / 1000, BMDL_ACRYLAMIDE),
        ("bromate", "Benin City, median loaf", ng.median(), BMDL_BROMATE),
        ("bromate", "Benin City, mean (censored sample dropped)",
         ng_no_censor.mean(), BMDL_BROMATE),
        ("bromate", "Benin City, mean (all samples)", ng.mean(), BMDL_BROMATE),
    ]

    rows = []
    for compound, label, conc, bmdl in scenarios:
        d = dose(conc, 100.0)
        m = moe(bmdl, d)
        rows.append({
            "compound": compound,
            "scenario": label,
            "conc_ugg": round(conc, 3),
            "dose_mg_kg_day": f"{d:.2e}",
            "MOE": round(m, 1),
            "below_10k": "YES" if m < CONCERN else "no",
        })
    return pd.DataFrame(rows)


def stain_sensitivity(df: pd.DataFrame) -> pd.DataFrame:
    """Samples 9, 10, 33 read <LOD but stained light purple.

    The paper's text says only two samples disagreed. Does the
    discrepancy matter? Push those three to the top of their censored
    range and see what moves.
    """
    ng = df[df["country"] == "Nigeria"].copy()
    disputed = ng["sample_id"].isin([9, 10, 33])

    rows = []
    for label, fill in (
        ("as published (<LOD -> LOD/2)", LOD_UGG / 2),
        ("disputed three -> LOD", LOD_UGG),
        ("disputed three -> 1.0 ug/g (lowest observed stain)", 1.0),
        ("disputed three dropped", None),
    ):
        c = impute(ng, "half")
        if fill is None:
            c = c[~disputed]
        else:
            c.loc[disputed] = fill
        rows.append({
            "treatment": label,
            "n": len(c),
            "mean_ugg": round(c.mean(), 2),
            "median_ugg": round(c.median(), 2),
            "MOE_at_median": round(moe(BMDL_BROMATE, dose(c.median(), 100.0)), 1),
        })
    return pd.DataFrame(rows)


def grain_power_note(df: pd.DataFrame) -> None:
    """Their grain-type claim rests on 15 loaves across 4 groups."""
    ng = impute(df[df["country"] == "Nigeria"], "half")
    over_10 = int((ng > 10).sum())
    group_n = {"oat": 15, "wheat": 15, "multigrain": 10, "barley": 10}
    total = sum(group_n.values())
    observed = {"wheat": 5, "oat": 5, "barley": 2, "multigrain": 3}

    print(f"  samples >10 ug/g in our extraction: {over_10}")
    print(f"  paper reports 15, split: {observed}")
    print("  expected if grain were irrelevant (proportional to group size):")
    for g, n in group_n.items():
        print(f"    {g:11s} {sum(observed.values()) * n / total:5.1f} "
              f"vs {observed[g]} observed")
    print("  -> observed is almost exactly proportional, so their claim is")
    print("     CONSISTENT with the data. But with n=15 across 4 groups the")
    print("     test has almost no power. 'No evidence of an association'")
    print("     is defensible; 'grain type does not matter' is not.")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    df = load(root / "data" / "osemwowa2023_bread_samples.csv")

    print("=" * 78)
    print("ONE FRAMEWORK: margin of exposure, 100 g bread/day, 60 kg")
    print("=" * 78)
    print(common_framework(df).to_string(index=False))
    print()
    print("  NOTE: the bromate BMDL is provisional (see module docstring).")
    print("  The ORDERING is the robust finding, not the absolute MOEs.")

    print()
    print("=" * 78)
    print("SENSITIVITY: the three disputed stain samples")
    print("=" * 78)
    print(stain_sensitivity(df).to_string(index=False))

    print()
    print("=" * 78)
    print("GRAIN-TYPE CLAIM: can we say anything without per-sample types?")
    print("=" * 78)
    grain_power_note(df)


if __name__ == "__main__":
    main()
