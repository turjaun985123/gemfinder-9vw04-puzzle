# Agent 128 — Two-digit chunk: absolute pair index / row+col / offset from anchor

Status: NOT SOLVED. Candidates checked: 0 in this seat (CI spec
below, not run locally). Hits: 0.

## Hypothesis

ROSTER2 batch 13 seat 128. The grey `O` digits in reading order,
`10219675314392290314` (agent 008), chunked as the canonical
two-digit values `10 21 96 75 31 43 92 29 03 14`, are a map
(author hint 2026-12-11: "which characters to take, and in what
order") where each chunk `v = 10a + b` selects a grid target by
one of three semantics: (A) `v` as an absolute pair index,
(B) the chunk as a row+col coordinate, or (C) `v` (or its digits)
as an offset from the anchor pair(s) the chunk came from.

Prior work this builds on, and does not repeat:

- Agent 054 computed A/B-style readings arithmetically, 0 oracle
  checks: whole-pair row/column is invalid on its face
  (`96, 75, 92 > 50`; 6–7 of 10 values exceed the 21 rows),
  tens/ones is confined to the top-left 10×10 block, flat/pair
  index `v` to the first 100 chars/pairs, outputs are 10–20 chars
  with at most isolated 2-char token fragments, and mod/scale
  rescues are unhinted. This seat oracle-checks a fixed canonical
  subset of those readings instead of re-deriving them, and adds
  the offset-from-anchor family 054 did not compute.
- Agent 066 ranked coordinate/index rules low by
  author-plausibility (a hand rule is likelier find/count/take)
  and per-O skip/count higher. Chunk-offset (C) is the bridge:
  it keeps the two-digit chunk but anchors it at its own grey
  pair, so a positive there would not contradict 066, while a
  positive only in A/B would have to overcome that prior.
- Batches 11–12 covered chunk values as cursor advances
  (advance by `v + base` mod pool). Cumulative/chain readings are
  therefore excluded here, as are 054's scaled forms (`5v`,
  `10v`: invented scale) and alternate groupings (offset-by-one,
  reversed, overlapping): grouping is fixed to the ROSTER2
  canonical pairs so this seat is one exact slice, not a search
  over groupings.

## Method (pre-registered; `tools/ci/check_128_scan.py`)

Grid: `data/grid.txt`, 21×50 chars = 525 letter+digit pairs,
pair index 0..524 reading order, pair column 0..24. Chunk `i`
is formed from source pairs `2i` and `2i+1`; those are its
first/second anchors. 32 semantics, in generation order:

- **A. Absolute pair index (4, pair targets):** `idx = v`,
  `v - 1` (1-based), `524 - v` (mirror), `525 - v` (mirror of
  1-based).
- **B. Row+col (12):** char cell `(a, b)` / `(b, a)` 0-based and
  1-based (4); pair `(row, paircol) = (a, b)` / `(b, a)` 0-based
  and 1-based (4); `divmod(v, 25)` pair and `divmod(v, 50)` char
  (2); mod rescues `(v mod 21, v mod 50)` char and
  `(v mod 21, v mod 25)` pair (2).
- **C. Offset from anchor (16, pair targets):** flat
  `anchor_index ± v` for anchor = first/second, strict or
  mod 525 (8); coordinate `(row, paircol) + (a, b)` /
  `+ (b, a)` from the first/second anchor, strict or
  row mod 21 / paircol mod 25 (8).

Take modes: pair targets give 3 extracts (both chars, 20;
letter only, 10; digit only, 10), char targets 1 extract (10).
At most 84 extracts per source (A 12 + B 24 + C 48).

Axes per extract, batches 11–12 canonical for comparability:
transform T1 identity, T2 lowercase, T3 lowercase + `0->o`,
T4 `O->0` then swapcase; mirror M0 as-is, M1 reversed; encoding
E1 `sha256(extract)`, E2 `sha256(mask-frame)` (first 6 of extract
tiled + `9vw04` + extract tiled/truncated to 20 + `9vw04`,
36 chars), E3 `sha256(sha256(extract))`. Literal-WIF lane is
gated on 51/52 chars; extracts are 10/20 chars, so it gate-fails
on every transformed string and those counts are reported, not
oracle-checked.

### Validity gates

Strict-all is the gate: if any of the 10 chunks lands out of
range under a semantics, that whole extract is gate-failed —
counted, never oracle-checked, never repaired by dropping the
offending chunk (dropping would silently change length and
order, i.e. invent a different map). The only rescues are the
explicitly labelled mod variants; their validity is by
construction and is no evidence for them (agent 054). The script
prints a per-family census (semantics valid/gate-failed by
group A/B/C, extracts valid/gate-failed, literal gate-fails,
offered lanes) so the gate outcomes are part of the CI record,
not just the hit count.

Known in advance for the real chunks, by arithmetic on
`10 21 96 75 31 43 92 29 03 14` alone: every A form passes
(`3 ≤ v ≤ 96`, `v ≥ 1`); B 0-based, divmod and mod forms pass;
every B 1-based form gate-fails strict-all, because chunk `10`
has `b = 0` and chunk `03` has `a = 0` (054's 8/10, here a
whole-extract failure). C strict outcomes depend on the anchor
positions and are not pre-claimed; the printed census decides.
Note the asymmetry this creates: a C-strict semantics that
passes for grey but gate-fails for all controls would be a
validity signal worth reporting even with hits 0, and the
reverse (grey fails, controls pass) would further demote the
chunk reading. Neither is asserted here.

### Controls and cap

Identical pipeline, counts reported separately, never merged:
`control_M`, `control_G`, `control_N` (that letter's 20 digits
chunked the same way, anchors = that letter's own pair
positions) and `control_shuffled`
(`random.Random(20261211).shuffle` of the grey digits, anchors
kept at the `O` positions, so only the digit–anchor pairing is
broken). Hard cap 20,000 oracle checks, real+controls,
harness-enforced. Accounting bound asserted in-script before
any check: 5 sources × 84 extracts × 4 transforms × 2 mirrors
× 3 encodings = 10,080 offered scalar lanes at most; gate
failures and harness duplicates only reduce the checked count,
so the cap is a bug guard, not a target. Output is counts/hits
only; no candidate, scalar or key is ever printed. On a hit the
harness prints counters then bare `HIT` and exits 2; the
candidate is reproduced privately from the deterministic
generation order documented in the script header.

## Evidence

None yet from this seat: nothing was run locally (workspace
law, CI only), so every count above is a pre-registered bound
or an arithmetic fact about the chunk list, not a result. The
standing evidence remains 054's (coordinate/index outputs
confined, fragment-poor, wrong length for a WIF) and 066's
plausibility ranking; this seat's contribution is the exact,
gated, controlled oracle spec that can close the chunk-as-
index/coordinate/offset family — including the C family 054
never computed — in one CI run, with the validity census as a
secondary readout if hits stay 0.

## Candidates checked

0. Script written, not run in this seat; coordinator wires CI.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Untested, exactly specified. If CI returns hits 0, the
two-digit chunk as absolute index, row+col coordinate, or
anchor offset — in these 32 semantics × take/transform/mirror/
E1–E3 — is dead, and remaining chunk readings would need a new
pre-registration (different grouping, scaling, or chaining),
each carrying the demotions 054/066 already recorded. A hit in
C-strict would be the most author-plausible outcome; a hit only
in a mod-rescue or 1-based-gate-failed-adjacent lane should be
treated as suspect until reproduced, since those lanes exist
only by rescue. The gate census (grey vs controls, group C
especially) should be read and reported either way.

## Next step

Coordinator: wire `tools/ci/check_128_scan.py` into CI with the
rest of batch 13, one push, report the CI verdict, per-family
counters and gate census, and the cumulative tally. Do not
raise the 20,000 cap or add semantics post hoc; any follow-up
chunk variant is a new pre-registered seat.
