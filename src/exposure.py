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


INTAKE_CSV = "nigeria_bread_intake_g_day.csv"


def load_empirical_intake(path: Path, consumers_only: bool = True):
    """Survey-derived bread intake (g/person/day) with normalised weights."""
    d = pd.read_csv(path)
    if consumers_only:
        d = d[d["intake_g_day"] > 0]
    intakes = d["intake_g_day"].to_numpy(float)
    w = d["person_weight"].to_numpy(float)
    return intakes, w / w.sum()


def draw_intake(rng, n, intake_path: Path | None, consumers_only=True):
    """Real survey intakes if we have them, an honest guess if we don't.

    The triangular prior is NOT a measurement. It encodes only what we can
    defend without a survey: a floor, a typical day, a heavy-consumer
    ceiling. Every result built on it is labelled accordingly.
    """
    if intake_path is not None and intake_path.exists():
        vals, probs = load_empirical_intake(intake_path, consumers_only)
        label = (f"GHS-Panel W5 empirical, "
                 f"{'consumers only' if consumers_only else 'all population'}, "
                 f"n={len(vals):,}")
        return rng.choice(vals, size=n, replace=True, p=probs), label
    return (rng.triangular(25.0, 75.0, 200.0, size=n),
            "ASSUMED PRIOR Triangular(25, 75, 200 g/day) - not a survey estimate")


def monte_carlo(conc_samples, rng, n_iter=10_000, bw_kg=60.0,
                intake_path=None, consumers_only=True, loaves_per_person=1):
    """Propagate concentration AND intake variability together.

    conc: empirical resampling with replacement from the observed loaves.
    Empirical, not a fitted lognormal, because the data is violently
    right-skewed and has a spike at the detection limit; a smooth fit
    would erase both features, which are the whole story.

    loaves_per_person: how many loaves one simulated person's lifetime
    average is built from. 1 models somebody loyal to a single bakery.
    A large number models somebody who buys all over town, whose lifetime
    average collapses toward the sample mean (central limit theorem).
    The slope factor applies to a LIFETIME AVERAGE dose, so this choice
    changes what the percentiles even mean.
    """
    c = conc_samples.to_numpy(float)
    conc = rng.choice(c, size=(n_iter, loaves_per_person), replace=True).mean(axis=1)
    intake, intake_label = draw_intake(rng, n_iter, intake_path, consumers_only)
    risk = conc * intake / 1000.0 / bw_kg * SLOPE
    pct = [5, 25, 50, 75, 95, 99]
    return {
        "n_iter": n_iter,
        "intake_label": intake_label,
        "loaves_per_person": loaves_per_person,
        "percentiles": dict(zip(pct, np.percentile(risk, pct))),
        "mean": float(risk.mean()),
        "above_1e5": float((risk > 1e-5).mean() * 100),
        "above_1e4": float((risk > 1e-4).mean() * 100),
    }


def print_mc(title, res):
    print()
    print("=" * 76)
    print(title)
    print(f"  intake: {res['intake_label']}")
    print(f"  n = {res['n_iter']:,} simulated people · "
          f"{res['loaves_per_person']} loaf(s) averaged per person")
    print("=" * 76)
    for p, v in res["percentiles"].items():
        print(f"   P{p:<3d} {v:.2e}   {v / 1e-5:9,.0f}x the WHO 1e-5 benchmark")
    print(f"   mean {res['mean']:.2e}   {res['mean'] / 1e-5:9,.0f}x")
    print(f"   above 1e-5 (1 in 100,000): {res['above_1e5']:5.1f}% of simulated people")
    print(f"   above 1e-4 (1 in 10,000):  {res['above_1e4']:5.1f}%")


def run_monte_carlo(df, root, bw):
    ng = df[df["country"] == "Nigeria"]
    intake_path = root / "data" / INTAKE_CSV
    if not intake_path.exists():
        intake_path = None
        print()
        print("!" * 76)
        print("NO SURVEY INTAKE FILE. Falling back to an assumed prior.")
        print(f"Drop {INTAKE_CSV} in data/ (see src/intake_microdata.py)")
        print("and every figure below becomes a survey-based estimate instead.")
        print("!" * 76)

    rng = np.random.default_rng(42)

    print_mc("PRIMARY · all 50 loaves, <LOD -> LOD/2, one bakery per person",
             monte_carlo(impute(ng, "half"), rng, intake_path=intake_path))

    no_out = ng[ng["censor_ki"] != "right"]
    print_mc("SENSITIVITY · right-censored loaf (sample 30) dropped",
             monte_carlo(impute(no_out, "half"), rng, intake_path=intake_path))

    for m in ("zero", "lod"):
        print_mc(f"SENSITIVITY · <LOD substituted with {m}",
                 monte_carlo(impute(ng, m), rng, intake_path=intake_path))

    print_mc("CHRONIC AVERAGING · 100 loaves per person, bought all over town",
             monte_carlo(impute(ng, "half"), rng, intake_path=intake_path,
                         loaves_per_person=100))

    if intake_path is not None:
        print_mc("ALL-POPULATION intake (includes non-consumers)",
                 monte_carlo(impute(ng, "half"), rng, intake_path=intake_path,
                             consumers_only=False))
        lod_adequacy(intake_path, bw)


def lod_adequacy(intake_path: Path, bw_kg: float = 60.0) -> None:
    """Is the assay sensitive enough to certify safety at all?

    A "<LOD" result is routinely read as "clean". That reading is only
    valid if a loaf sitting exactly AT the detection limit would be below
    the risk benchmark. Combining the assay's LOD with measured intake
    tests that directly - and it is a question neither source dataset can
    answer alone: the bread paper has the assay but no intake, the survey
    has intake but no contamination.
    """
    if not intake_path.exists():
        return
    d = pd.read_csv(intake_path)
    d = d[d["intake_g_day"] > 0]
    x = d["intake_g_day"].to_numpy(float)
    w = d["person_weight"].to_numpy(float)

    def wq(q):
        i = np.argsort(x)
        xs, ws = x[i], w[i]
        c = np.cumsum(ws) - 0.5 * ws
        return float(np.interp(q / 100.0, c / ws.sum(), xs))

    risk_at_lod = LOD_UGG * x / 1000.0 / bw_kg * SLOPE
    share = 100 * w[risk_at_lod > 1e-5].sum() / w.sum()

    print()
    print("=" * 76)
    print("IS THE SCREENING ASSAY SENSITIVE ENOUGH TO CERTIFY SAFETY?")
    print(f"Risk to a bread consumer from a loaf sitting exactly at the "
          f"{LOD_UGG} ug/g limit")
    print("=" * 76)
    for name, q in (("lightest 5% of consumers", 5), ("median consumer", 50),
                    ("heaviest 5% of consumers", 95)):
        i = wq(q)
        r = LOD_UGG * i / 1000.0 / bw_kg * SLOPE
        print(f"   {name:<26} {i:5.1f} g/day  ->  {r:.2e}  "
              f"({r / 1e-5:5.1f}x the 1e-5 benchmark)")
    print(f"\n   {share:.1f}% of bread consumers exceed 1e-5 from a loaf "
          f"reported as NON-DETECT.")
    print("\n   Detection limit that WOULD support a 1e-5 clearance:")
    for name, q in (("median consumer (50th)", 50), ("heavy consumer (95th)", 95)):
        need = 1e-5 * 1000 * bw_kg / (wq(q) * SLOPE)
        print(f"     {name:<24} {need:.3f} ug/g   "
              f"({LOD_UGG / need:.0f}x lower than {LOD_UGG})")
    print("\n   Scope: this applies to the KI and PTZ spectrophotometric")
    print("   methods used in the source study, and to routine or field")
    print("   screening at a comparable detection limit. Confirmatory")
    print("   laboratories using chromatographic methods (ion chromatography,")
    print("   HPLC) reach far lower limits and are not what this addresses.")
    print("   For a screening assay at this LOD, a non-detect is not a pass.")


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

    # The tables above fix one concentration and one intake at a time.
    # --mc varies both together, which is what real exposure assessment
    # does, and reports the spread rather than a single number.
    if "--mc" in sys.argv:
        run_monte_carlo(df, root, bw)


if __name__ == "__main__":
    main()
