# Agent 139 — Controls separation test: frame pipeline, grey vs M/G/N/shuffled

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per
law). Expected in CI: **720 frame offers** (144 per source × 5
sources), hard cap 20,000. Hits: **0 pending CI**.
Verdict: **inconclusive pending CI**.

## Hypothesis

Batch 14 asks whether a 20-char middle extracted by the grey map,
placed in the 36-char mask frame
`head6 + 9vw04 + middle20 + 9vw04`, is the passphrase stage. This
seat is the control arm of that question: run the **identical**
middle mechanisms and frame pipeline on the M, G, N digit sequences
and on a fixed-seed shuffle of the grey digits, and ask whether
grey separates from its controls on cheap gate/token census
statistics. If grey sits inside the control range on every metric,
the frame pipeline sees nothing special in the grey sequence, and
any batch-14 "promising middle" judgement based on such statistics
is noise. If grey falls outside the control range on some metric,
that is a flag to inspect — not evidence by itself (see the
chance accounting below).

Inputs are frozen by agent-130 §4: exact-20 identity middles only
(no tiling, no T2–T4/mirror copies — those are seat 135's lanes),
paired controls, counts separate, cap truncates rather than
expands. This seat implements the self-contained Tier-1 subset;
mechanisms needing other seats' exact enumerations (129 start
families, 124 skip-across-pools, 125 boundary variants, post-text
cursor pool) are not re-derived here.

## Method

`tools/ci/check_139_mask.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only; no candidate, scalar
or key is printed or recorded anywhere.

- **Sources (identical pipeline):** `real` = grey O digits
  `10219675314392290314`, O anchors; `control_M/G/N` = that
  letter's digits and anchors; `control_shuffled` =
  `random.Random(20261211).shuffle` of the grey digits on the O
  anchors (digit order is the only change; ROSTER2 convention).
- **24 middle mechanisms**, each natural exact-20, identity
  middle: next-matching scan cont-fwd / restart-per-anchor /
  cont-back / take-next-letter-after-match; per-anchor skip
  `+(d+1)` / `+(d-1)` / char-level skip-`d`; local-window index
  (digit as 0-based index, seat-127 names) within row /
  cycle-aligned 26-block / colour-special list, take letter;
  two-digit chunk as offset from anchor_i (i = 0..9) and as
  absolute pair index, take pair; cursor-advance (batches 11–12
  semantics, digit granularity) over grid-letters /
  alphabet-cycle / digit-stream × base 0/1 × take/sort order.
- **Frame pipeline per middle (36 chars):** canonical
  `middle[:6] + 9vw04 + middle + 9vw04` (the ROSTER2 E2 frame),
  repaired-token `middle[:6] + 9vwo4 + middle + 9vwo4`, and
  literal-mask `****** + 9vw04 + middle + 9vw04`. Each frame
  offered through `sha256` and `sha256d` scalar lanes:
  24 × 3 × 2 = 144 offers/source, 720 total.
- **Census before the grind**, per source over 24 middles /
  72 frames, then a separation table (grey vs control
  min/max/mean, outside-control-range flag per metric):
  distinct/duplicate middles, middles shared with another source,
  Base58 gate passes + Base58 char counts (middle and frame),
  token gates (exact `9vw04` / repaired `9vwo4` / `vw` bigram /
  v-and-w in the middle; token occurrences across frames),
  each-char-twice and all-even-count middles (seat-133 filter
  shape), palindromes, distinct-char sum/min/max, adjacent-repeat
  pairs, vowel/digit/own-letter char sums, head-recurrence
  (`middle[:6]` reappearing in `middle[6:]`).
- **Deterministic order:** family real, M, G, N, shuffled; within
  a family mechanism order as listed, then frame
  canonical/repaired/stars, then lane sha256/sha256d — a hit is
  reproducible privately from the printed counters alone.

## Structural facts the CI numbers must obey

These are arithmetic, not results; a violation means a script bug,
not signal:

- `token_occurrences_frames ≥ 144` per source (2 planted tokens ×
  72 frames); any excess comes from token occurrences inside the
  middle/head or across frame boundaries.
- `frame_b58_gate ≤ 24`: canonical and stars frames always fail
  Base58 (`0` and `*` are not Base58); only repaired-token frames
  can pass, and only when head+middle are Base58-clean.
- Letter-only middles fail the middle Base58 gate iff they contain
  `O` or `I`; digit-only middles iff they contain `0`. The gate
  census therefore mostly re-measures O/I/0 frequency per source.
- `duplicate_middles` and harness `duplicates` are expected
  (degenerate mechanisms: e.g. local-colour and sorted-cursor
  lanes depend on the digit multiset, so shuffled can collide with
  grey by construction; real runs first, so a scalar shared with a
  control is counted as a control duplicate). Duplicates are
  accounting, not separation.

## Chance accounting (read before interpreting any flag)

There are only 4 controls. For an exchangeable grey and a
continuous metric, P(grey outside the control range) = 2/5 by
chance alone; across 23 metrics, several flags are expected under
the null, and the metrics are heavily correlated (Base58 gate vs
char count; distinct-char sum/min/max; token gates nested inside
each other), so the effective independent count is far below 23.
A single flagged metric — especially a structural one like
own-letter or O/I/0 frequency, where the sources differ by
construction — is **not** separation. Separation worth acting on
would be grey outside the range on a *pre-registered-feeling*
metric family (token gates in the middle, each-char-twice) in the
direction the puzzle predicts, ideally with the shuffled control
(which shares grey's digit multiset and anchors) on the control
side. Conversely, grey inside the range everywhere is the clean
null: it caps how much any batch-14 seat may claim from gate/token
statistics of its middles.

## Overlap audit

Declared, not hidden: canonical-frame `sha256` coincides with the
E2 lane earlier seats ran on some of these middles (e.g. seat 121
for scan-cont-fwd, batches 11–12 for cursor extracts), and the
scan/skip mechanisms themselves are 074 family A/B forms. This
seat does not claim those offers as new coverage; its contribution
is the paired-control census and separation table under one
identical pipeline, plus the repaired-token and literal-stars
frames and the `sha256d` frame lane across all 24 mechanisms and
all 5 sources. Coordinator dedupe against seats 131/132/135
(parallel batch-14 work) is by mechanism/frame/lane name above.

## Evidence

- Pre-registration: ROSTER2 batch 14 seat 139; agent-130 §4
  (exact-20 admission, identity middle, paired controls, caps).
- Mechanism forms read from `check_074_greymap.py` (families A/B),
  `check_127_scan.py` (window names, idx0, cycle-block assertion),
  `check_113_cross.py` / `check_117_cross.py` (alphabet-cycle and
  digit-stream pools), `check_121_scan.py` (token-gate census
  precedent, shuffle convention).
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 144 frame offers for `real`, the
same 144 each through M/G/N/shuffled controls (reported
separately, never merged), 720 total, cap 20,000; `truncated`
must be 0. Census: 23 metrics × 5 sources + 23-line separation
table, printed before the grind.

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
names the mechanism/frame/lane by position in the deterministic
order; hits 0 everywhere plus grey inside the control range on the
token/each-char-twice metric families is the expected null and
should be quoted by seat 140 as the bound on gate/token-statistic
claims for batch-14 middles. A grey flag outside the range is to
be reported with the 2/5-per-metric chance baseline attached, not
as separation, unless it lands in the predicted metric family with
shuffled on the control side.

## Next step

Coordinator wires `check_139_mask.py` into CI with the other
batch-14 seats (one push per batch), reports per-family counts,
the census and separation table verbatim, the CI verdict and
cumulative tally. Seat 140: fold the separation summary into the
mask-middle live/dead verdict with the chance accounting above;
do not upgrade a lone outside-range flag into a live signal.
