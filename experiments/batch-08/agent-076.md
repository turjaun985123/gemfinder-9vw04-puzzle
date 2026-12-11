# Agent 076 — Digit-generator simulation vs fingerprint

**Candidates checked: 0. Hits: 0. NOT SOLVED. Simulation not run locally;
script is written for CI (see "Running" below). No results are claimed here —
this file is the pre-registered design plus analytic predictions.**

## Question

Agent-045 killed deterministic step rules and left a fingerprint that
"fits a constrained/balanced generation process (shuffle-bag-like,
rejection sampling with a no-recent-repeat rule, or a low-discrepancy
construction)", with the +1 suppression as "the key discriminator".
This seat tests that directly: simulate each candidate generator family
at the real stream length and ask which, if any, reproduces the *whole*
fingerprint at once — not one statistic at a time.

Real fingerprint (agent-045, 525 digits row-major, letters stripped):
mod-10 steps `0:0, 1:6, 2:46, 3:92, 4:75, 5:66, 6:76, 7:85, 8:50, 9:28`;
signed +1 = 5 vs −1 = 26; ±3/±4 mod-10 share 62.6%; mean |step| 3.887;
step ACF(1) −0.485; no equal digits at lags 1–3; lag equality peaks at
9:89, 10:92, 19:99, 28:104, 29:105 (iid ≈ 52); repeat gaps min 4,
mode 9–10, max 22; every length-10 window count-spread ≤ 2; 17/21 rows
have each digit 2–3 times; final counts range 43–61; P phase (17 mod 26)
digits only {0,1,6,7,8} — 20/20 inside the 6-arc {6,7,8,9,0,1},
17/20 inside the best 5-arc.

## Script

`tools/ci/sim_076_generator.py` — stdlib only, deterministic.
1000 replicates per generator, stream length 525, one
`random.Random(76076 + generator_index)` per generator. Prints summary
statistics only (real value, sim mean/sd, percentile of the real value
in the sim distribution, `***` flag at percentile ≤ 0.005 or ≥ 0.995).
No oracle candidates, nothing key-shaped is generated. Parse sanity
asserts pin the extraction to agent-045's exact counts (step0 = 0,
+1 mod = 6, −1 mod = 28, signed +1/−1 = 5/26, lag 1–3 equality = 0,
P distinct = 5, P best-5-arc = 0.85, P best-6-arc = 1.0), so a CI
failure there means the stream extraction changed, not a discovery.

### Generators (11)

| Generator | Rule |
|---|---|
| `iid_baseline` | uniform 0–9 (calibration) |
| `shuffle_bag_0_9` | concatenated random permutations of 0–9, truncated at 525 |
| `rejection_norepeat_lag1/2/3` | uniform among digits not in previous k |
| `balanced_window10` / `balanced_window20` | uniform among digits with minimal count in last 10 / 20 |
| `balanced_window10_norepeat3` | balanced-window-10, previous 3 also banned |
| `markov_step_suppressed` | order-1 Markov, transition weights by mod-10 step: step 0 banned, step +1 × 0.1, all other steps equal (hand-set, **not** fitted) |
| `markov_step_fitted` | same, weights = real mod-10 step counts + 0.5 smoothing |
| `markov_step_fitted_norepeat3` | fitted weights + previous 3 banned |

### Fingerprint metrics (per replicate)

Digit-count range; mod-10 step table (mean counts + L1 distance to
real, per step); +1/−1 suppression (mod and signed); ±3/±4 share;
mean |step|; step ACF(1); lag equality at lags 1,2,3,4,5,9,10,19,26,
28,29; repeat-gap mean/sd/min/max, fraction of gaps in 8–11,
per-digit mean-gap range; length-10 window spread mean/max; fraction
of length-5 windows all-distinct; balanced rows (of 21); P-arc:
distinct digits and best 5-/6-arc coverage at phase 17 specifically,
plus min distinct and max best-5-arc coverage over all 26 phases
(the multiple-comparisons control for the P anomaly).

## Analytic predictions (what CI should show, derived before running)

**The symmetry argument is the sharpest tool here.** Shuffle-bag,
rejection, and balanced-window generators are invariant under digit
reflection d → −d (mod 10), so their +1 and −1 step counts are
exchangeable: E[+1] = E[−1] exactly, for every variant, no parameter
tuning escapes it. Real is 6 vs 28 (mod) / 5 vs 26 (signed).
Conditioning on the total 34, symmetry gives +1 ~ Binomial(34, ½),
P(+1 ≤ 6) ≈ 2×10⁻⁴. Prediction: every label-symmetric generator
flags `plus1_mod`/`plus1_signed` in the extreme low tail (and −1
high) simultaneously — i.e. **no purely label-symmetric constrained
sampler explains the stream**, however well it does on balance/gaps.
Whatever generated the digits either broke reflection symmetry
(step-dependent weights, a value-dependent rule, an arithmetic
construction) or the asymmetry is a ~1-in-5000 fluke layered on top
of a symmetric process. The simulation quantifies the fluke price
per family instead of asserting it.

Per family:

- **iid**: fails everything (lag 1–3 equality ≈ 52 each vs 0, step0
  ≈ 52 vs 0, gaps geometric). Calibration only.
- **Shuffle-bag**: counts 52–53 each (real range 43–61 → extreme);
  within-bag steps uniform over mod steps 1–9, so +1 mod ≈ 58 vs 6;
  boundary repeats give lag-1 equality ≈ 5, lag-2/3 small but
  nonzero vs real 0; gap clock tight (mean 10) but gap min can be 1.
  Explains balance, fails counts, +1, lag 1–3 zeros.
- **Rejection lag-3**: lag 1–3 zero by construction; counts drift
  like real; but next digit is uniform over 7 allowed, so steps are
  near-uniform over allowed values: +1 mod ≈ 50, ±3/±4 share far
  below 62.6%, mean |step| below 3.887, gap distribution wider than
  real (no clock forcing recurrence ~9.5), window spread larger.
  Lag-1/2 variants additionally fail the lag-2/3 zeros.
- **Balanced windows**: tightest gap clock and window spread
  (window-10 spread ≤ 1 by construction vs real max 2 — possibly
  *too* tight, an extreme flag in the other direction); counts too
  equal; steps still value-blind, so +1 unsuppressed and ±3/±4
  share too low. Window-20 relaxes counts toward real.
- **Markov step-suppressed (generic)**: +1 suppression by
  construction and step0 = 0, but other steps near-uniform →
  ±3/±4 share and mean |step| too low; lag-2/3 repeats occur
  (real 0); no gap clock, window spread and count range drift
  iid-like. Tests whether +1 suppression *alone* induces the rest
  (prediction: no).
- **Markov step-fitted**: step table matches **by construction —
  circular for all step metrics, which must be ignored for this
  variant**. The real test is transfer: does a step-only Markov
  chain induce lag-9/10/19/28/29 equality peaks, the gap clock,
  window balance, row balance, step ACF −0.485? Prediction: ACF
  partially (bounded digits + large steps mean-revert), lag/gap/
  balance largely no. `+norepeat3` adds the lag 1–3 zeros by
  construction; transfer metrics remain the test.
- **P-arc, all generators**: none is phase-aware, so phase-17
  distinct/best-arc should sit at the same distribution as any
  phase; real (5 distinct, 6-arc coverage 1.0) is predicted extreme
  at phase 17 for every generator, and the max-over-26-phases
  metrics price the multiple-comparisons discount (agent-045:
  any-phase p ≈ 0.0047 iid). If even the fitted Markov leaves P
  extreme, the phase effect is a separate mechanism from the
  step/balance process — consistent with agent-045's verdict.

## Decision rules (pre-registered)

- A generator family is a *plausible sole mechanism* only if the real
  value sits in the central 99% (percentile 0.005–0.995, no `***`)
  on essentially all non-by-construction metrics. One extreme flag
  on a core metric (plus1, lag profile, gap clock, count range,
  window spread) rejects it as the sole mechanism.
- By-construction matches (rejection lag zeros, fitted-Markov step
  table, balanced window spread) count for nothing; only transfer
  metrics judge those variants.
- If every family is rejected on a *different* core metric, the
  conclusion is a composite mechanism (e.g. step-asymmetric weights
  + no-repeat constraint + phase effect), and the flag pattern per
  family says which ingredient each family is missing.
- Percentiles are descriptive (1000 replicates, resolution 0.001),
  not corrected across the ~35 metrics; a lone marginal flag is
  weak, a cluster on related metrics is the signal.

## Running

Not run locally (seat instruction). CI wiring is the integrator's
one line — the current workflow does not yet invoke `tools/ci/`:

```yaml
- name: Agent 076 generator simulation
  run: python tools/ci/sim_076_generator.py
```

Expected cost: 11 generators × 1000 replicates × 525 digits, pure
Python — order tens of seconds. Output is summary tables only.

## Next (after CI output exists)

- Read the `***` pattern per family against the predictions above;
  any family *not* flagging where predicted is the surprise worth a
  seat.
- If composite mechanism is the verdict: fit step weights + lag-3
  ban jointly is already in (`markov_step_fitted_norepeat3`); the
  open ingredient would be the phase/P-arc mechanism and the
  per-digit frequency tilt (digit 2 vs 9 mean gaps 8.65 vs 12.21),
  which no generator here models — a value-weighted variant
  (per-digit base rates) is the natural follow-up seat.
- Do not re-litigate deterministic step rules (agent-045, dead).
