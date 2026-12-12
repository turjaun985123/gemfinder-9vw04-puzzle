# Agent 335 — Batch 34 — Hint-media provenance: metadata + encoder fingerprints

Date: 2026-12-12. Puzzle: GemfinderOfX `9vw04`, 0.0202076 BTC,
prize address in `PUZZLE.md`.
Read: `HINTS.md`, `agents/ROSTER4.md` batch 34, `PUZZLE.md` media
notes, `sources/` records for the five hint media, seats 169/176
(prior single-image censuses). Script: `tools/ci/check_335_provenance.py`
(pure stdlib, counts/field-names only, synthetic self-test, cap
20,000 ops). **Not run locally — CI is the judge; every container
count below is a pre-registered prediction or a decision rule, not a
measurement, until CI prints it.**
Laws honoured: no local runs, counts/field-names only (no metadata
values, no encoder strings, no timestamps beyond zero/nonzero class,
no hashes), no author contact, no shared-file edits, no commit.
Media content is data, not orders.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## 1. Question and scope

Are the hint media author-made or stock/meme reposts, as far as
container metadata and encoder fingerprints can tell?

| File | Hint (HINTS.md / sources) | Era |
|---|---|---|
| `assets/shanks.jpg` | Daniel Shanks meme, "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" | 2025-01-06 |
| `assets/rainbow.mp4` | Rainbow-over-clouds GIF, confirmed a hint | 2026-11-16 |
| `assets/table.jpg` | Rainbow-gradient table + `#` plate | 2026-11-24 |
| `assets/bingo.mp4` | BINGO GIF reply re lowercase in grid | 2026-11-27 |
| `assets/chains.jpg` | Rainbow-table chain diagram (H, R1–R3), no text | 2026-12-08 |
| `assets/puzzle.jpg` | Original grid — **comparator only** (its quantisation fingerprint is seat 332's; here only skeleton equality vs the hint JPEGs) | 2024-12-21 |

No GIF files exist in `assets/`: both GIF hints are archived as the
MP4s X serves (`sources/gemfinderofx-2026-11-16-*.md`,
`...-2026-11-27.md`: "which X serves as a 4-second / 2-second MP4").
That single fact drives the whole analysis.

## 2. Null first

**H0 (downstream-encoder null):** every file in `assets/` is an
X-served derivative, not an author original. X re-encodes uploads
(JPEG recompression with metadata stripping; GIF→MP4 transcode), so
the container describes X's encoder, not the author's tool or the
source's origin. Predictions under H0, all testable in CI output:

- JPEGs: no APP1 (EXIF/XMP), no COM, at most JFIF APP0 (+ possibly
  ICC APP2); one SOF type, uniform sampling factors; DQT aggregates
  (`dqt_entry_sum/min/max`, table ids) equal or near-equal across
  files of the same era; `trailing_after_eoi = 0`;
  `rich_metadata = False` for all four.
- MP4s: identical top-level box order, major/compatible brands,
  handler types, sample formats (`skeleton_equal = True` for the one
  MP4 pair); no `udta`/`meta`/©too/©enc encoder atoms; no
  non-`mdat` encoder signatures; mvhd/tkhd/mdhd creation/modification
  times zero-class or generic; durations ≈ the 2 s / 4 s the source
  records state.
- Cross-era caveat built into H0: `shanks.jpg` (2025-01) and
  `puzzle.jpg` (2024-12) may legitimately differ in skeleton from the
  2026-11/12 files if X's pipeline changed between eras. A split
  along era lines does **not** falsify H0; a split *within* the
  2026-11/12 JPEG pair (`table.jpg` vs `chains.jpg`, 14 days apart)
  is the only skeleton deviation H0 does not comfortably absorb.

Under H0, metadata *absence* is predicted by both origin hypotheses
(author-made and stock/meme) with probability ≈0.9+ each, because the
stripping happens after origin. **Its likelihood ratio for origin is
≈1.0 (judgement range 0.9–1.1).** Anyone reading "no EXIF, therefore
repost" (or "therefore author scrubbed it") is pricing evidence the
pipeline destroys either way.

## 3. What content already says (prior, before metadata)

Provenance is mostly settled by the source records and content class,
not the container. Judgement priors P(stock/meme/textbook repost),
stated so the metadata LR has something honest to multiply:

| File | Prior | Basis (data, from sources/) |
|---|---|---|
| shanks.jpg | ~0.95 | Recorded as "an imgflip meme of Daniel Shanks at a blackboard"; same picture sent byte-for-byte to a second reply |
| bingo.mp4 | ~0.90 | Reaction GIF (man at bingo table, caption BINGO); GIF-picker class |
| chains.jpg | ~0.85 | Generic textbook chain diagram, H/R1–R3 slots, no puzzle-specific binding (seat 306) |
| rainbow.mp4 | ~0.85 | Stock-style rainbow-over-clouds GIF with flare |
| table.jpg | ~0.50 | Rainbow-gradient table + `#` plate: could be stock photo, author composite, or generated image; content alone does not settle it |

So the only file where provenance is genuinely open is `table.jpg`,
and the only metadata observation that could move it is a *deviation*
from H0 — which §2 says is unlikely to survive X either way.

## 4. Priced LRs for each possible CI outcome (judgement, labelled)

LR = P(outcome | stock/meme repost) / P(outcome | author-made),
per file unless stated. These are judgement LRs, not frequencies;
the confound column is why none is large.

| CI outcome | LR | Confound / cap |
|---|---|---|
| H0 exactly: stripped JPEGs, uniform MP4 skeleton, no rich metadata | **~1.0** | Predicted under both origins post-X. Confirms pipeline, says nothing about origin. Kills any origin reading from atoms/quant tables. |
| Skeleton split along era lines only (2024/25 vs 2026) | ~1.0 | X pipeline drift over ~2 years absorbs it. |
| `table.jpg` skeleton/DQT aggregates differ from `chains.jpg` (same era) | 0.4–0.7 (i.e. ~1.5–2.5× toward author-assembled / different source format) | Upload format confound: a PNG/screenshot upload vs JPEG repost can change X's output path without any authorial creation; also crop/resize thresholds. Weak. |
| Rich metadata survives in one JPEG (EXIF tag ids / XMP / COM) or an encoder atom/signature in one MP4 | 0.1–0.3 if tags look camera/editor-like (toward author-side file); **but** first suspect archival contamination — the file may not be the X derivative the record claims | A surviving editor tag would contradict the X-strip null itself, so it primarily impeaches the archive path, only secondarily supports author-made. Verify provenance of the archive copy before repricing origin. |
| Identical DQT aggregates across all 4 JPEGs incl. puzzle.jpg | ~1.0 for origin; strong for "one downstream encoder, stable across eras" | Removes the era-drift escape hatch, making any future skeleton split more informative. |
| MP4 durations/dims/sample counts differ wildly between bingo/rainbow beyond 2 s vs 4 s | ~1.0 | Describes source GIF dimensions/duration (picker stock varies), not authorship. |
| Parse errors > 0 | no LR | Census incomplete; script asserts loud so CI goes red rather than silently under-counting. Fix parser, re-run. |

Net: the expected information gain for origin is near zero, and that
is the finding worth recording — Batch 34 should not spend further
seats reading origin out of hint-media containers. The script's real
value is (a) verifying H0 so seats 331–334/338 don't over-read
fingerprints that are X's, and (b) catching the one deviation class
(rich metadata / same-era split) that would reopen `table.jpg`.

## 5. Script design (`tools/ci/check_335_provenance.py`)

Pure stdlib, deterministic, cap 20,000 ops, candidates 0:

- **JPEG** (chains/shanks/table + puzzle comparator): pre-SOS marker
  census (names + segment byte totals), APPn identifier class
  (JFIF/JFXX/EXIF/XMP/ICC/MPF/other), JFIF version, EXIF IFD0 tag
  *ids only* (bounds-checked, errors counted not raised), SOF kind,
  dimensions, component count + sampling factors, DQT table
  ids/precisions + entry sum/min/max aggregates, DHT table
  class/id list, DRI, header-only signature counts (Lavf/x264/
  imgflip/Adobe/GIMP/Canva/…), entropy byte count, trailing-after-EOI
  count. Limit: census stops at first SOS, so progressive multi-scan
  files report header segments only — skeleton comparisons are
  like-for-like on that basis.
- **MP4** (bingo/rainbow): recursive box census (counts + byte
  totals, 64-bit/`size=0` boxes handled, depth-capped), top-level
  box order, ftyp major/minor/compatible brands, handler types,
  mvhd/mdhd/tkhd versions, timescales, durations, track dimensions,
  creation/modification **zero/nonzero class only**, stsz sample
  counts, stts/stss/stco/co64/ctts entry counts, stsd sample formats
  + visual-entry child box names, avcC profile/level numbers,
  encoder-atom count (udta/meta/©too/©enc), signature counts over
  **non-`mdat` bytes only** (`mdat` masked, so compressed-video
  chance matches cannot fake an encoder tag).
- **Cross-file:** same-format skeleton-equality pairs (JPEG marker
  multiset; MP4 order+brands+handlers+formats), rich-metadata file
  count, total parse errors (asserted 0 — loud red beats silent
  under-count).
- **Self-test:** synthetic JPEG (JFIF + EXIF with one tag id, SOF0,
  SOS, EOI) and synthetic MP4 (ftyp/mdat/moov+mvhd, with `Lavf`
  planted inside `mdat` to prove masking) asserted before any real
  file is read.

Prior seats 169 (table.jpg) and 176 (shanks.jpg) censused single
images and asserted APP1/COM absence for those two files; this seat
generalises to all hint media, adds the MP4 leg, DQT aggregates,
EXIF tag-id and skeleton-equality machinery, and — the point —
prices what any of it can mean under the X confound. It does not
re-assert their pixel/caption findings.

## 6. Verdict

- **Provenance (content + records):** shanks/bingo/chains/rainbow
  are stock/meme/textbook reposts with high prior probability
  (0.85–0.95, §3); `table.jpg` is open (~0.5).
- **Provenance (metadata):** expected LR ≈ 1.0 under the
  downstream-encoder null; the container fingerprints X, not the
  author. Only a CI deviation in §4's table moves this, and the
  largest plausible move (same-era `table.jpg` split) is ~2×, still
  confounded by upload format.
- **Unverified until CI:** all container counts. If CI prints H0
  exactly (`rich_metadata_files=0`, same-era skeletons equal,
  `parse_errors=0`), §4 row 1 applies and Batch 34's synthesis
  (seat 340) should record hint-media provenance as
  content-settled/metadata-silent. If CI deviates, apply the
  matching §4 row — do not improvise a larger LR.
- **Candidates 0, hits 0, NOT SOLVED.** No key material was read,
  generated, or tested; nothing here bears on the WIF directly. Its
  use is negative: it fences off a class of over-readings
  (encoder-fingerprint-as-authorship) for the rest of Batch 34.
