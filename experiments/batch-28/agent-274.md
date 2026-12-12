# Agent 274 — Stego round 2: residual LSB / palette / metadata

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Programme: 270 agents, hits 0 (batch-27 README). No author contact.

## Hypothesis

Round 1 (seat 010) closed the obvious file-level channels on the four
distributed JPEGs: no EXIF/XMP/COM, no appended data, no embedded
strings/archives, global LSB planes biased/anti-flattened (chi-square
7,740–575,801), no palette (JPEG has none), identical X-pipeline
encoder fingerprint (byte-identical DQT, same 10-scan progressive
script, 4:2:0) on images posted two years apart. Seats 169/176/188
re-confirmed per-image; seat 018 closed bingo/rainbow frame content
visually. This seat does **not** repeat those. It tests only the
residual surfaces round 1 did not open:

1. **ICC profile internals** — seat 010 called puzzle.jpg's Apple
   Display P3 profile "stock shape" from its tag list; a payload could
   still sit in reserved/padding bytes, an oversized/private tag, or
   altered tag data under a stock-looking directory.
2. **DHT / scan-script capacity** — optimized Huffman tables are
   encoder-chosen per scan; extra/unused/duplicate symbols or a
   deviating scan script in puzzle.jpg vs the three control images
   would be a coefficient-domain hiding place seat 010 did not audit.
3. **MP4 containers** (`bingo.mp4`, `rainbow.mp4`) — seat 018 read
   frames, not atoms: `udta`/`meta`/`uuid`/`free` atoms, nonzero
   creation times, subtitle/text tracks, trailing bytes.
4. **PNG screenshots** (`sources/*.png`, 26 files) — never censused:
   `tEXt`/`zTXt`/`iTXt`/`eXIf`/`PLTE` chunks, bad CRCs, trailing data.
   (Provenance caveat below: these are researcher screenshots, so a
   finding here could not be author payload anyway — census is for
   completeness of the repo surface.)
5. **Higher bit-planes / masked LSB** — seat 010 extracted plane 0
   from pixel 0 (flat-field dominated). Planes 1–2 and LSB restricted
   to non-background pixels (max channel > 40) are the residual
   pixel-domain variants, checked against the three hint images as
   controls.

Explicitly not re-run: EXIF/COM/trailing/strings/global-LSB
chi-square/palette census (010), frame content (018), geometry
jitter (188/235: pair-unit machine layout, residual SD 0.022 px).

## Method

Local reading/inspection only (stdlib header walks + Pillow pixel
counts; no builds, no tests, no grind, no candidates). Encoded for CI
in `tools/ci/check_274_enc.py`:

- **Stdlib-only container legs** (stock CI workflow has no pip
  install step — seats 159/169/176 print `PIL_MISSING` there; seat
  235's unconditional Pillow+numpy import is the exception, not the
  norm): JPEG marker/DHT/SOS inventory for all 4 assets, ICC parse,
  PNG chunk walk for all 26 screenshots, MP4 atom walk for both
  videos. Counts/findings only.
- **Positive controls (mandatory for detection claims):** four
  synthetic mutations — appended byte after EOI, flipped ICC reserved
  byte, planted PNG `tEXt Comment` chunk, appended MP4 `uuid` atom —
  each must be flagged by its detector, proving a null is a measured
  null, not a blind detector.
- **Optional Pillow leg:** planes 0–2, first 30,000 px, RGB
  interleaved, first 8,192 extracted bytes, printable fraction,
  puzzle vs table/chains/shanks controls. Pre-registered bound:
  printable < 0.50 for every file/plane (random bytes ≈ 0.37,
  text > 0.9). Prints `PIL_MISSING`, no pixel verdict, if absent.
- Pre-registered reading: CI green ⇒ residual container surfaces are
  pipeline-shaped and closed. Any assertion failure ⇒ the repo file
  differs from the file measured here, or a real anomaly exists;
  report counts to seat 280 before any reinterpretation/extraction.

## Evidence

### 1. ICC profile: byte-level stock, zero slack

puzzle.jpg APP2 profile, 536 bytes, the only APPn beyond JFIF APP0 in
any asset. Header: `appl` CMM, v4.0, `mntrRGB XYZ`, platform `APPL`,
creation date **2022-01-01 00:00:00** (a stock-profile constant, not
an author timestamp), intent 0, flags/attrs/model all zero, reserved
bytes 100–127: **0 nonzero**. Tag directory: exactly the 10 standard
tags (desc/cprt/wtpt/rXYZ/gXYZ/bXYZ/rTRC/gTRC/bTRC/chad), rTRC/gTRC/
bTRC sharing one offset (460, 32 bytes) as stock profiles do.
**Uncovered bytes: 0** — header + directory + tag data tile all 536
bytes with no padding gap to hide in. Decisive check seat 010 did not
run: the stored profile ID `ecfda38e…a182f` **equals** the ICC-spec
MD5 of the profile (flags/intent/ID zeroed). Any altered tag byte,
desc/cprt string, or LUT value would break that ID unless the author
recomputed it — and a recomputed ID over modified data would still
leave the 2022-01-01 date and zero-slack tiling to explain. This is
an unmodified Apple Display P3 profile that survived X's re-encode;
it carries no payload capacity beyond its colour values, which are
the stock P3 primaries/TRC.

### 2. DHT / scan script: no extra capacity, identical script

All 4 JPEGs: markers exactly {APP0×1, DQT×2, SOF2×1, DHT×10,
SOS×10, EOI×1} (+APP2×1 puzzle only), trailing bytes 0. The 10 SOS
headers are **byte-identical across all four files** (same component/
spectral-selection/successive-approximation script, e.g. scan 1
`03 01 00 02 10 03 10 00 00 01`, scan 7 the DC refinement
`…00 00 10`). Each scan carries exactly one DHT segment with one
table; class/id sequence identical in all files
(DC0, DC1, AC16, AC17, AC17, AC16, AC16, AC17, AC17, AC16 in
class<<4|id notation). Symbol counts vary per file/scan as optimized
tables must (puzzle 6–62 symbols/table; shanks down to 1-symbol
tables on its empty chroma scans, entropy payload 2–3 bytes), but:
**duplicate symbols: 0 in all 40 tables; Kraft sum = 1 − 2^-k in
every table** (puzzle: 255/256, 31/32, 65535/65536, …) — the exact
signature of libjpeg-style optimal-table generation reserving one
pseudo-symbol, with no spare codeword and no unused-symbol slack.
DQT byte-identical across files (010, re-asserted in CI script).
Entropy data: `FF00` stuffing counts scale with scan size (puzzle
4–342/scan), no restart markers anywhere. Nothing in the
coefficient-coding layer deviates from the shared pipeline encoder;
a DCT-coefficient payload would require the author to have
pre-compensated for X's exact encoder (010's argument, now with the
table layer audited: there is no anomalous capacity for it to live
in, and no pre-registered coefficient scheme exists to test —
inventing one post hoc would be an unbounded extraction search).

### 3. MP4 containers: Twitter muxer output, no metadata atoms

Both videos: top-level atoms exactly `ftyp` (iso5/iso6/mp41) →
`moov` → `mdat`, consumed to the exact file size (bingo 72,377 B,
rainbow 90,838 B), trailing 0. Inside: one `trak` each, `avc1` video
only (avcC + pasp), **no audio/subtitle/text track, no
`udta`/`meta`/`uuid`/`free`/`skip` atom**. `mvhd`/`mdhd`
creation/modification times are **0** in both. Handler name in both:
`Twitter-vork muxer` — X's own muxer signature, i.e. these bytes are
pipeline output, not author-assembled containers. Raw-byte counts:
`9vw04`/`bc1q`/`WIF`/`private` 0 in both (`http`/`skip` occur once
each inside compressed `mdat` — chance bytes in H.264 data, no atom
structure around them). No container channel.

### 4. PNG screenshots: researcher-tool metadata only

26 files, chunk census: IHDR×26, IDAT×94, IEND×26, cHRM×17, bKGD×17,
tIME×17, tEXt×55, iCCP×2, zTXt×2. **No PLTE, tRNS, eXIf, iTXt, or
unknown chunk; CRC failures 0; trailing bytes 0 in all 26.** All
IHDRs 8-bit truecolour, non-interlaced. Every text chunk key is one
of `date:create` / `date:modify` / `date:timestamp` (×17 each,
values in 2026-10/2026-12 — screenshot-processing dates, matching
the tIME chunks) or `icc:copyright`/`icc:description` (×2,
"Google Inc. 2016" / "sRGB") with matching `Raw profile type icc`
zTXt; the 2 iCCP profiles decompress to identical bytes
(sha256 prefix `12afb4d9953adee0`). 9 files are minimal
(IHDR/IDAT/IEND only). This is ImageMagick-style screenshot
provenance metadata from the research archive — by construction it
cannot contain author payload, and it contains nothing else either.
Palette stego is impossible here (no palette chunks; truecolour).

### 5. Bit-planes 1–2 / masked LSB: control-shaped, no text

First 30,000 px, RGB-interleaved extraction, printable fraction of
first 8,192 bytes (random ≈ 0.37, text > 0.9):

| file | plane 0 | plane 1 | plane 2 | masked LSB (max>40) |
|---|---|---|---|---|
| puzzle | 0.049 | 0.054 | 0.035 | 0.302 |
| table (control) | 0.030 | 0.025 | 0.000 | 0.030 |
| chains (control) | 0.273 | 0.264 | 0.237 | 0.275 |
| shanks (control) | 0.118 | 0.115 | 0.082 | 0.124 |

Plane frac-1 values are flat-field artefacts in every file (puzzle
plane 1: 0.117, plane 2: 0.852 — the (5,5,5) background and glyph
cores; table plane 2: 1.000 — its 254-white field). Puzzle's masked
LSB (frac-1 0.505, printable 0.302) is the closest to random-looking
of any cell, but the chains control scores 0.275 on the same
statistic and both sit **below** the random-byte printable rate —
exactly what structured glyph-edge pixels produce, and 0.302 is
nowhere near text. No extraction claim is made from any cell; with
16 cells examined, the maximum being control-adjacent is the null
expectation. Combined with 010's global chi-square anti-flattening
and the re-encode argument (author LSBs cannot survive X's
pipeline), the pixel-domain residual is closed. These numbers are
reproduced by the CI script's Pillow leg when Pillow is present;
without Pillow that leg is `PIL_MISSING` and the verdict rests on
010 + this local census.

## Candidates

0 generated, 0 checked. **Hits: 0.** No extraction was attempted
beyond the bounded printable-fraction statistics above; no candidate
material exists in this seat.

## Verdict

**Residual stego surfaces: negative across the board.** The four
surfaces round 1 did not open — ICC internals (zero slack, spec-MD5
ID matches, stock 2022 profile), DHT/scan layer (identical script,
Kraft = 1 − 2^-k, no duplicate/spare symbols in 40 tables), MP4
atoms (Twitter-vork muxer, zero times, no metadata atoms/tracks),
PNG screenshot chunks (researcher date/ICC keys only, no
palette/text payload, CRCs clean) — plus bit-planes 1–2 and
background-masked LSB (control-shaped, sub-random printable rates)
contain no payload and no anomalous capacity. Every byte-level
feature of every distributed file is attributable to the X/agntn
pipeline or the research archive. File-level stego is now closed at
container, table, metadata, palette, and pixel-plane layers; the
only untestable remainder is a hypothetical DCT-coefficient scheme
pre-compensated for X's encoder, for which there is no evidence, no
anomalous capacity, and no pre-registered extraction rule — it
should not be searched post hoc. NOT SOLVED, hits 0.

## Next

- Coordinator: add `tools/ci/check_274_enc.py` to the batch-28 CI
  step (stdlib legs run anywhere; install Pillow only if the pixel
  leg's CI reproduction is wanted — verdict does not depend on it).
  Green ⇒ this census stands; red ⇒ report counts to seat 280.
- Do not assign further stego seats on the distributed assets.
  Reopen only if a pre-X original of the grid image surfaces (then:
  EXIF/LSB/ICC/DQT diff against this fingerprint — 010's condition,
  unchanged), or if an author statement ever names a coefficient/
  container channel, which would pre-register the extraction rule
  this seat correctly refused to invent.
- Solver effort stays on the visible grid content and the
  fragment/MITM line (batches 21–23), the only layers that survive
  the pipeline.
