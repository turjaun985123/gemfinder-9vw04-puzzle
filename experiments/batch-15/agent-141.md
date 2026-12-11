# Agent 141 — Fingerprint metric suite v2: exact metrics + null distributions

**Candidates checked: 0 locally, 0 oracle (pending CI simulation).
Hits: 0. NOT SOLVED.**

Seat 141/200, batch 15 (digit-generator fingerprint). This seat builds
the ruler the rest of batch 15 (142–150) is scored against: one exact,
pre-registered metric suite for the 525-digit stream, plus null
distributions under iid-uniform and shuffled-real-digit controls,
simulated in CI only. It proposes no generator and checks no candidate.

## Hypothesis

The digit stream's structure (agent-045, confirmed in synthesis
091/097/099) is real and generator-discriminating, but batch 15 cannot
rank generator families (rejection sampler, step-kernel Markov,
shuffle-bag, letter-conditioned, human typing, PRNG, low-discrepancy,
encoded payload) unless every family is scored on the *same* exact
metrics against the *same* nulls, with post-hoc maximisations (best
arc, min distinct over letters) applied identically to real and null
streams. Null hypothesis for this seat: the stream is exchangeable —
either iid uniform digits, or a uniform permutation of its own digits
(letters fixed in place). Rejecting the first says "not iid";
rejecting the second, which preserves marginals exactly, says the
*ordering / letter alignment* itself carries structure. Any generator
that cannot beat both nulls on the core metrics below is not the
mechanism; any that matches the real values inside the nulls' central
range on core metrics *and* reproduces the extreme ones earns the next
seat.

## Method

Script: `tools/ci/check_141_gen.py` (stdlib only, deterministic).
**Pre-registered cap: 4,000 replicates per null = 8,000 simulation
offers total, 0 oracle checks (bound ≤20,000 offers).** Seeds:
iid `Random(141001)`, shuffled `Random(141002)`. Stream: row-major
digits from `data/grid.txt` (21×50, 525 letter+digit pairs), letters
fixed at their real positions in every replicate, so letter-conditioned
metrics test digit↔letter alignment, not letter placement. Sanity
asserts pin extraction to agent-045's published counts (marginals,
mod-10 step table, signed +1/−1 = 5/26, lag 1–3 equality = 0,
P digit set {0,1,6,7,8}, grey O digits `10219675314392290314`, letter
cycle `TUVWYZROBMJKHLXQNPACDEFGIS`); a CI failure there means parsing
changed, not a discovery. Output is counts/statistics only: per metric,
real value, null mean/sd, and percentile of the real value,
`pct = (#{sim<real} + 0.5·#{sim==real})/4000`, flagged `***` at
pct ≤0.005 or ≥0.995. Flags are descriptive and uncorrected across
~140 metrics (expect ~1–2 flags per null by chance alone); a *cluster*
on related core metrics is the signal, a lone marginal flag is not.
Shuffled-null marginal metrics are identical to real by construction
(pct = 0.5) and must be ignored for that null.

### Metric suite v2 (exact definitions; script is normative)

All counts over the 525 digits / 524 adjacent steps unless stated.

1. **Marginals**: count per digit 0–9; chi² vs uniform (expected 52.5);
   range; sd of counts; Shannon entropy (bits); digit mean/variance.
2. **Lag equality 1–10**: `#{i : d[i]=d[i+lag]}` per lag.
3. **Steps**: mod-10 step counts 0–9; signed step counts −9…+9;
   |step| counts 0–9; mean, mean |step|, variance; signed ±3/±4 share;
   mod-{3,4,6,7} share; distinct bigrams (of 100); 10×10 transition
   chi² vs independence.
4. **+1 suppression**: mod +1 and −1 counts and their difference;
   signed +1 and −1 counts and their difference. (Ratio omitted:
   unstable at count 5–6; difference + percentile carries the signal.)
5. **Letter-conditioned arcs**: per letter of the 26-cycle
   (n=21 for the first five cycle letters, n=20 for the rest):
   distinct-digit count, best contiguous mod-10 arc coverage at widths
   5 and 6 (maximised over all 10 arcs, identically in nulls), chi² vs
   uniform. Aggregates: min/mean distinct, max/mean best-5-arc,
   max best-6-arc, max/mean chi² — these price the multiple-comparisons
   discount for singling out P. P-specific: count per digit, distinct,
   best-3/4/5/6-arc coverage, fraction in the specific arc
   {6,7,8,9,0,1}, fraction in the specific set {0,1,6,7,8}, mean
   digit, chi² vs uniform. The two specific-set metrics are post-hoc
   (chosen from the real stream); only their *maximised* counterparts
   (best-arc, max-over-letters) have honest nulls — the specific ones
   are reported for continuity with 045/076, not as evidence alone.
6. **Runs**: sign runs of signed step with zero steps compressed out
   (real stream has none; nulls do — compression is the stated rule):
   run count, max/mean length, length histogram 1/2/3/4/5+, up/down
   step counts.
7. **Autocorrelation**: digit ACF lags 1–10 and signed-step ACF lags
   1–5, Pearson form `Σ(x_i−x̄)(x_{i+lag}−x̄)/Σ(x−x̄)²`;
   `Var(d[i+k]−d[i])` for k = 1,2,5,10,20 (diffusion check).
8. **Repeat gaps**: distance to previous occurrence of same digit —
   mean, sd, min, max, fraction in 8–11, fraction ≤3, range of
   per-digit mean gaps.
9. **Windows/blocks**: overlapping window-4 and window-5 all-distinct
   fractions; window-10 digit-count spread (max−min count) mean/max;
   non-overlapping blocks of 10/25/26/50 (tail remainder ignored):
   mean spread, mean chi² vs uniform, fraction all-digits-present,
   fraction balanced (spread ≤1); balanced rows of 21 (each digit
   2–3 times in a 25-digit row).

**Core metrics** (pre-declared for batch-15 scoring; the rest are
diagnostic): `lag_eq_1..3`, `step_mod_0`, `plus1_mod`, `minus1_mod`,
`plus1_signed`, `step_share_mod_3467`, `step_mean_abs`, `step_acf_1`,
`digit_acf_9`, `digit_acf_10`, `gap_frac_8_11`, `gap_min`,
`window10_spread_max`, `balanced_rows_of_21`, `P_distinct`,
`P_best6arc`, `letter_min_distinct`, `letter_max_best5arc`,
`marginal_range` (iid null only).

## Evidence

Prior exact values this suite must reproduce (agent-045; 076 design;
091/097/099 syntheses; rounds 1 + batches 11–14: 140/200 agents,
hits 0, NOT SOLVED):

- Marginals 0:52, 1:51, 2:61, 3:58, 4:54, 5:53, 6:55, 7:53, 8:45,
  9:43 (near-uniform, chi²≈4.96 df 9 per 097) — marginals alone will
  *not* reject iid; that is why the shuffled null matters.
- No equal digits at lags 1–3 (0/524, 0/523, 0/522 vs ~52 expected
  each under either null: iid E=524/10≈52.4 at lag 1; shuffled
  E≈52.0 from Σc(c−1)/(525·524)≈0.0992 per pair). Lag-equality peaks
  at 9:89, 10:92 (045; lags 19/28/29 also peak but are outside the
  pre-registered 1–10 window here — digit ACF/gaps carry that signal).
- Mod-10 steps 0:0, 1:6, 2:46, 3:92, 4:75, 5:66, 6:76, 7:85, 8:50,
  9:28 (iid/shuffled E≈52.4/≈52 per step); signed +1 = 5 vs −1 = 26;
  mod ±3/±4 share 62.6%; mean |step| 3.887 (iid E|step| = 3.3).
  Reflection symmetry (076): any label-symmetric generator has
  E[+1]=E[−1]; conditioning on mod total 34, P(+1≤6)≈2×10⁻⁴ — the
  +1 suppression is the sharpest single discriminator and is a core
  metric in both readings.
- Step ACF(1) = −0.485; sign runs 351 (lengths 1:212, 2:106, 3:32,
  4:1); repeat gaps min 4, mode 9–10, max 22; every window-10 spread
  ≤2; 17/21 balanced rows; window-5 all-distinct 515/521.
- P pairs (n=20) only digits {0,1,6,7,8}, 20/20 in arc {6,7,8,9,0,1},
  17/20 in best 5-arc; specific-phase p≈0.00015 iid, any-of-26
  p≈0.0047 (045) — hence both P-specific and max-over-letters metrics.
  Agent-076's CI simulation already showed no tested
  label-symmetric/constrained sampler reproduces the whole fingerprint
  (~24–31 metrics extreme per family, 097); v2 adds the shuffled-real
  null (076 had generator families, not a marginal-preserving null),
  lags 4–10, full signed/|step| tables, letter aggregates, runs,
  ACFs, and block counts at three extra block sizes, so 142–150 score
  against one frozen ruler instead of re-deriving metrics per seat.

Analytic predictions for CI (derived before running): iid and shuffled
nulls agree closely on order metrics (marginals near-uniform), so real
should flag `***` low on `lag_eq_1..3`, `step_mod_0`, `plus1_mod`,
`plus1_signed`, `gap_frac_le3`, `window10_spread_max`, `P_distinct`,
`letter_min_distinct`; `***` high on `step_share_mod_3467`,
`step_mean_abs`, `lag_eq_9/10`, `gap_frac_8_11`, `sign_runs`,
`balanced_rows_of_21`, `P_best6arc`, `letter_max_best5arc`; step ACF(1)
extreme low. Marginals/entropy/digit mean should *not* flag vs iid,
and cannot flag vs shuffled. If any core prediction fails to flag, the
corresponding 045-era claim was weaker than quoted and batch 15 must
down-weight it — that is a result, not a script bug (sanity pin first).

## Candidates / simulations checked

- Locally: **0** (no local builds/tests/simulations; reading and
  static reasoning only).
- Pending CI: 8,000 simulated streams (4,000 iid + 4,000 shuffled),
  0 oracle checks, cap 20,000 offers pre-registered in the script.
  Coordinator wires one CI line:
  `python tools/ci/check_141_gen.py`.

## Hits

0. No candidate is generated or oracle-checked by this seat; a hit is
impossible here by construction. (Programme: hits 0, NOT SOLVED.)

## Verdict

**Pending CI — no simulation result is claimed.** The deliverable is
the frozen suite + dual nulls + decision rule: a batch-15 generator
family is a plausible sole mechanism only if, scored by this identical
`metrics()` function, its simulated distribution covers the real core
values centrally (its own percentiles of real within 0.005–0.995 on
essentially all core metrics, by-construction matches excluded per
076's rule). Against the two nulls here, the prediction is that real
flags extreme on nearly every core metric under *both* nulls — i.e.
structure lives in ordering and letter alignment, not marginals — with
+1 suppression and the P-arc as the two features no label-symmetric,
phase-blind process can produce. CI output either confirms that
pattern (ruler ready for 142–150) or names which core claim collapses.

## Next step

Coordinator: wire `check_141_gen.py` into batch-15 CI, publish the
metric table + extreme-flag counts, and require seats 142–149 to import
or replicate this exact `metrics()` definition (same arc maximisation,
same run compression, same block remainders) when scoring their
generators; seat 150 reports the residual gap as the set of core
metrics no family covered. Do not re-litigate deterministic step rules
(045, dead) or add metrics post-hoc after seeing null percentiles —
new metrics need a new pre-registration.
