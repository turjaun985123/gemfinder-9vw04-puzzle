# Agent 222 — Seek-order variants: sorted / reversed grey digits in next-matching + match-count

Status: NOT SOLVED. Candidates checked: 0 (CI pending; no local run).
Hits: 0. Script: `tools/ci/check_222_grey.py`, cap 20,000, counts only.

## Cell

Agent-195 §1A item 2, never run: grey digits **sorted ascending /
descending or reversed as the order of digits sought**, under the
next-matching and match-count predicates. "Which characters, **in
what order**" makes order a first-class unknown; this seat tests
whether the map is a *set to find* (sorted) or a *sequence read
back-to-front* (reversed), rather than a sequence in reading order.

Overlap audit — what this does not re-offer:

- Reading-order seek under both predicates is dead (074/121/123
  next-matching, 157 match-count) and is excluded; the script
  asserts all three real seek orders differ from reading order and
  from each other.
- Sorted source order was run for cursor-advance (batches 11–12)
  and bucket (126) — different semantics, not the match predicate.
- Reversed *seek* is not a backward scan and not a mirrored pool
  (121/122/151–157 axes); scan direction and pool order are held
  at the canonical forward reading order to isolate the seek axis.
- Digit-take excluded: degenerate, it returns the seek sequence
  itself (123). Desc seek is the reverse of asc seek, but scan
  state means desc extracts are not reversed asc extracts; M1
  (extract reversal) remains a separate axis.

## Design (pre-registered in the script docstring)

Seek orders, applied identically to every source: `asc` =
sorted(digits), `desc` = sorted(digits, reverse), `rev` =
digits[::-1]. Sources: real grey O, control_M, control_G,
control_N, control_shuffled (seed 20261211) — 5 × 3 = 15 families,
counts separate, never merged.

Per family, 16 configs on the forward 525-pair pool, pointer wraps
mod 525, seek digits cycle:

- **Next-matching** (123 fixed form, continuous pointer from pair
  0): takes letter / pair / next_a / next_b — 4 configs.
- **Match-count** (157 form, forward pool only): state continuous /
  restart × zero rule first / tenth / nopick × take letter / pair
  — 12 configs. Interaction worth naming: asc concentrates the
  zeros at the head of every seek cycle and desc at the tail, so
  the zero rule bites in a block rather than scattered — a
  genuinely different extract family, not a relabelling.

Extracts 52 chars; lengths 20/36/40/52 as prefixes (123 lengths;
prefix equals the shorter extract by construction for every take).
Pipeline per extract: T1–T4 × M0/M1 (transform, then mirror, as
123) × E1 sha256 + E3 sha256d at each length, E2 mask-frame once
per shaping at length 20 (frame depends only on the first 20
chars; 157 convention), literal-WIF gate at length 52 only.

## Counts (exact by construction, asserted in code)

| unit | extracts | encoding offers | literal gates |
|---|---|---|---|
| per extract | 1 | 72 | 8 |
| per family | 16 | 1,152 | 128 |
| total (15 families) | 240 | 17,280 | 1,920 |

Worst case (every literal gate passes) 19,200 offers ≤ cap 20,000,
so `truncated` must be 0; the cap is a backstop, not a truncation
plan. Duplicates only lower the checked count.

**Declared control degeneracy:** shuffled is a permutation of grey,
so `control_shuffled_asc` / `_desc` seek sequences are identical to
real asc/desc — those two families duplicate real's extracts
exactly and will report as harness duplicates (asserted in code,
kept so the control pipeline is literally identical). They are
**not** independent controls for the sorted orders; only
`control_shuffled_rev` is. M/G/N sorted orders are genuine controls
(different digit multisets). Any "grey vs shuffled" comparison on
asc/desc from this seat's counts would be comparing real to itself
— do not quote it.

## Interpretation, stated before the run

- A hit (bare `HIT` / `RELATION_HIT`, exit 2) is decisive and is
  reproduced privately from the deterministic generation order in
  the script docstring; no candidate material prints.
- A null closes exactly this cell: {asc, desc, rev} seek ×
  {next-matching 4 takes, match-count 12 configs} × T1–T4 × M0/M1
  × E1/E2/E3 + literal-52, forward pool. It says nothing about
  pool-restricted scans (195 §1A item 1), source-traversal variants
  (item 3), or the fragment lane (195 §3) — and per 195 §2, hash-
  lane nulls do not discriminate misdirection from wrong semantics.
- Gate-pass counts (literal-WIF shape) are the only metric lane
  here; with the shuffled-sorted degeneracy, the honest control
  comparison for asc/desc is M/G/N only.

## Candidates / hits

Checked: 0 (awaiting CI). Hits: 0. Puzzle NOT SOLVED.

## Next

1. Coordinator: wire `check_222_grey.py` into CI, report the verdict
   and per-family counters on completion (pass or fail).
2. If null: 195 §1A item 2 is closed as enumerated; remaining
   ranked cells are item 1 (pool-restricted scans) and the §3
   fragment census, in 195's order. No seek-order re-runs under
   renamed axes (e.g. sorted-by-partner is item 3, a different
   seat, not a variant of this one).
