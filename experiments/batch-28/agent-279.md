# Agent 279 — Encoding likelihood ranking (author-plausibility prior)

Status: **NOT SOLVED. Candidates checked by this seat: 0. Hits: 0.**
Design/ranking only. No candidate constructed, checked, or printed;
no local run; no author contact; no shared file edited. This file
pre-registers, before batch-28 results are read by this seat, how
seats 271–278 are to be judged by seat 280 (batch-28 synthesis).

Sources: `README.md`, `PUZZLE.md`, `HINTS.md`, `agents/ROSTER3.md`
(batch 28 = "Encoding zoo round 2", seats 271–280), batch READMEs
21–27, synthesis seats 191–200 (batch 20). Cumulative state at
tasking: 270 seats ran, hits 0.

## Hypothesis

The encoding-zoo question is not "which encoding *could* turn the
grid into a key?" — with enough free parameters, all eight families
in seats 271–278 can. The question is which encoding a lay author,
who wrote the hints actually on record, plausibly *did* use, such
that a solver holding only the post could in principle reverse it.

Working hypothesis: **author plausibility is dominated by three
gates, in order — (1) hint anchoring, (2) hand/tool feasibility for
this author, (3) endpoint compatibility — and only then by
cleverness.** An encoding with no hint pointing at it, requiring an
unstated lookup table, or producing output that cannot compose into
a WIF / 36-char frame / ≥29-char fragment (seat 197's U2 options)
starts near zero however elegant it is. Under that prior, most of
batch 28 is a closure exercise: its value is converting "nobody
tried X" into "X dead-as-enumerated at a stated cap with controls",
not a realistic solve expectation. The null still leads overall:
seat 259's judgement weights put no-fixed/flawed constructions at
~88% (K 6.4 / P 5.5 / N 88.1), batch 27 found flawed favoured
~3:1 over expert metering, and no extraction in 270 seats has ever
beaten its M/G/N/shuffled controls (191, 193, 195; batches 21–23).

## Method

Each family (271–278) scored 0–2 on six author-plausibility
criteria, frozen here so seat 280 cannot refit them to outcomes:

| Criterion | 2 | 1 | 0 |
|---|---|---|---|
| A. Hint anchor | a hint names/points at this surface | compatible, unpointed | no hint, or hint points away |
| B. Author feasibility | hand / spreadsheet / image editor, minutes | script or online tool, some skill | specialist tooling / bespoke code |
| C. Solver reversibility | rule guessable from post alone | rule guessable with a stated convention | needs an unstated table/key/parameter |
| D. Endpoint fit | output naturally WIF/frame/fragment-shaped | needs one declared repair/hash step | length/alphabet cannot compose (197 U2) |
| E. Novelty | axis not enumerated in seats 1–270 | partially enumerated, new slice statable | repeat of a closed enumeration |
| F. Control separability | matched controls exist, statistic pre-declarable | controls approximate | no statistic can separate real from control |

Weights below are **judgement priors conditional on "one of these
eight families is the operative encoding"** — they rank the zoo
against itself, they are not probabilities that the zoo contains
the answer. Unconditionally, the whole zoo sits inside the
non-null remainder (~12% by seat 259's weights, shared with the
grey-map, fragment-MITM, and algebraic lanes, which outrank it).
Ranges, not points, are the honest unit; the point value is only
for seat 280's arithmetic.

### Pre-registered judging rules for seats 271–278 (binding on 280)

1. **Declaration freeze.** Each seat is judged only on the family,
   input object, transform parameters, output type/length/alphabet,
   endpoint (direct oracle / declared hash preimage / fragment
   census), cap, and controls it declares in its own file. Anything
   widened after seeing a null is a new hypothesis for a later
   round, not a batch-28 result (seat 140's multiplicity rule).
2. **Novelty accounting.** Each seat must name its overlap with
   prior seats and exclude it. A repeat of a closed enumeration
   earns no closure credit and no posterior movement, however large
   its count.
3. **Controls mandatory.** Every real lane needs a matched control
   lane through the *identical* pipeline at matched generated count:
   M/G/N/shuffled for grey-driven lanes; shuffled digit stream,
   permuted letters/colours (counts preserved), rotated/reflected
   grid, or synthetic grids for whole-grid lanes, as specified per
   seat below. A seat with no controls can report a hit or a null,
   never a "signal".
4. **One primary metric, pre-declared.** Either (a) oracle hit —
   the only decisive outcome — or (b) one named secondary statistic
   (Base58-clean rate, checksum-valid rate, fragment census F,
   printable-ASCII rate, dictionary-hit rate, QR format-bit pass)
   with its threshold stated before results. Post-hoc statistics
   ("this output looks structured") score zero. Secondary-metric
   significance is Bonferroni-corrected across all variants tried
   in the batch, not per seat; variants tried = the denominator,
   gross counts never summed as unique (192).
5. **Counts only.** Generated / checked / duplicates / truncated /
   relation-hits reported separately. Truncated > 0 at cap ⇒
   verdict INCONCLUSIVE for the untruncated remainder, not null.
6. **Endpoint gate before oracle.** Output must pass its declared
   length/alphabet/checksum attainability gate (197 U2; batch 21–22
   placement pricing). A 20-char output is not a fragment; a
   fragment claim needs ≥29 chars. Outputs failing the gate are
   census counts, not candidates.
7. **Outcome labels (exhaustive).** HIT (oracle-verified; stop,
   report to owner in chat only, never commit/print the key) /
   SIGNAL (primary secondary metric beats *all* controls past the
   corrected threshold) / NULL-CLOSED-ENUMERATED (null at declared
   cap with controls; family dead *as enumerated only*, per 191) /
   INCONCLUSIVE (truncation, missing controls, unresolved overlap) /
   INVALID (post-hoc axis/metric change).
8. **Posterior update.** Seat 280 updates odds as
   prior-odds × likelihood-ratio, where a null's LR ≈
   (1 − declared coverage of the family's plausible parameter
   space). Full-coverage null ⇒ family weight collapses to its
   unenumerated residue; partial-coverage null ⇒ proportional
   downgrade only. A SIGNAL raises a family only to "replicate in
   round 4 with a fresh pre-registration", never directly to
   "likely" — grey's 270-seat control record is the standing
   warning against single-statistic promotion.
9. **No resurrection inside the batch.** A null seat may not be
   rescued by another seat's parameters, and 280 may not average a
   SIGNAL with nulls from the same family without the variant
   denominator.

## Evidence

### The ranking (conditional weights, judgement)

| Rank | Seat / family | A B C D E F | Weight (range) | Core reason |
|---|---|---|---|---|
| 1 | 273 Colour-as-data | 2 2 1 1 1 2 | 30% (20–40) | Only surface the author ever pointed at: grey map (2026-12-11), rainbow negation, M/G/N/O classes. But colour = f(letter) deterministically, so it carries **zero bits beyond the letter** (197); value is only if a colour *ordering/grouping* axis remains unenumerated after batches 11–14, 23, seat 245 (colour assignment post-hoc). |
| 2 | 277 Coordinate (row,col) streams | 1 2 1 1 1 2 | 22% (15–30) | "Map… which characters to take, and in what order" is coordinate-shaped; hand-feasible on a printed grid. Discounted: coordinate readings already null at seats 054, 127, 128, 227 (no modulus rescue), and 20 grey digits → 10 coordinates → too short for U2 unless coordinates address pairs/blocks. |
| 3 | 271 Base conversions of digit stream | 1 1 1 2 1 2 | 18% (10–25) | 525 digits is the largest clean numeric object; "a little math… (ai can do it)" + spreadsheet/online-converter feasibility; decimal→hex/Base58 can land scalar-shaped. Discounted: no hint names a base, segment length, or direction — parameter space is the multiplicity trap; generator provenance closed (150, batch 24) removes the "digits were born in base X" support. |
| 4 | 272 Pair→byte encodings | 1 1 0 2 1 2 | 12% (5–18) | Pair is the grid's natural unit (seat 235: pair-unit layout machine); 26×10=260 ≈ a byte is the kind of near-fit puzzle authors love, and 32 pairs → 32-byte scalar is endpoint-perfect. Discounted hard on C: the exact 260→256 mapping/offset/order is an unstated table a solver cannot guess; author would need a formula he never hinted. |
| 5 | 276 Phonetic/word encodings | 1 2 0 1 2 1 | 8% (3–12) | "Every word is a clue", spelling-on-purpose, Brian/brainwallet wordplay (182/193) give it the only word-level anchor. Discounted: grid contains no words, letter cycle is fixed-order (239 two-block, not word-shaped), and any wordlist/boundary rule is unstated. |
| 6 | 278 Keyboard (sub-family) | 1 2 1 1 2 1 | 6% (2–10) | Shift/keyboard adjacency is a lay-author-plausible way to get lowercase `v`,`w` from an uppercase grid (the BINGO question). Discounted: no keyboard hint ever; adjacency maps are many. |
| 7 | 275 QR/barcode-like matrix | 0 1 1 1 2 2 | 3% (1–6) | Visual-matrix resemblance only. 21×50 coloured alphanumeric cells are not binary modules; no finder/format structure is visible; author would need a generator whose output he then recoloured — extra unstated steps. Cheap to close structurally (format bits), which is its real value. |
| 8 | 278 Musical (sub-family) | 0 1 0 0 2 1 | 1% (<3) | No musical hint in 31 records; 26 letters vs 7 note names forces an unstated reduction; endpoint fit worst in the zoo. Seat 278 must split keyboard/musical and not let keyboard's prior subsidise musical. |
| — | 274 Stego LSB/palette/metadata | 0 0 0 1 1 1 | ~0% as key lane | Ranked last as a *key* hypothesis, first as housekeeping: seat 010 already covered metadata/LSB/palette; X recompression destroys LSB payloads and strips metadata, so a surviving payload would need the author to have planned around platform processing he shows no sign of knowing; "just your Brian" points away. Palette = colour, already rank 1. Null here closes the archived file only, not a hypothetical original. |

Weights sum to 100 across the eight seats (278 split 6+1; 274
carried at ~0 inside rounding — if 280 needs it explicit, take it
from 273's range, not by renormalising post hoc).

### Per-seat judging specification

| Seat | Required controls | Admissible primary metric | Kill / downgrade criterion | What would raise it |
|---|---|---|---|---|
| 271 Base conv. | Shuffled digit stream, same segmentations/bases | Checksum-valid or Base58-clean rate, or fragment census F, vs control | Null across declared bases×segments ⇒ dead-as-enumerated; coverage fraction stated | Control-beating clean-rate at corrected threshold |
| 272 Pair→byte | Shuffled pairs; letter-permuted pairs | Printable-ASCII rate or checksum-valid rate vs controls | Null ⇒ the declared mapping family dead; new offsets = new hypothesis | Printable-rate separation (hash endpoints cannot separate — 170 — so no hash-only claim) |
| 273 Colour | Colour permutation preserving class counts; M/G/N drivers | Same statistic as the grey lanes it extends; must first prove the axis adds information beyond f(letter) | Axis shown to be a reparameterisation of letter ⇒ INVALID as colour evidence, whatever the count | Separation from *both* permuted-colour and M/G/N controls |
| 274 Stego | Permuted-pixel / re-encoded copy of same image | Declared field/bit-plane census (counts only) | Null closes archived file only; must state X-processing caveat | A structured payload census no control reproduces (still not a key claim) |
| 275 QR/barcode | Rotated/reflected grid; permuted cells | Structural pass (finder/format/checksum bits) *before* any decode attempt; thresholds frozen | Structural fail at declared thresholds ⇒ closed without decode fishing | Structural pass controls fail |
| 276 Phonetic/word | Shuffled letters through same wordlist/rules | Dictionary-hit rate vs control, wordlist frozen in-file | Null ⇒ dead for that wordlist/boundary rule | Hit-rate separation past corrected threshold |
| 277 Coordinate | Shuffled grey digits; M/G/N digit streams | Oracle/fragment census as declared; out-of-range handling frozen, **no modulus rescue** (227) | Null ⇒ dead-as-enumerated; coverage vs 221–230 residual cells stated | Any control separation; hit decisive as always |
| 278 Musical/keyboard | Shuffled letters; reversed keyboard map | Declared statistic per sub-family, reported separately | Null per sub-family; no pooled verdict | Separation in one sub-family only raises that sub-family |

### Why the top of the ranking is still weak

Ranks 1–2 are grey-map neighbours, and grey's record is the
programme's longest null: 960-combo cross-product exactly once,
scan semantics, mask framing, mirror permutations, 9 residual
cells (batch 23: 35,239 checked, hits 0) — never control-beating
(191/193/195). Batch 25–26 simulations strain both construction
directions (K-STRAINED, P-STRAINED; null ~88%). So even the best
zoo family is best read as "least implausible closure target", and
batch 28's expected yield is eight bounded closures that shrink
round-4 space, priced accordingly. Conversely, ranks 5–8 are
exactly where a *surprise* would be most informative if a SIGNAL
appeared, because their priors are low and their controls clean —
280 must not bury a low-prior SIGNAL under the ranking; rule 8
governs.

## Candidates

**Candidates checked by this seat: 0. Hits: 0.** Design/ranking
only, per tasking. No script written, no local run, counts cited
are prior seats'/READMEs' own.

## Verdict

Encoding likelihood ranking frozen: **colour (273) > coordinate
(277) > base conversion (271) > pair→byte (272) > phonetic/word
(276) > keyboard (278a) > QR/barcode (275) > musical (278b) >
stego-as-key-lane (274, housekeeping only)**, conditional weights
30/22/18/12/8/6/3/1/~0, judgement ranges stated. Unconditionally
the zoo remains a minority lane inside a null-led programme
(270 seats, hits 0). Judging rules 1–9 and the per-seat
specification above are pre-registered for seat 280: declaration
freeze, novelty accounting, mandatory matched controls, one
pre-declared primary metric with batch-wide multiplicity
correction, counts-only reporting, endpoint gate, exhaustive
outcome labels, coverage-weighted posterior update, no in-batch
resurrection. NOT SOLVED.

## Next

1. Seats 271–278 execute under the per-seat specification; each
   declares parameters, cap, controls, and primary metric in its
   own file before CI.
2. Seat 280 applies rules 1–9 mechanically, updates the weights
   above by coverage-weighted LR, and reports closures as
   dead-as-enumerated — not family deaths.
3. Any SIGNAL goes to round 4 as a fresh pre-registered
   replication, not as a conclusion; any HIT stops the programme
   under the sealed hit protocol (seat 209), key never committed
   or printed.
4. No author contact from this seat or on its authority.
