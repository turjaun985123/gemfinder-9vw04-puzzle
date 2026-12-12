# Agent 231 — Python `random` / Mersenne-Twister fingerprint (Batch 24)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Statistics only: no oracle candidate, no seed search, no simulated
stream printed, **no local run**. Script `tools/ci/check_231_gen.py`
written and syntax-checked only (in-memory `compile()`); CI runs it.
Sources: batch-15 README (525-digit fingerprint: no equal digits at
lags 1–3, +1 step 6 vs −1 step 28, ±3/±4 share 62.6%, P-arc
{0,1,6,7,8}, near-uniform marginals; CI 48830548471 rejected every
generator class as sole mechanism), agent-188 (two-stage script +
monospace renderer; distance-based selection as plausible code shape),
agent-194 (generator provenance-only, closed as key lead; reopen only
on author/tool evidence or exact reproduction), `data/grid.txt`
(21 rows × 50 chars = 525 letter–digit pairs, stream order primary).

**Headline (pre-CI, analytic): the Mersenne Twister itself has no
fingerprint at this sample size — every plain Python idiom is
iid-uniform in distribution however it consumes MT draws, so plain
`random` is dead by the lag bans alone, exactly as agent-147 found
for PRNGs as a class. The live question this seat prices is narrower
and author-shaped: which *idiomatic Python constructions* built on
`random` (allowed-list `choice`, step lists, `shuffle`/`sample`
bags, weighted `choices`, interleaved letter/colour draws, per-row
reset/reseed, column-major generation) can jointly produce the
asymmetry (+1:6 vs −1:28), the ±3/±4 share, the lag-1–3 bans, and
the ~9.5 repeat clock (lag-28/29 equality ≈105 vs iid ≈52). Analytic
expectation: none of the 40 models survives as sole mechanism —
reflection-symmetric rules force E[+1]=E[−1], distance rules suppress
−1 as hard as +1 (see §2), and only gap-age weighting makes a clock
but it is reflection-symmetric. A surviving model would still not
identify a pipeline or seed (agent-194 §1 stands); a clean sweep of
rejections narrows the author's code to a composite with an
explicitly asymmetric term, which is provenance, not a key lead.**

## 1. Why plain Python `random` cannot be fingerprinted

Draw consumption differs, distribution does not:

| Idiom | MT consumption | Distribution |
|---|---|---|
| `randint(0,9)`, `randrange(10)`, `choice(range(10))`, `choice("0123456789")` | `_randbelow(10)`: 4-bit masked rejection | iid uniform |
| `choices(range(10), k=525)`, `int(random()*10)` | 53-bit float per digit | iid uniform |
| `getrandbits(4)` reject ≥10 | 4-bit rejection | iid uniform |
| `getrandbits(32) % 10` | 32-bit word | uniform to ~10⁻⁹ (2³² mod 10 = 6) |
| interleaved discards (`random()`, `choice(letters)`, `randint(0,255)` between digits), shuffle-alphabet-first, burn-624, reshuffle cycle each 26, per-row `Random(seed+row)` | extra/skipped draws, independent streams | still iid uniform |
| per-digit `Random(seed+i).randint(0,9)` (srand(i) shape) | first draw of each seeded state | no ban/asymmetry mechanism; priced, not assumed iid |

Iid uniform forces lag-1/2/3 equality ≈52 each (real: 0/0/0),
E[+1]=E[−1]≈52 (real: 6/28), ±3/±4 share 40% (real: 62.6%).
P(zero equalities at all of lags 1–3) is ~10⁻⁸¹ order (agent-147).
So "the author used Python `random`" is unfalsifiable and
unidentifiable from digits alone; only the *construction around it*
can be priced. That is what the script simulates — exact stdlib
`random.Random`, not an MT reimplementation.

## 2. Analytic verdicts on the constructions (pre-CI)

- **Reflection-symmetric rules force E[+1] = E[−1].** Reroll/choice
  excluding last-3 (the two are distributionally identical: uniform
  over the 7 allowed digits, despite different draw consumption),
  reroll-not-prev, symmetric step lists ([±2,±3,±4], [±3,±4],
  [±2,±3,±3,±4], ±`randint(2,4)`, mod steps excl. 0/5), shuffle/
  sample bags, and gap-age weighted `choices` are all invariant
  under d → −d (mod 10) or digit relabelling. Real 6 vs 28 kills
  each as sole mechanism regardless of their lag/clock behaviour.
  Symmetric step lists additionally force +1 = −1 = 0 exactly.
- **Distance rules suppress −1 as hard as +1 — a correction to the
  loose reading of agent-188/194.** Under `choice([d if
  abs(d-prev) >= 2 and d not in last3])`, a +1 mod-step survives
  only as 9→0 and a −1 mod-step only as 0→9 (every other ±1 has
  |distance| 1). Both counts land near (edge-digit count)/(pool
  size) ≈ 6 — matching real +1:6 but predicting −1 ≈ 6, not 28.
  Same for `abs >= 3`. The edge effect breaks symmetry only via
  unequal 0/9 marginals, far too weak for 6 vs 28. Distance choice
  is therefore *not* by itself the asymmetry mechanism; it needs an
  added asymmetric term (e.g. ban `prev+1` only, forward-weighted
  steps). CI prices the exact counts rather than this estimate.
- **`abs distance 3–4` overshoots**: every step is then a mod
  ±3/±4 step, share = 100% vs real 62.6%. Dead by construction.
- **Explicit +1 ban undershoots the share**: reroll excluding
  last-3 and `(prev+1)%10` leaves −1 ≈ 524/8 ≈ 65 (real 28) and
  ±3/±4 ≈ 50% (real 62.6%). Asymmetry direction right, magnitudes
  wrong — a step-weighting term is still needed.
- **Weighted `choices` splits the fingerprint**: gap-age weights
  (weight = time since digit last appeared, last-3 banned) are the
  only model here that can make the repeat clock and elevated
  lag-28/29 equality, but are reflection-symmetric (+1 = −1 in
  expectation). `abs_dist` weights suppress both ±1 steps.
  `forward_step` weights ((d−prev)%10) give +1 weight 1 vs −1
  weight 9 — right direction, but −1 ≈ 524·9/45 ≈ 105 and ±3/±4
  share 20/45 ≈ 44% before the ban: magnitudes wrong. No single
  weighting gets asymmetry + share + clock together; that is the
  agent-150 conjunction again, now in Python idiom form.
- **Bags** (`shuffle`/`sample` blocks of 10, sample-7, bag-20):
  exact/near-exact marginals and in-block lag bans, but block
  boundaries leak lag-1–3 equalities, step symmetry holds, and
  agent-144 already killed shuffle-bag at every block size.
  Included as exact-idiom controls, expected dead.
- **Generation order is testable**: column-major generation with
  last-3 rejection, read row-major, puts the bans at reading lag 21
  and leaves reading lags 1–3 iid-like (≈52 equalities). Real 0/0/0
  therefore already proves generation order = reading (stream)
  order for any rejection-style rule — agent-188's stream-primary
  prior, now as a fingerprint consequence. Per-row reset of the
  recent window leaks equalities only at the 20 row boundaries;
  real 0 prices how unlikely that leak-free outcome is.

## 3. CI script design (`tools/ci/check_231_gen.py`)

- 40 models × 400 replicates = 15,640 simulated 525-digit streams
  (per-digit-reseed model 40 reps for construction cost; total
  asserted ≤ cap 20,000, truncated=0). Deterministic simulation
  seeds, never printed, never compared to the grid except through
  aggregate statistics. Stdlib only.
- Model families: 8 plain idioms, 5 interleaved/burn-in, 8
  rejection/allowed-list (incl. distance ≥2/≥3/3–4, ban-+1), 6
  step-list, 4 shuffle/sample bags, 6 structure/order (row reset,
  column-major ×2, per-row reseed, per-digit reseed, reshuffle
  cycle), 3 weighted `choices` composites.
- 18 metrics computed identically on real and simulated streams:
  count range, +1/−1 mod-step counts, ±3/±4 share, mean |step|,
  lag equality 1/2/3/9/10/19/28/29, repeat-gap mean/max, P-phase
  distinct count and best-5-arc fraction, mean phase distinct.
  Parse sanity asserted against published counts (lags 1–3 = 0,
  +1 = 6, −1 = 28, P distinct = 5) before any simulation.
- Output is counts/aggregates only: per model, metric means,
  fraction jointly matching the fingerprint conjunction (lag-1–3
  zero ∧ +1 ≤ 6 ∧ ±3/±4 share ≥ real ∧ P distinct ≤ 5), and
  extreme-metric flags (real value at ≤0.5th or ≥99.5th percentile
  of the model's replicates), with a core subset (count range,
  ±1, share, lags 1–3, lags 28/29) counted separately. Summary:
  models with any/core extreme, models with joint fraction > 0.
  `checked=0 hits=0` by design.

## 4. Pre-registered reading rules

1. A model is *rejected as sole mechanism* if it has ≥1 core
   extreme flag. (18 metrics × 40 models with correlated metrics:
   non-core extremes alone are multiplicity noise.)
2. Expected outcome per §2: all 40 rejected; plain/interleaved/
   column-major on lags 1–3, symmetric rules on +1/−1, distance
   rules on −1 (too low), gap-age on +1/−1 despite matching the
   clock, bags on boundaries/symmetry. That outcome confirms:
   author code, if Python, was a composite with an explicitly
   asymmetric term plus a balancing/clock term — provenance only,
   agent-194 verdict unchanged, no seed search authorised.
3. If any model has 0 core extremes, it is a *shape candidate*
   only: report it, do not fit its parameters to the fingerprint,
   do not seed-search. Identification still requires agent-194's
   reopen triggers (author/tool evidence or exact 525-digit
   reproduction from a named pipeline + seed).
4. Joint-fingerprint fraction is expected ~0 for every model
   (P-phase distinct ≤5 alone is rare without a phase mechanism);
   it is a conjunction check, not the discriminator. Core-extreme
   count is.
5. Reroll-vs-choice last-3 and the plain idioms should agree within
   Monte Carlo error; a large disagreement indicates a script bug,
   not a discovery — report counts before reinterpreting.

## Candidates checked

0. No candidate constructed, checked, or printed; no local run.

## Hits

0. Puzzle remains NOT SOLVED (230 agents before this batch, hits 0).

## Next step

Coordinator: run `tools/ci/check_231_gen.py` in the batch-24 CI job
and read it only through §4. Whatever the outcome, generator ID
stays provenance-only (agent-194); key-recovery effort stays on the
grey-map extraction function and author questions (agent-188 P5:
code vs spreadsheet vs AI, and if code, what rules the digit
generator had — §2 predicts the answer must contain an asymmetric
term a plain distance rule does not supply).
