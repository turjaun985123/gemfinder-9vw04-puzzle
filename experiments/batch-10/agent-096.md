# Agent 096/100 — BSGS/kangaroo run plan if a range hypothesis survives

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Planning only; no
search run, no candidate generated, no key material touched.

Sources: `experiments/batch-05/README.md` (BSGS feasibility frame and
the agent-046 pre-registered rule), `experiments/batch-07/agent-067.md`
(fragment placement geometry and union-BSGS costs),
`experiments/batch-09/agent-088.md` (pubkey point analysis, storage
and scaling table). Nothing here re-derives those results; this seat
turns them into an executable go/no-go plan for the day some other
seat produces a defensible interval.

## Hypothesis

BSGS/Pollard-kangaroo is a *finisher*, not a discovery method. It
becomes the correct next step iff — and only iff — a surviving range
hypothesis confines the scalar `k` to a known interval (or a union of
intervals, or an affine form reducible to one) narrow enough to
satisfy the agent-046 rule, with the interval derived exactly and
independently of the search itself. Today no such interval exists:
batch-05 records no published or derived interval, the token supplies
only 48.7 bits against the ~176–192 bits needed, and agent-088 shows
the exposed point is a generic full-order secp256k1 point that
publishes no range. So the current verdict is **NO-GO**, and this file
is the pre-registered plan that prevents both failure modes later:
(a) refusing to run a genuinely feasible interval, and (b) burning
weeks on an infeasible one because the goalposts moved after an
exciting extraction.

## Method

Take the three source frames as fixed inputs and compose them:

1. Agent-046 thresholds (via batch-05/088) as the decision rule on
   interval width `W`.
2. Agent-067 placement geometry as the menu of fragment shapes that
   could actually supply such an interval, with their exact costs.
3. Agent-088 storage/scaling arithmetic, extended with explicit
   throughput scenarios, as the RAM/time model.
4. A precondition list, an implementation split (CI vs owner PC),
   and a checklist that must pass *in order* before any real run.

All arithmetic is shown inline. Throughput figures are labelled
scenarios, not hardware claims: the real rate must be benchmarked on
the actual machine before any commitment (§5, precondition P6).

## Evidence

### 1. Exact preconditions — all must hold before a run is even priced

- **P1. A stated interval, not a vibe.** The hypothesis must name
  explicit integer bounds `[a, b)` (half-open), width `W = b - a`,
  or an explicit union `{(a_i, W_i)}` with interval count `B`, or an
  affine form `k = a + s·t`, `t ∈ [0, W)`. "The key is probably
  small / patterned / near X" is not an interval and does not start
  this plan.
- **P2. Exact derivation.** Bounds must come from integer arithmetic
  on the claimed constraint, reproducible from the write-up alone.
  For a WIF fragment (the likeliest supplier, §3): declare placement
  `p` and length `L` *before* scoring (agent-067, agent-060 stage
  rules); the fragment must be Base58-clean as extracted (any repair
  is a separate, counted variant); prefix claims must pass the K/L
  two-char gate (`Kw Kx Ky Kz L1 L2 L3 L4 L5`) and the 0.255%
  attainability gate; no chars 46–51 may be counted as interval
  structure (checksum-owned filter bits only, agent-067 §4), and
  char 44/45 boundary fuzz must be handled by widening, not ignored.
  Concretely, with fragment value `v` (Base58-decoded) and
  `s = 52 - p - L` unknown trailing chars, the encoded integer lies
  in `X ∈ [v·58^s, (v+1)·58^s)`; mapping through
  `X = 0x80·2^296 + k·2^40 + 2^32 + chk` (agent-067) by
  `k = floor((X − 0x80·2^296 − 2^32) / 2^40)` at both ends, then
  widening by 1 on each side, gives exact `[a, b)`. The widening
  costs nothing at any feasible `W` and removes all edge-case doubt.
- **P3. Transform stated.** The run solves for `t ∈ [0, W)` against
  `P' = P − a·G` (or the affine equivalent), with `k = a + t`
  recovered at the end. Y-parity (agent-088) does not halve anything
  and the negated interval `[n−b, n−a)` is not a second run — the
  directed interval already contains the answer or it doesn't.
- **P4. Variant accounting.** The number of extraction variants that
  were (or will be) tried to produce this fragment must be declared.
  One pre-registered fragment → one interval → one run at the priced
  cost. `N` cherry-picked variants → `N` intervals, and the budget
  is `N ×` the per-interval cost; if that product crosses a
  threshold in §2, the answer is no-go until the variant list is cut
  by an independent argument. This is the multiple-testing guard:
  a 36-char prefix passing the K/L gate is strong evidence only if
  it wasn't the best of ten thousand tries.
- **P5. Correctness proven on synthetic keys first.** The exact
  solver build must recover planted scalars in synthetic intervals
  of width 2^20, 2^30, 2^40, including edge placements `t = 0` and
  `t = W−1`, and BSGS and kangaroo builds must agree on a shared
  small case. Endpoint re-encoding checks (synthetic `k` just inside
  `[a, b)` reproduces the fragment; just outside does not) validate
  the P2 arithmetic. No synthetic pass, no real run.
- **P6. Measured throughput.** Benchmark jumps/sec (kangaroo) or
  group-ops/sec (BSGS) on the actual run hardware, with the actual
  distinguished-point parameters, for long enough to be stable.
  Extrapolate with the solver's constant factor and a safety
  multiplier (plan on ≥4× the naive `sqrt(W)` op count; kangaroo
  constants and DP overhead live in that factor). If the extrapolated
  wall time exceeds the pre-agreed budget, it is a no-go or a
  hardware decision — not a "start it and hope".
- **P7. Checkpoint/resume and stop rule.** The run must checkpoint
  distinguished points (kangaroo) or baby table (BSGS) to persistent
  disk and resume after interruption without restarting. A maximum
  op/wall budget is fixed *before* starting, as a multiple of the
  expected op count. Exceeding it triggers re-examination of P1–P4
  (is the interval wrong?) before any extension; kangaroo is
  probabilistic, so "no hit yet" is quantified against the solver's
  coverage model, never treated as proof the interval is empty, and
  never as a reason to run forever.
- **P8. Hit handling and secrecy.** A hit is verified only through
  `tools/verify.py` (compressed-pubkey equality, agent-088), reported
  to the owner privately, and never committed, logged, or printed —
  no WIF, no private key, no `t` value in any artifact (with `a`
  known, `t` *is* the key). This precondition alone decides the
  CI-vs-PC split in §5.

### 2. W thresholds — the agent-046 rule, applied without drift

From batch-05, confirmed by agent-088: classic BSGS comfortable at
residual `W ≤ 2^64` (RAM-bound), kangaroo comfortable at `W ≤ 2^80`,
**pre-registered rule: run if `W ≤ 2^90`, do not run if `W > 2^110`.**
Reaching `W = 2^80` needs 176 bits of scalar constraint; `W = 2^64`
needs 192 bits; the token's 48.7 bits would leave 207.3 bits even if
it were a scalar constraint, which is not established.

| Width `W` | Decision | Solver |
|---|---|---|
| `W ≤ 2^64` | **GO** (once P1–P8 pass) | BSGS or kangaroo; BSGS table is the constraint (§4) |
| `2^64 < W ≤ 2^80` | **GO** | Kangaroo (BSGS storage prohibitive) |
| `2^80 < W ≤ 2^90` | **GO, priced** | Kangaroo; P6 benchmark decides the schedule, not feasibility |
| `2^90 < W ≤ 2^110` | **NO-GO by default** | Grey zone: only a further independent constraint shrinking `W`, or an explicit owner decision with benchmarked hardware and a fixed budget, reopens it. Enthusiasm about the extraction does not. |
| `W > 2^110` | **DO NOT RUN** | Return to extraction seats; ~2^55+ ops is not a plan |

For a *union* of intervals (non-prefix fragments, §3) the rule
applies to the union-BSGS cost exponent `C` (cost ≈ 2^C group ops,
agent-067), not to the total measure `M`: a union is runnable iff
`2·C ≤ 90`-ish in the same sense — i.e. `C ≤ 45` for the run zone,
`C > 55` dead — *and* the baby-table size `m` at the optimum fits
RAM. Fragmentation (`B > W`, cost ≈ `B`) is priced by `B`, however
small the total measure looks. Suffix fragments are the standing
trap: their checksum chars shrink the apparent measure without
shrinking the search (agent-067 §4).

### 3. Fragment placements that could supply the interval

Agent-067's table, restated as run decisions. `W` = single-interval
width (prefix/`p=1`), cost = union-BSGS group ops, table = baby-step
entries at the optimum.

| Placement | L=36: `W` / cost | L=40: `W` / cost | Decision |
|---|---|---|---|
| Prefix `p=0` (if attainable) | 2^53.728 / 2^27.864 | 2^30.296 / 2^16.148 | **GO, trivial** — minutes-scale; the K/L gate (0.255%) is the real test |
| `p=1` (if attainable) | 2^47.870 / 2^24.935 | 2^24.438 / 2^13.219 | **GO, trivial** |
| Early middle (floor, `B ≤ W`) | — / 2^23.556 | — / 2^11.840 | **GO, trivial**; table 2^22.556 / 2^10.840 entries |
| Centred (`p=8` / `p=6`) | — / 2^38.249 | — / 2^26.533 † | 36: **GO, priced** (hard but conceivable); 40: GO |
| Latest scalar-only (`e=44`) | — / 2^44.107 | — / 2^20.675 | 36: edge of run zone (`C≈44`); 40: GO |
| Suffix (`p=16` / `p=12`) | — / 2^85.113 | — / 2^61.681 | **NO-GO both** — checksum chars are filter bits, not search reduction |

† L=40 centred touches mixed char 45; cost is for the truncated
39-char scalar part (agent-067).

Reading of the table:

- **A 36-char prefix is a solve iff attainable.** `W = 2^53.728`
  sits deep inside the GO zone; BSGS at 2^27.864 ops with a
  2^26.864-entry table (≈122M entries, ≈3.9 GB at 32 B/entry) or
  kangaroo at ~2^26.864-scale ops both finish quickly on modest
  hardware. The entire difficulty is upstream: producing a fragment
  that passes Base58-cleanliness + K/L gate + attainability under
  P4 variant accounting.
- **A 40-char fragment is feasible at every scalar-zone placement**
  (≤2^26.533) and dead only as a suffix (2^61.681). Placement
  declaration still matters: it changes cost by ~2^45 between best
  and worst case.
- **A 20-char fragment supplies nothing runnable**: prefix
  `W = 2^147.455` (far beyond the 2^110 don't-run line), best-case
  cost 2^70.420 with a 2^69.420-entry table. It needs ~58+ further
  independent bits before this plan applies at all (agent-067).
- Any placement touching chars 46–51 gets **zero interval credit**
  for those chars; truncate to `e=44`, price by `B(p)`, use the rest
  as a post-filter only.

### 4. RAM / time table

Op count model: ≈2·sqrt(W) group ops for BSGS (baby + giant) and
the same order for kangaroo with a constant factor > 1 absorbed in
the P6 safety multiplier. BSGS storage at agent-088's naive
32 B/entry. Times are pure scaling at three labelled aggregate
throughputs — 2^20 ≈ 1M ops/s (single modest CPU core scale),
2^25 ≈ 33M ops/s (multi-core / modest GPU scale), 2^30 ≈ 1B ops/s
(strong GPU aggregate, agent-088's hypothetical) — lower bounds
ignoring overhead, to be replaced by the P6 benchmark.

| `W` | Ops ≈2·sqrt(W) | BSGS table | @2^20/s | @2^25/s | @2^30/s |
|---|---|---|---|---|---|
| 2^40 (40-char prefix scale) | 2^21 | 2^20 entries, 32 MB | 2 s | <0.1 s | <0.1 s |
| 2^54 (36-char prefix) | 2^28 | 2^27 entries, ~4.3 GB | 256 s | 8 s | 0.25 s |
| 2^64 | 2^33 | 2^32 entries, ~137 GB | 2.3 h | 256 s | 8 s |
| 2^80 | 2^41 | 2^40 entries, ~35 TB | 24 days | 18 h | 34 min |
| 2^90 (run threshold) | 2^46 | 2^45 entries, ~1.1 PB | 2.1 years | 24 days | 18 h |
| 2^100 (grey zone) | 2^51 | — | 68 years | 2.1 years | 24 days |
| 2^110 (don't-run line) | 2^56 | — | ~2,200 years | 68 years | 2.1 years |

RAM consequences:

- **BSGS is RAM-capped, not time-capped.** Even at `W = 2^64` the
  naive table is ~137 GB; optimised encodings (truncated x +
  index, sorted arrays) buy a small constant, not an order of
  magnitude. Capping the table at `m` entries raises time to
  `m + W/m` giant steps — e.g. `m = 2^32` at `W = 2^80` means
  2^48 giant steps, worse than kangaroo. BSGS is therefore the
  right solver only for `W ≲ 2^64`, and the obvious one for the
  fragment cases in §3 (tables ≤ ~4 GB).
- **Kangaroo RAM is a tunable, not a wall.** Distinguished-point
  storage is set by the DP rate: choose it so the expected stored
  DP count lands around 2^24–2^28 entries (≈0.5–12 GB at
  32–48 B/entry with index overhead), trading a modest constant in
  walk length. Disk-backed DP storage with checkpointing (P7) is
  the design point for `W ≥ 2^80`.
- The table also shows why the agent-046 lines sit where they do:
  `W = 2^90` is an overnight-to-weeks job across plausible
  hardware; `W = 2^110` is years even at the most optimistic rate
  in the table. The grey zone is a hardware-and-budget question,
  which is exactly why it defaults to no-go.

### 5. Implementation plan — CI vs owner PC

The split is decided by P8 (secrecy) and P7 (persistence), not by
convenience:

**In CI (public, ephemeral, time-capped): code and synthetic proof only.**

1. Solver selection: prefer a vetted existing Pollard-kangaroo /
   BSGS implementation over writing one; pin the exact commit,
   record it in the seat file that adopts it, and audit the
   interval-input and hit-output paths before trusting it. A
   from-scratch solver is acceptable only with the full P5 test
   battery, since a subtle jump-table or DP bug silently converts
   a feasible interval into a false negative.
2. CI jobs: build; P5 synthetic recovery tests (2^20/2^30/2^40,
   edges included); P2 endpoint re-encoding tests; BSGS-vs-kangaroo
   agreement on a shared small case; a short benchmark smoke test
   (sanity, not the P6 number). All with synthetic keys only.
3. **Never in CI:** the real interval, the real fragment, or any
   run whose logs/artifacts could contain `t` or `k`. CI logs and
   artifacts are not a secret store; a hit printed there is a
   published private key. This holds even if the interval itself
   is already public — `t` is the secret.

**On the owner PC (private, persistent): the real run.**

4. Rebuild the CI-proven commit locally; re-run the P5 battery on
   the actual binary; run the P6 benchmark on the actual hardware
   (CPU vs GPU path decided by measured jumps/sec, not by spec
   sheet) and record the extrapolated wall time against the
   pre-agreed budget before starting.
5. Configure DP rate for the RAM target in §4; enable checkpointing
   to persistent disk; fix the P7 stop budget in writing (ops and
   wall clock) in the run log — the log records parameters, op
   counts, and DP counts, never candidate scalars.
6. Run; on a collision/hit, stop, verify via `tools/verify.py`
   locally, and report to the owner privately per P8. On budget
   exhaustion without a hit, report ops expended and the coverage
   probability under the solver's model, then re-examine P1–P4
   before any extension decision.
7. Parallelism: kangaroo parallelises cleanly across cores/GPUs
   with a shared DP store (agent-088); BSGS baby-table generation
   parallelises but the table itself is the shared bottleneck.
   Scaling claims come from the P6 benchmark at the real worker
   count, including DP-store contention, not from multiplying a
   single-core number.

**Sequencing:** steps 1–3 can be done *now*, before any interval
exists, so that a surviving hypothesis meets a proven solver rather
than starting a tooling project under excitement. Steps 4–7 wait for
the checklist in §6 to pass in full.

### 6. Go / no-go checklist

Every box must be checked, in order, with the evidence named. Any
unchecked box = NO-GO, and the failing box says where work resumes.

- [ ] **Interval exists**: explicit `[a, b)` / union / affine form
      written down (P1), from a named seat's surviving hypothesis.
- [ ] **Derivation exact**: placement `p`, length `L` declared;
      Base58-clean; K/L + attainability gates passed if prefix;
      no checksum chars counted as structure; bounds widened (P2).
- [ ] **Width passes agent-046**: `W ≤ 2^90` (or union cost
      `C ≤ 45` with fitting table); `W > 2^110` is an automatic
      no-go; grey zone needs an explicit owner decision (§2).
- [ ] **Variants accounted**: `N` declared, `N ×` cost still inside
      the threshold (P4).
- [ ] **Solver proven**: pinned build passes P5 synthetic battery
      in CI, including edge placements and cross-solver agreement.
- [ ] **Throughput measured**: P6 benchmark on the run hardware;
      extrapolated wall time (with ≥4× safety) inside the
      pre-agreed budget.
- [ ] **RAM/disk fits**: BSGS table or kangaroo DP store sized per
      §4, checkpoint/resume demonstrated on a synthetic run (P7).
- [ ] **Stop rule fixed**: op/wall budget and coverage-reporting
      agreed before starting (P7).
- [ ] **Secrecy arranged**: real run on owner PC only; logs record
      parameters and counts, never scalars; hit path is
      `tools/verify.py` + private owner report, nothing committed
      (P8).

## Candidates checked

0. No interval exists to run against; no candidate was generated,
placed, completed, or oracle-checked by this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**NO-GO today, GO the moment the checklist passes.** Batch-05 and
agent-088 agree there is currently no interval, and the token alone
(48.7 bits) is ~128 bits short of even the `W = 2^90` run threshold.
But the finish is fully priced in advance: a 36-char prefix fragment
(`W = 2^53.728`, ~2^28 ops, ~4 GB table) or any scalar-zone 40-char
fragment ends the puzzle in minutes-to-hours once attainability and
variant accounting are satisfied; kangaroo covers single intervals
up to `W = 2^90` within an overnight-to-weeks envelope depending on
benchmarked hardware; `W > 2^110`, suffix placements, and 20-char
fragments are pre-registered dead ends that no amount of compute
enthusiasm should reopen. The solver can and should be selected,
pinned, and synthetically proven in CI before any interval exists;
the real run belongs on the owner PC only, because a hit in CI logs
would publish the key.

## Next step

Extraction seats (grey-map / WIF-structure) remain the unblock: they
must produce a fragment with declared placement passing the §6
gates, ideally ≥36 chars at prefix/early-middle placement. In
parallel, and only if the owner wants the finisher pre-built,
execute §5 steps 1–3 (solver selection, pinning, CI synthetic
battery). The instant a checklist-complete interval exists, apply
§2 mechanically — run if `W ≤ 2^90`, don't if `W > 2^110` — and
verify any hit solely through `tools/verify.py`, reporting it to
the owner without committing it.
