# Agent 374 — Counts reconciliation, seats 1–370: gross vs unique

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Counts/arithmetic
only on published batch README figures (batches 01–37) plus the
synthesis ledgers of seats 097, 192 and 292. No enumeration, no
oracle query, no candidate/fragment/scalar string reproduced, no
author contact, no shared file edited, no commit from this seat.
Companion script `tools/ci/check_374_counts.py` (pure stdlib,
counts only) parses the 37 batch READMEs and asserts the
reconciliation below; not run locally (CI-only law), so every
figure here is **CI-pending/unverified** until the coordinator
wires the script in and CI is green on the exact commit.

## Verdict in one paragraph

The published per-batch gross oracle-lane counts **do sum exactly**
to the stated cumulative: batches 01–30 = **660,133** (the
batch-30 ledger figure, seat 292), batches 31–37 = **0**, so
seats 1–370 gross = **660,133 oracle-lane checks performed, hits
0**. That is workload, not coverage. **No unique-candidate total
exists**: cross-seat and cross-batch overlap is declared in
places and quantified almost nowhere, only ~51% of the gross is
known-split real, ~14% is known control, and ~35% is unsplit
(real/control share unknown from the record). Anyone quoting
660,133 as unique candidates checked, or as real coverage,
overstates the record. Discrepancies D1–D7 below are listed, not
smoothed.

## 1. Per-batch gross, parsed from each batch README

Gross = oracle-lane checks as that batch's README defined them
(lane definition itself shifts — D5). Real/control = known-split
figures as published; unsplit = no split in the README.

| Batch | Gross | Real | Control | Unsplit | Running gross |
|---|---:|---:|---:|---:|---:|
| 01–07 (each) | 0 | 0 | 0 | 0 | 0 |
| 08 | 259,274 | 259,274* | 0 | 0 | 259,274 |
| 09 | 0 | 0 | 0 | 0 | 259,274 |
| 10 | 16,355 (=3,984+12,371) | 16,355 | 0 | 0 | 275,629 |
| 11 | 1,542 | 334 | 1,208 | 0 | 277,171 |
| 12 | 1,260 | 270 | 990 | 0 | 278,431 |
| 13 | 29,499 | 6,035 | 23,464 | 0 | 307,930 |
| 14 | 46,152 | 9,304 | 36,848 | 0 | 354,082 |
| 15 | 0 (sims only) | 0 | 0 | 0 | 354,082 |
| 16 | 37,565 | ~20,429 | ~17,136 | 0 | 391,647 |
| 17 | 53,247 | 0 | 0 | 53,247 | 444,894 |
| 18 | 6,855 (=824+6,031) | 6,855 | 0 | 0 | 451,749 |
| 19 | 31,437 | 7,488 | 3,744 | 20,205 | 483,186 |
| 20 | 0 (census only) | 0 | 0 | 0 | 483,186 |
| 21 | 0 (synthetic only) | 0 | 0 | 0 | 483,186 |
| 22 | 0 (census only) | 0 | 0 | 0 | 483,186 |
| 23 | 35,239 | 0 | 0 | 35,239 | 518,425 |
| 24 | 19,022 | 11,482 | 7,540 | 0 | 537,447 |
| 25 | 0 (sims only) | 0 | 0 | 0 | 537,447 |
| 26 | 324 | 0 | 0 | 324 | 537,771 |
| 27 | 0 | 0 | 0 | 0 | 537,771 |
| 28 | 83,432 | 0 | 0 | 83,432 | 621,203 |
| 29 | 38,930† | 0 | 0 | 38,930 | **660,133** |
| 30 | 0 | 0 | 0 | 0 | 660,133 |
| 31–37 (each) | 0 | 0 | 0 | 0 | 660,133 |

\* Round-1 headline counted as real, seat-074 caveat D2.
† Seat breakdown 13,521+11,263+13,721+425; headline differs, D1.

Round subtotals reconcile with the three ledgers exactly:
Round 1 (01–10) 275,629 (seat 097) + Round 2 (11–20) 207,557
(seat 192) + batches 21–29 176,947 (seat 292) = 660,133;
batches 30–37 add 0. Split totals: **known-split real 337,826
(~51%), known-split control 90,930 (~14%), unsplit 231,377
(~35%)**; 337,826+90,930+231,377 = 660,133. Seat 292's
known-real cumulative 337,826 is reproduced exactly. Batch 16's
split is approximate in its README (~), so both known-split
totals inherit that approximation even though they sum exactly
(D4). Batches 17, 23, 26, 28, 29 and part of 19 (20,205) never
split real from control; batch 28 provably contains M/G/N
controls (seat 272), so the true real share of the unsplit
231,377 is unknown and certainly below 100%.

## 2. Lanes correctly excluded from the gross

These were performed and reported, and must never be added to
660,133 (the script parses and prints them separately):

- Batch 08 shuffled control 5,320 and HASH160 relations 14,869.
- Batch 18 relations 34,783 (15,283+19,500); batch 29 point
  checks 808 (inside/outside its headline unstated, D1).
- Synthetic proofs: batch 19 seat 190: 141; batch 21: 70,231;
  batch 29: 31,164; batch 32: 35,009. Synthetic checks test the
  machinery on planted material; zero real candidates.
- Simulations: batch 15 (0 oracle by design), batch 24
  (~99k streams + 457,376 stream-prefix trials + 20,000 seed
  prefixes), batch 25 (~140k) — approximate, mixed units,
  incommensurable with oracle counts.
- Structural signals: batch 28 seat 275: 6,300, correctly
  outside its 83,432.
- Census distinct counts: batch 20/22 F=169 real (controls
  202/254/267/228) and batch 37 measured F_unique tiers
  (R1 336/338/346/348 by length, R1b novel 311, R3 479,
  R4 490 with 143 qualifiers) — these are the rare true
  distinct-object counts, but of fragments, not oracle-checked
  candidates; batches 31–37 oracle gross stays 0 despite them.

## 3. Dedupe artefacts, named

Within-script dedupe (harness seen-set, seat 094) means most
per-seat "checked" figures are already post-dedupe *inside that
script only*. Quantified removals named in the READMEs:

| Artefact | Generated → checked | Removed |
|---|---|---:|
| Seat 071 brainwallet | 1,343 → 852 unique | 491 |
| Seat 073 trivial | 2,270 → 2,095 unique | 175 |
| Seat 078 positions | 16,524 → 11,848 unique | 4,676 |
| Seat 092 gen1 | 4,021 → 3,984 | 37 |
| Seat 093 gen2 | 15,656 → 12,371 unique | 3,027 duplicates + 258 excluded_071 (cross-seat vs 071, mechanically excluded) |
| Batch 23 (9 scripts) | 71,777 → 35,239 checked | 36,538 duplicates (50.9% of generated) |

Named total removed before checking: 44,944 duplicates plus
258 cross-seat exclusions. Batch 23's 50.9% duplicate rate is
the standing warning: gross generated can be ~2× checked even
before cross-batch overlap, so checked-only batches may hide
similar internal duplication in their *generated* space — and
nothing in the record bounds how often the same scalar was
checked by two different seats/batches.

Cross-seat dedupe/overlap artefacts, declared but mostly
unquantified: seat 131 seeds its seen-set with seat 092 frame
scalars; batch 14 canonical-frame hashes repeat batches 11–13
on some middles; seat 153 declares 900 overlap offers against
seat 151 (inside batch 16's 37,565 or not: unstated, seat 192);
seat 155 overlaps seat 134; seat 157 overlaps seat 074 family A;
seats 224/225 declare overlap exclusions vs seats 153/092 with
no excluded count; batches 11–12 partition the 960-combo
cross-product exactly once (combination-level dedupe; scalar
collisions across combos still possible). Census-side dedupe is
the honourable exception: seat 196/219 distinct-object union
(F=169, duplicate excess 161 in real F, denominator not in the
batch-22 README) and batch 37 seats 362–366 F_unique unions
with overlap matrices — fragment objects, not oracle scalars.

Consequence, plainly: unique oracle-checked scalars ≤ 660,133,
and the only large conditional floor in the record is seat
079's 229,225 (29,225 unique named-family scalars + the
[1,200000] range, disjoint as printed). Between that floor and
the gross ceiling, the unique total is **unknown**, and no
arithmetic on README counts can recover it. A unique claim
requires a counts-only hash-set union across seats run in CI
(seat 292 quoting rule 4) — never done for the oracle lane.

## 4. Discrepancies, listed not smoothed

- **D1 — Batch 29 headline does not reconcile.** Seat breakdown
  sums to 38,930; README headline says ~39,930+808 point: an
  exact 1,000 gap, and whether the 808 point checks are inside
  the headline is unstated (38,930+808=39,738 ≠ 39,930). The
  660,133 cumulative uses 38,930 (seat 292, batch-30 README
  "batch29 sum corrected 38930"); the batch-29 README itself
  was never corrected. Coordinator should fix it from CI logs.
- **D2 — Seat 074 checked > generated.** Batch-08 README:
  generated 460, checked 486 (delta 26), family includes M/G/N
  controls. Seat 097 calls 486 "oracle-checked (unique)"; seat
  140/192 describe the same 486 as including controls. Up to
  ~half of that line may be controls inside the Round-1
  "real" headline. Immaterial to hits, material to quoting
  275,629 (or 337,826 known-real) as pure real coverage.
- **D3 — Batch 26 offers vs checked.** Seat 253 slice ≤328
  offers; batch oracle-checked 324: a ≤4 gap (dedupe? gate?)
  unexplained in the README — exactly the generated-vs-checked
  distinction batch 23 reports and batch 26 does not.
- **D4 — Batch 16 split is approximate.** Real ~20,429 /
  controls ~17,136 sum exactly to 37,565, but both carry "~";
  the programme known-split totals (337,826 / 90,930) inherit
  that approximation and should be quoted with it.
- **D5 — Lane definition shifts across rounds.** Round 1
  excludes its 5,320 shuffled controls from the headline;
  Round 2 and batch 24 include controls inside gross. So
  660,133 mixes "real-only" (Round 1, modulo D2) with
  "real+control" (later split batches) and "unsplit" batches.
  It is a workload sum under three definitions, not one
  quantity. Split discipline also regressed: batches 23/26/28/29
  give no split at all (seat 292 §3.7).
- **D6 — Truncation refrain is lane-false.** Batch 22 seat 211
  expansion census was capped (census lane, no candidate eaten);
  batches 24 and 26 oracle-check without a truncated line
  ("not stated", not 0); seat 274 pixel leg PIL_MISSING /
  checked 0 and seat 159 mirror diff NOT_RUN sit inside GREEN
  batches. Any "truncated 0 throughout" claim must be
  lane-qualified and name the NOT_RUN legs.
- **D7 — Overlap unquantified (the unique-total blocker).**
  Every cross-seat overlap in §3 except seat 093's 258 and the
  census unions is qualitative. Gross therefore cannot be
  converted to unique coverage by subtraction; the correction
  term is simply absent from the record.

No other README count failed arithmetic: batches 08, 10, 16,
18, 19, 21 (synthetic sum), 23, 24, 28 (seat sum), 29 (seat
sum), 32 (synthetic sum) and all three round subtotals
reconcile exactly as printed, and batches 31–37 each publish an
explicit zero-candidates line (batch 32's 35,009 synthetic and
batch 37's census F_unique figures are other lanes, §2).

## 5. Quoting rules (carry forward, extending seat 292)

1. Quote: "660,133 gross oracle-lane checks performed, seats
   1–370 (337,826 known-split real incl. batch-16 approximate
   split and the seat-074 caveat, 90,930 known-split control,
   231,377 unsplit), hits 0, NOT SOLVED." Never a unique total.
2. Never add synthetic, sim, relation/point, structural or
   census counts to the oracle gross.
3. Batches 31–37 added 0 oracle checks; their synthetic/census
   work does not move the cumulative.
4. Future batch READMEs: per seat generated / duplicates /
   checked / real / control / truncated (batch-23 format is the
   template). Correct batch 29's headline (D1) in its README.

## Candidates checked (this seat)

0. Arithmetic and parsing design on published README counts
only; script written for CI, not run locally; no enumeration,
no oracle query, no author contact.

## Hits

0 (programme seats 1–370: 660,133 gross oracle-lane checks
incl. controls and unsplit, hits 0, NOT SOLVED).

## Verdict

Gross reconciles exactly — 275,629 + 207,557 + 176,947 +
0 (batches 30–37) = 660,133 — and unique does not exist as a
number: ~51% known-split real (approximate in part, seat-074
contaminated in part), ~14% known control, ~35% unsplit, and
cross-seat overlap declared but unquantified everywhere except
seat 093's 258 exclusions and the fragment-census unions.
44,944 named within-script duplicates were removed before
checking; how many checked scalars repeat across seats is
absent from the record. Seven discrepancies (D1–D7) stand
open, of which D1 (batch-29 headline, 1,000) is a one-line
README correction and D7 is the permanent blocker on any
unique-coverage claim until a CI hash-set union is run.
