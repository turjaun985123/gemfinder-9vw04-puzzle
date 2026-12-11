# Agent 174 — Kangaroo with distinguished points: cost at interval widths 2^80/2^90/2^100/2^110 (paper only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Paper arithmetic only
(`agent-174-arith.py`, pure arithmetic, no EC operations, no candidate
generation, no oracle checks, no grind). Programme context per seat
brief: 170/200 seats, hits 0, **no interval derived** — every number
below is conditional on a single contiguous scalar interval (or an
arithmetic progression `k = r + s·x`, agent-046) of width `W` being
supplied by some other seat. Today `W ≈ 2^256` and none of this runs.

Sources: ROSTER2 batch 18 seat 174; HINTS.md Shanks records
(2025-01-06 meme, 2025-01-13 "baby step giant step … very important");
batch-05 agent-046 (kangaroo vs BSGS, rates, pre-registered rule);
batch-10 agent-099/100 (no interval, ≥176-bit constraint framing,
prize); batch-14 agent-138 (36-char prefix union width, if it ever
passes gates, is `2^53.728` per prefix — far below every width here).

## Hypothesis

Agent-046's verdicts are directionally right but its calendar times
implicitly price `c ≈ 1` in `ops = c·sqrt(W)`. With the constant and
the prize economics made explicit, the feasible/infeasible boundary
for this 0.0202076 BTC prize is sharp and sits between `2^100` and
`2^110`: `2^90` is trivial, `2^100` is a rational deliberate job if
the interval is real, `2^110` cannot pay for itself under rental
pricing even at mean runtime. Distinguished-point (DP) storage is a
non-issue at all four widths; BSGS memory is disqualifying at all
four. The binding constraints are calendar time, dollars, and —
above all — interval correctness probability, never RAM.

## Method / stated model

- Expected kangaroo ops `= c·sqrt(W)`, `c ∈ [1.15, 2.0]` (agent-046:
  modern 3-herd RCKangaroo ~1.15 claimed, classic ~2, JeanLucPons
  ~2.08; 2.0 used as the conservative end). Probabilistic: no hard
  bound. Planning multiplier `f` = budget in units of the mean;
  `f = 2.303` is labelled an exponential-heuristic ~90% budget, not a
  theorem about the kangaroo collision-time distribution.
- EC rates stated, from agent-046: `r = 1×10^9` point-adds/s/GPU
  (RTX 3080 Ti-class kangaroo) and `r = 3×10^9`/s/GPU (conservative
  round-down of the reported ~3.3 GKeys/s RTX 5070 kernel). No other
  hardware is assumed. Negation/endomorphism gains (up to ~sqrt(6),
  agent-046) are excluded from the base case, sensitivity only.
- DP model: a point is distinguished with probability `2^-d`;
  expected stored DPs `≈ ops / 2^d`; mean trail overshoot after two
  trails merge `≈ 2^d` steps. Entry 16 B compact (truncated x +
  distance/herd, PSCKangaroo-style per agent-046) to 32 B
  conservative with hash overhead.
- Prize `0.0202076 BTC` (PUZZLE.md). Dollar figures use a `$2,000`
  anchor (≈ agent-046's at-posting value; = BTC ≈ $99k) and are
  labelled scenarios, not a live quote: BTC $60k/$100k/$150k →
  prize $1,212/$2,021/$3,031. Rental `$0.50/GPU-hour` is a stated
  assumption, not a quote; every dollar figure scales linearly in it.

## Evidence

### 1. Expected ops and single-GPU calendar time

| W | sqrt(W) | expected ops `c·sqrt(W)` | 1 GPU @3×10^9/s | 1 GPU @1×10^9/s | contiguous constraint bits needed (256 − log2 W) |
|---|---|---|---|---|---|
| 2^80 (ref) | 2^40 = 1.10×10^12 | 1.26–2.20×10^12 (2^40.20–2^41.00) | 7.0–12.2 min | 21–37 min | 176 |
| 2^90 | 2^45 = 3.52×10^13 | 4.05–7.04×10^13 (2^45.20–2^46.00) | 3.7–6.5 h | 11.2–19.5 h | 166 |
| 2^100 | 2^50 = 1.13×10^15 | 1.29–2.25×10^15 (2^50.20–2^51.00) | 5.0–8.7 days | 15–26 days | 156 |
| 2^110 | 2^55 = 3.60×10^16 | 4.14–7.21×10^16 (2^55.20–2^56.00) | 160–278 days | 480–834 days | 146 |

Each +10 bits of width multiplies work by exactly 32. Correction to
agent-046 §2: its "2^100 ~4–13 days, 2^110 ~4–13 months" understates
the `c = 2` end; at stated rates the honest single-GPU means are
5.0–8.7 days (3×10^9/s) to 15–26 days (1×10^9/s) for `2^100`, and
160–278 days to 480–834 days for `2^110`. All figures are means:
budget `f×` the mean for confidence (heuristic `f = 2.303` ≈ 90%),
and an early collision can equally finish at a small fraction of the
mean — that variance is the price of the memory dial in §2.

### 2. Distinguished-point storage: a dial, never the wall

Choosing `d` per width (larger `d` = fewer DPs, longer mean trails):

| W | d | expected DPs | storage @16 B | @32 B | DP arrivals/s/GPU @3×10^9 | overshoot / expected ops |
|---|---|---|---|---|---|---|
| 2^80 | 20 | 1.21–2.10×10^6 | 18–32 MiB | 37–64 MiB | 2,861 | 8×10^-7 |
| 2^90 | 24 | 2.41–4.19×10^6 | 37–64 MiB | 74–128 MiB | 179 | 4×10^-7 |
| 2^100 | 28 | 4.82–8.39×10^6 | 74–128 MiB | 147–256 MiB | 11.2 | 2×10^-7 |
| 2^110 | 32 | 9.65–16.8×10^6 | 147–256 MiB | 294–512 MiB | 0.70 | 1×10^-7 |

Even the `2^110` DP table fits in half a GiB conservative, checkpoints
are that table, and a 64-bit x-truncation gives false-match
probability ~4×10^-6 over the whole run (and any match is verified
algebraically before belief). `d` can be raised ~4 bits to quarter
storage/arrivals at still-negligible overshoot, or lowered to detect
collisions sooner; nothing in this seat's range is storage-bound.
Contrast BSGS, §4.

### 3. Parallelisation: near-linear calendar, invariant cost

Independent tame/wild walkers; machines exchange only DPs
(van Oorschot–Wiener structure), so speedup is near-linear until the
DP server's insert rate binds. Aggregate DP arrivals at the §2 `d`
values: 100 GPUs → 286k/s (`2^80`, a pointless fleet), 17.9k/s
(`2^90`), 1,118/s (`2^100`), 70/s (`2^110`) — only the first is even
a design consideration, and raising `d` fixes it. Expected calendar
@3×10^9/s/GPU:

| W | 1 GPU | 10 GPUs | 100 GPUs | 1,000 GPUs |
|---|---|---|---|---|
| 2^80 | 7–12 min | <1.5 min* | * | * |
| 2^90 | 3.7–6.5 h | 22–39 min | 2.2–3.9 min* | * |
| 2^100 | 5.0–8.7 d | 12–21 h | 1.2–2.1 h | 7–13 min* |
| 2^110 | 160–278 d | 16–28 d | 1.6–2.8 d | 3.8–6.7 h |

(*setup/tame-herd seeding and DP plumbing dominate; the linear model
stops being the binding term.) Crucially, parallelism buys calendar
only: total GPU-hours, hence rental dollars and energy, are invariant
in fleet size (plus coordination overhead). A fleet makes `2^110`
fast; it does not make it cheaper.

### 4. BSGS comparison: same sqrt, disqualifying memory

Textbook BSGS is deterministic (`m = ceil(sqrt(W))` baby steps, then
giant steps; mean total ~1.5·sqrt(W) for uniform position, worst
2·sqrt(W) — comparable ops to kangaroo, exact progress bar), but the
baby table is `sqrt(W)` entries:

| W | BSGS entries | @16 B | @32 B | giant steps if table capped at 2^32 entries (64 GiB @16 B) | capped at 2^36 (1 TiB) |
|---|---|---|---|---|---|
| 2^80 | 1.10×10^12 | 16 TiB | 32 TiB | 2^48 | 2^44 |
| 2^90 | 3.52×10^13 | 512 TiB | 1 PiB | 2^58 | 2^54 |
| 2^100 | 1.13×10^15 | 16 PiB | 32 PiB | 2^68 | 2^64 |
| 2^110 | 3.60×10^16 | 512 PiB | 1 EiB | 2^78 | 2^74 |

The time–memory tradeoff only slides along the wall: any table a
real machine holds turns giant steps into `W/B`, which at these
widths is 2^12–2^23× the kangaroo op count. BSGS is the right tool
only where agent-138 lives (a gate-passing 36-char prefix, `W =
2^53.728`, table 2^26.864 entries ≈ 3.9 GB) or as a synthetic
known-answer test. If the author's "Shanks" is literal at width
≥2^80, the author is naming the sqrt family, not the executable
algorithm (agent-046's reading, confirmed quantitatively here).
Note also: a union of `N` disjoint width-`W` intervals is not one
width-`W` interval; agent-138's shared-baby-step union pricing is
BSGS-specific and does not transfer to kangaroo without a separate
multi-interval analysis.

### 5. Prize economics (0.0202076 BTC)

GPU-hours are the invariant currency. @3×10^9/s/GPU, rental
assumption $0.50/GPU-hour, prize anchor $2,000:

| W | GPU-hours (mean) | rental cost (mean) | break-even P(interval correct) = cost/prize | own-GPU electricity (300 W, $0.15/kWh) |
|---|---|---|---|---|
| 2^80 | 0.12–0.20 | $0.06–$0.10 | 0.003–0.005% | <1¢ |
| 2^90 | 3.7–6.5 | $1.87–$3.26 | 0.09–0.16% | $0.17–$0.29 |
| 2^100 | 120–209 | $60–$104 | 3.0–5.2% | $5.39–$9.38 |
| 2^110 | 3,836–6,672 | $1,918–$3,336 | 96–167% | $173–$300 |

At 1×10^9/s/GPU rental triples (`2^100`: $180–$313, break-even
P 9–16%; `2^110`: $5,753–$10,008). Reading: `2^90` pays for itself
if the interval has even a 1-in-600 chance of being right; `2^100`
needs only ~1-in-20 to 1-in-30 confidence at modern rates; `2^110`
needs certainty *and* the favourable constant *and* still spends
96–167% of the prize at mean runtime — negative EV under rental at
any confidence ≤100% once `f > 1` confidence budgeting, coordination,
or the older rate applies. Own sunk hardware changes cash cost
(electricity only, $173–$300 at `2^110`) but not the 160–278-day
calendar or the opportunity cost; that is a hobbyist's ruling, not an
economic one. BTC price scales the prize linearly: at $150k the
`2^110` break-even P falls to 63–110% — still not a rational rental
bet; at $60k even `2^100` needs P ≥ 5–9% (modern rate).

### 6. Exact boundary

For budget `B` dollars, rental `q` $/GPU-hour, rate `r`, constant
`c`, confidence multiplier `f`, the widest rationally runnable
interval is exactly

```
log2(W_max) = 2 · log2( r · 3600 · B / (q · c · f) )
```

| scenario | W_max (c = 2 … c = 1.15) |
|---|---|
| spend full prize $2,000, $0.50/h, 3×10^9/s, mean (f = 1) | 2^108.52 … 2^110.12 |
| same, f = 2.303 (~90% heuristic) | 2^106.12 … 2^107.71 |
| spend 10% of prize ($200), mean | 2^101.88 … 2^103.48 |
| spend 10% of prize, f = 2.303 | 2^99.47 … 2^101.07 |
| spend 1% of prize ($20), mean | 2^95.24 … 2^96.83 |
| full prize, $1.00/h, 1×10^9/s, mean | 2^103.35 … 2^104.95 |

Calendar boundary, 1 GPU @3×10^9/s, mean: 1 day → `2^93.76–95.36`;
7 days → `2^99.38–100.97`; 30 days → `2^103.58–105.17`; 365 days →
`2^110.79–112.38` (subtract 3.17 bits @1×10^9/s, 2.41 bits for
f = 2.303). Sensitivity: a realised sqrt(6) endomorphism gain would
move every boundary +2.58 bits and divide times by 2.449 — enough to
make `2^110` marginal, not enough to make `2^120` sane, and not
counted until a solver demonstrates it on this target shape.

**Feasible/infeasible line, stated plainly:** `W ≤ 2^90` feasible
unconditionally (hours, single-digit dollars, MiB of DPs);
`W = 2^100` feasible as a deliberate job (days single-GPU or hours
on a small fleet, ~3–5% of prize at modern rental) provided interval
confidence ≳5%; the prudent-budget boundary (≤10% of prize, ~90%
confidence) is `W ≈ 2^99.5–101.1`; the absolute break-even boundary
(full prize, mean runtime) is `W ≈ 2^108.5–110.1`; `W ≥ 2^110`
infeasible for this prize under rental economics, feasible only as
sunk-hardware calendar time. This validates agent-046's
pre-registered rule (`≤2^90` run; `2^90–2^110` ruling; `>2^110`
don't) and sharpens its middle band: `2^100` is a GO on any
well-evidenced interval, `2^110` is a NO-GO on economics alone.

## Candidates checked

0. No interval exists to run against (170/200, hits 0); no solver
was run, no candidate generated or oracle-checked. Arithmetic
reproduced by `agent-174-arith.py` (no EC operations).

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**Kangaroo-with-DPs prices the four widths at: `2^80` minutes,
`2^90` hours (3.7–6.5 GPU-h, ~$2–3 rental, ≤128 MiB DPs), `2^100`
days (120–209 GPU-h, $60–$104, ≤256 MiB DPs), `2^110` 160–278
single-GPU days (3,836–6,672 GPU-h, $1,918–$3,336 — 96–167% of the
0.0202076 BTC prize at mean runtime, ≤512 MiB DPs).** DP storage and
parallelisation are solved problems at every width (near-linear
fleet speedup, DP arrivals ≤70/s for a 100-GPU `2^110` fleet); BSGS
memory (16 TiB at `2^80` rising to 512 PiB at `2^110`, 16 B/entry)
disqualifies textbook Shanks at all four widths. Exact economic
boundary: prudent (≤10% of prize, ~90% confidence) `W ≈ 2^99.5–101.1`;
absolute break-even (full prize, mean) `W ≈ 2^108.5–110.1`. So the
Shanks hint, if literal, must hide `W ≲ 2^100` to be a sane puzzle
step for this prize — needing ≥156 bits of contiguous scalar
constraint, which no seat in 170 has produced.

## Next step

Nothing to run. If any seat derives a contiguous interval or AP,
report its width in bits and interval-correctness evidence: `≤2^90`
→ kangaroo immediately (agent-046 rule); `2^90–2^102` → GO subject
to the §5 break-even confidence for that width; `2^102–2^110` →
owner ruling with §6 numbers; `>2^110` → do not run, revisit the
clue interpretation. Before any real run: synthetic known-answer
test inside a small sub-interval, DP bits per §2, checkpointed DP
table, hit verified against the pubkey oracle, hitting key never
committed.
