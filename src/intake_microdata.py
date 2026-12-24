"""
Build a Nigerian per-capita bread intake distribution from survey microdata.

Primary source: GHS-Panel Wave 5 (NGA_2023_GHSP-W5), World Bank Microdata
Library catalogue 6410. Its 2023/24 fieldwork matches the year the Benin
City bread samples were collected, which is why it beats the larger but
older NLSS 2018/19 for this job. NLSS stays available as a sensitivity
check, and has the bigger sample if you ever want Edo State on its own.

This script has two modes.

  DISCOVER  (no --build flag, or raw files missing)
            Reports exactly which files are present and what columns they
            hold, so the extraction can be written against the real schema.

  BUILD     (--build, once the mapping below is filled in)
            Produces data/nigeria_bread_intake_g_day.csv with one row per
            household: hh_id, zone, state, sector, hh_size, intake_g_day,
            person_weight.

Nothing here guesses a column name. Writing an extraction against
invented variable names produces numbers that look authoritative and are
fiction, which is worse than having no estimate at all.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_ghs_w5"
OUT = ROOT / "data" / "nigeria_bread_intake_g_day.csv"

# Filled in after DISCOVER has shown the real schema. Left empty on purpose.
MAPPING: dict[str, object] = {
    "consumption_file": None,   # 7-day food consumption module
    "convfactor_file": None,    # non-standard unit -> kg conversion table
    "roster_file": None,        # household roster, for household size
    "weights_file": None,       # household survey weights
    "bread_item_code": None,    # VERIFY in the questionnaire. Do not assume 25.
    "col_hhid": None,
    "col_item": None,
    "col_qty": None,
    "col_unit": None,
    "col_hhweight": None,
    "col_zone": None,
    "col_state": None,
    "col_sector": None,         # urban / rural
}

DOWNLOAD_NOTE = """
No raw survey files found in data/raw_ghs_w5/.

Download GHS-Panel Wave 5 (NGA_2023_GHSP-W5) from
  https://microdata.worldbank.org/catalog/6410
or the NBS mirror
  https://microdata.nigerianstat.gov.ng/index.php/catalog/82
Registration is free. Take the Stata (.dta) or CSV archive, and from it you
need these four things plus the questionnaire:

  1. FOOD CONSUMPTION module - the 7-day household recall with one row per
     food item, carrying item code, quantity and unit.
  2. FOOD CONVERSION FACTORS - the table that turns "2 loaves" into
     kilograms. Usually keyed on item + unit, sometimes also by zone.
  3. HOUSEHOLD ROSTER (or a household-size file) - to divide household
     consumption by the number of people eating it.
  4. HOUSEHOLD WEIGHTS - the cross-sectional survey weights, so urban,
     rural and zonal shares match the real population.
  5. HOUSEHOLD QUESTIONNAIRE PDF - needed to confirm the bread item code
     and the unit codes. This is not optional: the code differs between
     waves, and reading the wrong one silently produces a bread estimate
     that is actually rice.

Unzip all of it into data/raw_ghs_w5/ and run this script again. It will
print the real file names and columns, and the extraction gets written
against those rather than against a guess.
"""


def discover() -> None:
    files = sorted(
        p for p in RAW.rglob("*")
        if p.is_file() and p.suffix.lower() in {".dta", ".csv", ".sav", ".pdf"}
    )
    if not files:
        print(DOWNLOAD_NOTE)
        return

    print(f"Found {len(files)} files under {RAW}\n")
    hints = {
        "food/consumption": ("cons", "food", "sect6", "sect7", "s6", "s7"),
        "conversion factors": ("conv", "factor", "nsu", "unit"),
        "roster / hh size": ("roster", "sect1", "s1", "member", "hhsize"),
        "weights": ("weight", "wt", "ehhsize", "cover"),
    }

    for p in files:
        rel = p.relative_to(RAW)
        if p.suffix.lower() == ".pdf":
            print(f"[pdf]  {rel}   <- read this to confirm the bread item code")
            continue
        tags = [k for k, pats in hints.items()
                if any(s in p.name.lower() for s in pats)]
        try:
            if p.suffix.lower() == ".dta":
                df = pd.read_stata(p, convert_categoricals=False)
            elif p.suffix.lower() == ".csv":
                df = pd.read_csv(p, low_memory=False)
            else:
                print(f"[skip] {rel} (unsupported: {p.suffix})")
                continue
        except Exception as e:  # noqa: BLE001
            print(f"[err]  {rel}: {type(e).__name__}: {e}")
            continue

        print(f"\n--- {rel}   {df.shape[0]:,} rows x {df.shape[1]} cols"
              f"{'   <- likely ' + ', '.join(tags) if tags else ''}")
        print("    columns:", ", ".join(map(str, df.columns[:40])))
        if len(df.columns) > 40:
            print(f"    ... and {len(df.columns) - 40} more")
        # Any column that looks like a food item code: show its range, so the
        # bread code can be located against the questionnaire.
        for c in df.columns:
            if "item" in str(c).lower() and df[c].dtype.kind in "iufc":
                u = df[c].dropna().unique()
                print(f"    {c}: {len(u)} distinct codes, "
                      f"min={u.min():g} max={u.max():g}")

    print("\nNext: confirm the bread item code in the questionnaire PDF, then"
          "\nfill MAPPING at the top of this file and run with --build.")


def build() -> None:
    missing = [k for k, v in MAPPING.items() if v is None]
    if missing:
        sys.exit(
            "MAPPING is not filled in yet; still unknown:\n  "
            + "\n  ".join(missing)
            + "\n\nRun without --build to inspect the real schema first."
        )

    # --- extraction, written once MAPPING is real -----------------------
    # Steps, in order, each of which a reviewer will check:
    #   1. read consumption module, filter to the verified bread item code
    #   2. LEFT join the conversion factors on (item, unit[, zone]) and
    #      report the share of rows that failed to map, rather than
    #      dropping them silently - unmapped rows are a known bias
    #   3. quantity x conversion factor x 1000 -> grams over 7 days
    #   4. sum to household, join household size and weights
    #   5. intake_g_day = total_g / (7 * hh_size)
    #   6. person_weight = hh_weight * hh_size
    #   7. write OUT, and print weighted mean/P5/P25/P50/P75/P95 for both
    #      all-population and consumers-only, plus urban/rural and
    #      South-South / Edo splits where n is large enough to report
    raise NotImplementedError(
        "MAPPING is populated but the extraction body for this schema has "
        "not been implemented. Implement steps 1-7 above against the "
        "column names reported by DISCOVER."
    )


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    if "--build" in sys.argv:
        build()
    else:
        discover()
