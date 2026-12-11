# Agent 008 — Grey O pairs: positions + digits

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

Letter `O` vs digit `0` confusion is central to this puzzle: Base58
excludes both `0` and `O`, yet the author insists the token `9vw04`
contains a `0` (zero, not letter `o`) and that it "appears as is in
the WIF", adding "not taking things at face value" and "the spelling
is incorrect on purpose" (PUZZLE.md / HINTS.md). In the grid, `O`
pairs are grey. Hypothesis: the grey `O` is the "small thing
everybody has overlooked" — e.g. `O` pairs marking positions of `0`
in a WIF-like string, or marking pairs to extract/delete before some
further step (skip cipher / rainbow-table lookup).

## Method

PIL/NumPy analysis of `assets/puzzle.jpg` (1155x1224) only; no
builds, tests, or grinding.

1. Segmentation: thresholding ink (max RGB channel > 80) gives exactly
   21 row bands and exactly 51 near-empty column gaps, i.e. a clean
   21 x 50 character grid = 525 letter+digit pairs.
2. Letter identity: the fixed 26-letter cycle starting at `T`
   (`TUVWY ZROBMJKHLXQNPACDEFGIS`, spaces removed) puts `O` at cycle
   index 7, so `O` pairs are pair indices `7 + 26k`. Each predicted
   `O` cell was visually confirmed in a 5x-enlarged montage of all
   20 pairs.
3. Colour: per character cell, median RGB of core ink pixels
   (max channel > 150; fallback > 80 for the dim grey cells, which
   have no pixels above 150). Applied to all 1,050 characters.
4. Digits on `O`: read from the enlarged montage and cross-checked by
   template matching against the 25 hand-read row-1 digits
   (`9382054196270315874936287`; leave-one-out accuracy on those
   templates 25/25). Template match agreed with the visual read on
   all 20 `O` digits, each with a clear margin over the runner-up
   digit class.

## Evidence

### Every O pair (20 total)

Pair index is 0-based over the 525 pairs in reading order; pair
column is 1-25 within the row; character columns are 1-50.

| # | Pair idx | Row | Pair col | Char cols | Digit | Letter RGB (median) | Digit RGB (median) |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 1 | 8 | 15-16 | 1 | 122,122,121 | 123,123,123 |
| 2 | 33 | 2 | 9 | 17-18 | 0 | 121,122,122 | 122,122,122 |
| 3 | 59 | 3 | 10 | 19-20 | 2 | 121,122,121 | 120,120,120 |
| 4 | 85 | 4 | 11 | 21-22 | 1 | 122,122,122 | 123,123,123 |
| 5 | 111 | 5 | 12 | 23-24 | 9 | 122,122,122 | 120,120,120 |
| 6 | 137 | 6 | 13 | 25-26 | 6 | 122,122,122 | 120,120,120 |
| 7 | 163 | 7 | 14 | 27-28 | 7 | 122,122,123 | 123,123,123 |
| 8 | 189 | 8 | 15 | 29-30 | 5 | 122,122,122 | 121,121,121 |
| 9 | 215 | 9 | 16 | 31-32 | 3 | 122,122,122 | 120,120,120 |
| 10 | 241 | 10 | 17 | 33-34 | 1 | 121,121,122 | 122,122,122 |
| 11 | 267 | 11 | 18 | 35-36 | 4 | 122,121,122 | 120,120,120 |
| 12 | 293 | 12 | 19 | 37-38 | 3 | 121,123,122 | 121,121,121 |
| 13 | 319 | 13 | 20 | 39-40 | 9 | 122,122,122 | 121,121,121 |
| 14 | 345 | 14 | 21 | 41-42 | 2 | 122,121,121 | 120,120,120 |
| 15 | 371 | 15 | 22 | 43-44 | 2 | 121,122,121 | 120,120,120 |
| 16 | 397 | 16 | 23 | 45-46 | 9 | 121,121,121 | 121,121,121 |
| 17 | 423 | 17 | 24 | 47-48 | 0 | 122,122,122 | 121,121,121 |
| 18 | 449 | 18 | 25 | 49-50 | 3 | 122,122,122 | 121,121,121 |
| 19 | 475 | 20 | 1 | 1-2 | 1 | 121.5,121.5,121.5 | 122,122,122 |
| 20 | 501 | 21 | 2 | 3-4 | 4 | 122,122,122 | 120,120,120 |

Digit sequence on `O`, in reading order:

```
10219675314392290314
```

Counts: `1`x4, `2`x3, `3`x3, `9`x3, `0`x2, `4`x2, `5`x1, `6`x1,
`7`x1, `8`x0. It contains no `04` and no `9vw04`-like fragment.
Twice the pair is literally `O0` (pair idx 33 and 423): letter `O`
immediately followed by digit `0`, both grey.

Positions are a pure diagonal: pair index steps by exactly 26 (the
letter-cycle length), so row and pair column each advance by 1 per
occurrence, wrapping after row 18 / pair col 25 to row 20 / pair
col 1. Row 19 is the only row with no `O`. This is forced by the
26-cycle against 25 pairs per row — the same diagonal any letter
traces — so `O` *position* carries no information beyond the cycle.

### Are all O grey? Is any other letter grey?

Yes, and no. Colour class of all 525 pairs (median core RGB):

| Pair class | Pairs | Letters | Letter RGB | Digit RGB |
|---|---|---|---|---|
| white / pink | 445 | the other 22 letters | ~245,245,245 | ~215,133,220 |
| blue / blue | 40 | `M`, `G` (20 each) | ~168,196,230 | ~170,195,227 |
| lavender / lavender | 20 | `N` | ~199,197,234 | ~197,195,228 |
| grey / grey | 20 | `O` | ~122,122,122 | ~121,121,121 |

- All 20 `O` letters and all 20 digits paired with `O` are grey:
  saturation (max-min channel) <= 2, value 120-123 — almost exactly
  half the brightness of the white letters (~245), and the only
  pairs where *both* characters are achromatic and dim.
- No other letter is grey, and no digit outside an `O` pair is grey.
  Defining grey as saturation < 25 and 60 < value < 190 selects
  exactly the 20 `O` letters and exactly their 20 digits, nothing
  else in the grid.
- Colour is a deterministic function of the letter (every `M`/`G`
  blue, every `N` lavender, every `O` grey, all else white/pink),
  with per-cell median spread of only ~1-3 RGB units (JPEG noise).
  So grey adds no data bits beyond "this pair is `O`" — if it
  matters, it matters as emphasis/pointer, not as a data channel.
- Glyphs: letter `O` is a plain oval; digit `0` is slashed (`Ø`-like)
  in this font. They are distinguishable on close inspection, but
  the dim grey makes `O` read as a faded `0` at a glance — the only
  letter rendered to look like a dimmed version of a digit.

### Assessment: is grey O the "small overlooked thing"?

Plausible as a pointer, weak as a position code:

- For: grey `O` is literally the hardest thing in the image to see
  (half brightness, no colour), it singles out exactly the character
  the author keeps arguing about (`0` vs `o`), and `O`/`0` are the
  pair Base58 excludes for look-alike reasons. "Overlooked",
  "not at face value", and "spelling incorrect on purpose" all fit
  a dimmed `O` that is really meant as `0` (or vice versa).
- Against a general Base58 reading: Base58 also excludes capital
  `I`, which is present in the grid but rendered ordinary
  white/pink. Grey marks `O` specifically, not "characters that
  cannot appear in a WIF" in general.
- Against "O pairs mark positions of 0 in the WIF": there are 20
  `O` pairs spread over 20 distinct pair columns (1, 2, 8-25) on a
  forced diagonal, while the author's 36-char mask
  `******9vw04********************9vw04` has its two zeros at
  positions 10 and 35, and a real WIF is 51/52 chars. Twenty marks
  on a cycle-forced diagonal do not map onto two zero positions in
  any obvious way; the diagonal is an artifact of 26 vs 25, not a
  chosen placement.
- `O` is also not the only coloured letter: `M`, `G` (blue) and `N`
  (lavender) are coloured too, so any "coloured = special" theory
  must explain the set {`M`, `G`, `N`, `O`}, not `O` alone. `O` is
  unique only in being grey/dim and in the `O`/`0` confusion.
- What grey `O` could still mean, untested here: pairs to *extract*
  (giving the 20-digit sequence above), pairs to *delete* before a
  skip-cipher/rainbow step, or `O` to be *read as* `0` when the grid
  sequence is transcribed (turning 20 letter positions into zeros).

## Candidates checked

0. No candidate WIF/keys were constructed or tested in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Fact established: exactly 20 `O` pairs, all grey/grey at
~122,122,122, no other letter or digit in the grid is grey, digits
on `O` are `10219675314392290314`, and their positions are the
forced 26-cycle diagonal (rows 1-18, 20, 21; row 19 has none).
Grey `O` is a credible candidate for the "small overlooked thing"
as an emphasis pointer at the `O`/`0` confusion, but the position
pattern itself encodes nothing, and colour is redundant with letter
identity — so if grey matters, it is as an instruction (extract /
delete / read-as-zero), not as hidden data. The {`M`,`G`,`N`,`O`}
coloured set still needs a joint explanation.

## Next step

Hand the exact `O` digit sequence and pair indices to the
skip-cipher / rainbow-table seats to test the three readings
(extract `O` digits, delete `O` pairs, transcribe `O` as `0`) inside
their constructions, and cross-check against the `M`/`G`/`N` colour
seats whether {`M`,`G`,`N`,`O`} has a joint meaning before treating
grey `O` as the overlooked thing on its own.
