# Agent 002 — Colour-per-pair census (5 colours, exact RGB)

Status: NOT SOLVED. Hits: 0. Candidates checked: 0.

## Hypothesis

Colour might carry information beyond the characters themselves: e.g. a
pair's colour class, or a shade variation within a class, could encode
extra data, mark special positions, or vary for the same letter. The
testable form: (a) is colour a pure function of the pair's letter,
(b) does the digit's colour ever break the letter's class rule, and
(c) are there more than the 5 reported colours / distinct shades
per letter?

## Method

Image inspection only (Python PIL pixel sampling of
`assets/puzzle.jpg`, 1155x1224); no builds, tests, or grind scripts.

Grid geometry, measured from bright-pixel projection profiles:

- Columns: pitch **22.26 px**, left edge of column 0 at x = 19.5,
  so cell centre x(c) = 30.6 + 22.26*c for c = 0..49
  (centre of last column x = 1121.4; glyph runs span x = 21..1130).
  Pitch/origin chosen by minimising bright pixels in the inter-cell
  gutters; column-profile autocorrelation peaks at lag 22.
- Rows: glyph tops at y = 25, 83, 141, ..., 1184 (pitch 58 px,
  one step of 57), glyph height ~29 px, centre y(r) = top + 14
  (39, 97, 155, ..., 1198). Row-profile autocorrelation peaks at 58.
- Each of the 1,050 cells was sampled in a box of ±10 px horizontally
  and ±19 px vertically around its centre. A single centre pixel is
  not usable: the exact centre pixel is background in 425/1,050 cells
  (hollow glyphs) and an anti-aliasing intermediate in 143 more.
  Sensitivity check with a ±7 x ±14 box gave identical pair classes.
- Pixels were classified by channel rules: neutral
  (max-min <= 18) split white (value > 200) vs grey (<= 200);
  pink (R,B > 150, R-G > 40, |R-B| < 45); blue (B > 150,
  B-R > 25, G-R > 15); lavender (B > 150, R > 140, B-R > 10,
  |R-G| <= 28, B-G > 18); everything else = anti-aliasing/JPEG edge.
  A cell's colour = its dominant classified pixel class.
- Letter identity per pair was taken from the fixed 26-letter cycle
  starting at T (read from the grid):
  `T U V W Y Z R O B M J K H L X Q N P A C D E F G I S`, repeating
  across rows; 525 pairs = 20 full cycles + 5, so T,U,V,W,Y occur
  21 times and every other letter 20 times. Colour cannot itself
  distinguish the white letters, so white-letter identity rests on
  that transcription; but the positions of the four coloured letters
  (M, G, N, O) are an independent check of the cycle and its phase.

## Evidence

### Exact dominant RGB values (JPEG-degraded; core pixels only)

"Core" = strongly classified pixels inside cells of that class
(white value > 225; grey 70-180; pink R,B > 190; blue/lavender
B > 205). JPEG smears exact values, so the median is the robust
centre and the exact mode is reported alongside.

| Colour | Cells | Core px | Median RGB | Mean RGB | Exact mode RGB (count) |
|---|---|---|---|---|---|
| White | 445 | 53,653 | (247,247,247) | (246.1,246.1,246.0) | (248,248,248) x3,289 |
| Pink | 445 | 53,169 | (219,135,224) | (218.3,135.1,223.7) | (224,135,229) x60 |
| Blue | 80 | 9,992 | (171,198,233) | (170.0,197.4,232.6) | (171,201,237) x16 |
| Lavender | 40 | 5,423 | (200,197,234) | (198.8,196.2,233.7) | (202,197,237) x38 |
| Grey | 40 | 6,898 | (121,121,121) | (115.1,115.1,115.1) | (124,124,124) x395 |

Background mode is (5,5,5) (541,872 px), not pure black. No sixth
colour: the apparent extra neutral peak near value 95 in the global
histogram is anti-aliasing edge pixels spread across ordinary white
letters (and O cells), not a flat fill in any cell. Blue vs lavender
are genuinely distinct fills (R differs by ~29 at equal G, B), not
one colour at two brightnesses.

### Pair census (525 pairs)

| Pair class (letter colour / digit colour) | Letters | Pairs |
|---|---|---|
| White / pink | all except M, G, N, O | 445 |
| Blue / blue | M (20), G (20) | 40 |
| Lavender / lavender | N | 20 |
| Grey / grey | O | 20 |

Letter cells: 445 white, 40 blue, 20 lavender, 20 grey.
Digit cells: 445 pink, 40 blue, 20 lavender, 20 grey.

Correction/clarification to a loose reading of PUZZLE.md: the digits
of special pairs are **not** pink. An M or G pair is blue in both
characters, an N pair lavender in both, an O pair grey in both.
Only default pairs split (white letter, pink digit).

### Is colour a pure function of the letter? Yes — 525/525

Every occurrence of each letter has the same colour, with zero
exceptions: M blue 20/20, G blue 20/20, N lavender 20/20,
O grey 20/20, and each of the other 22 letters white 20/20
(21/21 for T,U,V,W,Y). Conversely every coloured cell sits exactly
where the cycle predicts a coloured letter, which independently
confirms the cycle order/phase at those 80 positions.

### Does the digit ever break the rule? No — 0 exceptions

Digit colour is fully determined by the pair's letter: pink for the
445 default pairs, and identical to the letter's colour for the
80 special pairs. No digit is coloured by its own value in any way
visible to this census (all digits after the same letter share one
class, whatever the digit).

### Shade variation within a class? None beyond JPEG noise

Per-letter core medians: white letters all (246-248, 246-248,
246-248); pink digits after every default letter
R 218-220, G 135-136, B 223-225; M-letter blue median
(170,199,234) vs G-letter (170,198,234), M-digit (171,198,233) vs
G-digit (171,198,232); N letter (200,197,236) vs N digit
(200,197,232); O letter (121,122,121) vs O digit (121,121,121).
All within ~1-2 units — JPEG/position noise, no per-letter or
per-occurrence shade code at this resolution.

Example coordinates (row 0): default T pair, letter centre
(30.6, 39), digit (52.9, 39); O pair #7 letter col 14 centre
(342.3, 39), digit (364.5, 39); M pair #9 col 18 (431.3, 39) /
(453.6, 39); N pair #16 col 32 (743.0, 39) / (765.2, 39);
G pair #23 col 46 (1054.6, 39) / (1076.9, 39).

## Candidates checked

0. This seat tested colour structure only; no key candidates were
generated or verified.

## Hits

0.

## Verdict

**Dead** as an independent information channel. Colour is a
deterministic function of the pair's letter (4 special letters:
M, G blue; N lavender; O grey; everything else white/pink), with no
exceptions, no digit-side variation, and no measurable shade
variation within a class. It therefore adds zero bits beyond the
letter sequence itself. Its only utility is as a checksum /
disambiguator: it pins the letter cycle's phase, confirms M/G/N/O
positions, and distinguishes letter O (grey) from digit 0 (pink in
default pairs) in transcription. Caveat: exact pre-JPEG source RGB
values cannot be recovered from this JPEG; the medians above are
the measured centres of the degraded fills.

## Next step

Do not spend further agents on colour-as-data. If a future seat
needs machine transcription, reuse this geometry (pitch 22.26 x 58,
origin above) and the colour rule as an OCR checksum, especially
for O/0 and I/1. Any claim that M, G, N, O are "special" must be
argued from the letter sequence / hints, not from colour carrying
separate payload.
