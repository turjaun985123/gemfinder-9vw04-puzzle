# Agent 126 — Bucket/order semantics over special pairs (stable sort, first-appearance, descending, contents variants)

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **1,432 encoding offers** (476 real + 238 per M/G/N
control + 242 shuffled control) plus a gated literal-WIF lane, hard
cap 20,000. Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Author (2026-12-11): "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order" (HINTS.md). ROSTER2 batch 13, seat 126 is the bucket/order
reading of that sentence: the grey digits name an *order of digit
buckets*, and the characters taken are the grid's special (coloured
M/G/N/O) pairs sorted into those buckets. Agent 066 ranked this
family #7 — tedious by hand (ten scans) but no arithmetic, with `0`
an ordinary first bucket and the missing `8` merely an empty/last
one — and flagged its weakness: why would the grey digits set the
bucket order at all? That is exactly what the controls below test: a
`real`-only hit means the grey first-appearance order is load-bearing;
a clean miss kills this bucket matrix only, not the grey-map lead.

## Coverage audit (why these lanes are new)

- **Agent 053** (stable sort by grey digit): sorted *20-element sets*
  (colour-class digits, coloured first/last 20, row starts/ends,
  first/last 20 of streams, cycle/alphabet windows) asc/desc,
  take/place, pair-units for a few sets — computed outputs only,
  **0 oracle checks**. It never bucketed the full 80 special pairs,
  never used first-appearance order, and its descending was over a
  20-set keyed by the grey digits, not over digit buckets.
- **Agent 066** spec D (bucket reading): pool all pairs / coloured
  only, bucket order 0–9 ascending and grey first-appearance
  (1,0,2,9,6,7,5,3,4), letters only, first 52. Specified, not run.
- **Agent 074** ran 066 A–D in CI: family D is that bucket spec —
  pools all-525/coloured-80, orders ascending + source
  first-appearance (unseen appended ascending), **letters only,
  lengths 20/36/40/51/52, sha256 lane** (+ literal-WIF gate),
  sources O/M/G/N. So ascending/first-appearance letters prefixes
  under sha256 are already dead; this seat excludes exactly those
  offers in code (counted as `e1_excluded_074`, 20 total) instead of
  re-checking them under a new label.
- **Agent 075** preimage family used 053's sort outputs as mask
  middles with an enumerated head-6 list — not bucket streams, and
  not the canonical E2 frame below.
- **Batches 11–12** `sort` order sorted the grey *values* before a
  cursor walk over a pool — a selection mechanism, not bucketing;
  no structural overlap with these extracts.

New here: descending bucket order (9→0 stable, and reverse
first-appearance), reversed-within-bucket and round-robin bucket
traversals, digit and pair (letter+digit / digit+letter) bucket
contents, full-length 80/160-char bucket streams, the shuffled-grey
control, and encodings E2/E3 on every stream (E1 wherever 074 did
not already cover the string).

## Method

`tools/ci/check_126_scan.py`, pure stdlib, `harness.Harness(cap=20000)`,
exit via `harness.run(...)`. Not run locally; CI is the judge.
Counts/hits only in output; no candidate, scalar or key is printed
or recorded anywhere. Semantics fixed in the script docstring
before any run:

- **Pool/buckets:** the 80 special pairs (M/G/N/O, 20 each, asserted)
  from `data/grid.txt` in reading order, bucketed by digit 0–9,
  reading order inside a bucket.
- **Order:** O1 ascending 0–9 (stable sort by digit); O2 descending
  9–0 with ties still in reading order (desc-stable — agent 053's
  point that this differs from reversing O1); O3 source
  first-appearance order, unseen digits appended ascending (074
  convention; grey asserted as 1,0,2,9,6,7,5,3,4,8); O4 reverse of
  O3, unseen digit first.
- **Traversal:** V1 bucket-major; V2 bucket-major with each bucket
  reversed (O2+V2 is the whole-stream reverse of O1+V1 for
  letter/digit contents, O4+V2 likewise for O3+V1, so there is no
  separate mirror axis); V3 round-robin across buckets (i-th pair of
  each bucket, exhausted buckets skipped — buckets read as columns).
  Every traversal is asserted to be a permutation of the 80 pairs.
- **Contents:** C1 letters (80 chars), C2 digits (80), C3 pairs
  letter+digit (160), C4 pairs digit+letter (160). C2+V2 is
  provably identical to C2+V1 (a digit bucket is one repeated
  digit), so those 12 streams are skipped and counted, not offered
  as harness duplicates.
- **Lengths:** prefixes 20 / 36 / 51 / 52 / full — mask middle,
  mask length, WIF lengths, and the natural full bucket stream
  (074 capped at 52). Lengths of one stream are nested prefixes,
  not independent mechanisms; multiplicity accounting must treat
  them as one.
- **Encoding:** E1 `sha256(extract)`; E2 `sha256(mask-frame)` where
  mask-frame = first 6 of extract tiled + `9vw04` + extract
  tiled/truncated to 20 + `9vw04` = 36 chars; E3
  `sha256(sha256(extract))` (ROSTER2 batches 11–12 definitions).
  E2 depends only on the first 20 chars, so it is offered once per
  stream, not once per length. E1/E3 per length, minus the
  074-overlap exclusion. Literal-WIF lane on 51/52-char prefixes,
  gate-failed counts reported, not oracle-checked. No transform
  (T2–T4), mirror, or decimal-scalar lane in this seat.
- **Controls:** `real` (grey O), `control_M`, `control_G`,
  `control_N`, `control_shuffled` (`random.Random(20261211).shuffle`
  of the grey digits, asserted a permutation) — identical pipeline
  wherever the source defines the order (O3/O4). O1/O2 are
  source-independent and run under `real` only; under controls they
  would regenerate identical strings (074's family-D duplicates).
  Control counts reported separately, never merged.

Deterministic generation order: family `real`, `control_M`,
`control_G`, `control_N`, `control_shuffled`; within a family order
O1–O4 (controls O3–O4) × traversal V1–V3 × contents C1–C4 (skipping
C2+V2); within a stream lengths 20/36/51/52/full, each literal-WIF
gate (51/52 only) then E1 (unless excluded) then E3, then E2 once —
a hit is reproducible privately from the printed counters alone.

## Evidence

- Grey-map hint and the open extraction gap: HINTS.md (2026-12-11),
  agent-100; bucket family specified by agent 066 (#7/D), partially
  run by agent 074 (family D), sort-key form analysed by agent 053.
  This seat invents no definitions beyond the order/traversal/
  contents axes above, each stated before the run.
- Expected CI accounting (asserted in-script): streams run real 44,
  each control 22 (132 total; C2+V2 skipped real 4, controls 2
  each); encoding offers real 476, M/G/N controls 238 each,
  shuffled 242 — **1,432 total**, far under the 20,000 cap, so
  `truncated` must be 0. E1 exclusions for 074 overlap: real 8,
  M/G/N 4 each, shuffled 0 (20 total). Literal-WIF gate attempts:
  real 88, controls 44 each (264 total; gate failures expected to
  be all of them — a gate pass is itself a signal before the
  oracle result). Duplicates beyond the excluded identities can
  arise only if two sources share a first-appearance order; the
  harness counts them and they are not a signal.
- Structural limits, stated in advance: bucketing preserves the
  multiset, so no contents variant can create lowercase `v`/`w` or
  remove `0`/`O` from pair/digit streams — these are core/passphrase
  stages finished by E1–E3, not literal WIFs (the gated lane is a
  completeness check). Letters contents are drawn from {M,G,N,O}
  only. The grey digits' only role is O3/O4 bucket order; if that
  role is real, `real` must beat M/G/N/shuffled, per agent 060 §7.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 1,432 encoding offers (476 real,
956 across the four controls) + 264 literal-WIF gate attempts,
cap 20,000.

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the mechanism (bucket order/traversal/contents/length/
encoding read off the generation order); a hit in a control, or
equal performance everywhere, is generic and not a lead. Hits 0
everywhere kills exactly this matrix — special-pair buckets under
O1–O4 × V1–V3 × C1–C4 × lengths 20/36/51/52/full × E1–E3, minus
074's already-dead sha256 letters prefixes — and nothing broader:
not all-pairs bucketing under the new orders/contents, not
transform/mirror variants, not bucket quotas (first-k-per-bucket
truncations beyond the round-robin read).

## Next step

Coordinator wires `check_126_scan.py` into CI with the other
batch-13 seats (one push per batch), reports the per-family counts,
`e1_excluded_074`, literal gate-failure counts and hits verbatim,
plus the CI verdict and cumulative tally. If hits are 0, do not
re-run this matrix under renamed axes; the remaining bucket
variants (all-pairs pool, transforms) need a sourced reason first.
