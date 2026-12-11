# Agent 011 — `9vw04` as Base58-with-0-substitution variants

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Reasoning + text search of `data/grid.txt` only; no local
builds/tests/grind, no key candidates generated or checked.

Target: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`,
token `9vw04`. Batch-01 facts used: letter cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, colour = function(letter)
{M,G blue; N lavender; O grey}, digits structured (no equal digit at
lag 1–3, P only {0,1,6,7,8}).

## Hypothesis

`9vw04` is a WIF substring with exactly one impossible character.
Base58 (`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`)
excludes `0`, `O`, `I`, `l` precisely to avoid visual confusion.
Of the token, `9`, `v`, `w`, `4` are all valid Base58; only `0` is not.
So if the author's "it appears as is in the WIF" (2026-11-16) is
nearly literal, the WIF contains `9` + case-variant of `vw` + one
substitute for `0` + `4`, and the author's own walk-back ("not taking
things at face value", "the spelling is incorrect on purpose") covers
the substitution. The BINGO GIF in reply to "grid has no lowercase"
(2026-11-27) suggests the lowercase `v`,`w` are themselves the point,
i.e. trust the token's case over the grid's.

## Substitutions for `0`, ranked

Base58 values (alphabet index): `9`=8, `V`=28, `W`=29, `v`=53, `w`=54,
`o`=46, `Q`=23, `D`=12, `4`=3. Note `v`,`w` (and `V`,`W`) are
consecutive values in either case.

| Sub | WIF substring (token case) | Base58-valid? | Support |
|---|---|---|---|
| `o` | `9vwo4` | **yes** | Strongest. Visual/phonetic zero↔o confusion is the classic one; lowercase `o` is in Base58 while uppercase `O` is not, matching the token's lowercase `v`,`w`; grid's grey `O` pairs (20, Batch-01 Agent 008) read as a pointer at O/0. Author denied "o" — but in the same breath as the impossible "appears as is", so the denial is not face-value evidence. |
| `O` | `9vwO4` / `9VWO4` | **no** | Dead as a literal WIF character (same exclusion as `0`). Alive only as the grid-side pointer to `o`. |
| `Q` | `9vwQ4` | yes | O-with-tail shape. But `Q` has no special colour in the grid and sits 12 steps after `W` in the letter cycle (`W Y Z R O B M J K H L X Q`), vs `O` at 4 steps (`W Y Z R O`). Weak. |
| `D` | `9vwD4` | yes | Half-theta / theta-adjacent shape only. `Θ`/`θ`/`Ø` themselves are not Base58 — symbolic at best. `D` is 16 steps after `W` in the cycle, no special colour. Weak. |
| `8` | `9vw84` | yes | Double-loop digit. Keeps token digit-letter-letter-digit-digit shape. No author/grid pointer. Weak. |
| `9` / `6` | `9vw94` / `9vw64` | yes | Loop-and-tail, mirror pair of each other (mirror hint, 2025-01-04). `9` would then occur twice inside the token itself. Weak. |
| `C`/`G`/`U`/`a`/`e` | `9vwC4` etc. | yes | Open-O shapes, no specific support. `G` at least is a special-colour (blue) letter in the grid; `U` immediately precedes `V` in the cycle. Speculative. |
| `I` / `l` | — | **no** | Excluded from Base58 like `0`/`O`. Dead. (`1` is valid but is a bar, not a loop; no support.) |
| omitted / wildcard | `9vw4` / `9vw?4` | yes | `0` as null or unknown. Contradicts "appears as is" unless that statement is wholly non-literal. Keep as fallback only. |

## Case variants for `v`/`w`

All four are Base58-valid: `vw` (as written — favoured, see BINGO
above), `VW` (grid case), `Vw`, `vW` (no support for either mixed
form). Combined with the ranked substitutions the plausible substring
set is small: primary `9vwo4`; secondary `9VWo4`, `9vwQ4`, `9VWQ4`,
`9vwD4`, `9vw84`. Case is not cosmetic: `v`=53 vs `V`=28 are different
WIF characters, so a grid-derived candidate in uppercase does **not**
contain the token-case substring.

## What a 5-char substring would mean in a 51/52-char WIF

- **Length/prefix.** The prize address is P2WPKH and the exposed
  pubkey is compressed, so the WIF should be the 52-char compressed
  form starting `K` or `L` (51-char `5…` is the uncompressed form and
  would not normally yield this address; kept only as a formal
  alternative). The token cannot sit at position 1 (`9…` is never a
  WIF prefix). Early positions are constrained by the `0x80` prefix
  byte; middle positions are the freest; the last characters encode
  the 4-byte Base58Check checksum together with the key tail, so a
  substring ending at position 52 is possible but not independently
  choosable — the checksum must fall out that way.
- **Mask positions.** The author's example
  `******9vw04********************9vw04` is 36 chars, token at
  positions 7–11 and 32–36 (start-to-start distance 25). Transplanted
  literally into a 52-char WIF both occurrences sit in the free
  middle (16 chars would follow the second). If instead the second
  occurrence ends the WIF (positions 48–52, in the checksum tail),
  the start distance becomes 41, not 25. No scaling of the mask onto
  51/52 is evident; the mask reads as illustrative, not positional.
- **Twice is the problem.** A specific 5-char substring at a specific
  position has probability ~58⁻⁵ ≈ 1.5×10⁻⁹ per random WIF; anywhere
  in 52 chars ~7×10⁻⁸ (author-side grind of ~14M keys — feasible).
  Twice anywhere is ~10⁻¹⁵, twice at fixed positions ~58⁻¹⁰ —
  **not grindable**. The author cannot plausibly have generated a real
  WIF containing `9vwo4` (or any variant) twice as a substring.
  Therefore at least one of these must give:
  1. the mask is purely an example of shape, and the real WIF
     contains the substring **once** (grindable, and a useful filter
     on grid-derived candidates — but by itself it leaves ~58⁴⁷
     possibilities, so it filters, it does not search);
  2. "all 5 … appear 2 times" means each of the five **characters**
     (`9`,`v`,`w`,`o`,`4`) occurs twice somewhere in the WIF, not as a
     contiguous block — probability per character ~0.16 for exactly
     two occurrences, ~10⁻⁴ for all five, an easy author-side grind
     and a strong solver-side filter;
  3. the substring is literal in some intermediate representation
     (pre-encoding string, rainbow-table reduction output — cf. the
     repeated 🌈 hints), not in the final WIF.
- **Checksum interaction.** Any candidate WIF produced by other seats
  must still pass Base58Check; a substring constraint never overrides
  the checksum, and a tail-position substring is a joint constraint on
  key tail + checksum, not a free choice.

## Method / evidence (text search of `data/grid.txt`)

`grep` only (case-insensitive where stated). Byte offsets are into
`grid.txt` (51 bytes/row incl. newline; row = offset÷51+1,
col = offset mod 51+1).

1. **Literal variants: absent, and provably so.** No match for
   `9vw[oqdcgu896]4` (case-insensitive), none for `9vw`, `vw0`, or
   even `vw`, and none for the reversed/mirror forms
   `4[oqdcgu896]wv9`. This is structural, not bad luck: the grid
   strictly alternates letter/digit, so it contains no letter-letter
   or digit-digit adjacency anywhere, while every variant of the
   token contains `vw` (letter-letter) plus either letter- or
   digit-adjacency at the substitution. The same parity argument
   kills vertical and diagonal (king-move) readings: grid cells are a
   letter/digit checkerboard, the token is not. Skip-1
   (`9.V.W.[sub].4`) and skip-2 (`9..V..W..[sub]..4`) readings also
   have zero matches.
2. **Letter-stream analogue.** `V` is always followed by `W` in the
   cycle: `V[0-9]W[0-9]` occurs 21 times (once per row), e.g.
   `V8W2` at offset 4 (row 1, col 5). `O` follows 4 pairs later:
   `W2Y0Z5R4O1` at offset 6 (row 1, col 7); `O[0-9]` occurs 20 times
   (`O1` offset 14 … `O4` offset 1022, row 21 col 3). So in
   pair-stream terms `V…W…O` is guaranteed by the scaffold and
   carries no information beyond phase (consistent with Batch-01).
   `Q` (20 occurrences) and `D` (20) have no such proximity to `VW`:
   bounded subsequence search `9.{0,8}V[0-9]W.{0,10}[QD].{0,8}4`
   has zero matches.
3. **Digit-stream analogue.** Digits `9,0,4` as consecutive digits of
   consecutive pairs (`9[A-Z]0[A-Z]4`) occur exactly once:
   `9Y0Z4` at offset 431 (row 9, col 24), in context
   `V7W9Y0Z4` at offset 428 (row 9, col 21) — i.e. the pairs
   `V7 W9 Y0 Z4`, where letters `V,W` immediately precede the digit
   triple `9,0,4`, a rotation of the token's parts. Expected count
   for a specific digit triple in 525 digits is ~0.5, so one
   occurrence is unremarkable on its own; the `VW` adjacency is the
   only mildly interesting part and is partly forced by the cycle.
   Reversed digit-stream `4[A-Z]0[A-Z]9`: zero matches. Digit-sub
   variant `9[A-Z][896][A-Z]4`: one match, `9T8U4` offset 529
   (row 11, col 20) — the `8`-substitution analogue, likewise at
   chance level. Character census: `9`×43, `0`×52, `4`×54, `V`×21,
   `W`×21, `O`×20, `Q`×20, `D`×20.
4. **Subsequence analogue.** `9` then `V`,`W` then `0`/`O` then `4`
   within a bounded in-row window
   (`9.{0,8}V[0-9]W.{0,10}[0O].{0,8}4`) matches 4 times, tightest
   first: `9U3V8W2Y0Z5R4` offset 1 (row 1, col 2 — the grid's very
   first pairs `T9 U3 V8 W2 Y0 Z5 R4` contain `9,V,W,0,4` in token
   order); `9V5W2Y8Z6R3O9B4` offset 215 (row 5, col 12, from
   `U9V5W2` offset 214 — the only place a `9` digit immediately
   precedes the `V` pair); `9T8U4V0W3Y5Z2R6O4` offset 529 (row 11,
   col 20); and a long row-3 match at offset 105. Also
   `V0W4` at offset 269 (row 6, col 15) packs `V,0,W,4` into two
   pairs. With `VW` forced every row and digits near-uniform, a
   handful of such windows is expected by chance; the row-1 instance
   is noted because it is first, not because it is improbable.
5. **A1Z26 analogue** (`9`=I, `4`=D): `I[0-9]V` and
   `V[0-9]W[0-9][A-Z][0-9]D` — zero matches. No support.

## Candidate set designed for CI (not checked here)

For whichever seat builds a candidate-WIF filter in CI, in priority
order: (a) WIF contains `9vwo4` once; (b) each of `9,v,w,o,4` occurs
exactly twice; (c) secondary substrings `9VWo4`, `9vwQ4`, `9VWQ4`,
`9vwD4`, `9vw84` once; (d) each-char-twice with `Q`/`D`/`8` in place
of `o`. All subject to 52-char `K`/`L` prefix and Base58Check.
Candidates checked by this seat: **0**. Hits: **0**.

## Verdict

Promising as a filter, dead as a literal grid reading. `0`→`o` giving
`9vwo4` is the only substitution with converging support (Base58
validity, lowercase token, grey-`O` grid pointer, classic confusion);
`O`/`I`/`l` are impossible in a WIF, `Q`/`D`/`8`/`9`/`6` are
shape-only guesses with no grid proximity. The twice-as-substring
reading of the mask is arithmetically infeasible for a real WIF, so
the live readings are once-as-substring, each-character-twice, or
literal-in-an-intermediate-representation. Nothing in the grid
spells any variant contiguously — parity forbids it — and the
near-misses (`V7W9Y0Z4`, row-1 subsequence) are at chance level given
the forced `VW` scaffold.

## Next step

Hand the ranked substring / each-char-twice filters above to the
batch-02 seats modelling candidate generation (and to CI as a filter
test over any candidate WIFs they produce); do not spend grind on
twice-as-substring. If a grid-derived candidate ever contains
`9vwo4` once with valid checksum, that is the first non-chance signal
this seat's hypothesis can produce.
