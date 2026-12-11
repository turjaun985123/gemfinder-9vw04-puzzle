# Agent 167 — TMTO with distinguished points over mask-frame space: cost model

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Analysis + stats-only arithmetic (`check_167_rainbow.py`, same folder:
space/cost arithmetic, no candidate constructed, hashed, or
oracle-checked, no grind). Sources: `README.md` / `PUZZLE.md` /
`HINTS.md`, `agents/ROSTER2.md` batch 17 (seat 167), batch-14
agents 137/138/140, batch-10 agents 099/100, batch-04 agents
031/034 (no target hash; rate assumptions). Programme context:
160/200 seats, hits 0; mask frame `[head6][9vw04][middle20][9vw04]`
(36 chars), middle-20 unknown, ~2^94–2^119 by charset (agent 140 §3).

## Question

If "rainbow table" is read as a literal time–memory tradeoff (TMTO)
over the mask-frame space — Hellman chains / Oechslin rainbow /
van Oorschot–Wiener distinguished points (DP) — what do
precomputation, memory, and online cost actually price at, against
brute force and against BSGS, and where exactly is the feasibility
boundary? Is there an author/solver asymmetry that makes TMTO the
intended mechanism?

## 1. The only definable TMTO here, and its unit cost

A rainbow/DP table inverts a known function value. This puzzle
publishes no hash of the frame, passphrase, or scalar (agent 031:
zero applicable targets; agent 099: no hash target, BSGS starved).
The known values are the compressed pubkey `039d7ce8…3475b` and the
P2WPKH address. So over a candidate space `X` (frame variants) the
only chain function a solver can define is

```
f(x) = R( EC( SHA256(frame(x)) ) )        f : X -> X
```

where `R` reduces pubkey bytes back to a frame candidate (e.g.
big-integer mod `|X|`, bias ~`|X|/2^256`, negligible) and the online
trail starts at `y = R(P_target) = f(x*)`. Inverting `f` at `y`
recovers a predecessor of `y`; replay verifies it against the
pubkey oracle. This is a generic TMTO against a hash-then-EC
function, **not** a password rainbow lookup, and its unit cost is
one EC multiplication per chain step — there is no hash-only chain,
because the hash output (the scalar) is exactly what is unknown.
The counterfactual hash-only chain `f(x) = R(SHA256(frame(x)))`
would need `SHA256(frame(x*))` published; it is not. Both rates are
priced below (agent 034's stated assumptions, optimistic):
EC `1e8/s` multi-GPU, simple hash `1e10/s` multi-GPU. Every
conclusion survives either rate; EC is the real one.

Variant multiplicity is a multiplier on everything below: charset,
head rule, hash choice, token repair, and `R`/DP definition must
all be guessed exactly before precomputation starts, and each
wrong variant's table is worthless (agents 137/140: head-6 is
unsourced; batch 14 enumerated mechanism-named points, not the
space). If `V` variants are live, effective precomputation is
`V · cN` for the same success probability, or success divides by
`V` for one table. The tables below price `V = 1`, i.e. they are
best-case.

## 2. Spaces

| Charset C | middle-20 `C^20` | head+middle `C^26` | head-only `C^6` | sqrt(middle-20) |
|---|---|---|---|---|
| 10 (digits) | 2^66.44 | 2^86.37 | 2^19.93 | 2^33.22 |
| 26 (letters) | 2^94.01 | 2^122.21 | 2^28.20 | 2^47.00 |
| 36 (alnum, one case) | 2^103.40 | 2^134.42 | 2^31.02 | 2^51.70 |
| 52 (letters, both cases) | 2^114.01 | 2^148.21 | 2^34.20 | 2^57.00 |
| 58 (Base58) | 2^117.16 | 2^152.31 | 2^35.15 | 2^58.58 |
| 62 (alnum) | 2^119.08 | 2^154.81 | 2^35.73 | 2^59.54 |

Three regimes, three different answers: head-only (middle known
from the grid, agent 137's closing remark) is brute-force trivial
and needs no table; middle-20 is the seat's subject; head+middle
adds 20–36 bits and is strictly worse. Nothing below rescues
head+middle if middle-20 already fails.

## 3. DP cost model (exact tradeoff curve)

Parameters: space size `N`; DP fraction `θ = 2^-d` (a point is
distinguished iff, say, the first `d` bits of a hash of the point
are zero — hash-based DP gives fine-grained `d`; character-based
DP, e.g. fixed leading chars, quantises `θ` to powers of `1/C`
and is strictly worse); expected chain length `L = 1/θ = 2^d`;
`m` stored chains (start, endpoint), 32 B/entry padded
(start index ≤16 B at these sizes + endpoint ≤16 B; agent 034's
16 B/entry would halve storage and change no verdict).

Coverage (random-mapping model, merges included in expectation):
distinct covered fraction `p ≈ 1 − exp(−mL/N)`. Writing
`c_p = −ln(1−p)` (`c_.50 = 0.693`, `c_.63 ≈ 1`, `c_.95 = 3.00`,
`c_.99 = 4.61`):

```
precomputation   W_pre  = m·L = c_p · N     f-evaluations
memory           M      = m   entries       (32 B each)
online           T_on   ≈ (1 + ρ) · L       f-evaluations,  ρ = replay factor (§4)
tradeoff         M · T_on ≈ (1+ρ) · c_p · N,   L = c_p·N / M,   d = log2 L
```

The binding fact is in the first line: **precomputation is
`Θ(N)` for any constant success probability, independent of
memory.** Memory buys online time only; it never buys down total
work. DP vs rainbow vs Hellman changes constants and the online
exponent, not this: Oechslin rainbow (column reductions `R1..Rt`,
as in `assets/chains.jpg`) suppresses merges but pays online
`~t²/2` (try every column, walk to the end) against DP's `~L`;
classic Hellman pays merge/false-alarm management across multiple
tables. DP is the best online variant and is priced here; rainbow
is worse online at equal `m, t`, and identical in precomputation.

### 3.1 Middle-20 priced (p = 0.50 unless stated)

| C | TMTO precomp, EC 1e8/s | TMTO precomp, hash 1e10/s (counterfactual) | brute expected `N/2`, EC | balanced `M = L = sqrt(cN)` |
|---|---|---|---|---|
| 10 | 2.2e4 yr | 2.2e2 yr | 1.6e4 yr | 2^32.95 entries, 0.27 PB, online ~2.4L ≈ 0.002 d |
| 26 | 4.4e12 yr | 4.4e10 yr | 3.2e12 yr | 2^46.74 entries, 3.8 PB, online ~32 d |
| 36 | 2.9e15 yr | 2.9e13 yr | 2.1e15 yr | 2^51.43 entries, 97 PB, online ~840 d |
| 52 | 4.6e18 yr | 4.6e16 yr | 3.3e18 yr | 2^56.74 entries, 3.9e3 PB |
| 58 | 4.1e19 yr | 4.1e17 yr | 2.9e19 yr | 2^58.32 entries, 1.1e4 PB |
| 62 | 1.5e20 yr | 1.5e18 yr | 1.1e20 yr | 2^59.28 entries, 2.2e4 PB |

At `p = 0.95` multiply precomputation by `3.00/0.693 = 4.32`.
Even the smallest middle charset (20 digits, 2^66.44 — already
inconsistent with letter middles from every grey extraction) needs
~22,000 years of optimistic EC precomputation for a coin-flip
success probability. Head+middle multiplies all times by `C^6`
(2^28–2^36). These are not engineering gaps; they are 14–67 bits
past the boundary in §6.

### 3.2 DP parameters at fixed memory (p = 0.50)

| Space | M = 2^30 (34 GB) | M = 2^35 (1.1 TB) | M = 2^40 (35 TB) |
|---|---|---|---|
| 26^20 | L = 2^63.48, d = 63.5, online ≈ 2^64.74 evals | L = 2^58.48, online ≈ 2^59.74 | L = 2^53.48, online ≈ 2^54.74 |
| 36^20 | L = 2^72.87, online ≈ 2^74.13 | L = 2^67.87, online ≈ 2^69.13 | L = 2^62.87, online ≈ 2^64.13 |
| 62^20 | L = 2^88.56, online ≈ 2^89.81 | L = 2^83.56, online ≈ 2^84.81 | L = 2^78.56, online ≈ 2^79.81 |

Reading: online time can be bought down to merely impractical
(letters, 35 TB table: 2^54.74 EC evals ≈ 9.5 yr at 1e8/s; C=36 at
the same memory is already ≈6,400 yr) — but that table's
precomputation (4.4e12 yr) dwarfs its online phase by ~12 orders
of magnitude. There is no point on the tradeoff curve where both
phases are feasible, because the curve's product is pinned at
`Θ(N)` and precomputation is pinned at `Θ(N)` separately.

## 4. False alarms, merges, loops — constants, not rescue or ruin

False alarms are often cited as TMTO's hidden cost; here they are
quantified and they are **not** the problem — `N` is.

- **Endpoint occupancy.** Stored endpoints are DP values; there
  are `θN = N/L` possible endpoints and `m = c_p·N/L` chains, so
  mean occupancy is exactly `c_p`. Conditioned on the online
  endpoint matching, expected stored chains sharing it (each
  needing replay) is `ρ = c_p/(1−e^{−c_p})`: 1.39 at p=.50,
  1.58 at p=.63, 3.15 at p=.95, 4.65 at p=.99. Online cost is
  therefore `(1+ρ)L` ≈ 2.39L / 2.58L / 4.15L / 5.65L — a small
  constant, already used in §3. Deduplicating endpoints to one
  chain each caps replay at `L` but discards merged chains'
  unique prefixes, converting false alarms into lost coverage;
  keeping all starts per endpoint is the correct accounting.
- **Merge false alarms.** If `x*` is uncovered but the online
  trail merges into a precomputed chain before its DP, the
  endpoint matches and replay fails: one wasted replay, already
  inside the `(1+ρ)L` expectation. At constant coverage this
  happens with probability near 1 conditional on failure (trail
  length `L` through a constant-density covered set), which is
  why online cost is `~2.4L` whether the lookup succeeds or not —
  there is no cheap "not in table" exit. Splitting into `r`
  independent tables/reductions divides per-table coverage but
  multiplies online trails by `r`; total online work is unchanged
  to first order and precomputation is unchanged exactly.
- **Loops / overlong chains.** Chain length is geometric with mean
  `L`; capping chains and the online trail at `kL` discards/fails
  with probability `e^{−k}`: 6.7e-3 at `k=5`, 4.5e-5 at `k=10`,
  2.1e-9 at `k=20`. A `10L` cap is free for practical purposes.
  Random-mapping cycles shorter than the DP scale are absorbed in
  the same discard rule.
- **Edge effects.** `x*` covered vs `y = f(x*)` covered differ
  only for chain starts/ends: relative effect `O(m/N) = O(1/L)`,
  negligible at every parameter above.

Net: false-alarm engineering moves the online constant between
~2L and ~6L. It cannot move precomputation, and precomputation is
the wall.

## 5. TMTO vs brute force vs BSGS

**Vs brute force (single target): TMTO is strictly dominated, at
every N, every memory.** Brute enumeration of `k` distinct
candidates succeeds with probability exactly `k/N`. TMTO after
`W = cN` precomputation evaluations succeeds with probability
`1 − e^{−c} < c` (merge waste), then pays online on top. At the
p=.50 point: TMTO spends `0.693N` evaluations for 50% success;
brute spends `0.693N` for 69.3% success, or `0.5N` expected for
certain eventual success. TMTO's only wins are (a) a table that
already exists / is given, (b) amortisation over many targets
sharing the identical `f` and space: total `cN + Q·(1+ρ)L` vs
brute `Q·N/2` breaks even at `Q ≳ 2c_p` (≈2 targets at p=.50,
≈7 at p=.95, for `L ≪ N`), or (c) an online deadline after free
precomputation. This puzzle has `Q = 1`, no given table, and no
deadline structure. (During precomputation each chain step is
itself oracle-checked, so early success probability tracks
coverage accumulated — exactly as in brute force, only slower per
evaluation. There is no "precompute now, succeed later" bonus to
offset this.)

**Vs BSGS/kangaroo: different problem, and where applicable BSGS
dominates TMTO by a square root.** BSGS needs the scalar in a
known contiguous interval; a hashed middle gives a uniform scalar
and no interval (agents 099/100: ≥176–192 bits of contiguous
constraint needed, none derived). Agent 138's live interval is the
36-char WIF *prefix* reading: width `2^53.728`, union-BSGS
`2^27.864` group ops — compute-trivial, extraction-starved
(expected attainable round-2 prefixes ≈0.17). For comparison only,
if the middle-20 *encoded* an interval of width `N` instead of
hashing, BSGS/kangaroo would price at `~sqrt(N)` group ops
(2^47.00 for letters, 2^51.70 for C=36, 2^59.54 for C=62; BSGS
memory `sqrt(N)` entries is the wall, DP-kangaroo trades it for
~2·sqrt(N) ops — seat 174's subject) with **no `Θ(N)`
precomputation**. So under the hash reading TMTO loses to brute
force; under the interval reading it loses to BSGS/kangaroo. There
is no reading of the mask frame under which DP-TMTO is the optimal
attack. The author's two repeated hints (rainbow, Shanks) cannot
both be literal mechanism for the same step: they price the same
space at `Θ(N)`-precompute and `Θ(sqrt(N))`-total respectively,
and at most one structure (hash preimage vs interval) can be real.

## 6. Exact feasibility boundary

TMTO is feasible iff all three hold (success prob `p`, variant
count `V = 1`):

```
N ≤ W_pre / c_p                                  (precomputation budget)
N ≤ M_max · T_on / ((1+ρ) · c_p)                 (memory × online budget)
Q ≥ 2·c_p  or table pre-exists                   (else brute dominates, §5)
```

The first inequality binds in every realistic regime. Boundaries
(`N_max = W/c_p`):

| Budget | W (evals) | N_max, p=.50 | N_max, p=.95 |
|---|---|---|---|
| EC 1e8/s, 1 day | 2^42.97 | 2^43.50 | 2^41.39 |
| EC 1e8/s, 1 yr | 2^51.49 | 2^52.02 | 2^49.90 |
| EC 1e8/s, 10 yr | 2^54.81 | 2^55.34 | 2^53.23 |
| Hash 1e10/s, 1 yr (counterfactual target hash) | 2^58.13 | 2^58.66 | 2^56.55 |
| EC 1e12/s, 10 yr (absurd: 10,000× optimistic GPU fleet) | 2^68.10 | 2^68.63 | 2^66.51 |

Translated to residual unknown characters at the EC-1yr/p=.50
boundary (2^52.02): at most **15.7 digits, 11.1 letters (C=26),
10.1 chars (C=36), 9.1 (C=52), 8.9 (C=58), 8.7 (C=62)** may remain
unknown. The full middle-20 exceeds that boundary by 14.4 bits
(digits) to 67.1 bits (C=62); letters by 42.0 bits — a factor of
~4e12 in work. Even the absurd row (2^68.63) covers only the
digit-middle space, at coin-flip probability, after a decade.
Memory/online check at the boundary: `N = 2^52`, `M = 2^35`
(1.1 TB) gives `L ≈ 2^16.5`, online trivial — confirming
precomputation, not storage or lookup, is the binding constraint,
and confirming that where TMTO is feasible at all here (residual
≤ ~11 letters), brute force is feasible sooner and simpler
(expected `N/2` EC evals, no table, no variant commitment to
`R`/DP parameters). Head-only spaces (2^19.93–2^35.73) sit deep
inside the feasible region for brute force (expected EC time at
1e8/s: ~1.5 s for letters, ~4.7 min worst charset C=62) — agent
137's grind-plausible residue — and TMTO
adds nothing there.

**Boundary statement:** DP-TMTO over the mask frame is feasible
iff the unknown residual is ≲2^52 (EC, 1 yr, p=.50; ≲2^50 at
p=.95) *and* the table is amortised/given; the actual middle-20
residual is 2^66–2^119, i.e. 14–67 bits beyond the boundary, and
`Q = 1`. Infeasible on both conditions independently.

## 7. Author/solver asymmetry: none that helps TMTO

- **Author building a covering table for the solver:** same
  `c_p·N` precomputation as the solver (the 2021 key pre-exists
  the 2024 puzzle; agent 137 §2.2 — a hash preimage cannot be
  retro-designed, and neither can a covering table be built
  cheaper for a known target: knowing `x*` makes the table
  unnecessary, not cheaper to cover with). Publishing the table
  would mean publishing `M` endpoints; the post+grid carry at
  most a few thousand bits total, versus `M ≥ 2^30` entries for
  any online-feasible parameterisation. No endpoint set exists in
  the published material, and none could be hidden in it. A table
  small enough to encode in the grid (`M ≲ 100`) leaves online
  `L ≈ N/100`, still ~brute force.
- **Author generating the key by chain derivation** (pick a start,
  iterate `f`/`H`/`R` `L` times, fund the result): this is the
  one real asymmetry, and it is not TMTO — it is a brainwallet
  with a structured passphrase (agent 034's live residue, seat
  162's subject). The solver's cost is then guessing the start
  space and exact `H`/`R`/`L`, not covering `N`; a DP table over
  `X` does not exploit it, because the chain that matters is one
  specific trail from an unknown start, and covering `X` to find
  it costs `Θ(N)` again. If the start space is small (dictionary
  words in `chains.jpg`: 2^17–2^20), forward enumeration of starts
  dominates any table.
- **Author precomputing before the puzzle / community sharing:**
  total work is invariant (`c_p·N`); sharing splits cost, it does
  not reduce it, and the prize (0.02 BTC) prices the whole table,
  not a share. Amortisation needs `Q ≥ 2` targets under the
  identical frame function; there is one prize address and no
  second target sharing charset/head/hash/`R` (seat 168's corpora
  are different functions/spaces and, per agent 031, there is no
  hash value to look up in them anyway).
- **Knowledge asymmetry is real but orthogonal:** the author
  knows the frame/middle (or the key) at zero search cost
  (agent 137: preimage locus is designable in 1 hash). That
  asymmetry is exploited by *extraction* (grey map → middle),
  which collapses `N` to a mechanism-named point, not by TMTO,
  which pays `Θ(N)` precisely when extraction has failed. TMTO
  is what remains when the puzzle's intended asymmetry is
  bypassed — and §6 prices that bypass as infeasible.

## Candidates checked

0. Arithmetic only (`check_167_rainbow.py` prints the tables
above; no candidate, chain, or table was constructed).

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**DP-TMTO over the mask-frame space is dead as a mechanism and as
an attack, on three independent grounds.** (1) *Form:* no target
hash is published, so the only definable chain function is
`f(x) = R(EC(SHA256(frame(x))))` at EC cost per step — generic
TMTO, not a rainbow lookup (agents 031/034). (2) *Cost:*
precomputation is `c_p·N` regardless of memory (0.693N at p=.50,
3.00N at p=.95); for middle-20 that is 2.2e4 yr (digits) to
1.5e20 yr (C=62) at an optimistic 1e8 EC/s, with memory/online
tradeoff `M·T_on ≈ 2.39·c_p·N` offering no feasible point
(35 TB table ⇒ online ~9.5 yr for letters, precomputation
4.4e12 yr). False alarms
are a quantified constant (replay factor ρ = 1.39 at p=.50,
online ≈2.39L; 10L cap fails at 4.5e-5), not the wall.
(3) *Dominance:* for the single target that exists, TMTO is
strictly worse than brute force at equal work (`1−e^{−c} < c`
success), and under the interval reading it is worse than
BSGS/kangaroo by a square root with no `Θ(N)` precompute. Exact
boundary: feasible iff residual `N ≲ 2^52` (EC 1 yr, p=.50;
≲11 unknown letters) *and* the table is given/amortised over
`Q ≥ 2` identical targets; the actual residual is 2^66–2^119
with `Q = 1`, 14–67 bits beyond the boundary. No author/solver
asymmetry rescues it: a covering table costs the author the same
`Θ(N)` and cannot be published inside the post/grid; chain
derivation by the author is a brainwallet, exploited by guessing
starts, not by covering `X`. "Rainbow table" therefore cannot be
the literal intended step over the mask frame; it survives only
as metaphor/misdirection or as a pointer at a small-start
derivation (seats 162/168/170 to close).

## Next

1. Seat 170 synthesis: carry the three-ground kill (form / cost /
   dominance) and the 2^52 boundary; do not re-price TMTO variants
   (rainbow column reductions, multiple tables) — they move
   constants inside §4, never the `Θ(N)` precomputation.
2. Any future TMTO proposal must first exhibit either a published
   target hash (making chains hash-cost — still 2.2e2 yr for the
   digit middle at 1e10/s, so necessary but nowhere near
   sufficient), a residual ≤2^52 with evidence, or `Q ≥ 2`
   identical targets. Absent one of those, table talk over the
   mask frame is arithmetic fiction (agent 034's rule, now with
   the DP constants filled in).
3. The feasible residues remain extraction (collapse `N` to a
   named point; agents 099/100/140) and, if the middle is ever
   known, head-only brute force (2^28–2^36) — neither needs a
   table.
