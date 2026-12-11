# Agent 050 — WIF prefix K/L + checksum constraint analysis

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pure arithmetic; no
candidate generated or tested.

## Hypothesis

If the (repaired) token `9vwo4` really occurs in the 52-char compressed
WIF at a known position, that substring constraint is a constraint on
the Base58Check integer, hence on the scalar `k` as a union of
intervals — and BSGS (Shanks hint) over that union might be the
intended attack. Question: how large is the union, how is it shaped,
and what does union-BSGS actually cost as a function of position?

## Method

Exact integer arithmetic on the WIF encoding (structure as in
`tools/verify.py`: mainnet `0x80`, optional trailing `0x01`, 4-byte
double-SHA256 checksum), cross-checked against batches 01–04
(`9vwo4` repair, mask positions, 48.7/13.4-bit token maths from
batch 02). No search, no keys.

## Evidence

### 1. Compressed WIF structure, exactly

Payload = `0x80 ‖ k (32 B) ‖ 0x01`, plus 4-byte checksum
`chk = SHA256(SHA256(payload))[0:4]`. As one big integer (38 bytes):

```
X = 0x80·2^296 + k·2^40 + 2^32 + chk,    1 ≤ k < n,  0 ≤ chk < 2^32
```

`58^51 = 2^298.76 ≤ X < 58^52 = 2^304.62`, so the encoding is always
exactly 52 Base58 chars. (Uncompressed WIF would be 51 chars starting
`5`; the P2WPKH address implies the compressed form, so K/L below.
The scalar is the same either way — only the string geometry moves.)

Consequences of the fixed `0x80…01` frame:

- **Char 0 is only `K` or `L`** (Base58 indices 18, 19). The split is
  not 50/50: `K` ⟺ `X < 19·58^51` ⟺
  `k < (19·58^51 − 0x80·2^296 − 2^32)/2^40 ≈ 0x70cf…·2^… ≈ 0.4407·n`
  (threshold ≈ 2^254.82). So **K = 44.07% of scalars, L = 55.93%**;
  learning the first char is worth only ~0.99 bit.
- **Chars 0–1 take only 9 values**: `Kw Kx Ky Kz L1 L2 L3 L4 L5`.
  Interior ones each cover 11.66% of scalars; edge ones `Kw` (9.10%)
  and `L5` (9.31%) are truncated by `k ≥ 1` / `k < n`.
- A known prefix of length `m` = **one contiguous scalar interval**
  of width ≈ `58^(52−m)/2^40`: m=2 → 2^252.9, m=3 → 2^247.0
  (499 attainable 3-prefixes, `KwD`…`L5o`), m=5 → 2^235.3,
  m=6 → 2^229.5. Leading chars are a direct readout of the top bits
  of `k`, ~5.858 bits per char, with edge truncation only.
- No other char is fixed: chars 2–44 are essentially free functions
  of `k` (see §2), chars 45–51 are checksum territory.

### 2. Checksum influence by position

`chk` perturbs `X` by `< 2^32`, i.e. `< 2^-8` of one scalar step
(`2^40`). Against the place value `58^(51−p)` of char `p`:

| p | place | 2^32/place | effect of chk |
|---|---|---|---|
| ≤43 | ≥58^8 = 2^46.9 | ≤3.4e-5 | none except freak carry |
| 44 | 58^7 = 2^41.0 | 0.00195 | flips digit only within 0.2% of a boundary |
| 45 | 58^6 = 2^35.1 | 0.113 | mixed: low scalar bits + chk |
| 46 | 58^5 = 2^29.3 | 6.54 | chk dominates |
| 47–51 | ≤58^4 | ≥380 | chk, for practical purposes |

So the checksum owns the **last ~5.5 chars** (`log58(2^32) = 5.46`),
contaminates char 45, and is a ≤0.2% boundary fuzz at char 44 and
below. Chars 0–44 are determined by `k` (plus the fixed frame);
chars 46–51 are a pseudorandom function of the whole payload and
carry no usable interval structure in `k`. This confirms batch 02:
a right-flush token (p=47) sits in the worst possible zone.

### 3. Token-at-position → scalar interval union

Fixing a 5-char substring at position `p` (value `v`) means
`X mod 58^(52−p) ∈ [v·58^(47−p), (v+1)·58^(47−p))`. In scalar terms
(ignoring the `<2^-8`-scalar checksum fuzz at interval edges, exact
for `p+5 ≤ 44`):

- **B ≈ 2^296 / 58^(52−p) disjoint intervals**, each of width
  **W = 58^(47−p)/2^40 scalars**, total measure
  `M = B·W ≈ 2^256/58^5 = 2^226.7` (29.29 bits removed), independent
  of `p` — but the *shape* (B vs W) depends entirely on `p`.
- `W ≥ 1` requires `p ≤ 40`. For `p ≥ 41` each "interval" contains
  <1 scalar on average: the constraint stops being interval-shaped
  and becomes a sporadic congruence/hash condition (and for
  `p ≥ 45` it is mostly a condition on `chk(k)`, pseudorandom in `k`).
- Two tokens (positions `p1 < p2`, non-overlapping): measure
  `2^256/58^10 = 2^197.4` (58.58 bits removed, cf. batch 02's 48.7
  bits for "twice anywhere" — known positions are worth more);
  interval width is set by the *later* token, `W = 58^(47−p2)/2^40`,
  and `B = M/W`.
- The weaker reading "each token char exactly twice" (13.4 bits,
  batch 02) has **no interval structure at all** — a global counting
  constraint, usable only as a filter inside some other enumeration.

### 4. BSGS over the union: cost is position-sensitive

Shared baby steps of size `m`, giant steps per interval:
cost ≈ `m + B·ceil(W/m)`. Optimising `m`:

- If `B ≤ W`: cost ≈ `2·sqrt(M)` — the textbook BSGS bound.
- If `B > W`: optimum is `m = W`, cost ≈ `B + W ≈ B` — you pay one
  giant step per interval no matter what. Fragmentation destroys
  the square-root speedup.

| scenario | M | W | B | union-BSGS cost |
|---|---|---|---|---|
| 1 token, p=6 (mask left) | 2^226.7 | 2^200.2 | 2^26.5 | ~2^114.4 |
| 1 token, p=11 (mirror layout) | 2^226.7 | 2^170.9 | 2^55.8 | ~2^114.4 |
| 1 token, p=20 | 2^226.7 | 2^118.2 | 2^108.5 | ~2^114.4 |
| 1 token, p=26 | 2^226.7 | 2^83.0 | 2^143.7 | ~2^143.7 |
| 1 token, p=31 | 2^226.7 | 2^53.7 | 2^173.0 | ~2^173.0 |
| 1 token, p=40 | 2^226.7 | 2^1.0 | 2^225.7 | ~2^225.7 |
| 1 token, p≥41 | 2^226.7 | <1 | — | no interval method |
| 2 tokens, p=6,31 (mask spacing 25) | 2^197.4 | 2^53.7 | 2^143.7 | ~2^143.7 |
| 2 tokens, p=11,31 (mirror layout) | 2^197.4 | 2^53.7 | 2^143.7 | ~2^143.7 |
| 2 tokens, p=6,23 | 2^197.4 | 2^100.6 | 2^96.8 | ~2^99.7 |
| 2 tokens, p=6,26 | 2^197.4 | 2^83.0 | 2^114.4 | ~2^114.4 |

Crossover: one token keeps the sqrt bound only for `p ≲ 20`;
two tokens only if the second starts at `p2 ≲ 23`. The mask-derived
layouts (second token at 31) are already deep in the fragmented
regime, where BSGS costs 2^143.7 — *worse* than one early token.

Even the best case is hopeless as a standalone attack: 2^99.7 group
operations (and a baby-step table of ~2^98.7 entries, or kangaroo
variants with similar time) is ~2^70 times beyond any feasible
computation. The token constraint, at any position, leaves
≥197 bits; BSGS needs the *remaining* interval/union down near
2^80 total measure (→2^40 work) to be practical, i.e. roughly
**117+ more bits of structure** beyond two placed tokens — e.g. a
known ~20-char WIF prefix, or a scalar known to lie in a ~2^80
window. Nothing in batches 01–04 supplies that.

## Verdict

Dead as a standalone solve; useful as bookkeeping. K/L and the
9 two-char prefixes are exact scalar-range facts (K = bottom
44.07%); chars 0–44 are scalar-determined, 46–51 checksum-owned,
45 mixed. A placed token *does* translate cleanly to a union of
scalar intervals (for p ≤ 40), and union-BSGS *does* achieve
2·sqrt(measure) — but only when the token(s) sit early enough
(p ≲ 20, resp. p2 ≲ 23); at mask/mirror positions fragmentation
inflates the cost to ~2^143.7, and even the ideal 2^99.7 is
infeasible. The Shanks hint therefore cannot be powered by the
token alone; it needs a much stronger range/structure source
(grid-derived, per batches 01/03) to which the token then applies
as a 29–59-bit filter.

## Next

- If any seat produces a candidate scalar window or WIF prefix,
  re-run this arithmetic on it before proposing BSGS: require
  union measure ≲2^80 and `B ≤ W` (late-position constraints are
  filters, not BSGS fuel).
- Treat any token placement at p ≥ 41 (incl. right-flush mask) as
  a checksum condition, not an interval — only checkable per
  candidate via `tools/verify.py`, never searchable directly.
- Keep `9vwo4`-twice / each-char-twice as pre-registered filters
  for candidate lists from other batches (candidates here: 0).

**Candidates: 0. Hits: 0.**
