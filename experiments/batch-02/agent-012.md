# Agent 012 — `9vw04` positions in the 36-char mask vs 51/52-char WIF

Target: WIF puzzle, token `9vw04`, author mask example
`******9vw04********************9vw04`. Status at start: hits 0, NOT SOLVED.

## Hypothesis

The author's 2025-01-02 mask might encode literal coordinates: the token
(or a transformed version of it, since `0` is not Base58) occurs twice in
the real WIF at the positions shown, under some alignment of the 36-char
mask inside a 52-char compressed or 51-char uncompressed WIF. This seat
tests that arithmetic exactly — index positions, gaps, end distances,
prefix/checksum structure — by reasoning only. No builds, tests, or
grinding were run locally; no candidates were generated.

## Method

1. Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`,
   `data/grid.txt`, `experiments/batch-01/README.md`.
2. Indexed the mask character by character (0-based and 1-based).
3. Enumerated every alignment class of a 36-char mask in 52- and 51-char
   WIFs: left-flush (= first 36), right-flush (= last 36), centred, and
   general middle (offset `d`, where WIF index = mask index + `d`).
4. Checked each alignment against WIF structure: Base58 alphabet,
   `0x80` prefix byte (leading-char range), compressed `0x01` suffix
   byte, and the 4-byte Base58Check checksum (trailing-char zone).

## Evidence

### 1. Exact mask indices

```
mask:      ******9vw04********************9vw04
0-based:   012345678901234567890123456789012345
1-based:   123456789012345678901234567890123456
```

- Length 36 = 6 stars + 5 token + 20 stars + 5 token. Stars total 26,
  token characters total 10.
- Occurrence 1: 0-based indices **6–10** (1-based 7–11).
- Occurrence 2: 0-based indices **31–35** (1-based 32–36).
- Per character: `9` at 6, 31; `v` at 7, 32; `w` at 8, 33; `0` at 9, 34;
  `4` at 10, 35 (0-based; add 1 for 1-based).
- Gap between occurrences: exactly **20 stars** (0-based 11–30).
  Start-to-start distance = **25**; end-of-first to start-of-second
  (exclusive) = 20.
- Distances to ends are **asymmetric**: 6 characters before occurrence 1,
  **0** after occurrence 2 — the second token is flush with the right
  edge of the mask. Any alignment story must explain that asymmetry;
  the mask is not internally centred.

Note the author's wording ("All 5 of these numbers and letters appear
2 times in the private key example") strictly asserts only that each of
the 5 symbols appears twice. Contiguity of the token and the 25-char
start-to-start spacing are shown by the example but never stated as
literal coordinates.

### 2. Alignments onto a 52-char compressed WIF

Offset `d` = WIF index − mask index, `d` ∈ 0..16. Occurrence ranges
below are 0-based WIF indices (add 1 for 1-based).

| Alignment | d | Occurrence 1 | Occurrence 2 | Unknown chars outside mask |
|---|---|---|---|---|
| Left-flush / first 36 | 0 | 6–10 | 31–35 | 36–51 (16 trailing) |
| Centred | 8 | 14–18 | 39–43 | 0–7 and 44–51 (8+8) |
| Right-flush / last 36 | 16 | 22–26 | **47–51 (ends at final char)** | 0–21 (22 leading) |
| General middle | 1–15 | 6+d – 10+d | 31+d – 35+d | d leading, 16−d trailing |

### 3. Alignments onto a 51-char uncompressed WIF

Offset `d` ∈ 0..15 (51 − 36 = 15 slack, odd, so no exact centre).

| Alignment | d | Occurrence 1 | Occurrence 2 | Unknown chars outside mask |
|---|---|---|---|---|
| Left-flush / first 36 | 0 | 6–10 | 31–35 | 36–50 (15 trailing) |
| Near-centred | 7 | 13–17 | 38–42 | 7 leading, 8 trailing |
| Near-centred | 8 | 14–18 | 39–43 | 8 leading, 7 trailing |
| Right-flush / last 36 | 15 | 21–25 | **46–50 (ends at final char)** | 0–20 (21 leading) |
| General middle | 1–14 | 6+d – 10+d | 31+d – 35+d | d leading, 15−d trailing |

In every alignment the token's first character `9` lands at WIF index
≥ 6, never at index 0 or 1. So no alignment puts the token in the
prefix position; the prefix conflict (below) is indirect, not direct.

### 4. WIF structure vs these positions

**Alphabet.** Base58 =
`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`.
Of the token, `9`, `v`, `w`, `4` are all valid Base58; **`0` is not**
(excluded along with `O`, `I`, `l`). Literal `9vw04` therefore cannot
sit at *any* position in *any* alignment of a real WIF. This is
alignment-independent and already known; the position analysis only
matters for a transformed token (e.g. `0`→`o`/`O`, case flips — other
seats' territory).

**Prefix char.** A WIF is Base58Check of `0x80 ‖ 32-byte key
[‖ 0x01 if compressed] ‖ 4-byte checksum` — 38 bytes compressed,
37 uncompressed. The fixed `0x80` top byte pins the leading Base58
digit regardless of the key: compressed WIFs are always 52 chars
starting **`K` or `L`**; uncompressed always 51 chars starting **`5`**.
Under every alignment above, WIF index 0 is either a mask star
(left/centred) or outside the mask (right/middle), so the required
prefix `K`/`L`/`5` is always satisfiable by the unknown characters —
no contradiction, but also no information: the mask says nothing about
the prefix. Conversely, if anyone read the mask as the *whole* key,
its first character would still have to be `K`/`L`/`5`, never `9`.

**Checksum zone.** The 4-byte checksum is the low end of the encoded
integer; 32 bits ≈ 5.46 Base58 digits (log2 58 ≈ 5.858), so roughly
the **last 6 characters** are checksum-dominated: 0-based 46–51
compressed, 45–50 uncompressed. There is no clean char boundary —
Base58 encoding is a whole-integer conversion, so every character is
coupled to the whole payload by carries; a fixed substring is a
range/modular constraint on the integer, not a fixing of specific key
bytes. The compressed `0x01` suffix byte sits just above the checksum
(bits 32–39 from the bottom), so suffix + checksum jointly shape
roughly the last 7 characters; no single character "is" the suffix.

Consequences per alignment (for a hypothetical valid-Base58 transform
of the token):

- **Left-flush / first 36**: both occurrences are interior
  (6–10 and 31–35), clear of prefix and checksum zones in both WIF
  lengths. Structurally unproblematic — a key could in principle be
  ground to contain a given valid 5-char string twice at distance 25,
  at a cost of roughly 58^10 ≈ 2^58.6 trials if both occurrences are
  fully fixed, i.e. not grindable, only constructible if the key was
  generated some other way (e.g. derived from the grid).
- **Centred / middle**: likewise interior in both lengths
  (occurrence 2 ends at 43, three chars before the compressed checksum
  zone starts at 46). Structurally unproblematic, same cost remark.
  But nothing in the mask motivates centring — the mask's own 6/0
  asymmetry argues against the author thinking in centred terms.
- **Right-flush / last 36**: occurrence 2 occupies the final 5
  characters (47–51 compressed, 46–50 uncompressed), i.e. it lies
  entirely inside the checksum-dominated zone. Those characters are
  an *output* of the checksum over the rest of the key, not freely
  chosen key material. A fixed valid 5-char ending is attainable only
  by grinding ~58^5 ≈ 2^29.3 keys (or by construction from a known
  key). Possible in principle for a puzzle author, but it is the
  least natural reading: the typographically natural alignment
  (second token flush right, as drawn) is the structurally worst.
  And with literal `0` it is impossible outright, as everywhere.

**Unknown-character count.** If the mask were a literal window of a
compressed WIF, unknown characters total 26 stars + 16 outside = 42 of
52 (41 of 51 uncompressed). The mask alone therefore determines
almost nothing; it is a pattern constraint, not a partial key.

### 5. What could "36" mean?

- 52 − 36 = **16** missing chars (compressed); 51 − 36 = **15**
  (uncompressed). Neither 16 nor 15 matches a WIF component
  (prefix 1 byte, key 32, suffix 1, checksum 4; in Base58 chars the
  checksum is ≈5.46, not 15/16).
- As a standalone encoding, 36 Base58 chars carry ≈ 36 × 5.858 ≈
  **210.9 bits** — too few for a 256-bit key; 36 hex chars = 18 bytes
  = 144 bits. A 36-char Base58 string encodes roughly a 26-byte
  payload, not 37/38-byte WIF payloads. So 36 is not a complete
  alternative encoding of the key.
- 36 = 32 + 4 (key bytes + checksum bytes) and 26 stars = alphabet
  size are numerological coincidences with no supporting statement;
  36 in hex is `0x24`, nothing in the puzzle points at it.
- Most defensible reading: 36 is just the length of an illustrative
  example the author typed (6 + 5 + 20 + 5), with round-ish star
  counts (20 between) chosen for looks. The author has since said
  "not taking things at face value" and "the spelling is incorrect on
  purpose", which fits an illustrative, non-coordinate mask.

### 6. What survives as a usable constraint

If — and only if — the spacing is intentional, the portable datum is
**start-to-start distance 25** for a repeated 5-symbol pattern. In a
52-char WIF that allows start pairs (s, s+25) for s = 0..22; in a
51-char WIF, s = 0..21. The mask alignments correspond to s = 6
(left), s = 14 (centred compressed), s = 22 (right compressed) —
three points in a 23-point space, with no evidence favouring any.
Combined with the `0` impossibility, the pattern to search for in any
candidate-generation scheme (grid-derived or otherwise) is a
*transformed* token repeated at distance 25, s unknown — not literal
`9vw04` at mask coordinates.

## Candidates checked

0. Reasoning only, per seat instructions; candidate checking runs in
CI only, and no candidate was generated here.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**Dead as literal WIF coordinates; weak as a spacing hint.** The mask
cannot be a literal window of a real WIF under any alignment (`0` is
not Base58), its length 36 matches no WIF component or complete
encoding, and its most natural alignment (right-flush, matching the
drawn 6-left/0-right asymmetry) puts the second token in the
checksum-output zone — the least plausible place for chosen key
material. Left-flush and centred alignments are structurally possible
for a transformed token but are unmotivated by anything the author
said. The only extractable, testable datum is the repeat itself
(each of the 5 symbols twice), with start-to-start distance 25 as an
unproven extra.

## Next step

Other Batch 02 seats should treat "transformed token repeated at
distance 25, start s ∈ 0..22 (compressed)" as a hypothesis parameter
to test against grid-derived candidate schemes in CI — never as a
fixed coordinate, and never by grinding the 26 stars (58^26 is not a
search space). If the author is ever asked one question, "is the
spacing in the mask example literal?" would collapse this seat's
23-point ambiguity to a point.
