# Agent 285 — Kangaroo distinguished-point plan (conditional)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design + synthetic
pricing only. No real interval exists today (280 seats, hits 0; no
contiguous scalar interval or AP has been derived — seats 174, 177,
179, batch-21–28 READMEs), so nothing here runs against the target.
Optional checker `tools/ci/check_285_alg.py` is synthetic only:
planted scalars in synthetic intervals, pricing arithmetic, counts
only. Not run locally (workspace law: CI is the judge; coordinator
wires it). No author contact.

Seat 174 already priced kangaroo at `2^80/90/100/110` under rented
datacentre GPUs (`1–3×10^9` adds/s, $0.50/GPU-h). This seat does
not repeat that. It adds the three things 174 left open for this
programme: (1) an exact trigger spec — what shape of result from
seats 281–289 or later would even qualify; (2) owner-PC-only
pricing (no rental, no CUDA; seat 207 hardware/rates), which moves
the feasible ceiling down by ~20 bits; (3) a concrete DP design
with its failure semantics pre-registered, proven on synthetic
planted intervals in CI before any real use.

## Verdict up front

**Conditional GO design, currently NO-GO for lack of an interval.**
If a single interval/AP of width `W ≤ 2^80` is ever derived with
independent reproduction, kangaroo on the owner PC is a
hours-to-days job and should run. `2^80 < W ≤ 2^86` is an owner
ruling (weeks). `W > 2^88` owner-only is NO-GO; that territory
belongs to seat 174's rental pricing and an explicit owner
decision to spend. Below `W ≈ 2^54` kangaroo is the wrong tool —
deterministic BSGS/MITM (batch 21) is cheaper and its null
actually proves absence. A kangaroo non-collision proves nothing:
budget exhaustion is inconclusive, never a closure.

## 1. Trigger spec: what qualifies, what does not

Qualifies (any one, with width `W` and derivation independently
reproduced by a second seat/script before any run):

- **T1 interval:** proof-grade evidence `k ∈ [a, a+W)`, `a, W`
  exact integers. Shift `Q' = Q − aG`, solve `k' ∈ [0, W)`.
- **T2 arithmetic progression:** `k = r + s·x`, `x ∈ [0, W)`,
  `s ≢ 0 (mod n)`. Transform `Q' = s⁻¹(Q − rG)`, solve for `x`.
  Any `s` works algebraically; `s` need not be small. (Seat 286
  small-factor structure, if it ever yields this shape, lands here.)
- **T3 few intervals:** union of `J` intervals, `J` small
  (say `J ≤ 64`): tame herds seeded in each interval, one wild
  herd; price as width `J·W` for the tame side and state `J`
  explicitly. `J` large is not kangaroo territory.

Does **not** qualify, however small the measure: fragment unions
(batch-21 MITM shape — `2^26.53` intervals at kangaroo-sized
measure is still fragmentation, seat 177), token-twice / charset
filters (no interval shape at any width), hash160/brainwallet
preimage lanes (hash output has no interval), grey-map extracts
unless a seat converts one into T1/T2 form. Measure is not shape.

Width gates (owner PC, §3 pricing, planning rate class E):

| Width | Ruling |
|---|---|
| `W ≤ 2^54` | BSGS/MITM instead (deterministic, §4) |
| `2^54 < W ≤ 2^80` | **GO** once §5 gates pass |
| `2^80 < W ≤ 2^86` | Owner ruling: mean 2.5–10 d, budget ~6–24 d |
| `W > 2^88` | NO-GO owner-only; seat 174 rental table + spend decision |

## 2. Design (the exact variant the checker proves synthetically)

- **Herds.** Tame walkers start at known scalars spread
  deterministically over `[0, W)`; wild walkers start at
  `Q' + u_j·G` with small known offsets `u_j`. Both herds use the
  identical jump function. A tame/wild DP collision gives
  `k' = (tame start + tame distance) − (wild offset + wild
  distance)`; verify `k' ∈ [0, W)` and full oracle (pubkey +
  derived address) before any token is reported. Same-herd
  collisions are discarded and that walker reseeded.
- **Jump function.** 32 jump sizes, geometric spread (ratio
  `2^(1/4)`), normalised to mean `μ = √W/2`, selected by the low
  5 bits of affine `x`. Two hard requirements, both asserted in
  the checker: **gcd of jump sizes = 1** (a common factor `g > 1`
  confines every trail to one residue class mod `g`; tame and
  wild trails in different classes can never merge — this silently
  kills naive scaled-powers-of-two jump sets), and jump-selection
  bits disjoint from DP bits.
- **No negation, no endomorphism in the base design.** X-only /
  negation variants buy ≤ √2 (seat 179) at the cost of fruitless
  cycles and sign bookkeeping; GLV buys ≤ √6 on paper. Neither is
  banked. With positive jumps only, trail distance is strictly
  increasing, so cycles are impossible at these scales — one whole
  failure class deleted. A future solver may add negation only
  after demonstrating it on synthetic intervals at equal width.
- **Distinguished points.** DP = top `d` bits of affine `x` zero,
  `d` chosen for ≈ `2^21` stored DPs: `d ≈ log2(W)/2 − 20`
  (c = 2 planning), clamped so mean trail `2^d ≤ √W/32`
  (overshoot after merge negligible vs total ops). Entry 32 B
  conservative (truncated x + herd + distance) ⇒ ≈ 64 MiB table
  at every width in §3; DP storage is a dial, never the wall
  (seat 174 §2, confirmed at owner scale). False DP matches from
  x-truncation are filtered by the algebraic collision check.
- **Batch inversion.** Walkers step in lockstep batches
  (≥ 64 walkers); affine `x` for the whole batch via Montgomery's
  trick (1 inversion + ~3 mults/point), exactly as seat 207
  mandates for MITM. Per-point inversion demotes the solver a
  full rate class and fails the §5 benchmark gate by construction.
- **Trail cap / reseed.** A walker exceeding distance `4W` or
  `20·2^d` steps without a DP is reseeded at a fresh start
  (counted). This bounds pathological trails; it does not create
  a completeness claim.
- **Checkpoint.** DP table + walker states + counters, atomic
  write, outside the repo, counts-only logs, seat-209 hit
  protocol (stop, verify locally, report token + counts only,
  key never printed/committed). DP distances are key-adjacent
  material once a collision exists — checkpoint files are treated
  as private and never leave the owner PC.

## 3. Owner-PC pricing (synthetic model, not measurement)

Rates from seat 207 (estimates, to be replaced by the §5 synthetic
benchmark): class D compiled 1 core `2M` steps/s, class E compiled
6 cores **`10M` steps/s planning** (range 3M–30M), class G
hypothetical Vega 7 Vulkan `30M` (not recommended: days of kernel
work to save days of runtime, same verdict as seat 207). A
kangaroo step (mixed addition + batch-inversion share + jump
select + DP test, no table lookup) is no more expensive than a
MITM giant step, so class E is conservative. Expected ops
`c·√W`, `c ∈ [1.15, 2.0]` (seat 174: modern 3-herd ~1.15 claimed,
classic ~2; planning uses `c = 2`). Times are means at class E;
budget column is `f = 2.303×` mean, labelled heuristic (~90%
under an exponential collision-time model — a planning device,
not a theorem; §5 replaces it with the synthetic empirical
distribution before any real run).

| W | ops (c=2) | mean @10M/s | budget f=2.303 | d | DPs | table @32 B |
|---|---|---|---|---|---|---|
| 2^64 | 2^33 ≈ 8.6×10^9 | 14 min | 33 min | 12 | ~2^21 | ~64 MiB |
| 2^72 | 2^37 ≈ 1.4×10^11 | 3.8 h | 8.8 h | 16 | ~2^21 | ~64 MiB |
| 2^80 | 2^41 ≈ 2.2×10^12 | 2.5 d | 5.9 d | 20 | ~2^21 | ~64 MiB |
| 2^84 | 2^43 ≈ 8.8×10^12 | 10 d | 24 d | 22 | ~2^21 | ~64 MiB |
| 2^88 | 2^45 ≈ 3.5×10^13 | 41 d | 94 d | 24 | ~2^21 | ~64 MiB |
| 2^96 | 2^49 ≈ 5.6×10^14 | 1.8 yr | 4.1 yr | 28 | ~2^21 | ~64 MiB |

Sensitivity: `c = 1.15` divides times by 1.74 (`2^80` mean
1.5 d); class D single core multiplies by 5 (`2^80` mean 13 d —
still runnable, so even a single-threaded compiled solver is not
disqualified at `W ≤ 2^80`); class E low end 3M/s multiplies by
3.3. Electricity at these widths is single-digit dollars and is
not the constraint; calendar and interval correctness are.
Contrast seat 174: the same `2^80` is 7–12 min on one rented
modern GPU — the owner-PC ceiling is a hardware statement, not
an algorithm statement, and it is the honest one under the
programme's no-spend posture.

## 4. Why not BSGS above the crossover, why not kangaroo below it

Capped-table BSGS with baby table `m` entries costs `W/m` giant
steps; kangaroo costs `2√W`. Crossover at `W = 4m²`: `m = 2^24`
(batch-21 table, 512 MiB) ⇒ `W = 2^50`; `m = 2^26` (1 GiB) ⇒
`W = 2^54`; `m = 2^28` (4 GiB, at the owner PC's RAM edge) ⇒
`W = 2^58`. Below crossover BSGS is both cheaper and
deterministic — its null closes the interval, kangaroo's cannot.
Above crossover kangaroo's memory stays ~64 MiB while BSGS time
explodes (`W = 2^80`, `m = 2^26`: `2^54` giant steps ≈ 57 yr at
class E). The batch-21 fragment MITM (measure `2^45.113` per
fragment-placement, deterministic, minutes) is untouched by this
seat: kangaroo never substitutes for it, because fragments are
unions, not intervals (§1).

## 5. Gates before any real run (all must hold)

1. **Trigger evidenced:** T1/T2/T3 shape + width, derivation
   reproduced independently; width inside §1 gates or owner
   ruling recorded for the `2^80–2^86` band.
2. **Synthetic proof green in CI:** `check_285_alg.py` recovers
   planted scalars in synthetic intervals (widths `2^18`, `2^22`,
   multiple seeds, nonzero interval offset exercising the T1
   shift) through the §2 design — batch inversion, gcd-1 jumps,
   DP collision algebra — counts only. The production solver
   must additionally pass the same test at `2^32`+ on the owner
   PC with its real code path before touching the target.
3. **Negative control:** synthetic target *outside* the interval
   exhausts budget with no collision and is reported
   **inconclusive**, demonstrating the solver never fabricates a
   null. (Checker includes the pricing/budget arithmetic for
   this; the EC negative control belongs to the production
   solver's self-test, where budget is affordable.)
4. **Benchmark gate:** measured jumps/s on synthetic walkers
   (seat 207 §6 pattern). ≥ 3M/s aggregate ⇒ proceed as priced;
   1M–3M ⇒ re-price calendar, owner re-approves window;
   < 1M ⇒ implementation defect (per-point inversion or scalar
   mult per step), fix before burning owner-PC days.
5. **Budget pre-registered:** stop budget `f ×` mean with `f`
   fixed before starting (recommend `f = 3` for `W ≤ 2^80`,
   calendar permitting), checkpoint/resume proven, hit protocol
   (seat 209) in place. Extending budget mid-run is a new
   declared decision, not a default.

**Reading rules, fixed now.** Collision + full oracle verify =
solved (report token + counts only). Budget exhausted, no
collision = **inconclusive**: the interval is demoted by the
pre-registered factor only (heuristic posterior multiplier
`e^(−f)` under the exponential model, labelled as such), never
closed, and the run must not be quoted as excluding the interval.
Interrupted = resume from checkpoint or report partial counters
with no verdict. This asymmetry vs BSGS is the price of the
memory dial and must survive into batch-29/30 synthesis wording.

## Candidates checked / Hits

Oracle-checked: **0**. Hits: **0**. No target arithmetic, no
candidate generation, no local run. The checker plants synthetic
scalars in synthetic intervals and asserts pricing arithmetic;
its counts (trials, steps, DPs, recovered count) are pending CI
and are not quoted here.

## Next step

Coordinator: wire `check_285_alg.py` into batch-29 CI, report
counts + verdict. Seats 283/284 (BSGS interval derivation A/B)
and 286/289 should report any interval/AP result in §1 trigger
form (shape, width in bits, reproduction status) so this plan
can be invoked or ruled out without re-derivation. Until a
trigger exists, correct programme state: **kangaroo design ready
and synthetically priced, owner-PC ceiling `W ≈ 2^80` GO /
`2^86` ruling / `2^88` NO-GO, nothing to run.**
