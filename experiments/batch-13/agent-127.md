# Agent 127 — Per-O local-window selection: digit as absolute index in row / 26-cycle block / colour class

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **2,688 real encoding offers** and the same through
each of 4 controls (13,440 offers total, cap 20,000). Hits: **0
pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Author (2026-12-11): "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order" (`HINTS.md`). This seat (ROSTER2 batch 13) tests the
absolute-index reading of that map at local scale: each grey `O`
pair's digit `d` (grey sequence `10219675314392290314`, agent 008)
is a **position inside a local window** — the anchor's grid row, the
26-pair letter-cycle block containing the anchor, or a colour-class
list — and the character/pair at that position is taken, in anchor
reading order over the 20 `O` pairs. This is distinct from the
offset reading (agent 052: pair at anchor ± `d`), the cumulative
cursor walk (batches 11–12 cross-product), and the skip/count
reading (agent 066 #2): here `d` names a slot in a fixed local
frame, so the same digit in the same frame always takes the same
slot. It is a one-sentence, by-eye rule ("in this row / block /
colour list, take number `d`"), matching agent 066's author profile,
and the 20-char letter/digit extract fits the mask example's
20-char middle segment (`******9vw04` + 20 + `9vw04`) without
invention. A hit in `real` identifies the exact window/index/take/
transform/mirror/encoding variant from the deterministic generation
order plus printed counters; a clean miss kills exactly the variant
set below, not the grey-map lead.

## Method

`tools/ci/check_127_scan.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere. Variants are fixed
in the script docstring before any run — no variant shopping after
CI. Script asserts (CI-verified, not locally): grid 21×50, 525
pairs, pair letters follow the 26-cycle
`TUVWYZROBMJKHLXQNPACDEFGIS` by flat index, 20 anchors per source
letter, grey digits exact, colour-class sizes, window lengths via
position bounds, and the per-family accounting below.

- **Anchors:** the 20 `O` pairs in reading order, each supplying its
  flat index (row/block windows) and digit `d`.
- **Windows** (element lists; pair windows hold 2-char pair strings):
  `row_pair` = 25 pairs of the anchor's row; `row_char` = 50
  characters of the anchor's row; `block_cycle` = cycle-aligned
  26 pairs `[26t, 26t+25]` containing the anchor (one full letter
  cycle); `block_anchor_fwd` = 26 pairs starting at the anchor,
  wrapping mod 525; `block_anchor_back` = 26 pairs ending at the
  anchor, wrapping mod 525; `colour_white` (445 pairs),
  `colour_blue` (40, `M`/`G`), `colour_lavender` (20, `N`),
  `colour_grey` (20, `O` — the real family's own class; the M/G/N
  controls' own-class lanes are `colour_blue`/`colour_lavender`
  inside the same axis), `colour_special` (80, all non-white).
  Colour is a pure function of letter (agent 008), so membership
  needs no image data. Colour windows are global lists — the anchor
  supplies only its digit; row/block windows are anchor-local.
- **Index rules** (window length `L`): `idx0` = position `d`
  (0-based from start); `idx1` = `d-1`, with `0 -> 9` (1-based,
  0=10 rescue); `end0` = `L-1-d` (0-based from end, mirror
  reading); `end1` = `L-d`, with `0 -> L-10` (1-based from end,
  0=10 rescue). `idx0`/`end0` treat the two grey `0`s as ordinary;
  `idx1`/`end1` carry agent 066's zero-rescue demotion and are
  included only to close the base axis.
- **Take rules:** `letter` / `digit` / `pair` from the selected
  pair (extract 20 or 40 chars); `char` only for `row_char`
  (20 chars).
- **Transform / mirror / encoding** (canonical ROSTER2 batches
  11–12 semantics): T1 identity; T2 lowercase; T3 lowercase +
  `0->o`; T4 `O->0` first, then swapcase. M0 as-is; M1 reversed.
  E1 `sha256(extract)`; E2 `sha256(mask-frame)` where mask-frame =
  extract tiled/truncated to 6 + `9vw04` + extract tiled/truncated
  to 20 + `9vw04` (36 chars); E3 `sha256(sha256(extract))`. Plus
  the literal-WIF lane whenever a shaped string is 51/52 chars —
  extracts here are 20/40 chars, so it gate-fails on every shaped
  string and that count is printed per family. Note E2 on a 40-char
  pair extract truncates the middle to its first 20 chars; that
  lane is a length completion, weaker than E2 on a native 20-char
  extract, and a hit there would need the completion justified.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: `control_M`, `control_G`,
`control_N` (that letter's 20 pairs as anchors, grid digits,
row/block windows following those anchors) and `control_shuffled`
(`O` anchors, grey digits shuffled by `random.Random(20261211)`,
asserted a permutation — separates digit order from `O` window
geometry). Deterministic generation order: family `real`,
`control_M`, `control_G`, `control_N`, `control_shuffled`; within a
family window spec in the order listed above, then index rule
`idx0/idx1/end0/end1`, take, transform T1–T4, mirror M0/M1,
encoding E1–E3, literal-WIF gate per shaped string before its
encodings. Hard cap 20,000 oracle checks (real+controls).

## Evidence

- **Expected CI accounting per family** (asserted in-script):
  28 window/take specs (row_pair 3 + row_char 1 + 3 block windows
  × 3 + 5 colour windows × 3) × 4 index rules = 112 extracts;
  × 4 transforms × 2 mirrors = 896 shaped strings; × E1–E3 =
  2,688 encoding offers; 896 literal-WIF gate failures, 0 literal
  offers. Five families = 13,440 offers < 20,000 cap, so
  `truncated` must be 0. `checked` will be offers minus
  `duplicates` (expected: degenerate lanes below, coinciding
  transforms/mirrors) minus any `invalid`; duplicates are not a
  signal. The signal is only `hits`.
- **Structural collapses** (derived from the documented cycle, not
  from computed extracts; no extract is recorded in this seat):
  - `block_cycle` letter lane is anchor-independent: the window is
    the cycle in order, so the letter taken is a function of `d`
    and index rule only (`cycle[d]` family, agent 057 overlap).
    Its digit/pair lanes do vary per anchor, via the digit paired
    with that cycle letter in the anchor's block.
  - `block_anchor_fwd`/`block_anchor_back` at `idx0` select the
    pair at anchor `+d` / anchor `d-25` — agent 052's offset
    family. Included to close the block-alignment axis, overlap
    labelled; the E1–E3 oracle lane over them is what is new here.
  - `row_pair`/`row_char` at `idx0`/`end0` overlap agent 051's
    same-row column extracts, which were analysed for token
    fragments with 0 oracle checks; again the shaped E1–E3 oracle
    lane plus controls is the new part. `colour_*` indexing
    overlaps agent 058's digit-indexes-M/G/N analysis (0 oracle
    checks); blue-combined, white, grey-self and special classes
    and the oracle lane are new.
  - Colour letter lanes are degenerate by construction:
    `colour_grey` letters are constant `O`, `colour_lavender`
    constant `N`, `colour_blue` only `M`/`G`, `colour_special`
    only `M`/`G`/`N`/`O` — no `V`/`W` is reachable there; only
    their digit/pair lanes carry information. Row/block letter
    lanes can reach `V`/`W`.
  - Reachability ceiling: `d <= 9`, so index rules touch only the
    first 10 or last 10 positions of any window. Row-pair
    positions 10–14, block positions 10–15, and almost all of
    `colour_white` are unreachable under every rule; a repeated
    digit in a colour window re-takes the identical element, and
    with no `8` in grey, position 8 is never taken by `idx0` in
    the real family. If the author's frame were a colour class,
    most of the class would be decoration — a prior against the
    colour lanes, recorded before CI.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 2,688 real encoding offers
(+896 literal-WIF gate failures), and the same through each of the
4 controls (13,440 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
names the exact local-window variant; hits 0 everywhere kills
exactly this set — absolute digit index within row / cycle-aligned
or anchor-aligned 26-block / colour class, 4 index rules, letter/
digit/pair/char takes, T1–T4 × M0/M1 × E1–E3 — and nothing
broader (next-matching scan, skip-d, take-d runs and the other
batch-13 semantics are separate seats).

## Next step

Coordinator wires `check_127_scan.py` into CI with the other
batch-13 seats (one push per batch; this seat edited no shared
files), reports the per-family counts, literal gate-failure counts
and hits verbatim, plus the CI verdict and cumulative tally. If
hits are 0, do not re-run this variant set under renamed axes; the
remaining local-window question would be frames not in this seat
(column windows, diagonal windows), which need their own
pre-registration rather than an extension of this one.
