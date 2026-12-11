# Agent 147 — PRNG candidates: extraction modes, postprocessing, seed-space feasibility

Seat 147/200, batch 15 (digit-generator fingerprint). Statistics only;
no oracle candidates, no seed brute-force. Context: 525 pairs, letter
cycle `TUVWYZROBMJKHLXQNPACDEFGIS`, grey digits `10219675314392290314`;
digit fingerprint (agents 004/045/076/091/097): no equal digits at lags
1–3 (0 vs ~52 expected each under iid), mod-10 step 0 absent, step +1
nearly absent (6) vs −1 = 28, steps ±3/±4 dominate, letter P pairs only
with digits {0,1,6,7,8} (5 distinct in 20, best-5-arc 0.85, best-6-arc
1.0), marginals near-uniform. Agent 076: no tested label-symmetric /
constrained sampler reproduced the fingerprint (24–31 metrics in the
extreme tail per generator).

## Hypothesis

Plain PRNG digit extraction — any standard PRNG (glibc/MSVC/ANSI LCG,
Java 48-bit LCG, minstd, xorshift family, splitmix64, PCG32, MT19937
via Python `random` or numpy legacy) under any standard extraction
(`rand()%10`, `floor(uniform*10)`, `randint` rejection, hex-nibble
filter, byte/decimal digits) — produces digits that are iid uniform for
fingerprint purposes, and therefore **cannot** produce the lag-1–3 ban,
the +1 suppression, or the P-arc except with probability so small that
no seed in a ≤64-bit seed space plausibly realises it. Only PRNG +
**label-asymmetric postprocessing** (asymmetric step kernel / ban set,
letter-conditioned digit arcs, asymmetric repair) can produce the
fingerprint; in that case the PRNG identity is nearly unidentifiable
from digits alone, and a seed search is feasible only if the exact
pipeline *and* a small seed space are pinned down first.

## Method

1. Analytic symmetry / probability accounting (below) — this carries
   the verdict; simulation is corroboration, not the proof.
2. CI simulation `tools/ci/check_147_gen.py` (stdlib only,
   deterministic): 26 plain pipelines × 250 replicates, 15
   postprocessing pipelines × 400, 9 first-output-per-seed pipelines
   (740 streams), plus a seed+first-draw timing bench (10 PRNGs × 450
   trials, seeds **not** compared to the grid). Total offers
   6,500 + 6,000 + 740 + 4,500 = **17,740 ≤ cap 20,000, truncated = 0**
   (asserted in-script). Each 525-digit stream is fingerprint-scored
   (lag-eq 1–3, step 0/+1/−1, ±3/±4 share, P-distinct, P best-5-arc,
   mean phase distinct, count range, mean |step|); per pipeline it
   prints means, fraction with lag-1–3 all zero, fraction with
   +1 ≤ real (6), fraction with P-distinct ≤ 5, fraction with all
   three, and extreme-tail metric count (percentile ≤0.005 or ≥0.995,
   agent-076 convention). Counts/statistics only.
3. Seed-space feasibility accounting per PRNG family (below). No seeds
   were searched against the grid in this seat.

Extraction modes covered: raw-output mod 10; LCG **state** mod 10
(custom low-digit use); `floor(uniform*10)` (incl. 53-bit
`nextDouble`/`random()` forms); masked-rejection `randint(0,9)`
(numpy-legacy style), Java `nextInt(10)` rejection, Python
`randrange(10)`; `abs(nextInt())%10`; hex-nibble filter (reject
a–f) and nibble mod 10; byte mod 10; zero-padded 3-decimal-digit
blocks (`%1000`); raw decimal-string digits of a 32-bit output.
Postprocessing covered: rejection with lag-1 / lag-1–3 equality bans;
ban {prev, prev+1} + lag-2/3; hard symmetric near-ban {prev−1, prev,
prev+1} + lag-2/3; hand-shaped asymmetric step kernel (weights for
mod-10 steps 0..9 = 0,1,4,16,16,6,16,16,4,5) with and without lag-2/3
rejection, on PCG32 and on Python MT; Fisher–Yates shuffle-bag 10/20;
rank-in-window 10/20; repair pass (+3 mod 10 until lag-1–3 clean);
rotating letter-arc (5 consecutive digits per letter phase);
cumulative walk `d += uniform digit`; balanced-window-10 least-used
choice. First-output pipelines: `srand(base+i)` then one digit, for
MSVC/Java/minstd/xorshift32/splitmix64/PCG32/glibc/MT-Python, plus an
MSVC variant seeded by letter code × 1000 + occurrence.

Caveats on exactness: Python `random` is exact (stdlib). Numpy legacy
is reproduced as MT19937 `init_genrand` seeding + masked rejection /
53-bit double (its `RandomState` construction). glibc TYPE_3 additive
generator follows the recalled `srandom` construction — class-level
only; exact seed compatibility is unverified and irrelevant to the
fingerprint class. PCG32 uses a fixed stream constant. None of these
choices can move a plain pipeline out of the iid class.

## Evidence

### 1. Why plain extraction is iid, and what that costs

For every listed PRNG, successive outputs are designed to be
independent uniform; each extraction above is a fixed function of one
output (or a rejection/buffering of outputs), so digits inherit
approximate independence and uniformity. The only extraction-level
deviations are marginal biases, all either negligible or grossly
excluded by the near-uniform marginals:

| Extraction | Marginal deviation | Fingerprint effect |
|---|---|---|
| `u32 % 10`, `floor(u*10)`, randint rejection, nibble-filter, padded decimal blocks | ≤ ~2^-29 relative (rejection/filter: exact) | none |
| byte `% 10` | digits 0–5: 26/256 vs 25/256 (+4% relative) | marginal only; steps/lags still iid |
| nibble `% 10` | digits 0–5: 6/16 vs 1/16 | gross — excluded by marginals alone |
| raw decimal-string digits | leading digit never 0, length varies | 0 under-represented — excluded direction |
| LCG state `% 10` (low digit) | parity of digit = low state bit; for odd multiplier+increment it alternates every step | steps all odd — real steps include ±4 dominance, excluded |
| leading decimal digit of output | Benford-like | excluded by marginals |

Under iid uniform digits, the fingerprint components cost:

- Lag-1–3 equality ban: each new digit must avoid the previous three
  (usually distinct), factor ≈ 0.7 per digit ⇒ P ≈ 0.7^522 ≈ 10^-81.
- Step +1 ≤ 6: Binomial(524, 0.1), mean 52.4, sd 6.9 ⇒ z ≈ −6.7,
  P ≈ 10^-11. Step 0 = 0 is the lag-1 ban.
- P-distinct ≤ 5 in 20 draws: expected distinct 10(1−0.9^20) ≈ 8.8;
  P(≤5) is of order 10^-3–10^-4 (agent 005: P-arc p ≈ 0.00023 for the
  observed configuration) — the weakest of the three, and the only
  one a plain PRNG could plausibly luck into.
- Jointly ≈ 10^-92 per stream. A 32-bit seed space (4×10^9 streams)
  or even 64-bit (1.8×10^19) contains no stream with even the lag ban
  alone (expected count 10^-72 / 10^-62). **This is the key point for
  seed search: it is not that a plain-PRNG seed matching the grid is
  hard to find — with overwhelming probability no such seed exists in
  any searchable seed space.** Existence would require the seed itself
  to carry ~300 bits of selection (e.g. a passphrase-hashed seed
  chosen after seeing the grid), which is not a generation story.
  The CI sim's `frac_lag123_zero` / `frac_all_three` for plain
  pipelines are pre-registered to print 0.0000 at 250 replicates;
  means should sit at lag-eq ≈ 52, +1 ≈ −1 ≈ 52, share34 ≈ 0.40,
  P-distinct ≈ 8.8, with lag/step/P metrics flagged extreme-tail.

### 2. Symmetry: which postprocessing can and cannot work

- **Label-permutation-symmetric** pipelines (equality rejection at any
  lags, shuffle-bag, rank-in-window, balanced window, global balanced
  permutation) are invariant under relabelling digits. Fixing the
  current digit, permutations fixing it act transitively on the other
  nine, so every non-zero mod-10 step has equal expected count:
  E[+1] = E[−1] = E[+3] = … ≈ 524/9 ≈ 58 under a lag ban, ≈ 52
  otherwise. They can deliver the lag ban (rejection lag-1–3 exactly;
  shuffle-bag/rank only approximately — lag-1 equality survives at
  block boundaries, expected ≈ 5.2 for bag-10) but **cannot** deliver
  +1 = 6, −1 = 28, or ±3/±4 dominance. Agent 076's result is this
  theorem measured.
- **Reflection-symmetric** pipelines (hard/soft symmetric near-ban
  {0, ±1}, symmetric step kernel) additionally force E[+1] = E[−1].
  Observed 6 vs 28 (34 events, fair-coin p ≈ 10^-4) rejects the whole
  class in expectation. A hard near-ban also forces +1 = −1 = 0,
  contradicted by both counts being non-zero; it must be soft,
  occasional, or reset at block/row boundaries.
- **Asymmetric step kernel + lag-2/3 rejection** (seat 143's family)
  can match steps and lags by construction: with the hand-shaped
  weights above, E[+1] ≈ 6.2, E[−1] ≈ 31, E[each of ±3, ±4] ≈ 100,
  lag-1–3 ban exact. This is a capability demonstration — weights were
  shaped from the fingerprint summary, so step metrics are circular;
  the non-circular test is transfer to P-arc / phase structure, which
  a stationary step process does not produce: P-distinct should remain
  ≈ 8.8 in sim, i.e. the P-arc stays unexplained (expected
  `frac_p_le_real` ≈ 10^-3, `frac_all_three` ≈ that same order).
- **Asymmetric ban {prev, prev+1} + lag-2/3** suppresses +1 to exactly
  0 (real: 6) and leaves allowed steps {−1, ±2, ±3, ±4, 5} roughly
  equal — −1 too high, ±3/±4 not dominant enough. Direction right,
  shape wrong; a soft version is just a step kernel.
- **Repair pass** (generate iid, then +3 mod 10 until lag-clean) is
  asymmetric and delivers the exact lag ban; its step distribution is
  a side effect of the repair rule (+3 jumps injected where repeats
  were). Sim will show whether +1 suppression / ±3/±4 share move
  materially; analytically most steps remain iid-uniform, so +1 should
  stay far above 6. Repair is also a plausible *human* editing story
  (seat 146), not a PRNG story.
- **Letter-conditioned arcs** are the only family here that produces
  P-arc structure by construction — and they over-predict: every
  letter phase gets a 5-digit arc, so mean phase distinct = 5.0 vs the
  real value (printed by CI; P = 5 is the extreme phase, others are
  not). A rotating arc also concentrates steps near the arc rotation
  rate. Viable only if seat 145's census finds arc restriction at
  many phases, not P alone; a P-only arc needs a P-specific rule,
  which no generic PRNG pipeline supplies.
- **Cumulative walk** with uniform step digit: steps uniform including
  0 — dead on arrival; with a shaped step digit it *is* the step
  kernel.
- **First-output-per-seed** (`srand(i); rand()%10`): first outputs of
  an LCG at sequential seeds are affine in the seed, so this is the
  one plain-looking pipeline with real structure — steps can
  concentrate and phase patterns can appear, especially with
  letter-dependent seeds. It is also a bizarre way to generate a grid.
  Sim covers it for 8 PRNGs; pre-registered expectation: MSVC/minstd
  variants show non-iid step means, MT/glibc (expensive seeding,
  strong mixing) look iid, none is expected to hit lag-1–3 = 0 with
  +1 ≤ 6 jointly. If any first-output pipeline *did* score
  `frac_all_three` materially above 0, that would be the seat's one
  live lead and would justify a pre-registered base-seed scan.
- **Generation-order note:** all constraints above act in reading
  order. A constraint applied column-major would ban lag-25 equality
  in reading order, not lag-1–3; plain PRNG output is iid in every
  order, so reading-order ambiguity cannot rescue plain extraction.

### 3. Seed-space feasibility, if a pipeline ever matched

Seed search is meaningful only after a pipeline reproduces the
fingerprint *class* (section 2) — for plain pipelines section 1 shows
there is nothing to find. Given an exact postprocessed pipeline,
matching the exact grid stream has early exit: the first generated
digit matches with p = 0.1, so expected draws per seed ≈ 1.11 plus
internal rejection redraws (a few PRNG steps per seed). Cost is then
dominated by **seeding**, not generation:

| PRNG | Seed/state space | Seeding cost | Brute-force verdict |
|---|---|---|---|
| MSVC/ANSI LCG, xorshift32 | 2^32 | O(1) | feasible in optimised C/GPU (minutes–hours); Python CI bench extrapolates the Python rate — expect 10^2–10^3 h for 2^32 in pure Python, so CI cap covers only ≤20,000 seeds |
| minstd | ~2^31 states | O(1) | as above |
| glibc TYPE_3 | 2^32 seed | 31-word init + 310 discarded outputs | ~300× LCG cost per seed; C-feasible, Python-CI only for small ranges |
| Java Random | 2^48 state | O(1) | brute force infeasible; but truncated-LCG state recovery from ~525 digit outputs (≈1,740 bits ≫ 48) is conceivable in principle via lattice/SMT **iff** extraction is exact and no rejection redraws intervene |
| MT19937 (Python/numpy) | 2^32 seed (numpy legacy / small-int Python seed); state 19,937 bits | 624-word init (+ `init_by_array` for Python) | seeding-dominated: 2^32 seeds infeasible in Python, heavy even in C (~10^12 word ops); digit stream (1,740 bits) cannot determine state, only seed |
| xorshift64*, splitmix64 | 2^64 | O(1) | brute force infeasible; xorshift is GF(2)-linear but mod-10 digit constraints are not |
| PCG32 | 2^64 state × stream | O(1) | brute force infeasible |

Under this programme's cap, a CI seed search can cover exactly one
pre-registered slice of ≤20,000 seeds for one exact pipeline — e.g.
seeds 0–19,999, a ±10,000-second timestamp window (~2.8 h), or all
date-shaped seeds 2021–2024 (1,461 days; YYYYMMDD / DDMMYYYY forms) —
or ~1,000 seeds each across ~20 pipeline variants. Anything wider
(2^31/2^32) needs an owner ruling to run optimised code outside the
Python-CI cap, and 2^48/2^64 needs state recovery, not search. Note
also that unknown postprocessing parameters (kernel weights, ban set,
reset rules) multiply the space: seed search before pipeline
identification is searching a product space with no fingerprint
filter strong enough to prune it.

## Checked

- Candidates oracle-checked by this seat: **0** (statistics only).
- Local runs: **0** — no local builds/tests/simulations; the sim above
  is written for CI and is **pending CI** at time of writing.
  Pre-registered expectations are stated in Evidence so the CI log can
  be read against them; no sim result is claimed here.
- Planned CI offers: 17,740 (13,240 streams + 4,500 bench trials),
  cap 20,000, truncated = 0 by construction.
- Hits: **0**.

## Verdict

**Plain PRNG extraction is dead as the digit generator** — not merely
unfitted, but excluded by counting: the lag-1–3 ban alone has
probability ~10^-81 per stream, so no seed in any ≤64-bit space
plausibly yields it, for every standard PRNG and extraction mode
listed. Label-symmetric and reflection-symmetric postprocessing are
likewise excluded in expectation (they force all non-zero steps equal,
resp. E[+1] = E[−1]; observed +1 = 6, −1 = 28, ±3/±4 dominant). The
surviving PRNG-flavoured families are exactly the asymmetric ones —
step kernel / soft asymmetric ban + lag rejection (seats 142–143),
letter-conditioned arcs (seat 145, only if arcs are widespread), and
asymmetric repair — where the PRNG is an interchangeable entropy
source and its identity/seed are not recoverable from the fingerprint.
First-output-per-seed sequential seeding is the one structured
plain-looking exception and is covered by the CI sim as a long shot.
Seed-space search is feasible in CI only for a ≤20,000-seed slice of
one exactly-specified pipeline; full 32-bit search is C/GPU-feasible
but pointless for plain pipelines and premature before pipeline
identification.

## Next step

Coordinator: wire `tools/ci/check_147_gen.py` into batch-15 CI and
read the log against the pre-registered expectations (plain pipelines:
lag means ≈ 52, +1 ≈ 52, `frac_all_three` = 0; step-kernel+lag23:
lags/+1 matched, P-distinct ≈ 8.8 unmatched; letter-arc: P matched,
mean phase distinct = 5.0 over-predicted). Seat 150 should not
pre-register any seed search unless seats 142/143/145 first identify
an exact asymmetric pipeline; if they do, the CI-feasible search is a
single ≤20,000-seed slice (small-int / date-shaped / narrow timestamp
window) for that one pipeline, with wider search escalated for an
owner ruling.
