# Agent 203 — Baby-table builder capped slice + honest memory/IO pricing for the 2^24 table

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0.**
Synthetic only: `tools/ci/check_203_baby.py` builds a capped
16,384-entry slice (cap 20,000) of the rectangle-MITM baby table
seats 190/196 price for the interior-36 union search, counts and a
timing class only, no candidate/scalar/key printed, not run locally
— CI is the judge. Sources read: seat 190 (fragmentation-tax
correction, lane design), seat 196 (census + MITM sizing as a
function of clean-extract count `F`), `tools/ci/harness.py`
(Jacobian machinery, x-only match, seat-179 parity hole).

## Hypothesis

Seat 196 sizes the owner-PC run as a shared baby table
`m = 2^24` entries, "~0.5 GB at 32 B/entry", "one build, reused
across placements", giant steps `F · 2^24.113` over 8 placements.
Two of those three pricing claims are wrong in detail, and the
third (giant-step count) is not the whole cost: lookup cache
traffic and per-step affine recovery ride on every giant step.
None of this kills the lane — it reprices it, and it changes the
optimal table size at small `F`.

## Method

The script builds the baby table the way the real builder must:
baby scalars `1 + i0·D + j0` (the `+1` shift removes the infinity
entry `i0 = j0 = 0`; index `i0·v + j0` fits 24 bits at `m = 2^24`),
generated incrementally — mixed addition of `G` inside a row, one
precomputed row-jump addition between rows — with affine x
recovered by Montgomery batch inversion over streaming blocks of
2,048 points (one inversion per block, ~3 multiplications per
entry, points discarded; only a 64-bit x-fingerprint → index map
survives). Slice geometry is synthetic (`128 × 128`, synthetic row
step); the real builder takes per-placement `(u, v, D)` parameters,
since interval width `W` runs from `2^42` at `p = 2` to `~2` at
`p = 9` and the split must adapt. Planted synthetic entries must
recover by fingerprint lookup; negated planted points must flag as
a relation outcome (x-only table, seat 179), never as a silent
miss. The arithmetic half asserts every number quoted below.
Timing is reported as a power-of-two class of µs/entry on CI
hardware for the Python path — a class, not an owner-PC promise.

## 1. Correction: the table is rebuilt per placement, not shared across placements

Under seat 190's rectangle decomposition the baby side is
`{i0·D + j0}` where `D = 58^(52−p)/2^40` is the placement's
interval step. `D` differs for every `p ∈ {2,…,9}`, and so do the
split dimensions, so the baby contents differ per placement. The
table **is** shared across all `F` fragments at a fixed placement
(fragment offset `a_c` moves to the giant side) — that part of
seat 196 stands — but there are **8 builds**, `8 · 2^24 = 2^27`
baby entries total, not one. The alternative decomposition
(contiguous baby offsets `j·G`, genuinely placement-independent)
is the one whose giant side costs `≈ B` per fragment — exactly
the fragmentation tax seat 190 removed. You cannot have both the
shared table and the square-root giant count.

Consequence by `F` (giant steps over 8 placements,
`F · 2^24.113`, seat 196):

| F | Giant steps | Baby entries (8 builds) | Dominant side |
|---:|---:|---:|---|
| 1 | 2^24.113 | 2^27 | baby, by 7.4× |
| 10 | 2^27.435 | 2^27 | comparable |
| 210 | 2^31.827 | 2^27 | giant, by 28× |
| 20,000 | 2^38.398 | 2^27 | giant, overwhelmingly |

And `m = 2^24` is only near-optimal at `F ≈ 10`. The size
minimising build + giant per placement is `m = sqrt(F · M)`,
`M = 2^45.113`: `2^22.556` at `F = 1` (total `2^23.556` per
placement, seat 190's figure), `2^24.217` at `F = 10`,
`2^26.412` at `F = 210`. At large `F` a bigger table than `2^24`
would cut giant steps if RAM allows (below); at `F = 1` the
`2^24` table is 2.7× oversized. Size the table from the measured
`F` (seat 196 census), don't fix it at `2^24` in advance.

## 2. Memory pricing: "~0.5 GB" is the one format nobody should build

32 B/entry is a full x-coordinate **without its index** — unusable
as stored. Usable formats at `2^24` entries (asserted in script):

| Format | B/entry | Table |
|---|---:|---:|
| 64-bit x-fingerprint + 32-bit index, struct-of-arrays | 12 | **192 MiB** |
| Fingerprint + index, 16 B aligned slot | 16 | 256 MiB |
| 128-bit fingerprint + index | 20 | 320 MiB |
| Full x only, no index (seat 196's figure) | 32 | 512 MiB |
| Full x + index, struct-of-arrays | 36 | 576 MiB |
| Full x + index, padded struct | 40 | 640 MiB |
| Open-addressing hash, 16 B slots, load ≤ 0.5 (`2^25` slots) | — | **512 MiB** |
| Python `dict` int→int (script prints measured lower bound) | ~100 | ~1.6 GiB |

The fingerprint formats are not a compromise: expected false
fingerprint hits over the whole run are
`giant · 2^24 / 2^64`, i.e. `2^−8.2` at `F = 210` and still only
`~0.33` expected at the census-cap worst case `F = 20,000`, each
resolved by one full-point recomputation. A 64-bit fingerprint is
plenty; 128-bit buys nothing. Baby x-values are distinct (baby
scalars span `≪ n/2`, no negation pair inside the table), so
fingerprint collisions are the only collisions, at the rate above.

Recommendation: **open-addressing hash, `2^25` slots × 16 B =
512 MiB**, one to two random accesses per giant lookup. The
192 MiB sorted packed array is the RAM-tight fallback, but binary
search costs ~24 probes per lookup (upper levels cache-resident,
still several DRAM accesses per giant step) — it trades 320 MiB
of RAM for a multiple on the dominant cost. A Python dict table
(~1.6 GiB lower bound, before interpreter and block overhead) is
the format to avoid on a few-GiB machine. All compiled formats fit
comfortably; RAM is not the constraint, lookup latency is. If `F`
comes back large and RAM allows, `m = 2^26` in the same hash
format is 2 GiB and quarters the giant side versus `2^24`.

## 3. IO and per-step pricing: what a "giant step" actually costs

A giant step is not one group operation. It is a mixed addition,
batch-inversion amortisation (~3 field multiplications/entry to
get affine x — a Jacobian x cannot be hash-looked-up), and a
random-access lookup into a table far larger than any L3. Priced
honestly, with assumptions labelled:

- **Lookup traffic (lower bound, asserted):** one 64 B cache line
  per giant lookup is `2^7.827 ≈ 227 GiB` of DRAM read traffic at
  `F = 210`, `~1.0 TiB` at `F = 1,000`, `~21 TiB` at
  `F = 20,000`. Bandwidth alone (~20 GB/s) makes this seconds to
  ~20 minutes; latency is the real price — serialised at ~80 ns
  per miss, `F = 210` is ~5 minutes of pure lookup latency single-
  threaded, hidden only by parallelism and prefetching across
  fragments/placements (table is read-only during the giant phase,
  so it parallelises cleanly).
- **Compiled arithmetic (assumption, not measured):** ~15–20
  field-multiplication equivalents per baby entry (mixed add +
  batch inversion) and similar per giant step. At 0.3–1.0 µs/entry
  a `2^24` build is ~5–17 s, eight builds ~40–134 s; giant phase
  at 0.5–1.5 µs/step is ~32–95 min single-core at `F = 210`
  (seat 196's "hours" is a safe upper bound, not the floor),
  ~5–16 min across 6 cores if parallelised ideally, and
  50–151 h single-core at `F = 20,000` — a deliberate multi-day
  or many-core job at the cap, not a casual one.
- **Python path (script measures the class in CI):** the slice
  builder's µs/entry class extrapolates directly — class `k`
  (2^k–2^(k+1) µs/entry) means `2^24 · 2^k` µs per build, e.g.
  class 3 is ~2.2–4.5 min per placement build in Python, ~18–36
  min for eight, before a giant phase that is one to two orders
  of magnitude worse per step than compiled. Python is for the
  census and the proof slice; the union MITM itself needs compiled
  code. This was implicit in seat 196 ("hours on a PC in compiled
  code"); it is now priced.
- **Sort/build IO:** building the hash is `2^24` random inserts
  (~1 GiB cache-line traffic, seconds). Radix-sorting the packed
  form instead is 4 passes × read+write × 192 MiB = 1.5 GiB
  traffic (asserted), also seconds. Neither matters next to the
  giant phase except at `F = 1`, where builds dominate everything.
- **Disk:** persisting a table is 192–512 MiB written and read
  back per placement — seconds on any SSD, ~2–6 s on a spinning
  disk — and pointless: placements run sequentially, the table is
  rebuilt in RAM and discarded. Persisting all eight (1.5–4 GiB)
  buys nothing unless the run must resume across restarts.
  Memory-mapping a sorted file does not dodge the cost; random
  lookups page-fault into the same RAM the table would occupy.

## 4. Builder requirements carried into the real run

1. Per-placement parameters `(u, v, D)` with `u·v ≈ m` sized from
   measured `F` (§1), `v ≤ W`, `u ≤ B`; baby scalar `1 + i0·D + j0`
   so no infinity sentinel is needed and the stored index is
   `i0·v + j0` in 24 bits (at `m = 2^24`; widen with `m`).
2. Streaming blocks with batch inversion; never one inversion per
   entry, never materialise all Jacobian points (packed that is
   96 B/entry of pure overhead, in Python far worse).
3. Fingerprint hit ⇒ full-point resolution with three outcomes:
   exact, **negated (relation hit = solve, report bare, exit 2 —
   seat 179)**, false fingerprint (count and continue). The slice
   script proves the negation flags rather than misses.
4. Counts-only reporting: entries built, distinct fingerprints,
   collisions, lookups, false hits, relation hits, elapsed class.
   No fingerprint, index, or scalar in any log — a hit is
   reproduced from deterministic generation order, per harness
   discipline.

## Candidates checked / Hits

Oracle-checked: **0**. Synthetic slice entries: 16,384 (cap
20,000), planted/negation checks and pricing assertions counted by
the script. Hits: **0** (no target contact; nothing here can hit).

## Verdict

The baby table is cheap and fits easily in its usable formats
(192 MiB packed, 512 MiB as a hash) — seat 196's "~0.5 GB" lands
on the right number for the wrong format. The real repricing is
structural: **8 builds, not 1** (baby contents are
placement-dependent), table size should follow measured `F`
(`2^22.556` at `F = 1` up to `2^26.412` at `F = 210`), and the
giant phase is lookup-latency-bound compiled work — minutes to
~an hour at `F = 210`, multi-day single-core at the `F = 20,000`
cap. None of this changes the lane's feasibility at plausible
`F`; it changes what the owner should actually build.

## Next step

Coordinator: wire `check_203_baby.py` into batch-21 CI and report
its counts line and timing class verbatim. Then, once seat 196's
census returns `F`: size `m ≈ sqrt(F · 2^45.113)` capped by RAM,
build per placement in compiled code as a 16 B-slot hash, and run
the giant phase parallel across fragments — gated, as seat 196
§4 already requires, on the synthetic solver proof and the
seat-179 `RELATION_HIT` fix.
