# Agent 125 — Next-matching-digit scan: no-wrap / wrap-once + length census

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **8 maximal scans** for the real grey sequence and the
same 8 through each of 4 controls, a printed length census for all 40
scans, and E1–E3 checks on every reachable viable length plus each
scan's full natural length (≤720 encoding offers + ≤120 literal offers,
cap 20,000). Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Agent-066's rank-1 grey-map mechanism is the find-next-matching-digit
scan: read the grey digits in order, scan the grid forward, each time a
pair's digit equals the next sought digit take its letter (or pair) —
"which characters to take, and in what order" (author, 2026-12-11)
with `0`, the missing `8`, and repeats all ordinary. Agent 074 family A
tested this scan, but only with **unlimited wrap** (pointer modulo 525)
and only at pre-chosen lengths 20/36/40/51/52. A by-eye solver's finger
does something specific at the end of the grid — stop, or go back to
the top once — and if the grey sequence is repeated until the grid
runs out, the output has a **natural length the grid itself decides**,
which no seat has censused or checked. That length is the diagnostic:
if no-wrap naturally lands on (or near) 51/52, the scan closes to WIF
length without an invented stopping rule (agent-066 constraint 3); if
it lands nowhere near any viable length, the wrap policy — not the
scan — is what a designed extraction would have had to specify.

Paper expectation only (unverified, census decides): if grid digits
are roughly uniform, a sought digit matches ~1 pair in 10, so a
cycling no-wrap scan over 525 pairs yields on the order of ~52 picks
— borderline WIF length for letter-take, ~104 chars for pair-take —
wrap-once roughly doubles that, and a single 20-digit pass usually
completes well before grid end. Skew in the actual digit distribution
or in which digits the grey sequence seeks can move all of these.

## Method

`tools/ci/check_125_scan.py`, pure stdlib, `harness.Harness(cap=20000)`,
exit via `harness.run(...)`. Not run locally; CI is the judge. Census
lengths and counts/hits only in output; no candidate, scalar or key is
printed or recorded anywhere. Semantics fixed in the script docstring
before any run:

- **Scan:** pointer starts at pair 0 (525 pairs, reading order); for
  each sought digit, advance to the next pair at/after the pointer
  whose digit equals it, take that pair, pointer moves past it.
- **Wrap:** `NW` — search only to pair 524, stop when no match
  remains (`grid-exhausted`). `W1` — on the first such failure, wrap
  to pair 0 exactly once and retry the **same** sought digit (digit
  phase not reset; already-taken/passed pairs eligible again,
  re-take allowed); stop on the second failure
  (`wrap-budget-exhausted`).
- **Cycling:** `once` — the source's 20 digits each once, stop after
  20 picks (`seq-exhausted`) or on exhaustion; `cycle` — the
  20-digit sequence repeats until grid/wrap exhaustion, so length is
  grid-determined.
- **Take:** `letter` (1 char/pick) or `pair` (letter+digit,
  2 chars/pick). Axes: wrap 2 × cycling 2 × take 2 = **8 maximal
  scans per source**. Backward/restart scans (seat 122), take
  variants (123), skip counts (124) and start points (129) are
  sibling seats, not duplicated here.
- **Length census:** per scan, CI prints picks, output chars, wraps
  used, stop reason, and which viable lengths {20, 36, 40, 51, 52}
  (mask middle / mask / 20 pairs / WIF) are reached; per family, how
  many of its 8 scans reach each viable length. Invariants asserted
  in-script: W1 output extends NW output; `once` output is a prefix
  of `cycle` output (same wrap/take/source).
- **Candidates:** per scan, each reachable viable prefix (ascending),
  then the full natural-length output if its length is not itself
  viable. Each candidate through E1 `sha256(extract)`, E2
  `sha256(mask-frame)` (first 6 tiled + `9vw04` + extract
  tiled/truncated to 20 + `9vw04` = 36 chars), E3
  `sha256(sha256(extract))` (ROSTER2 canonical encodings), plus the
  literal-WIF lane whenever a candidate is 51/52 chars (gate-failed
  counts printed, not oracle-checked).
- **Controls, identical pipeline, reported separately:** `control_M`,
  `control_G`, `control_N` (that letter's pair digits, reading order)
  and `control_shuffled` (`random.Random(20261211)` shuffle of the
  grey digits, asserted a permutation). Grey sequence asserted
  against `10219675314392290314` from the O pairs.

Declared overlap: viable prefixes of the `cycle` scans are the same
strings agent 074 checked under E1 (continuous-forward, lengths
20/36/40/51/52) and seat 121 may check under E1–E3 — multiplicity
accounting must not count them as new evidence. The new candidates
are the **full natural lengths** under E1–E3 (+ literal lane if
exactly 51/52), and any `once`-mode output truncated below 20 by
grid exhaustion. E2 depends only on the first 20 chars, so E2
duplicates across a scan's prefix/full candidates are expected and
harness-counted, not a signal. Deterministic generation order:
family `real`, `control_M`, `control_G`, `control_N`,
`control_shuffled`; within a family wrap NW,W1 × cycling once,cycle ×
take letter,pair; within a scan viable prefixes ascending, then full
length; per candidate literal lane, then E1, E2, E3 — a hit is
reproducible privately from the printed counters alone.

Residual semantics deliberately not covered (named, not silently
dropped): wrap with digit phase reset to the sequence start,
wrap-once with no re-take of already-taken pairs, and stopping
mid-scan at a viable length as the *intended* rule (covered as
prefix candidates, but indistinguishable from 074/121 there).

## Evidence

- Mechanism prior: agent-066 rank 1 (simplest hand rule; `0`/no-`8`/
  repeats ordinary; extends by continuing to scan). Agent 074 family
  A is the only prior test and it assumed unlimited wrap — the exact
  assumption this seat removes. Batches 11–12 (960-combo cross-product)
  used cursor-advance selection, not matching scan, so no overlap
  there beyond the shared E1–E3 encodings and controls.
- Expected CI accounting: 40 scans censused (8 × 5 families);
  candidate strings ≤ 6 per scan, so ≤720 E1–E3 offers + ≤120 literal
  offers across all families, far under the 20,000 cap — `truncated`
  must be 0. Exact candidate/duplicate counts depend on the censused
  lengths (that dependence is the point of the seat) and are printed
  per family; `duplicates` are expected from NW/W1 shared prefixes,
  `once`/`cycle` shared prefixes, and E2's first-20-chars property.
- The census itself is evidence either way: real-vs-control natural
  lengths show whether grey digits are unusually well/poorly matched
  to the grid's digit stream under stop-at-end semantics, and whether
  any viable length is reachable at all without wrap.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions, census lengths and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 8 real scans + 32 control scans
censused; E1–E3 (+ literal lane at 51/52) on every reachable viable
prefix and full natural length, ≤840 offers total, cap 20,000.

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit at a full natural length
solves the puzzle and identifies stop-at-end (or wrap-once) as the
author's scan semantics; a hit only at a viable prefix is 074/121
territory and must be credited there. Hits 0 everywhere kills exactly
this slice — forward matching scan from pair 0, NW/W1 wrap, once/cycle
digit sequence, letter/pair take, E1–E3 + literal lane — and the
census then stands as the length record batch-13 synthesis (seat 130)
uses to judge which scan semantics remain viable.

## Next step

Coordinator wires `check_125_scan.py` into CI with the other batch-13
seats (one push per batch), reports the 40 census lines, per-family
counts and hits verbatim, plus the CI verdict and cumulative tally.
If the real NW `cycle` letter length is exactly 51/52, flag it
regardless of hits — natural WIF-length closure is a design signal
the controls must then be compared against.
