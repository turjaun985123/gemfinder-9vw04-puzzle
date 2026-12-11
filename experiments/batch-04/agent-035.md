# Agent 035 — Chains diagram pixel-exact reading (`assets/chains.jpg`)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The 2026-12-08 chains image (HINTS.md: "Rainbow-table chain diagram
image (H, R1–R3), no text") might be author-customised — e.g. one
label, digit, colour, or arrow altered from the stock textbook /
Wikipedia rainbow-table diagram to smuggle puzzle-specific values
(numbers, a `9vw04` fragment, a chain length) into an otherwise
generic hint. If every element matches the canonical diagram, the
image carries only the generic concept "rainbow table", with no
minable parameters.

## Method

1. Read `PUZZLE.md` and `HINTS.md`; read the source record
   `sources/gemfinderofx-2026-12-08-2130433759522791891.md`
   (post has no text, only the picture; original upload 550×212).
2. PIL inspection of `assets/chains.jpg`: 550×212 px, progressive
   JPEG, JFIF 1.1, 72 dpi, no EXIF,
   sha256 `b22fdabd4f85470a29c4e727adb3c27aaecb1092b99fd48ddc166411f7f0d3a5`.
   Enlarged crops written to `/tmp/agent035/` only: full frame 3×
   (Lanczos), top/middle/bottom bands 3×, and 8× nearest-neighbour
   crops of the ambiguous hash nodes (`1tik0`, `v0d$x`, `kolscx`,
   `dlcm4`, `1vn6s`). All crops viewed directly.
3. Pixel measurements: non-white projection profiles for row/column
   bands, per-cell bounding boxes, median fill colours, dotted-line
   x positions and y runs, arrow-shaft extents.
4. Web search by exact label strings (`ao4kd`, `9kpmw`, `re3xes`,
   `linux23`, `kolscx`, `bernie zurich`, …) to identify the source
   diagram and compare labels/colours against independent copies.

## Evidence

### Geometry (coordinates in original 550×212 pixels, origin top-left)

- Three horizontal chains. Node boxes (dashed black outline) at
  y 14–37 (row 1, green), y 69–93 (row 2, blue), y 179–202
  (row 3, pink); each box ≈24 px tall. Row 3 is shifted ≈+2 px in x
  relative to rows 1–2 (JPEG/resampling-level, present in stock
  copies' rendering; not a content change).
- Seven node columns, x-bands (rows 1–2; ±2 px for dashed outline /
  arrow-tip overlap): plaintext rectangles x 11–71, 168–225,
  326–383, 484–542 (≈58–61 px wide); hash ovals (rounded) x 97–143,
  255–297, 413–460 (≈43–48 px wide). So each chain alternates
  plaintext-rectangle → hash-oval → plaintext-rectangle …, 4
  plaintexts + 3 hashes per chain, 21 nodes total.
- Six right-pointing arrows per chain (18 total), in the gaps
  x ≈73–90, 144–161, 232–248, 302–319, 389–406, 461–477, shaft
  y centred on the row (row 1: y 23–27; row 2: y 79–83; row 3:
  y 189–193). Arrow labels sit above the shafts
  (row 1 label tops y≈6, row 2 y≈62, row 3 y≈172).
- Arrow sequence in every row is identical:
  `H` (cyan shaft, median ≈ RGB 49,219,223), `R₁` (yellow,
  ≈ 241,238,59), `H`, `R₂`, `H`, `R₃`. Subscripts are small
  lowered digits. No other arrows, no title, no caption, no legend,
  no watermark, no extra marks anywhere in the frame; background
  is plain white (≈47% pure-white pixels, rest JPEG halo).
- Seven vertical dotted lines at x ≈ 39, 118, 197, 277, 354, 435,
  513 (one under each node column), dots at y ≈96–176 in ≈3.7 px
  pitch, running from below row 2 to above row 3. This is the
  standard "further chains omitted" ellipsis between chain 2 and
  the last chain — there are no dotted lines between rows 1 and 2.
- Colours are by row, not by column: row 1 plaintext fill
  ≈ RGB 90,250,90 (bright green), hash fill ≈ 213,254,213 (pale
  green); row 2 ≈ 83,200,230 (sky blue) / 213,246,253 (pale blue);
  row 3 ≈ 250,170,203 (pink) / 252,212,244 (pale pink). Text and
  dashed outlines black throughout.

### Transcription (every label, left to right)

```
wikipedia ─H→ ao4kd  ─R1→ secret  ─H→ 9kpmw  ─R2→ jimbo  ─H→ v0d$x ─R3→ rootroot
abcdefgh  ─H→ 1vn6s  ─R1→ bernie  ─H→ kolscx ─R2→ zurich ─H→ 8ntpy ─R3→ myname
   ⋮         ⋮          ⋮          ⋮          ⋮          ⋮          ⋮   (omitted chains)
passwd    ─H→ dlcm4  ─R1→ culture ─H→ re3xes ─R2→ crypto ─H→ 1tik0 ─R3→ linux23
```

- Plaintexts: `wikipedia, secret, jimbo, rootroot / abcdefgh,
  bernie, zurich, myname / passwd, culture, crypto, linux23`.
- Hash values: `ao4kd, 9kpmw, v0d$x / 1vn6s, kolscx, 8ntpy /
  dlcm4, re3xes, 1tik0`.
- Apparent internal spaces at low zoom (`s ecret`, `pa s s wd`,
  `cry pto`, `my name`, `1v n6s`, `kols cx`) are letter-spacing /
  JPEG artefacts of the small font, not spaces: the same gaps
  appear in words that are unambiguously single tokens in the
  canonical copies (`secret`, `passwd`, `crypto`, `myname`).
- Ambiguous glyphs, resolved at 8× nearest-neighbour plus canonical
  copies: `1tik0` and `1vn6s` start with digit `1` (flag + foot
  serif, unlike the plain vertical `l` in `dlcm4`/`linux23`);
  `v0d$x` and `1tik0` contain digit `0` (tall oval, same glyph);
  `kolscx` is six narrow glyphs with `l`+`s` visually merging at
  this resolution. One secondary source OCRs `1tik0` as `ltikO`;
  the pixels and the other copy both support `1tik0`.

### Source identification

This is the stock Wikipedia rainbow-table diagram, credited in
reuse as "Rainbow table by Dake (CC BY-SA 2.5)":

- Wikipedia's "Rainbow table" article uses this diagram and its
  worked example is taken from row 3 verbatim: starting from hash
  `re3xes`, endpoint `linux23`, chain start `passwd`, recovered
  password `culture` — https://en.wikipedia.org/wiki/Rainbow_table
- Scientific American reuses the same image, caption: "For example,
  'wikipedia' has the hash ao4kd… Credit: tradoph/Rainbow table by
  Dake (CC BY-SA 2.5)" —
  https://www.scientificamerican.com/article/heres-how-hackers-steal-your-password-and-how-you-can-create-a-safer-one/
- DRDC-RDDC-2014-R27, Figure 1 "Rainbow chains" (2014), reproduces
  the diagram; its text layer reads the same three chains
  (`ao4kd, secret, 9kpmw, jimbo, v0d$x, rootroot / 1vn6s, bernie,
  kolscx, zurich, 8ntpy, myname / passwd, dlcm4, culture, re3xes,
  crypto, 1tik0, linux23`, H/R1/R2/R3) —
  https://epe.lac-bac.gc.ca/100/201/301/weekly_acquisition_lists/2015/w15-50-F-E.html/collections/collection_2015/rddc-drdc/D68-2-27-2014-eng.pdf?nodisclaimer=1
- A 2013 University of Hong Kong exam (COMP7804) is built entirely
  on this figure, tabulating the same start/end pairs
  (`wikipedia/rootroot`, `abcdefgh/myname`, `passwd/linux23`) and
  H/R1/R2/R3 mappings — https://exambase.lib.hku.hk/archive/files/de4d077b8e3df2a0f4c3913ac775ac51.pdf

### Deviation / customisation check

- **Labels:** all 21 node labels and all 18 arrow labels match the
  canonical copies character-for-character. No label contains
  `9vw04`, any fragment of it in order, the address, or any
  puzzle-specific string. The digits present (`4, 9, 0, 1, 6, 8, 3,
  23`, subscripts 1–3) are all stock.
- **Numbers:** the only structural number is chain length 3
  (R1–R3), which is the stock example's length, not evidence of a
  puzzle parameter.
- **Colours / layout:** green/blue/pink rows, pale hash ovals, cyan
  H arrows, yellow R arrows, dashed outlines, dotted omission
  lines — all as in the canonical diagram. No recolouring, no
  highlighted node, no added/removed box or arrow.
- **Only transformation:** format. The canonical file circulates as
  PNG; this copy is a 550×212 progressive JPEG with no EXIF —
  consistent with an X upload/recompression of the stock image,
  not with content editing. (Caveat: I compared against the
  diagram as reproduced/credited in the sources above and its
  label set, not a byte-level diff against the original Wikimedia
  file; a sub-pixel edit that changed no label, colour, or geometry
  cannot be excluded, but none is visible at 8×.)

## Candidates / hits

- Candidates checked: **0** (transcription/source seat; no key
  candidates generated or tested).
- Hits: **0**.

## Verdict

`chains.jpg` is the unmodified stock Wikipedia/Dake rainbow-table
diagram. It contributes exactly one bit of meaning — "rainbow
table: alternating hash H and distinct reduction functions
R1…Rk, chains stored by start/end points" — reinforcing the
repeated 🌈 hints (HINTS.md 2026-12-08, same day as "Rainbow table
my friend 😊"). It contains no author-customised numbers, colours,
labels, or hidden values, and its example strings
(`wikipedia…linux23`) should not be mined as puzzle data.

## Next

- Treat the image as a concept pointer only; any rainbow-table
  construction for this puzzle must get its parameters (what is
  hashed, what R is, chain length) from elsewhere in the hints,
  not from this diagram's stock k=3 example.
- No further pixel work on this asset is warranted unless a
  byte-exact original-file comparison is specifically wanted.
