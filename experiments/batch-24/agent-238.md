# Agent 238 — Digit constraints: no-equal-lag generative models

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Script: `tools/ci/check_238_gen.py` (written, syntax-checked,
**not run locally**; CI only, counts/statistics only).

Sources: agent-188 (two-stage programmatic process; distance-based
selection as a plausible author-code shape for the +1 suppression;
seed search closed), agent-194 (generator = provenance-only, closed
as a key-recovery lead; batch-15 classes all rejected as sole
mechanism; length-7 repeats at distance 29 the one unpriced
statistic, with a pre-registered pricing design in its §3).

## Question and what is new here

Batch 15 tested rejection (142), Markov/step kernels (143), and
shuffle-bags (144) separately, with different variants, metrics, and
replicate counts. This seat is one joint head-to-head: **every**
variant is hard-constrained to the observed no-equal-digit rule at
lags 1–3, all six variants share one metric suite, one stream
length (525), and one replicate count, so the three families —
rejection, shuffle-bag, Markov — are directly comparable on
structure none of them was built or fitted to match. Agent-194 §3's
two repeat statistics are folded in as held-out metrics rather than
run as a separate pricing seat.

This does not reopen agent-194's verdict. Whatever survives is a
provenance statement about code shape (188), not an identification,
not a seed space, and not key material: the digits are already known
exactly, and generator ID adds no key bits absent an evidenced
seed = key/payload link (194 §1, §4).

## Models (fixed before any run)

All streams length 525; all ban a digit equal to any of the previous
3 (asserted per simulated stream in CI).

| Model | Mechanism | Fitted to real? |
|---|---|---|
| `rejection_k3` | uniform among digits not in previous 3 (sequential form of whole-stream rejection, agent-142 symmetry) | no |
| `rejection_dist2` | uniform among digits not in previous 3 with linear \|d − prev\| ≥ 2 (agent-188 shape; 9→0 wrap allowed, breaking +1/−1 symmetry) | no |
| `shuffle_bag10_rej` | permutation blocks of 0–9, reshuffled until block+boundary lag-1–3 ban holds; final block truncated to 5 | no |
| `shuffle_bag25_greedy` | 21 row-sized blocks; bag = 2 copies/digit + extra copy of 5 uniformly chosen digits; draw a remaining copy uniformly among copies not in previous 3; dead end restarts the block (restarts counted) | no |
| `markov_step_ban` | iid mod-10 steps fitted to the real step histogram (α=0.5), renormalised over steps landing outside previous 3 | step histogram |
| `markov_order1_ban` | order-1 transition matrix fitted to the real stream (α=0.5), renormalised over digits outside previous 3 | transitions |

## Metrics and circularity discipline

- **Sanity only, never evidence:** lag1/lag2/lag3 equality counts
  (0 by construction in every model; real = 0/0/0). Step metrics
  (+1 count, −1 count, ±3/±4 share) are also sanity-only for the two
  fitted Markov models; they are core evidence only for the four
  unfitted models.
- **Core held-out metrics (all models):** lag equality counts at
  lags 4, 9, 10, 19, 26, 28, 29 (real anchors asserted in CI:
  89/92/99/104/105 at lags 9/10/19/28/29, agent-194 §2.1); marginal
  count range; repeat-gap mean, gap-9/10 count, max gap (the ~9.5
  gap clock); mean distinct digits in sliding 10-windows; P-phase
  (index 17 mod 26) distinct count (real 5, asserted) and minimum
  distinct count over all 26 letter phases; length-7 repeat-pair
  count (unordered occurrence pairs sharing a length-7 substring —
  a pair count, not agent-194's maximal-substring T1; the two known
  repeats at distance 29 contribute at least 2); max run of
  consecutive lag-29 equalities (real ≥ 7 by those repeats).
- Real anchors asserted before any simulation: lag1–3 = 0,
  +1 = 6, −1 = 28, ±3/±4 count = 328, lag9/10/19/28/29 as above,
  P distinct = 5. An assertion failure means extraction changed,
  not that a model won.

## Cap and output discipline

6 models × 2,000 replicates = **12,000 simulated streams ≤ 20,000
cap**. Deterministic seeds 238001–238006. Simulated streams are
summarised in memory and never printed; output is counts/statistics
only (real value, sim mean, below/equal counts, extreme/core flags,
per-model summary). `candidates_checked=0 hits=0` by construction.
Bag attempt/restart budgets are counted (`work_count`); a stream
exceeding its budget is counted `truncated`, excluded, and makes
that model's verdict `inconclusive_truncated` — never silently
dropped (expected truncated = 0).

## Pre-registered reading rule

Extreme flag: real percentile ≤ 0.005 or ≥ 0.995 in the model's sim
distribution (percentile = (below + 0.5·equal)/reps).

- **0 core extreme flags → survives** as a sole-mechanism shape.
- **1–2 core flags → borderline/inconclusive** (metrics are
  correlated; flags are uncorrected across ~16–19 core metrics, so
  a small count is not a rejection).
- **≥3 core flags → rejected as sole mechanism.**

Analytic expectations, stated in advance so CI cannot be
rationalised after the fact: `rejection_k3` should fail on steps by
label symmetry (+1 ≈ −1 ≈ 524/9 ≈ 58 vs real 6/28; ±3/±4 share
≈ 4/9·524 ≈ 233 vs 328 — agent-142). `shuffle_bag10_rej` should
fail on lag4–9 equality (distinct digits inside a block suppress
short-lag repeats far below the real clock). `shuffle_bag25_greedy`
should show a too-small marginal range and too-regular gaps.
`rejection_dist2` is the live unfitted candidate: it is the only
variant with a mechanism for +1 suppression. The Markov pair should
pass step sanity by construction; their test is whether fitted
one-step structure plus the lag ban generates the gap clock, the
lag-19/28/29 harmonics, the P-arc, and the length-7/lag-29 repeat
clustering for free — agent-143 predicts it does not.

Consequences, fixed now: a surviving model adds one named code
shape to the provenance record for batch-24 synthesis (seat 240)
and nothing else — no seed search, no oracle candidates, no
period-29 lane (agent-194 §3–4). If every model is rejected, that
re-confirms 194's composite/underdetermined verdict under a single
joint protocol, and the length-7 statistic is priced as
clock-correlation/selection noise if any core-surviving-or-borderline
model produces `len7_pairs`/`lag29_run` at the real level with
percentile inside (0.01, 0.99); if instead both repeat metrics are
extreme under **every** model, record repeat clustering as a real
extra fingerprint feature for a future named mechanism or author
answer to explain — still with no key-recovery consequence.

## Candidates checked

0. No candidate was constructed, checked, or printed; no simulation
was run locally.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: add `tools/ci/check_238_gen.py` to the batch-24 CI run
and read it only through the pre-registered rule above. Carry the
per-model verdicts into seat 240's generator synthesis alongside
agent-194's provenance-only closure; do not commission further
generator seats without author/tool evidence or a named pipeline
(agent-194 reopen triggers).
