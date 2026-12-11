# Batch 02 — Token 9vw04

**Actual agents ran: 10/10 (cumulative 20/100). Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Coordinator synthesis

- Only `0` breaks Base58; `9,v,w,4` are valid. Top repair: `9vwo4`
  (0->lowercase o, the only one-glyph Base58-valid fix; explains
  lowercase token, BINGO reply, grey O grid pairs, deliberate
  misspellings). Ranked #1 by agents 011 and 020 independently.
- Literal token in grid/address/WIF: dead everywhere (parity,
  charset, substring searches all negative; fragments at chance).
- Mask 36 = 6+5+20+5, token starts distance 25, second flush right.
  Right-flush onto 52-char WIF puts it in checksum zone (worst);
  mask is illustrative, not coordinates. Unique mirror-pair layout
  in 52 chars: 11+5+20+5+11 (post hoc, unproven).
- Maths (017): substring twice anywhere P=2.2e-15 (48.7 bits);
  each char exactly twice P=9.4e-5 (13.4 bits). Token alone leaves
  >=197 bits — marker/filter, never a standalone solve. BSGS/rainbow
  hints must point at stronger structure elsewhere.
- Mirror token readings all Base58-invalid: 0 is mirror-invariant.
  Mirror must apply to whole grid/post reading direction.
- BINGO GIF: reaction affirming the lowercase contradiction is
  deliberate; no readable card numbers, no hidden frames.
- Misspellings: exactly 3 distinct (Brian, hit x2, imagine), all
  one-edit real-word puns flagging brain/rainbow/Shanks hints;
  wrong letters encode nothing. Corpus gap: HINTS.md 27 rows vs
  26 source files (2025-01-13 'He's close' has no source file).
- Token as number: dead (base36 16604356, no clean relations).
  Bech32 charset contains all 5 token chars (weak, 55% base rate).

Carried forward: `9vwo4` / each-char-twice as candidate filters;
brainwallet-passphrase hypothesis; ASCII-bytes-in-scalar reading.
