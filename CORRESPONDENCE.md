# Data request log

Documenting attempts to obtain source data. Kept because a reviewer should
be able to see that the gaps in `LIMITATIONS.md` were pursued, not merely
noted.

---

## 2026-12-24 — Request to corresponding author, Osemwowa & Pohjanvirta (2023)

**Addressed to:** the corresponding author, Dept. of Food Hygiene and
Environmental Health, University of Helsinki. Address not reproduced here —
it is not published in the paper, and this log is public.
**Sent by:** A. Gbenga-Ayodeji, from University of Lagos address
**Concerns:** L1 (per-sample grain types), L2 (stain/LOD mismatch count)

Note on the address: the corresponding author's email is **not printed in
the published record**. Checked and absent from (a) the University of
Helsinki institutional reprint, (b) the SciEP HTML landing page at
pubs.sciepub.com/jfnr/11/2/1/, and (c) the publisher's own PDF, where the
line "*Corresponding author:" appears with no address following it. An
address was obtained separately and is not reproduced in this public log.
Fallback routes, if it bounces: ResearchGate, where the author is active,
or the University of Helsinki research portal profile.

No contact address was found for the first author, E. U. Osemwowa. The
email therefore asks Pohjanvirta to forward.

### Text sent

> Subject: Query on Table 1 — bread bromate study (J Food Nutr Res 11(2):109–114)
>
> Dear Professor Pohjanvirta,
>
> I am working on a secondary analysis of bromate exposure from bread in
> Nigeria and have been using the data in Table 1 of your 2023 paper with
> Dr Osemwowa. Two queries:
>
> 1. Would the per-sample grain types for the Nigerian set be available?
> The paper gives group totals (15 oat, 15 wheat, 10 multigrain, 10 barley)
> but not the assignment per loaf, so the reported absence of a
> grain/bromate correlation cannot be checked from the published table.
>
> 2. Nigerian samples 9, 10 and 33 are listed as below LOD by both methods
> but with a "Light purple" staining reaction, which gives three
> disagreements rather than the two the text describes. Could you confirm
> whether this is a typesetting issue in the table or a difference in how
> mismatches were counted? It bears on the false-positive rate for the
> visual screening method.
>
> If Dr Osemwowa holds the underlying data, I would be grateful if you
> could pass this on — I was unable to find a contact address for him.
>
> I would be glad to share the analysis when complete, and will cite the
> paper as the data source either way.
>
> With thanks,
> Ayoleyi Gbenga-Ayodeji Marvelous
> Undergraduate, Department of Biochemistry
> University of Lagos

### Status — UNDELIVERABLE, closed 2026-12-26

- [x] Attempted 2026-12-24 from the author's University of Lagos address
- [x] **Did not reach the recipient.** The address used did not resolve.
- [ ] ~~Reply received~~ — not possible
- [ ] ~~Data obtained~~ — not possible

**Why this failed, and why it is worth recording.** The corresponding
author's email is not printed anywhere in the published record. Checked:
the University of Helsinki institutional reprint, the SciEP article page
at pubs.sciepub.com/jfnr/11/2/1/, and the publisher's own PDF, where the
line "*Corresponding author:" appears with nothing after it. The address
tried followed the standard institutional convention and did not reach
them.

No further contact will be attempted. L1 and L2 are therefore closed as
**unobtainable**, not as "no response" — the distinction matters, because
the authors were never given the chance to respond.

That an open-access CC BY paper carries no reachable contact for its
corresponding author is a small finding in itself. Reproducibility
depends on being able to ask.

---

## 2026-12-24 (second message) — detection-limit finding and reconciliation

**Addressed to:** the same corresponding author, same thread.
**Why a second message the same day:** it carries new substantive
findings about the paper's own method, not a chase for the first
request. Sent from the same address to keep the thread intact.

### Text

> Subject: Re: Query on Table 1 — bread bromate study (J Food Nutr Res 11(2):109–114)
>
> Dear Professor Pohjanvirta,
>
> Apologies for writing twice in one day. Two results came out of the
> analysis that bear on your paper directly, and I thought you would
> rather see them now than in a month.
>
> **1. Your detection limit, set against measured intake.**
>
> I derived Nigerian bread consumption from GHS-Panel Wave 5 (n = 4,715
> households): 30.4 g/person/day among consumers, 24.6 g median, 69.6 g
> at the 95th percentile. Using the WHO bromate potency of 0.19 per
> mg/kg bw/day, a loaf sitting exactly at your 0.77 µg/g detection limit
> — and therefore recorded as a non-detect — gives the median bread
> consumer **6.0× the 1×10⁻⁵ excess-risk benchmark**, and the lightest
> 5% of consumers 2.0×. Clearing a loaf at 1×10⁻⁵ would require an LOD
> near 0.128 µg/g for a median consumer, or 0.045 µg/g for a heavy one.
>
> I don't offer this as a criticism of the method. Your paper is
> explicit that the KI and PTZ approaches are meant as affordable,
> field-deployable alternatives where chromatography is unavailable, and
> that case stands. The narrower point is that for screening at this
> limit, a non-detect cannot be read as a clearance. I have since found
> the reasoning formalised in Belgian FASFC Opinion 15-2019, so the
> framework is not mine — only its application to this assay.
>
> **2. Reconciling your data with Olusola et al. (2024).**
>
> That Ado-Ekiti study (J Trace Elem Miner 8:100158) reports 0.01–0.06
> mg/kg across 7 loaves and 14–86 excess cancers per million. My
> estimate from your Table 1 is roughly 4,800 per million. The gap
> resolves arithmetically: a 1,193× difference in mean concentration,
> offset by their risk-per-mg/kg being 14.9× higher than mine
> (consistent with EPA IRIS OSF 0.7 and an assumed intake near 125
> g/day). 1,193 ÷ 14.9 ≈ 80, and 4,800 ÷ 80 ≈ 60 per million, inside
> their reported range.
>
> What struck me is that Ado-Ekiti's highest loaf sits about 18× below
> the lowest value in any of the six other Nigerian studies you cite.
> Your Benin City data sits inside that range and extends above it;
> theirs sits two orders of magnitude beneath all of it.
>
> None of this would have been possible from a summary table, so thank
> you for publishing the full loaf-by-loaf results. Everything above,
> including a register of its own limitations, is at
> github.com/Ayoleyi-dev/bromate-acrylamide-exposure-study — I would
> welcome being told where it is wrong.
>
> With thanks,
> Ayoleyi Gbenga-Ayodeji Marvelous
> Undergraduate, Department of Biochemistry
> University of Lagos

### Status — NOT SENT, abandoned 2026-12-26

Never sent. The first message to the same address was undeliverable, so
this one had nowhere to go. Kept in the log because the findings it
describes are real and because the attempt is part of the record.

Closed 2026-12-26: no reachable address, so no follow-up schedule
applies. L1 and L2 proceed on the published table alone. Both were
written from the start so the project stands without the authors'
answer, which is why losing it costs the analysis nothing.
