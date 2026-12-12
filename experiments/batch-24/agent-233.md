# Agent 233 — numpy / PCG / legacy RandomState fingerprint sim

Status: NOT SOLVED. Candidates oracle-checked: 0 (statistics only,
CI spec below, not run locally). Hits: 0.

Seat 233, batch 24 (digit-generator identification round 2). Context:
525 digits in reading order, letter cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, P phase = index 17. Real fingerprint
(agents 045/141/147, pinned as asserts in the script): marginals
52,51,61,58,54,53,55,53,45,43; no equal digits at lags 1–3 (0 vs
~52 expected each under iid); mod-10 step 0 absent, step +1 = 6 vs
−1 = 28, steps ±3/±4 dominate; P pairs use only {0,1,6,7,8}
(5 distinct in 20); 15/21 rows balanced (corrected in CI fix; seat asserted 17) (each digit 2–3 times in a
25-digit row).

Not re-run (duplicates, named so the null is not double-counted):
seat 147's generic PCG32 and MT19937-`init_genrand` class sims,
seat 076's generic shuffle-bag / constrained samplers, seat 231's
Python `random` / Mersenne family. This seat is the numpy-API-exact
surface those seats only approximated: real `Generator` bit
generators, real legacy `RandomState`, numpy bounded-integer and
float dtypes, array shape/order idioms, and numpy-vectorized
constrained constructions. No seed is searched against the grid
(seats 236/237 own seed space); simulated streams are scored by
fingerprint metrics only, never compared digit-for-digit to the real
stream, and no stream is printed.

## Hypothesis

Every plain numpy digit pipeline — `default_rng` (PCG64),
PCG64DXSM, MT19937 / Philox / SFC64 bit generators, and legacy
`RandomState`, under `integers`/`randint` (any dtype),
`random`/`random_sample` floor-10 (float64 or float32), `choice`,
`bytes % 10`, in flat, 21×25 C/F-order, or 25×21-transposed shape —
emits digits that are iid uniform for fingerprint purposes, so it
cannot produce the lag-1–3 ban (per-stream probability ≈ 0.7^522
≈ 10^-81, seat 147), the +1 suppression (≈10^-11), or the P arc
jointly, for any seed in any searchable space. The numpy-idiomatic
constrained constructions (permutation tile, permuted balanced
rows, global balanced permutation, argsort ranks, vectorized
simultaneous resample / add-3 repair) are label-permutation
symmetric, so by seat 147's symmetry argument they force
E[+1] = E[−1] and cannot produce +1 = 6 vs −1 = 28 or ±3/±4
dominance, whatever they do to lags, balance, or marginals. The one
numpy-specific place real structure could hide is
first-output-per-seed with sequential seeds — `default_rng(i)`,
`RandomState(i)`, `RandomState([base, i])`, `MT19937(i)`,
`SeedSequence.spawn` children — where seeding, not generation,
shapes the stream; that is tested directly.

## Method (pre-registered; `tools/ci/check_233_gen.py`)

Real numpy (≥1.21 for PCG64DXSM / `Generator.permuted`; coordinator
adds `pip install numpy` to this seat's CI step — if numpy is absent
the script prints `NUMPY_MISSING` and exits 2, no silent pass).
40 pipelines, deterministic seeds, counts/statistics only:

- **A. Generator/PCG64 plain (7):** `integers` dtype
  int64/int32/uint8, `random` float64 and float32 floor-10,
  `choice(10, replace=True)`, `bytes % 10`.
- **B. Other BitGenerators (4):** PCG64DXSM, MT19937, Philox, SFC64
  behind `Generator.integers`.
- **C. Legacy RandomState (6):** `randint` int64/int32,
  `random_sample` floor-10, `choice`, `bytes % 10`,
  `randint(1, 11) % 10` (inclusive-endpoint author confusion).
- **D. Shape/order (4):** PCG64 21×25 ravel C (control), 21×25
  ravel F, 25×21 transposed, RandomState 21×25 ravel F. A fixed
  permutation of iid positions is iid in reading order, and
  column-adjacent pairs (lag 25) are scored explicitly so a
  column-major constraint story cannot hide there.
- **E. Transforms (6):** `standard_normal` clip-digitize (Generator
  and legacy), `cumsum % 10`, `diff % 10`, `choice` with p set to
  the real marginals (circular on marginals by construction; the
  order metrics are the test), sorted rows.
- **F. Constrained numpy idioms (7):** permutation-of-0–9 tile
  (Generator and legacy), `permuted` balanced rows (each row a
  permutation of 0–9,0–9,0–4), global balanced permutation
  (counts 53×5 + 52×5), argsort-rank blocks of 10, vectorized
  simultaneous resample of lag-1–3 conflicts until clean, and
  vectorized simultaneous add-3 repair. Simultaneous update is the
  numpy idiom and differs from seat 147's sequential repair.
- **G. First-output-per-seed (6):** one digit per sequential seed
  for `default_rng().integers`, `default_rng().random` floor-10,
  `RandomState().randint`, `RandomState([base, i]).randint`
  (array-seed path), `Generator(MT19937(i)).integers`, and
  `SeedSequence(base).spawn(525)` PCG64 children.

Scoring per pipeline, identical to seat 147 plus lag-25 and
balanced-rows: means of lag-eq 1/2/3/25, +1, −1, ±3/±4 share,
P-distinct, mean phase distinct, balanced rows; fractions with
lag-1–3 all zero, +1 ≤ real (6), P-distinct ≤ real (5), and all
three; extreme-tail metric count (real value at percentile ≤0.005
or ≥0.995 of the simulated distribution, agent-076/147 convention).

Cap: 21 plain/shape pipelines × 300 reps + 13 transform/constrained
× 400 + 6 first-output × 50 streams + 4-constructor seed+first-digit
bench × 1,000 trials (timing only, seeds not compared to the grid)
= 6,300 + 5,200 + 300 + 4,000 = **15,800 ≤ 20,000, truncated = 0**,
asserted in-script before any simulation. Oracle checks: 0.

### Analytic expectations (registered before CI)

- A–D plain/shape: lag-eq means ≈ 52 each, +1 ≈ −1 ≈ 52,
  share34 ≈ 0.40, P-distinct ≈ 8.8, balanced rows ≈ 2–3 of 21;
  `frac_lag123_zero` and `frac_all_three` print 0.0000; real values
  extreme-tail on lag/step/P/balance metrics as a cluster. Dtype
  and extraction biases cannot move this: bounded-integer
  generation is exactly uniform, float32 floor-10 bias is
  ~10^-7 relative (2^24 granularity), `bytes % 10` bias is
  26/256 vs 25/256 on digits 0–5 (marginal only, steps stay iid),
  `randint(1,11) % 10` is exactly uniform.
- E transforms: normal-clip marginals are bell-shaped (count range
  grossly above real — excluded by marginals alone); cumsum walk
  has uniform steps including 0; diff digits are a fixed function
  of iid pairs, still iid-like; marginal-shaped `choice` matches
  marginals circularly and nothing else; sorted rows force
  non-negative within-row steps (+1 far above real). None is
  expected to joint-hit.
- F constrained: permutation tile / argsort ranks cap lag-1
  equality near block boundaries only (≈5 expected, not 0) and
  leave +1 ≈ −1; balanced rows / global permutation reproduce
  balance/marginals by construction and nothing about steps or
  P; vectorized resample reaches lag-1–3 = 0 exactly but, being
  label-symmetric, leaves E[+1] = E[−1] ≈ 58 and P-distinct ≈ 8.8;
  simultaneous add-3 is the one asymmetric repair — if its +1 mean
  moves materially toward 6 while lag ban holds, that is a live
  lead; analytically most steps remain untouched iid steps, so it
  is expected to stay far above 6.
- G first-output: SeedSequence-based constructors
  (`default_rng`, spawn) mix the seed hard and should look iid;
  legacy `RandomState(i)` small-int seeding is the only lane with
  a plausible correlation story. Pre-registered: no G pipeline is
  expected to show `frac_all_three` materially above 0; if one
  does, it justifies a pre-registered base-seed scan in a later
  seat — not a post-hoc extension of this one.
- Bench: legacy `RandomState` construction is MT19937-state
  dominated and should cost orders of magnitude more per seed than
  PCG64/PCG64DXSM construction; the printed ms/trial prices any
  future numpy seed scan (seats 236/237) without this seat
  searching anything.

## Candidates checked

0 oracle candidates; 11,800 simulated streams + 4,000 bench trials
specified for CI, not run locally (workspace law: CI only).
Coordinator wires one CI step: `pip install numpy` then
`python tools/ci/check_233_gen.py`.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Untested, exactly specified. If CI matches the registered
expectations, the numpy family is closed as a plain generator:
neither PCG64/PCG64DXSM nor legacy RandomState, in any standard
extraction, dtype, shape/order, transform, or label-symmetric
numpy constrained idiom, reproduces the fingerprint class, and
seed search over plain numpy pipelines is searching for a stream
that with overwhelming probability does not exist in the seed
space (seat 147's accounting). What would remain live is only
numpy + label-asymmetric postprocessing shaped like the
fingerprint itself (seat 143/147 step-kernel family), in which
case the bit-generator identity is nearly unidentifiable from
digits alone and identification must come from elsewhere. A
surprise in group G (first-output) or in simultaneous add-3
repair would be this seat's one actionable lead and should be
reproduced before it is believed.

## Next step

Coordinator: wire `tools/ci/check_233_gen.py` into CI with the rest
of batch 24 (with `pip install numpy`), one push, report the CI
verdict, per-pipeline counters, bench timings, and cumulative
tally. Do not raise the 20,000 cap or add pipelines post hoc; any
follow-up (e.g. a G-lane base-seed scan) is a new pre-registered
seat.
