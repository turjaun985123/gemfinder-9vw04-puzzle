# Agent 010 — Grid image metadata / stego (EXIF, LSB, palette)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

A payload could hide in the image files themselves rather than in the
visible grid: EXIF/XMP/COM segments, data appended after JPEG EOI, an
embedded archive/text string, LSB steganography in decoded pixels, or
an anomalous colour palette. Tested on `assets/puzzle.jpg` (the grid)
and, as controls, `assets/table.jpg`, `assets/chains.jpg`,
`assets/shanks.jpg` (hint images posted 2025-01-06 to 2026-12-08, i.e.
up to two years after the grid — if all four share one encoder
fingerprint, that fingerprint is the distribution pipeline, not the
author).

## Method

Inspection only (Python PIL + manual JPEG segment walk + `strings`);
no builds, no tests, no candidate grind.

1. File size, SHA-256, dimensions; full JPEG marker walk (APPn, DQT,
   SOF, DHT, SOS scan script, EOI, trailing bytes).
2. EXIF via PIL `getexif()`, `im.info`, ICC profile tag dump.
3. Raw-byte search: ASCII strings ≥6/≥12, signatures (`PK\x03\x04`,
   PNG, GIF, `Exif`, XMP/XML, Adobe/Photoshop, `http`, `9vw04`,
   `bc1q`, `WIF`, `private`).
4. Decoded-pixel census: unique colours, top colours, coarse palette;
   per-channel LSB fraction/entropy/run count, pairs-of-values
   chi-square (R), and first-64-bytes LSB extraction (RGB-interleaved
   and R-only, MSB- and LSB-first) checked for printable text.

## Evidence

### Files and encoder fingerprint (all four identical in structure)

| file | bytes | dims | SHA-256 (first 16) |
|---|---|---|---|
| puzzle.jpg | 337,346 | 1155×1224 | `bbcc87598a9a0122` |
| table.jpg | 75,172 | 1402×1122 | `318cbca20201ec93` |
| chains.jpg | 28,772 | 550×212 | `b22fdabd4f85470a` |
| shanks.jpg | 45,880 | 500×542 | `11a3662a732c212b` |

Every file: JFIF 1.01 APP0 (density 72×72, unit 0, no thumbnail),
progressive SOF2, 8-bit, 3 components, sampling Y `0x22` (2×2) /
Cb,Cr `0x11` (4:2:0), **10 SOS scans with the identical scan script**
(same component/spectral-selection headers in the same order), custom
per-scan DHT, no DRI/restart markers, no APP14/Adobe segment.

**Quantization tables are byte-identical in all four files** and are
custom, flat, capped tables (not an IJG quality scaling):

- DQT0 (luma, zigzag): `4,4,4,4,4,4,7,4, 4,7,10,7,7,7,10,13, …`
  rising only to a 31 cap (min 4, max 31).
- DQT1 (chroma, zigzag): `5,5,5,8,7,8,14,7, 7,14,32,22,18,22,32,…`
  then 32 for the remaining ~50 entries (that run of `0x20` bytes is
  the only long "string" in any file — 50 spaces at offset 662 in
  puzzle.jpg, 108 in the others; it is the chroma table, not text).

Identical DQT + identical 10-scan progressive script across images
posted two years apart is a downstream re-encode fingerprint,
consistent with the X media pipeline serving these via the
agntn/puzzles archive. It is not plausibly four independent author
exports.

### Metadata segments

- **EXIF: 0 entries in all four files.** No APP1 at all — no EXIF,
  no XMP. No COM comment segment. No APP13/Photoshop IRB.
- Only extra segment anywhere: puzzle.jpg has one APP2 ICC profile
  (552-byte segment, 536-byte profile): Apple Display P3
  (`appl`, `mntrRGB XYZ`, desc "Display P3", cprt "Copyright Apple
  Inc."), 10 standard tags (desc/cprt/wtpt/rXYZ/gXYZ/bXYZ/rTRC/
  gTRC/bTRC/chad), all offsets/sizes internally consistent, no
  oversized or anomalous tag. The other three files have no ICC.
  Reading: the grid's source was a Display P3 image (e.g. Apple
  screenshot/export) whose profile survived re-encode; the hint
  images were sRGB/profile-less. Nothing hidden in it — it is the
  stock Apple P3 profile shape.
- **Appended data: none.** EOI (`FFD9`) is the last two bytes of
  every file (puzzle at 337,344 of 337,346; table 75,170/75,172;
  chains 28,770/28,772; shanks 45,878/45,880). Trailing bytes: 0.

### Embedded strings / signatures

- No `PK`, PNG, GIF, `Exif`, XMP/XML, Adobe, `http`, `9vw04`,
  `bc1q`, `WIF`, or `private` byte sequence in any file. Only hits:
  `JFIF` (offset 6) and, in puzzle.jpg, `ICC_PROFILE` (offset 24).
- ASCII strings ≥12 chars: puzzle 7, table 6, chains 1, shanks 2 —
  the longest in each is the 50-space chroma-table run; the rest are
  short entropy-data coincidences (e.g. `!12345@P"p$`#%ACB`, a DHT
  artefact). No readable embedded text.

### Palette census (decoded RGB)

- puzzle.jpg: 1,413,720 px, 73,031 unique colours. Background is
  **(5,5,5), 541,872 px = 38.33%** — near-black, not pure black
  ((0,0,0) is only 2.05%); next are (6,6,6) 1.11%, (4,4,4) 1.07%,
  (7,7,7) 0.87% — a JPEG-noise halo around a flat ~#050505 field.
  Coarse 32-level bins: (0,0,0)-bin 82.4%, white-bin 3.8%, then
  pink/lavender/blue bins ≤1.4% each — matches the documented five
  pair colours smeared by compression. 52.96% of pixels are exact
  grey (R=G=B). No palette in the file (JPEG has none); nothing
  anomalous beyond the lifted black point, which is itself a
  recompression/source artefact, not a code.
- table.jpg: 116,985 unique colours; top (254,254,254) 42.32%.
- chains.jpg: 18,858 unique; top (255,255,255) 47.35%.
- shanks.jpg: only 269 unique colours, 99.99% exact-grey pixels,
  max channel spread 2 — a greyscale meme, as expected; its LSB
  stats are identical across R/G/B because the channels are copies.

### LSB plane statistics (decoded pixels)

| file | LSB=1 fraction R/G/B | entropy R/G/B | runs in first 200k px (R) |
|---|---|---|---|
| puzzle | 0.6412 / 0.6461 / 0.6886 | 0.942 / 0.938 / 0.895 | 58,893 |
| table | 0.3296 / 0.3274 / 0.3101 | 0.915 / 0.912 / 0.893 | 14,634 |
| chains | 0.7681 / 0.7771 / 0.7900 | 0.781 / 0.766 / 0.742 | 26,946 (of 116,600) |
| shanks | 0.5218 / 0.5218 / 0.5218 | 0.999 | 96,186 |

- LSB planes are strongly biased and spatially correlated (runs far
  below the ~100k expected for random bits in 200k px), exactly as
  flat fields produce: puzzle's (5,5,5) background forces LSB=1
  (first 64 extracted LSB bytes are all `0xFF`, 0/64 printable, in
  both bit orders and both channel orders); table's (254,254,254)
  field forces LSB=0 (extract starts `00 00 00 …`, ≤2/64 printable).
  chains/shanks extractions likewise yield 2–23/64 printable with no
  readable text — consistent with image structure, not a payload.
- R pairs-of-values chi-square is enormous (puzzle 472,243; table
  575,801; chains 55,362; shanks 7,740 over 128 pairs) — i.e. value
  pairs are nowhere near equalised, the opposite of the flattening
  LSB embedding produces. No LSB-embedding signature.

## Provenance caveat — what recompression does to stego plausibility

These assets came via the agntn/puzzles archive of X-served media,
and the evidence above shows at least one lossy re-encode (custom
capped DQT, 4:2:0 chroma subsampling, 10-scan progressive, EXIF
stripped) between whatever the author uploaded and these files —
almost certainly X's own pipeline, which re-encodes every upload.
Consequences:

- **Pixel-domain LSB stego is implausible by construction**: any LSB
  payload in the author's original would have been destroyed by X's
  re-encode before any solver saw it, and the author (who says
  everything is in the post) could not rely on it. The measured LSB
  bias/correlation confirms the planes are just flat-field artefacts.
- **Metadata stego is likewise dead**: EXIF/XMP/COM do not survive
  the pipeline; none is present. Only the ICC profile survived, and
  it is stock Apple Display P3.
- What *could* survive re-encode is only what is visible/robust:
  the grid characters, their colours, geometry/cropping — i.e. the
  seats other agents hold. A DCT-coefficient-domain payload robust
  to this exact re-encode is theoretically conceivable but would
  require the author to have pre-compensated for X's encoder; no
  evidence for it here (and the identical encoder fingerprint on
  hint images posted years later shows the pipeline, not the
  author, controls these bytes).
- Residual uncertainty: if the *original* upload (pre-X) ever
  surfaces, EXIF/LSB checks would be worth redoing on it. On the
  files as distributed, there is nothing to extract.

## Verdict

Negative. No EXIF/XMP/comment metadata, no appended data, no embedded
text/archive, no LSB payload signature, no palette anomaly in any of
the four images. The only metadata fact of note is puzzle.jpg's stock
Apple Display P3 ICC profile and its (5,5,5) lifted-black background.
All four files bear one identical downstream-encoder fingerprint
(byte-identical DQT, same 10-scan progressive script, 4:2:0), so
file-level stego is not a viable channel for this puzzle as
distributed.

Candidates checked: 0. Hits: 0.

## Next step

Close the metadata/stego seat for the distributed assets; do not spend
further agents on LSB/EXIF extraction from these files. Reopen only if
a pre-X original of the grid image is obtained (then: EXIF, LSB, and
DQT comparison against this fingerprint). Solver effort belongs on
the visible grid content (characters/colours/geometry), which is the
only layer that survives the pipeline.
