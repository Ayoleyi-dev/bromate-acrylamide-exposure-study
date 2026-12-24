"""
Four compounds, four assessment frameworks.

The framework is not a style choice. It follows from the toxicology:

  bromate     genotoxic carcinogen, no threshold -> MOE (and WHO slope factor)
  acrylamide  genotoxic carcinogen, no threshold -> MOE
  TBHQ        threshold toxicant, ADI exists     -> % of ADI
  sodium      nutrient with an intake target     -> % of WHO target

Running an MOE on sodium, or a %ADI on bromate, would be answering the
wrong question competently. Picking the endpoint first is the whole job.

INTAKE (see LIMITATIONS L6)
---------------------------
No published Nigerian grams-of-bread-per-day figure exists. Two routes to
a bound, and they disagree for a reason:

  USDA FAS (2025)   25 kg wheat/capita/yr  = 68.5 g/day
  FAOSTAT via FFI   wheat in food supply   = 40   g/day
  OWID/FAOSTAT 2024 155 kcal/capita/day from wheat ~= 46 g/day at 340 kcal/100g

USDA "consumption" counts total domestic use; FAOSTAT "food supply" is net
of feed, seed, waste and industrial use. The gap is the deduction, not an
error. BOTH are *wheat*, not bread - wheat also becomes noodles, pasta,
semovita. The bread fraction is unknown, so 40-68.5 g/day is an UPPER
bound on bread intake, not an estimate of it.
"""
from pathlib import Path

import pandas as pd

from exposure import impute, load

BW = 60.0

# --- reference points -------------------------------------------------
BMDL_BROMATE = 0.65      # mg/kg bw/day, provisional (LIMITATIONS L3)
BMDL_ACRYLAMIDE = 0.17   # mg/kg bw/day, EFSA 2015, canonical
ADI_TBHQ = 0.7           # mg/kg bw/day, JECFA 1997 (INS 319)
TARGET_SODIUM = 2000.0   # mg/day, WHO adult recommendation
CONCERN_MOE = 10_000

# --- intake, measured ------------------------------------------------
# Superseded: wheat-supply bounds of 40-68.5 g/day, which were an upper
# bound on ALL wheat products, not bread. Now measured directly from
# GHS-Panel Wave 5 (see src/intake_microdata.py). Keeping one basis
# across every table and figure, so nothing on the page disagrees.
def _measured_intake():
    p = Path(__file__).resolve().parents[1] / "data" / "nigeria_bread_intake_g_day.csv"
    if not p.exists():
        return 24.6, 69.6, "FALLBACK literature values"
    import numpy as _np
    d = pd.read_csv(p)
    d = d[d["intake_g_day"] > 0]
    x = d["intake_g_day"].to_numpy(float)
    w = d["person_weight"].to_numpy(float)
    i = _np.argsort(x)
    xs, ws = x[i], w[i]
    cw = (_np.cumsum(ws) - 0.5 * ws) / ws.sum()
    q = _np.interp([0.5, 0.95], cw, xs)
    return float(q[0]), float(q[1]), f"GHS-Panel W5 consumers, n={len(x):,}"


INTAKE_MED, INTAKE_P95, INTAKE_SRC = _measured_intake()
# Net weight of the Chicken Flavour Super Pack, confirmed from the pack
# 2026-12-24 (L11 closed).
PACK_G = 120.0

# --- Indomie label, per 100 g (Nigerian pack, verified) ---------------
# data/indomie_nutrition_label.md
SALT_PER_100G = 4.0                        # g, AS PRINTED (salt, not sodium)
NA_PER_100G = SALT_PER_100G * 1000 * 0.3934   # -> 1574 mg sodium / 100 g
SATFAT_PER_100G = 7.0                      # g
KCAL_PER_100G = 430.0

# WHO: saturated fat < 10% of energy. At a 2000 kcal diet:
SATFAT_BUDGET_G = (2000 * 0.10) / 9.0      # 9 kcal/g -> 22.2 g/day

# --- concentrations ---------------------------------------------------
ACRY_BREAD = 83.4 / 1000      # ug/g. FSA UK retail wheat bread 2020 mean
ACRY_NOODLE = 80.0 / 1000     # ug/g. Hebei LC-MS/MS mean, 84% detect
ACRY_NOODLE_RANGE = (4 / 1000, 174.5 / 1000)   # Japan low .. Bangladesh high


def moe(bmdl: float, dose: float) -> float:
    return bmdl / dose


def dose_from_food(conc_ugg: float, grams: float, bw: float = BW) -> float:
    """mg/kg bw/day."""
    return conc_ugg * grams / 1000.0 / bw


def bromate_block(df: pd.DataFrame) -> pd.DataFrame:
    ng = impute(df[df["country"] == "Nigeria"], "half")
    rows = []
    for stat, conc in (("median loaf", ng.median()), ("mean, all samples", ng.mean())):
        for label, g in (("median consumer", INTAKE_MED), ("P95 consumer", INTAKE_P95)):
            d = dose_from_food(conc, g)
            rows.append({
                "food": "bread", "compound": "bromate",
                "basis": f"{stat}, {label} ({g:.1f} g/d)",
                "dose_mg_kg_d": f"{d:.2e}",
                "metric": "MOE", "value": round(moe(BMDL_BROMATE, d), 1),
                "flag": "CONCERN" if moe(BMDL_BROMATE, d) < CONCERN_MOE else "",
            })
    return pd.DataFrame(rows)


def acrylamide_block() -> pd.DataFrame:
    rows = []
    for lbl, g in (("median consumer", INTAKE_MED), ("P95 consumer", INTAKE_P95)):
        d = dose_from_food(ACRY_BREAD, g)
        rows.append({
            "food": "bread", "compound": "acrylamide",
            "basis": f"UK retail mean, {lbl} ({g:.1f} g/d)",
            "dose_mg_kg_d": f"{d:.2e}",
            "metric": "MOE", "value": round(moe(BMDL_ACRYLAMIDE, d), 1),
            "flag": "CONCERN",
        })
    lo, hi = ACRY_NOODLE_RANGE
    for label, c in (
        ("Hebei mean", ACRY_NOODLE),
        ("literature low", lo),
        ("literature high", hi),
    ):
        d = dose_from_food(c, PACK_G)
        rows.append({
            "food": "indomie", "compound": "acrylamide",
            "basis": f"{label}, 1 pack ({PACK_G:.0f} g)",
            "dose_mg_kg_d": f"{d:.2e}",
            "metric": "MOE", "value": round(moe(BMDL_ACRYLAMIDE, d), 1),
            "flag": "CONCERN" if moe(BMDL_ACRYLAMIDE, d) < CONCERN_MOE else "",
        })
    return pd.DataFrame(rows)


def nutrient_block() -> pd.DataFrame:
    """Sodium and saturated fat, from the verified Nigerian label.

    TBHQ is absent from this product and has been dropped (L10 closed).
    """
    rows = []
    for n in (1, 2):
        na_mg = NA_PER_100G * PACK_G / 100.0 * n
        pct_na = 100 * na_mg / TARGET_SODIUM
        rows.append({
            "food": "indomie", "compound": "sodium",
            "basis": f"{n} pack/day ({n * PACK_G:.0f} g)",
            "dose_mg_kg_d": f"{na_mg:.0f} mg Na/d",
            "metric": "% of WHO target", "value": round(pct_na, 1),
            "flag": "EXCEEDS" if pct_na > 100 else "",
        })
        sf_g = SATFAT_PER_100G * PACK_G / 100.0 * n
        pct_sf = 100 * sf_g / SATFAT_BUDGET_G
        rows.append({
            "food": "indomie", "compound": "sat fat",
            "basis": f"{n} pack/day ({n * PACK_G:.0f} g)",
            "dose_mg_kg_d": f"{sf_g:.1f} g/d",
            "metric": "% of WHO budget", "value": round(pct_sf, 1),
            "flag": "EXCEEDS" if pct_sf > 100 else "",
        })
    return pd.DataFrame(rows)


def pack_panel() -> pd.DataFrame:
    """What one 120 g pack actually delivers - the figure people eat."""
    f = PACK_G / 100.0
    rows = [
        ("Energy", f"{KCAL_PER_100G * f:.0f} kcal", ""),
        ("Protein", f"{10.0 * f:.1f} g", "wheat + soy, lysine-limited"),
        ("Total fat", f"{16.0 * f:.1f} g", ""),
        ("Saturated fat", f"{SATFAT_PER_100G * f:.1f} g",
         f"{100 * SATFAT_PER_100G * f / SATFAT_BUDGET_G:.0f}% of WHO budget"),
        ("Carbohydrate", f"{60.0 * f:.0f} g", ""),
        ("Dietary fibre", f"{4.0 * f:.1f} g", "higher than expected; flagged"),
        ("Sugars", f"{2.0 * f:.1f} g", ""),
        ("SODIUM", f"{NA_PER_100G * f:.0f} mg",
         f"{100 * NA_PER_100G * f / TARGET_SODIUM:.0f}% of WHO DAILY TARGET"),
        ("Vitamin A", f"{307 * f:.0f} mcg", "46% DV"),
        ("Riboflavin", f"{1.0 * f:.1f} mg", "124% DV"),
        ("Niacin", f"{8.0 * f:.1f} mg", "62% DV"),
        ("Folic acid", f"{127 * f:.0f} mcg", "38% DV"),
        ("Iron", f"{1.3 * f:.1f} mg", "11% DV - weak"),
        ("Zinc", f"{1.0 * f:.1f} mg", "11% DV - weak"),
    ]
    return pd.DataFrame(rows, columns=["per 120 g pack", "amount", "note"])


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    df = load(root / "data" / "osemwowa2023_bread_samples.csv")

    out = pd.concat(
        [bromate_block(df), acrylamide_block(), nutrient_block()],
        ignore_index=True,
    )
    print("=" * 92)
    print("ENDPOINTS AND FRAMEWORKS   (60 kg adult)")
    print("=" * 92)
    print(out.to_string(index=False))
    print()
    print(f"Label-derived sodium: {NA_PER_100G:.0f} mg Na per 100 g")
    print(f"  (from 'Salt {SALT_PER_100G:.0f} g' printed on the pack x 0.3934)")
    print(f"  = {100 * NA_PER_100G / TARGET_SODIUM:.0f}% of the WHO daily "
          f"target in every 100 g.")
    print()
    print("MOE: lower is worse; <10,000 is a concern for a genotoxic carcinogen.")
    print("% of target/budget: higher is worse; >100 exceeds.")
    print("MOE and % figures are NOT comparable across frameworks.")
    print()
    print("TBHQ dropped: not declared on the pack (L10 closed).")
    print()
    print("=" * 92)
    print(f"ONE PACK, AS SOLD  -  Indomie Chicken Flavour Super Pack, "
          f"{PACK_G:.0f} g, NGN 400")
    print("=" * 92)
    print(pack_panel().to_string(index=False))


if __name__ == "__main__":
    main()
