# Agent 148 — Low-discrepancy / deterministic digit sequences vs fingerprint

Seat 148/200, batch 15 (digit-generator fingerprint), Round 2.
Status: **NOT SOLVED. Checked by this seat: 0 locally, pending CI.
Hits: 0.** Statistics only — no oracle candidates in this seat; the
CI script scores generated 525-digit streams against the real
fingerprint and prints counts/statistics only, never a stream,
candidate, or key. Programme context at writing: 140/200 done,
hits 0.

## Hypothesis

The 525-digit stream (letters = fixed 26-cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, grey O digits `10219675314392290314`)
was produced by a named deterministic / low-discrepancy sequence —
van der Corput, golden-ratio/Kronecker rotation
`digit = floor(10·frac(n·alpha+beta))`, decimal digits of
pi/e/sqrt2 (and sqrt3/phi) at some offset, a Beatty sequence
`floor(n·alpha+beta) mod 10`, or a linear congruential digit walk
`d_{n+1} = d_n + k (mod 10)` and its periodic-step variants —
rather than by a stochastic sampler. This is the untested half of
agent-091 row 5 ("generated low-discrepancy sequence"): seat 076
simulated stochastic samplers only (shuffle-bag, rejection,
balanced-window, Markov), and no prior seat scored a deterministic
sequence against the full fingerprint (grep: pi/e/sqrt2 appear
only as scalar material in seats 007/048/073, never as a 525-digit
stream). Low discrepancy predicts exactly one observed feature
for free — near-uniform marginals — so the discriminating features
are the joint ones: no equal digits at lags 1–3 (0 vs ~52 expected
each under iid), mod-10 steps dominated by {3,4,6,7} with signed
±3/±4 both present, +1 nearly absent (6 mod-10 vs −1: 28), and
the P-arc (P-phase digits only {0,1,6,7,8}, best 6-arc cover 1.0,
distinct 5).

## Method

Pre-registered parameter grid, fixed here before any run, executed
only in CI by `tools/ci/check_148_gen.py` (pure stdlib, exact
integer/Fraction arithmetic where the parameter is rational;
constants computed to 1600 digits after the point with 100 guard
digits by Machin/integer-sqrt/series, anchor-checked in-script):

| Family | Exact grid | Streams |
|---|---|---:|
| van der Corput | base {2,3,5,7,10} × start n0 {0,1,2,3,5,10,26,100,525,1000} × extraction {floor(10x), round(10x) mod 10} × direction {fwd, reversed} | 200 |
| Kronecker | named alpha {phi−1, 1/phi², sqrt2−1, sqrt2/2, sqrt3−1, pi−3, 1/pi, e−2, ln2, gamma} × beta {0,0.1,…,0.9} × extraction {floor, round} × direction {fwd, rev} = 400; plus alpha = m/1000, m=1..999, beta 0, floor, fwd = 999 | 1,399 |
| Constants | {pi, e, sqrt2, sqrt3, phi} decimal digits after the point × offsets 0..999 | 5,000 |
| Beatty | named alpha {phi, sqrt2, sqrt3, e, pi} × beta {0, 0.5, 1} × {floor, ceil} mod 10 = 30; plus alpha = m/100, m=250..450, beta 0, floor = 201 | 231 |
| Digit walks | step tuples period 1–4 over {−4,−3,3,4} (340 tuples) × d0 0..9 = 3,400; plus period-2 tuples over all mod-10 steps (100) × d0 = 1,000 | 4,400 |
| **Total** | hard cap 20,000; script asserts generated = 11,230 and truncated = 0 | **11,230** |

Fingerprint per stream (seat-076 definitions): lag-1/2/3 equality,
mod-10 step counts (+1, −1, share in {3,4,6,7}, step L1 vs real),
signed +3/+4 and −3/−4 shares, marginal count range, P-phase
(index 17 mod 26) distinct digits and best 5-/6-arc cover.
Seven pre-registered hard gates: lag1=lag2=lag3=0; plus1 ≤ 12;
share34 ≥ real − 0.05; p_distinct ≤ 5; p_best6 = 1.0;
count_range ≤ real + 5; sign balance (signed +3/+4 share ≥ 0.10
**and** signed −3/−4 share ≥ 0.10). A family is interesting only
if a stream clears all seven; best-of-family score (fixed-weight
distance to the real fingerprint, defined in the script docstring)
is printed with its parameter label so best-of-5,000 multiplicity
is visible, alongside per-gate counts and family extremes.
Exact equality with the real digit stream is counted, never
printed. Duplicates across families are counted, not merged away.

## Evidence (analytic, before CI)

Three of the five families are already dead or cornered by
construction; CI's job is to measure the remaining two and to put
exact numbers on the corpses:

1. **Kronecker and Beatty are one-directional — sign balance kills
   them.** For a rotation, the mod-10 digit increment lies in
   {floor(10·alpha), ceil(10·alpha)}: two adjacent values. For
   Beatty, the increment lies in {floor(alpha), ceil(alpha)} mod
   10: same. The real stream has signed +3/+4 *and* signed −3/−4
   both dominant, i.e. mod steps {3,4} and {6,7} both carry mass.
   A two-adjacent-value support can cover at most one of those
   pairs, and its signed steps are then e.g. {+3,+4,−7,−6} —
   signed −3/−4 share exactly 0. So every Kronecker/Beatty stream
   fails the sign-balance gate identically, whatever alpha is;
   the alpha grids (999 + 201 values) exist to show this is not a
   parameter-search failure. The one resonance loophole is real
   but self-defeating: alpha ≈ m/26 (e.g. 9/26 ≈ 0.346, inside
   the m/1000 grid) makes the P-phase subsequence drift slowly
   (26·alpha ≈ integer), so it *can* produce a P-arc — at the
   price of mod steps {3,4} only, i.e. signed steps {+3,+4,−6,−7}
   and −1 count 0 vs the real 28. P-arc via resonance and step
   sign balance are mutually exclusive in this family.
2. **Constant-step walks are periodic with period ≤ 10.** d0 + nk
   mod 10 has lag-equality 100% at lag = 10/gcd(k,10), a single
   step value (+1 count either 524 or 0, vs real 6), and marginal
   support ≤ 10/gcd(k,10). Dead on three gates at once. Periodic
   step tuples over {−4,−3,3,4} are the live sub-family: +1 = 0,
   share34 = 1, sign balance attainable with mixed-sign tuples,
   lag-1 equality 0; lag-2/3 equality depends on tuple partial
   sums (a +3,−3 adjacency forces lag-2 repeats), and the P-arc
   is the discriminator — for period dividing 26 (periods 1, 2)
   the P subsequence is an arithmetic progression mod 10, whose
   value set is a coset (parity class, 5-cycle, or singleton),
   never {0,1,6,7,8} with best-6-arc 1.0 at distinct 5. Periods
   3–4 escape that proof (phase cycles against 26), so they are
   measured, not argued. A period-26 step tuple could in
   principle be fitted to the P-arc, but that is 4^26 tuples —
   fitting, not a generator hypothesis — and belongs to the
   letter-conditioned seats (143/145), not here.
3. **Constant digits (pi/e/sqrt2/sqrt3/phi) are iid-like at this
   length.** Nothing in their construction suppresses lag
   equality or +1 steps or restricts a mod-26 phase; expected
   lag-1 equality ≈ 52, +1 ≈ 52, P distinct ≈ 9–10. The 5,000
   offsets are heavily overlapping windows, so best-of-family
   scores must be read against that multiplicity: even the best
   of 5,000 correlated windows should sit ~3 sd from the mean,
   nowhere near lag-sum 0. Prior kills are narrower (seat 007:
   grey string not a substring of pi/e/sqrt2/phi to 200 digits;
   seats 048/073: constants as scalars, CI-checked, hits 0) —
   this seat closes the full-stream reading.
4. **Van der Corput is the only family not cornered analytically.**
   Base 10 is dead by inspection (digits 0,1,2,…,9,0,1,…: +1
   dominant, the opposite of the real stream). Bases 2/3/5/7 give
   equidistributed digits with large, sign-mixed steps and low
   lag equality — qualitatively the right shape — but the
   sequence is letter-blind, so the P-phase subsequence is just
   another equidistributed sample: p_distinct ≈ 10 and best-6-arc
   ≈ 0.6 expected, vs real 5 and 1.0. Only a start/extraction
   fluke in the 200-stream grid could clear the P gates, and the
   per-gate counts will show whether any does. A digit-permutation
   of a vdc stream could in principle manufacture the label-
   asymmetric features (+1 suppression, P-arc set), but 10!
   permutations is a fitting space, not a named generator; noted
   as residual, not searched.
5. **The structural point:** every family here is letter-blind.
   The P-arc is a restriction at one phase of the 26-letter
   cycle; a letter-blind equidistributed generator predicts no
   phase restriction (resonance cases above excepted, and those
   break the step fingerprint). Near-uniform marginals are the
   one feature low discrepancy explains — and they are the
   weakest feature, shared by every equidistributed process
   including the stochastic samplers seat 076 already killed.

## Checked / hits

- Checked locally: **0** (workspace law: computation only in CI;
  this file's evidence is analytic).
- Pending CI: 11,230 generated streams scored (cap 20,000,
  truncated = 0 asserted in-script), oracle-checked 0 by design
  (statistics only), exact-stream-match count printed by CI.
- Hits: **0.** No candidate, stream, or key is printed anywhere;
  on an exact-stream match the count alone would be reported and
  the programme stopped for an owner ruling, per law.

## Verdict

**NOT SOLVED; hypothesis cornered, CI to confirm the numbers.**
Kronecker, Beatty, and constant-step walks are dead by
construction (one-directional steps / period ≤ 10), constant
digits are dead in expectation at any offset, and van der Corput
survives analysis only to face the P-arc gate it has no mechanism
to pass. If CI returns all_seven = 0 for every family — the
predicted outcome — the deterministic/low-discrepancy generator
class is closed as enumerated, and agent-091 row 5's "low-
discrepancy flavour" inference (agent-097 §G) should be retired:
the fingerprint's label-asymmetric, letter-phase features
(+1 vs −1, P-arc) point away from any letter-blind sequence,
deterministic or stochastic, toward a letter-conditioned or
stateful generator (seats 142–145) or an encoded payload
(seat 149). If any stream clears all seven gates, that family —
not the stream — is the finding, and it earns a seed/parameter
search design under seat 150 before any candidate generation.

## Next step

Coordinator wires `tools/ci/check_148_gen.py` into the batch-15
CI run and reports the per-family gate counts, best scores, and
exact-match count verbatim. Seat 150 should fold the result into
the residual-fingerprint gap: whichever gates no family in
141–149 can clear simultaneously are the exact specification any
future generator claim must meet.
