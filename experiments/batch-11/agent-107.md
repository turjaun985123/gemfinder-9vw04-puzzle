# Agent 107 — Grey-map cross-product slice: grid-pairs(525), base 1, digit

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **48 real combos** (+ literal-WIF lane, gate-failed
here) and the same 48 through each of 4 controls. Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

Recut note: an earlier draft of this seat invented non-canonical axes
(direct index, take letter/digit/pair, length extension) because
`agents/ROSTER2.md` was absent at that read. This file and
`tools/ci/check_107_cross.py` are rewritten to the exact ROSTER2
batches 11–12 canonical semantics below; the draft semantics are
superseded and must not be run or counted.

## Hypothesis

Author (2026-12-11): "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order" (HINTS.md). Round 1 closed NOT SOLVED (275,629 CI
oracle-checked, hits 0) with the grey-map extraction function still
unidentified — pool, base, granularity, order, transform, mirror
and encoding all open (agent-100). Batches 11–12 therefore enumerate
the mechanism cross-product exactly once: pool 5 × base 2 ×
granularity 2 × order 2 × transform 4 × mirror 2 × encoding 3 = 960
combinations over seats 101–120, each seat covering one
pool/base/granularity slice × all 48 remaining combos
(`agents/ROSTER2.md` pre-registration). This seat is the
grid-pairs / base 1 / digit slice. A hit in `real` with no hit in
controls identifies this slice's mechanism exactly; a clean miss
kills this slice only, not the grey-map lead.

## Method

`tools/ci/check_107_cross.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere. Canonical semantics
exactly as pre-registered in ROSTER2 batches 11–12:

- **Pool / values:** pool = 525 grid pairs (letter/digit pair
  elements of `data/grid.txt`, reading order, each element 2 chars);
  values = grey O digits `10219675314392290314` (digit granularity,
  20 values).
- **Selection:** cursor starts at pool index 0; for each value `v`,
  advance cursor by `v + base` (base = 1) modulo pool length, take
  pool element at cursor. Extract = 20 elements = 40 chars.
- **Order:** `take` = values as listed; `sort` = values stably
  sorted ascending before selection.
- **Transform** (on extracted string): T1 identity; T2 lowercase;
  T3 lowercase + `0->o`; T4 swapcase + `O->0` (applied in the order
  written in ROSTER2).
- **Mirror:** M0 extracted as-is; M1 extracted reversed.
  (Per-character transforms commute with reversal, so
  transform/mirror composition order cannot matter.)
- **Encoding:** E1 `sha256(extract)`; E2 `sha256(mask-frame)` where
  mask-frame = first 6 of extract tiled + `9vw04` + extract
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(extract))` double-hash. Plus literal-WIF lane
  whenever an extracted/transformed string is 51/52 chars
  (gate-failed counts reported, not oracle-checked; extract here is
  40 chars, so the lane gate-fails on all 16 strings per family and
  that count is printed).
- **All 48 combos:** order 2 × transform 4 × mirror 2 × encoding 3,
  asserted in-script per family.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's pair digits from the grid, reading order) and
`control_shuffled` (`random.Random(20261211).shuffle` of the grey
digit list, asserted to be a permutation). The grey sequence is
asserted against the pre-registered sequence; each source is
asserted to have 20 values. Deterministic generation order: family
`real`, `control_M`, `control_G`, `control_N`, `control_shuffled`;
within a family order take/sort × transform T1–T4 × mirror M0/M1 ×
encoding E1–E3 — a hit is reproducible privately from the printed
counters alone. Hard cap 20,000 oracle checks (real+controls).

## Evidence

- Grey-map hint and its status as the open mechanism gap: HINTS.md
  (2026-12-11), agent-100 decision pack; ROSTER2 batches 11–12
  pre-registration fixes the canonical semantics above before any
  run, so this seat invents no definitions.
- Grey digits are exactly the 20 O-pair digits in reading order
  (agent-008); M, G and N likewise have exactly 20 pairs each,
  making them length-matched controls under the identical pipeline.
- Expected CI accounting per family: 48 encoding scalars offered,
  16 literal-WIF gate failures, 0 literal offers; 240 offers total
  across 5 families, far under the 20,000 cap, so `truncated` must
  be 0. Guaranteed duplicates: `control_shuffled` is a permutation
  of grey, so its 24 sort-order combos (transform 4 × mirror 2 ×
  encoding 3) regenerate grey's sort-order scalars exactly; hence
  `checked ≤ 216`, with any further shortfall explained by the
  printed `duplicates`/`invalid` counters (e.g. transforms that
  coincide on an extract), never silent. The signal is only `hits`
  in `real` vs controls.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 48 real combos (+16 literal-WIF
gate failures), and the same through each of the 4 controls
(240 encoding offers total, ≤216 checked after guaranteed
duplicates, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the mechanism; a hit in a control family is not a
grey-map solve claim and is reported as-is; hits 0 everywhere kills
exactly this slice (grid-pairs pool, base 1, digit granularity,
canonical semantics above) and nothing broader.

## Next step

Coordinator wires `check_107_cross.py` into CI with the other
batch-11 seats (one push per batch), reports the per-family counts,
literal gate-failure counts and hits verbatim, plus the CI verdict
and cumulative tally. If hits are 0, the remaining 19 slices of
batches 11–12 carry the cross-product to exact-once coverage; do
not re-run this slice under renamed axes. No local run, no
shared-file edits, and no commit were made by this seat.
