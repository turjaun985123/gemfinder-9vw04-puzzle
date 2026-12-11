# Agent 159 — Left/right face asymmetry hunt (2026-12-11 mirror image)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
**Headline: the pixel diff could not be run — the 2026-12-11 image is
not in the repo.** This seat's result is (a) proof of that archival
gap, (b) exactly what the existing record does and does not establish
about left/right identity, and (c) a ready CI script
(`tools/ci/check_159_mirror.py`, cap ≤ 20,000 declared operations)
that performs the diff the moment the image is archived. No local
build/test/grind was run; local work was directory/header census and
reading only (image inspection permitted by the seat brief).

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md`,
`sources/gemfinderofx-2026-12-11.md`, `agents/ROSTER2.md` (batch 16 =
seats 151–160; this seat: "Left/right face asymmetry hunt in
2026-12-11 image (pixel diff of two grid blocks)"), `data/grid.txt`,
`assets/` listing. Programme state per brief: 150/200 seats, hits 0.

## 1. The image is missing (census)

- `sources/` contains 27 `.md` reading copies and 26 `.png`
  screenshots. Every author post has a paired `.png` **except**
  `sources/gemfinderofx-2026-12-11.md` — the mirror-image post
  (status `2131392651085906022`) is the sole unpaired record.
- `assets/` contains exactly 6 files: `bingo.mp4`, `chains.jpg`,
  `puzzle.jpg`, `rainbow.mp4`, `shanks.jpg`, `table.jpg`. No mirror
  cartoon, under any name.
- A workspace-wide filename search for `*mirror*` / `*2131392*`
  (depth 3) found nothing belonging to this puzzle.

So the most important hint image of Round 2 — the one that redefined
the grey numbers as a map — exists in this repo only as a prose
description. Every other hint post was archived as screenshot +
transcription; this one was transcribed (read live 2026-12-11 21:57
+06 per the `.md`) but the image bytes were never saved. That is the
finding; everything below is bounded by it.

## 2. What the record establishes — and what it cannot

`sources/gemfinderofx-2026-12-11.md` states both faces are covered by
"identical black blocks containing the same 21-line coloured
character grid (line-for-line identical on both sides)". `HINTS.md`
repeats "identical both sides".

That is a **transcription-level** claim by a human reader looking at
the live post: same 21 lines, same characters, same colours, both
sides. It is good evidence against gross asymmetry (different rows,
a recoloured column, one block mirrored so text reads backwards —
any of those would likely have been noticed and recorded, since the
reader was specifically comparing the sides).

It is **not** evidence at the level this seat was asked to test:

- **Pixel identity**: unknown. Two pastes of the same grid image
  into a cartoon, then JPEG-recompressed by X, are essentially never
  pixel-identical unless pasted at the same scale/phase; conversely
  near-identity would prove same-source paste. Untested.
- **Scale**: unknown. If the reflection block is even a few percent
  smaller (perspective), cell-level differences appear everywhere
  without carrying data. Block bbox sizes were never recorded.
- **Single-cell edits**: a one-character or one-colour change in one
  of 1,050 characters per block (e.g. one grey digit altered) is
  exactly the kind of "small thing everybody has overlooked" this
  author keeps hinting at, and exactly what a line-for-line visual
  read can miss. 525 pair-cells per block; nobody has diffed them.
- **Metadata**: dimensions, EXIF, PNG text chunks — all unknown;
  the file does not exist here to census.

Conclusion: "identical" in the record means *reads the same*, not
*is the same*. The asymmetry hypothesis is neither confirmed nor
killed; it is untested for want of the file.

## 3. Expectations from `data/grid.txt` (what a diff must match)

Local census of `data/grid.txt` (counting only): 21 rows × 50 chars
= 1,050 chars = 525 letter+digit pairs. Colour is by pair
(`PUZZLE.md`): white letter + pink digit is the default; `M`/`G`
pairs blue, `N` pairs lavender, `O` pairs grey. Pair-class counts:

| class | pairs |
|---|---|
| white/pink (default) | 445 |
| blue (`M`/`G`) | 40 |
| lavender (`N`) | 20 |
| grey (`O`) | 20 |

Grey digits in reading order: `10219675314392290314` (matches agent
008 / the 2026-12-11 source note). Any faithful rendering of the
grid over either face must therefore show, per block: 21 lines,
25 pairs per line, exactly 20 grey pairs at the `O` positions of
`grid.txt`, 40 blue, 20 lavender. The CI script checks this two
ways: left-vs-right cell diffs (identity / hflip / vflip / both —
a mirrored reflection would light up hflip as the low-diff
transform), and per-class mean RGB per block (grey-class cells
should average near-neutral, blue-class blue-dominant, etc., in
*both* blocks; a recoloured cell class in one block shows up as a
class-mean split between blocks even if individual cells are noisy
under JPEG).

## 4. Metadata census of what does exist (counts only)

Header census (stdlib parse, no decode) of the archived JPEGs:

| file | bytes | dimensions | segments |
|---|---|---|---|
| `assets/puzzle.jpg` | 337,346 | 1155×1224 | APP0, **APP2**, DQT×2, SOF2, DHT×2, SOS |
| `assets/chains.jpg` | 28,772 | 550×212 | APP0, DQT×2, SOF2, DHT×2, SOS |
| `assets/shanks.jpg` | 45,880 | 500×542 | APP0, DQT×2, SOF2, DHT×2, SOS |
| `assets/table.jpg` | 75,172 | 1402×1122 | APP0, DQT×2, SOF2, DHT×2, SOS |

All progressive JFIF, no APP1 (no EXIF/XMP) in any of them.
`puzzle.jpg` alone carries an APP2 segment (conventionally an ICC
colour profile — counts only were taken; the payload was not
interpreted and nothing here suggests hidden data). This sets the
baseline expectation for the mirror image when archived: X-served
JPEG, likely progressive, likely no EXIF; anything else (APP1,
comment segment, trailing bytes after EOI, PNG text chunks if a PNG
is archived) would itself be a finding. The CI script censuses
exactly that, counts only, no metadata values printed.

## 5. The CI script (`tools/ci/check_159_mirror.py`)

Written, **not run locally** (workspace law; CI is the judge).
Declared operation cap ≤ 20,000: downscaled block-location mask
≤ 120×120 = 14,400 cells visited once + 525×4 transform comparisons
+ 2×525 class census + 3×525 synthetic self-test = ≤ 19,125.
Candidates checked: 0 by construction.

Behaviour:

1. Always: grid-shape assertion (21×50) + pair-class census,
   synthetic self-test of the diff logic (identical blocks diff 0;
   mirrored synthetic diffs >400/525 cells; a single altered cell is
   located exactly at its (row, pair-col)), sources/assets census,
   header census of existing JPEGs.
2. Image absent (current state): prints `NOT_RUN` with the candidate
   paths searched, exits 0. No pixel claim. (Exit 0 so the batch is
   not held red by an archival gap; the loud `NOT_RUN` line is the
   record — coordinator must not read green as "diffed, identical".)
3. Image present at `sources/gemfinderofx-2026-12-11.png` (or
   `.jpg`/`.jpeg`, or `assets/mirror.*`): header + metadata-count
   census; locates each block as the largest dark connected
   component in its image half on the downscaled mask; prints bbox
   sizes and R/L scale ratios; reduces each block to 21×25 pair-cell
   mean colours; prints per-transform (identity/hflip/vflip/both)
   mean abs diff, differing-cell count (max channel diff > 25), and
   differing positions (first 60); prints per-class mean RGB per
   block vs the `grid.txt` expectations of §3.

Dependencies declared: stdlib only for census/self-test/NOT_RUN.
Pixel mode needs **Pillow**, which the current workflow does not
install (setup-python only) — coordinator adds `pip install pillow`
to this seat's CI step when archiving the image; without it the
script prints `PIL_MISSING` and makes no pixel verdict. A
pure-python JPEG decoder was deliberately not attempted.

Known failure modes, stated in advance: block detection assumes the
two grid blocks are the largest dark components in their respective
image halves (plausible for black blocks over faces; cartoon hair/
outlines are the confound) — failure prints `BLOCK_DETECTION_FAILED`
with counts rather than guessing. Cell means are background-dominated
(black block, thin glyphs), so the diff is sensitive to scale/phase
misalignment: a uniform small mean-abs diff with differing cells
spread evenly = resampling, not data. The signal this seat hunts is
*concentration*: few differing cells, or differing cells clustered
on one colour class / row / column, under identity while hflip
diffs everywhere (or vice versa).

## 6. Reading rules (pre-registered, before any diff exists)

- Identity mean-abs ≈ 0 and 0 differing cells → same-source paste at
  same scale; asymmetry dead at cell level; "identical" upgraded
  from transcription claim to measured fact. Mirror = identity map
  (seat 154's question) gains real support.
- Identity best but a small set (say ≤ 30) of differing cells,
  clustered or class-specific → hidden-data candidate; report
  positions/counts only, next test = zoomed OCR/colour read of those
  cells in both blocks against `grid.txt`. No extraction invented
  beyond naming that test.
- Hflip best → reflection block is a true mirror rendering; the
  "line-for-line identical" transcription was of content, not
  orientation; mirrored-reading seats (151–153) gain priority.
- Scale ratio ≠ 1 with evenly spread diffs → perspective/resampling;
  re-run cell diff after rescaling one block to the other's bbox
  before claiming any cell difference.
- Class-mean split between blocks (e.g. grey class neutral left,
  tinted right) → recolouring; positions from the identity diff
  localise it.

## 7. Next step

1. **Coordinator/owner: archive the image.** Download the original
   from status `2131392651085906022` and save as
   `sources/gemfinderofx-2026-12-11.png` (or `.jpg` as served),
   restoring the md+png pairing every other post has. Until then
   this seat — and any future pixel-level claim about the mirror
   hint — is blocked on a missing file, not on analysis.
2. Add `pip install pillow` + `python3 tools/ci/check_159_mirror.py`
   to the batch-16 CI steps; read output only through §6.
3. If differing cells are found: positions/counts to the batch
   synthesis (seat 160); zoomed per-cell read as the named next
   test. If none: record measured identity and close the asymmetry
   line.

## Candidates checked

0. No candidate was constructed, checked, or printed.

## Hits

0. Puzzle remains NOT SOLVED (150/200 seats before this batch,
cumulative hits 0; batch-16 CI pending, and this seat's pixel diff
is NOT_RUN until the image is archived).
