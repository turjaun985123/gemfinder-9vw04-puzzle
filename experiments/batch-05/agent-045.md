# Agent 045 — Baby-step = small steps in the grid digit sequence?

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The BSGS hint is literal at digit level: the 525-digit stream (row-major,
letters stripped from `data/grid.txt`) is a walk
`d[n+1] = d[n] + step (mod 10)` with a simple step rule — constant step,
alternating baby/giant steps, a periodic step pattern, or a simple
generator (LCG / quadratic / linear recurrence / rotation / sine) whose
steps are the "baby steps", with occasional "giant steps" (e.g. at row
breaks, lag 25, or letter-cycle lag 26).

## Method

Exact counts from `data/grid.txt` (21x50, 525 digits): signed/mod-10 step
distributions, lag-equality profile, repeat-gap distribution, step
autocorrelation, per-phase (mod 2..26) step stats, vertical/diagonal
diffs. Then exhaustive small-generator fits scored by exact matches
against the stream: constant step (10), LCG mod 10 (100), quadratic
mod 10 (1000), order-2/order-3 linear recurrences mod 10 (1000/10000),
periodic digit/step patterns (periods 2..52, majority-per-phase),
rotation `floor(10*frac(alpha*n+beta))` (400k grid), sine
`round(4.5+4.5*sin(w*n+phi))` (~72k grid), plane mod 10 over (row,col).
No candidate keys generated; arithmetic only.

## Evidence

### Exact step distribution (524 steps, row-major)

Signed step `d[n+1]-d[n]`:

| step | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 | 0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 1 | 3 | 26 | 24 | 28 | 47 | 75 | 41 | 26 | 0 | 5 | 43 | 66 | 51 | 38 | 29 | 10 | 9 | 2 |

|step|: 1:31, 2:84, 3:141, 4:98, 5:66, 6:53, 7:36, 8:12, 9:3.
Mean |step| = 3.887, mean step = -0.006. Signed ±3/±4 = 239/524 (45.6%).

Mod-10 step: 0:0, 1:6, 2:46, 3:92, 4:75, 5:66, 6:76, 7:85, 8:50, 9:28.
Mod-10 ±3/±4 (i.e. {3,4,6,7}) = 328/524 (62.6%). The mod-10 distribution
is near-symmetric in pairs (2,8)=(46,50), (3,7)=(92,85), (4,6)=(75,76)
**except** step 0 is absent and step +1 is almost absent (6) while
step -1 (=9) has 28. Signed +1 occurs only 5 times vs -1 26 times.
That +1 suppression is the sharpest single-step anomaly.

Row breaks are not giant steps: the 20 break steps are
-7,-2,-3,-2,+5,+4,+4,-6,-3,-3,-3,-4,-2,-7,-5,-3,-4,-1,-7,-3
(mostly small negatives); within-row steps (504) have essentially the
same distribution as all steps.

### The walk is anti-persistent and bounded, not diffusive

- No equal digits at lags 1, 2, 3 (0/524, 0/523, 0/522); every window
  of 4 digits is all-distinct, window of 5 is all-distinct 515/521.
- Step autocorrelation lag 1 = **-0.485**; sign runs: 351 runs,
  lengths 1:212, 2:106, 3:32, 4:1. After a +5 step the next step
  averages -3.66; after -7 it averages +4.04.
- Var(d[n+k]-d[n]) does not grow: k=1:18.2, k=2:18.7, k=5:15.7,
  k=20:14.1. A free baby/giant walk would diffuse; this one is
  mean-reverting inside 0..9.
- Repeat gaps for the same digit: min 4, mode 9-10 (89 and 92),
  max 22; gap counts 4:6, 5:8, 6:17, 7:41, 8:65, 9:89, 10:92,
  11:79, 12:55, 13:26, 14:8, >=15:29. Far tighter than geometric —
  each digit recurs on a ~9.5-step clock. Lag-equality peaks confirm:
  lag 9:89, 10:92, 19:99, 28:104, 29:105, 48:85 (vs ~52 iid).
- Local balance is extreme: every length-10 window has digit-count
  spread <=2; 17 of 21 rows contain each digit exactly 2 or 3 times.
  But prefix counts drift (final counts 0:52,1:51,2:61,3:58,4:54,
  5:53,6:55,7:53,8:45,9:43), so it is not global count-balancing:
  per-digit mean gaps differ (digit 2: 8.65, digit 3: 9.12,
  digit 8: 11.84, digit 9: 12.21).

### No simple generator fits

Best exact-match scores (chance ~52/525; all are post-search maxima,
i.e. overfit, and none is anywhere near exact):

- Constant step mod 10: best 56/525 (step 7). The modal step +3
  mod 10 itself only occurs 92/524 (17.6%).
- Alternating/periodic step pattern: majority-per-phase match
  period 2: 92/524, 3: 94, 5: 113, 10: 119, 25: 135, 26: 136,
  50: 160 — no period stands out; growth is pure overfitting.
  Periodic digit pattern similarly flat (period 10: 105/525,
  26: 110, 50: 135).
- LCG `d' = a*d + c mod 10`: best (a=1,c=3) 92/524 — that is just
  the modal step. Order-2 recurrence best 92/523, order-3 best
  96/522 (coefficients collapse to a lagged copy +9, i.e. the
  lag-3 "-1" tendency: d[n+3]-d[n] mod 10 mode is 9, 96/522).
- Quadratic `(a n^2 + b n + c) mod 10`: best 81/525.
- Rotation `floor(10*frac(alpha n + beta))`: best 90/525.
  Sine: best 84/525. Plane mod 10 in (row,col): best 79/525.
- Markov order-1 majority predictor: 134/524 (25.6%) in-sample;
  step-Markov 127/523. Real structure, but far from deterministic.

### Spatial baby/giant reading also fails cleanly

Horizontal neighbours jump (mean |diff| 3.89); vertical neighbours
(lag 25) are closer (mean |diff| 3.19, |diff|=1 in 125/500) but
equality is suppressed (16/500) and the mod-10 vertical diff modes
are 8 (72) and 1 (69) — a smeared "-2/+1", not a baby step.
Lag 26 (same letter, next cycle) mod-10 diff mode is +1 (80/499)
with equality only 10/499. Diagonal down-right mod-10 mode +1
(78/480). These are weak statistical tilts, not a step rule.

### P restriction under the walk model

P (phase 17 mod 26) digits: 7,1,6,0,1,6,7,8,6,0,8,8,7,8,7,1,8,7,8,8 —
only {0,1,6,7,8}, a contiguous arc mod 10, chi2 28.0 (next phase
18.5). A stationary step walk cannot produce a phase-restricted arc;
nor does the lag-26 "+1 tilt" explain it (P-to-P diffs are broad).
The step *out of* P (phase 17) is the largest of any phase
(mean |step| 5.35 vs ~3.9 overall), consistent with P sitting high
in its arc and the next digit (A phase) sitting low. Monte Carlo:
a specific phase showing <=5 distinct digits in 20 draws has
p~0.00015 iid, any of 26 phases p~0.0047 — so P is a genuine
phase effect, not explained by the walk. (Mod-10 phase 2 is also
anomalous: digit 0 x17 of 53, chi2 34.4 — worth a seat.)

## Verdict

**Dead as stated.** The digit stream is not generated by a constant,
alternating, or periodic baby/giant step rule, nor by any simple
LCG/quadratic/recurrence/rotation/sine generator (best fits
~15-18% exact, at post-search chance level). What the stream
actually is: a strongly anti-persistent, locally balanced sequence —
no repeats within 3, repeat clock ~9.5 steps, step ACF -0.485,
mod-10 steps concentrated on ±3/±4 with 0 absent and +1 nearly
absent, per-digit frequencies unequal. That signature fits a
constrained/balanced generation process (shuffle-bag-like,
rejection sampling with a no-recent-repeat rule, or a
low-discrepancy construction), not a deterministic walk. If BSGS
means anything here, it is not "small steps in the digit sequence".

## Next

- Model the constrained generator directly: simulate shuffle-bag /
  no-repeat-in-last-k rejection / weighted variants and compare the
  full fingerprint (step table, +1 suppression, gap distribution,
  per-digit gaps, row balance). The +1 suppression is the key
  discriminator — most naive constrained samplers will not produce it.
- Investigate the two phase anomalies jointly (P arc {0,1,6,7,8};
  mod-10 phase 2 zero-heavy) — they may reveal the true indexing
  the generator used.
- Do not spend more seats on deterministic step rules for this stream.
