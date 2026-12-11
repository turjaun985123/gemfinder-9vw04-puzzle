# Agent 177 — Token + middle: combined constraint bits accounting v2

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Analysis only: no grind, no candidate constructed or printed, no
shared-file edit. Context at seat start: 170/200 seats, hits 0.
Sources: `agents/ROSTER2.md` batch 18 (seat 177), batch-14
agents 137 (token loci/designability), 138 (36-char prefix union
width), 140 (mask-middle synthesis), batch-10 agent 099 (gap;
BSGS/kangaroo thresholds). Given constants used as stated:
each-char-twice 13.4 bits, repaired substring-twice 48.7 bits;
all other figures are arithmetic on those and on
`log2(58) = 5.858`.

## 0. Definitions — three kinds of "bits" that must not be summed

1. **Constraint bits** `C = -log2 P(random scalar/WIF satisfies
   the condition)`. Residual measure exponent `R = 256 - C`
   (scalar space taken as 2^256; curve order differs negligibly).
2. **Specification / enumeration bits**: `log2` of the number of
   variants still to try (unknown head, middle, hash, placement).
   This is a search size, not a scalar constraint.
3. **Public specification**: the token `9vw04`, the mask shape,
   and the 20 grey digits (nominal `20·log2(10) = 66.44` bits if
   uniform) are published. They contribute **0 secret bits** and
   0 constraint bits by themselves. The grey digits are a map
   into a public grid, so their nominal 66.44 bits also do not
   cap, and must not be added to, the middle's length in bits:
   the grid pool supplies the characters.

**Missing bits** below are stated against agent 099's programme
thresholds for residual width: `2^90` run ceiling, `2^80`
kangaroo zone, `2^64` classic BSGS zone. Missing
`= max(0, R - threshold)`. These are feasibility thresholds,
not mathematical ones; missing-to-unique is `R` itself.
170 seats of hits 0 do not change any exponent below: excluded
enumerations remove negligible scalar measure; they kill
mechanisms, not bits.

The central v2 rule, from agent 137: **bits live in a locus.
Constraint bits from different loci (preimage vs WIF text vs
fragment) describe different, often mutually exclusive,
hypotheses and cannot be added.** Bits may be added only for a
joint event in one locus, and then only after removing overlap
(§3).

## 1. Every constraint locus, priced separately

Mask frame: `[head 6][9vw04][middle 20][9vw04]`, 36 chars
(agent 140). WIF: 52 chars compressed, Base58 (no `0`).

### 1.1 Preimage frame (hashed passphrase)

- Token twice in frame: true by construction, public,
  **C = 0** on the scalar. A hash preserves no substrings
  (agent 137 §1); frame token-twice implies nothing about the
  WIF, and vice versa.
- Middle known, head unknown: residual search is enumeration
  of heads × hash variants, not an interval. Head-6 size:
  `26^6 = 2^28.20` (letters), `36^6 = 2^31.02`,
  `58^6 = 2^35.15`, `62^6 = 2^35.73`. Multiply by `H` hash/
  separator variants: add `log2(H)` enumeration bits.
- Middle + head both known, hash known: exactly 1 candidate,
  0 missing. This is the only locus where "middle known"
  finishes the puzzle outright.
- Middle unknown (letters) + head unknown (alnum):
  `2^(94.01 + 35.73) = 2^129.73` preimage variants
  (`20·log2(26) = 94.01`; alnum middle `62^20 = 2^119.08`,
  total `2^154.81`). BSGS/kangaroo: **inapplicable** — a hash
  output has no interval. Cost is one hash + oracle check per
  variant; a rainbow table helps only against an enumerated
  variant space with a known hash target, which is not
  published (agents 099, 137).
- Exact-twice avoidance (agent 137 §3.3): if "all 5 appear
  2 times" is read exactly on the frame, head+middle must avoid
  `9,v,w,0,4`. Chance pass `(57/62)^26 ≈ 0.112` (3.15 bits of
  thinning) for alnum head+middle, `(24/26)^20 ≈ 0.201`
  (2.31 bits) for a letter middle avoiding `V,W` under
  case-folding. This thins an enumeration stream; it is not a
  scalar constraint, and hard-gating on it risks false
  rejection if the reading is wrong.
- Reversible-encoding variant (frame encodes, not hashes):
  unknown 26 chars carry at most `62^26 = 2^154.81` (alnum),
  `58^26 = 2^152.31`, `36^26 = 2^134.42`, `26^26 = 2^122.21`.
  None reaches 256, so a bare frame cannot encode an arbitrary
  scalar: **at least 101.19 bits** (alnum best case) must be
  supplied by the grid/extraction rule or another fragment, or
  the scalar is restricted to a `2^154.81`-sized image — which
  is itself the constraint, and decoding a known frame then
  needs no BSGS at all.

### 1.2 WIF substring (repaired token `9vwo4`)

Literal `9vw04` in a WIF: `P = 0`, C infinite, dead — not a
constraint, an impossibility (agents 137, 140). Repaired form:

| Event in 52-char WIF | C (bits) | Residual R | Structure |
|---|---:|---:|---|
| Substring once, anywhere | 23.45 | 232.55 | union over 48 starts |
| Substring twice, fixed starts 6 and 31 | 58.58 | 197.42 | 10 fixed chars |
| Substring twice, anywhere | 48.69 | 207.31 | union over 946 non-overlapping start pairs |
| Each of 5 chars exactly twice | 13.37 | 242.63 | counting set, no intervals |
| Each of 5 chars at least twice | 11.38 | 244.62 | counting set, no intervals |

Check on the anywhere figure: fixed-pair C `10·5.858 = 58.58`,
minus placement entropy `log2(946) = 9.89`, gives 48.69 —
the stated constant. Placement freedom costs exactly those
9.89 bits; anyone quoting 58.58 for "twice somewhere" is
over-counting by that amount.

Neither substring-twice nor each-char-twice is a contiguous
interval, so BSGS/kangaroo do not apply to them directly at
any width; they are filters on enumerated candidates only.
Filtering a preimage lane by either event discards the true
candidate with probability ≈ 1 (agent 137 §3.2).

### 1.3 Known fragment in WIF text (middle known as WIF chars)

A known 20-char middle is worth different bits depending on
placement, because the WIF's leading chars are constrained
(attainability waste `8.615` bits, agent 138 §1):

| Known string, placement | C | R | Interval structure |
|---|---:|---:|---|
| Middle-20 as prefix (attainable) | 108.55 | 147.46 | 1 interval, width `58^32/2^40` |
| Middle-20 at fixed interior offset (e.g. mask pos. 11–30) | 117.16 | 138.84 | ≈`2^55.82` effective intervals of width `2^83.02` |
| Token+middle+token, 30 chars at mask offset 6 (head unknown) | 175.74 | 80.26 | ≈`2^26.53` effective intervals of width `2^53.73` |
| Full mask-36 as prefix (head known, attainable) | 202.27 | 53.73 | 1 interval (agent 138) |

Derivation notes:

- Interior fixed chars: `C ≈ L·log2(58)` for `L` known chars
  away from the leading gate and the checksum tail (last ~6
  chars, where chars are hash-derived and interval structure
  breaks even though measure is similar).
- Prefix: `R = (52-L)·5.858 - 40`; nominal `L·5.858` overstates
  C by the 8.615-bit attainability waste. A specific
  unattainable prefix has `P = 0` (dead), and only 0.255% of
  random Base58 strings are attainable prefixes at all.
- Knowing the head-6 on top of token+middle+token therefore
  buys only `80.26 - 53.73 = 26.53` residual bits, not the
  nominal `6·5.858 = 35.15`: the other 8.62 bits are spent
  satisfying attainability (head must start `Kw/Kx/Ky/Kz/L1–L5`
  etc.). Conversely the head-unknown union's effective interval
  count is `58^6 / 2^8.615 = 2^26.53`, not `58^6`.
- Token-first prefix (`9vwo4` + middle at offset 0, nominal
  R = 118.17) is unattainable by construction — a compressed
  WIF cannot start with `9` — so that row is arithmetic only.
- Specification vs constraint: a letter-only middle has
  generation entropy 94.01 bits, but as a specific WIF
  substring it constrains 117.16 bits (`58^-20`). Both numbers
  are correct; they answer different questions (§0). The same
  applies to the token.
- Eligibility is prior to all of this: middle chars must be
  Base58-clean (no `O`, `I`, `0`) and the token must be the
  repaired form. A grid-letter middle containing `O`/`I`, or
  the literal token, makes the fragment locus dead for that
  middle regardless of bits (agent 138 §3: expected attainable
  round-2 prefix passers ≈ 0.17).

### 1.4 Extraction output, encoding unspecified

A known 20-char middle with no stated encoding (hash?
fragment? scalar digits?) constrains the scalar by **0 usable
bits** until the encoding is specified (agent 099's blocking
unknown). Its bits are exactly the bits of whichever locus in
§1.1–1.3 is eventually claimed — never a fourth, additive
amount.

## 2. Union widths over N candidate middles/fragments

Distinct middles at the same placement give disjoint sets, so
union residual `R_N = R_1 + log2(N)`; shared-baby-step
union-BSGS cost exponent `1 + R_N/2`, baby table `R_N/2`
entries (agent 138 §2, generalised). Capping the table at
`2^m` entries makes giant steps `2^(R_N - m)` instead — the
time–memory trade-off that actually binds.

| Locus (per middle) | R_1 | N=210 | N=1,000 | N=20,000 | BSGS cost (N=1) | Table (N=1) |
|---|---:|---:|---:|---:|---:|---:|
| Mask-36 prefix (head known) | 53.73 | 61.44 | 63.69 | 68.02 | 2^27.86 | 2^26.86 (~3.9 GB) |
| Token+middle+token @ offset 6 | 80.26 | 87.97 | 90.23 | 94.55 | 2^41.13 | 2^40.13 (~38 TB) |
| Middle-20 interior | 138.84 | 146.55 | 148.80 | 153.13 | 2^70.42 | 2^69.42 |
| Middle-20 prefix | 147.46 | 155.17 | 157.42 | 161.74 | 2^74.73 | 2^73.73 |

- Mask-36 prefix union stays under the 2^90 ceiling up to
  `N ≈ 2^36.27`; memory binds first (`N ≲ 5` at a 2^28-entry
  table, `N ≲ 1,240` at 2^32 entries — agent 138). Compute is
  never the wall in this locus; supplying one attainable
  string is.
- Token+middle+token union crosses 2^90 at `N ≈ 855` middles
  (`2^9.74`). At round-2 scale (N ≲ 210 eligible configs,
  agent 138) width is fine; the table is not (below).
- Preimage locus has no union width: N middles × heads × hash
  variants is an enumeration count, `log2(N)` added to
  enumeration bits, checked one by one.
- Claimed vs attainable: N random claimed 36-prefixes contain
  an expected `N·2^-8.615` attainable ones. Union width must
  be computed on the attainable subset; quoting `N·2^53.73`
  for unfiltered claims overstates width by up to 8.62 bits
  and, worse, counts dead strings as live intervals.

## 3. Combined token + middle: what may and may not be added

Valid joint events (one locus, overlap removed):

- **Fragment locus, token flanking middle** is §1.3 row 3:
  C = 175.74, R = 80.26. It is *not* `48.69 + 117.16 = 165.85`
  (that sum prices token-twice-anywhere plus an interior
  middle, a different, weaker event, R = 90.15) and not
  `58.58 + 117.16` double-counted with placement freedom.
  Fixed placement is worth 9.89 bits over anywhere-placement;
  adjacency to the middle is what makes the 30 chars one
  fragment.
- **Substring-twice + each-char-exactly-twice** (WIF locus):
  substring-twice already implies at-least-twice, so the joint
  event adds only avoidance in the other 42 chars,
  `42·log2(58/53) ≈ 5.46` bits: C ≈ 54.15 anywhere
  (R ≈ 201.85), C ≈ 64.04 at fixed mask starts (R ≈ 191.96,
  agent 137). Adding 48.69 + 13.37 = 62.06 for the anywhere
  joint over-counts by ~7.9 bits.
- **Each-char-twice + known middle** (WIF locus): no constant
  joint figure exists. If the middle contains counts `c_i` of
  the five repaired token chars, exact-twice requires the
  remaining 32 chars to supply exactly `2 - c_i` of each; any
  `c_i > 2` makes the joint event impossible (C infinite for
  that middle), and `c_i = 2` turns that char into an
  avoidance condition. The 13.37 bits cannot be added to
  117.16.
- **Token in frame + token in WIF**: probabilistically
  independent under hashing, so joint probability multiplies —
  but as a *design* it demands two independent miracles
  (agent 137 §1), and as a *filter* it rejects the true
  preimage candidate with probability ≈ 1. The bits add on
  paper and subtract in practice: never require both.
- **Across loci** (preimage middle + fragment token, grey
  digits + middle, specification + constraint): addition is
  meaningless. A middle is either hashed, or sits in the WIF,
  or encodes; its bits are counted once, in that locus.

## 4. BSGS / kangaroo cost: middle known vs unknown

Kangaroo figures assume a *single* interval of width `2^R`:
expected `≈2^(1+R/2)` group ops up to variant constants, low
memory. Fragmented unions do not inherit this: standard
kangaroo needs one interval, and a union of `2^26.53`
intervals (token+middle+token) cannot be kangarooed interval
by interval. For unions the honest prices are union-BSGS
(table `2^(R/2)`) or capped-table BSGS (giant steps
`2^(R-m)`).

| Scenario | R | BSGS ops / table | Capped table m=28: giant steps | Kangaroo | Verdict |
|---|---:|---:|---:|---|---|
| Middle unknown, token substring-twice only | 207.31 | n/a (no interval) | n/a | n/a | filter only |
| Middle unknown, each-char-twice only | 242.63 | n/a | n/a | n/a | filter only |
| Middle known, preimage, head unknown (alnum) | — | enumeration 2^35.73 × H | — | n/a | feasible grind of heads |
| Middle known, preimage, head+hash known | — | 1 check | — | n/a | done |
| Middle known as interior WIF fragment | 138.84 | 2^70.42 / 2^69.42 | 2^110.84 | not single-interval | NO-GO |
| Middle known as WIF prefix | 147.46 | 2^74.73 / 2^73.73 | 2^119.46 | 2^74.73, low mem | NO-GO |
| Token+middle+token @ offset 6, head unknown | 80.26 | 2^41.13 / 2^40.13 (~38 TB) | 2^52.26 (m=32: 2^48.26, ~137 GB) | not single-interval | width GO, memory NO-GO |
| Full mask-36 prefix known + attainable | 53.73 | 2^27.86 / 2^26.86 | 2^25.73 | 2^27.86, low mem | GO, conditional on eligibility |

The token+middle+token row is the v2 correction to any
"R = 80.26 ≤ 80-ish, therefore kangaroo" claim: the *measure*
is kangaroo-sized but the *shape* is 2^26.53 intervals, so the
memory-free algorithm does not apply and the applicable one
needs a ~38 TB table at optimal balance, or 2^52.26 giant
steps against a feasible 2^28-entry table. Fragmentation, not
width, is the penalty — 26.53 bits of it, exactly the
effective interval count. The same penalty at middle-20
interior placement is 55.82 bits of fragmentation on top of
an already infeasible width.

## 5. Exact missing bits

`Missing(90/80/64) = max(0, R-90) / max(0, R-80) / max(0, R-64)`.

| Constraint state | R | Missing to 2^90 | to 2^80 | to 2^64 |
|---|---:|---:|---:|---:|
| Nothing (token/mask/grey public) | 256.00 | 166.00 | 176.00 | 192.00 |
| Each-char exactly twice | 242.63 | 152.63 | 162.63 | 178.63 |
| Repaired substring twice, anywhere | 207.31 | 117.31 | 127.31 | 143.31 |
| Substring twice at fixed mask starts | 197.42 | 107.42 | 117.42 | 133.42 |
| Middle-20 known, WIF prefix | 147.46 | 57.46 | 67.46 | 83.46 |
| Middle-20 known, interior fragment | 138.84 | 48.84 | 58.84 | 74.84 |
| Token+middle+token @ offset 6 | 80.26 | 0 (9.74 slack) | 0.26 | 16.26 |
| Mask-36 prefix known, attainable | 53.73 | 0 (36.27 slack) | 0 | 0 |

Reading of the table:

- Token alone, in its strongest survivable WIF reading
  (substring-twice), is **117.31 bits short** of even the
  2^90 run ceiling; each-char-twice is 152.63 short. This
  restates agent 099's ≥176-bit requirement from the other
  side: no token reading is within 100 bits of starting BSGS.
- A known middle alone is still **48.84–57.46 bits short** of
  the ceiling. "Grey map gives the middle" does not by itself
  enable BSGS in any locus; it enables the preimage locus
  (head enumeration 2^35.73) or, with both token copies
  flanking it in the WIF, the fragmented-union locus.
- Token+middle+token at mask offset is the first state with
  zero missing bits to 2^90 — conditional on repaired token,
  Base58-clean middle, and solving the fragmentation/memory
  problem in §4. It is 0.26 bits short of the 2^80 kangaroo
  zone in measure and inapplicable to kangaroo in shape.
- The only clean GO remains one attainable mask-36 prefix
  (head known): 36.27 bits of slack, cost 2^27.86. Its blocker
  is eligibility (agent 138: expected attainable round-2
  passers ≈ 0.17), not bits.
- Preimage locus missing bits are enumeration bits, not
  constraint bits: middle+head+hash known = 0 missing;
  middle known, alnum head unknown = 35.73 + log2(H) variants
  to try; both unknown = 129.73 (letter middle) to 154.81
  (alnum) variants. No threshold table applies.

## Candidates checked

0. No candidate was constructed, scored, or oracle-checked.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Token + middle bits do not form a single sum; they form a
table indexed by locus, and the locus decides everything.
Public token/mask/grey: 0 bits. WIF token readings:
13.37 bits (each-char) to 48.69 bits (substring-twice
anywhere; 58.58 at fixed starts, the 9.89-bit difference
being placement entropy), leaving 117.31–152.63 bits missing
to the 2^90 ceiling and no interval for BSGS to run on.
Known middle-20: 108.55 bits as an attainable prefix
(R = 147.46, single interval) or 117.16 bits interior
(R = 138.84, fragmented) — still 48.84+ bits short alone.
Token+middle+token fixed at mask offset: C = 175.74,
R = 80.26, zero missing to 2^90 but fragmented into
≈2^26.53 intervals, so union-BSGS needs a 2^40.13-entry
(~38 TB) table or 2^52.26 capped-table giant steps, and
kangaroo does not apply despite the kangaroo-sized measure.
Full attainable mask-36 prefix: R = 53.73, BSGS/kangaroo
2^27.86, the only clean GO, blocked by eligibility
(≈0.17 expected round-2 passers, agent 138), not width.
Preimage locus: token contributes 0, middle known + head
unknown is a 2^35.73 enumeration, everything known is one
check, and BSGS is inapplicable at every width. Joint
figures must remove overlap (substring+exact ≈ 54.15 bits
anywhere, not 62.06; each-char + middle has no constant
joint value) and must never add across loci.

## Next

1. Seat 180 synthesis: use §5 as the missing-bits table;
   the exact gap is 117.31 bits (token only) → 48.84 bits
   (middle known) → 0 bits at token+middle+token, with the
   fragmentation/memory caveat attached to the zero.
2. Any future BSGS proposal must state locus, placement,
   attainability, interval count, and table size — a residual
   exponent alone is not a GO (token+middle+token row).
3. Do not quote 58.58 bits for token-twice-anywhere, 117.16
   bits for a prefix middle, or 35.15 bits for knowing the
   head: placement entropy (9.89) and attainability waste
   (8.62) are the two standard over-counts.
