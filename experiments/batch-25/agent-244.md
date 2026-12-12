# Agent 244 — Construction-direction fingerprint: forward vs retrofit

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Script: `tools/ci/check_244_retro.py` (written, syntax-checked,
**not run locally**; CI only, counts/statistics only).

Sources: PUZZLE.md (36-char mask, 51/52-char WIF, grid facts),
batch-24 README (all simple RNG/spreadsheet/constrained models
rejected as sole mechanism; generator closed provenance-only),
agent-238 (joint constrained-model head-to-head; metric suite and
real anchors reused here).

## Question

238 asked *which filler* could have made the digits. This seat asks
the orthogonal direction question: was the grid generated
**forward** (grid-first: one homogeneous constrained filler over all
525 digits), or **retrofit** (payload-first: a subset of positions
fixed first — e.g. key-derived material — and the rest filled
around it)? A retrofit leaves seams only if the filler treats
payload cells differently from its own cells; this seat measures
whether any location-blind metric can see those seams at all, before
anyone reads the real grid as direction evidence.

## Models (fixed before any run)

One generic constrained filler for both hypotheses, so direction is
the only difference: sequential, uniform among digits not in the
previous 3 with linear |d − prev| ≥ 2 (agent-188/238
`rejection_dist2`; plain `rejection_k3` is already dead on +1/−1
label symmetry, so it would confound direction with filler choice).

- `forward`: filler over all 525 cells, nothing pre-fixed.
- `retro_contig36` / `retro_contig52`: contiguous payload block
  (36 = author's mask scale, 52 = WIF scale), uniform random offset.
- `retro_scattered52`: 52 uniformly random payload positions.

Payload digits are iid uniform, rejection-conditioned on no equal
digits at lags 1–3 among payload cells. Unconditioned contiguous
payload would violate the observed lag-1–3 = 0 almost surely, so it
is already excluded by the real anchor and is not simulated — the
live retrofit is the conditioned one. The filler additionally may
not equal a payload digit within the next 3 positions (lookahead),
so lag-1–3 = 0 in every simulated stream (asserted in CI), but it
does **not** enforce |d − prev| ≥ 2 *into* a payload cell: steps
into/inside payload are uniform-shaped, steps inside filler are
dist-constrained. That asymmetry is the seam under test. Banned set
≤ 8 digits, so the filler never dead-ends; truncated = 0 by
construction, not by dropping.

## Metric suite and pre-registered LR scoring

18 location-blind metrics: `plus1, minus1, share34, step_chi2,
lag4, lag9, lag19, lag29, marginal_range, gap_max, win10_distinct,
min_phase_distinct, len7_pairs, lag29_run` (238 suite, trimmed) plus
scan statistics aimed at a contiguous seam: `scan36_plus1_max,
scan52_plus1_max, scan52_share34_min, scan52_distinct_min` (max/min
over all windows of that length; payload location unknown, so no
metric may use it). Lag-1–3 is sanity only.

Cap: 4 models × 2,500 = **10,000 streams ≤ 20,000**. First 1,250 per
model train, last 1,250 hold-out test; seeds 244001–244004.

1. **Discrimination first, real grid second.** Per metric, AUC of
   retro-pooled vs forward on the *test* half. Discriminating iff
   AUC ≥ 0.65 or ≤ 0.35. Metrics that cannot separate simulated
   classes are excluded from scoring — they cannot testify about
   the real grid either.
2. **Likelihood-ratio-style score:** per discriminating metric, a
   Gaussian log-LR (train mean/var per class, per-metric log-LR
   capped at ±4 so no single Gaussian tail dominates), summed.
   Naive-Bayes independence is false for these correlated metrics,
   so the raw sum is never read alone: it is calibrated against the
   empirical test-half log-LR distributions (real percentile within
   forward test scores and within retro test scores).
3. **Identifiability gate:** AUC of the total log-LR classifier on
   test. Below 0.70, the suite is declared weak and the real score
   is reported but **not** read as direction evidence.
4. **Verdict bands** (gate passed only): logLR_real ≥ +3 and real
   above the 95th percentile of forward test scores →
   `retrofit_favoured`; logLR_real ≤ −3 and real below the 5th
   percentile of retro test scores → `forward_favoured`; otherwise
   `inconclusive`. Per-variant log-LRs (contig36 / contig52 /
   scattered52 vs forward) are printed secondarily, same
   discriminating set, no separate verdict — variant-shopping after
   seeing the pooled result is disallowed.

Analytic expectations, stated in advance: global `plus1` should
discriminate scattered/contiguous retrofit (payload-internal and
into-payload steps allow +1 at ~uniform rate; filler allows it
almost only via 9→0), and the scan metrics should discriminate
contiguous payload more strongly than scattered. Lag/gap/phase
metrics, which 238 showed are mostly clock-driven, should sit near
AUC 0.5. The real grid's `plus1 = 6` total is low, so *if* the gate
passes, the prior expectation is a forward-leaning or inconclusive
score — but that is a prediction to be checked in CI, not a result.
A `weak_suite_direction_nonidentifiable` outcome is a real finding,
not a failure: it would close "the digits look retrofitted/forward"
arguments from this metric family permanently.

Scope limits, fixed now: this tests one generic filler and uniform
payload digits. A payload with its own step structure (e.g. actual
Base58-derived digits), a filler that also enforces dist ≥ 2 into
payload cells, or a payload re-rolled until seams vanish would each
erase the seam by construction and are outside this seat; a
forward-favoured verdict therefore rules out only the generic
conditioned-retrofit above, never retrofit in general. Either
verdict is provenance only (batch-24 closure): it identifies no
payload positions, no seed, and no key material, and authorises no
oracle candidates.

## Candidates checked

0. No candidate was constructed, checked, or printed; no simulation
was run locally.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: add `tools/ci/check_244_retro.py` to the batch-25 CI
run and read it only through the gate and bands above. Carry the
discriminating-metric list and verdict into batch-25 synthesis;
if the gate fails, record construction direction as
non-identifiable from digit fingerprints and do not commission
further direction seats without a named payload encoding or author
evidence.
