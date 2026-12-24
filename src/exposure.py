"""
Bromate exposure + excess lifetime cancer risk, Benin City bread samples.

Data: Osemwowa & Pohjanvirta (2023), J Food Nutr Res 11(2):109-114,
      doi:10.12691/jfnr-11-2-1, Table 1. Extracted from the open-access PDF.

Toxicological reference point: WHO upper-bound cancer potency for bromate,
0.19 per mg/kg bw/day (one-stage Weibull time-to-tumour model on male rat
mesothelioma / renal tubule / thyroid follicular tumours, low-dose linear
extrapolation). WHO Guidelines for Drinking-water Quality, bromate background doc.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

LOD_UGG = 0.77          # bread bromate LOD, ug/g (paper: 0.1 ug/ml -> 0.77 ug/g)
SLOPE = 0.19            # per mg/kg bw/day, WHO upper-bound potency
UPPER_STD = 1000.0      # top of the calibration curve, ug/g


def load(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["conc_ki_ugg"] = pd.to_numeric(df["conc_ki_ugg"], errors="coerce")
    return df


def impute(df: pd.DataFrame, method: str) -> pd.Series:
    """Fill left-censored (<LOD) values. Right-censored stay at the bound."""
    c = df["conc_ki_ugg"].copy()
    left = df["censor_ki"] == "left"
    if method == "zero":
        c[left] = 0.0
    elif method == "half":
        c[left] = LOD_UGG / 2
    elif method == "lod":
        c[left] = LOD_UGG
    else:
        raise ValueError(method)
    return c


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for country, g in df.groupby("country"):
        n = len(g)
        detects = int((g["censor_ki"] != "left").sum())
        for m in ("zero", "half", "lod"):
            c = impute(g, m)
            rows.append({
                "country": country,
                "n": n,
                "detects": detects,
                "detect_rate_%": round(100 * detects / n, 1),
                "substitution": m,
                "mean_ugg": round(c.mean(), 2),
                "median_ugg": round(c.median(), 2),
                "p95_ugg": round(c.quantile(0.95), 1),
                "max_ugg": round(c.max(), 1),
            })
    return pd.DataFrame(rows)


def risk_table(conc_ugg: float, bw_kg: float, intakes_g: list[float]) -> pd.DataFrame:
    """Excess lifetime cancer risk across bread intake scenarios.

    E (mg/kg bw/day) = conc (ug/g) * intake (g/day) / 1000 / bw (kg)
    Risk            = E * SLOPE
    """
    rows = []
    for ir in intakes_g:
        dose = conc_ugg * ir / 1000.0 / bw_kg
        risk = dose * SLOPE
        rows.append({
            "bread_g_per_day": ir,
            "dose_mg_kg_day": f"{dose:.3e}",
            "excess_risk": f"{risk:.2e}",
            "x_above_1e-5": round(risk / 1e-5),
        })
    return pd.DataFrame(rows)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    df = load(root / "data" / "osemwowa2023_bread_samples.csv")

    print("=" * 72)
    print("CONCENTRATION SUMMARY  (KI method, ug/g)")
    print("=" * 72)
    print(summarise(df).to_string(index=False))

    ng = df[df["country"] == "Nigeria"]
    c_half = impute(ng, "half")
    mean_c = c_half.mean()
    median_c = c_half.median()

    print()
    print("=" * 72)
    print("SKEW CHECK (Nigeria, LOD/2)")
    print("=" * 72)
    print(f"  mean   {mean_c:8.2f} ug/g")
    print(f"  median {median_c:8.2f} ug/g")
    print(f"  ratio  {mean_c / median_c:8.1f}x   <- right-skew; one censored")
    print(f"         sample at >={UPPER_STD:.0f} ug/g drives the mean")
    print(f"  mean excluding the right-censored sample: "
          f"{c_half[ng['censor_ki'] != 'right'].mean():.2f} ug/g")

    bw = 60.0
    intakes = [25, 50, 100, 200]
    for label, c in (("MEAN", mean_c), ("MEDIAN", median_c)):
        print()
        print("=" * 72)
        print(f"EXCESS LIFETIME CANCER RISK  |  {label} conc = {c:.2f} ug/g  "
              f"|  bw = {bw:.0f} kg")
        print("=" * 72)
        print(risk_table(c, bw, intakes).to_string(index=False))

    print()
    print("-" * 72)
    print("Benchmark: WHO's health-based value for bromate in water (2 ug/L)")
    print("corresponds to an upper-bound excess risk of 1e-5.")
    print("-" * 72)

    # ---------------------------------------------------------------
    # YOUR TURN. The numbers above use a single point estimate for bread
    # intake. Real exposure assessment propagates uncertainty instead.
    # Implement: draw conc from the empirical sample distribution and
    # intake from a plausible distribution, then report the risk
    # percentiles. Stub below - see the lesson notes.
    # ---------------------------------------------------------------
    if "--mc" in sys.argv:
        raise NotImplementedError("Monte Carlo exposure model: your task")


if __name__ == "__main__":
    main()
