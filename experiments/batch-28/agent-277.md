# Agent 277 — Coordinate encodings: (row, col) streams

Status: NOT SOLVED. Candidates checked in this seat: 0 (checker
written, not run locally, per laws). Hits: 0 (cumulative 270 seats).

## Hypothesis

The data is not the characters at picked cells, nor digit values used
as coordinates to pick cells, but the **coordinates of the selected
cells themselves**, read as a stream and encoded into a scalar:
positions of the grey `O` pairs (the 2026-12-11 hint: grey numbers
are "a map. They tell you which characters to take, and in what
order"), of the token symbols `9 v w 0 4` (uppercase `V`/`W` in-grid),
or of any symbol class, spelled as `(row,col)` pairs — decimal/hex
concatenation, byte stream, base-B packing, battleship
(row-letter + column), spreadsheet (column-letter + row),
letter-pair (Polybius-shaped), base58-char mapping, or a brainwallet
hash of a separator spelling. Length/charset/token objections that
killed character readings do not apply to a scalar encoding.

Prior is **low**, stated up front: no author hint mentions
coordinates, battleship, spreadsheet or Polybius forms; the rainbow /
BSGS / mirror hints give this family no support beyond the mirrored
variants the mirror hint weakly licences. This seat is a cheap,
finite closure of the encoding-zoo cell, not a favoured lane.

Not re-run (duplicates, named so a null is not double-counted):

- Digit values **as** coordinates/index picking cells: seats
  054 (grey pairs), 128 (two-digit chunks), 227 (chunk-as-coordinate
  on transposed/char grids) — dead, ranges confined or invalid.
- Letter-position values (A1Z26 / cycle index) of selected pairs as
  scalars/hashes: seat 078 — a different value stream (what the
  letter *is*, not *where* it sits).
- Mirror/dihedral transforms of pair coordinates used for
  extraction: seat 158 family. Here mirroring only re-spells the
  coordinate stream; no character is extracted.

## Method

Pre-registered in `tools/ci/check_277_enc.py` (CI only, cap 20,000,
counts/hits only via `tools/ci/harness.py`; no stream, string,
scalar or key printed; bare `HIT`/`RELATION_HIT` on a hit).

**Selectors (53)** — item = (row 0–20, paircol 0–24, charcol 0–49):

| Family | Selectors | Length |
|---|---|---|
| `real_O` (grey) | 1 | 20 |
| `control_M` / `control_G` / `control_N` | 3 | 20 each |
| `letter_other` (remaining 22 letters, incl. `V`,`W`) | 22 | 20–21 |
| `digit_token` (`9`,`0`,`4` positions) | 3 | ~52 each |
| `digit_other` (remaining 7 digits) | 7 | ~52 each |
| `special_union` {M,G,N,O} | 1 | 80 |
| `control_shuffled_order` (O coordinates permuted, seeds 27701–27708) | 8 | 20 |
| `control_shuffled_select` (20 random pair positions, sampled order, seeds 27711–27718) | 8 | 20 |

Controls run the identical pipeline and are reported as separate
families, never merged with the real family.

**Coordinate variants (11 per selector):** `(row,paircol)`, swapped,
both 1-based, row-mirrored, col-mirrored, both-mirrored,
`(row,charcol)`, swapped char, and reversed order of the first two.

**Encodings (≤25 scalars per variant):** unpadded / pad-2 decimal
concatenation parsed as decimal, pad-2 parsed as hex (all mod n);
flat value byte stream BE/LE; base-{21,25,50,100} Horner packing
mod n; SHA256 and SHA256d of six spellings (`r,c;r,c`, `(r,c)(r,c)`,
space-flat, comma-flat, unpadded, pad-2); SHA256 of battleship,
spreadsheet and letter-pair spellings where the alphabet range
closes (no modulus rescue — the form is skipped, not wrapped);
SHA256 of the base58-char mapping of flat values.

**Extras (≤15 per selector):** flat pair-index stream
(`row*25+paircol`: pad-3 decimal/hex, base-525/base-26 packing,
byte BE/LE, comma/space/base58 hash spellings) and signed delta
streams in both orientations (hash spelling, shifted byte stream,
shifted pad-2 decimal).

## Evidence

- **Structural near-emptiness of letter coordinates.** The letter
  layer is one fixed 26-cycle contiguous across rows (batch 01), so
  every letter class — grey `O` included — sits at flat pair indices
  forming an arithmetic progression with step exactly 26 (asserted
  in the checker for all 26 letters; CI verifies). Its `(row,col)`
  stream therefore encodes only the starting offset: ~5 bits of
  choice, fully determined by which letter was picked. The same
  holds for the M/G/N controls and, with period 26, the special
  union. If the author had encoded letter coordinates, the "key"
  would be one of 26 near-identical structured streams — possible
  only as a deliberate trivial-key construction, for which there is
  no hint evidence.
- **Digit positions are the only information-bearing coordinate
  stream** in this seat: where `9`/`0`/`4` (or any digit) fall is a
  re-encoding of the digit sequence itself, so this sub-family is
  a genuine alternate spelling of digit-stream data (cf. seat 271),
  not a constant. It is included at full variant/encoding width.
- **Shuffled controls** break the progression/order while holding
  length and pipeline fixed; they exist so a CI hit in a control
  family would be recognised as family-size noise / a pipeline bug
  rather than evidence for grey, and so the real-vs-control counts
  are comparable. With ≤15,370 offers the false-hit probability is
  ~15,370/2^256, negligible either way.
- **Hint cross-check:** grey-map hint supports selection+order, not
  coordinate encoding; mirror hint licences the mirrored spellings
  only; rainbow-table/BSGS hints are silent here; "no software, just
  your Brian" argues against hash-of-spelling lanes generally.
  Nothing in batches 21–27 (MITM readiness, fragment census, grey
  residual, generator, construction simulations, surface) raises
  this family's prior; batch 25/26 verdicts (key-first and
  puzzle-first both strained, null leading) apply unchanged.

## Candidates

- Generated (offer bound, by construction): 53 selectors ×
  (11 variants × ≤25 + ≤15 extras) = **≤15,370 offers**, under the
  20,000 cap; duplicates (e.g. base-256-equivalent packings are
  excluded by design; reversed/mirrored collisions across selectors)
  dedupe in the harness and are counted there.
- Checked in this seat: **0** (no local run, per laws).
- Truncated: must be 0 in CI (bound asserted in-script).

## Hits

**0.** Cumulative programme hits remain 0 through 270 seats; this
seat's verdict is pending CI.

## Verdict

Pre-registered, implemented, **unverified** — CI is the judge.
Expected outcome on the evidence above is a clean null that closes
the coordinate-stream cell of the encoding zoo for the enumerated
space. A hit in `real_O`/`digit_token` would be a solve (harness
parity-confirmed); a hit only in a control/shuffled family would
indict the pipeline, not crown the control. The structural argument
already closes letter-coordinate streams as an *information* channel
regardless of the CI result; CI closes them as a *trivial-key*
channel too.

## Next

Parent: wire `python3 tools/ci/check_277_enc.py` into the batch-28
CI push, report generated/unique/checked/truncated/hits per family,
then remove the step after green (batch convention). If clean: no
follow-up in this family except the named gaps — pixel coordinates
from the image itself (seat 274 stego / seat 235 layout territory)
and coordinate streams of *extracted* sequences (grey-map picks'
coordinates, which depend on a pick semantics batches 06–07/23 left
unproven). No author contact.
