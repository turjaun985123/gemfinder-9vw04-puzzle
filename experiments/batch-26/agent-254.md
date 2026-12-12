# Agent 254 — Fingerprint comparison: puzzle-first vs key-first vs null

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Script: `tools/ci/check_254_puz.py` (written, syntax-checked,
**not run locally**; CI only, counts/statistics only).
No commit from this seat.

Sources: agent-244 (frozen 18-metric vector, filler, seam model,
gate/bands), agent-250 (P1–P6 symmetric-accounting rules, S3
materiality bar, P3: direction verdict belongs to 259/260),
agent-249 (operational null definition; weights K 10.2 / P 6.5 /
N 83.4 judgement; flip LRs 20/30), batch-25 README (key-first
K-STRAINED as simulated, CI 48929721987 GREEN).

## Question

On 244's frozen metric vector, computed identically and charged
symmetrically (250 P1/P2), can digit fingerprints separate the
three families — puzzle-first (P), key-first (K), operational
null (N) — and where does the real grid fall? This seat is a
fingerprint input to 259; it issues **no direction verdict**
(250 P3) and authorises no candidate lane (250 S6).

## Families (fixed before any run)

One shared generic filler for all three, so construction is the
only difference: 244/238 `rejection_dist2` (sequential, uniform
among digits not in previous 3, linear |d − prev| ≥ 2).

- **P puzzle-first:** homogeneous filler over all 525 cells,
  nothing pre-fixed. Grid/puzzle made first, key derived or
  fitted afterwards; the digit stream carries no seam.
- **K key-first:** 244 retrofit pooled in equal thirds —
  `contig36` / `contig52` / `scattered52` payload pre-fixed
  (uniform digits, conditioned on lag-1–3 no-equal among payload
  cells), filler lookahead so lag-1–3 = 0, dist ≥ 2 **not**
  enforced into payload cells. That asymmetry is the seam.
- **N operational null** (249: flawed-fixed / no-fixed, no
  recoverable extraction): **not a third digit generator.** A
  flawed or absent extraction can sit on either construction, so
  N is an explicit 50/50 mixture — each N stream is P-generated
  or K-generated (variant uniform) by coin flip, independently
  simulated. Analytic consequence, stated in advance:
  L_N = ½L_P + ½L_K, hence LR(P/N) ≤ 2 and LR(K/N) ≤ 2 for
  *any* digit fingerprint (log₁₀ ≤ 0.301, below 250 S3's
  materiality bar log₁₀ LR ≥ 1). **No digit metric can materially
  favour P or K over N.** A Gaussian-NB score claiming otherwise
  is model-misspecification artefact and is downgraded by the
  pre-registered rule below. N scoring over the worse of P/K is
  possible but only via its other component, and is relabelled
  as such — never independent null evidence. Against 249's flip
  bars (LR ≥ 20 for K over N, ≥ 30 for P over N), digit
  fingerprints are therefore *structurally incapable* of flipping
  the ranking; that bound is a result of this seat regardless of
  CI numbers.

## Symmetric accounting (250 P1/P2)

- **Frozen vector:** 244's 18 metrics verbatim — `plus1, minus1,
  share34, step_chi2, lag4, lag9, lag19, lag29, marginal_range,
  gap_max, win10_distinct, min_phase_distinct, len7_pairs,
  lag29_run, scan36_plus1_max, scan52_plus1_max,
  scan52_share34_min, scan52_distinct_min`. None dropped, none
  added, no selection on the test half.
- **Fit/transfer:** the filler was fitted to the real step
  distribution (188/238), but all three families share it, so
  the fitted component cancels in every pairwise contrast: all
  18 metrics are transfer metrics *for the contrasts*. Absolute
  goodness of fit is reported separately (metrics beyond 3 sd
  per family, 54 family×metric pairs, multiplicity noted) and
  credited to nobody — a family "matching" steps it was fitted
  to earns nothing (250 §1/S4).
- **Equal charges:** identical replicate counts, train/test
  split, payload size/location priors (K and N's K-half),
  per-metric logLR cap (±4, as 244), gate and bands for every
  pair. Colour/grid-size/token choices (245/246) lie outside
  the digit vector: charged to no family, credited to none
  here, and 259 must price them symmetrically (250 S5/P2).
  No parsimony bonus beyond the LR itself.

## Scoring, gate, bands (pre-registered)

Cap: 3 families × 4,500 = **13,500 streams ≤ 20,000**; first
2,250 per family train, last 2,250 hold-out test; seeds
254001–254003; K variants exactly 1,500 each; truncated = 0 by
construction (banned set ≤ 8 < 10, asserted lag-1–3 = 0).

Per family per metric, Gaussian train mean/var (floored 1e-6).
Pairwise logLR = sum over all 18 metrics of per-metric Gaussian
logLR capped at ±4. Naive-Bayes independence is false (metrics
correlate), so calibration is by empirical test percentiles,
as in 244, never raw magnitude alone.

1. **Identifiability gate, per pair:** AUC of pairwise logLR on
   test. Below 0.70, that pair is
   `nonidentifiable_on_frozen_vector`; its real score is
   printed but not read as evidence.
2. **Bands (gate passed):** A favoured over B iff
   logLR_real(A/B) ≥ ln 10 (log₁₀ LR ≥ 1, 250 S3 materiality)
   and real above the 95th percentile of B test scores;
   symmetric for B over A; otherwise `inconclusive`. Strong
   flag at log₁₀ LR ≥ 2.
3. **Mixture downgrade:** P-or-K favoured over N is capped at
   `compatible_at_most_mixture_bound_*_over_null` whatever the
   NB number; N favoured over P/K is labelled
   `null_mixture_favoured_over_*_via_other_component`.
4. Per-metric test AUCs for all three pairs are descriptive
   only (discriminating flag at AUC ≥ 0.65 or ≤ 0.35, as 244).

Analytic expectations, stated in advance: `plus1` and the scan
metrics should separate K from P (payload steps allow +1 at
~uniform rate; filler almost only via 9→0), lag/gap/phase
metrics should sit near AUC 0.5 (clock-driven, 238), and both
P-vs-N and K-vs-N gates should be weaker than P-vs-K because N
is half-identical to each. Real `plus1 = 6` is low, so *if* the
P-vs-K gate passes, the prior expectation is a puzzle-leaning
or inconclusive score — a prediction to check in CI, not a
result. Absolute fit is expected to strain all three families
on some metrics (the filler is the closest generic model, not
an identified generator; batch-24 closure stands).

Scope limits, fixed now: one generic filler, uniform payload
digits, 50/50 null mixture. A payload with its own step
structure, a filler enforcing dist ≥ 2 into payload, a
seam-erasing re-roll, or a null mixture weighted far from 50/50
would each move the numbers; the LR ≤ 1/w bound generalises
(w = that component's mixture weight), so no plausible weight
reaches 249's flip bars either. Either fingerprint outcome is
provenance only: it identifies no payload, seed, or key
material, reopens neither grey nor generator (250 §5), and
does not touch the MITM lane (250 §6).

## Verdict

Pre-CI verdict, on the design alone: **digit fingerprints
cannot materially favour puzzle-first or key-first over the
operational null** (mixture bound log₁₀ LR ≤ 0.301 < 1), so
this vector cannot flip 249's N-led weights in either
direction; at most it can favour P over K or K over P as a
fingerprint input to 259, and only if that pair's
identifiability gate passes in CI. The P-vs-K fingerprint
verdict itself is whatever CI prints under the gate/bands
above — not asserted here, not run locally. Puzzle remains
NOT SOLVED.

## Candidates checked

0. No candidate was constructed, checked, or printed; no
simulation was run locally.

## Hits

0.

## Next step

Coordinator: add `tools/ci/check_254_puz.py` to the batch-26 CI
run; read P-vs-K only through its gate and bands, read both
null pairs only through the mixture downgrade, and hand the
three pair verdicts plus absolute-fit counts to seat 259 as
fingerprint input (not as a direction verdict). If the P-vs-K
gate fails, record construction direction as non-identifiable
on the frozen digit vector and do not commission further
digit-fingerprint direction seats without a named payload
encoding or author evidence.
