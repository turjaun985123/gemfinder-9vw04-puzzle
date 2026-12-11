# Agent 069 — Mask 36 vs grey 20: is the middle star run the grey picks?

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No candidate key was constructed and no oracle check was run.
All shapes below are written as segmented counts, never as a
full WIF-shaped string.

## Hypothesis

The author's 2025-01-02 example
`******9vw04********************9vw04` segments exactly as
6 + 5 + 20 + 5 = 36. The 2026-12-11 hint says the 20 grey
(`O`-pair) digits are a map: "which characters to take, and in
what order" (Agent 008's digit order, via Agent 056:
`10219675314392290314`). Hypothesis: the middle 20 stars are
exactly those 20 grey-selected characters, so the mask is a
36-char intermediate of shape

    [6 unknown][9vw04][20 grey picks][9vw04]

with token starts at 0-indexed positions 6 and 31
(1-indexed 7 and 32), token ends at 0-indexed 10 and 35,
start-to-start distance 25. Questions for this seat: what is
such a 36-char thing an example *of*, what are the first 6,
and how would it extend to a 51/52-char WIF?

## Method

Read `PUZZLE.md`, `HINTS.md`, `experiments/batch-02/README.md`,
and `experiments/batch-06/agent-056.md`. Checked the mask
segmentation and token positions arithmetically, enumerated
every length-preserving extension of the segmented shape to
51 and 52, and compared the 36-char length and the charsets
involved (token, grid, Base58) against candidate formats.
No builds, tests, keys, or oracle checks.

## Evidence

### The segmentation is exact, but exactness is weak evidence alone

- 6 + 5 + 20 + 5 = 36, second token flush right, first token
  offset by 6. The middle run matching the grey count (20) is
  the only run that matches a known puzzle quantity; the
  leading 6 matches nothing yet identified (see below).
- Caution: the puzzle is full of small numbers (5 token chars,
  21 rows, 26 letters, 50 columns, ~20 pairs per special
  colour), and the grey-map hint arrived ~2 years after the
  mask. A star run landing on 20 could be an illustrative
  choice. Batch 02 already concluded the mask is probably
  illustrative, not coordinates. The match is a reason to test
  the shape, not proof of it.
- Agent 056's length table already noted this segmentation
  favours a *single* application of the 20-digit map: a
  mirrored/doubled 40 in the middle gives 6+5+40+5 = 56,
  overshooting even a 52-char WIF.

### Charset kills the literal-WIF reading of the 36

- The token contains `0`, which Base58 excludes (Batch 02:
  only `0` breaks Base58; `9,v,w,4` are valid; top repair
  `9vwo4`). The author insisted the token "appears as is in
  the WIF", then conceded "not taking things at face value".
- If the 20 picks are taken from the grid, they are uppercase
  letters and digits, which can include `O`, `I`, and `0` —
  all excluded from Base58. The grid also has no lowercase,
  while the token has lowercase `v`,`w`.
- So a literal string [6][9vw04][grid picks][9vw04] cannot be
  a substring of a real WIF. Either every element is repaired
  / remapped before embedding (Batch 02's `9vwo4` route), or
  the 36-char intermediate is not WIF text at all.

### What a 36-char intermediate could be an example of

1. **A preimage / passphrase (strongest fit).** A 36-char
   string that is hashed (e.g. brainwallet-style) to a scalar,
   then encoded as a 52-char WIF. Length then needs no
   extension: hashing expands 36 to a key. The token appears
   literally, `0` and lowercase included, because a preimage
   is not Base58. Grid-charset picks are likewise fine. This
   also sits well with the rainbow-table hints (a table is
   exactly what you use against hashed passphrases) and with
   "not taking things at face value". Under this reading the
   author calling it a "private key example" is loose talk for
   "the thing the private key is made from".
2. **A truncated/excerpted WIF example.** The author showed
   enough of a (repaired-token) WIF to display both token
   occurrences and omitted the rest. Then 16 chars (52-case)
   or 15 chars (51-case) are missing somewhere — see the
   extension table. Requires the token repair to be real.
3. **A pattern/filter template, not to scale.** Stars are
   wildcards, the count 36 is presentational, and only
   "token twice, gap 20, offset 6" carry information — or
   even only "token twice" (Batch 02: each-char-twice is a
   13.4-bit filter; the token alone leaves >=197 bits, so any
   template is a marker, never a solve).
4. **An encoded number re-encoded to WIF.** 36 chars carry at
   most ~211 bits in Base58, ~186 in base36, 144 in hex —
   all short of a 256-bit scalar, so a direct numeric reading
   cannot be the whole key without padding from known
   structure or a hash. This collapses into option 1 or 2.
5. Not standard formats: 36 is not a WIF (51/52), not a
   P2WPKH address (42), not hash160 hex (40), not a mini
   private key (22/26/30), not an xprv (111). No off-the-shelf
   Bitcoin string is 36 chars with this segmentation, which
   again points to preimage or illustration.

### The first 6: no identified source

- **Literal prefix/offset:** in the excerpt reading, 6 is
  simply how many WIF chars precede the first token. It needs
  no separate source; it is part of the key.
- **Header/salt/word in a preimage:** a fixed 6-char framing
  element. Six-letter hint words exist ("mirror", "Shanks"),
  but that is post hoc pattern-matching with no evidence, and
  no candidate was constructed from it here.
- **Grid-derived:** 6 chars = 3 letter+digit pairs. Possible
  in shape, but no rule selects 3 pairs, and the special
  colours each have ~20 pairs, not 3 or 6.
- **Arbitrary illustration:** the author offset the first
  token so it is not at the start and ran the second to the
  end; 6 is then just spacing. This remains entirely viable.
- Nothing in the read files ties 6 to a count, a colour, a
  row, or a date. Any theory needing a specific first-6
  source is currently unsourced.

### Extending 36 to 52 (or 51): the motivated shapes

Preserving order [a unknown][token][b unknown][token]
[c unknown], a WIF needs a+b+c = 42 (52-case) or 41
(51-case); the mask has a+b+c = 26, so 16 (or 15) chars must
be added across the three gaps. There are 153 compositions
for the 52-case (136 for 51) — brute-forcing gap placement
is meaningless. Only these placements have any motivation:

| Shape (segmented counts) | Token starts (0-idx) | Motivation / problem |
|---|---|---|
| [6][T][20][T][16] | 6, 31 | Left-aligned excerpt: preserves both mask offsets and the 20-gap; missing 16 trail after the second token, so neither token sits in the checksum zone. Most conservative literal extension. |
| [11][T][20][T][11] | 11, 36 | Mirror-symmetric frame (Batch 02's unique mirror-pair layout). Aesthetic, post hoc; changes the leading offset from 6 to 11 for no stated reason. |
| [22][T][20][T][0] | 22, 47 | Right-aligned: second token flush right as in the mask, but lands in the checksum zone — Batch 02's worst case. |
| [6][T][36][T][0] | 6, 47 | Gap-expanded: middle becomes 20 picks + 16 more (e.g. truncated mirror/second selection, cf. Agent 056's doubling overshoot). Destroys the exact middle=20 match that motivated the seat; second token in checksum zone. |
| [14][T][20][T][8] | 14, 39 | Split 8/8 addition. No motivation; listed to show symmetry of *addition* is not symmetry of *shape*. |
| no extension: 36-char preimage -> hash -> 52-char WIF | 6, 31 (in preimage) | Only shape where token `0`, lowercase, and grid-charset picks are all legal as-is, and where 36 needs no missing chars. |

For the 51-char (uncompressed) case the same shapes lose one
char from a gap, e.g. [6][T][20][T][15]; but the funded
address is P2WPKH, so the compressed 52-char WIF is the
relevant target and 51 is included only for completeness.

Two further shape notes:

- Appending a repeated frame to reach 52 (16 = 6+5+5) would
  introduce a third token copy, contradicting "appear 2
  times" under any literal reading. Rejected.
- If each grey digit selected a *pair* (2 chars), the middle
  would be 40, not 20, and the frame 6+5+40+5 = 56
  overshoots 52 by 4 (Agent 056). The mask, if meaningful,
  says one character per grey digit.

## Candidates checked

0. No candidate strings, keys, or WIFs were constructed; no
oracle check was run. Shapes above are segmented counts only.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Middle-20 = grey picks is arithmetically exact and worth
carrying as a shape, but it is not evidence by itself: the
mask predates the grey hint, the leading 6 has no identified
source, and Batch 02's illustrative-mask reading still stands.
If the shape is real, the coherent version is a 36-char
intermediate/preimage — [6 unknown][9vw04][20 grey picks]
[9vw04], token starts 6 and 31 — that is hashed/encoded into
the 52-char WIF, because that is the only reading where the
token's `0` and lowercase and grid-charset picks can appear
literally and where no 16 chars are missing. If a literal
(repaired-token) WIF embedding is forced instead, the
left-aligned extension [6][T][20][T][16] is the most
conservative, preserving every number in the mask; the
mirror frame [11][T][20][T][11] is prettier but post hoc,
and right-flush or gap-expanded shapes put a token in the
checksum zone or destroy the 20-match. The first 6 is most
defensibly a literal prefix/offset or an unknown header —
currently unsourced either way.

## Next step

Do not spend oracle checks on gap-placement variants (153
compositions, no discriminator). The shape becomes testable
only when two things are pinned by other seats: (1) what the
grey map selects from, fixing the 20 picks and their charset;
(2) a source or rule for the first 6. Then pre-register
exactly two families — 36-char preimage hashing, and the
left-aligned repaired-token WIF filter — and test those,
rather than searching extensions.
