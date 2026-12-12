# Agent 243 — Retrofit embedding C: grey-map construction simulation (Batch 25)

Status: NOT SOLVED. Oracle candidates checked: 0. Hits: 0.
Simulation only, counts only, cap 20,000 generated replicates in
`tools/ci/check_243_retro.py`, not run locally (CI is the judge; all
numbers below marked analytic are derived before CI, and the verdict
rules are fixed here before the counts exist). No commit from this seat.
Sources: PUZZLE.md, HINTS.md, batch-23 README, agent-240, plus the
public grid data and the M/G/N/O sequences already on record
(agent-058) and the P-arc record (agent-141).

**Headline: embedding C does not naturally yield the grey properties,
and one premise in the brief is misassigned. The grey (O) digits
`10219675314392290314` have distinct = 9 (only `8` absent), sum 72,
best 6-arc 17/20 (the wrapping arc {9,0,1,2,3,4}), arc {0..5} 15/20.
"Distinct 5, arc" is the P phase, not grey: P pairs use only
{0,1,6,7,8}, 20/20 inside {6,7,8,9,0,1} (agent-141). An O-embedding
says nothing about P — P sits 10 cycle steps after O, far outside the
lag-1–3 interaction range — so the P-arc remains exactly as
unexplained after this seat as before it. Of the causal orders an
author could use to retrofit a known key into 20 grey digits, the
naive ones are rejected analytically (pure search is infeasible for
an arbitrary fragment; overwriting O digits onto fingerprint filler
destroys the hard lag-1–3 bans with probability ≈ 1 − 3×10⁻⁶), the
search-distance order matches the low sum and missing 8 naturally but
predicts the wrong arc location and too few 9s, and digit-first /
key-derived orders survive only as integrated author code
(constraint-aware generation, rejection loop, or a ≤7-option pick
pool) under which the observed grey statistics are a mild tail, not
a prediction. Embedding C therefore survives as a construction
*shape* and earns no extraction rule and no key bits.**

## 1. What embedding C must mean operationally

The author knows a key or 20-char fragment first. The letter cycle
and hence the 20 O positions are fixed (525 = 20×26 + 5; every letter
except the first five occurs 20 times automatically), so the author's
only grey degrees of freedom are the 20 O digits. Each digit `d_i`
encodes the i-th pick ("which characters to take, and in what order",
2026-12-11 hint). Three causal orders exhaust the retrofit:

- **C1 digit-first:** choose `d_i`, plant the wanted character at the
  addressed slot (offset / pool index / row / column).
- **C2 pick-first search:** generate filler, find the wanted
  character, set `d_i` to its address/distance; requires the address
  to fit in one digit, 0–9.
- **C3 key-derived:** `d_i = f(key char)`, e.g. Base58 index or ASCII
  code mod 10, then plant/find accordingly.

And two ways to combine with the rest of the digit stream, whose
fingerprint (hard lag-1–3 repeat bans, +1 suppression, ±3/±4
dominance, ~9.5 gap clock, P-arc) is established and whose generator
is CLOSED as provenance-only (agent-240): overwrite the O digits onto
already-generated filler, or generate the filler conditioned on /
integrated with the O digits. The script's constrained sampler
(lag-1–3 ban, +1 weight 0.2, |step| 3/4 weight 3) is only a
fingerprint-*shaped* filler for measuring damage; it is not a
generator claim and agent-240's verdict is untouched either way.

Controls: M `68731067807659145623` (sum 94, distinct 10), G
`83243758425942567565` (sum 80, distinct 8, no 0/1), N
`89348895941534286895` (sum 118, distinct 8, no 0/7) vs O sum 72,
distinct 9, no 8. O is the lowest-sum special sequence and N the
highest; among 26 letter phases, extremes at both ends are expected,
so "O sum is low" is a property to price against construction laws,
not by itself evidence of encoding — consistent with grey never
beating M/G/N controls through batch 23 (9 residual cells null,
CI 48926512066 GREEN, hits 0).

## 2. Analytic predictions (pre-CI)

**C1 uniform digit-first** (`d_i` iid uniform): mean sum 90
(sd ≈ 12.9), so sum ≤ 72 is ≈ 8–9% tail; P(no 8) = 0.9²⁰ = 12.2%;
distinct ≥ 9 is common (≈ 60% by occupancy approximation, mean
distinct 8.78); best-6-arc ≥ 17 is a minority event. No single
property is damning; the joint (sum ≤ 72 ∧ distinct ≥ 9 ∧ no 8 ∧
best6 ≥ 17) is the priced quantity and is expected at the ~1% level.
Digit-first does not *predict* a low sum or a missing 8; it tolerates
them as a mild tail.

**C3 key-derived mod 10:** Base58 index mod 10 has mean 4.36
(residues 0–7 six times in 0..57, 8–9 five times), ASCII mod 10 over
the Base58 alphabet mean ≈ 4.45. Expected sums ≈ 87–89, barely below
uniform. Same verdict as C1, marginally less tail. (A real WIF
fragment is not uniform Base58, but no fragment model on record
shifts the mod-10 mean anywhere near 3.6.)

**C2 search-distance, digit pick:** if `d_i` is the distance ahead to
the next pair whose digit equals the wanted digit, conditioned on
distance ≤ 9, the law is truncated geometric, P(d=k) ∝ 0.9ᵏ. Mean
d ≈ 3.65, expected sum ≈ 72.9 — the observed 72 is dead centre, the
only construction here that predicts the low sum. P(d=8) ≈ 6.6%, so
P(no 8) ≈ 25%. But it also predicts concentration in the low arc:
P(d ∈ {0..5}) ≈ 71.9%, expected arc-{0..5} count ≈ 14.4 with the
best arc at the low end, whereas the observed best arc is the
wrapping {9,0,1,2,3,4} (17) driven by three 9s; P(d=9) ≈ 5.9%,
expected count ≈ 1.2, observed 3. And feasibility: a wanted digit
appears within the next 10 pairs with probability 1 − 0.9¹⁰ ≈ 65.1%
per pick, so all 20 picks fit first-try in ≈ 0.018% of grids
(~1 in 5,400). Pure search is not a construction; the author must
retry filler windows (≈ 1.54 tries per pick) or plant — at which
point it is no longer pick-first.

**C2 search, letter pick:** letters are a fixed cycle, so the
distance from O to the wanted letter is deterministic and ≤ 9 only
for the 10 letters {O,B,M,J,K,H,L,X,Q,N}. An arbitrary fragment fits
with probability (10/26)²⁰ ≈ 5×10⁻⁹. Rejected outright as a retrofit
of an arbitrary key; it could only encode a fragment already
restricted to those 10 letters, which is a different (and testable,
and unmet) claim about the key.

**Overwrite integration:** the real stream has zero lag-1–3
equalities anywhere, hence zero among the 120 equality comparisons
touching an O position (20 positions × 3 lags × 2 sides; script
prints the real O/M/G/N boundary counts as anchors). Overwriting 20
uniform digits onto ban-satisfying filler: each O digit must avoid
its 6 neighbours, probability ≈ 0.53 per position, ≈ 3×10⁻⁶ for all
20; even lag-1 alone survives with probability only 0.8²⁰ ≈ 1.2%.
Naive overwrite is rejected. The same argument rejects any
post-hoc editing of O digits onto a finished grid.

**Conditioned integration:** generating filler sequentially around
preset uniform O digits, each forced digit lands in the previous 3
with probability 0.3 (mean 6 violations per grid, P(zero) =
0.7²⁰ ≈ 0.08%). Preserving the hard bans with preset digits therefore
costs the author one of: a whole-grid rejection loop (~1,250 grids
per acceptance — trivial for a script, impossible by hand, and
consistent with agent-188's script-plus-renderer shape as summarised
in agent-240), lookahead/backtracking repair of the neighbours, or
choosing each `d_i` from the 7 digits allowed by the previous 3
(`allowed_set` in the script), which preserves the bans by
construction but caps the pick pool at 7 options (log₂7 ≈ 2.81 bits
per pick instead of 3.32) and makes the O-digit marginals uniform
again — back to C1's mild-tail pricing. Conditioned search-distance
digits inherit C2's arc/9s mismatch plus the same violation cost.

**Controls under each integration:** M is 2 cycle steps after O, so
its boundary comparisons touch O digits and it is a contaminated
control for overwrite/conditioning damage; G (8 steps before the
next O) and N (9 after O) are clean. The script reports mean
boundary lag-1–3 equalities for M/G/N alongside O in every stream
family so the coordinator can see the damage is O-localised (and
M-adjacent), not global.

## 3. Script and decision rules (fixed pre-CI)

`tools/ci/check_243_retro.py`, 20,000 replicates total, asserted:
digit_first_uniform 3000, base58_index_mod10 2000,
base58_ascii_mod10 2000, search_digit_distance 3000 (with first-try
feasibility counts), search_letter_distance 2000, overwrite 3000,
conditioned_forced 2000, conditioned_search 1000, allowed_set 2000.
Sequence families report mean sum/distinct/best6/arc-{0..5} and counts
of sum ≤ 72, distinct ≥ 9, no 8, best6 ≥ 17, count1 ≥ 4, count9 ≥ 3,
and the joint. Stream families report mean O-boundary and M/G/N
boundary lag-1–3 equalities, fraction with O-boundary zero, global
lag-1–3 zero fraction, forced violations, and the O-sequence stats.
Real anchors asserted in-script: O/M/G/N strings, P set {0,1,6,7,8},
letter cycle, grid shape. Counts only; 0 oracle checks.

Decision rules, applied to the CI counts when they exist:

- A construction **naturally yields** the grey properties only if
  joint ≥ 5% and every marginal property ≥ 5%. Joint in [0.1%, 5%)
  is **strained/tolerated**; joint < 0.1% is **unnatural**.
- Overwrite is **rejected** if o_eq_zero / 3000 < 1% (analytic
  expectation ≈ 0); it is rehabilitated only if that fraction is
  ≥ 5%, which would also falsify the analytic neighbour argument.
- Pure search is **rejected as a construction** if all20_first_try
  (digit) and all20_feasible (letter) are ≈ 0 at their analytic
  rates, regardless of how well the conditioned digit law matches
  the sum; a match bought by conditioning on success is not a
  construction.
- Search-distance is **damaged on shape** if its mean arc-{0..5}
  exceeds the observed 15 while count9_ge_obs is a small minority —
  i.e. it predicts the sum for the wrong reason.
- Nothing in this seat can reopen the generator (agent-240 §2
  triggers are untouched: no named pipeline, no seed, no author
  evidence) or credit grey with beating controls (batch-23 record
  stands). A "natural" outcome for some family would be a prior on
  author construction shape only, not an extraction rule.

## 4. Verdict

Pending CI counts; the analytic verdict, which CI can only overturn
via the rules above, is:

1. **Distinct-5/arc is P, not grey.** Grey is distinct 9, best-6-arc
   17/20 wrapping. Embedding C neither predicts nor explains the
   P-arc; do not attach P's properties to the grey map again.
2. **Naive retrofit is dead:** pure letter search (5×10⁻⁹), pure
   digit search without retries (~1/5,400 grids), and overwrite
   onto finished filler (≈ 3×10⁻⁶ to keep the bans) do not construct
   this grid from an arbitrary key.
3. **Search-distance is the only law that predicts sum 72 / no 8**,
   and it predicts the wrong arc location and too few 9s, and needs
   retries plus ban-conditioning to exist at all. It is a
   coincidence-shaped partial match, not a construction.
4. **Digit-first / key-derived embedding survives only integrated:**
   script-generated filler conditioned on the O digits, a rejection
   loop, or a ≤7-option allowed-set pick pool. Under all three, the
   grey statistics are uniform-law outcomes in the mild tail
   (joint ~1% expected), i.e. tolerated, not yielded. The
   fingerprint then comes from the generator, the grey digits from
   the key/choices, and neither explains the other — and P-arc
   explains neither.
5. **No key consequence.** Even granting integrated embedding C, the
   pick semantics (pool, addressing, order, fragment length vs the
   51/52-char WIF) remain unidentified, grey has never beaten M/G/N
   controls, and this seat checked 0 candidates. Embedding C is a
   plausible author-code shape to keep in the model zoo, priced
   exactly as above; it authorises no search lane.

## Candidates checked

0. No candidate was constructed, checked, or printed; simulated key
characters exist only inside the CI script and are never output.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: wire `python tools/ci/check_243_retro.py` into the
batch-25 CI, apply §3's rules to the counts verbatim, and record the
joint/o_eq_zero/feasibility numbers in the batch README. If the
counts land at analytic expectations, embedding C closes as
"integrated-shape only, grey stats mild tail, P-arc not grey" and
no follow-up seat is owed on construction simulation; the open
unknown remains the extraction semantics, for which author answers
still outrank further simulation (agent-240 §7). No commit or push
from this seat.
