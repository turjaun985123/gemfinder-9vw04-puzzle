# Agent 077 — Colour-sequence maps, joint CI set

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0.**
Per seat instructions the checker was written but **not run locally**;
all counts below are pre-dedup combinatorial bounds, and the hit count
is whatever CI prints. No candidate string or scalar is printed by the
checker — counts/hits only.

Checker: `tools/ci/check_077_colours.py` (cap 20,000 scalar checks).

## Hypothesis

Joint version of agents 058/062: instead of grey alone (058) or each
colour scored separately as a control (062), enumerate the whole
family at once — every colour sequence (`M`/`G` blue, `N` lavender,
`O` grey; 20 digits each, extracted from `data/grid.txt` and asserted
against the known sequences) as a map into every other sequence and
into the grid, the 80-digit combined forms, and all sort orders —
then push every resulting string through fixed hash/scalar stages to
the pubkey oracle in `tools/verify.py`. A shuffled-digit control runs
the identical pipeline, so any future claim can be judged against the
null 062 established (grey was not special: token bigrams M 3, G 2,
N 2, O 0; Base58 90.0–93.1% for all).

## Method — base-string families (pre-dedup, per side)

| Family | Construction | Count |
|---|---|---:|
| F1 raw/concat/interleave | 4 singles; ordered concatenations and occurrence-interleaves of 2/3/4 sequences (12+24+24 each) | 124 |
| F2 selector→target index | 16 ordered selector/target pairs (incl. self) × 6: `T[d]`, `T[d-1 mod 20]`, `T[19-d]`, two-digit pairs `T[v mod 20]`, cumulative-sum index, `T[(i+d) mod 20]` | 96 |
| F3 sort orders | 16 pairs × 4 orders (stable asc/desc, asc/desc with reverse ties) applied to target digits | 64 |
| F4 colour-select | per selector: `d mod 3` over all 6 orders of the other colours × same-index/advancing pointer (48), plus `d mod 4` over all 24 colour orders, same-index (96) | 144 |
| F5 map into grid | 4 colours × 14 variants: row `C-L0`/`C-R0`, flat offset `±d` letter/digit/pair, `cycle[d]`/`cycle[d-1]`, column `±d` letter, row char shift `±d` (offsets wrap mod 525; real offsets are all in bounds per 062, so wrap only affects the control) | 56 |
| F6 80-digit combined | 48 forms (24 concat + 24 interleave orders) × 4 self-maps (`form[d]`, pair `v mod 80`, sort asc/desc) = 192; tiled single-colour sort keys 4 colours × 4 orders × 2 canonical forms = 32; F5 outputs combined concatenated/interleaved 14 × 2 = 28 | 252 |
| F7 special-pair sorts | 80 special pairs sorted by digit (4 orders) × letters/digits/pairs = 12; colour-rotation-then-digit (4 × asc/desc) × letters/digits = 16 | 28 |
| **Total** | | **764** |

## Hash/scalar stages (≤12 per string)

1. `sha256(s)`, 2. double-`sha256(s)`, 3. `sha256(reverse(s))`,
4. `sha256(lower(s))`, 5. `sha256("9vw04"+s)`, 6. `sha256(s+"9vw04")`,
7. UTF-8 bytes as big-endian integer mod group order,
8. digits-only integer, 9. digits-only reversed integer,
10. `sha256(digits-only)`, and for ≥64-char all-hex strings
11. first-64-hex and 12. last-64-hex as integers. Scalars are
deduped per side before checking; 0/out-of-range values are skipped.
Checking uses a Jacobian EC implementation self-tested in-script
against `verify.pubkey_compressed` (privkeys 1, 2, 12345) before the
scan, since the oracle's affine version is too slow for ~10k checks.

## Cap arithmetic

764 strings/side × ≤12 stages = ≤9,168 scalar checks/side worst case
(before dedup), under the 10,000/side cap; real + control ≤18,336
worst case, under the 20,000 total cap. The cap in code is a guard;
`truncated` should print 0, and if it does not, the family counts
printed by CI show where the bound reasoning failed.

## Controls

One shuffled replicate: each colour's 20 digits shuffled independently
(`random.Random(77077)`), anchors/grid unchanged, identical families
and stages. Known non-independence: sort-of-own-digits and other
multiset-only outputs are invariant under shuffling, so those strings
coincide between sides; the control is a null for order-sensitive
mechanisms, not for multiset ones. Expected hits: 0 on both sides; a
control hit would indicate a checker bug, not a solution.

## Evidence / limits

- Nothing here is WIF-shaped (lengths 10–160, digits/uppercase, `0`
  present); the hash/scalar stage is the only bridge to a key, and it
  is a brainwallet-style assumption the author hint does not state.
  A CI hit would be decisive; a miss only closes this enumerated set.
- 058's structural objections stand and are inherited: single-digit
  indexing never reaches positions 10–19 of a 20-long target, grey
  has no `8`, sort tie groups are convention (all four conventions
  enumerated here), and equal length 20 is an artefact of
  525 = 20×26 + 5, not designed alignment.
- 062's null stands: isolated `VW` bigrams / Base58-clean outputs
  from these mechanisms are generic for every colour and are not
  scored or reported here at all — only oracle hits count.
- Excluded, deliberately: `d mod 4` advancing-pointer colour-select,
  digit-pairs-as-bytes encodings, letter-valued colour-select
  outputs, and any mechanism needing a convention not listed above.
  Each exclusion is a place a real construction could still hide.

## Candidates checked / Hits

0 checked locally (not run, per instructions); CI will print
`real_checked`, `control_checked`, `real_hits`, `control_hits`,
`total_checked`, `cap_total=20000`. Hits so far: **0. NOT SOLVED.**

## Verdict

Prepared, unverified. This seat's value is closure: if CI prints
`real_hits=0` with `truncated=0`, the joint colour-map family above
(all colours, all orders, combined 80, grid targets, 12 scalar
stages) is closed in one run, with a shuffled null beside it — and
future grey-map proposals must name a mechanism outside F1–F7 or a
stage outside 1–12 to be new. If `real_hits>0`, the checker prints
only the count; recovering the candidate requires a separate,
owner-directed step, never a committed WIF.

## Next

- Run `tools/ci/check_077_colours.py` in CI and record the printed
  counts/hits here.
- Only reopen colour-sequence maps with a mechanism/stage outside
  the enumerated set, judged against the shuffled control.
