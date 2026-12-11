# Agent 009 — Crop / continuation: rows before and after the visible grid

- **Status:** NOT SOLVED. **Candidates checked: 0. Hits: 0.**
- **Seat question:** Is the 21-row grid a crop of a longer sequence?
  What is the thin line under row 21, and what would rows 0 / 22 contain?

## Hypothesis

The grid may be cropped from a longer letter–digit sequence: row 1 has
margin above it, while row 21 sits on a thin line at the image edge with
no margin below (PUZZLE.md). If so, the line might be an underscore row,
an image border, or the cut-off tops of a 22nd row, and the sequence
could continue above row 1 and/or below row 21.

## Method

PIL + NumPy pixel analysis of `assets/puzzle.jpg` only (no builds, tests,
or candidate grinding). Image is 1155×1224, progressive JPEG, JFIF 1.1,
72 dpi, Apple ICC profile, no EXIF. Bright-pixel masks at max(R,G,B)
thresholds 30/50/80; row/column projections; per-row bounding boxes;
exact background-colour census; linear fits for row and column pitch.
Letter order read from the image itself (row 1 + row starts) and checked
against all 21 row starts/ends.

## Evidence (pixel measurements)

### Rows

- Exactly 21 glyph bands. Main-body tops (rows with >100 pixels above
  threshold 80): y = 25, 83, 141, 199, 257, 315, 373, 431, 489, 547,
  605, 663, 721, 779, 837, 895, 953, 1010, 1068, 1126, 1184.
- **Row pitch = 58 px** exactly for rows 1–17; rows 18–21 sit 1 px
  higher than the 58-grid (a rounding/scaling artefact, not a missing
  row). Autocorrelation of the row projection also peaks at lag 58.
- Every row's main glyph body is 26 px tall (top … top+25).
  Row 1: main body y 25–50 (antialiasing extent 24–53 at threshold 30).
  Row 21: main body y 1184–1209, antialiasing to y 1210.
  So first baseline (glyph bottom) ≈ y 50, last ≈ y 1209–1210.
- Inter-row gaps contain zero bright pixels (>50) in all 20 gaps.
- Predicted neighbours at pitch 58: row 0 main body y −33…−8 (entirely
  above the canvas); row 22 main body y 1242–1267 (entirely below the
  1224-px canvas, starting 18 px past the bottom edge). Neither would
  leave partial glyphs — and none exist: zero bright pixels at y < 24
  and zero at y > 1211.

### Columns

- Exactly 50 glyph columns (threshold 50): first column x 21–41, last
  x 1112–1130. Column pitch fit: 22.25 px/char (44.5 px per
  letter–digit pair); autocorrelation peaks at lag 22.
- Left margin 21 px, right margin 24 px (x 1131–1154), top margin
  24–25 px — roughly symmetric padding on three sides.
- No partial columns: a 51st column would start at x ≈ 1134 and fit
  inside the canvas, yet x > 1130 has zero bright pixels; a column
  before column 1 would occupy x ≈ −1…19 and be partly visible, yet
  x < 21 has zero bright pixels (excluding the bottom line). The
  horizontal extent is exactly designed at 50 characters, not cropped
  mid-column — evidence the vertical extent is likewise deliberate.

### The thin line

- It is exactly **one pixel row: y = 1211**, spanning the full width
  x 0–1154, including both side margins. In the margins it is uniform
  neutral grey, mostly exactly (47,47,47); across the glyph zone it
  averages (50.3, 48.8, 52.3) with JPEG perturbation from the glyphs
  above. It sits 1 px below row 21's antialiasing (y 1210), 2 px below
  the main glyph bottom (y 1209).
- It is **not an underscore row**: underscores would be segmented
  dashes at the 22.25-px column pitch, coloured per pair, and absent
  from the margins. This line is continuous, neutral, and margin-to-margin.
- It is **not a cut-off 22nd row**: row 22 glyph tops are predicted at
  y 1242, so y 1211 lies in the inter-row gap, 31 px above any row-22
  ink; there are no glyph stubs anywhere below row 21.
- It is **not a full image frame**: top, left, and right edges have no
  line — background (5,5,5) runs to those edges.
- **Background discontinuity:** the grid background is uniform
  (5,5,5) everywhere above the line (rows y 0–1 are 100% exactly
  (5,5,5)). Below the line the background changes: y 1212–1215 is a
  JPEG-ringed transition (mean ≈ (3,2.4,3.7)) and y 1217–1223 is pure
  (0,0,0), all 1155 pixels per row. So the (5,5,5) source rectangle
  ends at y = 1211 and a 12-px pure-black strip sits beneath it.
  Best reading: the line is the **bottom border of the source element**
  (a 1-px ~#2f2f2f rule) captured in a screenshot/composite whose page
  background below is pure black — not part of the character sequence.

### Canvas-size arithmetic

With the observed ~24-px padding and 58-px pitch, a symmetric-padding
canvas would be ≈ 25 + (n−1)·58 + 26 + 24 px tall: 21 rows ≈ 1235 px,
22 rows ≈ 1293 px, 26 rows ≈ 1525 px. The actual 1224 px is ~11 px
short of even the 21-row symmetric canvas (the missing bottom padding,
replaced by the border line + black strip) and matches no standard
canvas (not 1080×1350, 1200×1500, etc.; width 1155 is likewise
non-standard). Pitch/margins therefore do **not** imply a standard
taller canvas with whole rows removed; if rows were removed, the crop
was at an exact row boundary and the border/black strip was added after.

### Letter continuation (digits not derivable)

Letter order read from the grid, starting at T, all 26 letters:
`T U V W Y Z R O B M J K H L X Q N P A C D E F G I S`, then repeats.
25 pairs per row, so each row starts one letter earlier in the cycle
(row 1 T…I, row 2 S…G, …, row 21 R…Y — all verified against image).

- **Immediate neighbours:** before row 1's `T9` would come `S?`;
  after row 21's final `Y6` would come `Z?`.
- **Row 0 (if it existed):** letters `U V W Y Z R O B M J K H L X Q N P
  A C D E F G I S`, i.e. `U?V?W?Y?Z?R?O?B?M?J?K?H?L?X?Q?N?P?A?C?D?E?F?G?I?S?`.
- **Row 22 (if it existed):** letters `Z R O B M J K H L X Q N P A C D
  E F G I S T U V W Y`, i.e. `Z?R?O?B?M?J?K?H?L?X?Q?N?P?A?C?D?E?F?G?I?S?T?U?V?W?Y?`.
- The digits (`?`) cannot be derived from geometry or letter order;
  they depend on whatever rule generates the digit stream (another
  seat's question). No digit prediction is claimed here.

## Candidates checked

0. No WIF/hex candidates were generated or verified in this seat.

## Hits

0.

## Verdict

The thin line is a 1-px bottom border of the source element at y = 1211,
with a 12-px pure-black strip below it that is not part of the grid's
(5,5,5) background. It is not an underscore row, not a frame, and not a
cut-off 22nd row (row 22 would start at y 1242, off-canvas). There are
no partial glyphs at any edge, the 50-column width is exactly designed,
row 1 begins the letter cycle at T, and the canvas height fits 21 rows
with bottom padding replaced by the border — all consistent with a
deliberate 21×50 image rather than a mid-sequence crop. A longer
sequence cropped exactly at row boundaries cannot be excluded from
geometry alone, but nothing in the pixels requires it; if it exists,
row 0 / row 22 letters are as listed above, digits unknown.

## Next step

Hand the digit-stream question to the seat analysing digit generation:
only a digit rule can fill the `?`s in rows 0/22. If a continuation is
ever tested, use the letter templates above; do not treat the border
line or black strip as sequence data. Optionally, seek the original
X-upload dimensions to confirm whether the 12-px black strip was added
by the platform or present in the author's screenshot.
