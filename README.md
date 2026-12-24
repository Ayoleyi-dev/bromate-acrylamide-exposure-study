# What's actually in Nigerian bread and instant noodles?

**â†’ [Read the case study](https://ayoleyi-portfolio.vercel.app/work/bromate-bread-noodles.html)**
â€” the findings written up for a general reader, with the figures.

A quantitative exposure assessment of two staples, built to test widely
circulated claims about them against measured data and published
toxicological reference points.

The short version: **the hazards people worry about are mostly not the ones
that show up in the numbers, and the ones that do show up are largely
unremarked.**

---

## Headline findings

**1. An additive banned in Nigeria for over 20 years is still in most bread.**
Potassium bromate was banned by NAFDAC in 2003. In the largest published
sample set, **62% of Benin City loaves still contained measurable bromate**,
against 16% in a comparison set from Helsinki. The worst Nigerian loaf
exceeded the analytical calibration range at >1000 Âµg/g; the worst Finnish
loaf was 5.3 Âµg/g.

**2. Bromate is the single worst exposure in either food, by one to two
orders of magnitude.** Margins of exposure of **11 to 267**, against a
concern threshold of 10,000.

**3. Instant noodles are not a meaningful cancer risk relative to bread.**
Acrylamide margin of exposure for one 120 g pack is **1,063** â€” the same
band as ordinary retail bread at **1,785â€“3,058**. Bromate does not apply to
noodles at all: it is a dough conditioner that requires a leavened, proved
dough, and the noodle block is steamed and flash-fried.

**4. The real problem with the noodles is sodium, and it is not a cancer
question.** One 120 g pack delivers **1,888 mg of sodium â€” 94% of the WHO
adult daily limit.** Two packs is 189%.

**5. The fortification is substantial, but misses the deficiencies that
matter most locally.** One pack provides 124% of the daily value for
riboflavin and 46% for vitamin A, but only **11% for iron and 11% for
zinc** â€” the two micronutrient deficiencies with the heaviest burden in
Nigeria.

---

## Figures

### Bromate persists two decades after the ban

![Bromate concentrations in Nigerian and Finnish bread](figures/fig1_bromate_distribution.png)

### Every exposure modelled sits in the concern band

![Margin of exposure comparison](figures/fig2_margin_of_exposure.png)

### One pack is almost an entire day's sodium

![Indomie against WHO daily limits](figures/fig3_indomie_vs_limits.png)

### Fortified, but not with iron or zinc

![Micronutrient contribution per pack](figures/fig4_fortification.png)

---

## Claims examined

These are claims that circulate widely in public conversation about these
foods. Each was tested against measured data rather than argued about.

| Common claim | What the data says |
|---|---|
| "Bread and instant noodles are made from GMO wheat" | **Not supported.** No GM wheat is in commercial cultivation in any of Nigeria's wheat suppliers (Russia, EU/Black Sea, Canada, US). HB4 wheat exists commercially only in parts of South America. Nigeria approved HB4 *import* in 2022 for milling, not planting; that permit ran to July 2025 and no renewal was found. |
| "GMOs are shortening people's lifespan" | **Not supported.** The National Academies' review of the full research base found no persuasive evidence of adverse health effects. Global life expectancy rose from 64.6 years (1990) to 73.8 (2023). |
| "Instant noodles cause cancer" | **Not supported as stated.** The 2023 ethylene oxide recalls concerned a variant not registered for sale in Nigeria; NAFDAC subsequently tested 114 samples of Nigerian-produced noodles by GC-MS and found no ethylene oxide or its metabolite. Acrylamide exposure from one pack is comparable to a day's bread. |
| "Instant noodles contain a petroleum-derived preservative" | **Not supported for this product.** The pack declares no antioxidant of any kind â€” no TBHQ (E319), BHA (E320) or BHT (E321). An added antioxidant would require declaration. |
| "Instant noodles have no nutritional value" | **Not supported.** One pack supplies 12 g protein and 124% / 62% / 61% / 46% of the daily value for riboflavin, niacin, thiamin and vitamin A respectively. |
| "Instant noodles are bad for you" | **Supported â€” but via sodium, not carcinogens.** 94% of the WHO daily sodium limit in one pack. |
| "The bromate ban solved the bread problem" | **Not supported.** 62% of sampled loaves still contained measurable bromate 20 years on. |

The pattern worth noting: the mechanisms named in public debate are
consistently wrong, while the underlying intuition that both foods carry a
problem is consistently right. The problems are simply different ones â€”
an illegal additive in the bread, and sodium in the noodles.

---

## Method

The framework follows the toxicology; it is not a stylistic choice.

| Endpoint type | Method | Applied to |
|---|---|---|
| Genotoxic carcinogen, no threshold | Margin of exposure (BMDL Ã· exposure); concern below 10,000 | bromate, acrylamide |
| Nutrient with an intake target | % of daily target | sodium, saturated fat |
| Micronutrient | % of daily value | vitamins, minerals |

Exposure throughout:

```
dose (mg/kg bw/day) = concentration (Âµg/g) Ã— intake (g/day) / 1000 / body weight (kg)
```

Modelled for a 60 kg adult.

**MOE values and percentage-of-target values are not comparable with one
another.** They rest on different assumptions and are reported side by
side, never combined into a single score.

### Reference points

| Substance | Reference | Source |
|---|---|---|
| Acrylamide | BMDLâ‚â‚€ 0.17 mg/kg bw/day | EFSA 2015 â€” canonical |
| Bromate | hBMDLâ‚â‚€ 0.65 mg/kg bw/day | derived from Kurokawa rat data â€” **provisional** |
| Bromate (alternative) | cancer potency 0.19 per mg/kg bw/day | WHO, low-dose linear extrapolation |
| Sodium | <2,000 mg/day | WHO adult recommendation |
| Saturated fat | <10% of energy (22.2 g at 2,000 kcal) | WHO |

---

## Data

**Bromate** â€” 100 individual bread samples (50 Benin City, 50 Helsinki),
extracted from Table 1 of Osemwowa & Pohjanvirta (2023), *Journal of Food
and Nutrition Research* 11(2):109â€“114, [doi:10.12691/jfnr-11-2-1](https://doi.org/10.12691/jfnr-11-2-1),
CC BY 4.0. Extraction independently validated: our transcription yields
exactly the 15 samples above 10 Âµg/g that the paper's own discussion
reports.

**Instant noodle composition** â€” primary data. Photographs of a Nigerian
retail pack and carton, December 2026. Indomie Chicken Flavour Super Pack,
120 g, Dufil Prima Foods, NAFDAC 01-0877, batch A51.

> **Note on the label.** The pack declares **salt, not sodium**. Sodium is
> derived as salt Ã— 0.3934 â†’ 1,574 mg per 100 g. The derivation reproduces
> the label's own printed 70% daily value against a 2,300 mg reference,
> which serves as an internal consistency check. Reading the printed 4 g as
> sodium would overstate it 2.5Ã—.

**Acrylamide** â€” literature values; no Nigerian measurements exist in this
dataset (see L9).

**Bread intake** â€” no published Nigerian per-capita *bread* figure exists.
Wheat-based bounds of 40â€“68.5 g/day are used as an **upper bound**, derived
from USDA FAS and FAOSTAT. The two sources differ by ~70% for definitional
reasons (total domestic use vs food supply net of feed, seed and waste),
and are reported separately rather than averaged.

---

## What this does not establish

Read [`LIMITATIONS.md`](LIMITATIONS.md) before citing any number here. It registers sixteen limitations, each named against the specific claim it
threatens, written before results were finalised. Four have since been
closed by obtaining primary data; the rest stand.

The most consequential open ones:

- **The bread intake term is a bound, not an estimate** (L6). Every
  absolute bromate dose inherits this.
- **The bromate reference dose is provisional** (L3). The *ordering* of
  results is robust; the absolute MOEs are not.
- **Findings are for Benin City**, n=50, one collection period (L7).
- **Acrylamide concentrations are transferred from non-Nigerian
  measurements** (L9).

[`CORRESPONDENCE.md`](CORRESPONDENCE.md) logs a data request to the
original authors covering two unresolved discrepancies in the source
table.

---

## Repository

```
data/
  osemwowa2023_bread_samples.csv     100 bread samples, per-sample values
  indomie_pack_ingredients.md        ingredient declaration, transcribed
  indomie_nutrition_label.md         nutrition panel + saltâ†’sodium derivation
src/
  exposure.py          concentration summaries, censoring, WHO slope-factor
                       risk; --mc runs the Monte Carlo
  intake_microdata.py  builds a Nigerian bread-intake distribution from
                       GHS-Panel Wave 5 (run it to see what it needs)
  moe.py               common-framework comparison, sensitivity analyses
  endpoints.py         all four endpoints, per-pack panel
  figures.py           the four figures
  og_card.py           social preview card
  make_pdfs.py         renders these documents to docs/*.pdf
figures/           rendered PNGs
LIMITATIONS.md     sixteen registered limitations
CORRESPONDENCE.md  data request log
```

### Running it

```bash
python -m venv venv
venv/Scripts/activate        # Windows;  source venv/bin/activate on Unix
pip install pandas numpy matplotlib

cd src
python exposure.py           # concentrations, censoring, risk estimates
python exposure.py --mc      # Monte Carlo: both inputs varying together
python moe.py                # cross-compound comparison + sensitivity
python endpoints.py          # all endpoints, per-pack panel
python figures.py            # regenerate figures/
python intake_microdata.py   # survey intake pipeline (prints what it needs)
```

### The Monte Carlo

The deterministic tables fix one concentration and one intake at a time.
`--mc` varies both together across 10,000 simulated people: concentration
by resampling the 50 observed loaves with replacement (empirical, not a
fitted curve â€” the data is too skewed and has a spike at the detection
limit, and a smooth fit would erase both), intake from the survey
distribution if one is present and from a clearly labelled assumed prior
if not.

It reports five panels: the primary run, the right-censored loaf dropped,
both alternative `<LOD` substitutions, and a chronic-averaging run. That
last one matters more than it looks â€” see **L15**. Seed is fixed at 42,
so the percentiles reproduce exactly.

---

## Acknowledgements

**Emmanuel Amos** â€” contributions to the work, and the photographs of the
Indomie pack and carton on which the entire instant-noodle analysis rests.
Before that primary data the noodle figures ran on foreign retailer
listings that contradicted each other.

**Treasure** â€” for raising the question that started the project.

**Etinosa Usiosefe Osemwowa and Professor Raimo Pohjanvirta**, University
of Helsinki â€” for publishing their full per-sample table rather than a
summary, under CC BY 4.0. This analysis would not have been possible from
a summary.

With thanks also to the Department of Biochemistry, University of Lagos,
and to everyone who read a draft or argued with a number. Any remaining
errors are mine.

---

*Ayoleyi Gbenga-Ayodeji Marvelous â€” Department of Biochemistry, University
of Lagos.*

*Source bread data Â© the original authors under CC BY 4.0. Analysis and
figures in this repository are original work. This is an independent
student case study, not dietary or medical advice.*
