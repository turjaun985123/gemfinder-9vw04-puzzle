# Agent 019 — Token + address substring relations

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

Targets: address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
(42 chars), compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
(66 hex chars), token `9vw04`, grid `data/grid.txt` (21x50 = 1,050).
All indices below are **0-based** unless stated otherwise.

## Hypothesis

`9vw04` is not a literal WIF fragment but a bech32-flavoured fragment
(or pointer to the bech32 address encoding): its lowercase `v`,`w` and
its `0` are exactly the characters that break the grid (uppercase only)
and a standard WIF (Base58 has no `0`), yet all five characters are
legal bech32 data characters. Testable form: the token, or a long
substring of it, occurs in the prize address / pubkey / grid.

## Method

Exact string analysis only (no candidates generated, no keys, no
grind): per-character positions and counts in address, pubkey, and
flattened grid; longest common substring (forward and reversed,
case-sensitive and case-insensitive) between token and each target;
subsequence tests; charset membership and symbol values in bech32
data charset `qpzry9x8gf2tvdw0s3jn54khce6mua7l`, Base58
`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`, and hex;
grid pair-layer (`V?W?` adjacencies) inspection.

## Evidence

### 1. Charset: bech32 5/5, WIF 4/5, hex 3/5

| Char | Bech32 data value | Base58 index | Hex? | In address? | In grid (upper)? |
|---|---|---|---|---|---|
| `9` | 5 | 8 | yes | yes, x1 | yes, x43 |
| `v` | 12 | 53 | no | yes, x2 | `V` x21 |
| `w` | 14 | 54 | no | yes, x1 | `W` x21 |
| `0` | 15 | **absent** | yes | **no, x0** | yes, x52 |
| `4` | 21 | 3 | yes | yes, x1 | yes, x54 |

- All five token chars are in the bech32 data charset; the token
  avoids every character bech32 data excludes (`1`, `b`, `i`, `o` —
  the address's `b`, `c`, `1` are HRP/separator, not data). Its
  all-lowercase form also matches canonical bech32 casing, unlike the
  uppercase grid and mixed-case WIF.
- As a literal WIF fragment it is impossible: Base58 excludes `0`
  (and `O`, `I`, `l`). `9`, `v`, `w`, `4` are Base58-legal, `0` is not.
  This restates the known contradiction with the author's "appears as
  is in the WIF" (2026-11-16) plus "not taking things at face value".
- Caveat on strength: charset membership alone is weak evidence. A
  uniformly random 5-char lowercase-alphanumeric string is all-bech32
  with probability (32/36)^5 ≈ 0.55. The signal is the conjunction —
  lowercase + `0` + bech32-legal — not any single property.
- Token bech32 values `[5, 12, 14, 15, 21]`, 25 bits:
  `00101 01100 01110 01111 10101` = bytes `2b 1c fa` + trailing `1`.
  No byte alignment, nothing self-evident.

### 2. Address: individual chars present, token itself absent

Address segmentation: `bc` (HRP, 0-1) + `1` (separator, 2) + `q`
(witness version 0, 3) + 32-char witness program (4-35)
`r5mssp6snmduqp9enx4dzmcxvk7qw83l` + 6-char checksum (36-41)
`ceyy2v`.

Token-char positions in the address:

- `9` @ 18 (context `uqp9enx`, in program)
- `4` @ 22 (context `enx4dzm`, in program)
- `v` @ 28 (context `mcxvk7q`, in program) and @ 41 (context
  `yy2v`, final checksum char)
- `w` @ 32 (context `k7qw83l`, in program) — the `...vk7qw83...`
  stretch is indices 28-34: `v k 7 q w 8 3`
- `0` @ **nowhere** (0 occurrences)
- For reference `q` @ 3, 16, 31 (witness version + two program chars;
  `q31` sits immediately before `w32`)

Relations:

- **No token bigram occurs in the address**: `9v`, `vw`, `w0`, `04`
  all absent. Longest common substring token↔address = 1 char.
  Same for reversed token `40wv9` (bigrams `40`, `0w`, `wv`, `v9`
  all absent; longest = 1).
- Token is **not a subsequence** of the address: greedy match
  `9`@18 → `v`@28 → `w`@32 then fails on `0` (absent entirely).
  Address order of first occurrences is `9`(18) < `4`(22) < `v`(28)
  < `w`(32), i.e. the token's `...w04` tail is not in address order.
- `v` and `w` are 4 apart (28, 32) with `k7q` between them — present
  in the same neighbourhood, never adjacent.
- Bech32 data chars absent from this address: `g f t 0 j h a`
  (7 of 32); the token needs one of them (`0`).

So the token is **not a literal fragment of this address**, despite
4/5 chars occurring in it.

### 3. Pubkey hex: only the digits can occur

- `9` @ 2, 22, 25, 39, 59 (x5); `0` @ 0, 24, 34, 46, 49, 54 (x6);
  `4` @ 12, 13, 14, 27, 29, 30, 50, 53, 62 (x9); `v`, `w` impossible
  in hex (x0).
- Longest common substring token↔pubkey = `04` @ 49 (context
  `f5045e`); reversed token shares `40` @ 53 (context `45e40f`).
  Unremarkable by chance: a specific hex bigram is expected
  ~65/256 ≈ 0.25 times in 66 chars, so one occurrence proves nothing.
- Token is not a subsequence (fails at `v`, index 1).

### 4. Grid: case + alternation forbid the literal token; one de-interleaved echo

- Grid is uppercase letters + digits, strictly alternating
  letter/digit (Batch 01), so `9VW04` (digit-letter-letter-digit-
  digit) cannot occur contiguously even case-insensitively: `VW` and
  `04` are structurally impossible bigrams in the grid.
- Case-insensitive token bigrams that do occur: `9V` x1 @ flat 211
  (row 5, col 12; context flat 210-215 `U9V5W2`), `W0` x2 @ flat 162
  (row 4, col 13) and 942 (row 19, col 43). Longest common substring
  token↔grid (case-insensitive) = 2. Reversed: `0W` x3 @ 265, 525,
  785; `V9` x2 @ 56, 368.
- `V` x21 @ flat 4+52k (k=0..20; row r, col 2r+3), `W` x21 @ flat
  6+52k (row r, col 2r+5) — a pure consequence of the fixed letter
  cycle (`...T U V W Y...`), so every `V?` pair is followed by a `W?`
  pair. The 21 `V?W?` digit pairs, in order: 82, 93, 48, 70, 52, 04,
  35, 96, 79, 52, 03, 28, 26, 52, 38, 02, 82, 58, 20, 72, 28.
- De-interleaving letters from digits, `V0W4` @ flat 264-267 (row 6,
  cols 15-18; context `U3V0W4Y7`) is exactly token chars `v,w,0,4`
  interleaved grid-style. It occurs once; `V0W3` and `V0W2` also
  occur. Chance check: a specific digit pair among 21 adjacencies is
  expected ~0.21 times under uniformity, so one hit is suggestive at
  most, not evidence (and Batch 01 showed digits are not independent).
  The preceding digit is `3` (`U3`), not the token's leading `9`; the
  only `9`-before-`V` site is `U9V5W2` @ flat 210, digits `5,2`.
- Digit flat indices (for the record): `9` x43 @ 1, 17, 39, 57, 85,
  103, 125, 147, 167, 187, 211, 223, 245, 283, 305, 323, 345, 369,
  391, 423, 449, 465, 491, 519, 549, 565, 589, 619, 639, 665, 695,
  719, 739, 773, 795, 817, 849, 875, 907, 933, 969, 999, 1027;
  `0` x52 @ 9, 25, 51, 67, 81, 107, 129, 163, 173, 191, 205, 231,
  253, 265, 279, 311, 339, 365, 385, 407, 425, 445, 471, 487, 503,
  525, 543, 569, 585, 603, 627, 645, 669, 687, 701, 725, 751, 765,
  785, 807, 829, 847, 861, 885, 905, 921, 943, 961, 985, 1005, 1017,
  1041; `4` x54 @ 13, 37, 53, 69, 83, 109, 127, 143, 165, 189, 203,
  225, 247, 267, 291, 309, 329, 349, 367, 393, 405, 427, 443, 463,
  481, 501, 523, 535, 559, 583, 597, 615, 635, 651, 671, 689, 709,
  727, 745, 757, 781, 799, 819, 835, 857, 877, 895, 915, 935, 953,
  981, 1003, 1015, 1039. (Row = flat//50 + 1, col = flat%50 + 1.)

### 5. Mask length fits neither encoding

Author mask `******9vw04********************9vw04` is 36 chars, token
@ 6-10 and 31-35. Compare: address 42, bech32 data part 39,
program+checksum 38, program 32, WIF 51/52, pubkey hex 66. 36
matches none of them, so even the bech32 reading needs a host string
that is not the prize address itself (or the mask is not to scale,
consistent with "not taking things at face value").

## Verdict

- **Literal WIF fragment: dead.** `0` is not Base58; `9vw04` cannot
  appear as-is in any standard WIF.
- **Literal fragment of this bech32 address: dead.** No shared
  bigram, `0` absent from the address, token not a subsequence.
- **Bech32-charset/case pointer: alive but unproven.** All five chars
  are bech32 data chars in canonical lowercase, and 4/5 occur in the
  address (9@18, 4@22, v@28/41, w@32) — but charset membership alone
  has a ~55% base rate, and the mask length (36) fits no bech32 form
  of the known data. If the token is a bech32 fragment, it is a
  fragment of some other bech32 string, or a transformed one
  (mirror/skip/"spelling incorrect on purpose" hints), not of the
  address as printed.
- Grid echo `V0W4` (flat 264) is the closest structural match to the
  token's letter/digit multiset in any target; single occurrence,
  plausibly chance.

Candidates checked: 0. Hits: 0.

## Next

1. Transformed-token seats: test mirror `40wv9`, case flips, and
   `0↔O` / `v,w` case variants against address/pubkey/grid with the
   same bigram/subsequence battery (this seat shows all fail
   untransformed; reversed token longest match is 1 in address, 2 in
   pubkey/grid).
2. Bit-offset bech32 re-encoding: re-encode the witness program bits
   at each of the 5 bit offsets (skip-cipher flavour) and check
   whether `9vw04` or its value sequence `[5,12,14,15,21]` appears —
   a bounded analytic check, not a grind.
3. Other bech32 strings derivable from known data (e.g. alternative
   witness versions/programs from the published pubkey) as candidate
   host strings for a literal `9vw04` fragment; require the host to
   be motivated by a hint, not enumerated blindly.
4. Joint seat with Batch 01 digit structure: is `V0W4` @ flat 264
   anomalous under the digit generator model, or expected? Decide
   with the generator, not uniform-chance arithmetic.
