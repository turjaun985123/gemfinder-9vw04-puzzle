# Agent 056 — Mirror doubling of the grey map

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No oracle check was run in this seat; no WIF-shaped output was
constructed (nothing to mask).

## Hypothesis

The 2026-12-11 hint (image-only wikiHow mirror cartoon, the same
21-line grid over both faces, line-for-line identical) plus the
2025-01-04 "look in the mirror" hint suggest applying the grey
map twice: once on the grid as read, once on its mirror image.
Grey = the 20 `O` pairs, digits in reading order
`10219675314392290314` (Agent 008). If each grey digit selects
one character, one face yields 20 characters and two faces yield
40 — nearer a 51/52-char WIF, with the token `9vw04` (5 chars,
author: appears twice) possibly filling part of the remainder.
This seat tests only the geometry and the length arithmetic.

## Method

Read `PUZZLE.md`, `HINTS.md`, `sources/gemfinderofx-2026-12-11.md`,
and `data/grid.txt` (21 rows x 50 chars, 25 letter+digit pairs per
row). Located the 20 `O` pairs in the transcription, applied four
transforms to their cells — character-wise left-right flip,
pair-wise left-right flip, top-bottom flip, 180-degree rotation —
plus whole-stream reversal, and read the grey digits in the
transformed reading order (top-to-bottom, left-to-right). Then
checked every length combination of {20, 40} map picks with
{0, 1, 2} copies of the 5-char token against the targets
36 (author's mask), 51 (uncompressed WIF), 52 (compressed WIF).
No candidate keys, no oracle, no builds/tests.

## Evidence

### Where the O pairs sit, and where each mirror puts them

Original (Agent 008, confirmed in `data/grid.txt`): one `O` per
row in rows 1-18, 20, 21 (row 19 has none), pair columns
8,9,...,25, then 1, 2 — the forced diagonal of the 26-letter
cycle against 25 pairs per row. Digits in reading order:
`10219675314392290314`.

Because there is exactly one `O` per occupied row, every flip or
rotation can produce only two distinct digit orders:

| Transform | O letter cells (row, char col), reading order | Digit order |
|---|---|---|
| none / identical second face | rows 1-18,20,21; cols 15,17,...,49,1,3 | `10219675314392290314` |
| left-right flip, char-wise | same rows; cols 36,34,32,...,2,50,48 | `10219675314392290314` (unchanged) |
| left-right flip, pair-wise | same rows; pair cols 18,17,...,1,25,24 | `10219675314392290314` (unchanged) |
| top-bottom flip | rows 1,2,4,5,...,21; cols 3,1,49,47,...,15 | `41309229341357691201` (reversed) |
| 180-degree rotation | rows 1,2,4,5,...,21; cols 48,50,2,4,...,36 | `41309229341357691201` (reversed) |
| reverse pair stream | — | `41309229341357691201` (reversed) |

Notes on the geometry:

- A left-right mirror preserves row order, and with one `O` per
  row that alone fixes the digit order: the mirrored map is the
  *same* 20 digits in the *same* order. Char-wise mirroring also
  swaps each pair internally (the digit cell lands immediately
  left of the `O`, e.g. row 1: digit at col 35, `O` at col 36),
  and mirrored digit glyphs are not digits at all — only the
  symmetric `O` survives a literal mirror readable. Pair-wise
  mirroring keeps pairs intact but is a rearrangement, not what
  a mirror shows.
- Top-bottom flip and 180-degree rotation both reverse the row
  order, so both give exactly the reversed digit string; the
  empty row 19 moves to row 3. They are indistinguishable from
  simply reading the original stream backwards.
- The hint image itself shows the grid *identical* on both
  faces, not mirror-reversed. Taken literally, the second face
  contributes a byte-identical second copy: same positions, same
  digits, same order. So "mirror doubling" adds no new digit
  values under any reading — only duplication, or (if a flip
  that reverses rows is intended) reversal. The only real
  choices are how the two 20s combine:
  - concat identical: `10219675314392290314` twice (40)
  - concat reversed second: original + `41309229341357691201` (40)
  - reverse-concat: reversed + original (40)
  - interleave original/reversed digit-by-digit:
    `1401231099627259331441339527269901321041` (40)
  - interleave identical (each digit doubled):
    `1100221199667755331144339922229900331144` (40)
  These are map digit strings, not candidate keys; as characters
  they could never be WIF content (they contain `0`, which
  Base58 excludes, four times over the doubled length).

### Length arithmetic

| Construction | Length | To 36 (mask) | To 51 | To 52 |
|---|---|---|---|---|
| one face, 20 picks | 20 | +16 | +31 | +32 |
| two faces, 40 picks | 40 | -4 (overshoot) | +11 | +12 |
| 40 + one token `9vw04` | 45 | -9 | +6 | +7 |
| 40 + two tokens | 50 | -14 | +1 | +2 |
| 20 + two tokens | 30 | +6 | +21 | +22 |
| 20 + two tokens + 6 | 36 | exact | +15 | +16 |

- The author's mask `******9vw04********************9vw04`
  segments as 6 + 5 + **20** + 5 = 36. The middle star run is
  exactly 20 — one face's worth of grey picks, not two. With a
  doubled 40 in the middle the same frame gives 6+5+40+5 = 56,
  overshooting even a 52-char WIF by 4. So the mask, if its
  proportions mean anything, favours a *single* application of
  the 20-digit map; `36 = 20 + 16` decomposes naturally as
  20 picks + 6 leading stars + two 5-char tokens.
- Doubling reaches WIF length only with help: 40 + 11 = 51 or
  40 + 12 = 52, where 11/12 has no identified source; or
  40 + two tokens = 50, needing 1-2 more chars (a WIF prefix
  char would supply exactly 1 for the 51 case — but the token
  cannot appear literally in a WIF at all, since Base58 has no
  `0`, so this counts characters that cannot be there).
  40 + one token + 6 = 51 also "works", reusing the mask's
  leading 6. With this many small numbers (5, 6, 11, 12, 15, 16)
  several combinations hit 51/52 by construction; length alone
  cannot discriminate, and none is evidence.
- 52 - 36 = 16 and 51 - 36 = 15: if the 36-mask were a
  truncated example of the real WIF, the missing piece is
  15-16 chars — not 20, so a whole second mirrored face does
  not slot into the mask either.
- One alternative the arithmetic cannot rule out: each grey
  digit selects a *pair* (2 chars), giving 40 chars from a
  single face with no mirroring at all, and the same +11/+12
  remainder problem. Doubling is not the only route to 40.

## Candidates checked

0. No candidate WIF/keys were constructed or tested in this seat,
and no oracle check was run.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Mirror doubling is geometrically degenerate: with one grey `O`
per row, a left-right mirror (and the identical second face the
author actually drew) reproduces the map digit-for-digit in the
same order, while top-bottom flip, 180-degree rotation, and
stream reversal all collapse to the single reversed order
`41309229341357691201`. There are only two distinct 20-digit
maps, not a family. Length-wise, 40 picks + two tokens = 50 sits
tantalisingly 1-2 short of a WIF, but the token cannot literally
occur in a WIF, the +11/+12 remainder is unsourced, and the
author's own 36-char mask segments as 6+5+20+5 — pointing at one
face's 20 picks between two tokens, with a doubled 40
overshooting the mask by 4 and the full frame by 4-5. Mirror
doubling therefore looks like a length coincidence, not the
mechanism; if the mirror hint matters, it more likely fixes
*order* (read reversed) or *identity* (the `O`/`0` face-value
trap) than count.

## Next step

Hand the two surviving orders — `10219675314392290314` and its
reverse `41309229341357691201` — to whichever seat defines what
the map selects from, to be tried as selection orders (single
face first, per the mask segmentation; concat/interleave of the
two only if a 40-char intermediate is independently motivated).
Do not spend oracle checks on doubled constructions until the
single-face map target is pinned down.
