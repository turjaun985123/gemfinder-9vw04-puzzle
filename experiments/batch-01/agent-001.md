# Agent 001 — OCR grid rows 1–21 exactly

Target: WIF puzzle, address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`,
compressed pubkey `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`,
token `9vw04`. Status at start: hits 0, NOT SOLVED.

## Hypothesis

The grid in `assets/puzzle.jpg` (1155×1224) is a single continuous
letter/digit alternating sequence wrapped at 50 characters per row
(21 rows × 50 = 1,050 chars), with letters cycling through all 26 in one
fixed order starting with `T`. If so, the letter at every odd (1-indexed)
column is fully determined by position, and only the 525 digits carry
information beyond the cycle — and any transcription error in a letter
would show up as a break in the cycle.

## Method

1. Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`.
2. Read `assets/puzzle.jpg` visually in full for a first-pass transcription.
3. With Python PIL (image inspection only; no builds/tests, no candidate
   grinding): located the 21 row bands by brightness projection, cropped
   each row strip, enlarged it (2× horizontal, 3× vertical, LANCZOS) into
   `/tmp/gridcrops/row01.png` … `row21.png`, and re-read every row from its
   enlarged crop, character by character, against the first pass.
4. Cross-checked the resulting strings programmatically (counts,
   alternation, letter-cycle continuity) — transcription validation only,
   no candidate generation.

## Evidence

### Full transcription (21 rows × 50 chars)

```
T9U3V8W2Y0Z5R4O1B9M6J2K7H0L3X1Q5N8P7A4C9D3E6F2G8I7
S0T4U5V9W3Y6Z2R7O0B4M8J1K3H6L2X0Q4N9P1A5C7D8E2F6G3
I1S9T7U0V4W8Y5Z3R6O2B1M7J9K4H0L5X2Q8N3P6A1C4D7E9F5
G2I8S3T6U2V7W0Y4Z9R5O1B0M3J6K8H2L1X7Q9N4P0A2C5D3E8
F6G4I0S7T1U9V5W2Y8Z6R3O9B4M1J7K0H3L6X5Q2N8P1A9C4D2
E7F0G3I6S8T5U3V0W4Y7Z2R1O6B5M0J2K9H7L3X1Q4N8P6A3C1
D5E2F9G7I4S0T6U8V3W5Y1Z9R2O7B4M6J3K1H8L0X2Q5N9P7A4
C8D6E3F1G5I2S7T0U4V9W6Y3Z1R8O5B2M7J0K6H3L9X4Q1N5P8
A2C7D4E0F6G8I3S1T5U2V7W9Y0Z4R6O3B1M8J5K2H7L4X0Q3N9
P6A1C5D8E2F7G4I9S6T3U0V5W2Y8Z7R4O1B3M0J6K9H2L5X1Q7
N4P0A8C3D6E5F1G2I7S9T8U4V0W3Y5Z2R6O4B1M7J3K0H5L2X9
Q6N1P8A2C4D7E3F9G5I0S6T1U5V2W8Y7Z4R0O3B9M6J2K1H4L7
X3Q0N5P8A1C6D2E4F7G9I3S8T5U0V2W6Y1Z4R7O9B3M5J0K2H6
L4X8Q1N3P7A5C2D9E6F0G4I7S1T3U8V5W2Y6Z0R4O2B6M9J3K7
H0L5X2Q1N4P8A3C6D5E9F7G2I0S4T8U1V3W5Y7Z9R6O2B4M1J5
K0H3L6X4Q8N2P7A0C3D6E2F9G5I1S7T4U8V0W2Y6Z3R5O9B2M4
J1K7H3L0X5Q6N8P1A9C4D2E7F3G6I0S5T1U4V8W2Y7Z6R3O0B9
M5J2K1H4L7X0Q3N6P8A2C1D5E9F4G7I3S6T0U2V5W8Y1Z4R7O3
B2M6J0K9H5L3X1Q4N8P7A0C2D6E3F1G5I9S4T7U5V2W0Y6Z3R8
O1B4M2J7K3H0L6X5Q1N9P8A3C2D5E7F4G6I0S3T8U1V7W2Y5Z9
R6O4B0M3J1K2H7L4X0Q6N5P8A1C9D3E6F2G5I7S4T0U3V2W8Y6
```

### Image coordinates

- Image: 1155×1224 px.
- 50 column bands found by projection (threshold >40, rows above the
  bottom edge line): first band x≈21–40, last band x≈1112–1130,
  pitch ≈22.7 px/column. Exactly 50 bands — no hidden/extra column.
- 21 row bands (y ranges, pitch 58 px): row 1 y=25–51, row 2 y=83–109,
  row 3 y=141–167, row 4 y=199–225, row 5 y=257–283, row 6 y=315–341,
  row 7 y=373–399, row 8 y=431–457, row 9 y=489–515, row 10 y=547–573,
  row 11 y=605–631, row 12 y=663–689, row 13 y=721–747, row 14 y=779–805,
  row 15 y=837–863, row 16 y=895–921, row 17 y=953–979, row 18 y=1010–1036,
  row 19 y=1068–1094, row 20 y=1126–1152, row 21 y=1184–1211
  (row 21 band is taller because of the thin line at the image edge).
  Exactly 21 bands — no partial 22nd row visible in the image.

### Cross-checks (all pass)

- Every row is exactly 50 chars; total 1,050 = 525 letters + 525 digits.
- Strict alternation in every row: letter at every odd 1-indexed column,
  digit at every even column. No exceptions.
- Letter cycle, read off row 1 and confirmed everywhere:
  `T U V W Y Z R O B M J K H L X Q N P A C D E F G I S`, then back to `T`.
  All 26 letters, each exactly once per cycle.
- The concatenated letter stream is **perfectly contiguous in this cycle
  across row boundaries too**: every within-row step and every
  row-end → next-row-start step is exactly +1 in the cycle (20/20 row
  breaks). Row starts: `TSIGFEDCAPNQXLHKJMBOR`; row-end letters:
  `IGFEDCAPNQXLHKJMBORZY`. So the grid really is one wrapped sequence,
  not 21 independent rows.
- Letter counts: `T,U,V,W,Y` occur 21 times each, the other 21 letters
  20 times each — exactly as forced by 525 = 20×26 + 5 starting at `T`.
  This is a strong independent check that no letter was misread.
- Digit counts (525 total, expected 52.5 each if uniform):
  `0`:52, `1`:51, `2`:61, `3`:58, `4`:54, `5`:53, `6`:55, `7`:53,
  `8`:45, `9`:43. Mild spread (2 high, 9/8 low) but within roughly
  ±1.4σ of uniform; noted for later agents, not claimed as signal.

### Uncertain characters

**None.** Every character was legible in both the full image and its
enlarged row crop, and the two passes agreed everywhere. The only
confusable pairs are resolved by glyph, colour, and position:

- Letter `O` vs digit `0`: `O` is a plain grey oval (grey pair colour),
  `0` is a slashed pink glyph. They also sit in opposite-parity columns.
  The 20 `O` cells (row, col): (1,15) (2,17) (3,19) (4,21) (5,23) (6,25)
  (7,27) (8,29) (9,31) (10,33) (11,35) (12,37) (13,39) (14,41) (15,43)
  (16,45) (17,47) (18,49) (20,1) (21,3) — a clean diagonal, exactly as
  the cycle predicts (row 19 has no `O` because it falls in the wrap gap).
  Sharpest cases checked in crops: row 17 `…R3O0B9` (grey `O` then slashed
  pink `0`), row 20 starts `O1…`, row 21 `R6O4…`, row 12 `…R0O3B9…`
  (slashed `0` then grey `O`).
- Letter `I` vs digit `1`, letter `S` vs digit `5`, letter `Z` vs digit
  `2`: distinct glyphs, and parity of column disambiguates regardless.
- No lowercase anywhere, confirming `PUZZLE.md`.

### Anomalies

- None in the transcription itself. Structural observations for later
  agents: (a) letters carry no information beyond position — the cycle is
  fixed and contiguous, so any hidden payload must live in the digits,
  the colours, the cycle order itself, or the wrapping; (b) the visible
  grid ends mid-cycle at row 21 `…W8Y6` (next letter would be `Z`), and
  row 21 sits on the image edge, consistent with a cropped longer
  sequence; (c) digit distribution is near-uniform (see counts above).

## Candidates checked

0. This seat is transcription only; no candidate generation or checking
was done (that runs in CI only, per programme law).

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**Promising** — as the data foundation for later agents: the transcription
is exact and self-verifying (50-char rows, strict alternation, unbroken
26-letter cycle across all row breaks, forced letter counts). Confidence:
high; no uncertain characters. This says nothing yet about the solve
itself, which remains open.

## Next step

Later agents should consume the 21-row block above as ground truth
(ideally lifted into a data file by the integrator, with a CI test pinning
row lengths, alternation, and cycle continuity), and direct search effort
at the 525 digits / colours / cycle order rather than re-OCRing letters.
