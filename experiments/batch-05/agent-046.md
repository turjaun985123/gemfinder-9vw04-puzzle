# Agent 046 — Pollard kangaroo vs BSGS for this target

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Analysis only; no solver
was run, no candidate key was generated or tested.

## Hypothesis

The author's Shanks/BSGS hints ("very important here", 2025-01-13) are
only literally actionable if the clues secretly confine the scalar `k`
to a known interval (or an equivalent arithmetic progression) of width
`W << 2^256`. If such a bound exists, Pollard's kangaroo (lambda method)
— not textbook BSGS — is the practical solver at any interesting width,
because it trades BSGS's `O(sqrt(W))` memory for tunable distinguished-
point storage. If no bound exists, both algorithms are equally dead:
the exposed pubkey alone leaves `W ~= 2^256`, i.e. `~2^128` group
operations either way.

## Method

Read `PUZZLE.md` and the batch-01..04 coordinator syntheses; compared
the two algorithms on complexity, memory, parallelism and known
secp256k1 tooling; calibrated "feasible" against the Bitcoin Puzzle
Transaction's exposed-pubkey puzzles (#75..#135, key in
`[2^(n-1), 2^n)`, width `2^(n-1)`), which are the only public
large-interval ECDLP solves. All timings below are order-of-magnitude,
using `~1-3 x 10^9` point-additions/sec for one modern GPU (reported
RCKangaroo/PSCKangaroo kernel: ~3.3 GKeys/s on an RTX 5070; older
RTX 3080 Ti kangaroo implementations ~1 Gsteps/s).

## Evidence

### What this target gives us — and what it does not

- We have the exact compressed pubkey
  `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
  (spends in 2021/2024 exposed it). That is the necessary input for
  both BSGS and kangaroo — an address alone would force brute force.
- **No reduced key range has been published** (`PUZZLE.md`), and
  batch-04 confirmed the author-endorsed privatekeys.pw page is a
  summary/oracle record, explicitly not a range.
- Nothing found in batches 01-04 is an interval: the digit layer is a
  structured stream with no extracted bound; the `9vw04`/`9vwo4` token
  is at best a substring filter (batch-02: leaves >=197 bits, and a
  substring constraint is not contiguous in scalar space); the
  brainwallet reading (batch-03) gives a hash output, which has no
  interval structure at all. A filter that removes `t` bits of entropy
  does **not** shrink `W` for BSGS/kangaroo unless it pins the scalar
  to a contiguous block or an arithmetic progression (see below).

### Head-to-head

Let `W` = interval width, `P = kG`, `k` known to lie in `[a, a+W)`.

| Axis | BSGS (Shanks) | Pollard kangaroo (lambda) |
|---|---|---|
| Time | Deterministic `~2*sqrt(W)` group ops (`m = ceil(sqrt(W))` baby steps `jG`, then giant steps `P - i*m*G` until a table hit) | Expected `~1-2*sqrt(W)` ops (constant is implementation/herd dependent: classic ~2, JeanLucPons ~2.08, modern 3-herd RCKangaroo ~1.15 claimed); probabilistic, no hard bound, high variance |
| Memory | `O(sqrt(W))` table entries — the killer. At 16-32 B/entry (truncated x + index): `W=2^64` -> 2^32 entries = 64-128 GiB; `W=2^80` -> 2^40 entries = 16-32 TiB; `W=2^100` -> exabytes. Time-memory tradeoff exists (store `B` babies, pay `W/B` giant steps) but only slides along the same wall | Tunable. Only distinguished points (x-coordinate matching a `d`-bit mask) are stored: expected `~ops/2^d` entries. RAM is a dial, not a wall; larger `d` = less RAM/communication, slightly longer walks before a collision is noticed |
| Parallelism | Awkward at scale: baby table must be shared/sharded, every giant step is a random-access hash lookup into a huge table; memory bandwidth and lookup dominate. Sorting-based variants help but still move `O(sqrt(W))` data | Near-linear: thousands of independent tame/wild walkers per GPU, herds split across machines with only DP exchange; checkpointing is just the DP table. This is why every large puzzle solve used kangaroos |
| Determinism / progress | Exact progress bar, guaranteed finish, reusable baby table across targets with the same `m` | Expected-time only; can finish at 5% or 300% of expectation; "progress" is a probability, not a fraction |
| Failure modes | OOM / lookup-bound; silently wrong if interval assumption is wrong (same for both) | Fruitless cycles (mitigated by jump design), DP table growth/OOM on long runs if `d` too small, variance |

Both can in principle exploit secp256k1's negation/endomorphism
equivalence classes for a constant-factor gain (up to ~sqrt(6) in
idealised counts), with extra bookkeeping and fruitless-cycle risk;
this changes constants, never the verdict.

### What has actually been solved in practice

Exposed-pubkey Bitcoin puzzles, width `2^(n-1)`, expected kangaroo work
`~sqrt(W)`:

- **#80** (width 2^79, ~2^40 ops): minutes on one modern GPU
  (reported RCKangaroo median ~301 s).
- **#110 / #115**: reported 2.1 days / 13 days on 256 Tesla V100s
  (JeanLucPons Kangaroo README figures).
- **#120** (width 2^119): solved Feb 2023. **#125**: Jul 2023.
  **#130** (width 2^129, ~2^64.5 ops): solved Sep 2024 — at
  ~3 Gops/s/GPU that is ~275 GPU-years of expected work, i.e. a
  hundreds-of-GPUs, many-months campaign (or a lucky early collision).
- **#135** (width 2^134, ~1.15*2^67 ~= 1.7e20 ops expected): reported
  solved Jul 2026 after ~5 months on 200 GPUs. That is far less than
  the expected work at quoted per-GPU rates, so it necessarily
  involved an early collision (kangaroo variance) and/or faster
  hardware than the public benchmarks — it must not be read as
  "2^134 is now a 5-month job".
- #140/#145/#150/#155/#160 (pubkeys exposed) remain unsolved; each
  +5 bits multiplies expected work by ~5.7x.

No BSGS solve anywhere near these widths exists, for the memory
reasons above; BSGS in practice (e.g. albertobsd/keyhunt `-m bsgs`,
CPU, RAM-for-speed knob) is a small/medium-interval and teaching tool.

### Known tools (if an interval ever appears)

- **Kangaroo**: JeanLucPons/Kangaroo (reference CUDA/CPU, DP-based,
  multi-GPU/client-server heritage); RCKangaroo by RetiredCoder
  (current SOTA CUDA kernel, solver of #120-#135 lineage);
  PSCKangaroo (fork: compact 16 B DPs, RAM cap, crash-safe
  checkpoints — built for long single-GPU runs); oritwoen/kangaroo
  (Rust/wgpu, runs on AMD/Intel/Apple GPUs, less battle-proven).
- **BSGS**: albertobsd/keyhunt BSGS mode (CPU); small scripted BSGS
  for `W <= ~2^50` verification work. No maintained GPU BSGS rivals
  the kangaroo tools at large `W`, because the table is the problem.

### What would be needed here

1. **An interval, first.** Any one of these clue outcomes would do:
   - explicit bounds `[a, b)` with `b-a = W`;
   - known high bits of `k` (contiguous block);
   - known low bits / modular constraint `k = r + s*x`, `x in [0, W)`:
     transform to `P - rG = x*(sG)` and run either algorithm against
     base point `sG` (some kangaroo tools support this natively);
   - a grid extraction that yields a small scalar directly
     (`k < 2^b`, i.e. `a = 0`) — the batch-03 "grid-bounded scalar +
     BSGS" hybrid.
   A passphrase/hash, a WIF substring, or per-character constraints do
   not qualify without such a transformation.
2. **A width the prize can pay for.** Prize is 0.0202076 BTC
   (~$2,000 at posting). Expected single-GPU time at ~1-3 Gops/s:
   `W=2^64` seconds-minutes; `W=2^80` ~10-40 min; `W=2^90` ~half a
   day to a day; `W=2^100` ~4-13 days; `W=2^110` ~4-13 months;
   `W>=2^120` needs a GPU fleet and dwarfs the prize. So a sane
   author-designed BSGS puzzle would hide `W <= ~2^90`, and anything
   `>= 2^110` is a #110+-class campaign, not a $2k puzzle step.
3. **Then**: kangaroo (RCKangaroo/PSCKangaroo on NVIDIA, JeanLucPons
   as reference) with DP bits sized to RAM, checkpointed; BSGS only
   as an independent cross-check if `W <= ~2^64` (table fits in
   ~64-128 GiB) or for synthetic small-width tests of the pipeline.
   Verify any hit against the pubkey/address oracle before believing
   it; never commit a hitting key.

Note the tension this exposes in the hints: if the author literally
means BSGS, they either (a) hid a modest interval and used the
textbook name for the sqrt attack (kangaroo still wins in practice),
(b) use "BSGS" loosely for "meet-in-the-middle / grind", as batch-04
found for "rainbow table", or (c) do not know the memory wall. The
"no software, just your Brian" hint (2025-01-09) further suggests the
intended solve is a clue extraction, with BSGS at most a final
mechanical step over a small residual interval.

## Candidates / hits

Candidates checked: **0**. Hits: **0**.

## Verdict

**Blocked, not dead — and kangaroo > BSGS if unblocked.** With no
published or derived interval, neither algorithm can start; running
either against the full 256-bit space (~2^128 ops) is not a plan.
The BSGS hint is therefore evidence *for* a hidden bound/structure in
the grid or token, not an instruction that can be executed today.
If a bound of width `<= ~2^90` is ever extracted, this becomes a
same-day kangaroo job; `2^100`-`2^110` is a deliberate multi-GPU
campaign; beyond that it is #120/#130-class and irrational for the
prize. Textbook BSGS is the right tool only for small widths and
deterministic verification.

## Next

- Other seats: hunt specifically for interval-shaped structure —
  a scalar bound, known high/low bits, an affine/modular form
  `k = r + s*x`, or a grid extraction whose output range is provably
  `< 2^90`. Report any candidate bound with its width in bits; that
  number alone decides feasibility via the table above.
- Pre-register the decision rule: `W <= 2^90` -> kangaroo immediately;
  `2^90 < W <= 2^110` -> cost/benefit ruling from the user first;
  `W > 2^110` -> do not run, revisit clue interpretation.
- If a bound appears, first validate the solver pipeline on a
  synthetic key inside a small sub-interval (known-answer test), then
  run the real target checkpointed, DP table persisted.
