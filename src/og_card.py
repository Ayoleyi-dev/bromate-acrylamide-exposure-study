"""
Social preview card, 1200x630, for the case study page.

Design rules it follows:
  - Two panels, because the finding is TWO different problems in two foods.
  - The gold accent, not brass: on the dark surface brass is too low-contrast.
    This mirrors the portfolio's own rule (gold is the on-dark accent).
  - No brand logo, wrapper or brand colours anywhere.
  - A scope footer, so 62% cannot be misread as a national figure.
  - Nothing green: on a scrolling feed green reads as "safe" and would
    undercut the sodium finding.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

NIGHT = "#1d262f"
SLATE_LIFT = "#394854"
POWDER = "#bccad8"
CLOUD = "#edf0f2"
GOLD = "#d3a86c"
HAZE = "#a3b0bb"

DISPLAY = ["Candara", "Gill Sans MT", "Segoe UI", "DejaVu Sans"]
SANS = ["Segoe UI", "DejaVu Sans"]

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures" / "og_card.png"


def main() -> None:
    mpl.rcParams["savefig.facecolor"] = NIGHT
    fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor=NIGHT)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 1200)
    ax.set_ylim(0, 630)
    ax.axis("off")
    ax.set_facecolor(NIGHT)

    # Divider
    ax.plot([600, 600], [112, 520], color=SLATE_LIFT, lw=2, solid_capstyle="butt")

    panels = [
        (300, "LOCAL BREAD", "62%", "had a banned\ncarcinogen in it",
         "potassium bromate · banned since 2003\nvs 16% in the Helsinki comparison"),
        (900, "INSTANT NOODLES", "94%", "of a day's sodium\nin one pack",
         "no bromate · no TBHQ\nsame cancer risk as ordinary bread"),
    ]

    for cx, label, stat, caption, micro in panels:
        ax.text(cx, 468, label, color=GOLD, fontsize=16, fontweight="bold",
                ha="center", va="center", family=SANS,
                fontstretch="expanded")
        ax.text(cx, 372, stat, color=CLOUD, fontsize=104, ha="center",
                va="center", family=DISPLAY)
        ax.text(cx, 272, caption, color=POWDER, fontsize=23, ha="center",
                va="center", family=SANS, linespacing=1.45)
        ax.text(cx, 176, micro, color=HAZE, fontsize=13, ha="center",
                va="center", family=SANS, linespacing=1.6)

    # Header
    ax.text(600, 572, "TWO NIGERIAN STAPLES, TESTED", color=HAZE, fontsize=14,
            fontweight="bold", ha="center", va="center", family=SANS)

    # Footer rule + scope
    ax.plot([64, 1136], [92, 92], color=SLATE_LIFT, lw=1.5)
    ax.text(64, 58, "Benin City bread sample, n = 50  ·  120 g noodle pack  ·  "
                    "dietary exposure assessment",
            color=HAZE, fontsize=13, ha="left", va="center", family=SANS)
    ax.text(1136, 58, "Ayoleyi Gbenga-Ayodeji", color=POWDER, fontsize=13,
            ha="right", va="center", family=SANS)

    fig.savefig(OUT, dpi=100, facecolor=NIGHT)
    plt.close(fig)
    print(f"wrote {OUT}  ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
