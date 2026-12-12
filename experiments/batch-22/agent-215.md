# Agent 215 — Census: post-text + token-frame extracts, fragments 29–40, F_clean with controls

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(no oracle contact in this seat; census objects are counted
separately by the script). Script: `tools/ci/check_215_census.py`,
cap 20,000 distinct census objects, counts only, no string or
candidate printed, not run locally — CI is the judge, coordinator
wires it. Sources read: `agents/ROSTER3.md` (batch 22 seat list),
`HINTS.md`, agent 196 (Base58-clean census design, literal-frame
exclusion, pre-registered reading), batch-14 README (mask-frame
scope and controls convention).

## What this seat censuses

Batch 22 expands the fragment census beyond agent 196's 36-char
batch-13/14 scope to lengths 29–40 per family. This seat owns the
two families derived from the original post itself rather than
the grid: post-text extracts and token-frame extracts. `F_clean`
is the distinct Base58-clean count, reported per family × variant
× length × source, plus per-source unions (all / per family / per
length). Placement pricing per length is seat 216; nothing here
prices or searches a fragment.

**Family A — post_text.** Every sliding window of lengths 29–40
over the 267-char alnum-stripped original-post pool (the
`POST_POOL` asserted in `check_131_mask.py`, rebuilt in the script
from its word segmentation, length asserted 267; the address and
the token segment are included, as posted). Two transforms:
identity, and lowercase with `0→o` repair (the repair family used
throughout batches 13–14). Sliding offsets, not only word
boundaries: a post-text fragment could start anywhere, and this
is a census, so the declared set is all offsets. Offers per
source: `2 · Σ_{L=29}^{40} (268−L) = 5604`.

**Family B — token_frame.** Canonical frames
`head6 + token + middle + token` at total lengths 29–40, so the
middle length is `L−16` (13–24), with `head6 = middle[:6]` as in
agent 196 tier 2. Middles start at the 54 word-boundary offsets
of the post pool (a token-frame middle is a declared phrase in
the agent-130 sense, not an arbitrary slice; arbitrary slices
are family A). Repaired token `9vwo4` in both slots is the
censused variant. Literal-token frames (`9vw04` both slots)
contain the digit zero and can never be Base58-clean; following
agent 196's E2 handling they are counted separately per length ×
source with `F_clean` asserted 0 and excluded from the cap.
Offers per source: `54 · 12 = 648` repaired, 648 literal.

Overlap note: at length 36 some family-B middles may coincide
with batch-14 admitted middles, and family-A windows overlap
declared extracts of earlier rounds. Cross-round dedupe is seat
219; within this seat, dedupe is exact-string per source across
both families and all lengths (length is implicit in the string).

## Controls

Two controls, never merged with real, extracted at identical
coordinates from length-267 control pools:

- `control_shuffled`: character shuffle of the pool, seed
  20261211 (the programme shuffle seed).
- `control_word_shuffled`: word-order shuffle of the same
  segmentation, same seed — preserves word-internal order, so it
  separates "real word order" from "real words in any order".

Both preserve the pool character multiset exactly (asserted in
the script), so charset composition is held fixed and any
`F_clean` separation is attributable to order alone. This is the
post-text analogue of batch 14's M/G/N + shuffled-grey controls:
the grey-letter controls do not apply to a family with no grid
input, so the control axis here is text order. Token-frame
controls keep the frame structure and token slots and shuffle
only the middle/head material, via the same start offsets.

## Cap and output

Distinct census objects are admitted in first-seen order under
the 20,000 cap; generation interleaves sources within each
length/family so any truncation is spread across sources rather
than loaded on the last control. By construction offers total
6,252 per source, 18,756 over the three sources, so distinct
objects cannot exceed the cap and `truncated` is expected 0 —
printed either way, per source and total, with
`distinct_generated` alongside `distinct_censused` in every line
so truncation would be visible if the bound were ever wrong.
Output is counts only: per-cell offers / distinct / `F_clean` /
clean rate, literal-frame counts, per-source unions, and a total
line with `oracle_checked=0 hits=0`.

## Pre-registered reading, fixed before any count exists

- `F_clean = 0` for real at every length in both families closes
  exactly this declared set — sliding post-text windows under the
  two transforms and word-boundary token frames, lengths 29–40 —
  as Base58 WIF fragments. It says nothing about other transforms
  (swapcase, mirror — seat 214), other pools (hint texts), or
  preimage forms.
- `F_clean > 0` is **not signal** by itself (agent 196 reading):
  charset pass over thousands of windows is expected background,
  especially under `lower_0o`, which removes three of the four
  Base58 exclusions present in the pool (`0`, `O`, `I`; only `l`
  remains). The control `F_clean` values are the attribution
  baseline; a real count in line with controls sizes a possible
  future search (seat 216 pricing, seats 217/218 length frontier)
  and nothing more. A real count far above both controls at a
  specific length/variant would be the only outcome worth
  flagging to the synthesis seat (220), and even then it is a
  ranking input, not evidence of containment.
- Identity-variant `F_clean` is expected near zero (the pool's
  `0`/`O`/`I`/`l` density over 29–40-char windows); a materially
  nonzero identity count would indicate a script or pool error
  before it indicated anything about the puzzle, and should be
  checked against the control identity counts first.
- Literal-token `F_clean` is 0 by construction and asserted; it
  is a gate check, not a result.

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in
CI under the 20,000 cap, `truncated` printed. Hits: **0** (no
oracle contact; nothing here can hit).

## Next step

Coordinator: wire `check_215_census.py` into batch-22 CI and
report the per-length real vs control `F_clean` lines, the union
lines, `truncated`, and the CI verdict verbatim. Seat 216 prices
placements from these counts; seat 220 ranks this family against
the grey/scan/mirror censuses (211–214) on counts only.
