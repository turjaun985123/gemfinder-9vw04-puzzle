# Agent 237 — Small integer seeds: capped CI scan of common RNGs

Status: NOT SOLVED. Oracle candidates checked locally: **0** (CI
only, per law; script not run locally). Hits: **0 pending CI** —
no hit is claimed before the CI verdict. Script:
`tools/ci/check_237_gen.py`, cap 20,000 offers, counts only, no
seed/stream/candidate printed.

Seat: ROSTER3 batch 24 (digit-generator identification round 2),
237 "Seed-space: small integer seeds, capped CI scan". Sibling
lanes are not duplicated: family deep-dives are 231 (Python/MT),
232 (JS/V8), 233 (numpy/PCG); date/time seeds are 236;
spreadsheet/manual fingerprints are 234/235. This seat is the
breadth complement: many common RNGs, one small seed range each,
exact prefix comparison against the real stream.

## Hypothesis and prior

Hypothesis: the author generated the 525 grid digits (reading
order) with a common RNG seeded by a small integer they typed —
`seed(42)`, `Random(123)`, `srand(1)` — read through a standard
digit extraction (`randint(0,9)`, `floor(random()*10)`,
`rand()%10`, `nextInt(10)`).

Prior is low and stated plainly. Seat 147 proved plain PRNG
extraction is iid-uniform for fingerprint purposes, and the real
stream's lag-1–3 equality ban alone costs ≈0.7^522 ≈ 10^-81 per
stream; step +1 = 6 (vs ≈52 expected) and the P-arc cost more.
So a full plain match in *any* searchable seed space is already
near-impossible, and this scan is not expected to find one. Its
value is different: (a) exact enumeration closes the
small-seed × common-RNG cell as run, instead of leaving it as a
probability argument a sceptic can wave at; (b) the prefix-length
distribution is a calibrated statistic — a prefix far beyond
chance would localise a generator family even without a full
match, and would contradict the iid reading; (c) it is cheap
(early exit: ≈1.11 digits generated per seed on average, seeding
dominates) and spends the cap exactly.

## Enumeration (exact, as coded)

20 pipelines × seeds 0..999 ascending = **20,000 offers = cap**,
truncated = 0 (asserted in-script). One offer = one
(pipeline, seed) digit stream compared against the real
525-digit stream, stopping at the first mismatch; the recorded
statistic is the common-prefix length. A prefix of 525 is a full
match: the scan stops, prints counts so far plus a bare
`FULL_MATCH`, exits 2, and never prints the seed (reproducible
privately from pipeline order + printed offer counts).

| # | Pipeline | Extraction |
|---|---|---|
| 1 | Python `random` (MT19937, init_by_array) | `randrange(10)` |
| 2 | Python `random` | `floor(random()*10)` |
| 3 | MT19937 init_genrand (numpy legacy `RandomState`) | masked-rejection `randint` |
| 4 | MT19937 init_genrand (numpy legacy) | `floor(random_sample()*10)` |
| 5 | Java `java.util.Random` (48-bit LCG) | `nextInt(10)` |
| 6 | Java `java.util.Random` | `floor(nextDouble()*10)` |
| 7 | MSVC `rand()` LCG | `rand()%10` |
| 8 | MSVC `rand()` LCG | `floor(rand()/32768*10)` |
| 9 | ANSI C example LCG (glibc-example constants) | `rand()%10` |
| 10 | glibc `random()` TYPE_3 additive | `random()%10` |
| 11 | minstd 16807 | `state%10` |
| 12 | minstd 48271 | `state%10` |
| 13 | xorshift32 | `out%10` |
| 14 | xorshift32 | `floor(uniform*10)` |
| 15 | xorshift64* | `out32%10` |
| 16 | splitmix64 | `out32%10` |
| 17 | PCG32 (stream selector 54) | `out%10` |
| 18 | PCG32 (stream selector 54) | `floor(uniform*10)` |
| 19 | mulberry32 (JS seeded snippet) | `floor(uniform*10)` |
| 20 | Numerical Recipes LCG (JS snippet form) | `floor(state/2^32*10)` |

PRNG code is adapted from seat 147's CI-green
`check_147_gen.py`, plus mulberry32 and the NR LCG. Exactness:
Python `random` is exact stdlib; numpy legacy follows its
`RandomState` construction (init_genrand + masked rejection /
53-bit double, per 147); Java/MSVC/ANSI/NR LCGs, minstd,
xorshift, splitmix64, PCG32 and mulberry32 follow their
published recurrences. Two stated exceptions: glibc TYPE_3
seeding is class-level only (147 caveat) — row 10 closes the
class as coded, not exact `srandom` compatibility; PCG32 uses
the demo stream selector 54 — other stream selectors are a
different cell. Seed 0 follows each recurrence (forced nonzero
where 0 is absorbing; minstd maps `s -> s mod (m-1) + 1`).

Grid parse is asserted in-script against the established
fingerprint (525 digits, lag-1–3 equality = 0, step +1 = 6), and
a synthetic self-test (planted stream matches 525, digit-0
mutation matches 0, all pipelines emit 0–9) runs before the scan.

## Pre-registered reading

Expected threshold counts under the iid approximation
(20,000 offers, P(prefix ≥ k) ≈ 10^-k):

| Statistic | Expected |
|---|---|
| ge_1 | ≈2000 |
| ge_2 | ≈200 |
| ge_3 | ≈20 |
| ge_4 | ≈2 |
| ge_5 | ≈0.2 |
| ge_6 | ≈0.02 |
| ge_8 | ≈0.0002 |
| full (525) | ≈10^-525 iid; ≈10^-81 for the lag ban alone (147) |

Pipelines sharing a seed are correlated and some first outputs
are biased at tiny seeds (small-state LCG/xorshift starts), so
these are orders of magnitude, not exact tails. Rules fixed
before the run:

- **max_prefix ≤ 5, ge_6 = 0:** clean null. Closes exactly:
  seeds 0..999 × the 20 pipelines above, plain extraction,
  reading order. Nothing wider — not larger/special/date seeds,
  not postprocessing, not other RNGs (below).
- **ge_6 ≥ 1 but ge_8 = 0:** mildly surprising (≈2% under iid),
  recorded in the batch synthesis, **not chased** — no seed
  neighbourhood sweep around it; that is the multiplicity trap.
- **ge_8 ≥ 1:** signal (≈0.02% under iid). Coordinator arranges
  private reproduction to identify the (pipeline, seed) — the CI
  output deliberately does not contain it — then checks whether
  a stated postprocessing rule extends the prefix. No parameter
  sweep is authorised by this seat.
- **Full match:** generator identified. Stop, sealed handling
  as coded (counts + `FULL_MATCH`, exit 2); the seed is
  reproduced privately by the coordinator. Note a generator ID
  alone does not yield the key (seat 150): digits were already
  known; it re-prices construction-direction lanes (batches
  25–26) and any seed=key/payload link would need its own
  evidenced seat.

## Exclusions (not closed by a null here)

- Seeds ≥ 1000, including author-plausible specials 1234, 1337,
  2024, 12345; negative seeds; string/passphrase seeds.
- Date/time seeds around 2024-12-21 — seat 236's lane.
- Postprocessed pipelines (lag-ban rejection, asymmetric step
  kernel, repair, letter arcs): seat 147 showed only these can
  produce the fingerprint class, so a plain null here must never
  be quoted against them. A seeded postprocessing scan needs the
  exact pipeline pinned first (147 §3), or it is an unbounded
  sweep.
- Other RNGs: C# `Random`, Go `math/rand`, Rust `rand`
  (ChaCha), PHP `mt_rand`, Ruby `Random`, V8 `Math.random`
  (unseedable from JS; seat 232), spreadsheet `RAND`/
  `RANDBETWEEN` (unseeded; seat 234).
- Other extractions of the same RNGs (nibble/byte/decimal-block
  forms from 147's census), other PCG stream selectors, exact
  glibc `srandom` seeding, column-major digit order (plain
  output is iid in every order, 147 — order cannot rescue it,
  but the exact cell closed is reading order).

## Candidates / hits

Oracle candidates checked: **0 by design** — this seat compares
digit streams, it constructs no key candidates. Seed offers
planned: 20,000 (= cap, truncated 0). Full matches / hits:
**pending CI**, none claimed. Puzzle NOT SOLVED.

## Next (coordinator)

1. Run `tools/ci/check_237_gen.py` in CI with the batch-24
   scripts; report offers, ge_4/ge_5/ge_6/ge_8, max_prefix and
   full_matches per the reading rules above.
2. On a clean null, record the closed cell exactly as worded in
   the first reading rule; do not widen it in synthesis (240).
3. On ge_8 ≥ 1 or `FULL_MATCH`, private reproduction first,
   synthesis second; no sweep without a new pre-registration.
