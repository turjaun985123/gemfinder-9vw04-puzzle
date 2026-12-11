# Agent 075 — CI grey-map v2: pair-collapse windows, take-d truncations, 36-char preimage hash stage

**Candidates checked in this seat: 0. Hits: 0. NOT SOLVED.**
Per brief the check script was written but **not run locally**; the
counts below are the pre-registered generation bounds, and CI prints
the exact generated/unique/gate-pass/EC-checked/hits per family.
Script: `tools/ci/check_075_greymap2.py` (counts/hits only — no
candidate, preimage, scalar or WIF is ever printed; a hit is reported
by family name only).

## Hypothesis

Three bounded grey-map v2 families left open by batch 07, tested
exactly as enumerated here and nothing else:

1. **Pair-collapse windows** (agent 065): the 525-pair collapse streams
   under formulas A–D are the only pair-collapse sets long enough to
   contain a 52-char window; the token was absent and window-prefix
   counts were chance-level, but no window was ever oracle-checked.
   Stride sampling anchored at the grey (`O`) pair positions is the
   grey-map-flavoured variant of window choice.
2. **Take-`d` truncations** (agent 061): the natural take-`d` lengths
   are 54–144, never 52; every 51/52-char window of those streams is
   the complete truncation family (first/last-52 included), most of
   which die on charset (`O`/`0`) before any EC work.
3. **36-char preimage** (agent 069, strongest shape): the mask
   `[6][9vw04][20][9vw04]` as a hashed preimage, middle 20 = grey
   picks from the batch-06 mechanisms, leading 6 from a bounded
   enumerated source list, scalar = hash of the 36-char string.
   This is the only family where the literal token (with `0`) and
   grid-charset picks are legal as-is.

## Method / enumeration (exact, as coded)

Grid parsed from `data/grid.txt` (21×50, 525 pairs); script asserts
the 20 `O`-pair digits equal `10219675314392290314` and each special
colour occurs 20×. Literal candidates are gated on Base58 charset,
WIF structure (`0x80`, `0x01` suffix for 52-char) and the
double-SHA256 checksum before any EC check; 51-char (uncompressed)
windows are carried in the take-`d` family. EC uses a Jacobian
scalar multiply self-tested in CI against `tools/verify.py`'s
`pubkey_compressed` on 5 scalars before the sweep, so a formula bug
fails loudly instead of producing false negatives. Scalars are
deduplicated across families before EC checking.

### Family 1 — pair_collapse: 5,472 generated

Formulas (agent 065; `a` alphabet index, `c` cycle index in
`TUVWYZROBMJKHLXQNPACDEFGIS`, `d` digit, output `B58[(·) mod 58]`):
A `(a·10+d)`, B `(c·10+d)`, C `(d·26+a)`, D `(d·26+c)`, over all 525
pairs in reading order. Per formula, forward and reversed streams:

- contiguous 52-windows: 474 starts (0–473);
- anchored strides `{2,3,5,7,11,13,21,25,26,50}` × starts
  {20 `O`-pair indices, 0}, indices taken mod 525: 210 per direction.

4 formulas × 2 directions × (474 + 210) = **5,472**. No alphabet
rotation axis (agent 065 showed rotation cannot manufacture the
token or a valid prefix here; adding it would be pure multiplicity).

### Family 2 — take_d: 1,118 generated

Agent 061's streams A–K plus the L letters-half and digits-half
(13 streams; script asserts lengths
`72,72,72,68,72,72,72,72,92,74,54,72,72`). Every 52- and 51-char
window, forward and reversed: (273 + 286) × 2 = **1,118**. This
includes the forced first-52/last-52 truncations agent 061 flagged;
they are expected to die at the charset/checksum gate, and the gate
counts will show it.

### Family 3 — preimage36: ≤ 9,408 generated

Shape `[6][token][20 picks][token]`, asserted length 36.

**20 picks** — 98 generated strings (deduplicated before use) from
the batch-06 mechanisms, bounded subsets as coded:

| Mechanism | Variants | Count |
|---|---|---:|
| 051 row-index | base {0, 1-with-`0=10`} × dir {L,R} × unit {char, pair-letter, pair-digit} | 12 |
| 052 offset-from-`O` | ±`d` × {flat pair L/D, flat char, row-wrap pair L/D, column-wrap pair L/D} | 14 |
| 053 sort key | sets {first-20 letters, first-20 digits, M/G/N digits, grey digits} × {asc,desc} × {take,place} | 24 |
| 054 coordinates | consecutive digit pairs `(d_i, d_{i+1})`: pair L/D both orientations, char both orientations, scaled-row pair L/D | 8 |
| 055 skip walk | streams {flat char, pair-letters, pair-digits} × starts {0, first `O`} × skip {`d`, `d+1`} then take 1 | 12 |
| 057 cycle/alphabet | table {cycle, alphabet} × {`[d]`/`[d−1]`, centre±`d`} | 8 |
| 058 colour sequences | M/G/N × {digit-as-index offset 0/10, own-value sort asc/desc} | 12 |
| 059 chained | index iteration from 0/1, step `i±d_i` walks | 4 |
| baselines | grey digits, reversed grey, first-20 flat chars, last-20 flat chars | 4 |

**6-char sources** — 24 enumerated (deduplicated before use):
hint words `mirror/Mirror/MIRROR`, `shanks/Shanks/SHANKS`, `puzzle`,
`wallet` (8, flagged post hoc — agent 069 found no sourced first-6);
grid-derived first/last 6 flat chars, first/last 6 pair-letters,
first/last 6 pair-digits, first/last 3 `O` pairs concatenated (8);
grey/token/mask-derived grey first-6, grey last-6, reversed-grey
first-6, `******`, `9vw049`, `49vw04`, ` 9vw04`, `9vw04 ` (8).

**Token × hash combos** — 4: literal `9vw04` under SHA-256,
double-SHA-256 and BLAKE2s-256; repaired `9vwo4` under SHA-256 only
(the mask shows the literal token; repair is a flagged extra axis,
kept to one hash to stay in cap). Scalar = hash digest as a
big-endian integer; out-of-range scalars are skipped, not clamped.

≤ 98 picks × 24 sixes × 4 combos = **≤ 9,408** (exact count after
pick/six dedup is printed by CI).

### Cap

5,472 + 1,118 + 9,408 = **≤ 15,998 generated**, under the ~20,000
cap; the script asserts `total_generated <= 20000`. EC checks are
bounded by the preimage family (≤ 9,408, less scalar dedup) plus any
literal gate survivors (expected ≈ 6,590 / 2³² ≈ 0 by checksum
chance — a gate pass without a hit is noise, not signal).

## Candidates checked

0 in this seat (script not run locally, per brief). CI run pending
coordinator push.

## Hits

0 so far; puzzle NOT SOLVED. CI verdict to be recorded by the
coordinator from the script's counts/hits output.

## Verdict (pre-registered interpretation)

- A hit in any family is decisive and is reported by family only;
  the hitting candidate must be recovered privately by the owner
  re-running the enumeration, never committed or printed.
- A clean miss excludes exactly the tuples enumerated above — no
  more. In particular it does not exclude other stride/start rules,
  alphabet rotations, other 6-char sources (agent 069: the first-6
  remains unsourced, and the word list here is post hoc), other
  hashes, or pick mechanisms outside the bounded batch-06 subsets.
- Prior evidence stays as batch 07 left it: 52 never emerges
  naturally from the grey digits (061), pair-collapse token/prefix
  emergence was chance-level (065), and the 36-char preimage is a
  shape worth testing, not evidence (069). This seat spends one
  bounded CI sweep (≤ 15,998) to convert those three open families
  from "untested" to "tested as enumerated"; multiplicity across
  ~16k tuples means only a full pubkey hit counts — gate passes,
  prefixes or fragments emerging inside the sweep earn nothing.

## Next

- Coordinator: push and run `tools/ci/check_075_greymap2.py` in CI;
  record the per-family counts/hits line verbatim in the batch-08
  README.
- If miss: do not widen these axes by shopping (rotations, more
  strides, more sixes) without a new sourced reason — that is the
  multiplicity trap agents 060/065 warned about. The remaining
  principled grey-map routes are the batch-07 top-ranked untested
  mechanisms (next-matching-digit scan, per-`O` skip-`d`-take-next,
  bucket reading), which are other seats' scope.
