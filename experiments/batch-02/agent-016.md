# Agent 016 — Token `9vw04` as a number (hex / base36 / base62 / base58)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

`9vw04` is not (only) a literal WIF substring — which is impossible, since
Base58 excludes `0` — but a *number* in some radix, whose value (or whose
split parts) encodes a parameter of the puzzle: a grid dimension
(21 rows × 50 cols = 1,050 chars, 525 letter/digit pairs, 26-letter cycle),
the 36-char author mask, the prize (2,020,760 sats), or a date. If so, the
value should hit one of those targets exactly, divide it, or reduce to it
modulo a natural quantity — not merely be near it after searching many
radices and many targets.

## Method

Exact integer arithmetic (hand-checkable; small Python evaluation only, no
builds/tests/grinding, no candidate keys generated) for:

- hex validity;
- base36 (`0-9a-z`, case-insensitive);
- base62 under both common orderings (`0-9A-Za-z` and `0-9a-zA-Z`), plus
  the two letters-first orderings for completeness;
- Base58 interpretations of the invalid `0`: drop it, read it as lowercase
  `o` (valid Base58), read it as uppercase `O` (also invalid), and the
  uppercased-token variant;
- splits `9 | vw | 04`, `9v | w04`, `9vw | 04`, and the `9…04` frame;
- `v`/`w` as letter positions (V=22, W=23) and as Roman numerals;
- each resulting value against 1050, 525, 50, 21, 26, 36, 51, 52 and
  2,020,760 (exact equality, divisibility, quotient/remainder), and
  against the known dates (posted 2024-12-21; funded 2021-01-05; spends
  2021-10-20, 2024-11-28).

## Evidence

### Hex: invalid

`9`, `0`, `4` are hex digits; `v` and `w` are not (hex stops at `f`).
`9vw04` is not a hex number, and no standard mapping rescues it — `v`/`w`
would have to be substituted, which is a different hypothesis. (For the
record, the ASCII bytes are `39 76 77 30 34`, sum 394; nothing in the
puzzle targets 394.)

### Base36: 16,604,356

Digit values `[9, 31, 32, 0, 4]`:

```
9·36⁴ + 31·36³ + 32·36² + 0·36 + 4
= 15,116,544 + 1,446,336 + 41,472 + 0 + 4
= 16,604,356   (= 0xFD5CC4, ≈2^23.99, = 2²·29·143141)
```

Case does not matter: `9VW04` is the same base36 number, which fits the
grid having no lowercase — base36 is the one radix here where the token's
case is irrelevant. Relations: mod 1050 = 706, mod 525 = 181, mod 26 = 2,
mod 36 = 4 (trivially the last digit), mod 50 = 6, mod 21 = 13;
16,604,356 / 2,020,760 ≈ 8.217. No exact hit, no divisibility.

One structural coincidence worth recording, not over-claiming: the radix
36 equals the author mask length 36, and the mask
`******9vw04********************9vw04` contains exactly 26 stars
(= alphabet / grid-cycle length) and 10 token characters (2×5). That is
equally explained by "36 = 26 + 10" arithmetic the author may never have
intended; it does not by itself make the token a base36 number.

### Base62: ordering-dependent, no hit either way

| Ordering | Digit values | Value |
|---|---|---|
| `0-9A-Za-z` | `[9, 57, 58, 0, 4]` | 146,794,676 (`0x8BFE8B4`) |
| `0-9a-zA-Z` | `[9, 31, 32, 0, 4]` | 140,498,204 (`0x85FD51C`) |
| `A-Za-z0-9` | `[61, 47, 48, 52, 56]` | 912,745,704 |
| `a-zA-Z0-9` | `[61, 21, 22, 52, 56]` | 906,449,232 |

Note the `0-9a-zA-Z` digit values coincide with base36's, because digits
then lowercase come first in both. Remainders: 146,794,676 mod 1050 = 476,
mod 525 = 476, mod 26 = 2, mod 36 = 32; 140,498,204 mod 1050 = 854,
mod 525 = 329, mod 26 = 2, mod 36 = 32. Neither is a multiple of, or
equal to, any grid/mask/prize quantity; ratios to the prize are ≈72.64
and ≈69.53. Base62 also makes the token's lowercase load-bearing, which
sits awkwardly with the all-uppercase grid and the author's BINGO reply
to exactly that question.

### Base58 interpretations of `0`

Base58 digit values: `9`→8, `v`→53, `w`→54, `0`→invalid, `4`→3.

| Reading | String | Value |
|---|---|---|
| drop the `0` | `9vw4` | 1,742,323 (`0x1A95F3`) |
| `0`→`o` (lowercase, valid) | `9vwo4` | 101,057,231 (`0x60602CF`) |
| `0`→`O` (uppercase) | `9vwO4` | invalid — `O` is also excluded |
| uppercased + `o` | `9VWo4` | 96,095,331 |

`9vw4` = 1,742,323 is the only value in the prize's neighbourhood, but it
is 278,437 sats short of 2,020,760 (≈86.2% of it) — not equal, not a
divisor, mod 1050 = mod 525 = 373. `9vwo4` / 2,020,760 ≈ 50.0095, i.e.
near 50× the prize (50 = grid columns), off by 19,231; with this many
radix/target pairs searched, a 0.02% near-miss is expected by chance and
proves nothing. Both readings also fight the author: he explicitly said
"it is a 0 (zero) not a 'o'", and dropping a character contradicts
"appears as is" — though he immediately qualified both with "not taking
things at face value", so neither is fully excluded.

### Splits

| Split | Values | Notes |
|---|---|---|
| `9 \| vw \| 04` | 9; `vw` base36 = 31·36+32 = 1,148; 4 | 1,148 mod 1050 = mod 525 = 98, mod 26 = 4 |
| `9v \| w04` | `9v` base36 = 355; `w04` base36 = 41,476 | 41,476 = 39·1050 + 526, so mod 525 = 1 (post-hoc; see verdict) |
| `9vw \| 04` | `9vw` base36 = 12,812; 4 | no target relation |
| reversed `40wv9` | base36 = 6,761,061 | mirror hint exists, but no target relation |

`vw` as letters: V=22, W=23 — consecutive, sum 45, product 506,
difference 1. Positional readings: zero-based base26 (21, 22) = 568;
one-based (22, 23) as base26 digits = 595. None equals 525/1050/26/36;
506 is 19 short of 525. In the grid's letter cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, V and W sit at positions 2 and 3 (0-based),
adjacent right after the starting T,U — so `VW` is a natural adjacent pair
in the grid's own ordering, independent of any numeric reading. Batch 01
also found W2 ×7 among the most frequent pairs, but that is a digit-layer
fact, not a token-value fact.

Roman: V = 5; W is not a Roman numeral (letterform is a double V/U, but
it has no standard value). 9 = IX and 4 = IV in Roman, which the token
does not contain. Roman reading is dead.

### The `9…04` frame

Outer digits 9 and 4: product 36 (= mask length and base36 radix),
sum 13, difference 5 (= token length, = number of grid colours).
Inner `vw0` base36 = 41,328. Frame values `9·b³ + 4` for b = 10/26/36/58/62
are 9,004 / 158,188 / 419,908 / 1,756,012 / 2,144,956 — the base62 one is
124,196 over the prize, the base58 one 264,748 under; neither hits.
Letter-position sum of the whole token, 9+22+23+0+4 = 58, equals the
Base58 radix — again a small-number coincidence of the kind this search
generates freely (9·4=36, 9−4=5, sum=58 cannot all be signals).

### Dates

No split or value contains 12, 21, 24, 2024, 1221 or 20241221 as a
decimal substring. `9` and `04` could be September/April or day 9/day 4,
but the post is 2024-12-21 and no known date (2021-01-05, 2021-10-20,
2024-11-28) uses 9 or 04. Date encoding: no support.

### Pattern check against the grid

The grid alternates letter/digit; the token is digit-letter-letter-digit-
digit, which breaks that alternation in both directions. As a grid
fragment it does not fit; as a number it does not need to.

## Candidates

None generated or checked (0). Every value above is ~17–28 bits — far too
small to be key material itself, and none identifies a parameter (skip
interval, offset, count) by exact match, so there is nothing principled
to feed the oracle from this seat.

## Verdict

**Dead as an exact encoding; weak coincidences only.** Hex and Roman are
impossible. Base36 (16,604,356), both base62 orderings (146,794,676 /
140,498,204) and both survivable Base58 readings (1,742,323 /
101,057,231) hit no grid dimension (1050/525/50/21/26), mask length (36),
WIF length (51/52), prize (2,020,760) or date exactly or by divisibility.
The near-misses (`9vwo4` ≈ 50× prize, `w04` ≡ 1 mod 525, 9·4 = 36,
position-sum 58, mask = 26 stars + 10 token chars) are mutually
inconsistent and of the size expected when ~10 values are tested against
~10 targets. If the token carries a number at all, base36 remains the
least-bad candidate (case-insensitive, radix = mask length), but this
seat found no evidence that its value *does* anything.

## Next

- Do not grind around these values; no reduced range is implied.
- If a later seat finds an independent reason to need a numeric parameter
  from the token (e.g. a skip interval N for the skip cipher, where
  N ∈ {4, 9, 13, 22, 23, 36, 45} from the splits above are the only
  token-derived candidates), test that parameter on its own evidence —
  the token-as-number reading alone does not select one.
- The mask arithmetic (36 = 26 stars + 2×5 token) is better pursued by
  the mask-structure seats than by radix numerology.
