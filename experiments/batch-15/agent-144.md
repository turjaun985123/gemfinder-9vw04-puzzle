# Agent 144 — Shuffle-bag / permutation-block generators

**Candidates checked: 0 local (statistics only, simulation pending CI).
Hits: 0. NOT SOLVED.**

## Hypothesis

The 525-digit stream was produced by a shuffle-bag: repeated blocks of
size B ∈ {10, 20, 25, 26, 50}, each block a shuffled bag holding
`B//10` copies of every digit plus one extra copy of `B%10` digits
(25 = one grid row, 26 = one letter cycle, 50 = two rows), possibly
with a constrained shuffle banning equal digits at lags 1–3, either
only inside a block or also across the block boundary. This extends
agent-076, which simulated only the plain B=10 bag (plus rejection /
balanced / Markov families) and left other block sizes, constrained
shuffles, and block-boundary alignment in the real data untested.
Agent-097 §G still lists "shuffle-bag / rejection / low-discrepancy
flavour inferred, exact generator unidentified" as not ruled out.

Real fingerprint (agent-045/076, row-major): no equal digits at lags
1–3 (0 vs ~52 iid each); mod-10 steps 0:0, 1:6, 2:46, 3:92, 4:75,
5:66, 6:76, 7:85, 8:50, 9:28 (524 steps); ±3/±4 mod-10 share 62.6%;
mean |step| 3.887; digit counts 43–61 (range 18, near-uniform,
chi2 4.96 df 9); repeat gaps min 4, mode 9–10, max 22; every
length-10 window count-spread ≤ 2; 17/21 rows have each digit 2–3
times; P-phase (17 mod 26) digits only {0,1,6,7,8}, best 6-arc
coverage 1.0 (p ≈ 0.00023 specific phase).

## Method

Script: `tools/ci/check_144_gen.py` (stdlib, deterministic, statistics
only, no oracle candidates). **Not run locally** — CI is the judge.

Variants (21): for each B ∈ {10,20,25,26,50} —
`plain` (fresh bag per block, boundary unconstrained),
`greedy_internal` (sequential draw without replacement, uniform among
remaining copies not in the previous 3 within the block, restart block
on dead end; boundary unconstrained, so lag-1..3 equality can only
occur across a boundary),
`greedy_boundary` (previous-3 ban carries across the boundary);
plus `plain_fixed` / `greedy_boundary_fixed` for B=25,26 (extra copies
always on digits 0..rem−1, a label-asymmetric composition control;
main variants draw the extra set uniformly per block);
plus `rejection_boundary` for B=10,20 (whole-block reshuffle until
internal+boundary lag-1..3 equality absent — uniform over constrained
blocks; acceptance ~e^−5 or worse for B≥25, so not attempted there,
and that infeasibility itself argues against a naive reshuffle-until-
clean author implementation at large B).

Pre-registered caps: 500 replicates × 21 variants = **10,500 simulated
streams ≤ 20,000 cap** (asserted in script); cumulative per-variant
block-attempt budget 200,000 (1,000,000 for rejection variants);
a variant exceeding budget is reported truncated/inconclusive, never
silently dropped. Required outcome: truncated = 0.

Fingerprint per replicate vs real: count range; lag-1/2/3 and lag-B
equality; step0/+1/−1 mod-10 counts, ±3/±4 share, mean |step|;
gap min, fraction of gaps 8–11; length-10 window spread max; balanced
rows; P-arc (distinct, best 5-/6-arc at phase 17) plus min-distinct /
max-best-5-arc over all 26 phases (multiplicity control); own-B block
metrics (mean within-block count spread, exact-composition block
fraction, boundary lag-1 equality count, boundary +1 count).
Percentile = fraction of replicates ≤ real; extreme flag at
≤ 0.01 or ≥ 0.99 (500-replicate resolution).

Plus a deterministic census of the **real** stream over every block
alignment offset 0..B−1 for each B (covers a cropped longer sequence):
exact-composition block fraction, mean block spread, boundary
equality/+1 counts, lag-B equality. Parse asserts pin extraction to
agent-045 counts (lag1–3 = 0, +1 mod = 6, −1 mod = 28, count range
18, P distinct 5, P best-6-arc 1.0).

Decision rules (pre-registered): a variant is a plausible sole
mechanism only if real sits in the central 98% on essentially all core
metrics (count range, lag1–3, +1, ±3/±4 share, gap min, window spread,
balanced rows, P best-6-arc, max-phase best-5-arc, block spread).
Metrics forced by construction to a value real violates (e.g. plain-bag
count range, greedy lag zeros are *not* such a case since real is also
0) count as deterministic rejection, the strongest kind. Block-boundary
alignment in real data is claimed only if some B/offset shows
exact-composition fraction ≥ 0.5; anything less is reported as no
alignment evidence, however suggestive a single offset looks.

## Evidence (analytic, derived before any run)

**Symmetry theorem — the step fingerprint kills every variant.**
Plain, greedy-constrained, and rejection-constrained bags with a
random extra set are invariant under the full label-permutation group
S10 (bag composition and the equality-only constraint are both
label-blind). Hence, conditional on the current digit x, the next
digit is uniform over the other 9 digits wherever equality is banned,
and near-uniform where it is not: mod-10 steps are uniform on 1–9.
Forced predictions: +1 mod count ≈ 524/9 ≈ 58 (real 6), −1 ≈ 58
(real 28), ±3/±4 share ≈ 4/9 = 44.4% (real 62.6%). No block size, no
boundary rule, and no constrained-shuffle implementation escapes this;
agent-076's reflection argument (+1/−1 exchangeable) is the weak form,
S10 invariance is the strong form. The fixed-extra control breaks S10
but not the conclusion: with stationary marginals p, E[+1] ∝ Σ p_x
p_{x+1} = Σ p_x p_{x−1} ∝ E[−1], and both stay ≈ 10% of steps
(≈ 52 vs real 6). A shuffle-bag therefore cannot be the sole mechanism
unless the +1 suppression (6 vs 28, binomial p ≈ 2×10⁻⁴ under symmetry)
*and* the ±3/±4 concentration are both layered flukes.

**Marginals kill plain/constrained bags independently.** Bag
composition fixes total counts almost exactly, whatever the shuffle:
B=10 → counts 52–53 (range ≤ 1); B=20 → 52–54; B=50 → 50–55
(typ. range 3–4); B=25/26 with rotating random extra set → mean 52.5,
per-digit sd ≈ 2.2–2.3 (typ. range ~8); B=25/26 fixed-extra → range
21/20 but with a rigid digit pattern (digits 0–4 at 63 vs 5–9 at 42
for B=25) that real counts (high: 2,3; low: 8,9) do not match.
Real range is 18. Every variant's count range is forced far from 18
in one direction or the other — deterministic rejection, no simulation
needed, CI quantifies the percentiles.

**Lag equality.** Plain bags predict many lag-1 equals (internal
P(equal) = (copies−1)/(B−1) plus boundary ≈ 0.1): expected totals
≈ 5.2 (B=10, boundary only), 28.8 (B=20), 35.6 (B=25), 36.1 (B=26),
43 (B=50), vs real 0 — plain is dead at every B, B=10 least
overwhelmingly (P(no boundary repeat) = 0.9^52 ≈ 0.004, and lag-2/3
boundary crossings make it worse). Greedy/rejection boundary variants
force lag1–3 = 0, matching real by construction (counts for nothing).
Greedy-internal variants confine violations to boundary crossings:
expected a few events for small B (many boundaries), ~30 lag checks
for B=50 (P(clean) of order a few percent) — real zero therefore
pressures internal-only constraint at small B; CI prices it per B.

**Block-boundary alignment (real data, partial deterministic checks).**
B=10 at offset 0 is already refuted by inspection of row 1: first ten
digits 9,3,8,2,0,5,4,1,9,6 repeat 9 and omit 7 — not a permutation.
B=25 at offset 0 (rows = blocks) is refuted by agent-045's row census:
17/21 rows balanced 2–3, but an exact balanced bag forces 21/21.
The CI census extends this to all offsets and all B; prediction: no
offset reaches exact-fraction 0.5, mean block spread stays well above
the bag values (0 for B=10/20/50, ≤1 for B=25/26), i.e. no boundary
signature — consistent with counts drifting (per-digit mean gaps
8.65 for digit 2 vs 12.21 for digit 9) rather than resetting per block.

**P-arc.** Every variant here is phase-blind (block position carries
no digit-value information; B=26 aligned to the letter cycle still
deals P a uniform bag digit each block), so phase-17 distinct = 5 /
best-6-arc = 1.0 is predicted extreme for all 21 variants, with
max-over-26-phases pricing the multiplicity discount (agent-045:
any-phase p ≈ 0.0047 iid). A bag ingredient cannot explain P; if CI
confirms, P remains a separate mechanism (seat 145).

**What a bag does explain** (why it was inferred at all): gap clock
~9.5, window balance, row balance near 2–3, lag-9/10 equality peaks.
Prediction: B=10 variants match gap/window metrics best but are
*too* tight on counts and window spread; larger B relaxes counts
slightly while worsening lag equality (plain) — no B wins on all axes,
and the step metrics fail everywhere by the symmetry theorem. The
simulation's job is to make each of these failures a number, and to
check the two places analysis is silent: greedy dead-end/restart rates
per B (author-implementation plausibility) and the real-data offset
census.

## Checked / hits

- Oracle candidates checked by this seat: **0** (statistics only).
- Simulated streams: **0 local, pending CI** (10,500 pre-registered,
  cap 20,000, truncated must be 0).
- Hits: **0**. Programme context: 140/200 seats done, hits 0, NOT SOLVED.

## Verdict

**Shuffle-bag / permutation-block as sole generator: dead by analysis,
CI quantification pending.** Three independent forced predictions
contradict the real stream at every block size 10/20/25/26/50, with or
without replacement across the boundary, and under plain, greedy, or
rejection constrained shuffles: (1) step symmetry forces +1 ≈ 58 and
±3/±4 share ≈ 44% vs real 6 and 62.6%; (2) bag composition forces
count range ≤ ~8 (or a rigid fixed-extra pattern) vs real 18;
(3) plain bags force lag-1 equality ≫ 0, and the constrained variants
that fix (3) still fail (1) and (2). B=10 offset-0 and B=25 offset-0
alignment are deterministically refuted in the real data already.
A bag may survive only as one ingredient under a value-dependent step
kernel (seats 142/143) that breaks label symmetry — at which point the
kernel, not the bag, is the generator to identify. This verdict is
analytic; if CI percentiles contradict any prediction above, the
contradiction is the finding and this file must be corrected.

## Next step

Coordinator wires `tools/ci/check_144_gen.py` into batch-15 CI and
reports per-variant extreme-core lists, restart/attempt counts,
truncated counts, and the real-data offset census against the
predictions above. Seat 150 should then close the bag family in the
residual-fingerprint ledger (agent-097 §G) and carry forward only the
composite: label-asymmetric step kernel + no-recent-repeat constraint
+ phase/P-arc mechanism, none of which a permutation block supplies.
