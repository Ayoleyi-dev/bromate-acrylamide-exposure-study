"""
Figures for the README. Static PNG, light surface only.

Palette: dataviz reference instance (validated default slots, used in order).
Forms chosen by the data's job, not by habit:
  fig 1  two groups, skewed + left-censored  -> strip plot, log axis
  fig 2  magnitude against a threshold       -> ranked bars, one hue, log axis
  fig 3  ratios each against their own limit -> meter list
  fig 4  ratios each against their own limit -> meter list
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from endpoints import (BMDL_ACRYLAMIDE, BMDL_BROMATE, INTAKE_MED, INTAKE_P95,
                       NA_PER_100G, PACK_G, SATFAT_BUDGET_G, SATFAT_PER_100G,
                       TARGET_SODIUM, dose_from_food, moe)
from exposure import LOD_UGG, impute, load

# --- palette ----------------------------------------------------------
SURFACE = "#ffffff"
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
S1 = "#257de0"        # categorical slot 1, blue
S2 = "#f47230"        # categorical slot 2, orange
TRACK = "#cce3fd"     # blue ramp step 100
CRITICAL = "#dc3c3d"
WARNING = "#fbb315"

mpl.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans", "sans-serif"],
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2,
    "text.color": INK,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "axes.titlecolor": INK,
    "savefig.facecolor": SURFACE,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

ROOT = Path(__file__).resolve().parents[1]
FIGDIR = ROOT / "figures"
FIGDIR.mkdir(exist_ok=True)


def _title(fig, title, subtitle, y=0.965):
    """Title at FIGURE level, so a long y-label column cannot centre it."""
    fig.text(0.012, y, title, fontsize=13, fontweight="bold", color=INK,
             va="top", ha="left")
    fig.text(0.012, y - 0.072, subtitle, fontsize=9.5, color=INK2,
             va="top", ha="left")


def _source(fig, text, y=0.018):
    fig.text(0.012, y, text, fontsize=7.6, color=INK2, va="bottom", ha="left")


def fig1_bromate_distribution(df):
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    rng = np.random.default_rng(0)

    for i, (country, colour) in enumerate([("Nigeria", S1), ("Finland", S2)]):
        g = df[df["country"] == country]
        det = g[g["censor_ki"] != "left"]["conc_ki_ugg"].to_numpy(float)
        n_cens = int((g["censor_ki"] == "left").sum())
        y = np.full(len(det), i) + rng.uniform(-0.11, 0.11, len(det))
        ax.scatter(det, y, s=46, color=colour, alpha=0.78, linewidths=1.4,
                   edgecolors=SURFACE, zorder=3)
        # Name and its count sit together, above that group's own dots.
        ax.text(0.33, i + 0.46, country, color=INK, fontsize=11,
                fontweight="bold", va="bottom")
        ax.text(0.33, i + 0.42,
                f"{len(det)} of 50 detected · {n_cens} below limit",
                color=INK2, fontsize=8.6, va="top")

    ax.axvspan(0.26, LOD_UGG, color=GRID, alpha=0.6, zorder=0)
    ax.axvline(LOD_UGG, color=AXIS, lw=1.2, ls=(0, (4, 3)), zorder=1)
    ax.text(LOD_UGG * 1.12, -0.52, f"detection limit {LOD_UGG} µg/g",
            fontsize=8.2, color=INK2, va="center")

    ax.annotate("one loaf exceeded the\ncalibration range (>1000)",
                xy=(980, 0.17), xytext=(200, 0.72), fontsize=8.2, color=INK2,
                ha="center",
                arrowprops=dict(arrowstyle="-", color=AXIS, lw=1.1,
                                connectionstyle="arc3,rad=-0.3"))

    ax.set_xscale("log")
    ax.set_xlim(0.26, 2600)
    ax.set_ylim(-0.75, 1.95)
    ax.set_yticks([])
    ax.set_xlabel("Bromate in bread, µg/g  (log scale)", fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)

    _title(fig, "Bromate is still in Nigerian bread, 20 years after the ban",
           "50 loaves per city. Each dot is one loaf. Potassium bromate has been "
           "banned in Nigeria since 2003.")
    _source(fig, "Data: Osemwowa & Pohjanvirta (2023), J Food Nutr Res "
                 "11(2):109–114, Table 1 · KI spectrophotometric method")
    fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.17)
    fig.savefig(FIGDIR / "fig1_bromate_distribution.png", dpi=170)
    plt.close(fig)


def fig2_moe(df):
    ng = impute(df[df["country"] == "Nigeria"], "half")
    rows = [
        ("Bromate — mean loaf, heavy bread eater", moe(BMDL_BROMATE,
         dose_from_food(ng.mean(), INTAKE_P95)), True),
        ("Bromate — mean loaf, typical eater", moe(BMDL_BROMATE,
         dose_from_food(ng.mean(), INTAKE_MED)), True),
        ("Bromate — median loaf, heavy bread eater", moe(BMDL_BROMATE,
         dose_from_food(ng.median(), INTAKE_P95)), True),
        ("Bromate — median loaf, typical eater", moe(BMDL_BROMATE,
         dose_from_food(ng.median(), INTAKE_MED)), True),
        ("Acrylamide — Indomie, 1 pack (120 g)", moe(BMDL_ACRYLAMIDE,
         dose_from_food(80.0 / 1000, PACK_G)), False),
        ("Acrylamide — bread, typical eater", moe(BMDL_ACRYLAMIDE,
         dose_from_food(83.4 / 1000, INTAKE_MED)), False),
    ]
    rows.sort(key=lambda r: r[1])
    labels = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    prov = [r[2] for r in rows]
    y = np.arange(len(rows))

    fig, ax = plt.subplots(figsize=(9.5, 4.0))
    ax.barh(y, vals, height=0.52, color=S1, zorder=3,
            edgecolor=SURFACE, linewidth=2)
    ax.axvline(10_000, color=CRITICAL, lw=2, zorder=4)
    ax.text(11_500, 0.05, "10,000\nconcern threshold\n← everything is below it",
            fontsize=8.6, color=CRITICAL, va="center", fontweight="bold")

    for yi, v, p in zip(y, vals, prov):
        ax.text(v * 1.16, yi, f"{v:,.0f}" + ("  *" if p else ""),
                va="center", fontsize=9.6, color=INK, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.6, color=INK)
    ax.set_xscale("log")
    ax.set_xlim(5, 400_000)
    ax.set_xlabel("Margin of exposure  (log scale — higher is safer)", fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["left"].set_color(AXIS)

    _title(fig, "Every exposure modelled falls in the concern band",
           f"Margin of exposure = benchmark dose ÷ intake. 60 kg adult, bread "
           f"intake measured from GHS-Panel Wave 5 "
           f"({INTAKE_MED:.1f} and {INTAKE_P95:.1f} g/day). Lower is worse.")
    _source(fig, "* Bromate reference dose is provisional (see LIMITATIONS L3); "
                 "the ordering is robust, the absolute values are not.")
    fig.subplots_adjust(left=0.285, right=0.985, top=0.78, bottom=0.19)
    fig.savefig(FIGDIR / "fig2_margin_of_exposure.png", dpi=170)
    plt.close(fig)


def _meter_list(ax, rows, note):
    """rows: (label, pct_of_limit, value_text)"""
    y = np.arange(len(rows))[::-1]
    for yi, (label, pct, vtext) in zip(y, rows):
        over = pct > 100
        ax.barh(yi, 100, height=0.42, color=TRACK, zorder=2)
        ax.barh(yi, min(pct, 100), height=0.42,
                color=CRITICAL if over else S1, zorder=3)
        if over:
            ax.barh(yi, pct - 100, left=100, height=0.42, color=CRITICAL,
                    alpha=0.42, zorder=3)
        ax.text(-3, yi, label, ha="right", va="center", fontsize=9.8, color=INK)
        ax.text(max(pct, 100) + 3, yi,
                f"{vtext}   {pct:.0f}%" + ("  ▲ over" if over else ""),
                va="center", fontsize=9.4, color=CRITICAL if over else INK,
                fontweight="bold" if over else "normal")

    ax.axvline(100, color=AXIS, lw=1.4, zorder=4)
    ax.set_xlim(0, 270)
    ax.set_ylim(-0.6, len(rows) - 0.35)
    ax.set_yticks([])
    ax.set_xticks([0, 50, 100])
    ax.set_xticklabels(["0", "50%", "100% of daily limit"], fontsize=9)
    ax.grid(axis="x", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    for s in ("left", "bottom"):
        ax.spines[s].set_visible(False)
    return note


def fig3_indomie_limits():
    f = PACK_G / 100.0
    na1 = NA_PER_100G * f
    sf1 = SATFAT_PER_100G * f
    rows = [
        ("Sodium — 1 pack", 100 * na1 / TARGET_SODIUM, f"{na1:,.0f} mg"),
        ("Sodium — 2 packs", 100 * 2 * na1 / TARGET_SODIUM, f"{2 * na1:,.0f} mg"),
        ("Saturated fat — 1 pack", 100 * sf1 / SATFAT_BUDGET_G, f"{sf1:.1f} g"),
        ("Saturated fat — 2 packs", 100 * 2 * sf1 / SATFAT_BUDGET_G,
         f"{2 * sf1:.1f} g"),
    ]
    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    note = _meter_list(ax, rows, "")
    _title(fig, "One 120 g pack is 94% of an adult's daily sodium limit",
           "Indomie Chicken Flavour Super Pack, ₦400 · measured against WHO adult "
           "daily limits")
    _source(fig,
            "Sodium derived from the printed 'Salt 4 g per 100 g' × 0.3934.  "
            "Limits: WHO 2,000 mg sodium/day; saturated fat <10% of a 2,000 kcal "
            "diet (22.2 g).")
    del note
    fig.subplots_adjust(left=0.235, right=0.985, top=0.76, bottom=0.21)
    fig.savefig(FIGDIR / "fig3_indomie_vs_limits.png", dpi=170)
    plt.close(fig)


def fig4_fortification():
    f = PACK_G / 100.0
    micro = [("Riboflavin", 103), ("Niacin", 52), ("Thiamin", 51),
             ("Vitamin B6", 39), ("Vitamin A", 38), ("Folic acid", 32),
             ("Vitamin B12", 28), ("Pantothenate", 15), ("Iron", 9),
             ("Zinc", 9), ("Calcium", 2)]
    labels = [m[0] for m in micro]
    vals = [m[1] * f for m in micro]
    y = np.arange(len(micro))[::-1]

    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    colours = [WARNING if lab in ("Iron", "Zinc") else S1 for lab in labels]
    ax.barh(y, vals, height=0.56, color=colours, zorder=3,
            edgecolor=SURFACE, linewidth=2)
    for yi, v, lab in zip(y, vals, labels):
        ax.text(v + 1.6, yi, f"{v:.0f}%", va="center", fontsize=9.3,
                color=INK, fontweight="bold" if lab in ("Iron", "Zinc") else "normal")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.6, color=INK)
    ax.set_xlim(0, 145)
    ax.set_xlabel("% of daily value delivered by one 120 g pack", fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["left"].set_color(AXIS)

    ax.text(44, 1.4, "▲  Iron and zinc — the deficiencies most\n"
                     "     prevalent in Nigeria — are the weakest",
            fontsize=9, color="#8a5a00", fontweight="bold", va="center")

    _title(fig, "The fortification is real, but it misses iron and zinc",
           "Indomie Chicken Flavour Super Pack, per 120 g pack, from the printed "
           "label")
    fig.subplots_adjust(left=0.115, right=0.985, top=0.84, bottom=0.11)
    fig.savefig(FIGDIR / "fig4_fortification.png", dpi=170)
    plt.close(fig)


def main():
    df = load(ROOT / "data" / "osemwowa2023_bread_samples.csv")
    fig1_bromate_distribution(df)
    fig2_moe(df)
    fig3_indomie_limits()
    fig4_fortification()
    for p in sorted(FIGDIR.glob("*.png")):
        print(f"wrote {p.name}  ({p.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
