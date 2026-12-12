# Agent 207 — Solver performance model: ops/sec classes and owner-PC runtime table

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0.**
Analysis only; no solver was run anywhere by this seat. Optional
arithmetic checker `tools/ci/check_207_perf.py` (pure arithmetic,
<100 table rows asserted, counts/runtimes only, not run locally —
CI is the judge, coordinator wires it). Sources: seat 190
(fragmentation-tax correction, union-MITM design), seat 196
(census + sizing function), batch-20 README (measured census:
`F=66` tier-1+2 headline, `F=169` grand union, run 48837408523
GREEN, controls higher — not signal, as pre-registered).

**Verdict up front: performance is not the gate.** At the measured
`F`, the union MITM is 1.20×10⁹ giant steps (tier-1+2) or
3.07×10⁹ (grand union). A competently compiled batched solver on
the owner PC (Ryzen 5 PRO 5650G class, 6C/12T, Vega 7 iGPU, no
CUDA) finishes the grand union in **minutes** (planning estimate
≈5 min, range ≈2–17 min); even a single compiled core is
≈10–50 min, and even a 100k ops/sec implementation is an
overnight-class job, not a wall. The gates remain exactly seat
196 §4's: synthetic solver proof and seat-179 `RELATION_HIT`
reporting. A Vulkan/iGPU solver is unjustified: its best case
saves minutes against days of kernel development and validation
risk. All ops/sec figures below are **labelled estimates** from
reasoning + literature anchors, not measurements on the owner PC;
§6 specifies the synthetic micro-benchmark that replaces them
with a measured rate before any real run.

## 1. Work to be priced (seats 190/196, measured F)

Per-fragment measure `M = 2^45.113`, shared baby table
`m = 2^24` entries, placements `p = 2..9` (8):

```
giant steps = F · 8 · M / m = F · 2^24.113   (≈18.14M per fragment)
F=66  (tier-1+2): 2^30.157 ≈ 1.20×10^9 giant steps
F=169 (grand):    2^31.514 ≈ 3.07×10^9 giant steps
baby build:       2^24 = 16.78M entries, once, reused everywhere
```

One "op" in this model = one giant step = **one incremental EC
point addition of a fixed step point + extraction of affine
x + one baby-table lookup** (x-only match, parity/relation
reported per seat 179). Chain seeding is negligible: one scalar
multiplication per fragment×placement chain (528 chains at
`F=66`, 1,352 at `F=169`; more if split across threads), each
tens of µs compiled. Baby build (16.78M adds + inserts) is
1.4% / 0.5% of the giant count and is priced as overhead, §5.
Controls are not searched (seat 190).

Two implementation choices decide the ops/sec class more than
hardware does, and both are mandatory for the fast classes:

- **Incremental chains, never scalar multiplication per step.**
  A scalar mult is ~20–50 µs compiled (literature anchor §3);
  per-step scalar mults collapse any implementation to
  ≤50k ops/sec/core regardless of language.
- **Batch inversion for affine x.** Jacobian addition is cheap,
  but affine `x = X/Z²` needs a field inversion per point if
  done naively — inversion-dominated (~µs-class) and 10–50×
  slower than the addition itself. Montgomery's trick over a
  batch of 256–4,096 giant points amortises this to ~3 field
  multiplications per point + 1 inversion per batch. The same
  batching enables software prefetching of baby-table slots, so
  DRAM latency (~80–100 ns random access into a ~512 MiB table)
  is hidden rather than serialised.

Baby-table representation assumed for the fast classes: open
addressing, `2^25` slots (load ½), 16 B/slot (64-bit x
fingerprint + 32-bit baby index + padding) = **512 MiB**,
comfortably inside the owner PC's RAM. A 64-bit fingerprint
gives expected false matches `giant·baby/2^64 ≈ 0.003` at
`F=169` — negligible, and any fingerprint hit is fully verified
before it means anything (seat 196 §4.1 full-WIF filter). A
sorted-array + binary-search table (256 MiB) is explicitly
**not** assumed: ~24 dependent random accesses per lookup would
demote the solver by an order of magnitude. (A radix-partitioned
/ sort-merge join variant could match or beat hashing by making
access sequential, at higher implementation complexity; not
needed at this size.)

## 2. Owner-PC hardware envelope

Ryzen 5 PRO 5650G class: 6 physical cores / 12 threads (Zen 3),
Vega 7 integrated GPU (7 CU), **no CUDA**; Vulkan/RADV is the
only GPU compute route and shares system DDR4 bandwidth and RAM
with the CPU. Planning uses 6 physical cores; SMT (12 threads)
typically adds 0–30% on latency-bound lookup work and is a
benchmark question (§6), not an assumption. At compiled-class
runtimes (minutes) thermals/power are irrelevant; they only
matter for the Python classes (hours of sustained load).

## 3. Ops/sec classes (ESTIMATES, not measurements)

Literature anchors used only for order of magnitude, on other
machines: mixed Jacobian+affine addition is 8M+3S field
operations; libsecp256k1 field multiplication benchmarks at
~7 ns (Apple silicon, internal bench) to ~26 ns (x86-64), mixed
addition ~79 ns internal on Apple silicon, while a pure-Python
mixed addition measures ~2.8 µs on the same class of machine
(https://btclib-ecc.readthedocs.io/en/latest/performance.html;
https://git.nostrdev.com/mleku/next.orly.dev/src/commit/8772ea087ca462f28850261b3417cfd3c8e49c57/pkg/p256k1/docs/BENCHMARK_REPORT_AVX2.md).
Zen 3 portable (non-assembly) field arithmetic will be slower
than libsecp256k1 assembly; the ranges below absorb that.

| Class | Implementation | Planning ops/sec (aggregate) | Estimate range |
|---|---|---:|---:|
| A | Pure Python, 1 core (Jacobian adds in Python, dict baby table) | 30k | 10k–100k |
| B | Python + libsecp256k1 FFI per addition, 1 core, dict lookup | 100k | 30k–300k |
| C | Compiled (Rust/C), 1 core, but per-point inversion and/or unbatched lookup | 200k | 50k–500k |
| D | Compiled, 1 core, incremental chains + batch inversion + prefetched hash lookup | 2M | 1M–5M |
| E | As D, 6 physical cores, shared read-only baby table | **10M** | 3M–30M |
| G | Hypothetical expert Vulkan compute on Vega 7 iGPU | 30M | 10M–100M |

Reasoning per class: **A** — Python pays µs-class overhead per
field operation (anchor above: 2.8 µs per mixed addition before
x-extraction and lookup, on faster silicon); a 16.78M-entry
Python dict also costs ~1–3 GB and minutes-to-tens-of-minutes to
build. **B** — FFI removes field arithmetic but each step still
pays Python loop + call + point serialisation/parsing overhead.
**C** — compiled but inversion- or latency-bound per step; this
is also where a per-step-scalar-mult design lands. **D** —
per-step budget at planning rate is 500 ns: mixed addition
(~11 field ops), batch-inversion share (~3 field ops), hash
probe + prefetch, loop overhead; 200 ns–1 µs per step brackets
portable-Rust to assembly-assisted implementations. **E** —
D × 6 cores with shared-table contention and memory-latency
effects discounting perfect scaling (planning 10M vs naive
12M); random-access bandwidth demand is trivial (~64 B × 10M
= 640 MB/s), so latency hiding, not bandwidth, is the limit.
**G** — Vega 7 has the shader count for tens of M adds/sec in
principle, but 256-bit field arithmetic is multi-instruction
64-bit emulation on this iGPU generation, the 512 MiB table
lives in shared system RAM with scatter access, and there is no
CUDA ecosystem to borrow a proven kernel from; range is
speculative and the class exists only to price the option.

## 4. Runtime table (giant steps ÷ planning rate; ranges in checker)

| F | Giant steps | A 30k | B 100k | C 200k | D 2M (1 core) | E 10M (6 cores) | G 30M (iGPU hyp.) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.81×10⁷ | 10 min | 3.0 min | 1.5 min | 9 s | 2 s | <1 s |
| 10 | 1.81×10⁸ | 1.7 h | 30 min | 15 min | 1.5 min | 18 s | 6 s |
| **66 tier-1+2** | **1.20×10⁹** | **11.1 h** | **3.3 h** | **1.7 h** | **10.0 min** | **2.0 min** | **40 s** |
| **169 grand** | **3.07×10⁹** | **28.4 h** | **8.5 h** | **4.3 h** | **25.6 min** | **5.1 min** | **1.7 min** |
| 210 (seat-190 example) | 3.81×10⁹ | 35 h | 10.6 h | 5.3 h | 31.7 min | 6.4 min | 2.1 min |
| 1,000 | 1.81×10¹⁰ | 7.0 d | 2.1 d | 25 h | 2.5 h | 30 min | 10 min |
| 20,000 (census cap) | 3.63×10¹¹ | 140 d | 42 d | 21 d | 2.1 d | 10.1 h | 3.4 h |

Range check on the headline rows: class E at `F=169` spans
1.7 min (30M) to 17.0 min (3M); class D spans 10–51 min. Even
the pessimistic end of every compiled class keeps the measured
grand union under an hour. This supersedes seat 190's
"hours on a PC" phrasing for `F=210`, which implicitly priced a
slower/single-threaded implementation; the correction is in the
implementation class, not the step count, which is unchanged.
Only the census-cap worst case (`F=20,000`, not the measured
reality) reaches hours-to-days in compiled classes.

## 5. Baby-table size trade-off and overheads

At `F=169`, varying `m` (slots = `2m` × 16 B):

| m | Baby build | Giant steps | Table slots | Class-E giant time |
|---:|---:|---:|---:|---:|
| 2²² | 4.19M | 1.23×10¹⁰ | 128 MiB | 20.4 min |
| 2²³ | 8.39M | 6.13×10⁹ | 256 MiB | 10.2 min |
| **2²⁴** | **16.78M** | **3.07×10⁹** | **512 MiB** | **5.1 min** |
| 2²⁵ | 33.55M | 1.53×10⁹ | 1 GiB | 2.6 min |
| 2²⁶ | 67.11M | 7.66×10⁸ | 2 GiB | 1.3 min |

Keep `m = 2^24` (seats 190/196): build is seconds-to-a-minute
compiled, table fits easily, and larger tables buy minutes at
the cost of worse cache/TLB behaviour per lookup (the planning
rate would likely sag, eating the gain). Drop to `2^23` only if
RAM pressure appears on the owner PC; the run is still ~10 min
class-E. Apply a 1.5–3× wall-clock overhead factor to all
planning figures for build, inserts, chain seeding, OS noise
and checkpointing (seat 209): class-E grand union is then
≈8–15 min worst-planning — still not a scheduling problem.
Checkpoint/resume granularity can therefore be coarse
(per placement, or per fragment×placement: 1,352 units of
~2.27M steps ≈ 0.2 s each at class E — checkpoint per placement
is plenty).

## 6. Recommendation and pre-run benchmark gate

1. **Build class D/E**: compiled solver (Rust or C), incremental
   chains, batch inversion, open-addressing fingerprint table,
   x-only match with `RELATION_HIT` reporting (seat 179/202),
   6 threads over fragment×placement units. No GPU work.
2. **Measure, don't trust this table**: before the real run, the
   solver self-benchmarks on synthetic chains — e.g. 2²⁴ giant
   steps against the real-size baby table with synthetic step
   points, counts/timing only — and prints measured aggregate
   ops/sec at 6 and 12 threads. Extrapolated grand-union time
   from the measured rate is the run/no-run number. Pre-registered
   reading: ≥1M ops/sec aggregate ⇒ grand union ≤51 min, run as
   planned; 100k–1M ⇒ run tier-1+2 first (≤3.3 h worst), then
   grand as an overnight job; <100k ⇒ implementation is in
   class A/B/C by accident — fix batching/incremental chains
   before burning owner-PC hours. A synthetic planted-fragment
   recovery (seats 201/206) remains a correctness gate entirely
   separate from this speed gate; a fast wrong solver is worse
   than a slow right one, because its null would be quoted.
3. **Scope order**: tier-1+2 (`F=66`, the 190-literal headline)
   and grand union (`F=169`) differ by 2.6× ≈ 3 planning-minutes
   at class E — just run the grand union in one job and report
   both scopes from the same pass if the solver tags fragment
   provenance; the tier split only matters if the measured rate
   lands in the slow band above.
4. Python (class A/B) is an acceptable *fallback* for tier-1+2
   only if compiled-solver work stalls — 3–11 h and a multi-GB
   dict — but it must still pass the same synthetic proof and
   relation-reporting gates; speed never waives correctness.

## Candidates checked / Hits

Oracle-checked: **0**. Hits: **0**. No EC arithmetic, no
candidate generation, no local solver run; the checker script is
arithmetic over the sizing formula and the estimate classes
above, counts only.

## Next step

Coordinator: wire `check_207_perf.py` into batch-21 CI and
report its verdict. Seat 210's owner-PC command spec should
quote class E planning (≈5 min grand union, 1.5–3× overhead)
with the §6 synthetic benchmark as the measured-rate gate, and
should not schedule GPU/Vulkan work for this lane. If the
measured owner-PC rate later contradicts the class ranges here,
that measurement supersedes this model and should be recorded
against it.
