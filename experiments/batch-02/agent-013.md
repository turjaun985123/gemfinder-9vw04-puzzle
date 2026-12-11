# Agent 013 — Mirror / reverse readings of token + mask

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Text reasoning and text
search only; no local builds/tests/grind, no CI run from this seat.

## Hypothesis

The 2025-01-04 hint — "Remember everything and I mean everything. Every
word is a clue sometimes you just need to look in the mirror" — applied
to the token `9vw04` (reverse it, mirror its glyphs, rotate it 180°,
mirror the mask example, read the grid backwards) might produce a
reading that can literally appear in a Base58 WIF, resolving the known
contradiction that Base58 excludes `0`.

## Method

Enumerated every geometric reading of the token (string reverse,
vertical mirror, horizontal mirror, rot180, in-place glyph substitution
variants, case flips, Atbash + digit complement) and checked each
against the Base58 alphabet (excludes `0`, `O`, `I`, `l`). Checked the
mask example's occurrence positions for mirror symmetry in its own
36-char frame and embedded in 51/52-char WIF frames. Searched
`data/grid.txt` (grep, text only) for the token, its reverse, and
pair-level analogues `V?W?` / reversed `?W?V`, forward and in the
flattened reversed grid. Compared token letter order against the grid
letter cycle and its mirror.

## Evidence

### 1. No mirror reading of the token is Base58-valid — the `0` is mirror-invariant

| Reading | Result | Base58-valid? |
|---|---|---|
| Identity | `9vw04` | No — `0` |
| String reverse | `40wv9` | No — `0` (now at position 2) |
| True vertical mirror (order reversed, glyphs flipped) | `⟨4⟩0wv⟨9⟩` | No — `0`; mirrored `9` and `4` are not standard alphanumeric glyphs at all |
| Horizontal mirror (top-bottom flip, order kept) | `⟨9⟩^m0⟨4⟩` approx. | No — `0`, `^`, undefined glyphs |
| Rot180 (order reversed) | `h0m^6` approx. (`4`→`h` font-dependent, `w`→`m`, `v`→`^`, `9`→`6`) | No — `0`, `^` |
| Rot180 substitution in place (no reorder) | `6^m0h` | No — `0`, `^` |
| Uppercase variants | `9VW04`, `40WV9`, rot180 `h0MΛ6` | No — `0` (and `Λ`) |
| Atbash letters + digit complement (9−x), in place | `0ed95` | No — `0` (the `9` and `0` swap; zero count preserved) |
| Atbash + complement, reversed | `59de0` | No — `0` |
| Lookalikes for `9`/`4` (`g`, `q`, `A`, `h`) | e.g. `A0wvg` | No — `0` remains |

The structural reason: `0`, `v`, and `w` are (near-)symmetric under
vertical mirroring, and `0` is symmetric under every geometric
transform (both mirrors and rot180). The one character that makes the
token impossible in a WIF is exactly the character no mirror can
change. The only Base58-valid near-readings — `9vwo4`, `4owv9`,
`9VWo4`, `4oWV9` — require substituting lowercase `o` for `0`, which
is a substitution, not a mirror operation, and which the author
explicitly denied before adding "not taking things at face value"
(2026-11-16). That route belongs to the substitution seat; the mirror
hint gives it no licence.

**Conclusion: if "look in the mirror" was meant to make the token
literally WIF-shaped, it fails.** Mirror must apply to something else,
or non-literally.

### 2. Mask positions: not a mirror pair in 36 chars, exactly a mirror pair centred in 52

Mask example `******9vw04********************9vw04` (36 chars):
occurrences at positions 7–11 and 32–36 (1-based); 6 leading stars,
20 middle, 0 trailing.

- Reversed mask: `40wv9********************40wv9******` — occurrences
  of `40wv9` at 1–5 and 26–30, 6 trailing stars.
- Within the 36-char frame the two occurrences are **not** mirror
  images: mirroring 7–11 gives 26–30, but the second occurrence sits
  at 32–36 (offset by exactly the 6 leading stars).
- Embedded in a 52-char frame (compressed WIF length), there is a
  unique placement making them an exact mirror pair: 11 unknown chars,
  token, 20 unknown, token, 11 unknown (11+5+20+5+11 = 52; tokens at
  12–16 and 37–41, mirror images under i → 53−i). In a 51-char frame
  exact symmetry is arithmetically impossible (off by one).
- Caveat: this is arithmetic possibility, not evidence. The author
  called it an "example", both occurrences are shown in the *same*
  orientation (a true mirror pair would show the second as `40wv9`),
  and the placement was found by solving for it post hoc. It is a
  layout constraint other seats may test, not a candidate.

### 3. Grid: token and reverse cannot occur on any straight line; one weak pair analogue

- Grep confirms neither `9vw04`/`9VW04` nor `40wv9`/`40WV9` appears in
  `data/grid.txt`. This is forced by parity: the token's type pattern
  is digit-letter-letter-digit-digit (reverse: digit-digit-letter-
  letter-digit), while every row alternates letter-digit, every column
  is single-type, every diagonal alternates, and the flattened reversed
  grid also alternates. No contiguous straight-line reading in any
  direction, forward or mirrored, can spell the token or its reverse.
  (A skip cipher is not bound by this; that is another seat.)
- Pair-level analogue: `V?W?` occurs 21 times (once per row; `W?V?`
  never occurs forward, as expected from the letter cycle). Exactly one
  is `V0W4` (row 6, context `3V0W4Y7`): the token's letters in order
  and its digits `0`,`4` in order, but interleaved `V0W4` rather than
  `vw04`, and preceded by `3`, not `9`. Of the 21 five-char windows
  `?V?W?`, only one (`9V5W2`) even starts with `9`, and none matches
  the token's digit set in place. One `V0W4` in 21 windows is
  coincidence-compatible (naive expectation ≈0.2 for that exact digit
  pair, with many post-hoc "close" patterns available); weak signal at
  best.
- In the flattened reversed grid the analogues read `?W?V` (e.g. `4W0V`
  from `V0W4`), matching the reversed token's letter order `wv` — but
  still digit-interleaved and still containing `0` in that instance.

### 4. Mirror of the letter cycle

Forward cycle `TUVWYZROBMJKHLXQNPACDEFGIS` has `…U V W Y…`, so the
token's `vw` follows the grid's forward direction. The mirrored cycle
`TSIGFEDCAPNQXLHKJMBORZYWVU` (from T: T,S,I,G,F,E,D,C,A,P,N,Q,X,L,H,
K,J,M,B,O,R,Z,Y,W,V,U) has `…W V U…`, so reversed `wv` follows the
mirrored direction. This restates known adjacency; it adds no new
information and does not touch the `0`. Atbash-mirroring the cycle
letters is not Base58-clean either (R→I and L→O produce excluded
letters), so an Atbash-mirrored grid letter layer cannot be WIF text.

### 5. Scope: token vs whole post/grid

The hint's own wording scopes it wide: "Remember **everything** and I
mean everything. **Every word** is a clue sometimes you just need to
look in the mirror", with a same-day companion "Everything else is in
the post". Token-only mirroring is the narrowest reading and is
provably sterile (§1). The live readings are directional: read the
post/grid backwards. For the grid that gives three distinct reversed
digit sequences (horizontal flip = each row reversed; vertical flip =
row order reversed; rot180 = both), each a possible input sequence
for the skip-cipher / rainbow-table seats — inputs, not candidates.
"Mirror" as the repeated-token-twice structure (§2) is the other
non-geometric reading that survives.

## Candidates

None generated, none checked. **Candidates: 0. Hits: 0.** No key
material produced or recorded.

## Verdict

- **Dead:** mirror/reverse/rot180 of the token as a fix for the Base58
  `0` contradiction. `40wv9` still contains `0`; every geometric
  transform fixes `0`. Do not spend grind on literal `40wv9`.
- **Dead:** literal token/reverse anywhere on a straight line in the
  grid, either direction (parity proof + grep).
- **Weak:** single `V0W4` pair analogue — coincidence-compatible.
- **Live but unproven:** mirror as reading direction for the whole
  grid/post (three flip variants of the digit sequence), and the
  mask-as-mirror-pair layout centred in a 52-char WIF frame.

## Next

- Skip-cipher / rainbow seats: include the three grid-flip digit
  sequences (row-reversed, row-order-reversed, both) as input variants
  alongside forward; any candidate generation and checking in CI only.
- Token-substitution seat: if an `o`-variant reading is ever tested,
  the 11+5+20+5+11 layout in a 52-char frame is the mirror-consistent
  placement to test first.
- No further work on token glyph mirroring; that branch is closed by
  the `0`-invariance argument.
