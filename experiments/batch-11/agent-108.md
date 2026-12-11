# Agent 108 — Grey-map cross-product slice: pool=grid-pairs(525), base=1, granularity=pair

**Candidates checked in this seat: 0. Hits: 0. NOT SOLVED.**
Pending CI — nothing run locally, no commit, no shared-file edits.
Script: `tools/ci/check_108_cross.py` — harness
(`tools/ci/harness.py`) cap 20,000, counts/hits only, never a
candidate, scalar or key; on a hit it prints counters plus a bare
`HIT` and exits 2 (reproduce privately from the deterministic
generation order). Coordinator wires CI and records the printed
counts here verbatim.

Semantics are the canonical pre-registration in `agents/ROSTER2.md`
("Batches 11–12 pre-registration"), implemented exactly; this seat is
one of the 20 pool × base × granularity slices, covering the
remaining 48 combos exactly once. (Recut: an earlier draft of this
seat used non-canonical axes; it is replaced wholesale by this
version.)

## Slice

- **Pool = grid-pairs(525):** the 525 (letter, digit) pairs of
  `data/grid.txt` in reading order; each pool element is the 2-char
  pair string, so 10 picks give a 20-char extract. CI asserts grid
  shape (21×50), pair shape, and pool size 525.
- **Base = 1.**
- **Granularity = pair:** the 20 source digits are chunked into 10
  two-digit values (grey: 10, 21, 96, 75, 31, 43, 92, 29, 03, 14,
  asserted in-script against `data/grid.txt`).

## Canonical pipeline (ROSTER2, exact)

- **Selection:** cursor starts at pool index 0; for each value `v`,
  advance cursor by `v + base` (base 1) modulo pool length (525),
  take the pool element at the cursor.
- **Order (2):** take-order = values as listed; sort-order = values
  stably sorted ascending before selection.
- **Transform (4), applied to the extracted string:** T1 identity;
  T2 lowercase; T3 lowercase + `0->o`; T4 swapcase + `O->0`
  (implemented as `O` replaced by `0`, then swapcase, so the
  `O->0` clause is effective on this uppercase-letter pool —
  swapcase-first would turn `O` into `o` and the clause could
  never fire).
- **Mirror (2):** M0 extracted as-is; M1 extracted reversed.
- **Encoding (3), scalar lane on the transformed/mirrored string:**
  E1 `sha256(string)`; E2 `sha256(mask-frame)` where the frame is
  first 6 chars of the string tiled + `9vw04` + string
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(string))`.
- **Literal-WIF lane:** offered whenever a transformed/mirrored
  string is 51/52 chars. Extracts here are 20 chars, so none is
  eligible; the script prints `literal_eligible` (expected 0) and
  gate failures are never oracle-checked.

2 × 4 × 2 × 3 = **48 combos** (asserted in-script), generation order
order → transform → mirror → encoding, each axis as listed above.

## Controls and counts

Identical pipeline, counts reported separately per family and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's grid-pair digits in reading order, chunked in pairs
like the grey) and `control_shuffled` (grey digits shuffled with
`random.Random(20261211)`, then chunked in pairs; multiset
asserted).

Pre-registered counts: 48 encoding offers for the grey (`grey`
family) + 48 per control family = **240** total offers before
dedupe, far under the 20,000 cap (real + controls), so `truncated`
must print 0; any truncation or count mismatch is a script bug, not
a result. Duplicates across combos/sources are deduped and counted
by the harness.

## Duplicate avoidance

Within batches 11–12 the partition is exact (ROSTER2): no other
seat covers grid-pairs(525) × base 1 × pair granularity. The
cumulative cursor walk (advance by `v + 1` per value, modulo 525)
reaches the whole pool, unlike the absolute-index readings round 1
exhausted; this cell is the canonical cross-product slice, not a
re-run of those.

## Verdict / interpretation (pre-registered)

Prepared, unverified — CI is the judge. A hit in the `grey` family
is decisive (counts only; reproduce privately, never print the key).
A hit in a control family would indict the pipeline, not solve the
puzzle, and must be reported as such. A clean miss closes exactly
this cell — grid-pairs(525) × base 1 × pair granularity × the 48
canonical combos — and nothing else; the other 19 cells and later
batches carry their own slices. Controls exist to catch a pipeline
artifact (visible as anomalous duplicate counts), not as a
significance test: with one target key, hit/miss is the only oracle
signal.

## Next

Coordinator: add `python3 tools/ci/check_108_cross.py` to CI, record
printed counts/hits here and in the batch-11 README, and tick seat
108 in `agents/ROSTER2.md`. Candidates checked / hits remain
**0 / 0** until that run.
