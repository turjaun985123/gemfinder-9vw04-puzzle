# Agent 041 — BSGS feasibility vs the published pubkey: what range would have to exist

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The author said Daniel Shanks / baby-step giant-step is "very important
here" (2025-01-13, HINTS.md). BSGS solves a discrete log `P = kG` fast
only when `k` is known to lie in a *bounded interval* (or an equivalent
additively decomposable set). The exposed compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
(README.md, PUZZLE.md) by itself bounds nothing: PUZZLE.md states "No
reduced key range has been published", and batch-04 found the
author-endorsed privatekeys.pw page explicitly disclaims a range
reading. This seat quantifies, for interval widths `2^40..2^128`, what
BSGS would cost, where the practical wall is, and therefore how strong
a bound the (unpublished) clue structure would have to imply for
"very important" BSGS to be the intended path rather than a metaphor,
a red herring, or a non-expert's loose gesture at "search".

## Method

Pure arithmetic, no search, no candidates, no builds/tests. For an
interval `[a, a+N)` with `N = 2^k`, classic BSGS sets
`m = ceil(sqrt(N)) = 2^(k/2)`, tabulates baby steps `jG`
(`j = 0..m-1`), then walks giant steps `P - aG - i·mG` looking for a
table match, recovering `k = a + i·m + j`. Cost model:

- **EC ops:** ~`m` baby additions + ~`m` giant additions = `2m`
  point additions (each a Jacobian add; with batch inversion the
  amortised cost per step is a handful of field multiplications),
  plus one table lookup per giant step. Deterministic, worst case
  `2m`, expected ~`1.5m` for uniform `k` (half the giant walk on
  average); table below uses the `2m` worst case.
- **Memory, two entry designs:** (a) *truncated* 16 B/entry — 8 B
  truncated hash of the x-coordinate + 8 B index. False matches
  expected over the whole run ≈ `m·m / 2^64 = N / 2^64` (1 at
  `N = 2^64`, 65,536 at `N = 2^80`), each cheaply verified against
  the full pubkey, so truncation is safe. (b) *full* 40 B/entry —
  32 B x-coordinate + 8 B index, packed sorted array. A hash table
  instead of a sorted array inflates either design by ~1.5–2×
  (load factor); a Python dict would be ~5–10× worse again and is
  not a serious option past `2^56`.
- **Time column is an ops-only lower bound**, at an *assumed*
  aggregate rate of `10^9` point-additions/sec (order of one high-end
  GPU or a small CPU cluster running optimised secp256k1 code; not a
  benchmark measured here). Divide by 100 for a `10^11`/s farm
  (~100 GPUs), multiply by 100 for `10^7`/s (multicore CPU). Real
  wall-clock is worse: table construction, sorting/sharding, and
  random-access lookups dominate classic BSGS long before EC ops do.

## Evidence

### Exact cost by interval width

| Width `N` | Baby steps `m = sqrt(N)` | EC ops `2m` | RAM @16 B | RAM @40 B | Ops-only time @10^9/s |
|---|---|---|---|---|---|
| 2^40 | 1.05×10^6 | 2.10×10^6 | 16 MiB | 40 MiB | 0.002 s |
| 2^48 | 1.68×10^7 | 3.36×10^7 | 256 MiB | 640 MiB | 0.03 s |
| 2^56 | 2.68×10^8 | 5.37×10^8 | 4 GiB | 10 GiB | 0.5 s |
| 2^64 | 4.29×10^9 | 8.59×10^9 | 64 GiB | 160 GiB | 8.6 s |
| 2^72 | 6.87×10^10 | 1.37×10^11 | 1 TiB | 2.5 TiB | 2.3 min |
| 2^80 | 1.10×10^12 | 2.20×10^12 | 16 TiB | 40 TiB | 37 min |
| 2^88 | 1.76×10^13 | 3.52×10^13 | 256 TiB | 640 TiB | 9.8 h |
| 2^96 | 2.81×10^14 | 5.63×10^14 | 4 PiB | 10 PiB | 6.5 days |
| 2^104 | 4.50×10^15 | 9.01×10^15 | 64 PiB | 160 PiB | 104 days |
| 2^112 | 7.21×10^16 | 1.44×10^17 | 1 EiB | 2.5 EiB | 4.6 yr |
| 2^120 | 1.15×10^18 | 2.31×10^18 | 16 EiB | 40 EiB | 73 yr |
| 2^128 | 1.84×10^19 | 3.69×10^19 | 256 EiB | 640 EiB | 1,169 yr |
| 2^256 (full scalar) | 3.40×10^38 | 6.81×10^38 | 2^132 B | — | ~2×10^22 yr |

Every +8 bits of width multiplies steps, ops, and memory by 16.
Width is all that matters, not location: `[a, a+2^64)` costs the same
for any known `a`, but `a` must be *known* — an unknown offset is
just more width.

### Where the practical wall is

- **Classic BSGS is memory-bound, not ops-bound.** The EC-op counts
  look deceptively small (2^80 width needs only 2.2×10^12 additions)
  because the table is the real cost: 16 TiB of truncated entries at
  2^80, before hash-table overhead, plus sorting or hash-partitioning
  1.1×10^12 entries. On one machine, ~64 GiB RAM caps classic BSGS
  at width ≈2^64 (truncated entries, sorted array, no slack);
  1 TiB RAM reaches ≈2^72. Sharding the table to NVMe by hash prefix
  and streaming giant steps bucket-by-bucket trades RAM for storage
  and I/O passes, pushing classic BSGS to ~2^80 only as a heroic,
  storage-dominated project (tens of TiB written, sorted, re-read).
- **Memory/time trade-off does not rescue a small table.** Capping
  baby steps at `m'` forces `N/m'` giant steps. E.g. width 2^80 with
  a 2^32-entry (64 GiB) table needs 2^48 ≈ 2.8×10^14 lookups —
  128× the balanced op count. Balanced `m = sqrt(N)` is optimal for
  classic BSGS; shrinking memory is paid for quadratically in width.
- **Low-memory variants move the wall, they don't remove it.**
  Pollard's kangaroo (and distinguished-point / van Oorschot–Wiener
  methods) solve the same interval problem in `O(sqrt(N))` expected
  group ops (constant factor ~2, implementation-dependent) with
  negligible memory and near-linear parallel speedup. That makes
  width 2^80 a serious-but-feasible distributed GPU effort
  (~2×10^12 ops), 2^88–2^96 a large farm running days-to-weeks, and
  2^104+ (≥9×10^15 ops) beyond any plausible spend on a 0.0202076 BTC
  prize. Width 2^128 needs 3.7×10^19 ops — over a millennium at
  10^9/s, ~12 years at a sustained 10^11/s farm — and is not a
  puzzle step, it is a cryptanalytic record attempt. Note these are
  *not* classic BSGS; an author who means kangaroo but says Shanks
  is speaking loosely (consistent with batch-04's non-expert-model
  reading of the rainbow hints).
- **No bound = no BSGS.** Against the full 2^256 scalar space BSGS
  needs 2^128 baby steps — exactly the generic ~128-bit security of
  secp256k1. The pubkey's exposure (spends 2021-10-20 and
  2024-11-28, PUZZLE.md) enables interval methods *if* a bound
  exists; it creates no bound itself. Likewise a hash-derived scalar
  (brainwallet `SHA256(passphrase)`, batch-03) has no interval
  structure for BSGS to exploit, whatever the passphrase entropy.

### What bound the author would have to be implying

For "very important" BSGS to be the intended final step, the clues
must secretly pin `k` down to a residual uncertainty of at most:

- **≤2^64 width** for classic BSGS as an intended-by-design step a
  well-equipped solver could actually run (64 GiB truncated table),
  or **≤2^72** if the author imagines a big-RAM / sharded setup;
- **≤2^80, stretch 2^88,** only if "BSGS" loosely means the
  kangaroo family and the author expects a distributed grind
  (matching the 2026-02-13 "Grind" hint, but contradicting
  2025-01-09 "no software, just your Brian").

In concrete clue terms, any *one* of these would do it:

1. **Small/bounded scalar:** `k < 2^64` (top 48 hex digits zero), or
   `k` in a named interval of width ≤2^64–2^72. Nothing published
   says this; the address is a pre-existing wallet funded 2021-01-05,
   which is equally consistent with an ordinary full-entropy key —
   in which case no interval exists and the Shanks hint is
   metaphor/red herring. (Survival since 2021 weakly argues against
   a *tiny* scalar, ≲2^50, which scanners/grinders would likely have
   swept after pubkey exposure; it says little about 2^60–2^80.)
2. **Known prefix, unknown suffix:** e.g. all but the last 16 hex
   digits (64 bits) of the scalar known from the grid — that is
   exactly an interval of width 2^64. Equivalently ~10–11 unknown
   WIF characters (5.86 bits each) *if* they form a contiguous
   low-order block; scattered unknown WIF positions are not an
   interval but can still be meet-in-the-middle'd, since the WIF
   integer is a weighted sum of Base58 digit values (checksum
   coupling aside) — same `sqrt` economics over total unknown
   entropy, so the ≤64–80-bit residual budget is unchanged.
3. **Additive split:** `k = X + Y` with `X, Y` each drawn from a
   known set of ~2^32–2^40 (e.g. two grid-derived numbers) — BSGS
   as meet-in-the-middle, no contiguous interval needed.

Measured against that budget, the known constraints are nowhere
close on their own: the strongest token reading (`9vw04` twice as a
substring) is worth 48.7 bits and the each-character-twice reading
13.4 bits (batch-02), leaving >200 bits of a 256-bit scalar
unconstrained. Reaching a 2^64 residual requires ~192 bits of
constraint from the grid/post; reaching even a heroic 2^88 kangaroo
residual requires ~168 bits. The grid's 525 digits have the raw
capacity (~1,743 bits if uniform) but capacity is not constraint —
no seat in batches 01–04 has extracted anything approaching a
168–192-bit pin, nor any interval, prefix, or additive split. Until
one does, BSGS has no input to run on, at any width.

## Candidates / hits

- Candidates checked: 0 (arithmetic only; no key material generated).
- Hits: 0.

## Verdict

**BSGS is feasible only as the last step over a residual ≤2^64
(classic, RAM-bound) to ≤2^80 (kangaroo-family, grind-bound) — and
no such residual bound is published or yet derived.** Widths
≥2^96 are impractical for this prize by any variant; 2^128 and the
full 2^256 space are out of the question. So the Shanks hint, if
literal, is a strong *structural* claim about the hidden clue
encoding: the grid/post must determine the scalar up to a
≤64–80-bit gap (interval, known prefix, or additive split), i.e.
carry ~176–192 bits of usable constraint. If no such structure
exists — e.g. an ordinary random wallet key, or a hash-derived
scalar — "very important" BSGS is necessarily loose talk, and
searching assumed intervals (e.g. `[0, 2^64)`) would be grinding
without evidence, exactly what batch-04 already ruled out.

## Next

1. Treat any future claimed derivation as BSGS-ready only if it
   pre-registers a concrete interval/prefix/split with residual
   width ≤2^72 (classic) or ≤2^88 (kangaroo, with a stated compute
   budget); wider residuals should be reported as "not BSGS-feasible"
   rather than searched.
2. When evaluating grid extractions (digit generator, skip cipher),
   score them by *bits of scalar constraint delivered* against the
   ~176–192-bit requirement above — that is the bar the Shanks hint
   sets, and it cleanly separates a real pin from pattern-matching.
3. No assumed-interval grind from this seat. A cheap pre-registered
   exclusion of a tiny scalar (e.g. `k < 2^56`, 4 GiB table) is
   technically trivial but evidence-free; coordinator's call, not
   implied by anything the author published.
