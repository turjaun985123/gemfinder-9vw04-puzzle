# Agent 106 — Grey-map cross-product slice: grid-pairs(525), base 0, pair

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **48 real combos** (+ literal-WIF lane, gate-failed
here) and the same 48 through each of 4 controls. Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

Recut note: an earlier draft of this seat was written before
`agents/ROSTER2.md` landed and invented its own axis definitions
(direct indexing, tiled/token-frame transforms, utf8be encoding).
That draft was never run. This recut discards it wholesale and
implements the ROSTER2 canonical semantics exactly; no count or
definition from the draft carries over.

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
grid-pairs / base 0 / pair slice: the map read as ten two-digit
steps through the 525-pair pool, each pick a whole letter/digit
pair. A hit in `real` with no hit in controls identifies this
slice's mechanism exactly; a clean miss kills this slice only, not
the grey-map lead.

## Method

`tools/ci/check_106_cross.py`, pure stdlib,
`harness.Harness(cap=20000)`. Not run locally; CI is the judge.
Counts/hits only in output; no candidate, scalar or key is printed
or recorded anywhere. Canonical semantics exactly as
pre-registered in ROSTER2 batches 11–12:

- **Pool / values:** pool = 525 grid pairs (letter+digit elements
  of `data/grid.txt`, reading order); values = grey O digits
  `10219675314392290314` at pair granularity, chunked into the ten
  two-digit values `10,21,96,75,31,43,92,29,03,14` (asserted
  in-script against the O pairs).
- **Selection:** cursor starts at pool index 0; for each value `v`,
  advance cursor by `v + base` (base = 0) modulo pool length (525),
  take the pool element at cursor. Extract = 10 pairs = 20 chars.
  (Cumulative cursor walk — not direct indexing by `v`.)
- **Order:** `take` = values as listed; `sort` = values stably
  sorted ascending before selection.
- **Transform** (on extracted string): T1 identity; T2 lowercase;
  T3 lowercase + `0->o`; T4 swapcase + `O->0`, applied in that
  written order (swapcase first, then `O->0`).
- **Mirror:** M0 extracted as-is; M1 extracted reversed.
  (Per-character transforms commute with reversal, so
  transform/mirror composition order cannot matter.)
- **Encoding:** E1 `sha256(extract)`; E2 `sha256(mask-frame)` where
  mask-frame = first 6 of extract tiled + `9vw04` + extract
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(extract))` double-hash. Plus literal-WIF lane
  whenever an extracted/transformed string is 51/52 chars
  (gate-failed counts reported, not oracle-checked; extract here
  is 20 chars, so the lane gate-fails on all 16 strings per family
  and that count is printed per family).
- **All 48 combos:** order 2 × transform 4 × mirror 2 × encoding 3,
  asserted in-script per family (16 strings × 3 encodings).

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's pair digits from the grid, reading order) and
`control_shuffled` (`random.Random(20261211).shuffle` of the grey
digit list, asserted to be a permutation). Every control digit
sequence is **chunked into pairs** exactly like the real source
before selection. Controls are additionally **processed chunked**:
the real family runs first (all 16 strings), then controls run in
rounds of 4 strings per control, round-robin `control_M`,
`control_G`, `control_N`, `control_shuffled` (4 rounds), so any
cap truncation would fall evenly across controls. Within a family
the string order is order take/sort × transform T1–T4 × mirror
M0/M1, each string offered literal-WIF gate first, then encodings
E1–E3 — a hit is reproducible privately from the printed counters
alone. Hard cap 20,000 oracle checks (real+controls),
harness-enforced; exit 0 = exhausted, 2 = hit (bare `HIT`).

## Evidence

- Grey-map hint and its status as the open mechanism gap: HINTS.md
  (2026-12-11), agent-100 decision pack; ROSTER2 batches 11–12
  pre-registration fixes the canonical semantics above before any
  run, so this seat invents no definitions.
- Grey digits are exactly the 20 O-pair digits in reading order
  (agent-008); M, G and N likewise have exactly 20 pairs each,
  making them length-matched controls under the identical pipeline,
  chunked into 10 pair values each.
- Expected CI accounting per family: 48 encoding scalars offered,
  16 literal-WIF gate failures, 0 literal offers; 240 encoding
  offers and 80 gate failures across 5 families, far under the
  20,000 cap, so `truncated` must be 0. `duplicates` are
  guaranteed, not a signal: the extract is uppercase letters and
  digits, so T4 (swapcase, then `O->0` — no uppercase `O` survives
  swapcase) coincides with T2 (lowercase) on every string, giving
  at least 12 duplicate offers per family (2 orders × 2 mirrors ×
  3 encodings) and `checked` ≤ 36 per family, ≤ 180 total. Further
  duplicates are possible if T3 coincides (no `0` in an extract)
  or extracts collide; that is not a signal either. The signal is
  only `hits` in `real` vs controls.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 48 real combos (+16 literal-WIF
gate failures), and the same through each of the 4 controls
(240 encoding offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the mechanism; hits 0 everywhere kills exactly this
slice (grid-pairs pool, base 0, pair granularity, canonical
semantics above) and nothing broader — not other pools, bases or
granularities (sibling seats), and not scan or other selection
semantics outside the batches 11–12 cross-product.

## Next step

Coordinator wires `check_106_cross.py` into CI with the other
batch-11 seats (one push per batch), reports the per-family counts,
literal gate-failure counts and hits verbatim, plus the CI verdict
and cumulative tally. If hits are 0, the remaining 19 slices of
batches 11–12 carry the cross-product to exact-once coverage; do
not re-run this slice under renamed axes.
