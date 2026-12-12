# Agent 273 — Colour-as-data retest with controls

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0**
(pending CI; script written, not run, per workspace law).
Programme state at seat start: 270 agents, hits 0; colour =
f(letter) known; grey never beat controls (seats 062/077/196/212).
Script: `tools/ci/check_273_enc.py`, stdlib, deterministic,
counts/hits only, never prints a candidate. No author contact.

## Hypothesis

The one colour reading not yet closed: the colour stream itself,
over all 525 pairs, was hashed/packed into the key
(brainwallet-style) — as digit labels, colour names/initials,
indicator bitstreams, gaps/runs/positions, or colour-selected
extracts. Seat 077 closed the special letters' *digit* sequences
as maps into each other/the grid; seat 245 closed colour
*assignment* provenance (no rule explains {G,M} blue / {N} lavender
/ {O} grey beyond a post-hoc alphabet-mod-3 fit). Neither tested
the 525-symbol colour stream as data. This seat does, with
mandatory controls, and nothing else.

Prior against: colour is a pure function of the letter, so the
stream carries **zero bits beyond the letter stream** (conditional
entropy 0). A hit here would mean the author hashed a redundant
re-encoding of public data; a miss closes exactly the enumerated
set below, no more.

## Method

Classes: 0 default (white letter/pink digit), 1 blue {G,M},
2 lavender {N}, 3 grey {O}. Six sides, identical families and
budget, independent dedupe per side:

| Side | Colouring |
|---|---|
| real | observed |
| control_M / _G / _N | grey role swapped onto M / G / N (O takes that letter's colour; class sizes 22/2/1/1 preserved) |
| control_shuffled_assign | colour labels permuted over the 26 letters, sizes preserved (seed 273273) — still f(letter), still period-26; null for *which letters* |
| control_shuffled_stream | real 525 class symbols shuffled in place, counts preserved (seed 273274) — periodicity broken; null for *order* |

Families per side (pre-dedup generated scalars; hash lanes
sha256/sha256d/sha1/md5 unless stated):

| Family | Construction | Count |
|---|---|---:|
| F1 label stream | 4 readings (row, row-rev, col, col-rev) × 24 label perms × (4 lanes + 2-bit pack MSB/LSB × mod-N/first-32/last-32) | 960 |
| F2 special stream | 80 non-default symbols: 4 readings × [6 label assignments × (digit + initial strings × 4 lanes + base-3 int + packed BE/LE) + 3 name joins × 4 lanes] | 312 |
| F3 indicator | 4 readings × 4 classes × complement × (4 lanes + bit-pack MSB/LSB × 3 reductions); complement-of-default = special indicator | 320 |
| F4 gaps/runs | gaps: 2 readings × 5 targets (4 classes + special) × acyclic/cyclic × 4 separators × 4 lanes = 320; runs: 4 readings × 4 encodings × 4 lanes = 64 | 384 |
| F5 names full | names: 2 readings × 3 default names (white/pink/default) × 4 separators × 3 cases × 2 lanes = 144; initials: 4 readings × 3 default initials × 2 cases × 4 lanes = 96 | 240 |
| F6 char-level 5-class | default letter/digit split (white/pink), specials both chars: 2 readings × 6 assignments × (2 label swaps + initials) × 4 lanes | 144 |
| F7 extracts | colour-selected letter/digit/pair takes: 3 orders × 4 classes × 3 takes × 4 lanes = 144; 8 selector rules × 2 orders × 4 lanes = 64 | 208 |
| F8 positions | flat indices 5 targets × 3 separators × 4 lanes = 60; special coordinates 4 formats × 4 lanes = 16 | 76 |
| **Total/side** | | **2,644** |

**Pre-registered caps:** 3,000 EC checks/side, 18,000 total
(≤ 20,000). Bound 2,644 < cap, so `truncated` must print 0 on
every side; if it does not, the bound reasoning failed and no
closure claim may be made until the family counts are audited.

**Pre-registered reading, fixed before any count exists:**

- Only an oracle hit/relation-hit counts. There is no secondary
  statistic (no Base58-clean rate, no bigram score): seats
  062/196/212 already showed such scores never separate grey from
  controls, and re-scoring them here would be fishing.
- Expected: hits 0 on all six sides. Control hits are not
  "expected nulls" to be explained away — any hit scalar is the
  key (harness confirms parity against `tools/verify.py`); a
  control-side hit would solve the puzzle while refuting the
  colour story, and must first survive a checker-bug audit.
- Checked/duplicate counts differing between sides is **not
  signal**: periodicity and label-renaming manufacture duplicates
  on f(letter) sides that the shuffled-stream side lacks, by
  construction.
- All-zero with `truncated=0` closes F1–F8 as enumerated. It does
  not prove colour is meaningless: colour as a *pointer* (the
  2026-12-11 grey-map hint) and exact palette RGB values (seat
  274's slice; not in `data/grid.txt`) are outside this seat.

Overlap, declared: F7's grey-class digit extract on the real side
is seat 077's raw O sequence (cross-seat duplicates are not
deduped; within-side are). Blue-class grid-order digits, selector
rules, and F1–F6/F8 are new.

## Evidence

Hand-derived, script-asserted in CI (counts only):

- Class counts 445/40/20/20 (default/blue/lavender/grey):
  525 = 20×26 + 5, extras T,U,V,W,Y all default; each special
  letter occurs 20 times. All six sides preserve these counts.
- Colour stream is period-26 for the first 520 pairs (asserted);
  the special subsequence is exactly (grey, blue, lavender, blue)
  × 20 — O,M,N,G in cycle order — with cyclic gaps
  [2,7,7,10]×19 + [2,7,7,15] (final wrap stretched by the 5
  trailing default pairs). There is no irregularity in the colour
  stream for a data channel to hide in: every symbol is forced by
  the letter cycle.
- The only freedom the author ever had was the assignment itself:
  179,400 labelled 22/2/1/1 partitions ≈ 17.5 bits (seat 245) —
  far below key size, and seat 245 found no sourced rule for the
  observed one. Colour-as-data therefore requires a hash/pack
  bridge (F1–F8) or it requires nothing testable at all.
- Prior nulls stand: grey token bigrams/Base58 rates at or below
  M/G/N/shuffled controls (062, 196, 212); joint colour-digit maps
  closed with shuffled control (077); assignment rules post-hoc
  (245). This seat is the last enumerated colour reading, run so
  batch 28 can rank colour encodings as closed rather than
  untested.

## Candidates

0 checked locally (not run). CI will check ≤ 2,644 generated
scalars/side after within-side dedupe, ≤ 15,864 across six sides,
under the 18,000 cap. Per-side family counters
(generated/invalid/duplicates/truncated/checked/hits/
relation_hits) print from the harness; no candidate material
prints anywhere.

## Hits

**0. NOT SOLVED** (CI verdict pending coordinator).

## Verdict

Prepared, unverified. Structural verdict already earned without
CI: colour is a marker, not a channel — the stream is a periodic
re-encoding of the letter cycle with zero conditional entropy, so
any colour-as-data construction must be a deliberate hash/pack of
redundant public data. If CI prints hits 0 / truncated 0 on all
six sides, F1–F8 join seats 077/245 in closing colour encodings,
and colour's remaining live role is only as a pointer (grey map)
or palette-level stego (274). A real-side hit would be decisive
and stops everything (owner-only recovery, never committed); a
control-side hit solves but refutes the colour hypothesis.

## Next

- Coordinator: wire `check_273_enc.py` into batch-28 CI, record
  per-side checked/duplicates/truncated/hits and the CI verdict
  verbatim in the batch README.
- Seat 279 (encoding ranking): rank colour-stream encodings
  closed-by-enumeration if CI is null; do not reopen without a
  mechanism outside F1–F8 or palette RGB evidence from seat 274.
