# Agent 047 — Grid digits as BSGS interval endpoints

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The Shanks/BSGS hint (PUZZLE.md: 2025-01-06 meme, 2025-01-13 "very
important here") is operative, and the grid supplies the interval BSGS
needs: some extractable digit sequence is a lower and/or upper endpoint
(first/last row, special-letter M/G/N/O digit sequences, or token
numbers), interpreted in decimal or hex, giving an interval of
BSGS-feasible width that plausibly contains the scalar for pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`.
PUZZLE.md states no reduced key range has been published, and Batch 04
found the author-endorsed privatekeys.pw page is explicitly not a range
(evidence against an assumed interval), so any interval must be derived
from the grid itself.

Feasibility yardstick used here: BSGS on width `W` costs ~`sqrt(W)`
group operations and comparable storage (kangaroo trades storage, same
order of operations). Width `2^60` (~`2^30` steps) is comfortable,
`2^80` (~`2^40` steps) is a generous outer bound for a determined
effort, `>=2^100` (~`2^50` steps) is infeasible. Feasibility of width
alone is not enough: the interval must also plausibly contain the key,
i.e. there must be a reason the author placed the scalar there — a
random 256-bit scalar lands in a width-`2^k` interval with probability
~`2^(k-256)`.

## Method

Read PUZZLE.md, `data/grid.txt` (21x50, 525 letter-digit pairs), and
Batch 01-04 READMEs. Extracted digit sequences in reading order:
first row, last row, first/last digit columns, per-special-letter
sequences (M, G, N, O — the colour-marked letters, 20 occurrences each
per Batch 01), pairwise and joint special-letter concatenations,
reversed (mirror) variants, first/last-k digits of the full 525-digit
stream, and token numbers (`9`, `04`, `904`, base-36 `9vw04` =
16,604,356 per Batch 02). For each: exact value, bit length, value if
the digit string is read as hex, pairwise interval widths, and the
width left if a sequence were instead a known prefix/suffix of a
77-digit decimal or 64-digit hex scalar. No candidates were checked
against the pubkey and no BSGS/grind was run (seat scope).

## Evidence

### Endpoint candidates (exact)

| Sequence | Digits | Decimal value | Bits (log2) | Read as hex: bits |
|---|---|---|---|---|
| First row | `9382054196270315874936287` | 9,382,054,196,270,315,874,936,287 | 83 (82.96) | 100 |
| Last row | `6403127406581936257403286` | 6,403,127,406,581,936,257,403,286 | 83 (82.41) | 99 |
| First digit column | `901267582646340015216` | 901,267,582,646,340,015,216 | 70 (69.61) | 84 |
| Last digit column | `735821489797675493896` | 735,821,489,797,675,493,896 | 70 (69.32) | 83 |
| M pairs | `68731067807659145623` | 68,731,067,807,659,145,623 | 66 (65.90) | 79 |
| G pairs | `83243758425942567565` | 83,243,758,425,942,567,565 | 67 (66.17) | 80 |
| N pairs | `89348895941534286895` | 89,348,895,941,534,286,895 | 67 (66.28) | 80 |
| O pairs | `10219675314392290314` | 10,219,675,314,392,290,314 | 64 (63.15) | 77 |
| M+G interleaved | 40 digits | 6,883,723,413,076,578,840,275,695,492,154,657,652,635 | 133 (132.34) | 159 |
| G+N interleaved | 40 digits | 8,893,324,483,879,558,944,215,593,442,258,667,859,655 | 133 (132.71) | 160 |
| M+G+N+O interleaved | 80 digits | 16,880,893,273,213,449,183,608,776,955,758,389,410,424,715,365,995,342,942,212,594,860,567,368,512,964,355 | 264 (263.19) | 317 |
| Token digits `904` | `904` | 904 | 10 (9.82) | 12 |
| Token base-36 | `9vw04` | 16,604,356 | 24 | — |

Reversed (mirror) variants change nothing structurally: first row
reversed `7826394785130726914502839` (83 bits), last row reversed
`6823047526391856047213046` (83 bits), M/G/N/O reversed 65-66 bits.

### Interval widths

- **First row vs last row** as [last, first]: width
  2,978,926,789,688,379,617,533,001, log2 = 81.30 — already past the
  generous `2^80` bound (~`2^40.7` BSGS steps), and a random scalar
  falls in it with probability ~`2^-175`. Read as hex endpoints the
  width grows to ~`2^99`.
- **Special-letter pairs** are the narrowest non-trivial intervals:
  G-N width 6,105,137,515,591,719,330 (log2 62.41, ~`2^31.2` steps),
  G-M 14,512,690,618,283,421,942 (63.65), M-N
  20,617,828,133,875,141,272 (64.16), M-O 58,511,392,493,266,855,309
  (65.67), G-O 73,024,083,111,550,277,251 (65.99), N-O
  79,129,220,627,141,996,581 (66.10). Widths are BSGS-feasible, but
  every such interval lies entirely below `2^67`: it contains the key
  only if the author chose a scalar under ~`9e19`, probability
  ~`2^-189` for a random key, with no textual support. Batch 04's
  survival argument cuts against it too: a sub-`2^67` scalar is in
  range of generic small-interval sweeps, yet funds have sat unmoved
  since 2021/2024. The same applies to `[0, X]` readings of any single
  sequence above (width = the value itself, 64-83 bits, all anchored
  at the bottom of the space for no stated reason).
- **Two-letter concatenations** (40 digits, ~131-133 bits decimal,
  157-160 as hex): as endpoints or as `[0, X]` the width is
  >= `2^130`, ~`2^65` BSGS steps — infeasible. **All four specials**
  (80 digits, 264 bits) exceed the secp256k1 order
  `n = 115792089237316195423570985008687907852837564279074904382605163141518161494337`
  by a factor ~145.8; reduced mod n it is a 256-bit value, i.e. not an
  endpoint of anything narrower than the full space.
- **Token numbers** (`9`, `04`, `904`, 16,604,356) give trivially
  narrow intervals only if the key itself is tiny, or, scaled as a
  prefix of a 77-digit scalar, leave width `10^74` (~246 bits).
  Batch 02 already ruled the token-as-number reading dead (no clean
  relations); nothing here revives it.
- **Prefix/suffix reading** (sequence = known high or low digits of
  the scalar, BSGS over the rest): knowing 20/25/40/50 decimal digits
  of 77 leaves widths `10^57/10^52/10^37/10^27` = 189.3/172.7/122.9/
  89.7 bits (~`2^94.7/2^86.4/2^61.5/2^44.8` steps). Even a full row
  (25 digits) as a known prefix leaves 172.7 bits — infeasible. As
  hex digits of 64, knowing 20/25/40/50 leaves 176/156/96/56 bits;
  only >=50 known hex digits (which no natural extraction supplies:
  the largest special-letter extraction is 20 digits, a row is 25)
  reaches feasibility. First-64-digits-as-hex and first/last-77-digit
  decimal readings are themselves full-size 256-bit values below n —
  i.e. candidate scalars, not interval endpoints (and checking them
  is outside this seat; candidates checked: 0).

No extraction gives an interval that is simultaneously (a) positioned
where a plausible author-chosen key would be, and (b) of feasible
width. The feasible-width intervals all require an implausibly tiny
key; the plausibly-positioned readings (prefix/suffix of a full-size
scalar) all leave >=89.7 bits of width from any natural sequence.

## Candidates

0 checked. Hits: 0.

## Verdict

Dead as stated. Grid digit sequences do not yield a BSGS interval
that is both plausible and feasible: special-letter intervals
(~`2^62`-`2^67` wide, ~`2^31`-`2^33` steps) are computationally
tractable but require a sub-`2^67` scalar with no supporting evidence
and against the survival argument; row endpoints give width
`2^81.3` anchored near zero; concatenations and prefix readings are
>= `2^89.7` wide. If BSGS is truly operative, its interval must come
from structure not yet identified (e.g. a digit-generator model from
Batches 06-08 bounding the scalar, per Batch 03's "grid-bounded
scalar + BSGS" hybrid), not from raw digit strings as endpoints.

## Next

- Do not spend BSGS compute on any interval above without new
  evidence that the scalar is small or prefix-known.
- If a later seat finds the digit generator (Batch 01: structured,
  no equal digits at lags 1-3, P-digit restriction), re-derive the
  interval from the generator's reachable set and re-run this width
  analysis; that is the only route that could make BSGS + grid
  coherent.
- The full-size readings (first/last 77 decimal digits, first 64
  digits as hex) belong to a candidate-scalar seat, not this one.
