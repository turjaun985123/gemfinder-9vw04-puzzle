# Agent 061 — 20 grey digits → 52-char WIF: length arithmetic audit

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was
run in this seat (per brief). WIF-shaped (52-char) strings below are
masked; full strings shown are non-WIF lengths only.

Grey digits (agent 008, re-verified against `data/grid.txt`):
`10219675314392290314` — 20 digits, sum **72**, mean 3.6, two `0`s,
four `1`s, digit `8` absent, 9 distinct values, 19 runs.
Counts by value 0–9: `[2,4,3,3,2,1,1,1,0,3]`.

## Hypothesis

If the grey map ("which characters to take, and in what order",
2026-12-11) yields a WIF *literally* (agent 060 stage `L`), some
principled reading of the 20 digits must produce length 52 without a
parameter chosen *because* 52 is the target. This seat enumerates
every principled length the digits can produce, computes the
take-`d`-chars family concretely, and classifies each route to 52 as
**natural** (falls out of the mechanism), **constructed** (52 by
encoding design, 0 evidence), or **forced** (padding / truncation /
insertion / target-driven arithmetic).

## Method

Read `PUZZLE.md`, `sources/gemfinderofx-2026-12-11.md`,
`experiments/batch-06/README.md`, and agent 060 (stage/gate scheme).
All lengths below are exact arithmetic on the 20 digits; take-`d`
outputs were computed from `data/grid.txt` (O-pair positions in
reading order). No candidate was oracle-checked; scalar→WIF
encodings were computed only to confirm length/prefix class and are
reported masked (construction flags: `checksum_constructed`,
`prefix_forced` per agent 060 §4).

## Evidence

### 1. Lengths that emerge naturally (no target-driven parameter)

| Mechanism | Length | Notes |
|---|---:|---|
| Two-digit parse → 10 picks, 1 char each | 10 | agent 053's tie-free parse |
| One pick per digit (letter, digit, or char) | **20** | the default map output |
| Counts vector (values 0–9) | 10 entries, sum 20 | count-as-take-lengths in value order also sums to 20 |
| Pair per digit (selected pair, or letter+grey-digit, or digit+letter) | **40** | digit+letter double-uses the map digit as data |
| Two-digit parse, pair per chunk | 20 | |
| Mirror doubling of 20 picks (agent 056) | 40 | mirror fixes order, not count |
| Mirror of pair-per-digit | 80 | |
| Skip-`d`-take-1 walk (agent 055) | 20 out, 92 consumed | 72 skipped + 20 taken |
| Skip-`d`-take-pair | 40 out, 112 consumed | |
| Take `d` chars per O-row | **72** | = sum of digits; §3 |
| Take `d` chars, then every other char | **36** | 72/2 — matches the author's 36-char mask length; §3 |
| Take `d+1` chars per O (marker-inclusive) | 92 | 72+20 |
| Take `max(d,1)` (zero rows still take the O) | 74 | 72+2 |
| Take `d−1` clipped at 0 (drop-the-marker form) | 54 | 72−18 nonempty chunks |
| Take `d` pairs per O | 144 | letters-only or digits-only half: 72 |
| Repeat each digit `d` times | 72 | zeros vanish |
| One pick per digit over all 4 colour classes | 80 | 4×20; pair form 160 |
| Grey map applied to the 3 other colours | 60 | |
| Spelling lengths (`one`=3, `zero`=4, …) as take-counts | 76 | no source support; listed to close it |

**52 is absent from this table.** The natural lengths cluster at
10/20/36/40/54/72/80/92/144. The two closest principled neighbours
of 52 are 54 (drop-marker) and 40 (pair-per-digit) — neither is 52,
and no small principled adjustment bridges either gap (see §2).

### 2. Every route to exactly 52, classified

| Route | Arithmetic | Class | Problem |
|---|---|---|---|
| Scalar → Base58Check WIF encode | any scalar → 52 | **constructed** | §4; length/prefix/checksum guaranteed, 0 evidence |
| Hash of any string → scalar → WIF | any input → 52 | **constructed** | same |
| 20 picks + 32 | 20+32=52 | forced | 32 is the scalar size in *bytes*; WIF chars ≠ bytes. Dimensional confusion |
| 40 pair-chars + 12 | 40+12=52 | forced | 12 has no source: checksum is 4 bytes ≈ 5.5 Base58 chars (agent 060: chars 46–51 checksum-owned), prefix ≈1–2 chars. Nothing in WIF structure is 12 chars |
| 36 mask + 16 | 36+16=52 | forced | 16 unsourced (mask middle run is 20, not 16) |
| 40 + 2×token + 2 | 40+10+2=52 | forced | token inserted by construction scores 0 (agent 060 §4) |
| Tile 20 picks to 52 | 20+20+12 | forced | truncation point chosen by target |
| First/last 52 of a 72-char take-`d` output | 72→52 | forced | §3: both start `OO`/`7B`, 14–15 invalid Base58 chars — dead on charset/prefix anyway |
| Sum − count | 72−20=52 | **broken** | the seductive one. Operationally "take `d`, drop 1 per chunk" = sum of `d−1`, but the two `d=0` chunks have nothing to drop: real length is 72−18=**54**, not 52. The identity holds only if negative-length chunks are allowed |
| Mean take 2.6/digit | 52/20=2.6 | forced | no per-digit rule gives mean 2.6; `d−1` clipped gives 2.7 (54), `d` gives 3.6 (72) |
| Alphabet twice | 26×2=52 | coincidence | no mechanism attaches the grey digits to two alphabet passes |

Verdict on lengths: **52 emerges naturally from nothing in the grey
digits.** It is reachable only by encoding (constructed) or by
target-driven surgery (forced). The 72−20=52 identity is arithmetic
coincidence that fails operationally on the two zero digits — the
same zeros that break several batch-06 mechanisms. Conversely,
**36 emerges naturally twice** (72/2 via take-`d`-then-halve, and it
is the author's own mask length), and **20/40** are the map's
native output sizes. If the map output is literal text, the length
evidence points at a 20/36/40-char fragment (stage `F`) or an
intermediate, not a literal WIF.

### 3. Take-`d`-chars variants, computed

Anchor = each O pair in reading order; chunk length = its grey digit
`d` (two chunks empty). All variants: no raw `9VW04`/`9VWO4`
substring; alternation breaks at chunk boundaries in every variant.

| Variant | Len | Invalid Base58 | Output |
|---|---:|---:|---|
| A. Flat forward from O letter | 72 | 21 (18×`O`, 3×`0`) | `OO2OO9B4M1J7KO6B5M0O7B4M6JO5B2MO3BOO4B1O3BO9B3M5J0KO2O2O9B2M4J1KO3BOO4B0` |
| B. Flat forward after O pair | 72 | 4 (all `0`) | `BB1BB4M1J7K0HB5M0J2B4M6J3KB2M7JB1MBB1M7B9MB3M5J0K2HB6B4B2M4J1K7HB2MBB0M3` |
| C. Row-wrap forward from O | 72 | 22 | `OO2OO9B4M1J7KO6B5M0O7B4M6JO5B2MO3BOO4B1O3BO9B3M5J0KO2O2O9B2M4K0HO3MOO4B0` |
| D. Row-truncated forward from O | 68 | 21 | `OO2OO9B4M1J7KO6B5M0O7B4M6JO5B2MO3BOO4B1O3BO9B3M5J0KO2O2O9B2M4O3OO4B0` |
| E. First `d` chars of O-row | 72 | 10 | `TI1GF6G4I0S7TE7F0G3D5E2F9GC8D6EA2CPN4P0Q6NX3Q0N5P8AL4H0K0H3L6X4QM5JOR6O4` |
| F. Last `d` chars of O-row | 72 | 3 | `7F588P1A9C4D2P6A3C15N9P7A41N5P83N97L2X94L73M5J0K2H6K7J53R5O9B2M47O39W8Y6` |
| G. Backward, ending at O digit | 72 | 15 | `1O212Y8Z6R3O9Z2R1O61Z9R2O71R8O56O31R6O40O36Y1Z4R7O9O2O22Y6Z3R5O97O31R6O4` |
| H. Row-wrap backward from O | 72 | 19 | `OO6OO3R6Z8Y2WO1R2Z7O2R9Z1YO8R1ZO6ROO6R2O0RO7R4Z1Y6WO4O6O5R3Z6Y2WO7ROO6R6` |
| I. Flat from O, `d+1` chars | 92 | 24 | `O1OO2BO1O9B4M1J7K0O6B5M0JO7B4M6J3O5B2M7O3B1O1O4B1MO3B9O9B3M5J0K2O2BO2BO9B2M4J1K7OO3B2O1O4B0M` |
| J. Flat from O, `max(d,1)` | 74 | 23 | `OOO2OO9B4M1J7KO6B5M0O7B4M6JO5B2MO3BOO4B1O3BO9B3M5J0KO2O2O9B2M4J1KOO3BOO4B0` |
| K. After pair, `d−1` clipped (drop-marker) | 54 | 4 | `BB4M1J7K0B5M0JB4M6J3B2M7B1B1MB9B3M5J0K2BBB2M4J1K7B2B0M` |
| L. `d` pairs forward from O pair | 144 | 25 | alternating throughout; letters-half (72): `OOBOOBMJKHLXQOBMJKHOBMJKHLOBMJKOBMOOBMJOBMOBMJKHLXQOBOBOBMJKHLXQOBMOOBMJ`; digits-half (72): `121194170365265029774631805270631814173396935026481262492417305632614031` |
| A halved (every other char) | 36 | — | even: `O2OBMJK650746OBM3O413OBMJK229241OBOB`; odd: `OO9417OBMOBMJ52OBOBOB9350OOOBMJK3O40` |
| B halved | 36 | — | even: `B1BMJKH502463BMJ1B179BMJKH642417BMBM`; odd: `BB4170BMJBMJK27BMBMBM3502BBBMJKH2B03` |

Structural notes: variants anchored at the O are dominated by the
`O…B…M…J…K` diagonal (the letter cycle after O), so output is
mostly a shifted copy of the cycle, not selected data — 18 of the
72 chars in A/C/H are the invalid letter `O` itself. Variant B/K
(after the pair) avoid `O` but start `BB` and still carry `0`s.
None is WIF-shaped at any natural length; the forced first-52 of A
(masked, prefix `OO`, 15 invalid) and last-52 (prefix `7B`, 14
invalid) fail agent 060 gates 2–3 immediately.

### 4. Scalar lane: 20 digits as a number

- Decimal value `10219675314392290314`: log2 ≈ 63.15, i.e. a 64-bit
  integer. (Brief's "66 bits" is the *capacity* figure: 20 decimal
  digits carry at most 20·log2(10) ≈ 66.44 bits of entropy, range
  `0 ≤ k < 10^20` needs 67 unsigned bits; the actual value, leading
  digit 1, is smaller.) Reversed digits: 66-bit. Digits read as hex:
  77-bit.
- Base representations of the decimal value: binary 64 chars, octal
  22, hex 16, base-36 13, base-58 11 — none is 52 or 36.
- WIF-encoding any of these scalars (zero-padded to 32 bytes,
  `0x80‖k‖0x01`, double-SHA256 checksum) yields a 52-char WIF by
  construction, prefix `Kw` in all three cases (small scalar, agent
  050's K region), masked e.g. `Kw**********************************************A8tP`.
  Length, prefix, and checksum here are **constructed, worth 0
  bits** (agent 060 §4). This is the *only* principled way 20 digits
  become 52 chars, and it works for literally any input — so it
  cannot confirm the grey map.
- Entropy accounting: 20 decimal digits ≤ 66.44 bits; 20 letter
  picks ≤ 94.0 bits; 20 pair picks ≤ 160.4 bits; 20 picks from 525
  pairs ≤ 180.7 bits. A 52-char WIF encodes a 256-bit scalar. So a
  literal-WIF reading needs the remaining ~75–190 bits to come from
  somewhere other than the grey digits (other colours, grid
  positions, token) — the grey map alone cannot be the whole key
  under any literal reading, only a selector over richer data.
- If instead the scalar were *unknown* in `[0, 10^20)`, BSGS would
  need ~10^10 = 2^33.2 steps — the one place the Shanks hint and a
  20-digit quantity fit each other. But the grey digits are known
  exactly, so under a direct-scalar reading there is nothing to
  search; BSGS only becomes relevant if the 20 digits bound a range
  rather than name a value.

### 5. The 20-picks-plus-frame idea, precisely

A compressed WIF is 38 bytes (`0x80` + 32-byte scalar + `0x01` +
4-byte checksum) Base58-encoded to 52 chars (capacity
52·log2(58) ≈ 304.6 bits vs 304 payload bits). There is no
char-level decomposition "20 data chars + 32 frame chars": the
prefix byte contributes ≈1.4 chars, the checksum ≈5.5 chars, and
every character depends on the whole scalar through the base
conversion. A 20-char fragment claimed as a WIF *prefix* is
completable ~2^190 ways (agent 060 §4 extrapolation) — it constrains
almost nothing and must never be completed arbitrarily. A 40-char
pair-output as prefix leaves ~2^30 completions. Only at ≥45 chars
does a claimed prefix start to be a real filter, and no natural
grey mechanism reaches 45–52.

## Candidates checked

0. No oracle check; no candidate constructed for checking. Scalar
encodings above were length/prefix confirmations only, reported
masked, and are not candidates.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Length arithmetic is decisive against a literal reading: the grey
digits naturally produce 10/20/36/40/54/72/80/92/144-char outputs,
never 52. The tempting 72−20=52 identity is broken by the two zero
digits (operational length 54). 20+32 and 40+12 confuse bytes with
chars / invent an unsourced 12. The sole principled 20→52 route is
scalar (or hash) encoding, where 52 is guaranteed for any input and
therefore evidences nothing. Take-`d` outputs are cycle-diagonal
copies dominated by invalid `O`/`0`, with no token fragment. The
lengths that *do* emerge — 20, 40, and especially 36 (= 72/2, the
author's mask length) — say the grey map, if literal, produces a
fragment or intermediate (stage `F`/`H`), and the rest of the key's
entropy lives elsewhere.

## Next

- Treat any future "52-char grey output" claim as forced until its
  length derivation is shown to avoid padding/truncation/insertion
  and to survive the two zero digits.
- Prioritise mechanisms whose natural length is 36 (mask) or 20/40
  (fragment) and state what supplies the remaining entropy; score
  under agent 060's stage scheme with construction flags.
- If a scalar lane is pursued, pre-register the exact scalar
  derivation (decimal/reversed/hex/BCD/ASCII-hash) before any CI
  oracle spend — the encoding step itself must earn no credit.
