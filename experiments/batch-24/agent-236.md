# Agent 236 — Seed-space: date/time seeds around 2024-12-21

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per
law; script not run locally). Hits: **0 pending CI** — no hit is
claimed before the CI verdict. Script:
`tools/ci/check_236_gen.py`, `harness.Harness(cap=20000)` for the
oracle lane, counts/hits only, no candidate/seed/scalar printed.

## Hypothesis — two lanes, one seed space, never merged

The grid was posted 2024-12-21 04:05 UTC (`data/puzzle.json`:
`posted_utc`, epoch 1734753900). If the author generated anything
with a common RNG seeded from the clock or the calendar near that
moment — `seed(int(time.time()))`, `srand(time(NULL))`,
`new Random(System.currentTimeMillis())`, `random.seed("2024-12-21")`,
`seed(20241221)` — the seed space is small enough to exhaust for a
bounded window. Two distinct things could have been generated:

- **Lane S (stream):** the 525 grid digits (reading order). Each
  trial scores the exact prefix match of the generated digit stream
  against the real digits. A full 525 match identifies generator +
  seed; it does not by itself give the key.
- **Lane K (key):** 32 bytes of key material directly (the weak-RNG
  wallet class). Scalars go to the oracle under the pre-registered
  cap of 20,000 EC checks. An oracle hit would not explain the grid.

Seat 079 already killed date/time *strings* as brainwallet inputs
and date/ID numbers as raw scalars; it did not seed any RNG. Seats
231–233 fingerprint RNG families and 237 scans small integer seeds;
this seat is only the date/time-anchored seed window, so overlap is
limited to the RNG implementations themselves.

Prior, stated plainly: the digit fingerprint (agent-045/076: no
equal digits at lags 1–3, +1 step suppressed 6 vs 28) already makes
a *plain* iid digit stream implausible, so lane S `none` is a
baseline closure, and `lag3` (redraw while the digit equals any of
the previous 3 accepted) is the fingerprint-compatible variant.
Neither explains the +1 suppression; a null here does not revive
plain-RNG generation, and a `lag3` prefix signal would still leave
the +1 asymmetry to explain. Lane K needs no grid mechanism at all.

## Pre-registered seed sets (per source; counts asserted in code)

Real source = 2024 window; control = identical calendar/clock
window in 2023 (2023-12-20/21), same pipeline, counts separate.

| Set | Definition | Seeds | Lanes |
|---|---|---:|---|
| `minute` | epoch seconds, Dec 20 00:00 UTC → Dec 21 04:05 UTC, step 60 | 1,686 | S+K |
| `second` | epoch seconds, Dec 21 03:05:00 → 04:05:00 UTC, step 1 | 3,601 | S only |
| `calendar` | Dec 1–31 × {`YYYYMMDD`, `DDMMYYYY`, `MMDDYYYY`, `YYMMDD`, epoch midnight, epoch noon} = 186; hourly `YYYYMMDDHHMM`/`YYYYMMDDHHMMSS` Dec 20 00:00 → Dec 21 04:00 = 58; 12 post-time forms (`405`, `40500`, `YYYYMMDDHHMM[SS]` at 04:05, `DDMMYYYYHHMM`, `MMDDYYYYHHMM`, epoch s/ms/µs at post, year, `1221`, `2112`) | 256 | S+K |
| `string` | Dec 14–21 × 7 formats (ISO date, `YYYYMMDD`, `DD/MM/YYYY`, `MM/DD/YYYY`, `D December YYYY`, ISO datetime `T04:05:00Z`, space datetime); Python `random.seed(str)` only | 56 | S+K |
| `java_ms` | `minute` instants as epoch milliseconds; `java48` only (`currentTimeMillis` seed) | 1,686 | S+K |

Known duplicates across sets (e.g. post epoch in both `minute` and
`calendar`) are offered anyway: stream trials count them, harness
dedupe counts them in lane K. Second-resolution seeds are
stream-only — putting 3,601 s × byte modes into lane K would break
the cap, and minute resolution already covers the plausible
`time.time()`-at-generation story at coarser grain. That is a
stated bound, not a hidden gap.

## RNGs, digit modes, rules (fixed in code)

Stdlib or from-spec reimplementations, each pinned by a
known-answer self-test that turns CI red rather than letting a
wrong reimplementation fake a closure (MT19937 seed 5489, Java
seed 0, glibc `srand(1)`, MSVC seed 1, xorshift32 seed 1,
splitmix64 seed 0, minstd seed 1, PCG32 demo stream,
`random.Random(0)`):

`py_mt` (Python `random.Random`), `mt_genrand` (MT19937
`init_genrand`, the PHP `mt_srand` class), `java48`
(`java.util.Random`), `glibc` (`srand`/`rand` TYPE_3), `msvc`,
`ansi_lcg` (ISO C example LCG), `minstd48271`, `xorshift32`,
`splitmix64`, `pcg32` (`initstate=seed`, `initseq=54`).

Digit modes, 2 per RNG: `py_mt` {`randrange10`, `float10` =
`int(random()*10)`}; `java48` {`nextint10` = `nextInt(10)` with
Java's signed-overflow rejection, `double10` =
`int(nextDouble()*10)`}; word RNGs {`mod10` = `word % 10`,
`scale10` = `word*10 // word_range`}. Rules: `none`, `lag3`.
Lag1-only is deliberately not run: it predicts ~52 equal pairs at
each of lags 2 and 3, already contradicted. 32-bit RNGs take
`seed & 0xFFFFFFFF`; `py_mt`/`java48`/`splitmix64`/`pcg32` take the
full integer; `minstd48271` takes `seed mod 2147483647` (0→1);
`xorshift32` seed 0 remaps to `0x9E3779B9`.

## Counts (arithmetic, asserted in code before the grind)

- Lane S per source: base seeds (1,686+3,601+256 = 5,543) × 10 RNGs
  × 2 modes × 2 rules = 221,720, plus `string` 56×4 = 224, plus
  `java_ms` 1,686×4 = 6,744 → **228,688**; both sources
  **457,376 trials**. Early exit on first prefix mismatch (lag3
  redraws are neither match nor mismatch), 10,000-draw truncation
  cap per trial, counted if ever hit. Per family the script prints
  `trials/ge6/ge8/ge10/full/max_prefix/best_trial/truncated`;
  `best_trial` is the seed ordinal within the family in the order
  `minute, second, calendar`, then `string` (py_mt) or `java_ms`
  (java48), so any signal reproduces privately from counters alone.
- Lane K offers: real (1,686+256) × 5 byte modes
  {`py_bits` = `getrandbits(256)`, `py_bytes` = `randbytes(32)`
  big-endian, `mt_be` = 8 MT words big-endian, `java_bytes` =
  `nextBytes(32)` big-endian, `splitmix_be` = 4 words big-endian}
  = 9,710, plus `string` 56×2 = 112, plus `java_ms` 1,686 →
  **11,508**. Control (1,686+256) × 3 modes
  {`py_bits`, `mt_be`, `java_bytes`} = 5,826, plus `string` 56,
  plus `java_ms` 1,686 → **7,568**. Grand total **19,076 offers ≤
  cap 20,000**; dedupe/invalid only reduce EC checks. Raw scalars
  are offered unreduced (out-of-range counts as `invalid`).

## Reading the result (thresholds fixed before any run)

Expected noise in lane S, both sources combined (228,688 trials
per rule): prefix ≥6 ≈ 0.23 (`none`, p=10⁻⁶) + 0.67 (`lag3`,
p=10⁻³·7⁻³) ≈ 0.9; ≥8 ≈ 0.002 + 0.014 ≈ 0.016; ≥10 ≈ 3×10⁻⁴.
So a handful of `ge6` is noise, any `ge8` in the real source with
none in control is noteworthy, `ge10` is a strong lead, and
`full=525` is decisive for that generator+seed (exit 3, bare
`STREAM_FULL_MATCH` token). Lane K expected hits ≈ 19,076/2²⁵⁶ ≈
0; a hit/relation hit is harness exit 2 with the bare token, and
nothing secret reaches the public log either way.

A clean null closes exactly this: no listed RNG, digit mode, or
rule, seeded from the stated 2024-12-20/21 window (minute/second/
calendar/string/ms forms above), produced the digit stream prefix
beyond noise, and no listed byte mode from the minute/calendar/
string/ms seeds is the key. It does **not** exclude: generation
before the window (the wallet was funded 2021-01-05 and spent
2024-11-28, so the key may long predate the post — this seat is
post-anchored by assignment); RNG outputs consumed by letters or
other draws before the digits (non-zero stream offset); rejection
rules beyond lag3 or shuffle-bag digit generation (seat 238
territory); exact PHP `mt_rand(min,max)` range scaling, JS
`Math.random` (unseedable) / seedrandom, .NET `System.Random`,
Go `math/rand`, spreadsheet `RAND` (unseeded); float
`time.time()` seeds; second-resolution lane-K seeds; or any seed
form outside the table. Widening needs a mechanism predicting a
specific form, not a bigger net.

## Safety

Counts/hits only. No candidate string, seed, scalar, or WIF is
printed in either lane; a hit reproduces privately from the
deterministic order plus printed counters and is reported to the
owner in chat only, per repo law. Nothing was run locally.
