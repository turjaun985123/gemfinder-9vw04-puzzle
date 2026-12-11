# Agent 088/100 — Pubkey point analysis

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Reasoning only; no computation run, no keys generated. All arithmetic
below is shown inline and was done by hand from the published strings.

Target (PUZZLE.md, data/puzzle.json):
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (P2WPKH).
Oracle (tools/verify.py): a candidate hits iff its compressed pubkey
string equals the target exactly; prefix is `"03" if y odd else "02"`,
followed by x as 64 hex digits.

## Hypothesis

The exposed pubkey point itself might carry exploitable structure:
a patterned/small/near-boundary x-coordinate, a parity or subgroup
weakness, a vanity/grind signature tying it to the token `9vw04`, the
grey-map digits, or grid numbers — or it might at least tell us what
a BSGS/kangaroo finish would need.

## Method

Split the compressed key by eye into prefix + x, then x into bytes
and nibbles; count repeats, adjacencies, and token-digit frequencies
against uniform-random expectations; scan x and the address for the
token, grey digits, and grid numbers (21, 50, 1050, 26, 5); apply
standard secp256k1 group facts (prime order n and field prime p as
printed in tools/verify.py) and the batch-05 BSGS feasibility frame.

x, grouped: `9d7ce877 33444acf de339609 64344d82 01d2d92c cdad0f50
45e40fdc f963475b`
x bytes: 9d 7c e8 77 | 33 44 4a cf | de 33 96 09 | 64 34 4d 82 |
01 d2 d9 2c | cd ad 0f 50 | 45 e4 0f dc | f9 63 47 5b

## Evidence

### x-coordinate structure: random-looking, mid-field

- Leading byte `0x9d` = 9·16+13 = 157; trailing byte `0x5b` =
  5·16+11 = 91. No leading zero byte (x is not small), no `ff…`
  head (x is not near p, whose hex begins `ffff…fffe…`).
- Leading 16 bits `0x9d7c` = 9·4096 + 13·256 + 7·16 + 12 = 40316;
  40316/65536 ≈ 0.615, so x ≈ 0.615·p, i.e. log2(x) ≈ 256 +
  log2(0.615) ≈ 256 − 0.70 ≈ 255.3 bits. An unremarkable mid-field
  value; nothing about its magnitude shrinks the scalar search
  (x magnitude and scalar magnitude are unrelated under scalar
  multiplication).
- Byte repeats: exactly two values repeat, `33` (bytes 5, 10) and
  `0f` (bytes 23, 27). Expected collisions for 32 uniform bytes:
  C(32,2)/256 = 496/256 = 1.9375. Observed 2 — dead on chance.
- Adjacent equal nibbles: `77`, `33`, `444` (counts twice), `33`,
  `44`, `cc` = 7 of 63 adjacencies. Expected 63/16 = 3.94, sd =
  sqrt(63·(1/16)·(15/16)) = sqrt(3.69) ≈ 1.92, so z ≈ (7−3.94)/1.92
  ≈ 1.6. Mild, and selected post hoc from many possible statistics;
  not a signature.
- Token digits in x: `9` appears 5 times, `0` 5 times, `4` 9 times
  (positions 11,12,13,26,28,29,49,52,61). Expected per hex digit:
  64/16 = 4, sd = sqrt(64·(1/16)·(15/16)) = sqrt(3.75) ≈ 1.94.
  The `4` count is z ≈ (9−4)/1.94 ≈ 2.6 — but it is the maximum over
  16 digit categories chosen after looking (next highest, `d`, is 8),
  so multiple-testing alone explains it. `v`/`w` cannot occur in hex
  at all, so the token cannot appear in x literally.
- Substring coincidences are at chance level: `04` occurs once
  (nibbles 48–49, `…0f50|45…`); a specific 2-hex substring is
  expected 63/256 ≈ 0.246 times, P(≥1) ≈ 1 − e^−0.246 ≈ 22%. The
  grid number `50` (columns) occurs once the same way; `21` (rows),
  `26` (letters), and `1050` (cells) do not occur as substrings.
  First nibble `9` matches the token's first character with
  probability 1/16 = 6.25% for any pre-chosen digit — post hoc, weak.
- Grey-map digits (recorded sequence `10219675314392290314`, not
  re-derived here): no 3-digit substring of it appears in x's
  digit-only runs (`877, 334, 344, 444, 339, 396, 960, 609, 643, 434,
  344, 963, 634, 347, 475` — 15 windows vs the grey sequence's 18).
  Expected matches if random: 15·18/1000 = 0.27, so absence
  (P ≈ e^−0.27 ≈ 76%) is the ordinary outcome, evidence of nothing.
  Shorter matches (`92`, `01`, `50`…) exist but are guaranteed at
  this length. No `dead`/`cafe`/`beef`-style hex word; `dad`
  (nibbles 42–44) is the kind of 3-hex pattern expected by chance
  across 62 windows when any word-like pattern would have counted.

### y parity

Prefix `03` ⇒ y is odd (per verify.py's construction). Since
p = `…fffffc2f` is odd, the negated point −P = (x, p−y) has opposite
y parity, so parity is exactly the 1 bit distinguishing scalar k
from n−k. It removes no search space beyond that: an interval
[a, b] for k maps to [n−b, n−a] for −P, same width. (On-curve
validity / full y decompression was not re-verified here — no local
computation; the key was exposed by real spends per PUZZLE.md.)

### Point order

secp256k1 has cofactor 1 and prime group order
n = `fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141`
(verify.py). P is not the identity (it has a compressed encoding)
and x ≠ G.x (`79be667e…`), excluding only k = 1 and k = n−1. Hence
P has order exactly n: no small subgroup, no torsion, no
Pohlig–Hellman decomposition. Generic discrete log costs ~sqrt(n)
≈ 2^128 group operations (Pollard rho / BSGS scale). The exposed
pubkey is what makes DL algorithms applicable at all — against the
address alone one would first face a 160-bit hash preimage — but it
publishes no interval, and PUZZLE.md confirms none has been given.

### What BSGS / kangaroo would need

Both need the scalar confined to a known interval (or affine form
k = a + s·t with t in a known interval, which reduces to the same
problem on a transformed point). Cost scales as sqrt(W) for interval
width W; classic BSGS also stores ~sqrt(W) baby steps.

| W | sqrt(W) | naive BSGS storage at 32 B/entry |
|---|---|---|
| 2^64 | 2^32 | 2^37 B ≈ 137 GB |
| 2^80 | 2^40 | 2^45 B ≈ 35 TB |
| 2^90 | 2^45 | 2^50 B ≈ 1.1 PB |
| 2^110 | 2^55 | — |
| 2^128 | 2^64 | — |
| 2^256 (full) | 2^128 | — |

Kangaroo trades that storage for distinguished-point walks at the
same sqrt(W) scale (constant factor > 1), parallelises cleanly, and
is therefore the finisher of choice (batch-05). Pure scaling, at a
hypothetical aggregate 2^30 jumps/s and ignoring constants/overhead
(a lower bound, not a runtime claim): W = 2^90 → 2^45/2^30 = 2^15 s
= 32768 s ≈ 9.1 h; W = 2^110 → 2^25 s = 33,554,432 s ≈ 388 days;
W = 2^128 → 2^34 s ≈ 1.72·10^10 s ≈ 545 years; full range →
2^98 s ≈ 10^22 years. This matches batch-05's frame: feasible
residual ≤ 2^64 classic / ≤ 2^80 kangaroo comfortably, pre-registered
rule run if W ≤ 2^90, don't if W > 2^110.

Constraint arithmetic: reaching W = 2^80 needs 256 − 80 = 176 bits
of scalar constraint; W = 2^64 needs 256 − 64 = 192 bits. The token's
48.7 bits (batch-05) would still leave 256 − 48.7 = 207.3 bits even
if it were a scalar constraint, which is not established. Scattered
known bits do not directly feed kangaroo; the unknown part must be
(or be transformable to) one contiguous interval. A rainbow table
likewise only helps if its chains cover the actual candidate space
the clues define — the pubkey alone defines none.

### Vanity / grind signature

None visible. Address after the standard `bc1q` is
`r5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`: no repeated prefix, no
word, no `9vw04` substring (`9`, then later `v`, then `w` occur
non-adjacently; `0` is absent entirely; the single `4` precedes the
`9`). Bech32 has a 32-symbol alphabet, so grinding a chosen prefix
of length L costs 32^L expected trials (L=2: 1024; L=3: 32768;
L=4: 1,048,576) — there is no such pattern to explain. In x, a
chosen first nibble costs 16 expected trials, a chosen first byte
256; `9d…` shows no target worth grinding for. The lone doubled
letter in the address (`…ceyy2v`) is ordinary at 38 data characters.
Timeline also argues against puzzle-directed grinding: the address
was funded 2021-01-05 and spent from in 2021/2024, years before the
2024-12-21 post — if anything, the token was derived from a
pre-existing key/address, not the reverse. That direction (token as
a reading of existing material) remains open but is not testable
from the point alone.

## Verdict

The point is a generic full-order secp256k1 point with a
random-looking, mid-field x, odd y, and no vanity, token, grey-digit,
or grid-number signature beyond chance-level coincidences that
multiple-testing fully explains. It yields no interval, no subgroup
weakness, and no shortcut: BSGS/kangaroo remain a finishing step
that is blocked until other seats derive ≥ ~176 bits of contiguous
scalar constraint (W ≤ 2^80, run threshold W ≤ 2^90 per batch-05).

## Next step

Spend nothing further on point structure. The unblock must come from
the grey-map / WIF-structure seats producing an explicit interval or
affine form for k; the moment one exists, apply the batch-05 rule
(W ≤ 2^90: kangaroo; W > 2^110: do not run) and verify any hit only
through tools/verify.py, reporting a hit to the owner without
committing it. Trivial-scalar and brainwallet lists are already
pre-registered under batch-05 (agents 048/049) and were not run here.

Candidates: 0. Hits: 0.
