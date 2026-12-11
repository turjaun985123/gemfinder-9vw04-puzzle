# Agent 129 — Scan starting points: O anchors, token positions, mirror starts

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **3,024 real encoding offers** and the same through each
of 4 controls (15,120 total, cap 20,000), plus literal-WIF gate attempts.
Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Agent 066 ranked the next-matching-digit scan the most author-plausible
grey-map rule ("which characters to take, and in what order"), with the
start point as one of its few free decisions. Agent 074 then tested
exactly three starts for it: continuous forward from pair 0, continuous
backward from the last pair, and restart-per-anchor (each pick re-seeks
from its own anchor — a different rule, not a start point). If the
author's finger starts somewhere meaningful — at a grey O, at the token,
at the mirrored position the 2026-12-11 mirror image suggests — 074's
canonical starts would miss it while the mechanism itself is right.
This seat isolates that one axis: the scan rule is held fixed, only the
start configuration varies, exhaustively over the three named start
classes. A hit in `real` with no hit in controls identifies both the
scan rule and its start; a clean miss kills these start classes for
these scan variants only.

## Method

`tools/ci/check_129_scan.py`, pure stdlib, `harness.Harness(cap=20000)`,
exit via `harness.run(...)`. Not run locally; CI is the judge.
Counts/hits only in output; no candidate, scalar or key is printed or
recorded anywhere. Grid = 525 pairs in reading order, all movement
wraps mod 525, digit sequence cycles. Grey digits
`10219675314392290314` asserted in-script against the O pairs; O anchors
asserted at flat pair indices `7 + 26k`.

**Start configs (189 per source):**

- **A — anchor starts (80):** each of the source letter's 20 anchors as
  the start of one continuous forward scan; digit sequence rotated to
  start at that anchor's digit, or fixed from digit 0; start pair
  included in the search, or excluded (pointer starts one pair past
  it). 20 × 2 × 2. Note the structural forcing: rotated + included
  next-matching always takes the anchor pair itself first (its digit
  is the first sought digit), so S1/S2 extracts in that quarter begin
  with the anchor letter — counted in the census, not hidden.
- **B — token starts (47):** each V pair (21) and each W pair (21) —
  the uppercase repair of token `9vw04`'s v/w, since the grid has no
  lowercase — plus the mask's token slots as flat pair indices 6 and
  31 (a stated convention, low prior), plus the first pair carrying
  digit 9, digit 0 and digit 4. Forward, fixed digit sequence, start
  included.
- **C — mirror starts (60):** flat mirror (`524 − anchor`), row mirror
  and column mirror of each anchor, scanned backward (mirror reading
  direction), fixed digit sequence, start included. 3 × 20.
- **ref (2):** pair 0 forward and pair 524 backward — 074's two
  continuous starts, kept as reference anchors; overlap with 074 at
  S1/S2 is deliberate and will show as cross-seat duplication, not as
  new coverage.

**Scan variants (4), pointer = current pair index:**

- **S1** next-matching, take letter: advance to the next pair whose
  digit equals the next sequence digit, take its letter, pointer moves
  one step past it.
- **S2** next-matching, take pair: as S1, take letter+digit (pair chars
  in grid order even when scanning backward; char-level mirror reversal
  is batch-16 scope, not this seat).
- **S3** skip-d: move d steps from the pointer, take that pair's
  letter, pointer moves one step past it (d = 0 takes the pointer
  pair).
- **S4** skip-(d+1): move d+1 steps, take letter (skip d, take next —
  agent 066's per-O `+(d+1)` form, here as a continuous walk).

Each config × variant generates one 52-char extract; lengths **20 / 36 /
52** are its nested prefixes (20 = mask middle, 36 = mask length,
52 = compressed-WIF length). Encodings: **E1** `sha256(extract)` at
every length; **E2** `sha256(mask-frame)` at length 20 only (head6
tiled + `9vw04` + extract tiled/truncated to 20 + `9vw04`); literal-WIF
lane gated at length 52, gate failures counted and printed, never
oracle-checked. No transforms (T2–T4) and no E3 in this seat: the axis
under test is the start point, and canonical-start encoding coverage
belongs to 074/121; adding them here would multiply offers without
testing starts any harder.

**Controls, identical pipeline, counts separate, never merged:**
`control_M`, `control_G`, `control_N` (that letter's anchors and digit
sequence; token starts are the same grid positions, mirror starts are
derived from that letter's anchors) and `control_shuffled` (O anchors,
grey digits shuffled, seed 20261211, asserted a permutation).
Deterministic generation order: family `real`, `control_M`,
`control_G`, `control_N`, `control_shuffled`; within a family class
A, B, C, ref in config order, variant S1–S4, length 20/36/52 — a hit
is reproducible privately from the printed counters alone.

**Collapse census:** many starts must produce identical extracts — a
next-matching scan only sees the pointer's position relative to the
next sought digit, so starts inside the same gap collapse. The script
prints, per family/class/variant, generated configs vs unique 52-char
extracts (counts only), so the effective number of distinct scans per
start class is measured rather than assumed; harness `duplicates`
counts the redundant offers. This census is a result in its own right:
if class A collapses to a handful of unique extracts, "which O you
start at" is nearly meaningless for S1/S2 and future seats should not
spend multiplicity on it.

## Evidence

- Start point is a named free decision of the leading mechanism
  (agent 066, mechanism #1 / spec A) and 074 enumerated only
  pair-0 / last-pair / restart-per-anchor starts; continuous scans
  from individual anchors, token positions and mirror positions are
  outside that enumeration. Restart-per-anchor (074) is not a start
  variant of the continuous scan and does not cover class A.
- Expected CI accounting per source: 189 configs × 4 variants = 756
  extracts; offers = 756 × (3 lengths E1 + 1 E2) = **3,024**; × 5
  sources = **15,120** encoding offers under the 20,000 cap, so
  `truncated` must be 0. Literal-WIF gate attempts 756 per source
  (3,780 total), valid expected 0 (a valid frame+checksum is a ~2^-40
  event per string, agent 060; S1/S3/S4 letter extracts also fail
  Base58/prefix gates structurally in most cases). `checked` will be
  below 15,120 by the duplicate count — that gap is the collapse
  measurement, not an error.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions, census and counts are unverified until CI.
- Parallel batch-13 seats (121–128) cover scan direction, take
  semantics, skip semantics, wrap semantics, bucket/window/chunk
  readings; this seat's overlap with them is limited to the shared
  S1–S4 rules at different starts, and its ref configs deliberately
  duplicate 074. No claim is made that S3/S4 continuous walks are
  globally untested (cf. agent 055) — the new axis here is the start.

## Candidates checked

0 locally. Expected pending CI: 3,024 real encoding offers
(+756 literal-WIF gate attempts), and the same through each of the
4 controls (15,120 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the scan rule plus its start class; hits 0 everywhere kills
exactly these start classes (anchor / token / mirror / ref, as defined
above) under S1–S4 with E1/E2/literal encodings — not the
next-matching mechanism at other starts, transforms or encodings.
Either way the unique-extract census settles how much the start point
can matter at all for each scan variant, which bounds every future
start-point variant's multiplicity.

## Next step

Coordinator wires `check_129_scan.py` into CI with the other batch-13
seats (one push per batch), reports per-family counts, the
unique-extract census, literal gate-failure counts and hits verbatim,
plus the CI verdict and cumulative tally. Seat 130 (scan synthesis)
should consume the census: start classes that collapse to few unique
extracts are closed as an axis; any class with many unique extracts
and a control-beating signal is the only start family worth a
transform/encoding follow-up.
