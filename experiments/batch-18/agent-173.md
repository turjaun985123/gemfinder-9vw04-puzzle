# Agent 173 — BSGS interval from grey extraction: every route to a contiguous constraint, bits known vs unknown, exact missing bits

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pure arithmetic; no
candidate generated, placed, completed, or oracle-checked, no grind.
Optional stats script `tools/ci/check_173_shanks.py` (arithmetic +
synthetic algebra self-test only; not run locally — CI is the judge).
Sources: `README.md`/`PUZZLE.md`/`HINTS.md`, ROSTER2 batch 18,
agent-130 (scan coverage / 20-char middles), agent-138 (36-prefix
union, expected ≈0.17 gate passers), agent-140 (mask-middle verdict),
agent-099 (extraction function is the blocking unknown), and the
geometry of agents 046/050/067 that 138/140 rest on. Context: grey
digits `10219675314392290314`, extraction unknown, 170/200 seats run,
hits 0.

## 0. Accounting rules (read first — most confusion lives here)

Compressed WIF (agent 050): `X = 0x80·2^296 + k·2^40 + 2^32 + chk`,
`chk < 2^32`, 52 Base58 chars, `log2(58) = 5.858`. Feasible =
search width `S ≤ 2^90` (agent 046 pre-registered rule), so BSGS
cost `≈ 2·sqrt(S) ≤ 2^46`. Three different quantities, never merged:

- **Measure `M`** — expected number of matching scalars.
- **Search width `S`** — interval width, or AP t-range × multiplicity,
  or (fragmented union) the quantity whose square root is the cost.
  `M ≤ 2^90` does **not** imply feasible if the set is fragmented.
- **Missing bits** — `max(0, log2 S − 90)`: optimally-placed extra
  constraint bits needed to reach `S = 2^90`.

**Known vs unknown extraction, once for all routes.** Every number
below is *conditional*: the extraction string/value, its placement,
and its encoding lane are exactly known and the claim is true. If the
extraction is one of `F` pre-registered distinct candidates, the
union search width is `F·S`, effective bits drop by `log2 F`, and
missing bits grow by `log2 F`. If `F` is unbounded — the current
state, per agent 099: pool, per-digit semantics, and encoding all
unspecified — the route gives **0 usable bits**, however large its
conditional number. Nominal bits are not evidence; gate passers are
(§6).

## 1. WIF fragment routes (extract = L chars of the 52-char WIF)

Fixing `L` chars at position `p` (scalar zone, `p+L−1 ≤ 44`):
`B ≈ 2^(296−(52−p)·5.858)` intervals of width
`W = 2^((52−p−L)·5.858−40)`, measure `M = B·W = 2^(256−5.858L)`
independent of `p` (agent 067). Only the shape moves.

### 1a. Prefix (`p=0`, also `p=1`) — the only truly contiguous route

One interval, conditional on attainability (0.255% of Base58 strings;
chars 0–1 ∈ `Kw Kx Ky Kz L1..L5`):

| L | width `S=W` | missing bits | BSGS cost |
|---|---|---|---|
| 20 | 2^147.455 | **57.455** | 2^74.728 |
| 29 | 2^94.734 | **4.734** | 2^48.367 |
| 30 | 2^88.876 | **0** | 2^45.438 |
| 36 | 2^53.728 | 0 (margin 36.272) | 2^27.864 |
| 40 | 2^30.296 | 0 | 2^16.148 |

Threshold: **30 prefix chars** (`29.808` exactly). Note the
attainability tax: width exceeds measure by `2^8.615`, so a 20-char
prefix is 57.455 bits short while its measure is only 48.840 short.
`p=1` is 5.858 bits narrower (first char fixes K/L) but is the same
route with a different gate (14.79% attainable).

### 1b. Middle (`2 ≤ p`, ends ≤ 44) — union, feasible only if `B ≤ W`

Union-BSGS cost `≈ 2·sqrt(M)` if `B ≤ W`, else `≈ B` (fragmentation
tax, agent 050). Crossover `p* = (104 − L − 336/5.858)/2`:
`p* = 13.321` (L=20), `5.321` (L=36), `3.321` (L=40).

| L, placement | B | W | M | cost | missing (measure / cost) |
|---|---|---|---|---|---|
| 20, early `p≤13` | ≤2^69.420 | ≥2^69.420 | 2^138.840 | 2^70.420 | **48.840 / 48.840** |
| 20, centred `p=16` | 2^85.113 | 2^53.728 | 2^138.840 | 2^85.113 | 48.840 / 78.226 |
| 20, latest `p=25` | 2^137.835 | 2^1.006 | 2^138.840 | 2^137.835 | 48.840 / 183.670 |
| 29, early `p≤8` | — | — | 2^86.119 | 2^44.060 | **0 / 0** |
| 36, early `p≤5` | ≤2^22.556 | ≥2^22.556 | 2^45.113 | 2^23.556 | 0 / 0 |
| 36, centred `p=8` | 2^38.249 | 2^6.864 | 2^45.113 | 2^38.249 | 0 / 0 |
| 36, latest `p=9` | 2^44.107 | 2^1.006 | 2^45.113 | 2^44.107 | 0 / 0 |
| 40, `p=2..3` | ≤2^10.840 | ≥2^10.840 | 2^21.681 | 2^11.840 | 0 / 0 |

Threshold by measure: **29 chars** (`28.337` exactly) *provided*
placement is early enough that `B ≤ W`; a late 29-char fragment has
the same measure and an infeasible cost. Placement is worth up to
~135 cost-bits at L=20 — it must be declared before scoring
(agent 067), and an unknown placement is an `F` multiplier over
placements, not a free choice of the best row. Placements ending at
chars 45–50 (e.g. L=36, `p=10..15`) have no clean form: truncating
to char 44 gives cost `≈ B(p)` = 2^49.965…2^79.255 (upper bound via
truncation, not proven optimal); the checksum chars are filter bits,
not interval structure.

### 1c. Suffix (`p = 52−L`) — NOT fragmented: an arithmetic progression. Correction to agents 067/096

Agents 067/096 priced a suffix by truncating to its scalar chars and
paying `B` (36-suffix: 2^85.113, "dead"). That bound is valid but far
from tight. A known suffix fixes `X mod 58^L = r`, and
`58^L = 2^L · 29^L` splits by CRT:

- **Mod `2^L`:** for `L ≤ 40` the `k·2^40` term vanishes, so
  `chk ≡ r − 2^32 (mod 2^L)`. For `L ≥ 32` this *determines the
  checksum exactly* if it lands in `[0, 2^32)` — a range gate of
  probability `2^(32−L)` for a random string. For `L < 32` it leaves
  `2^(32−L)` checksum possibilities.
- **Mod `29^L`:** `k·2^40 ≡ r − 0x80·2^296 − 2^32 − chk (mod 29^L)`,
  and `2^40` is invertible mod `29^L`, so **`k ≡ a (mod 29^L)`**:
  one arithmetic progression, step `2^(4.858L)`, t-range
  `2^(256−4.858L)`, BSGS with generator `29^L·G` on `P − a·G`.

| L | chk multiplicity | search width `S` | missing bits | BSGS cost | chk gate |
|---|---|---|---|---|---|
| 20 | 2^12 | 2^170.840 | **80.840** | 2^86.420 | — |
| 32 | 1 | 2^100.545 | **10.545** | 2^51.272 | 1 |
| 34 | 1 | 2^90.829 | **0.829** | 2^46.414 | 1/4 |
| 35 | 1 | 2^85.971 | **0** | 2^43.985 | 1/8 |
| 36 | 1 | 2^81.113 | 0 (margin 8.887) | **2^41.556** | 1/16 |
| 40 | 1 | 2^61.681 | 0 | **2^31.840** | 1/256 |

Threshold: **35 suffix chars** (`34.171` exactly for `S ≤ 2^90`).
So a *known, gate-passing* 36-char suffix is feasible (2^41.556, not
2^85.113) and a 40-char suffix is cheap — suffix ranks with centred
middle, not last. The price is the gate: charset-clean *and* the
`2^(32−L)` checksum-range gate, and the claim now also predicts the
checksum, which no grid reading supplies independently — a passer is
correspondingly stronger evidence, a non-passer is empty, not an
interval. (Uncompressed 51-char WIF shifts this by a few bits: the
`k·2^32` term leaks `k`'s low bits into the mod-`2^L` leg. Compressed
is primary per the P2WPKH address; not pursued.)

**Both ends** compose: prefix `Lp` + suffix `Ls` = interval ∩ AP,
search width `2^((52−Lp)·5.858−40−4.858·Ls+max(0,32−Ls))`. E.g.
20+20: `S = 2^62.296`, cost 2^32.148, missing 0 — two 20-char ends
suffice where neither end alone comes close (57.455 / 80.840 short).
Even 20 prefix + 16 suffix: `S = 2^85.728`, feasible. No current
extraction claims both ends; recorded because it is the cheapest
shape a future two-fragment claim could take.

## 2. Extract as high / low / middle bits of the scalar

- **High `h` bits known:** one interval, `S = 2^(256−h)`.
  Feasible iff **`h ≥ 166`**.
- **Low `h` bits known:** `k = a + t·2^h`, AP with t-range
  `2^(256−h)`, BSGS generator `2^h·G`. Same threshold `h ≥ 166`,
  same missing bits. Low bits are exactly as good as high bits —
  contiguity in `t` is what BSGS needs, not contiguity in `k`.
- **Middle `m` bits at offset `h`:** `B = 2^(256−h−m)` intervals of
  width `2^h`; cost `2·sqrt(2^(256−m))` only if `h ≥ (256−m)/2`,
  else `≈ B`. Same `m ≥ 166` measure threshold, plus an offset
  condition — the bits analogue of §1b.

What an extract can carry into `h`/`m` is capped by its alphabet
(this cap applies to *encoding* routes, not to fragment coincidence
in §1, where a specific string's conditional width is what it is and
the alphabet instead prices the prior/gate):

| extract | max bits | residual `S` | missing bits |
|---|---|---|---|
| 20 grey digits (decimal) | 66.439 | 2^189.561 | **99.561** |
| 20 letters | 94.009 | 2^161.991 | **71.991** |
| 20 alphanumeric | 103.399 | 2^152.601 | **62.601** |
| 20 Base58 chars | 117.160 | 2^138.840 | **48.840** |
| 20 pairs as value `(26·10)^20` | 160.447 | 2^95.553 | **5.553** |
| 36 Base58 chars | 210.887 | 2^45.113 | 0 |

The 20-pair row is the closest encoding route: a 40-char alternating
extract read as one mixed-radix number is only 5.553 bits short of
166 — but no hint suggests mixed-radix scalar encoding, and as a WIF
*fragment* (§1) the same 40 chars are already feasible at any
declared placement, so the encoding reading is strictly dominated.

## 3. Numeric range from the grey digits themselves

`G = 10219675314392290314 ≈ 2^63.148`. Every reading, with its
invented ingredient named:

| reading | `S` | missing | invented ingredient |
|---|---|---|---|
| `k ≤ G` (or `k < 10^20`, `S=2^66.439`) | 2^63.148 | 0 | that G is a bound — nothing says so; also a 63-bit window at 0 is the one range shape partially swept already (small scalars, agent 099 census) |
| `k ∈ [G, 2G)` / `[0,G]`-width window at known centre | 2^63.148 | 0 | the centre |
| halves as endpoints `[1021967531, 4392290314]` | 2^31.650 | 0 | endpoint reading + scale 1 |
| halves scaled by `10^s` / `2^s` | 2^31.650 | 0 | scale `s`; unknown `s` over ~59 values costs `log2 59 ≈ 5.9` bits of `F`, still feasible *if* the endpoint reading held |
| G = first 20 decimal digits of k | 2^192.672 | **102.672** | decimal-prefix reading (63.328 bits removed) |
| G = last 20 decimal digits (`k ≡ G mod 10^20`) | 2^189.561 | **99.561** | decimal-suffix reading; AP, cost 2^95.781 |
| `k ≡ 0 mod G` / step G | 2^192.852 | **102.852** | modulus reading |
| G = top ~63 bits (`k ∈ [G·2^193, (G+1)·2^193)`) | 2^193.000 | **103.000** | shift 193; = §2 with h≈63 |
| G = offset (`k = G + x`, x free) | 2^256 | 166.000 | — 0 bits, the null reading |

Pattern: G-as-bound/width readings are feasible *because* 63 < 90,
but each needs an unsourced semantic (bound, centre, endpoints,
scale) — that semantic is exactly the unknown extraction function,
so by §0 they currently give 0 usable bits. G-as-digits readings
(prefix/suffix/modulus/high-bits) need no scale invention and are
all ~100 bits short: 20 decimal digits simply do not carry 166 bits
in any positional reading.

## 4. Non-interval routes (for completeness — 0 contiguous bits)

- **Hash preimage / mask-middle** (agent 140's live form): known
  extraction = one exact candidate, unknown = `F` candidates. No
  interval, no BSGS, all-or-nothing. Bits accounting is enumeration
  size, not width.
- **Token twice / each-char-twice:** measure 2^197.420 at known
  positions (58.580 bits, agent 050), fragmented to cost 2^143.7 at
  mask positions; 48.7 / 13.4 bits as unplaced filters. Missing
  ≥107.420 measure-bits even placed optimally. A filter inside
  another route, never a route.
- **Rainbow table:** needs a hash target that does not exist
  (agent 099); contributes no scalar constraint.
- **Extract = scalar itself** (`k = extract value`): width 1 if
  known — but that is a candidate claim, checked by the oracle, not
  BSGS; unknown extraction = `F` point candidates.

## 5. Known vs unknown, per route — the exact missing-bits ledger

Missing bits to `S = 2^90`, extraction **known** (single declared
candidate, gate passed) vs **unknown among F** (add `log2 F`) vs
**unbounded** (current state):

| route (known form) | missing, known | missing, F=210 | unknown/unbounded |
|---|---|---|---|
| 20-char WIF prefix | 57.455 | 65.169 | 0 usable bits |
| 20-char early middle | 48.840 | 56.554 | 0 usable bits |
| 20-char suffix (AP) | 80.840 | 88.554 | 0 usable bits |
| 36-char prefix | 0 | 0 (width 2^61.442, agent 138) | 0 usable bits |
| 36-char middle, any scalar placement | 0 | 0 | 0 usable bits |
| 36-char suffix (AP, gate 1/16) | 0 | 0 | 0 usable bits |
| 40-char fragment, any declared placement | 0 | 0 | 0 usable bits |
| 20+20 both ends | 0 | 0 | 0 usable bits |
| 20 Base58 as high/low bits | 48.840 | 56.554 | 0 usable bits |
| 20 pairs as mixed-radix value | 5.553 | 13.267 | 0 usable bits |
| grey digits positional (~63–66 bits) | ~100–103 | ~108–111 | 0 usable bits |
| grey G as bound/window | 0 | 0 | 0 usable bits (semantic unsourced) |

`F=210` is agent 138's eligible-config bound for 36-prefixes; it is
shown as a scale, not as the `F` of every row. The binding unknown
is never the `log2 F` term (≤ ~8 bits at round-2 scale) — it is
whether any candidate passes its gate at all.

## 6. Gates: where the routes actually die

Compute is nowhere the wall (agent 138); eligibility is.

- **36-prefix:** ≲210 eligible configs, expected attainable passers
  ≈0.17 (agent 138). Likely empty union.
- **36-suffix (new row):** no start gate — any Base58-clean string
  may apply — but charset-clean pair-pattern probability ≈0.0355
  (uniform assumption, as in 138) × checksum gate 1/16 ≈ 0.00222
  per config; over a hypothetical 210 configs ≈0.47 expected
  passers. Same order as prefix: probably zero, one passer with
  clean controls would be decisive, and the suffix census is
  *cheaper to state* than the prefix one (no `L[1-5]` start rule,
  mirror-reversed extracts remain eligible suffixes). Labelled
  estimate, not a census — the exact count is a counts-only CI job
  like 138's §5, over suffix-eligible configs with M/G/N + shuffled
  controls, duplicates removed.
- **20-char anything:** gates are irrelevant; §1/§2 show every
  placement/encoding is ≥48.840 bits short even with a perfect,
  known, gate-passing extract. A 20-char extraction *cannot* power
  BSGS alone — it needs a second independent ≥49-bit constraint
  (another fragment, both-ends shape, or a sourced bound).
- **36/40-char anything declared:** feasible at every placement
  once gate-passing, including suffix (corrected §1c). Length 36 is
  sufficient; length 20 is not; the boundary is 29–30 chars
  (measure/prefix), 35 suffix, 166 bits.

## Candidates checked

0. No extraction was placed, gate-tested, completed, or
oracle-checked; all counts are declared-config bounds and labelled
probability estimates. Script asserts arithmetic identities and a
synthetic suffix-algebra self-test only.

## Hits

0. Puzzle remains NOT SOLVED (170/200, hits 0 at seat start).

## Verdict

**Every route to a contiguous/AP scalar constraint is priced, and
the extraction function (agent 099) remains the whole gap.** If the
grey extraction were known: 20 chars/digits are never enough
(48.840 bits short at best, ~100 bits short as positional digits);
36 chars are enough at *every* declared placement — prefix
2^53.728, middle measure 2^45.113, and, correcting agents 067/096,
suffix as an arithmetic progression `k ≡ a (mod 29^36)` of t-range
2^81.113 and BSGS cost 2^41.556 behind a 1/16 checksum gate, not
the 2^85.113 truncation bound. Thresholds exactly: 30 prefix chars,
29 measure chars (early placement), 35 suffix chars, 166 high/low
bits, or two 20-char ends. With extraction unknown among `F`
candidates every missing-bits figure grows by exactly `log2 F`
(≈7.7 bits at agent 138's ≲210-config scale — never the binding
term); with extraction unbounded, as now, every route gives 0
usable bits. The routes die at gates, not width: expected passers
≈0.17 (36-prefix, agent 138) and ≈0.47 (36-suffix, uniform estimate
here) over round-2-scale config sets.

## Next

1. Coordinator: add the suffix leg to agent 138's counts-only gate
   census — suffix-eligible 36-char configs (incl. mirror forms),
   charset-clean → checksum-range gate → attainable, controls
   identical, dedupe across seats. A real-only passer triggers
   AP-BSGS at 2^41.556 (owner PC, agent 096 P5–P8 rules); zero or
   control parity closes the 36-fragment lane at all placements.
2. Seats 174/177/180: use §1c/§5 numbers — suffix is no longer the
   dead placement, and "missing bits" for any combined-constraint
   claim should be quoted against `S`, not measure alone.
3. No BSGS run is justified before a gate census produces a passer;
   no 20-char-only claim should be priced as BSGS fuel at all.
