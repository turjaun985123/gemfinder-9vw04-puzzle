# Agent 007 — Lavender N pairs: positions + digits

Status: puzzle NOT SOLVED. Hits: 0. Candidates checked: 0.

## Hypothesis

Per `PUZZLE.md`, `N` pairs in `assets/puzzle.jpg` are lavender. If that
colour is exclusive to `N`, it singles out one residue class of the grid
stream (every recurrence of `N`), and the digits carried on those pairs —
in reading order — may be a meaningful subsequence. Two hint links are
tested for plausibility, not assumed:

1. `N` is the 14th letter; the 2026-03-01 hint says "Every Nth character
   has something to say there could be a fixed interval skip cipher hidden
   in the sequence" — the letter `N` may name the skip interval.
2. Lavender is a rainbow-adjacent colour; the author repeatedly hints at
   rainbows / rainbow tables.

## Method

Analysis only (PIL + numpy in-line; no local builds/tests, no grind, no
candidate generation):

- Image is 1155x1224. Thresholding max(R,G,B) > 40 and projecting gives
  exactly 21 row bands and 50 column bands — a clean 21x50 character grid
  (25 letter+digit pairs per row, 525 pairs, 1050 characters). Column
  pitch 22.25 px, row pitch 57.99 px.
- Letters follow one fixed 26-letter cycle, read off the grid:
  `T U V W Y Z R O B M J K H L X Q N P A C D E F G I S`, then repeat.
  Pair `j` (0-based) of row `r` (0-based) is `cycle[(25r + j) mod 26]`.
  This predicts every letter position, including `N` at cycle index 16,
  so `N` recurs every 26 pairs = 52 characters. Letter identities were
  spot-checked visually against the image (including grey `O`, which
  looks like `0`).
- Colour sampling: for each of the 1050 cells, the median RGB of core
  pixels (max channel > 170) inside the cell's band box. Aggregated by
  letter (letter cell) and by preceding letter (digit cell).
- Digit reading, two independent ways, agreeing on all 20 `N` digits:
  (a) visual read of the full grid and of a 4x enlarged contact sheet of
  the 20 `N` pairs; (b) template matching — digit glyph templates taken
  from row 1 (visually read: 9,3,8,2,0,5,4,1,6,7), shift-tolerant
  Hamming distance over all 525 digit cells. Worst winning margin over
  the runner-up digit anywhere in the grid was 52 pixels; no ambiguous
  digit. (All-grid digit counts: 0:52, 1:51, 2:61, 3:58, 4:54, 5:53,
  6:55, 7:53, 8:45, 9:43.)

## Evidence

### Every N pair (20 total; none in row 10)

`N` sits at pair 17 of row 1 and moves one pair right per row
(25 pairs/row against a 26-letter cycle), wrapping after row 9: row 10
has no `N` (its 26th pair would be `N`, and row 11 opens with `N4`).
This is stream continuity, not an omission — in the flat pair stream
`N` pairs are at 0-based pair indices 16, 42, 68, ..., 510 (step 26),
i.e. letter characters 33, 85, 137, ... (1-based, step 52).

| # | Row | Pair in row | Char cols | Pair | Letter RGB (median core) | Digit RGB (median core) |
|---|---|---|---|---|---|---|
| 1 | 1 | 17 | 33-34 | N8 | (199,197,234) | (199,195,229) |
| 2 | 2 | 18 | 35-36 | N9 | (200,198,234) | (198,195,232) |
| 3 | 3 | 19 | 37-38 | N3 | (198,198,236) | (199,196,229) |
| 4 | 4 | 20 | 39-40 | N4 | (201,196,238) | (197,194,230) |
| 5 | 5 | 21 | 41-42 | N8 | (198,197,231) | (198,195,231) |
| 6 | 6 | 22 | 43-44 | N8 | (199,197,234) | (198,196,229) |
| 7 | 7 | 23 | 45-46 | N9 | (199,197,237) | (198,194,234) |
| 8 | 8 | 24 | 47-48 | N5 | (198,197,238) | (199,198,232) |
| 9 | 9 | 25 | 49-50 | N9 | (200,197,234) | (197,195,227) |
| 10 | 11 | 1 | 1-2 | N4 | (200,197,233) | (198,195,225) |
| 11 | 12 | 2 | 3-4 | N1 | (201,198,233) | (202,197,231) |
| 12 | 13 | 3 | 5-6 | N5 | (199,197,237) | (199,196,230) |
| 13 | 14 | 4 | 7-8 | N3 | (199,196,235) | (197,194,229) |
| 14 | 15 | 5 | 9-10 | N4 | (200,197,235) | (198,194,232) |
| 15 | 16 | 6 | 11-12 | N2 | (201,198,232) | (198,195,231) |
| 16 | 17 | 7 | 13-14 | N8 | (199,197,236) | (197,194,230) |
| 17 | 18 | 8 | 15-16 | N6 | (198,197,238) | (198,197,226) |
| 18 | 19 | 9 | 17-18 | N8 | (200,198,235) | (198,195,231) |
| 19 | 20 | 10 | 19-20 | N9 | (200,197,233) | (198,194,233) |
| 20 | 21 | 11 | 21-22 | N5 | (199,195,237) | (199,197,228) |

### Are all N lavender? Is any other letter lavender?

Yes, and no. All 20 `N` pairs are lavender in **both** characters
(letter and digit alike — colour is by pair, as `PUZZLE.md` states):

- `N` letter: median (199,197,235); per-instance ranges R 198-201,
  G 195-198, B 231-238.
- `N` digit: median (198,195,230); ranges R 197-202, G 194-198,
  B 225-234.

The full palette measured over all 1050 cells is exactly five colours,
with no overlap between classes:

| Pair class | Letters | Letter RGB | Digit RGB |
|---|---|---|---|
| Default | other 22 letters | white ~(245,245,245) | pink ~(217,134,222) |
| Blue | `M`, `G` (20 each) | ~(169,197,231) | ~(170,196,229) |
| Lavender | `N` only (20) | ~(199,197,235) | ~(198,195,230) |
| Grey | `O` only (20) | ~(123,123,123) | ~(122,122,122) |

Nearest neighbour to lavender is the `M`/`G` blue: same G and B, but
R lower by ~30 (166-172 vs 197-202) — cleanly separated in every
instance, no borderline cell. No other letter, and no other pair's
digit, is lavender. (`T,U,V,W,Y` occur 21 times; every other letter,
including `N`, 20 times — consistent with 525 pairs over a 26-cycle
starting at `T`.)

Hue check: lavender here is hue ~243-245 degrees, saturation ~0.15
(pale blue-violet). Blue is ~213 degrees; the pink digit is ~297
degrees (magenta, non-spectral). White and grey are neutral.

### Digit sequence on N, in reading order

```
89348895941534286895
```

20 digits. Structure checks:

- Counts: 8x5, 9x4, 4x3, 5x3, 3x2, 1x1, 2x1, 6x1; **0 and 7 never
  appear**. Sum 118, mean 5.9 — high against the all-grid digit mean
  (4.34) and against neighbours (`Q` digits mean 4.2, `P` 5.6, `M` 4.7,
  `G` 5.0, `O` 3.6). With n=20 this is only ~2 sigma under a uniform
  null: suggestive, not proof of design. Note `G` also misses two
  digits (0,1) and `P` misses five, so per-letter digit skew exists
  elsewhere in the grid and is not unique to `N`.
- No obvious arithmetic pattern: successive differences
  +1,-6,+1,+4,0,+1,-4,+4,-5,-3,+4,-2,+1,-2,+6,-2,+2,+1,-4; no run,
  palindrome, or repeating block (5-chunks: 89348 89594 15342 86895).
  Not a substring of pi/e/sqrt(2)/phi to 200 digits. No constant
  offset relation to the preceding `Q` digit or following `P` digit
  (mod-10 differences vary).
- Length 20 matches nothing obvious in the known target data: not the
  51/52-char WIF, not the 36-char mask example, not the 5-char token.
  If the grid is cropped from a longer stream (per `PUZZLE.md`), more
  `N` pairs would exist beyond the picture, so 20 may be an artefact
  of the crop rather than a designed length.
- Because `N` recurs every 52 characters, this sequence is exactly
  "every 52nd character, offset at the first `N` digit" — true of any
  letter's digit subsequence, so the spacing alone does not make `N`
  special; the unique colour is what singles it out. (`O` is the only
  other uniquely coloured letter, grey; `M`/`G` share blue.)

### Link 1: N = 14th letter vs "Every Nth character" (2026-03-01)

Plausible but unproven. Points for: the author wrote "Nth" with a
capital `N`, and the grid independently singles out letter `N` in a
unique colour; `N` = 14 gives a clean division, 1050 / 14 = 75 exactly.
Points against: "Nth" is also the standard placeholder for an unknown
integer, and the hint is hedged ("there **could** be a fixed interval
skip cipher"). Arithmetic consequences if the interval is 14: step 14
is even, so on the alternating letter/digit stream it samples only
letters (odd start) or only digits (even start), 75 characters either
way; the letter version cycles through the 26-letter order in steps of
7 pairs. Other `N`-derived intervals are also available and cannot be
separated by colour alone: 26 characters (alternates `N` with `W`, the
letter 13 cycle-steps away) and 52 characters (the `N` recurrence
itself, yielding the digit sequence above). Note `N` is the 17th
letter of the grid's own cycle order, so "14" comes from the alphabet,
not from the grid.

### Link 2: lavender vs the rainbow hints

Weak as a literal colour clue. Lavender (hue ~244 degrees) sits at the
blue-violet/indigo edge of the spectrum, so it is rainbow-adjacent, and
with blue (~213) it covers the violet end. But the grid palette has no
red, orange, yellow, green, or cyan — it is not a rainbow gradient or
rainbow ordering, and its fifth colour, magenta-pink (~297), is not
spectral at all. The author's own later wording ("Rainbow table my
friend", 2026-12-08, plus the chain diagram) points the rainbow hints
at rainbow **tables**, not at grid colours. Lavender most likely just
marks `N` as a class, the way grey marks `O`.

## Candidates checked

0. No WIF/hex candidates were generated or tested in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

- Proven: exactly 20 `N` pairs, positions and digits as tabled above;
  all 20 are lavender in both characters; lavender is exclusive to `N`
  among all 26 letters and all 525 pairs; the `N` digit sequence in
  reading order is `89348895941534286895`.
- Not proven: that this sequence, or an interval of 14, is the intended
  extraction. The digit skew (no 0/7, mean 5.9) and the "Nth" wording
  are suggestive coincidences at n=20, and the rainbow link reads as
  rainbow-table, not lavender-as-spectrum.

## Next step

Hand to the skip-cipher seat(s): test fixed intervals 14 (alphabet
position of `N`), 26, and 52 characters over the flat 1050-character
stream at all offsets, in reading and mirror order, and check whether
any extraction yields Base58/WIF-shaped material (in particular any
placement of `9vw04` twice, per the 36-char mask). In parallel, a seat
should check whether the per-letter digit skew (`N`, `P`, `G`, `O`)
comes from the digit-generation rule itself — if digits are generated
per letter class, the `N` sequence may be a by-product, not a message.
