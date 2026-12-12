# Agent 332 — JPEG quantisation / encoder fingerprint of puzzle.jpg

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Measurement design +
re-derivation script only: no local run (CI is the judge), no author
contact, no shared file edited, no commit from this seat. Script:
`tools/ci/check_332_jpeg.py` (pure stdlib marker parser, no PIL;
counts and hashes only — no table values, pixels, candidates, or key
material printed), CI-pending at writing.

Sources read: `PUZZLE.md`, `HINTS.md`, `agents/ROSTER4.md` Batch 34,
batch-24 generator seats (235 layout machine, 240 verdict design),
and seat 010, which first measured this fingerprint. Numbers below
are seat 010's measurements; the script re-derives every one of them
from the bytes in CI and asserts them, so this seat's claims stand or
fall with that run — they are not re-asserted from a local execution.

## 0. Null, stated first

**H0 (null): the JPEG fingerprint of `assets/puzzle.jpg` is the
downstream distribution pipeline's — X's media re-encode / served
rendition, as archived — and carries no information about the
author's encoder or tool.** Under H0, every marker-level observation
(quantisation tables, progressive scan script, 4:2:0 subsampling,
absent EXIF) is predicted identically whether the author used
Photoshop, a browser canvas, a Python script, or a phone screenshot,
because the pipeline rewrote all of it. The LR of the fingerprint
bundle for any author-tool class against any other is therefore
**1** under H0, and this seat may not name or narrow the author's
tool from it.

**H1 (alternative): the fingerprint is the author's own export,
preserved through upload and archiving.** H1 is what a naive
"identify the encoder from the DQT" seat would assume. It makes a
testable prediction H0 does not: the fingerprint should be specific
to the grid image, not shared byte-for-byte with unrelated hint
images posted up to two years later. §4 tests exactly that, with the
other three assets as controls. H1 would be revived by a pre-X
original, or an X `name=orig` rendition, whose DQT/scan script
differs from the archived file's (§6).

## 1. Measurement design

Four files, one target and three controls: `puzzle.jpg` (the grid,
2024-12-21) vs `shanks.jpg` (2025-01-06 meme), `table.jpg`
(2026-11-24), `chains.jpg` (2026-12-08 diagram). The controls are
found/third-party-style media, not plausibly author-rendered from
the same export preset as the grid — that asymmetry is the design.

The script walks JPEG markers itself (SOI → APPn/DQT/DHT/SOF/SOS
with entropy-data skipping over `FF00` stuffing and restart markers
→ EOI) and records, per file: byte count, SHA-256 prefix, dimensions,
SOF marker/precision/sampling/quant-table ids, JFIF APP0 fields,
APPn inventory counts, ICC segment lengths, SOS count and a hash of
the full scan-script headers, marker-sequence hash, DHT segment
count/hashes, DRI and restart-marker counts, trailing bytes after
EOI, and per-table statistics (hash, min, max, distinct count, count
at cap/floor, sum). It then compares both tables against the full
libjpeg/IJG Annex-K quality family (§3). Assertions encode seat
010's values; a drift in any asset fails CI rather than silently
updating the story.

## 2. The fingerprint bundle (seat 010, script-asserted)

| file | bytes | dims | SHA-256 (16) | APP2 ICC |
|---|---|---|---|---|
| puzzle.jpg | 337,346 | 1155×1224 | `bbcc87598a9a0122` | 1 |
| table.jpg | 75,172 | 1402×1122 | `318cbca20201ec93` | 0 |
| chains.jpg | 28,772 | 550×212 | `b22fdabd4f85470a` | 0 |
| shanks.jpg | 45,880 | 500×542 | `11a3662a732c212b` | 0 |

Identical in all four: JFIF 1.01 APP0 (density 72×72, unit 0, no
thumbnail); progressive SOF2, 8-bit, 3 components, sampling
`0x22/0x11/0x11` (4:2:0); **10 SOS scans with the identical scan
script**; custom per-scan DHT; **byte-identical DQT0 and DQT1**;
no DRI, no restart markers; no APP1 (no EXIF, no XMP), no APP13
(Photoshop IRB), no APP14 (Adobe), no COM; EOI is the last two
bytes, 0 trailing. The single asymmetry: puzzle.jpg alone carries
an APP2 ICC profile (stock Apple Display P3, 536-byte profile).

Table shape: DQT0 (luma) min 4, max 31; DQT1 (chroma) min 5,
max 32, with ≥40 of 64 entries sitting at the 32 cap (seat 010:
~50). These are flat, capped, custom tables — high frequencies are
quantised far more gently than any Annex-K scaling at comparable DC
step, and the chroma table saturates instead of rising.

## 3. Comparison vs known encoder defaults

**libjpeg / IJG Annex-K family (cjpeg, libjpeg-turbo, Pillow,
GIMP, most PHP/Java pipelines, Chrome/Firefox canvas): excluded as
the direct writer, exactly.** The script computes the Annex-K
scaling at every quality 1–100 for both tables: exact-match count
**0** for DQT0, **0** for DQT1, **0** joint, with best-fit L1/L∞
distances reported as counts in CI. This is also provable by hand
from seat 010's published prefixes, independent of the script:
DQT0 zigzag begins `4,4,4,…`; a libjpeg luma table with DC step 4
needs scale 22–28 (quality ≈86–89), which forces the second entry
(base 11) to 2–3, not 4. DQT1 begins `5,5,5,8,7,8,14,…`; DC 5 with
the 8 at zigzag position 4 (base 24) forces scale exactly 32
(quality 84), which forces position 7 (base 47) to 15, not 14. No
quality in the family fits either table. So whatever wrote these
bytes, it was not a stock libjpeg-family encoder at any quality
setting — including a browser `canvas.toBlob('image/jpeg')` export
(Chrome/Firefox: libjpeg-family tables, baseline single-scan —
doubly excluded, since the file is progressive 10-scan).

**Photoshop: excluded as direct writer of these bytes; not
excluded as the author's tool.** A direct Photoshop JPEG export
writes an APP14 Adobe segment (and typically APP13 IRB and/or XMP
APP1 depending on options), uses Adobe's own 0–12 quality table
sets, and subsampling varies with quality. None of APP14/APP13/APP1
is present. But under H0 that absence is exactly what the pipeline
produces from *any* upload — EXIF/XMP stripping is documented X
behaviour even where encoding is preserved — so the marker absences
have LR ≈ 1 for "author used Photoshop" vs not. Only the positive
claim "these bytes are a Photoshop export" dies.

**mozjpeg: scan behaviour argues against it for the pipeline
itself.** Mozjpeg's defaults are progressive with tuned (Robidoux,
table-set-3) quantisation and *content-optimised* scan splitting.
Optimised scans differ per image; here the 10-scan script is
identical across four unrelated images, which is the signature of a
**fixed** progressive script — the IJG default script has exactly
10 scans — paired with custom flat/capped tables and optimised
Huffman tables. Coherent pipeline class: libjpeg-family machinery,
custom quantisation tables, fixed progressive script. That names a
class for the *pipeline*, not a library, and says nothing about the
author (H0).

**Apple-platform source: the one upstream survivor.** The Display
P3 ICC on puzzle.jpg only, against three profile-less controls,
means the pipeline preserved the grid source's colour profile while
rewriting everything else in §2. Combined with seat 235's
Menlo/SF-Mono-class glyph features, that is weak positive evidence
the grid's *source* passed through an Apple-platform renderer/
screenshot — priced in §5, and already counted by seats 010/235, so
Batch 34 must not count it again.

## 4. The X-recompression confound, head-on

Three distinct mechanisms could sit between author and archive, and
the seat's job is to not conflate them:

1. **Upload re-encode.** X re-encodes most uploads (format
   conversion, resize, recompress, EXIF strip). Since 2019 X has
   also *preserved* JPEG encoding for some web uploads under size/
   dimension limits — while still stripping EXIF. So "X always
   recompresses" is false in general, and H1 cannot be dismissed by
   slogan; it has to be tested on these files.
2. **Rendition selection.** X serves each photo at several named
   sizes (`thumb/small/medium/large/4096x4096/orig`); non-`orig`
   renditions are pipeline re-encodes regardless of upload
   preservation. Which rendition the agntn archive captured is
   unknown, and the four assets' dimensions (1155×1224, 1402×1122,
   550×212, 500×542) do not by themselves prove `orig`.
3. **Archive handling.** A further re-encode by the archiving
   record is possible in principle; nothing in the bundle separates
   mechanism 3 from 1/2, and for author-tool purposes it does not
   matter — all three are H0.

**The control test discriminates anyway.** Under H1 (author export
preserved), the grid, a Daniel Shanks meme, a rainbow-table photo,
and a chain diagram — posted across two years, of three different
provenance types — would each have to have been exported by the
author with the identical custom DQT pair, identical fixed 10-scan
progressive script, identical JFIF header, and identical metadata
stripping. Under H0, one downstream encoder with fixed settings
produces all of it deterministically. The ICC asymmetry cuts the
same way: a pipeline that preserves ICC but rewrites DQT/scans/
EXIF predicts exactly one profiled file (the one whose source had
a profile); H1 must additionally explain why only the grid export
carried one while sharing every other byte-level choice with the
controls.

What H0 does **not** erase, and where author signal legitimately
lives: dimensions/content geometry (seat 235's pair-unit layout),
the ICC profile, the visible grid and colours. What it does erase:
DQT, scan script, subsampling, EXIF/XMP, restart markers, Huffman
tables. Any Batch-34 seat (331 font, 333 palette, 338 colour
provenance) that argues from pixel values must carry the 4:2:0 +
quantisation degradation as measurement noise; any seat arguing
from file-format markers is arguing about the pipeline.

## 5. LR pricing (judgement, dependence stated)

The bundle (identical DQT + identical scan script + identical
JFIF/sampling/metadata profile across 4 files) is **one**
observation — its components are a single encoder choice, not
independent evidence, and must not be multiplied.

- P(bundle | H0, one fixed-settings downstream encoder) ≈ 0.9
  (residual: pipeline settings could have changed over two years).
- P(bundle | H1, author exports all four identically, incl.
  re-exporting found meme/diagram media through the same custom
  preset) ≈ 0.01–0.05.
- **LR ≈ 18–90 in favour of H0; point estimate ~30:1.** Judgement
  LR, not a measured frequency.

Consequences, priced separately so they are not double-counted:

- Author tool class (Photoshop vs browser vs script vs editor)
  from DQT/markers/subsampling: **LR = 1**. No narrowing. Seat 339
  must not spend this bundle on a named tool.
- Direct-writer exclusions that do hold: stock libjpeg-family at
  any quality (exact, §3), browser-canvas direct export, Photoshop
  direct export of these bytes. These exclude writers of the
  *archived bytes*, not tools in the author's hands.
- Apple-platform source (ICC + 235 glyph class): LR ≈ 2–4:1
  judgement, **already on the ledger** from 010/235; Δ from this
  seat = 0.
- Direction weights K/P/N: **no movement.** Encoder provenance is
  orthogonal to construction direction; seat 240's generator
  verdict (CLOSED, provenance-only) is untouched, and none of its
  three reopen triggers is supplied by a pipeline fingerprint.

## 6. Verdict and reopen conditions

**Verdict: PROVENANCE-PIPELINE.** The JPEG fingerprint identifies
the distribution pipeline's encoder class (custom flat/capped
tables, fixed 10-scan progressive script, 4:2:0, JFIF, metadata
stripped, ICC preserved) and is **uninformative about the author's
encoder/tool (LR = 1)**. H0 stands at ~30:1 over preserved-author-
export. This closes DQT/marker-based tool identification for the
archived assets; do not spend further seats matching these tables
against encoder catalogues (Photoshop table sets, mozjpeg sets,
camera tables) — under H0 a match or non-match prices the pipeline,
not the author.

Reopen only on new bytes, in order of value:

1. **X `name=orig` rendition of the grid post** (public surface,
   parent live-browser/API leg — not author contact): hash + DQT +
   dimensions vs the archived file. Different DQT/dims ⇒ upstream
   fingerprint recoverable and this seat re-runs on it; identical
   ⇒ H1 revives for puzzle.jpg alone (controls still bind the
   other three) and the libjpeg/Photoshop exclusions in §3 become
   author-tool evidence.
2. A pre-X original from any public mirror, same comparison.
3. Author statement naming the tool (seat 240 trigger (i)) — then
   the fingerprint becomes a consistency check, never the source.

Candidates checked: 0. Hits: 0. NOT SOLVED.
