# Agent 134 — Frame lengths 36/40/51/52: every placement of the 20-char middle

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **3,528 real hash offers** and the same through each of
4 controls (17,640 total, cap 20,000), plus 1,260 literal-WIF gate
attempts per family (6,300 total). Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

## Hypothesis

The author mask `******9vw04********************9vw04` is
6 + 5 + **20** + 5 = 36 chars, but a real WIF is 51/52 chars and 40 is
the pair-take length (agent 130: pair-take's natural form "belongs to
seat 134's placement census"). Seats 075/092 and the batches 11–12 E2
lane tested exactly one placement — head 6, tail 0, length 36. If the
20-char middle and the twice-appearing token are right but the frame
length or the block's position inside it is wrong, every one of those
checks missed for a purely geometric reason. This seat isolates that
axis: middles, filler rules, tokens and hash lanes are held to a small
fixed set, and **every** placement at lengths 36/40/51/52 is enumerated
— no sampled offsets, no placement chosen after seeing counts.

## Method

`tools/ci/check_134_mask.py`, pure stdlib, `harness.Harness(cap=20000)`,
exit via `harness.run(...)`. Not run locally; CI is the judge.
Counts/hits only in output; no candidate, scalar or key is printed or
recorded anywhere. Grey digits `10219675314392290314` asserted in-script
against the O pairs; O anchors asserted at flat pair indices `7 + 26k`.

**Frame anatomy.** For frame length `L`:
`[filler A][token 5][middle 20][token 5][filler B]` with
`A + B = L − 30`, `A = 0..L−30` (middle offset = `A + 5`):

| L | A range | placements | note |
|---|---|---|---|
| 36 | 0..6 | 7 | canonical mask is A=6, B=0 |
| 40 | 0..10 | 11 | pair-take length |
| 51 | 0..21 | 22 | uncompressed-WIF length |
| 52 | 0..22 | 23 | compressed-WIF length |

63 placements per middle/filler/token combination.

**Middles (7):** agent 130 Tier 1, items 1–7, exact-20 and identity
(untransformed) per its admission rules — M1 next-matching continuous
forward take-letter; M2 next-matching restart-per-anchor (exclusive
seek from the anchor's next pair); M3 next-matching continuous
backward; M4 next-matching continuous forward, take the *next* pair's
letter (pointer still moves past the match); M5 per-anchor offset
`+(d+1)` take-letter; M6 per-anchor offset `+(d−1)` take-letter
(`d=0` takes the pair before the anchor); M7 char-level skip-`d` after
the anchor digit in the flat 1,050-char grid, take next char. Wider
middle sources are seats 131–133's axis and are not multiplied here;
the middle list is deliberately the best-sourced subset, not the
whole Tier 1/2 catalogue.

**Filler (2 rules):** the `A+B` filler chars are one tiled stream split
around the block (head = `stream[:A]`, tail = `stream[A:A+B]`):
*middle-tile* (stream = the middle itself; at L=36, A=6 this reproduces
the batches 11–12 E2 frame exactly) and *digit-tile* (stream = the
source digit sequence). Other head-slot rules are seat 132's axis.

**Token (2):** literal `9vw04` and Base58-repaired `9vwo4`, both slots
alike. Mixed literal/repaired slots are not enumerated (no author
evidence for asymmetry; seat 135 owns passphrase spellings).

**Hash lanes (2):** `sha256` and `sha256d` (harness lanes) on every
frame. The wider hash-variant cube is seat 131's; two lanes here keep
the placement axis fully crossed with controls under cap.

**Literal-WIF gate census:** every 51/52 frame is stage-counted —
sequential gates prefix (51 → `5`, 52 → `K`/`L`), Base58 alphabet,
then frame+checksum via the oracle — with prefix and alphabet failures
also counted independently, printed per family × length × token
(counts only). Gate failures are never oracle-checked; a gate pass is
oracle-checked immediately. Structural facts known before any run, by
arithmetic on the frame anatomy (not results):

- Every literal-token frame alphabet-fails: `9vw04` contains `0`,
  which Base58 excludes. Half the gate attempts are dead by
  construction; the census exists to measure the repaired half and to
  stop future seats re-proposing literal-token WIFs.
- Placement A=0 starts the frame with the token's `9`, prefix-failing
  both 51 and 52. Digit-tile filler starts with the source's first
  digit (real: `1`), also prefix-failing both lengths for the real
  family. Only middle-tile placements with A≥1 (first char = middle's
  first char) and control digit-tile frames can pass the prefix gate
  at all, and a checksum pass on top is a ~2⁻³² event per surviving
  frame — any `gate_pass > 0` is itself a signal, hit or not.
- The hash lanes are unaffected by all of this: a hashed preimage
  need not be Base58, so literal-token frames are fully live there.

**Controls, identical pipeline, counts separate, never merged:**
`control_M`, `control_G`, `control_N` (that letter's anchors and digit
sequence through M1–M7, digit-tile filler from its own digits) and
`control_shuffled` (O anchors, grey digits shuffled, seed 20261211,
asserted a permutation). Deterministic generation order: family real,
control_M, control_G, control_N, control_shuffled; within a family
middle M1–M7, length 36/40/51/52, placement A ascending, filler
middle-tile then digit-tile, token literal then repaired, hash lane
sha256 then sha256d, then the literal-WIF gate at 51/52 — a hit is
reproducible privately from the printed counters alone.

**Overlap, stated not hidden:** the canonical L=36, A=6, middle-tile
frames overlap seat 092's frame36 / the E2 lane for the middles they
share (M5/M6 are 092's B picks; M1's canonical frame is the E2 shape
seat 121 also reaches). That subset is a reference anchor, not new
coverage; harness `duplicates` measures within-seat collapse (e.g.
identical middles from different mechanisms, or placements that
coincide when filler and middle share a prefix), and cross-seat
duplication of the canonical subset should be netted out of any
cumulative tally by the coordinator, per agent 130's dedupe rule.

## Evidence

- Placement is a named free decision the mask leaves open once frame
  length ≠ 36 is admitted (PUZZLE.md contradiction 2: 36-char mask vs
  51/52-char WIF), and prior frame work (075, 092, E2) fixed A=6/B=0
  at L=36 only. Lengths 40/51/52 with the token-twice-plus-middle
  block at every offset are outside those enumerations.
- Expected CI accounting per family: 7 middles × 63 placements ×
  2 fillers × 2 tokens = 1,764 frames; × 2 hash lanes = **3,528 hash
  offers**; gate attempts 7 × 45 placements (51/52) × 2 × 2 =
  **1,260**. Five families: **17,640 hash offers** + 6,300 gate
  attempts under the 20,000 cap; gate passes (expected ~0) are the
  only offers beyond the 17,640, with 2,360 headroom, so `truncated`
  must be 0. `checked` will fall below 17,640 by the duplicate count.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions, census and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 3,528 real hash offers (+1,260
literal-WIF gate attempts), and the same through each of the
4 controls (17,640 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the middle mechanism, frame length, placement, filler,
token form and hash lane jointly. Hits 0 everywhere kills exactly
this set — M1–M7 middles in token-flanked frames of length
36/40/51/52 at every placement, under middle-tile/digit-tile filler,
literal/repaired token, sha256/sha256d, plus the literal-WIF reading
of the 51/52 frames — and the gate census settles, with counts, how
much of the 51/52 space was ever structurally alive. It does not kill
other middles (131–133), other head rules (132), passphrase spellings
(135), decoding lanes (136), or a frame whose tokens do not flank the
middle contiguously.

## Next step

Coordinator wires `check_134_mask.py` into CI with the other batch-14
seats (one push per batch), reports per-family counts and the gate
census verbatim, plus the CI verdict and cumulative tally (netting out
the canonical-placement overlap with 092/E2). Seat 140 (synthesis)
should consume the census: if `gate_pass` is 0 and prefix/alphabet
failures account for nearly all 51/52 frames, the literal-WIF reading
of a token-twice frame is closed as a class, and remaining frame hope
rests on the hashed-preimage reading alone.
