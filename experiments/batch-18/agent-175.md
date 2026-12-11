# Agent 175 — Two-level map: baby = grey digit steps, giant = chunk steps

Status: NOT SOLVED. Candidates checked: 0 (CI pending). Hits: 0.
Script: `tools/ci/check_175_shanks.py` (written, not run locally —
workspace law: CI is the judge). Sources read: `README.md`,
`PUZZLE.md`, `HINTS.md`, `agents/ROSTER2.md` (batch 18),
`data/grid.txt`, `tools/ci/harness.py`,
`experiments/batch-13/agent-130.md`, plus the canonical pipelines
of seats 101/127/128 for comparability. Programme state per
coordinator context: 170/200 seats, hits 0; grey digits
`10219675314392290314`, chunks `10,21,96,75,31,43,92,29,03,14`.

## 1. What the two-level reading is — and is not

Roster line: "Baby-step = small grey steps, giant-step = chunk
steps: two-level map semantics". The author hooks are real but
thin: Shanks / baby-step giant-step is "very important here"
(2025-01-13), and the 2026-12-11 sentence says the grey numbers
are a map telling "which characters to take, and in what order",
not shift instructions. Formalised honestly, the map is a
**two-level address** into the 525-pair grid:

```
flat index = block * block_size + within
giant level: chunk v = 10a+b (10 values, real range 03..96)
baby level:  single grey digit d (20 values, 0..9)
```

Three demotions are part of the formalisation, not afterthoughts:

1. **It is not BSGS.** There is no group equation, no collision
   condition, and no derived interval. `block*size + within` is a
   mixed-radix addressing convention. A null here says nothing
   about real BSGS (seats 173/174/177/180 own that question); a
   hit would credit this addressing rule, not Shanks' algorithm.
2. **The levels are not independent information.** The chunk
   `v = 10a+b` is built from the same two digits that supply the
   baby level. Two-level addressing reuses 20 digits in two radix
   roles; it adds a convention, zero bits. Any variant that
   needed a third, independent parameter would be invention.
3. **Length is the one clean closure.** Every variant below makes
   exactly 2 picks per chunk = 20 picks, so letter/digit extracts
   are 20 chars (the mask-middle length, agent 130 §4) and pair
   extracts 40, with no tiling or truncation of picks. `0`,
   repeated digits, and the missing `8` are ordinary: `0` is a
   valid block/within value or a digit to seek, never a rescue.

## 2. Pre-registered variants (fixed before CI, cap 20,000)

Block geometries — partitions of the flat 525-pair pool; the last
5 pairs are unreachable under cycle/tens, declared, not repaired:

| Geometry | Block size | Blocks | Covers | Rationale |
|---|---:|---:|---:|---|
| row | 25 | 21 | 525 | the grid rows; chunk selects a row |
| cycle | 26 | 20 | 520 | 26-letter cycle blocks |
| tens | 10 | 52 | 520 | decimal place value; baby digit exactly fills a block |

Directions (both run; "swapped" is a declared axis, not a rescue):

- **GF (giant-first):** chunk selects the block/row, each of its
  two digits then selects within that block — 2 baby picks per
  giant step.
- **SW (swapped):** each digit selects a block, the chunk then
  selects within each of those blocks — 2 giant picks, one per
  digit-selected block.

Families (variant 0/1 defined per family; no other variants):

| Family | Semantics | Variant axis |
|---|---|---|
| HA hierarchical absolute | Stateless, reset every chunk. GF: block `v mod nblocks`, offsets `a`, `b` within. SW: blocks `a`, `b` (mod nblocks), offset `v mod size` in both. | offsets `+0` / `+1` (mod size) |
| HC hierarchical cursor | Stateful `(block_cursor, within_cursor)` from `(0,0)`; inter-level carry is **discarded** (each coordinate wraps in its own modulus). GF: per chunk advance block by `v`, then within by `a`, pick, by `b`, pick. SW: per chunk advance within by `v`, then block by `a`, pick, by `b`, pick. | every advance `+0` / `+1` extra |
| HS hierarchical scan | GF: block `v mod nblocks`; per digit `d`, scan forward **inside that block only** (wrapping within it) for the first pair whose digit equals `d`; strict-all gate — any pick with no in-block match gate-fails the whole extract, counted, never repaired by leaving the block. SW: digit selects block, chunk is the within-block skip count, offset `v mod size`. | GF scan start offset `0` / `d mod size`; SW skip `+0` / `+1` |

Shaping/encoding per extract, canonical ROSTER2 batches 11–12
semantics for comparability: take letter/digit/pair; transform
T1 identity, T2 lowercase, T3 lowercase + `0->o`, T4 `O->0` then
swapcase; mirror M0/M1; encoding **E1** `sha256(extract)`,
**E2** `sha256(mask-frame)` (extract tiled/truncated to 6 +
`9vw04` + extract tiled/truncated to 20 + `9vw04` = 36 chars),
**E3** `sha256(sha256(extract))`. Literal-WIF lane is gated on
51/52 chars; extracts are 20/40, so it gate-fails on every shaped
string and those counts are printed, not oracle-checked.

Controls, identical pipeline, counts separate, never merged:
`control_M`, `control_G`, `control_N` (that letter's 20 digits,
chunked the same way) and `control_shuffled`
(`random.Random(20261211)` shuffle of the grey digits, then
chunked — deliberately breaking the original chunk pairing).
Anchors play no role in any family, so controls differ only in
digit sequence.

### Accounting (asserted in-script before any check)

- Gross cells per source: 3 families × 3 geometries × 2 directions
  × 2 variants × 3 takes = **108 extracts**.
- Excluded spent: **6** (§3). HS-GF strict gate failures only
  reduce the rest. Valid extracts ≤ **102** per source.
- Offers ≤ 102 × 4 transforms × 2 mirrors × 3 encodings =
  **2,448 per source; 12,240 over 5 sources**, under the hard
  cap of **20,000** oracle checks (real+controls),
  harness-enforced.
- **Truncated must be 0.** Any truncated counter is a bug: stop
  and report, never raise the cap. Duplicates (identical scalars
  from different cells) are deduped by the harness and reported;
  they are not signal.

## 3. Overlap declaration: what is already spent

Excluded from offers, counted as `excluded_spent` (3 take cells
per source each):

- **HA-SW-tens-variant0** and **HS-SW-tens-variant0** are exactly
  **chunk-absolute**: block `a`, offset `v mod 10 = b`, flat index
  `10a + b = v`. Seat 128 already oracle-checked `abs_v` under
  all takes/transforms/mirrors/E1–E3. Re-running them under a
  two-level name would be double-counted coverage.

Distinct as constructions from spent work (individual picks may
still coincide by chance; novelty is per construction):

- **Chunk-absolute / coordinate / anchor-offset (seat 128):**
  single-level — index from `v`, `(a,b)` as coordinates, or
  anchor ± `v`. Here no index is `v` (except the excluded cells)
  and no anchor is used; the block is chosen by value, then the
  within position by the other level.
- **Flat cursor-advance (seats 101–120, the 960-combination
  cube):** one cumulative cursor over a pool, carry propagates
  through the whole index. HA resets both levels every chunk;
  HC keeps two coordinates and **discards inter-level carry** —
  propagating that carry is exactly what would collapse HC back
  into the spent flat cursor, so it is explicitly not done.
- **Per-anchor local window (seat 127):** digit indexes within
  the anchor's own row / cycle block / colour class. Here the
  block is selected by the chunk (GF) or digit (SW) value, not
  by where an anchor sits; the anchor's row is irrelevant.
- **Next-matching scan (seat 074 / batch 13, agent 130 §2):**
  HS-GF never leaves the chunk-selected block and gate-fails
  strict-all instead of continuing the scan; the block
  restriction plus gate is the new cell, and its gate census is
  part of the result.
- **Match-count / seek-order / pool-restricted scans** (agent 130
  §3 ranked-remaining): not touched here; this seat neither
  covers nor closes them.

## 4. How the CI result must be read (pre-committed)

1. **Hit is the only decisive outcome.** A real-lane candidate
   matching the target pubkey/address in CI solves by that exact
   cell (family × geometry × direction × variant × take ×
   transform × mirror × encoding), reproduced privately from the
   deterministic generation order in the script docstring; report
   counts only, bare `HIT`, never the candidate. A control-lane
   hit is a pipeline bug: stop and report.
2. **No near-signal from hash lanes.** E1/E2/E3 outputs have no
   graded metric; 0 vs 0 separates nothing (agent 170 §5.2 rule,
   applied here). The only graded pre-hash output is the HS-GF
   gate census (`gate_failed` per family), and it is descriptive
   only: in-block digit coverage is a geometry fact about blocks
   of size 10/25/26, so a real-vs-control census difference is
   **not** promoted to signal, follow-up, or revival evidence in
   this seat.
3. **All-zero closes the enumerated two-level cells**, i.e. HA/HC/
   HS × row/cycle/tens × GF/SW × variant 0/1 under T1–T4/M0–M1/
   E1–E3 — not "Shanks", not BSGS, and not two-level addressing
   under geometries, starts, or scan rules not listed in §2.
   Synthesis seats 180/191/196 should record it at exactly that
   width, with the §3 exclusions noted so the spent cells are
   not re-credited.
4. **No variant shopping after CI.** A different block size,
   start cursor, carry rule, or scan-start invented after seeing
   counts is a new seat requiring its own pre-registration, not
   a continuation of this one.

## Candidates checked

0. Script written for CI; nothing constructed, checked, or
printed locally.

## Hits

0. Puzzle remains NOT SOLVED; 170/200 per coordinator context.

## Verdict

The Shanks hint, read as map semantics rather than as an
algorithm, formalises to a two-level address: chunk as giant
step selecting a block/row, grey digit as baby step selecting
within it, and the swapped assignment. That formalisation is
testable in exactly 102 non-spent extracts per source under the
canonical E1/E2/E3 lanes with M/G/N/shuffled controls, capped at
12,240 offers against a 20,000 cap with truncated forced to 0 —
and its limits are stated up front: no group equation, no
collision condition, no new information (the chunk is made of
the baby digits), and two cells excluded as already-spent
chunk-absolute. What this seat can deliver is a clean closure
(or a hit) for hierarchical addressing as enumerated; what it
cannot deliver is evidence about real BSGS, which still needs a
derived bounded interval from seats 173/177/180.

## Next

1. Coordinator: wire `check_175_shanks.py` into batch-18 CI (one
   push per batch), publish per-family real/control counts
   including `excluded_spent`, `gate_failed`, `truncated`
   (must be 0), and hits.
2. Seat 180 (Shanks synthesis): record this seat as two-level
   addressing only; do not let a null here demote, or a census
   pattern promote, the interval/BSGS question.
