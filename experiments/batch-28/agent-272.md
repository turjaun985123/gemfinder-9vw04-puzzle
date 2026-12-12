# Agent 272 — Pair->byte encodings (capped, controls)

Status: NOT SOLVED. Hits: 0 (cumulative, unchanged; 270 agents before
this seat). Candidates checked in this seat: 0 locally — checker
written, not run, per brief; CI is the judge.
Checker: `tools/ci/check_272_enc.py` — stdlib only, deterministic,
counts/hits only, hard cap 20,000 oracle checks, never prints a
candidate/scalar/WIF. A hit or relation hit (negated key, same x) is
the harness's bare marker with exit 2.

## Hypothesis

A pair `(letter, digit)` is a 260-symbol alphabet (26×10), so the
natural machine reading of the grid is bytes: each pair becomes one
or two bytes, a 32-byte window / head / tail / whole-stream integer /
hash of that byte stream is the scalar, and the WIF is just its
Base58 spelling. This dissolves the objections that killed character
readings (no lowercase in grid, `0` not in Base58, 36-char mask):
none of them apply to a scalar. What it does *not* dissolve is
authorship: byte packing is a programmer's construction, against the
author's "just your Brian" (2025-01-09), and no hint (rainbow table,
Shanks/BSGS, mirror, skip cipher, grey map) names bytes. Prior is
low; the seat's value is closing the residue prior seats named but
did not enumerate.

## Method

Pre-registered before any run; finite enumeration, not a search
space. Novelty boundary, checked against the record:

- Seat 078 already checked: single-byte mod-256 pair values
  (`pair_a1`, `pack_a/c`, sum, xor, positions), base-B packing for
  B ∈ {26, 27, 36, 100, 256}, hashes of pair-string and mod-256 byte
  representations, sliding 32-byte windows over a1/cyc streams, over
  grey/special/full/reversed/column-major/mirror selectors. None of
  that is re-offered here except where a control selector makes it a
  new scalar (below).
- Seat 078's named gaps, closed here: pair values as **two bytes**
  (16-bit BE/LE, with head/tail readings) and **M/G/N colour
  streams**. Seat 077's named exclusion, closed here:
  **digit-pairs-as-bytes**.
- Seat 078's omitted exact packing, added here: **base 260**. With
  `pack = 26·d + cyc` a bijection onto 0..259, one byte is lossy
  (values 256–259 collide mod 256); base-260 Horner packing is the
  lossless whole-stream reading and was in no prior base set.

Enumeration (fixed order, deterministic):

- **15 byte streams per selector**: u16 BE/LE of `pack`, u16 BE/LE
  of `pair_a1 = 10·a1 + d`, interleaved `[cyc,d]`, `[d,cyc]`,
  `[a1,d]`, BCD digit-pairs at offsets 0/1 (`10·dᵢ + dᵢ₊₁`),
  nibble-packed digit-pairs at offsets 0/1 (`dᵢ<<4 | dᵢ₊₁`), nibble
  pair forms `((cyc&15)<<4)|d` and `(d<<4)|(cyc&15)`, complement
  `255 − (pack mod 256)`, and ASCII pair bytes read directly as a
  scalar (078 hashed the pair string; it never read it as bytes).
- **8 readings per stream**: full-stream BE/LE mod n, head-32 BE/LE,
  tail-32 BE/LE, SHA-256(stream), double SHA-256(stream).
- **+2** base-260 packings (forward / reversed order) per selector.
  Per selector: 15×8 + 2 = **122 offers**.
- **11 selectors**: real O (20 pairs), real special {M,G,N,O} (80),
  real long full / reversed / column-major / mirror (525 each);
  **controls, identical pipeline, reported as separate families**:
  M, G, N (20 pairs each) and shuffled-full + shuffled-O (digits
  shuffled across the grid, seed 272272, letters fixed — the letter
  layer is fixed phase, so digits are the only entropy a shuffle
  can destroy). Main offers: 11 × 122 = **1,342**.
- **Windows**: sliding 32-byte big-endian windows, stride 1, over
  the three 1,050-byte streams (u16be_pack, inter_cyc_d, ascii_pair)
  of the four real long selectors plus shuffled-full as control:
  3 × 5 × 1,019 = **15,285 offers**. (078 windowed only a1/cyc
  single-byte streams; pair-byte windows are new scalars.)

Cap arithmetic, pre-registered: 1,342 + 15,285 = **16,627 offers ≤
20,000 cap**. Dedupe (short-stream head/tail/full collisions) and
invalid scalars (≥ n, possible for raw 32-byte windows) only lower
the checked count; `truncated` must print 0 or the bound reasoning
failed and the run proves nothing about the tail of the enumeration.

## Evidence

- Against: 270 agents, hits 0; grey never beat M/G/N/shuffled
  controls in any scored mechanism (batch-27 state; seat 062's null
  via 077); construction-direction weights leave null leading
  (batches 25–26, judgement). Byte packing adds no entropy: letters
  are known phase, so each pair carries only its digit (~3.32 bits);
  the 20 grey pairs cap at ~66 bits however they are packed, and
  16-bit-per-pair is mostly padding — a shape no hint suggests.
- For, weakly: the pair is the grid's unit (colour is by pair,
  PUZZLE.md), 32 pairs ≈ 32 bytes is the one dimensional coincidence
  byte readings exploit, and the grey-map hint ("which characters to
  take, and in what order", 2026-12-11) is selector-shaped, which
  the O/special selectors here honour. That is enough to enumerate
  once, capped — not enough to extend if it returns clean.
- False-hit probability over ≤16,627 offers is ~16,627/2²⁵⁶,
  negligible; a hit (or relation hit) would be proof, a miss kills
  only the enumeration above.

## Candidates checked

0 checked locally (not run, per instructions). CI will print, per
family (`real_O`, `real_special`, `real_long`, `control_M`,
`control_G`, `control_N`, `control_shuffled`, `windows_real`,
`windows_control_shuffled`) and in total: generated / invalid /
duplicates / truncated / checked / hits / relation_hits, against
the pre-registered offer bound 16,627 and cap 20,000.

## Hits

**0. NOT SOLVED.**

## Verdict

Prepared, unverified. If CI prints hits 0, relation_hits 0,
truncated 0, the pair->byte family as enumerated — 16-bit,
interleaved, BCD, nibble, complement, ASCII-direct, base-260, and
pair-byte windows, over real and M/G/N/shuffled selectors alike —
is closed, and any future byte proposal must name an encoding,
reading, or selector outside this list to be new. A control-family
hit would indicate a checker bug or a construction indifferent to
which colour is "the map", and must not be read as a grey-map
confirmation without owner-directed reproduction. No candidate
material is ever printed; reproduction is private, from the
deterministic generation order plus printed counters.

## Next step

Parent: wire `python3 tools/ci/check_272_enc.py` into the batch-28
CI run (shared files untouched by this seat) and record the printed
counts/hits here. If clean, do not extend this family (no XOR keys,
rotations, or offset constants — author-implausible and unbounded);
the encoding question passes to seats 271/273–279 as rostered.
