# Agent 042 — BSGS bounds: what structured range could the grid/token imply?

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The Shanks/BSGS hints (PUZZLE.md: Shanks meme 2025-01-06; BSGS "very
important here" 2025-01-13) are operative only if the private scalar
`k` lies in a *known, narrow* set: either a small interval
`[1, W)`, or an interval/arithmetic progression obtained by fixing
most of `k`'s digits from the grid and leaving a narrow unknown
remainder to grind. BSGS against the exposed compressed pubkey then
costs about `sqrt(W)` group operations. This seat asks which ranges
the grid/token could plausibly imply, their bit sizes, and which are
BSGS-feasible at width `<= ~2^50` (baby-step table `<= 2^25` =
33,554,432 points). Rival hypothesis (batch-04 synthesis): BSGS is a
loose/non-expert gesture and no interval exists — nothing in the
post publishes a range (PUZZLE.md: "No reduced key range has been
published"; batch-04: the endorsed privatekeys.pw page is "explicitly
NOT a range", evidence *against* assumed-interval BSGS). So every
interval below is a hypothesis to pre-register, not a disclosed fact.

## Method

Analytic bounds only. Read `README.md`, `PUZZLE.md`, `data/grid.txt`,
and the batch-01..04 `README.md` syntheses. Bit size of a range of
width `W` is `log2(W)`; a `d`-digit decimal string spans
`d * log2(10) = 3.3219d` bits. No candidate was generated, evaluated,
or checked; grid-derived anchors are defined symbolically (e.g.
`P62`) and deliberately not computed here. No BSGS was run, locally
or otherwise. Three forms must not be conflated:

1. **Point**: `k` *equals* a derived number. Width 1; BSGS is
   irrelevant — that is a direct oracle candidate for a CI seat.
2. **Interval**: `k in [a, a+W)`. BSGS-feasible iff `W <= ~2^50`.
3. **Known-digits set**: prefix/suffix/middle digits fixed, rest
   unknown. Prefix = one interval; suffix = arithmetic progression
   `k = a*M + S`, still BSGS-able with generator `M*G` over `a`.

Feasibility scale (width -> baby steps): `2^40 -> 2^20`,
`2^48 -> 2^24` (16.8M), `2^50 -> 2^25` (33.5M, feasible),
`2^53 -> 2^26.5` (~95M, stretch), `2^60 -> 2^30` (1.07B, heavy),
`2^66 -> 2^33`, `2^70 -> 2^35`, `2^83 -> 2^41.5`,
`2^197 -> 2^98.5` (impossible). A *negative* BSGS over a
pre-registered interval, correctly implemented and CI-verified on a
planted test vector, is a proof of exclusion for that interval —
that, not a likely hit, is the value of running the cheap ones.

## Evidence

### Facts that constrain any interval story

- Grid is 21x50 = 1,050 chars, 525 letter/digit pairs; letters are
  one fixed 26-cycle carrying no per-position information; colour is
  a pure function of letter (batch-01). The digit layer (525 digits,
  row-major stream `D` below) is the only payload candidate, and it
  is structured (no equal digits at lags 1-3, steps dominated by
  ±3/±4, `P` pairs restricted to {0,1,6,7,8}).
- Token `9vw04` cannot appear literally in a Base58 WIF (`0`); the
  twice-appearing mask / each-char-twice readings leave >= 197 bits
  unknown (batch-02: substring-twice is a 48.7-bit constraint,
  each-char-twice only 13.4 bits). Token = marker/filter, never a
  range.
- Contradiction carried, not resolved: BSGS/rainbow/"Grind" vs
  "no software, just your Brian" (PUZZLE.md). Batch-03's surviving
  hybrid is exactly this seat's form: "grid-bounded scalar + BSGS".
- Survival prior against small intervals: pubkey exposed by spends
  in 2021-10-20 and 2024-11-28, balance unmoved since; a scalar
  under `2^50` sits in the range generic exposed-pubkey sweeps
  target first. Prior is low; the interval is still cheap to exclude
  definitively, and the author's BSGS emphasis is the only reason to
  spend even that.

### Structured ranges and their bit sizes

| Construction | Width / span | Bits | BSGS <=2^50? |
|---|---|---|---|
| Full digit stream `D` as decimal integer (525 digits) | `10^525` | 1744.0 | No — exceeds 256-bit scalar; `mod n` is a point, not an interval |
| `D` reversed (mirror hint), same length | `10^525` | 1744.0 | No, same |
| First/last/any window of `k` digits *as a bound* `[0,10^k)` | `k=15: 10^15`; `k=16: 10^16` | 49.8; 53.2 | `k<=15` yes; `k=16` stretch. As an exact value it is a point, not BSGS |
| One row's digits (25 digits) as decimal bound | `10^25` | 83.0 | No (baby `2^41.5`) |
| One digit-column's digits (21 digits) | `10^21` | 69.8 | No |
| Digits of one letter, ~20 pairs (e.g. `N` or `O` pairs, 20 each) | `10^20` | 66.4 | No |
| Blue `M`+`G` pair digits (40) | `10^40` | 132.9 | No |
| All special-colour pair digits `G/M/N/O` (80) | `10^80` | 265.8 | No — full-key-sized; a point construction if exact |
| Skip-cipher extraction of `L` digits (batch-03: `L=21` at N=25 over 525; 52 chars at N=20 over 1,050) | `10^21`; 52 chars base36 `36^52` | 69.8; 268.8 | No; only `L<=15` digits would fit, and no hint gives that |
| Pair values: nominal pair alphabet <= 26x10=260, `m` pairs | `260^6` / `260^7` | 48.1 / 56.2 | `m<=6` nominally; but letters are known phase, so real options are 10/pair — 15 pairs = 49.8 bits of digit entropy. Encoding width overstates search width |
| Sum / XOR of all 525 pair values; digit sum (max 4,725); grid dims, dates, sat amounts (2,020,760 sats = 21.0 bits) | <= `525*259` | <= 17.1 | Yes, but all subsumed by the master small interval below — no separate search |
| Token `9vw04` as base36 number / bound `[0,36^5)` | `36^5` | 25.9 | Yes, subsumed below; batch-02 already found token-as-number dead |
| Token twice in WIF / each char twice | >= `2^197` remaining | >= 197 | No; also fixed WIF substrings are not a contiguous scalar interval (Base58 weights + checksum) |
| Status ID as scalar bound | ~`1.87e18` | 60.7 | No, and batch-03: snowflake assigned at posting, cannot be author seed |
| Known decimal prefix, unknown last `u` digits of a 77-digit scalar (`10^77` = 255.8 bits) | `10^u` | `3.32u` | Yes iff `u<=15` (49.8 bits), i.e. >= 62 prefix digits known |
| Known hex prefix, unknown last `u` of 64 hex digits | `16^u` | `4u` | Yes iff `u<=12` (48 bits), i.e. >= 52 prefix digits known |
| Known decimal/hex suffix, unknown high part | same widths, as progression `a*M+S` | as above | Yes under same `u` limits, BSGS with generator `M*G` |
| Digit-generator-constrained scalar (step/lag structure of batch-01) | sparse subset of `[0,10^77)` | not an interval | No — BSGS needs contiguity; step structure gives no contiguous bound, and even an optimistic few-options-per-step branching over 76 steps stays far above `2^50` |

Two classification notes. (1) Natural full-size readings — first 77
digits as decimal scalar, first 64 digits as hex, 32 pairs as bytes,
80 special digits — are *point* candidates for direct-check seats,
not BSGS intervals; this seat neither evaluates nor endorses them.
(2) Anchored intervals `[X, X+2^50)` around an arbitrary derived
`X` (a row value, the pubkey x-coordinate, ...) are mathematically
always available and therefore evidence-free unless a seat supplies
a reason the author would add a small unknown offset to that exact
anchor. None is pre-registered below.

### Pre-registered candidate intervals (finite list, in priority order)

Definitions: `D` = 525 grid digits in row-major order; `Drev` =
`D` reversed (mirror hint). Anchors are symbolic; a CI implementer
computes them from `data/grid.txt` inside the search job. One
baby-step table (`2^25`) serves all width-`2^50` intervals.

- **A1 (master small interval): `k in [1, 2^50)`.** Width 50 bits.
  Justification: the only interval the BSGS hint alone implies
  ("small overlooked thing" + Shanks); subsumes every <=15-digit
  decimal value, token-as-number, pair sums/XORs, dates, amounts —
  none of those needs its own search. Low prior (survival argument
  above); value is definitive exclusion.
- **A2 (stretch, only if A1 is excluded and CI cost is accepted):
  `k in [2^50, 2^53)`.** Width 53 bits, baby steps `2^26.5`.
  Justification: covers 16-digit decimal scalars (`10^16` = 53.2
  bits, approximately). Not part of the <=2^50 commitment.
- **B1/B2 (decimal prefix): `P62` = first 62 digits of `D` (B1) /
  `Drev` (B2); `k in [P62*10^15, (P62+1)*10^15)`.** Width
  `10^15` = 49.8 bits. Justification: canonical "grid gives most
  digits, BSGS grinds the rest" form matching batch-03's hybrid;
  77-digit total is the natural decimal scalar size and the whole
  interval lies below the curve order. Speculative: no hint fixes
  62 known / 15 unknown digits.
- **B3/B4 (hex prefix): `H52` = first 52 digits of `D` (B3) /
  `Drev` (B4) read as hex digits; `k in [H52*16^12, (H52+1)*16^12)`,
  clipped at the curve order.** Width `2^48`. Justification: same
  hybrid form in the natural 64-hex-digit scalar representation;
  grid digits are valid hex digits. Equally speculative split.
- **B5/B6 (decimal suffix, progression): `S62` = first 62 digits
  of `D` (B5) / `Drev` (B6) as the *low* 62 digits;
  `k = a*10^62 + S62`, `a in [0, 10^15)`.** Width 49.8 bits via
  BSGS on generator `10^62 * G`. Justification: placement/mirror
  ambiguity of B1/B2 — same extraction, opposite end. Speculative
  for the same reason.

Explicitly **not** pre-registered: row/column/letter/special-colour
digit bounds (66-266 bits, infeasible as intervals), token-twice
WIF space (>=197 bits), skip extractions longer than 15 digits,
arbitrary anchored intervals, and any post-hoc widening of A/B
widths after a negative result.

## Candidates / hits

- Candidates checked: 0 (no key material generated, evaluated, or
  tested; anchors left symbolic).
- Hits: 0.

## Verdict

**BSGS is feasible only in two narrow forms, and neither is
evidenced as intended.** (1) The master small interval `[1, 2^50)`
— cheap, definitive to exclude, low prior given the pubkey has been
exposed since 2021 with funds unmoved. (2) Known-most-of-the-key
prefix/suffix forms (B1-B6), feasible iff at most 15 decimal / 12
hex digits are unknown — a coherent reading of "grid-bounded scalar
+ BSGS + grind", but the known/unknown split is invented by this
seat, not given by any hint. Every natural whole-structure range —
full digit stream (1744 bits), row (83), column (70), one letter's
digits (66), special-colour digits (133/266), token-twice WIF
(>=197) — is BSGS-infeasible, and the digit-generator structure is
a sparse set, not an interval at all. If the author intended BSGS
as more than a gesture, the missing piece is a disclosed bound or
known-digit split; the grid/token as published do not supply one.

## Next

1. A CI seat (never local) implements BSGS once, verifies coverage
   on a planted interval test vector (not the target), then runs A1;
   report a negative as proof `k >= 2^50`, a hit by stopping and
   reporting to the owner in chat only — never commit key material
   (README law 4).
2. Run B1-B6 only on coordinator approval of the speculative split;
   they share A1's baby-step table, so marginal cost is giant steps
   per interval. A2 only after A1 exclusion, as a separate decision.
3. Do not expand the anchor list post hoc. A new interval needs a
   new pre-registration with a justification stronger than "the
   anchor is derivable" — e.g. a seat establishing that a specific
   extraction (skip cipher, colour map, mirror) yields a specific
   known prefix/suffix, which would replace B1-B6's invented split
   with an evidenced one.
