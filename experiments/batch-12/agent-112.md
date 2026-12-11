# Agent 112 — Grey-map cross-product slice: pool=post-text-alnum, base=1, granularity=pair

**Candidates checked in this seat: 0. Hits: 0. NOT SOLVED.**
Pending CI — nothing run locally, no commit, no shared-file edits.
Script: `tools/ci/check_112_cross.py` — harness
(`tools/ci/harness.py`) cap 20,000, counts/hits only, never a
candidate, scalar or key; on a hit it prints counters plus a bare
`HIT` and exits 2 (reproduce privately from the deterministic
generation order). Coordinator wires CI and records the printed
counts here verbatim.

Semantics are the canonical pre-registration in `agents/ROSTER2.md`
("Batches 11–12 pre-registration"), implemented exactly; this seat is
one of the 20 pool × base × granularity slices, covering the
remaining 48 combos exactly once.

## Slice

- **Pool = post-text-alnum (267 chars)**, identical to check_110:
  alphanumeric chars only, in order, of the full original post text
  as blockquoted in `PUZZLE.md` — paragraph + "Address showing
  proof of funds 9vw04" + prize address; punctuation/emoji
  stripped, the 0.02 / 2,000.00 digits kept. Hardcoded in the script
  as one segment per post word/number/address (case preserved as
  posted) so the transcription is auditable against `PUZZLE.md`;
  CI asserts pool length 267, alnum-only, and the token + prize
  address tail. Pool elements are single characters.
- **Base = 1** (the only difference from seat 110's slice).
- **Granularity = pair:** the 20 source digits are chunked into 10
  two-digit values (grey: 10, 21, 96, 75, 31, 43, 92, 29, 03, 14,
  asserted in-script against `data/grid.txt`).

## Canonical pipeline (ROSTER2, exact)

- **Selection:** cursor starts at pool index 0; for each value `v`,
  advance cursor by `v + base` (base 1) modulo pool length, take
  the pool element at the cursor. 10 values → 10-char extract.
- **Order (2):** take-order = values as listed; sort-order = values
  stably sorted ascending before selection.
- **Transform (4), applied to the extracted string:** T1 identity;
  T2 lowercase; T3 lowercase + `0->o`; T4 **`O->0` first, then
  swapcase** (coordinator ruling 2026-12-11, uniform across seats;
  order matters — swapcase first would turn `o` into `O` and then
  wrongly map it to `0`).
- **Mirror (2):** M0 extracted as-is; M1 extracted reversed.
- **Encoding (3), scalar lane on the transformed/mirrored string:**
  E1 `sha256(string)`; E2 `sha256(mask-frame)` where the frame is
  first 6 chars of the string tiled + `9vw04` + string
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(string))`.
- **Literal-WIF lane:** offered whenever a transformed/mirrored
  string is 51/52 chars. Extracts here are 10 chars, so none is
  eligible; the script prints `literal_eligible` (expected 0) and
  gate failures are never oracle-checked.

2 × 4 × 2 × 3 = **48 combos** (asserted in-script), generation order
order → transform → mirror → encoding, each axis as listed above.

## Controls and counts

Identical pipeline, counts reported separately per family and never
merged into candidate totals: `control_M`, `control_G`, `control_N`
(that letter's grid-pair digits in reading order, chunked in pairs)
and `control_shuffled` (grey digits shuffled with
`random.Random(20261211)`, then chunked in pairs; multiset asserted).
All control sequences are chunked in pairs exactly like the grey.

Pre-registered counts: 48 encoding offers for the grey (`grey`
family) + 48 per control family = **240** total offers before
dedupe, far under the 20,000 cap (real + controls), so `truncated`
must print 0; any truncation or count mismatch is a script bug, not
a result. Duplicates across combos/sources are deduped and counted
by the harness.

## Duplicate avoidance

Within batches 11–12 the partition is exact (ROSTER2): no other seat
covers post-text-alnum × base 1 × pair. Seat 110 is the same pool
and granularity at base 0 (every cursor step differs by 1, so the
extracts differ); seat 111 is the same pool and base at digit
granularity (20 values, 20-char extracts). Agent 063 scored
absolute digit indexing into post text qualitatively (single
digits, readability only, no oracle check); this slice is the
canonical cross-product cell — pair-chunk values with cumulative
cursor advance reaching the whole 267-char pool, through the
order/transform/mirror/encoding axes to the oracle.

## Verdict / interpretation (pre-registered)

Prepared, unverified — CI is the judge. A hit in the `grey` family
is decisive (counts only; reproduce privately, never print the key).
A hit in a control family would indict the pipeline, not solve the
puzzle, and must be reported as such. A clean miss closes exactly
this cell — post-text-alnum × base 1 × pair granularity × the 48
canonical combos — and nothing else; the other 19 cells and later
batches carry their own slices. Controls exist to catch a pipeline
artifact (visible as anomalous duplicate counts), not as a
significance test: with one target key, hit/miss is the only oracle
signal.

## Next

Coordinator: add `python3 tools/ci/check_112_cross.py` to CI, record
printed counts/hits here and in the batch-12 README, and tick seat
112 in `agents/ROSTER2.md`. Candidates checked / hits remain
**0 / 0** until that run.
