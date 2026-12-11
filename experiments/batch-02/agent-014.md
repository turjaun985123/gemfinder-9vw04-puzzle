# Agent 014 — `9vw04` analogues inside the grid

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The token `9vw04` might be planted in, or point into, the grid in an
uppercase analogue form: a `9` before a `V`, the `V`/`W` pair (adjacent
at indices 2,3 of the letter cycle `TUVWYZROBMJKHLXQNPACDEFGIS`), then
`0` and `4` after the `W` — in some reading order (flat, rows, columns,
diagonals, reverse, pairs, letters-only, digits-only). If one site
matched all five symbols in order, it would be a candidate anchor
(e.g. a start offset / skip-cipher seed). The author's mask example
(`******9vw04********************9vw04`) also suggests looking for the
analogue **twice**.

## Method

Text search only (Python `re` over `data/grid.txt`; no builds, tests,
or grind scripts). Coordinates below: `r` = row 1–21, `c` = character
column 1–50, `pair` = pair-column 1–25, `flat0` = 0-based index into
the 1,050-char row-major string (`flat1 = flat0 + 1`).

Traversals searched contiguously for `9VW04`, mirror `40WV9`,
`9V.W0`, `9V.W0.4`, `V.W0.4`, `9V.W.`, `V9W.`, `V.W0`, `V.W4`, `9V`,
`W0`, `904`, `9.0.4` (`.` = any single char):

- row-major flat, flat-reverse, each row reversed, rows bottom-up,
  boustrophedon rows and columns;
- column-major (top→bottom / bottom→top, left→right / right→left);
- all 124 diagonals of length ≥ 5 (NW–SE and NE–SW), plus slope
  (1,±2) and (2,±1) lines;
- filtered streams per traversal: letters-only (`VW`, `WV`) and
  digits-only (`904`, `409`, `90`, `04`);
- fixed-gap subsequences `9 .{a} V .{b} W .{c} 0 .{d} 4`,
  `a,b,c,d ∈ 0..4`, and minimum-span subsequence in each traversal;
- every `V` site scored slot-by-slot against the token, and 2D
  neighbourhoods (Chebyshev-adjacent digit cells; 3 rows × 4
  pair-columns around each `U|V|W|Y` block).

## Evidence

### Structural facts (why most forms are impossible/trivial)

- No lowercase in the grid: `v` = 0, `w` = 0. Uppercase counts:
  `9`×43, `V`×21, `W`×21, `0`×52, `4`×54.
- Letters are one fixed 26-cycle, so **every row contains exactly one
  `V` immediately followed (next pair) by `W`**: `V` at pair-column
  `r+2`, `W` at pair-column `r+3`, for all 21 rows. Letters-only
  `VW` therefore occurs 21 times trivially (letters-only positions
  2, 28, 54, …, 522) and carries no information beyond phase.
  Letters-only `WV` occurs 0 times row-major (21 in flat-reverse).
- The grid strictly alternates letter/digit, so a literal contiguous
  `9VW04` is **parity-impossible** in row-major, reverse, and
  (1,±1)-diagonal readings (`V` is always followed by a digit, never
  by `W`), and impossible inside any single character column (letter
  columns are all letters, digit columns all digits). It could only
  appear across a traversal seam (column-major concatenation,
  boustrophedon turn). Searched anyway: **0 occurrences in every
  traversal above**, likewise `40WV9` = 0, `9V.W0` = 0,
  `9V.W0.4` = 0 everywhere (all traversals + 124 diagonals).
- The natural grid-shaped analogue is therefore
  `[prev-digit=9] V[x] W[0] Y[4]`, i.e. regex `9V.W0Y4` / `9V.W0.4`:
  **0 occurrences**. No site satisfies all three digit slots
  (prev = 9, W-digit = 0, next-digit = 4), and no `U|V|W|Y` window
  even contains all three token digits {9, 0, 4} among its four
  digits (best windows contain exactly two).

### All 21 V/W sites (row-major)

| r | V pair | flat0 (V) | window `U\|V\|W\|Y` | token-digit slots hit |
|---|---|---|---|---|
| 1 | 3 | 4 | `U3\|V8\|W2\|Y0` | next=0 |
| 2 | 4 | 56 | `U5\|V9\|W3\|Y6` | V-digit=9 |
| 3 | 5 | 108 | `U0\|V4\|W8\|Y5` | prev=0, V-digit=4 |
| 4 | 6 | 160 | `U2\|V7\|W0\|Y4` | **W-digit=0, next=4** |
| 5 | 7 | 212 | `U9\|V5\|W2\|Y8` | **prev=9** |
| 6 | 8 | 264 | `U3\|V0\|W4\|Y7` | **V-digit=0, W-digit=4** |
| 7 | 9 | 316 | `U8\|V3\|W5\|Y1` | — |
| 8 | 10 | 368 | `U4\|V9\|W6\|Y3` | V-digit=9 (prev=4) |
| 9 | 11 | 420 | `U2\|V7\|W9\|Y0` | W-digit=9, next=0 |
| 10 | 12 | 472 | `U0\|V5\|W2\|Y8` | prev=0 |
| 11 | 13 | 524 | `U4\|V0\|W3\|Y5` | V-digit=0 |
| 12 | 14 | 576 | `U5\|V2\|W8\|Y7` | — |
| 13 | 15 | 628 | `U0\|V2\|W6\|Y1` | prev=0 |
| 14 | 16 | 680 | `U8\|V5\|W2\|Y6` | — |
| 15 | 17 | 732 | `U1\|V3\|W5\|Y7` | — |
| 16 | 18 | 784 | `U8\|V0\|W2\|Y6` | V-digit=0 |
| 17 | 19 | 836 | `U4\|V8\|W2\|Y7` | prev=4 |
| 18 | 20 | 888 | `U2\|V5\|W8\|Y1` | — |
| 19 | 21 | 940 | `U5\|V2\|W0\|Y6` | W-digit=0 |
| 20 | 22 | 992 | `U1\|V7\|W2\|Y5` | — |
| 21 | 23 | 1044 | `U3\|V2\|W8\|Y6` | — |

Pair censuses: `V*` = {V5×4, V2×4, V7×3, V0×3, V8×2, V9×2, V3×2,
V4×1} (no V1/V6); `W*` = {W2×7, W8×4, W3×2, W0×2, W5×2, W6×2, W4×1,
W9×1} (no W1/W7). Against a uniform-digit null over 21 sites
(expected ≈ 2.1 each), `V9`×2 and `W0`×2 are exactly at expectation;
`W4`×1, prev-`9`×1, next-`4`×1 are below it. Nothing is enriched.

### Exact fragment coordinates (row-major)

- `9V` (9 immediately before V): **once** — r5, c12–13, pair 6→7,
  flat0 211–212, context `…T1U9V5W2Y8…`. This is the only site with
  digit 9 preceding V; its W-digit is 2 and next digit 8, so the
  `0,4` tail is absent.
- `V.W0` (W-digit 0): **twice** — `V7W0` r4, c11–14, pair 6→7,
  flat0 160–163; `V2W0` r19, c41–44, pair 21→22, flat0 940–943.
- `V.W0.4` (full suffix analogue): **once** — `V7W0Y4` r4, c11–16,
  pair 6→8, flat0 160–165. The preceding digit is 2 (`U2`), not 9.
  Joint W0+next4 has null expectation ≈ 0.21 in 21 sites, so one
  occurrence (≈19% chance of ≥1) is not significant alone.
- `V.W4`: **once** — `V0W4` r6, c15–18, pair 8→9, flat0 264–267:
  the `0,4` pair shifted one pair left (on V and W themselves).
- `V9W.`: **twice** — `V9W3` r2, c7–10, pair 4→5, flat0 56–59;
  `V9W6` r8, c19–22, pair 10→11, flat0 368–371. Neither is followed
  by 0 or 4 in the next pair (`Y6`, `Y3`).
- `V4`: once — r3, c9–10, pair 5, flat0 108–109 (`V4W8`).
  `V0`: three times — r6 flat0 264, r11 flat0 524, r16 flat0 784.
  `W9`: once — r9, c23–24, pair 12, flat0 422–423 (see below).
- Diagonals/columns/reverse add nothing stronger: across the 124
  diagonals, `9V` occurs 3 times and `W0` 6 times as isolated
  fragments (e.g. diagonal `9`@r2,c8,flat0=57 → `V`@r3,c9,flat0=108;
  `W`@r5,c15,flat0=214 → `0`@r6,c16,flat0=265), but no diagonal,
  column, or reverse reading contains `9V.W0`, `V.W0.4`, or the full
  token in any form. Column-major letters-only gives `WV`×20 (W of
  row r above V of row r+1 in the same character column) — a pure
  artefact of the +1 pair-column-per-row drift.
- Minimum-span subsequence `9…V…W…0…4` row-major: span 13 chars,
  r1: `9`@c2/flat0=1, `V`@c5/flat0=4, `W`@c7/flat0=6, `0`@c10/
  flat0=9, `4`@c14/flat0=13 (`9U3V8W2Y0Z5R4`). This is the tightest
  fixed-gap match (`9..V.W..0...4`); with 43 nines and 21 V/W sites,
  a span-13 subsequence in row 1 is expected by chance and it matches
  no slot exactly (V-digit 8, W-digit 2). Reverse minimum span is
  61, column-major 74 — no reading order compresses the token.

### Digits-only stream

- `904` occurs **exactly once** in the 525-digit stream, at digit
  index 211: `9`@r9,c24,pair12,flat0=423 (the `W9` pair), `0`@r9,
  c26,pair13,flat0=425 (`Y0`), `4`@r9,c28,pair14,flat0=427 (`Z4`) —
  i.e. char context `V7W9Y0Z4`, flat0 420–427. So at the r9 site the
  token digits 9,0,4 appear in order as the digits of W,Y,Z,
  immediately after the V/W pair. (Mirror `409` likewise once, same
  cells reversed.)
- Context: `90` is the joint-rarest digit transition in the grid
  (1 occurrence in 524 adjacent digit pairs; step +1 mod 10 occurs
  only 6 times total, vs ±3/±4 dominating — consistent with Batch
  01's structured digit stream). `09`×2, `04`×11, `40`×12, `94`×8,
  `49`×5. So the unique `904` is forced by the unique `90`, and its
  landing on the W pair is the one mildly surprising coincidence in
  this seat. Null expectation for `904` somewhere in 525 digits is
  ≈ 0.52 occurrences; observing one is unremarkable, and it does not
  come with a preceding 9-before-V (prev digit at r9 is 2, V-digit 7).
- No other traversal's digits-only stream contains `904` except
  readings that preserve row 9 left-to-right (rows bottom-up,
  boustrophedon rows); column-major digits-only has `90`×5 and
  `04`×5 but never `904` contiguously.

### 2D neighbourhoods

- Digit cells Chebyshev-adjacent to any V or W: `9`×4 cells
  (r2c8/flat0=57, r5c12/flat0=211, r8c20/flat0=369, r9c24/flat0=423),
  `0`×13 cells, `4`×8 cells. The four 9s are exactly the `V9`×2,
  prev-`9`×1, and `W9`×1 sites above — no additional 9 hides beside
  a V/W diagonally or vertically.
- In the 3-row × 4-pair-column block around each `U|V|W|Y`, token
  digits are always present in some count (e.g. r5 block has
  9×2, 0×2, 4×2; r8 block 9×3, 0×0, 4×1; r10 block 9×1, 0×3, 4×2),
  so mere neighbourhood co-presence is non-diagnostic. No block
  spells the token in any of the searched orders.

### The rows 4–6 cluster (post-hoc, flagged as such)

Three consecutive sites each supply a different fragment:
r4 `V7W0Y4` (suffix exact), r5 `U9V5W2` (prefix exact), r6 `V0W4`
(0,4 on V,W). Together they contain every fragment type, but no
single site, and each fragment individually is at/below null
expectation; selecting the best three adjacent rows out of 21 after
the fact is not evidence of planting. Recorded only so later seats
can test it against an independent prediction.

### Twice-appearance check

No full or slot-exact analogue appears even once, so the mask's
"appears 2 times" has no grid counterpart. The fragments that do
appear twice are `V9` (r2, r8) and `W0` (r4, r19) — both exactly at
null expectation.

## Candidates

None. No candidate WIF/key material was generated or checked
(candidates 0, hits 0), per seat scope.

## Verdict

**Dead as a literal/analogue planting; weak as a pointer.** The grid
contains no `9VW04` analogue in any reading order searched — flat,
rows, columns, diagonals, reverse, boustrophedon, pairs,
letters-only, or digits-only — and parity plus the fixed letter
cycle make the literal form impossible in the natural readings.
`V`/`W` adjacency is structural (21/21 rows), and every digit
fragment (`9` before V ×1, `V9` ×2, `W0` ×2, `W0Y4` ×1, `V0W4` ×1)
is at or below chance expectation. The single mildly notable cell
is r9 `V7W9Y0Z4` (flat0 420–427), where the digits-only stream's
unique `904` sits on the W/Y/Z pairs — but that is explained by the
digit generator's near-forbidden +1 step (`90` occurs once in the
whole grid), not by the token. If `9vw04` points into the grid at
all, it is not via symbol positions; more likely it describes the
WIF itself (case/spelling hints) or serves as a numeric seed
(9, 0, 4 / V=2, W=3 cycle indices) for another mechanism.

## Next

- Do not re-search symbol-position analogues; this seat closes that
  space for the traversals listed.
- If a later seat needs an anchor site, the only defensible
  candidates to test against an *independent* mechanism are r4
  (flat0 160, suffix-exact), r5 (flat0 211, prefix-exact), and r9
  (flat0 420, unique digits-only `904`) — each must earn its place
  from that mechanism, not from fragment-matching.
- Numeric readings of the token (904, 9-0-4 gaps, V/W cycle indices
  2/3, mask positions 6 and 31) belong to the seed/skip-cipher seats;
  the digit-transition rarity of `90` should be folded into the
  digit-generator modelling (Batches 06–08), since it, not the
  token, explains the unique `904`.
