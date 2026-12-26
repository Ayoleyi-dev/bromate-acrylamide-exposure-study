# Limitations register

Written before results are finalised, so that nothing here is chosen after
the fact to suit a conclusion. Each entry names **the specific claim it
threatens**, not just the problem. A limitation that threatens no claim we
make is noise; a limitation that threatens our headline needs a sensitivity
analysis beside it.

Primary data source: Osemwowa, E. U. & Pohjanvirta, R. (2023). "Adulteration
of Bread with Potassium Bromate: A Comparative Study between Nigeria and
Finland." *Journal of Food and Nutrition Research* 11(2), 109-114.
doi:10.12691/jfnr-11-2-1. CC BY 4.0. Table 1 extracted from the
open-access PDF by us.

**Extraction check passed:** our extraction yields exactly 15 Nigerian
samples above 10 ug/g, matching the count stated in the paper's own
discussion. This is independent evidence the table transcribed correctly.

---

## L1 - Per-sample grain type is not recoverable

**What:** The paper gives grain composition only as group totals for the
Nigerian set (15 oat, 15 wheat, 10 multigrain, 10 whole-grain barley). It
never states which loaf is which. Our CSV therefore has no `bread_type`
column.

**Claim threatened:** The authors' statement that "there was no correlation
between bromate concentrations and the grains of which the bread was baked."
We cannot verify it, and neither can any other reader.

**What we can still establish from the published text:** their evidence is
the split of the 15 loaves above 10 ug/g - 5 wheat, 5 oat, 2 barley, 3
multigrain. Under the null that grain is irrelevant, the proportional
expectation given group sizes is 4.5 / 4.5 / 3.0 / 3.0. The observed split
is almost exactly that, so the claim is *consistent* with their data. But
15 observations across 4 groups has close to no power to detect a real
difference.

**How we state it:** "No evidence of an association between grain type and
bromate level was reported; the study was not powered to detect one."
We do **not** write "grain type does not affect bromate level." Absence of
evidence is not evidence of absence, and the distinction is the whole point.

**Action — closed as unobtainable 2026-12-26.** We tried to request the
per-sample data from the corresponding author. No contact address is
printed in the paper, the journal's article page or the institutional
repository copy, and the address attempted did not reach them. There is
no further route we are willing to pursue, so **L1 stands permanently as
written**: the claim cannot be verified by anyone working from the
published record, which is itself the point worth making.

---

## L2 - Three samples disagree with the paper's own mismatch count

**What:** Nigerian samples 9, 10 and 33 are recorded in Table 1 as `<LOD`
by both spectrophotometric methods, yet their staining reaction is "Light
purple." The text states that "except for two cases" visual observation
correctly separated below- from above-LOD samples. We count three. No
Finnish sample disagrees in either direction, and no above-LOD sample
failed to stain.

**Possible explanations, none verifiable from the publication:** a
typesetting error in Table 1; an error in the text's count; or the authors
counting mismatches in one direction only.

**Claim threatened:** *Not* the exposure estimate - see the sensitivity
analysis in `src/moe.py`, which shows the mean moves from 51.13 to at most
51.17 ug/g under every plausible treatment of those three samples, and the
median does not move at all. The discrepancy is immaterial to our headline.

What it does threaten is the paper's **practical field-method claim** - that
visual stain intensity can rank samples reliably where no spectrophotometer
is available. If 3 of 50 Nigerian samples stain without measurable bromate,
the false-positive rate for the visual method is 3/19 among true negatives
(~16%), not the ~4% the text implies. For a screening method intended for
field use by regulators, that difference matters.

**How we state it:** report the discrepancy, report our count, report that
it does not affect the exposure result, and flag the implication for the
visual method specifically.

**Action — closed as unobtainable 2026-12-26.** Raised alongside L1 and
blocked for the same reason: no reachable contact address. The
discrepancy is reported here and left unresolved rather than guessed at.

---

## L3 - Bromate has no canonical food-regulatory reference dose

**What:** EFSA's acrylamide BMDL10 of 0.17 mg/kg bw/day is a canonical
regulatory value. The bromate figure we use for the margin-of-exposure
comparison - hBMDL10 0.65 mg/kg bw/day - is derived from the Kurokawa renal
tumour data via an allometric factor of 4 in a *pool-water* assessment. It
is the only bromate reference point expressed as a dose that we have
sourced. WHO's own route is different: a cancer potency slope of 0.19 per
mg/kg bw/day with low-dose linear extrapolation, which yields a risk
estimate rather than an MOE.

**Claim threatened:** any *absolute* bromate MOE we quote.

**How we state it:** bromate MOEs are labelled provisional. The robust
finding is the **ordering** - bromate in Benin City bread sits roughly one
to two orders of magnitude worse than acrylamide in ordinary retail bread -
which holds under either reference point. We report the WHO slope-factor
risk estimate separately and never mix the two frameworks in one comparison.

---

## L4 - Analytical method is non-specific and biased near the LOD

**What:** The KI and PTZ methods measure oxidising capacity, not bromate
directly. The authors' own recovery test: 214% at 5 ug/ml, 60% at 50
ug/ml, 102% at 100 ug/ml. Values near the LOD are therefore inflated,
possibly around two-fold. The authors say so themselves.

**Claim threatened:** the low end of the distribution, and hence the median
and our median-based MOE. The high-concentration samples that drive the
mean are the better-recovered ones.

**Supporting evidence that the signal is real:** ICP-MS total bromine on a
separate batch gave 21-25 ug/g for all 8 Nigerian samples against 1.5-5.4
ug/g for 6 of 7 Finnish ones, with a published natural background of
7.3 +/- 2.3 ug/g (Cunningham & Warner 2000, n=5). The Nigerian excess is
corroborated by an independent method.

**A consequence that turned out to be a finding, not a limitation.** Once
measured intake was available, the 0.77 ug/g detection limit could be
tested against the risk benchmark directly. A loaf at exactly the LOD
gives the median consumer 6.0x the 1e-5 benchmark, and 100% of consumers
exceed it. Clearing a loaf at 1e-5 would need 0.128 ug/g for the median
consumer and 0.045 ug/g for a 95th-percentile consumer. Reported as
finding 5 in the README.

**What this does and does not say about the non-detects.** It is a
statement about the *assay's resolving power*, not about the samples. For
any loaf recorded as "<LOD" by this method, in either country, the result
is uninformative at the 1e-5 level: the instrument cannot see down to
where the benchmark sits. That is not evidence of hidden bromate. For the
Finnish samples in particular there is positive evidence the other way -
bromate has been banned in the EU since 1992, and ICP-MS total bromine on
the Finnish batch sits at or below the published natural background
(1.5-5.4 ug/g against 7.3 +/- 2.3), which is what uncontaminated bread
looks like. The correct reading is that a screening non-detect is not a
clearance, not that non-detects are concealing contamination.

It also explains why the left-censoring sensitivity analysis matters more
than it first appeared. The substitution choice is not housekeeping: it
moves the share of consumers over the benchmark from 61% to 100%, because
it is really a question about whether non-detects can be treated as
zero - and this finding says they cannot be treated as demonstrated-safe.

---

## L5 - One sample is right-censored

**What:** Nigerian sample 30 exceeded the top calibration standard, reported
only as >1000 ug/g. We store it as 1000 with `censor_ki = right`, which is
a floor, not a measurement.

**Claim threatened:** the mean. Dropping it moves the mean from 51.13 to
31.77 ug/g - a 38% change from a single observation.

**How we state it:** report mean with and without it, always report the
median alongside, and never quote a mean alone on a distribution with a
mean/median ratio of 14.

---

## L6 - LARGELY CLOSED 2026-12-24: measured from GHS-Panel Wave 5

**Resolution:** bread intake is no longer a bound. `intake_microdata.py`
derives it from the Wave 5 7-day consumption module (n = 4,715
households), weighted by `popw x hhsize`:

| | mean | P5 | P50 | P95 |
|---|---|---|---|---|
| Consumers only (n = 2,454) | **30.4** | 8.3 | 24.6 | 69.6 |
| All population (n = 4,715) | **15.1** | 0 | 0 | 54.8 |

All figures g/person/day. 52.0% of households ate bread in the recall
week. The post-planting visit gives 34.1 g/day consumers-only, 12% above
the post-harvest figure, which is a reasonable seasonal stability check
rather than a contradiction.

**It validates the old bound.** The wheat-supply ceiling was 40-68.5
g/day for *all* wheat products. Measured bread alone, at 30.4 g/day for
consumers, sits below it - exactly as it must, since wheat also becomes
noodles, pasta and semovita. The bound was a true bound.

**Edo State specifically:** 31.1 g/day consumers-only (n = 118), close to
the national figure. The South South *zone* is higher at 38.6, but Edo
itself is not, and n = 118 makes its own estimate noisy. The national
consumer figure is the defensible denominator; quoting the zone would
overstate it.

What still stands from the original entry is below, because the measured
figure inherits its own limits - L13 and L14 in particular.

---

### Original entry: the intake term is a bound, not an estimate

**What:** No published per-capita *bread* consumption figure for Nigeria in
grams per day exists that we can find. NLSS 2018/19 and GHS-Panel Wave 5
contain the underlying consumption modules but publish expenditure, not
quantities.

**What we now have (partial resolution):** three routes to a *wheat* figure.

| Source | Figure | g/day |
|---|---|---|
| USDA FAS (2025) | 25 kg wheat/capita/yr | 68.5 |
| FAOSTAT via FFI Nigeria profile | wheat in food supply | 40 |
| OWID/FAOSTAT (2024) | 155 kcal/capita/day from wheat | ~46 at 340 kcal/100 g |

The USDA and FAOSTAT figures disagree by ~70%, and the reason is
definitional, not an error: USDA "consumption" is total domestic use, while
FAOSTAT "food supply" is net of feed, seed, waste and industrial use. Quote
both and say why they differ; do not average them.

**The remaining gap:** all three are **wheat**, not bread. Wheat in Nigeria
also becomes noodles, pasta, semovita and confectionery. The bread fraction
is unknown. So 40-68.5 g/day is an **upper bound on bread intake**, not an
estimate of it, and every bromate dose derived from it is correspondingly
an upper bound.

**A second gap:** these are per-capita averages across the whole
population, including people who eat no bread. Exposure assessment usually
wants consumer-only intake, which is higher. The two errors push in
opposite directions and do not cancel in any knowable way.

**Claim threatened:** every absolute dose and MOE in the project.

**How we state it:** results are presented across the bounded range, never
as a point estimate, and labelled as upper bounds. Deriving a bread-specific
consumer intake from NLSS or GHS-Panel microdata remains the highest-value
open task and would be an original contribution.

---

## L8 - CLOSED 2026-12-24: Nigerian label obtained

**Original concern:** nutrition figures came from foreign retailer listings
that disagreed with each other, with pack fat content assumed outright.

**Resolution:** the pack was photographed. Product identified as Indomie
Chicken Flavour **Super Pack**, Dufil Prima Foods, NAFDAC 01-0877, batch
A51, produced 25 Oct 2026. Full panel transcribed in
`data/indomie_nutrition_label.md`.

**Important correction this produced:** the label declares **salt (4 g per
100 g), not sodium.** Sodium must be derived as salt x 0.3934 = 1574 mg per
100 g. Reading the printed figure as sodium would have overstated it 2.5x;
and the label's own 70% DV is against a 2300 mg reference, not WHO's 2000
mg, so quoting that percentage against WHO would have understated it. The
earlier retailer-based estimate (1110 mg/pack) turned out close to the
label-derived 70 g figure (1102 mg), but that was luck, not method.

---

## L11 - CLOSED 2026-12-24: net weight is 120 g

**Original concern:** no photograph showed the net weight, so per-pack
figures had to be carried for both a 70 g and a 120 g candidate.

**Resolution:** confirmed from the pack as **120 g**. This matches the
inference from the cooking instructions (400 cc of water, against 300 cc
for the standard pack), but the figure is now read rather than inferred.

All per-pack results are now single-valued. One pack delivers 1,888 mg
sodium, **94% of the WHO adult daily target**.

---

## L12 - CLOSED 2026-12-24: the prior was replaced with survey data

**Original concern:** `--mc` drew intake from Triangular(25, 75, 200
g/day), which is a defensible guess, not a measurement.

**Resolution:** `src/intake_microdata.py` now derives intake from
GHS-Panel Wave 5 and `--mc` resamples it. The fallback prior remains in
the code for anyone running without the survey, and still labels itself
ASSUMED PRIOR on every panel.

**How wrong the guess was, which is the point of having done this:** the
triangular prior had a mean of 100 g/day. The measured consumer mean is
**30.4 g/day**. The prior overstated intake roughly 3.3x, and since risk
is linear in intake it overstated mean risk by the same factor
(1.60e-2 -> 4.77e-3). A plausible-looking guess was wrong by more than
three times, in the direction that flatters the finding.

---

## L13 - At-home recall misses bread eaten outside the home

**What:** GHS-Panel's 7-day food module records what a household consumed
*at home*. Bread bought from a street vendor on the way to work, or eaten
at a buka, may sit in a separate "meals away from home" module or nowhere
at all. In Nigeria a substantial share of bread is eaten exactly that way.

**Claim threatened:** the intake term, in a known direction - this biases
intake, and therefore risk, **downwards**. The resulting estimate is
conservative, which is the safer direction to be wrong in, but it should
be stated rather than presented as neutral.

---

## L14 - Equal intra-household splitting, and a fixed 60 kg adult

**What:** Dividing household bread by household size assumes a toddler and
a labourer eat the same amount. They do not. The standard correction is
Adult Male Equivalents, which weights members by age and sex; we do not
apply it. Separately, every dose in the project divides by a fixed 60 kg
body weight.

**Claim threatened:** per-person intake and per-kg dose, in *opposite*
directions for children. A child eats less bread than the household
average (so equal splitting overstates their intake) but weighs far less
than 60 kg (so a fixed body weight understates their dose). The two errors
do not cancel, and the net effect on children is unknown. No statement in
this project should be read as applying to children.

---

## L15 - One loaf per simulated person is a model of bakery loyalty

**What:** The primary Monte Carlo draws a single loaf concentration per
simulated person. That models somebody who buys from one bakery for life,
at that bakery's contamination level.

**Why it matters:** the WHO slope factor applies to a **lifetime average**
dose. Somebody who buys from different bakeries sees their lifetime
average pulled toward the sample mean by the central limit theorem, and
the spread between people collapses. The run shows both: at 1 loaf per
person the P5-to-P99 risk spans roughly four orders of magnitude; at 100
loaves it spans less than one, while the **mean is unchanged**.

**How we state it:** the two panels answer different questions and both
are reported. Single-draw percentiles describe *inter-individual
variability under bakery loyalty*; the averaged panel is closer to the
quantity the slope factor was built for. Neither is quoted alone.

---

## L17 - The detection-limit finding is an application, not a new method

**What:** finding 5 was initially written as though nobody had asked
whether an assay's detection limit is adequate to demonstrate compliance
with a risk benchmark. A literature check showed otherwise, and the
claim has been narrowed.

**What already exists:**

- **The framework is published.** Belgian FASFC Scientific Committee
  Opinion 15-2019 (SciCom 2018-12) sets out a stepwise method: derive an
  "estimated acceptable concentration" (EAC) from a reference point,
  estimate the highest dietary exposure corresponding to the lowest
  achievable analytical decision limit (CCalpha), compare it to the
  toxicological screening value, and - verbatim - "If higher, the
  sensitivity of the analytical method needs to be improved." For
  genotoxic carcinogens the screening value is BMDL10 divided by the MOE
  uncertainty factor. That is this finding's logic, formalised, in 2019.
- **"Non-detect is not absence" is standard policy** at FAO/WHO, US EPA,
  Health Canada and EFSA, with established substitution conventions
  (zero, LOD/2, LOD) and sensitivity analysis.
- **Nigerian bromate exposure assessments exist**, including an Ado-Ekiti
  study reporting roughly 14-86 excess cancers per million from bread.

**What is still defensible as a contribution:** applying the framework to
the KI/PTZ spectrophotometric assay specifically, and measuring the
intake term from national survey microdata instead of assuming it. At
least one published Nigerian assessment appears to assume an ingestion
rate of 0.125 kg/day against a measured consumer mean of 0.030 kg/day -
roughly 4x. If that holds on inspection it is a more useful finding than
the novelty claim it replaces.

**RECONCILED 2026-12-24.** The gap against Olusola et al. (2024),
Ado-Ekiti, *Journal of Trace Elements and Minerals* 8:100158, is fully
accounted for arithmetically. Two factors pulling in opposite directions:

| | |
|---|---|
| Their 7 loaves: 0.01-0.06 mg/kg, mean **0.043** | vs Benin City mean **51.1**, median **3.65** |
| Concentration ratio | **1,193x** at the mean, 85x at the median |
| Their risk per mg/kg (86e-6 / 0.06) | **1.43e-3** |
| Ours (30.4 g/day, 60 kg, WHO slope 0.19) | **9.63e-5** |
| They are more conservative per mg/kg by | **14.9x** |
| Net: 1,193 / 14.9 | **80x** -> 4,770 / 80 = **60 per million**, inside their 14-86 |

Their two published endpoints are internally consistent (86e-6/0.06 =
1.433e-3; 14e-6/0.01 = 1.400e-3, within 2.4%), so their risks really are
linear in their measured concentrations and the ratio is a real combined
factor rather than curve-fitting. Units match throughout: 1 ug/g = 1
mg/kg. There is no unit error in `exposure.py`.

**What is verified vs back-solved.** Their concentrations (0.01-0.06
mg/kg) and adult risks (14-86 per million) are taken directly from the
paper. The *split* of their 14.9x into a slope factor and an intake rate
is back-solved: it is consistent with US EPA IRIS OSF = 0.7 (3.68x WHO's
0.19) paired with IR/BW ~ 0.00205 kg/kg/day, i.e. ~123 g/day at 60 kg or
~143 g/day at 70 kg - about 4x our measured 30.4 g/day consumer mean.
That decomposition is inference from their published ratio and awaits
direct inspection of their Methods section. The 14.9x total does not
depend on it.

**The more interesting observation.** Ado-Ekiti is not low relative to
us; it is low relative to everyone. Its highest loaf (0.06 mg/kg) sits
**18x below the lowest value reported in any other Nigerian study** -
Abuja 3.6-9.2, Jalingo 2.5-11.5, Kaduna 3.7-12.1, Eastern Nigeria
1.2-10.4, Uyo 1.1-3.8, Ibadan 1.2-9.3, all mg/kg. Benin City sits inside
that range at the low end and extends far above it. So the outlier
requiring explanation is Ado-Ekiti, not Benin City. A 100-1,000x spread
across published Nigerian bromate measurements is itself a finding, and
it reinforces L4 (analytical heterogeneity) and L7 (geographic scope):
these studies are not measuring a single national quantity.

**Hold lifted.** The risk figures may now be quoted outside this
repository. The constraints that remain are the ordinary ones already
registered - the bromate reference dose is provisional (L3), the data is
one city in one period (L7), and the intake term carries L13 and L14.

---

## L16 - CLOSED 2026-12-24: no unmapped units in the bread item

**Original concern:** households report "2 loaves", not kilograms, so
quantities need a conversion factor, and unmatched rows silently vanish.

**Resolution:** GHS-Panel Wave 5 ships the conversion factor already
merged into the consumption file (`s5bq2_cvn`, keyed on
item-unit-size-zone). For the bread item, **0.00% of reporting households
are unmapped** in both visits - quantity and factor are non-null on
exactly the same rows. The script measures and prints this rather than
assuming it.

Validated independently: quantity x factor gives a median of 1.15 kg of
bread per household per week, which is the right order of magnitude. Had
the factor converted to something other than kilograms, that number would
have been absurd.

---

## L9 - No Nigerian acrylamide measurements exist in our data

**What:** Every acrylamide concentration used is from outside Nigeria -
UK retail bread (FSA), Chinese instant noodles (Hebei LC-MS/MS), Japanese
surveys, Bangladeshi noodles. Acrylamide formation depends on frying
temperature, time, moisture and asparagine content of the flour, all of
which vary by producer and market.

**Claim threatened:** any statement that Nigerian bread or Nigerian Indomie
contains a particular acrylamide level.

**How we state it:** acrylamide results are explicitly labelled as
*transferred from non-Nigerian measurements* and framed as indicative of
the product category, not of the Nigerian product. The comparison between
bread and noodles is internally consistent because both are transferred the
same way; the absolute values are not Nigerian.

---

## L10 - CLOSED 2026-12-24: TBHQ is not in the product

**Original concern:** the TBHQ figure assumed the Codex/Hong Kong maximum
of 200 mg/kg on a fat basis, with no measurement of TBHQ in Indomie.

**Resolution:** a photograph of the Nigerian retail pack shows the noodle
block declares **no antioxidant of any kind** - no E319, E320 or E321. An
added antioxidant would require declaration. TBHQ is therefore dropped from
the analysis entirely rather than reported at a worst-case level.

See `data/indomie_pack_ingredients.md` for the full transcription. This is
the correct outcome: the limitation was removed by getting primary data,
not managed by hedging the number.

---

## L7 - Single city, single time point

**What:** n = 50, Benin City, one collection period. The seven earlier
Nigerian studies (Abuja n=20, Jalingo n=20, Kaduna n=5, Eastern Nigeria
n=23, Uyo n=4, Ibadan n=30) are from different cities, years and methods.

**Claim threatened:** any statement about "Nigerian bread" as a whole.

**How we state it:** findings are about Benin City. National statements wait
for the pooled analysis, and will carry between-study heterogeneity.
