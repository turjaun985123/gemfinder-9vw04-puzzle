# Agent 067 — Checksum-first: where can a 20/36/40-char extraction sit in a 52-char WIF?

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pure arithmetic; no
candidate generated, tested, or ground.

## Hypothesis

A grey-map extraction of length 20, 36 (the mask length), or 40 is
not a WIF — but as a *fragment* placed at a known start position
`p` in the 52-char compressed WIF, it is a constraint on the scalar
`k`. Claim of this seat: placement, not length, decides whether that
constraint is searchable. Prefix placement is one interval and
BSGS-cheap but passes a brutal attainability gate; early-middle
placement is a union of intervals with a square-root floor;
late-middle/suffix placement fragments until BSGS gains nothing,
and any placement touching chars 46–51 is partly a checksum
prediction, not interval structure at all.

## Method

Exact integer geometry from agent 050 (`X = 0x80·2^296 + k·2^40 +
2^32 + chk`, chars 0–44 scalar-determined, 45 mixed, 46–51
checksum-owned, char 44 boundary fuzz 0.195%), stage/gate rules
from agent 060, facts from `PUZZLE.md` (compressed WIF, P2WPKH,
pubkey oracle, no published range). `log2(58) = 5.858`. No search.

## Evidence

### 1. None of 20/36/40 can be a valid WIF; all can be fragments — with gates

Literal validity needs 52 chars (51 uncompressed, prefix `5`,
ranked below per agent 060). So every such output is stage `F`
(fragment) at best, and must first be Base58-clean (any repair is
a separate counted variant). Beyond charset, attainability by
placement `p` (fragment occupies chars `p..p+L-1`, end `e = p+L-1`):

- **Prefix (`p=0`):** char 0 must be `K` (44.07% of scalars) or
  `L` (55.93%); chars 0–1 must be one of
  `Kw Kx Ky Kz L1 L2 L3 L4 L5`. Only **0.255%** of all Base58
  strings of any of these lengths are attainable prefixes
  (`2^296/58^52 = 2^-8.615`), vs 0.268% passing the two-char gate —
  so ~95.3% of two-char-gate passers are attainable, the rest die
  on the `Kw`/`L5` edge truncation. Raw grid output (no lowercase,
  alternating) can pass only as `L1`–`L5`; a `K` prefix is
  impossible raw (agent 060).
- **`p=1`:** the fragment's first char is WIF char 1, so it must be
  in `{w,x,y,z,1,2,3,4,5}` and thereby *determines* K vs L.
  Attainable fraction 14.79% of all strings (`2^-2.757`), again
  ~95.3% conditional on that first-char gate.
- **`p≥2`, `e≤44` (pure scalar zone):** every Base58-clean string
  is attainable, many times over. No gate beyond charset.
- **`e≥45`:** attainability is not the problem (expected matching
  scalars are astronomically many, §2) — *searchability* is.
  Chars 46–51 are a pseudorandom function of the whole payload:
  a fragment claiming them is claiming to predict the checksum,
  testable only jointly with the rest of the key, never as
  independent extracted structure. Char 45 is mixed
  (checksum contributes up to 11.3% of one digit step).

### 2. Scalar measure remaining: length sets the average, placement sets the shape

For a fragment in the scalar zone, fixing `L` chars at `p` gives
`B ≈ 2^(296-(52-p)·5.858)` disjoint scalar intervals of width
`W = 2^((52-p-L)·5.858-40)`, total measure
`M = B·W ≈ 2^(256-5.858L)`, independent of `p`:

| L | bits removed | M (avg matching scalars) | unknown chars |
|---|---|---|---|
| 20 | 117.160 | 2^138.840 | 32 |
| 36 | 210.887 | 2^45.113 | 16 |
| 40 | 234.319 | 2^21.681 | 12 |

Shifting right by one char multiplies `B` by 58 and divides `W`
by 58; `M` is unchanged. The exceptions are `p=0,1`, where
`B < 1` on average: most strings match nothing, and an attainable
one matches a single interval *wider* than `M` by exactly the
attainability factor. Conditional (attainable) prefix interval
`W = 2^((52-L)·5.858-40)`:

| placement | L=20 | L=36 | L=40 |
|---|---|---|---|
| prefix `p=0`: `W=M` | 2^147.455 | 2^53.728 | 2^30.296 |
| `p=1`: `W=M` | 2^141.597 | 2^47.870 | 2^24.438 |
| any `p≥2`, `e≤44`: `M` | 2^138.840 | 2^45.113 | 2^21.681 |

For `e≥45` the same `M` holds only as a random-oracle expectation
over matching scalars; the matching set is not an interval union
(§4). Knowing K vs L separately (only possible from `p≤1`
placement or an independent hint) cuts `M` and `B` by 0.4407 or
0.5593 (~1 bit) and leaves `W` unchanged; for `p≥2` both branches
remain, ~44/56 across the intervals.

### 3. Union-BSGS cost by placement

Shared baby steps `m`, giant steps per interval: cost
`≈ m + B·ceil(W/m)`, table size `m`. If `B ≤ W`, cost
`≈ 2·sqrt(M)`; if `B > W`, optimum `m = W` and cost `≈ B`
(fragmentation tax, agent 050). Crossover `B = W` at
`p = 13.32` (L=20), `5.32` (L=36), `3.32` (L=40). Costs are group
operations; anything ≥2^128 gains nothing over generic
kangaroo/BSGS on `[1,n)`.

| placement | L=20 | L=36 | L=40 |
|---|---|---|---|
| prefix `p=0` (if attainable) | 2^74.728 | **2^27.864** | **2^16.148** |
| `p=1` (if attainable) | 2^71.799 | **2^24.935** | **2^13.219** |
| early middle, `B≤W` floor (`p=2..13 / 2..5 / 2..3`) | 2^70.420 | 2^23.556 | 2^11.840 |
| centred (`p=16 / 8 / 6`) | 2^85.113 | 2^38.249 | 2^26.533 † |
| latest scalar-only (`e=44`: `p=25 / 9 / 5`) | 2^137.835 ‡ | 2^44.107 | 2^20.675 |
| suffix (`p=32 / 16 / 12`) | 2^178.840 ‡ | 2^85.113 | 2^61.681 |

† L=40 centred ends at char 45 (mixed); cost is for the truncated
39-char scalar part `p=6..44` (`B=2^26.533`, `W=2^1.006`), char 45
then filters by ~58. Shifting to `p=5` (ends 44) is 58× cheaper.
‡ Above the 2^128 generic cap: no gain at all.

Shape behind the centred/latest rows: L=20 centred `B=2^85.113`,
`W=2^53.728`; L=36 centred `B=2^38.249`, `W=2^6.864` (~117);
latest-scalar always `W=2^1.006` (~2 scalars/interval), so cost
≈ `B` = enumeration of interval starts. Memory is a second wall:
the square-root floor needs a baby table of `sqrt(M)` —
2^69.420 entries at L=20 (impossible), 2^22.556 at L=36 and
2^10.840 at L=40 (fine); prefix tables are 2^73.728 / 2^26.864 /
2^15.148. In the fragmented regime the table is `W`, and capping
it at `m` raises time to `B·W/m`.

### 4. Suffix placement: checksum ownership eats the fragment

A suffix fragment splits as scalar chars (`≤44`) + char 45 +
6 checksum chars (46–51). Only the scalar part has interval
structure; the last 7 chars are a 41.006-bit filter applicable
only to scalars already found:

| suffix | scalar part | truncated M | search cost ≈ B | after 7-char filter |
|---|---|---|---|---|
| L=20, `p=32` | 13 chars (32–44) | 2^179.846 | 2^178.840 ‡ | 2^138.840 |
| L=36, `p=16` | 29 chars (16–44) | 2^86.119 | 2^85.113 | 2^45.113 |
| L=40, `p=12` | 33 chars (12–44) | 2^62.687 | 2^61.681 | 2^21.681 |

So a 40-char suffix *sounds* like 21.7 bits remaining but costs
2^61.681 to search — the checksum chars contribute filter bits,
not search reduction. Same for any `e≥46` placement: truncate to
`e=44`, pay `B(p)`, filter with the rest. A claimed suffix is
therefore the worst placement per char, exactly as agent 050
found for the right-flush token; and a suffix "extraction" that
matches would be evidence about the checksum, which no grid
reading can supply independently of the scalar.

## Candidates checked

0. No extraction was placed, completed, or oracle-checked.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Checksum-first, the placements rank strictly: **prefix > p=1 >
early middle > centred > latest-scalar > suffix**, and length
only rescales within that ranking. A 36-char extraction (the mask
length) is a solve *iff* it is a prefix or near-prefix
(BSGS 2^23.556–2^27.864, feasible) — but then it must first pass
the 0.255% attainability / K-L two-char gate, which is itself the
cheapest test in the whole puzzle: check chars 0–1 before
anything else. Centred 36 costs 2^38.249 (hard, conceivable),
suffix 36 costs 2^85.113 (dead). A 40-char fragment is feasible
at every scalar-zone placement (≤2^26.533) and dead as suffix
(2^61.681). A 20-char fragment is dead everywhere: best case
2^70.420 time with a 2^69.420-entry table, prefix 2^74.728,
suffix no gain over generic 2^128. No placement of any of these
lengths that touches chars 46–51 may be scored as interval
structure; those chars are checksum-owned filter bits.

## Next

- Any seat claiming a 36/40-char output must declare placement
  `p` before scoring (agent 060 stage rules): prefix claims get
  the two-char K/L gate first; suffix claims get no BSGS credit
  beyond their truncated scalar part.
- If a future extraction yields ≥36 chars with a defensible
  prefix/early-middle placement and passes charset + K/L gates,
  union-BSGS at the costs above is the pre-registered attack —
  no completion-guessing, no oracle checks of arbitrary fill-ins.
- 20-char outputs need a second independent constraint (~58+
  more bits, e.g. a second placed fragment early enough that
  `B ≤ W` survives) before BSGS is even discussable.
