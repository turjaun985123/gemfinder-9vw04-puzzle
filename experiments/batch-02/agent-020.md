# Agent 020 — "Not face value": token transformation catalogue

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The author insists `9vw04` contains a `0` (zero, not `o`) and
"appears as is in the WIF", then concedes the Base58 objection with
"not taking things at face value", "technically not 'correct'", and
"the spelling is incorrect on purpose" (PUZZLE.md / HINTS.md,
2025-01-13, 2026-11-16, 2026-11-21). Hypothesis: exactly one layer
of the statement is loose — the glyph, the case, the contiguity, the
encoding, or the word "WIF" itself — and cataloguing every
transformation family that repairs the impossibility, ranked against
all other hints (mirror, skip cipher, rainbow table, BSGS, "Brian",
BINGO on lowercase, grey `O` in the grid), will narrow which layer
it is.

## Method

Desk catalogue only. No builds, tests, grinding, or candidate
construction (candidates: 0). Read README.md, PUZZLE.md, HINTS.md,
data/puzzle.json, data/grid.txt, experiments/batch-01/README.md.
Checked each transformed string against the Base58 alphabet by eye
and checked a few token-shaped patterns against the transcribed
grid text. Nothing was fed to the oracle.

### The impossibility, precisely

Base58 alphabet:
`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`
(excludes `0`, `O`, `I`, `l` — the look-alikes).

- `9`, `v`, `w`, `4` are all valid Base58. Only `0` is not.
- Therefore **any** reading that keeps all five glyphs, in order,
  contiguous, inside a Base58Check WIF string is impossible. A
  repair must do at least one of: (a) change/delete the `0`,
  (b) break contiguity/order, (c) move to a non-Base58 layer
  (decoded bytes, hex, Base64, bech32, passphrase), or (d) make
  "WIF" mean something looser than the 51/52-char Base58Check
  string. The 36-char mask `******9vw04********************9vw04`
  already proves (d) is in play at least for length: it is neither
  51 nor 52 chars, so the "example" is not a literal WIF.
- Key asymmetry: uppercase `O` is excluded from Base58 but
  **lowercase `o` is included** (index 46). Same for case generally:
  `V`=28 vs `v`=53, `W`=29 vs `w`=54 (lowercase = uppercase +25).
  Case is therefore not cosmetic here — which is exactly the point
  the author answered with a BINGO GIF when asked how lowercase
  `v`,`w` fit a grid with no lowercase (2026-11-27).

## Evidence — catalogue

"Base58?" = could the resulting string appear contiguously in a
real WIF. "Testable" = how a later seat could falsify/confirm it
without blind grinding; in almost all substring cases the test is
a *filter* on candidates produced by another construction
(grid/skip/rainbow), because a known 5-char substring twice in a
52-char WIF still leaves ~58^42 unknowns.

### A. Glyph repair (change only the impossible character)

| # | Family | Result | Base58? | Testable how |
|---|---|---|---|---|
| A1 | Identity (face value) | `9vw04` | **No** (`0`) | Already falsified for Base58 WIF; only survives via layers C/D below |
| A2 | `0`→`o` (lowercase look-alike) | `9vwo4` | **Yes** | Substring filter (twice, per mask) on any candidate WIF; also passphrase variant |
| A3 | `0`→`O` (uppercase look-alike) | `9vwO4` | No (`O` excluded) | Falsified as WIF substring; survives only in non-Base58 layers |
| A4 | `0`→`Q` / `D` (tailed/round look-alikes) | `9vwQ4`, `9vwD4` | Yes | Substring filter; no hint singles out Q/D |
| A5 | `0`→`8`/`9`/`6` (digit look-alikes) | `9vw84` etc. | Yes | Substring filter; arbitrary choice among digits |
| A6 | Delete `0` | `9vw4` | Yes | Substring filter; contradicts "all 5 appear 2 times" unless deletion is the trick |
| A7 | `0` as wildcard/unknown | `9vw?4` (58 options) | Yes, per option | Filter with one free char; this is the honest form of A2/A4/A5 combined |
| A8 | Homoglyphs (fullwidth `９ｖｗ０４`, Cyrillic, etc.) | visually `9vw04` | No (not ASCII Base58) | Only if some importer normalises Unicode — none does for WIF; falsified practically |

### B. Case, order, and cipher transforms (usually still need A2)

| # | Family | Result | Base58? | Testable how |
|---|---|---|---|---|
| B1 | Case flip letters | `9VW04` | No (`0`) | Falsified alone |
| B2 | Case flip + `0`→`o` | `9VWo4` | Yes | Substring filter; motivated by all-uppercase grid vs lowercase token |
| B3 | Mixed case (one flip) | `9Vwo4`, `9vWo4` | Yes | Substring filter; no hint picks which letter flips |
| B4 | Reverse (mirror hint, 2025-01-04) | `40wv9` | No (`0`) | Falsified alone |
| B5 | Reverse + `0`→`o` | `4owv9` | Yes | Substring filter; mirror is an explicit author hint |
| B6 | Mirror glyphs (left-right flip shapes) | `9`→? , `v`/`w`~symmetric, `4`→? | Ill-defined | No canonical result; untestable until a font/mirror convention is fixed |
| B7 | Rotate 180° (calculator spelling) | `h0m^6`-ish (`4`→h, `0`→0, `w`→m, `v`→^, `9`→6) | No | Near-word "hom…" only; no clean result, weak |
| B8 | ROT13 on letters | `9ij04`; +A2: `9ijo4` | No; Yes with A2 | Substring filter; ROT13 is the default caesar a puzzle author reaches for |
| B9 | ROT-n on `v`,`w` (n=1..25) | `9wx04`…`9uv04`; +A2 each | Only with A2 | 25 substring filters; only n=13 (B8) or n giving a word is motivated |
| B10 | Atbash (mirror alphabet: v→e, w→d) | `9ed04`; +A2: `9edo4` | No; Yes with A2 | Substring filter; Atbash *is* the alphabet mirror, fits mirror hint |
| B11 | Caesar incl. digits (shift all alnum) | e.g. +1: `awx15` | Yes (0→1) | Substring filter per shift; repairs `0` without look-alike, but no shift is singled out |
| B12 | Transpose adjacent | `9vw40`, `9v0w4`, `9wv04`, `v9w04` | No (still `0`) | Falsified as WIF substring; only useful in layer C/D |
| B13 | `w` = "double-u" expanded | `9vvv04`; +A2: `9vvvo4` | No; Yes with A2 | Substring filter; pure face-value pun, no supporting hint |
| B14 | Non-contiguous / skip: chars in order, spaced in WIF | `9…v…w…0…4` | No (`0` anywhere in WIF) | Falsified for `0` even spaced; with A2 (`9…v…w…o…4`) testable as subsequence filter; skip-cipher hint (2026-03-01) motivates spacing but mask shows contiguity |
| B15 | Interleaved with grid pairs (letter-digit alternation) | e.g. grid literally contains `V0W4` (row 6) and `9V5W2` (rows 3–4 boundary) | No (`0`) | Already checked in grid.txt: no `9VW…`, no `9..04`; token is not a grid substring in any case-fold |

### C. Encoding-layer moves ("in the WIF" = in what the WIF encodes)

| # | Family | Result | Base58? | Testable how |
|---|---|---|---|---|
| C1 | ASCII bytes of token inside decoded private-key bytes | hex `3976773034` inside the 32-byte scalar | N/A (bytes, not text) | Check candidate scalars' hex for `3976773034` (twice?); known-plaintext bytes are exactly what BSGS-style search exploits |
| C2 | Token in hex representation of key | `9vw04` impossible (v,w not hex); ASCII-hex form as C1 | No / N/A | Same as C1 |
| C3 | Token in Base64 of WIF/key bytes | `9vw04` verbatim | N/A (Base64 alphabet includes all five) | Encode candidate bytes to Base64, substring check; author would be conflating encodings |
| C4 | Token in bech32 (address layer) | `9vw04` verbatim — bech32 charset `qpzry9x8gf2tvdw0s3jn54khce6mua7l` contains 9,v,w,0,4 | N/A | Check derived addresses; prize address itself does not contain it; author conflating WIF with address |
| C5 | Token in BIP38 / xprv / mini-key / seed phrase | varies | BIP38/xprv are Base58 (no); mini-key Base58 (no); BIP39 words (no digits) | Mostly falsified by alphabet/length; 36-char mask matches none of these formats either |
| C6 | Numeric value: Base58 indices | `9`=8, `v`=53, `w`=54, `0`=?, `4`=3 → `8,53,54,?,3` | N/A | Only meaningful inside a math construction (BSGS step sizes?); `0` has no index, which is the point |
| C7 | Alphabet positions | v=22, w=23 → `9222304`; dropping token's 0: `922234`. Note 9+22+23+0+4 = 58 | `9222304` No (`0`); `922234` Yes | Substring filter for `922234`; sum=58 (Base58 size) is a cute coincidence, likely coincidence |
| C8 | ASCII codes concatenated | `57 118 119 48 52` → `571181194852` (no zero glyph!) | Yes | Substring filter; 12 chars twice = 24 of 52, a strong filter *if* motivated — math hint only |
| C9 | A1Z26 decode digits | `9`→I, `04`→D gives `IvwD` (I excluded); lowercase `ivwd` | `ivwd` Yes | Substring filter; contrived, mixes two codes |
| C10 | Morse / binary / T9 keypad | Morse `----. ...- .-- ----- ....-`; T9 `98904` (v=8,w=9) | T9 form No (`0`) | No hint points at Morse/T9; untestable without a target construction |
| C11 | Roman / units / phonetic alphabets | V=5, W=—, 9=IX, 4=IV; NATO `9 Victor Whiskey 0 4` → `9VW04` | No | NATO result = B1, falsified; rest ill-defined |
| C12 | Phonetic spelling | "nine vee double-u zero four" / "…oh four" | N/A (words) | As passphrase input (see D1); initials `nvd zf` meaningless |
| C13 | Colour names | Grid: V/W pairs white/pink; special letters {G,M,N,O} blue/blue/lavender/grey. Resistor code: 9=white, 0=black, 4=yellow | N/A | No colour reading of `9vw04` is canonical; grey `O` (batch-01 agent 008) already covers the colour→O/0 pointer |
| C14 | Keyboard shift (QWERTY neighbours) | left-hand offset `8cq93`, right-hand `0be05`; shift-row `9VW)$`; Dvorak-position `9k,04` | `8cq93` Yes; others No | Substring filter for `8cq93`; no keyboard hint anywhere |
| C15 | Leetspeak decode | 9→g/q, 0→o, 4→A/for: `gvwoA`-ish | Yes | No word results; leet usually encodes words, token decodes to none — weak |

### D. "WIF" is the loose word (token appears before/instead of the WIF)

| # | Family | Result | Base58? | Testable how |
|---|---|---|---|---|
| D1 | Brainwallet passphrase: token (twice, per 36-char mask) is in the passphrase; WIF = SHA256(passphrase) | `******9vw04********************9vw04` as passphrase shape | N/A — token never in WIF text | Hash exact passphrase variants → oracle in CI. Small, enumerable variant space *once the mask's `*`s are known*; "just your Brian" [brain] + "spelling incorrect on purpose" + rainbow table (hash lookup) all point here |
| D2 | Rainbow-table plaintext/endpoint: token is a chain plaintext, WIF is reached via hash/reduction rounds | `9vw04` in table, not WIF | N/A | Needs the table's charset/reduction spec — author never said what the table looks up (PUZZLE.md); textbook H/R1–R3 diagram (2026-12-08) is the only spec hint |
| D3 | Grid-derived string: WIF built by skip-cipher over grid; token is the *instruction* (start/interval), not a substring | `9vw04` as parameters (9? v? w? 0? 4?) | N/A | Testable only inside a concrete skip construction from the grid seats; B15 shows token is not itself in the grid |
| D4 | Author simply wrong / trolling: token appears nowhere; mask is illustrative fiction | — | — | Unfalsifiable directly; but "1 person was really close" + BINGO argue the token does real work |

## Ranking by author-intent plausibility

Scored against all hints jointly, not the token alone.

1. **A2 `9vwo4` (`0`→lowercase `o`) — highest.** One-glyph repair;
   the *only* look-alike that is Base58-valid, and only in
   lowercase — matching the token's lowercase `v`,`w`, the
   BINGO reply to the lowercase question, "spelling incorrect on
   purpose", and grey `O` in the grid pointing at the O/0 pair
   (batch-01: colour is redundant with letter, so grey `O` reads
   as emphasis). The author's "yes it is a 0 not an o" is then the
   face-value statement he immediately retracts in spirit.
2. **D1 brainwallet passphrase.** "Just your Brian" is a
   misspelling the author later flags as deliberate
   ("spelling is incorrect on purpose"); brain + rainbow table
   (precomputed hash lookup) + "no software needed" + 36-char mask
   (a passphrase length, not a WIF length) converge. Under D1 the
   token "appears as is" in the thing that *becomes* the WIF —
   "technically not correct" exactly as confessed. A2 and D1
   compose: passphrase may contain `9vwo4`.
3. **C1 ASCII bytes in the scalar (`3976773034`).** "Appears as is
   in the WIF" true of the decoded key, false of the text. Known
   bytes twice would give BSGS/grind something to bite on, fitting
   the Shanks + "Grind" hints better than any substring filter.
   Against: mask is drawn as characters in a string, and a
   non-technical author is unlikely to mean byte-level containment.
4. **B5/B10 mirror family (`4owv9`, `9edo4`).** Mirror is an
   explicit hint ("look in the mirror", 2025-01-04) but every
   mirror reading still needs A2 stacked on top; two repairs is
   less parsimonious than one. Note "every word is a clue" may
   make mirror apply to the *post text*, not the token.
5. **B2 case flip (`9VWo4`).** Grid is all-uppercase; BINGO could
   mean "yes, case is the clue" in the flip direction. But the
   token as posted is lowercase, and A2 already explains BINGO
   without flipping `v`,`w`.
6. **B14 skip/subsequence + A2.** Skip cipher is explicit but
   dated 2026-03-01, hedged ("there could be"), and the mask shows
   contiguity. More likely the skip applies to the grid sequence
   (D3) than to the token inside the WIF.
7. **D2 rainbow plaintext.** Rainbow is the most-repeated hint,
   but as a *token* reading it explains nothing about `0`; it
   belongs with D1/grid constructions, not token transformation.
8. **C3/C4 Base64/bech32 layer.** Alphabet fits perfectly
   (especially bech32), but requires the author to confuse WIF
   with address/encoding while elsewhere using "WIF" precisely.
9. **B8/B11 caesar family.** Generic puzzle machinery, no
   author hint selects a shift; ROT13 at least is canonical.
10. **C7/C8 numeric encodings (`922234`, `571181194852`).** "A
    little bit of understanding with math" is the only support;
    sum-to-58 is probably coincidence. Keep as filters, not leads.
11. **Everything else (A4/A5/A8, B6/B7/B13, C9–C15, D4).** No hint
    selects them, several are ill-defined (mirror glyphs, colour
    names) or falsified (homoglyphs, NATO, transpose, T9). Listed
    so later seats do not re-derive them.

## Candidates checked

0. No candidate WIF, key, or passphrase was constructed or tested
in this seat. Transformed strings above are catalogue entries, not
candidates.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The impossibility has exactly one one-glyph repair that is
Base58-valid: `9vwo4`, and it works *because* lowercase `o` is in
Base58 while `0` and `O` are not — which also explains the
lowercase token, the BINGO reply, the deliberate misspellings, and
the grey `O` pairs. If the loose layer is instead the word "WIF",
the brainwallet reading (D1) is the best-supported alternative and
composes with A2. Byte-level containment (C1) is the only reading
that makes BSGS/grind mechanically relevant to the token itself.
All other families need stacked repairs, an unselected parameter
(shift, spacing, keyboard), or an encoding confusion the author
shows no sign of. Nothing here is proven; A2/D1/C1 are ranked
hypotheses for other seats to test inside real constructions.

## Next step

Hand to the substring/passphrase seats: (1) use `9vwo4` (and
wildcard `9vw?4`) as the twice-occurring filter on any WIF a grid,
skip, or rainbow construction produces — do not grind the
substring alone; (2) enumerate brainwallet passphrase variants
around the 36-char mask with both `9vw04` and `9vwo4`, hash, and
check via the oracle in CI; (3) if a seat produces candidate
scalars, also check hex for `3976773034`. Report which of A2/D1/C1
each construction assumes, so a negative result kills a named
hypothesis instead of the whole token.
