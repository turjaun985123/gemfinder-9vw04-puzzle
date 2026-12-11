# Agent 006 — Blue M/G pairs: positions + digits

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

Per `PUZZLE.md`, `M` and `G` pairs are blue while most pairs are a white
letter + pink digit, `N` pairs are lavender and `O` pairs grey. If blue is
exclusive to `M`/`G`, the blue pairs are a deliberate marker class, and the
digits attached to `M` and to `G` (20 each) may carry structure — a
sequence, an A1Z26 message, numbers, or an index/skip instruction
(cf. the skip-cipher hint). `M` = 13th letter, `G` = 7th letter, so
13/7-flavoured structure is a specific thing to look for.

## Method

- Read `README.md`, `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`.
- PIL/NumPy pixel sampling of `assets/puzzle.jpg` (1155x1224) only.
  No builds, no tests, no grinding, no candidate generation.
- Geometry: thresholding (max channel > 50) gives exactly 21 row bands and
  51 near-empty column-gap clusters, i.e. 50 character cells per row
  (25 letter+digit pairs, 525 pairs total). Cell boundaries were taken from
  those gaps, not assumed from a pitch.
- Letter identity: the fixed 26-letter cycle starting at `T` recorded in
  `PUZZLE.md` is `TUVWYZROBMJKHLXQNPACDEFGIS` (verified against the image;
  the colour pattern below lands exactly where this cycle predicts `M`,
  `G`, `N`, `O`, which independently confirms the cycle and its phase).
- Colour per cell: median RGB of bright pixels (max channel > 120) in the
  cell. JPEG noise makes individual medians vary by a few counts.
  Classifier: white/grey = channels near-equal (bright/dim); pink = green
  channel >40 below both red and blue; blue = blue > red+45 and
  green > red+15; lavender = blue > red+20 with green ≈ red.
- Digits: read from an enlarged montage of all 40 blue pairs, then
  cross-checked by template-matching every digit cell in the grid against
  mean glyph templates built from the blue-pair digits (all 10 digits occur
  among `M`/`G` pairs). The template pass reproduced the `M` and `G`
  sequences exactly, with a wide nearest-template margin on every cell
  (min margin 0.054, median 0.185, mean-squared glyph distance).

## Evidence

### Colour census — blue is exactly M + G, nothing else

All 525 pairs classified, no pair left unclassified:

| Pair colour (letter + digit) | Pairs | Letters |
|---|---|---|
| white + pink | 445 | all except G, M, N, O |
| blue + blue | 40 | **G (20) and M (20) only** |
| lavender + lavender | 20 | N only |
| grey + grey | 20 | O only |

So: **yes, all 20 `M` pairs and all 20 `G` pairs are blue (both
characters), and no other letter is ever blue.** `M`/`G` is also the only
*shared* special colour: `N` and `O` each have a colour to themselves,
while `M` and `G` are paired with each other. The full special-letter set
is {G, M, N, O}.

Representative median RGB (median of per-cell medians):

| Colour | RGB |
|---|---|
| white letter | ~(243, 243, 243) |
| pink digit | ~(212, 131, 217) |
| blue (M letter / M digit) | (168, 196, 229) / (168, 194, 226) |
| blue (G letter / G digit) | (166, 194, 227) / (167, 194, 225) |
| lavender (N) | ~(197, 194, 229) |
| grey (O) | (125, 125, 125) |

`M`-blue and `G`-blue are the same colour within JPEG noise; there is no
separate shade for `M` vs `G`.

### Positions and digits

Rows are 1–21 top to bottom; "pair col" is 1–25 left to right; "char cols"
are the letter/digit columns within the 50-char row; "pair #" is the index
in reading order over all 525 pairs. `M` sits at cycle position 10 and `G`
at cycle position 24, so `M` pairs are pair # 10, 36, 62, … (every 26
pairs) and `G` pairs are # 24, 50, 76, … Row 3 has no `G` and row 17 has
no `M` (25 pairs/row vs 26-letter cycle). Counts are 20 each because
525 = 20×26 + 5 (the extra five are T, U, V, W, Y at 21 each).

#### M pairs (20) — digit sequence `68731067807659145623`

| # | Row | Pair col | Char cols | Pair # | Digit | Letter RGB | Digit RGB |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 10 | 19–20 | 10 | 6 | (168,195,229) | (168,193,223) |
| 2 | 2 | 11 | 21–22 | 36 | 8 | (168,195,226) | (168,193,227) |
| 3 | 3 | 12 | 23–24 | 62 | 7 | (166,197,227) | (170,196,228) |
| 4 | 4 | 13 | 25–26 | 88 | 3 | (166,196,234) | (168,192,223) |
| 5 | 5 | 14 | 27–28 | 114 | 1 | (168,197,232) | (165,197,222) |
| 6 | 6 | 15 | 29–30 | 140 | 0 | (169,195,225) | (168,194,228) |
| 7 | 7 | 16 | 31–32 | 166 | 6 | (169,196,226) | (170,192,224) |
| 8 | 8 | 17 | 33–34 | 192 | 7 | (165,197,234) | (172,194,229) |
| 9 | 9 | 18 | 35–36 | 218 | 8 | (165,198,233) | (169,192,226) |
| 10 | 10 | 19 | 37–38 | 244 | 0 | (171,194,227) | (165,195,230) |
| 11 | 11 | 20 | 39–40 | 270 | 7 | (168,196,227) | (170,196,232) |
| 12 | 12 | 21 | 41–42 | 296 | 6 | (166,195,231) | (168,194,224) |
| 13 | 13 | 22 | 43–44 | 322 | 5 | (165,197,232) | (168,196,227) |
| 14 | 14 | 23 | 45–46 | 348 | 9 | (168,196,227) | (166,194,224) |
| 15 | 15 | 24 | 47–48 | 374 | 1 | (169,196,226) | (166,194,224) |
| 16 | 16 | 25 | 49–50 | 400 | 4 | (164,198,235) | (168,193,223) |
| 17 | 18 | 1 | 1–2 | 426 | 5 | (166,197,232) | (169,195,230) |
| 18 | 19 | 2 | 3–4 | 452 | 6 | (168,196,231) | (168,194,226) |
| 19 | 20 | 3 | 5–6 | 478 | 2 | (168,196,228) | (168,195,226) |
| 20 | 21 | 4 | 7–8 | 504 | 3 | (168,196,227) | (166,193,222) |

#### G pairs (20) — digit sequence `83243758425942567565`

| # | Row | Pair col | Char cols | Pair # | Digit | Letter RGB | Digit RGB |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 24 | 47–48 | 24 | 8 | (167,194,223) | (168,194,225) |
| 2 | 2 | 25 | 49–50 | 50 | 3 | (168,193,226) | (167,192,222) |
| 3 | 4 | 1 | 1–2 | 76 | 2 | (168,194,224) | (169,192,222) |
| 4 | 5 | 2 | 3–4 | 102 | 4 | (166,193,226) | (170,192,225) |
| 5 | 6 | 3 | 5–6 | 128 | 3 | (165,193,226) | (168,192,224) |
| 6 | 7 | 4 | 7–8 | 154 | 7 | (165,195,228) | (166,196,232) |
| 7 | 8 | 5 | 9–10 | 180 | 5 | (164,194,224) | (167,194,227) |
| 8 | 9 | 6 | 11–12 | 206 | 8 | (168,194,224) | (168,194,225) |
| 9 | 10 | 7 | 13–14 | 232 | 4 | (167,193,228) | (166,193,224) |
| 10 | 11 | 8 | 15–16 | 258 | 2 | (166,194,229) | (170,193,222) |
| 11 | 12 | 9 | 17–18 | 284 | 5 | (164,192,226) | (168,194,230) |
| 12 | 13 | 10 | 19–20 | 310 | 9 | (165,194,228) | (165,194,227) |
| 13 | 14 | 11 | 21–22 | 336 | 4 | (167,194,228) | (166,193,223) |
| 14 | 15 | 12 | 23–24 | 362 | 2 | (164,193,227) | (170,192,224) |
| 15 | 16 | 13 | 25–26 | 388 | 5 | (167,192,228) | (169,196,227) |
| 16 | 17 | 14 | 27–28 | 414 | 6 | (166,194,223) | (167,192,223) |
| 17 | 18 | 15 | 29–30 | 440 | 7 | (168,194,225) | (167,195,227) |
| 18 | 19 | 16 | 31–32 | 466 | 5 | (165,195,226) | (171,194,225) |
| 19 | 20 | 17 | 33–34 | 492 | 6 | (165,194,226) | (165,193,226) |
| 20 | 21 | 18 | 35–36 | 518 | 5 | (165,194,226) | (166,196,230) |

### Digit-sequence structure tests

- **M digits:** `6 8 7 3 1 0 6 7 8 0 7 6 5 9 1 4 5 6 2 3`
  Sum 94, mean 4.7. All 10 digits occur (6×4, 7×3, 0/1/3/5/8×2, 2/4/9×1).
  Chi-square vs uniform = 4.0 (df 9) — unremarkable.
- **G digits:** `8 3 2 4 3 7 5 8 4 2 5 9 4 2 5 6 7 5 6 5`
  Sum 100, mean 5.0. No 0 and no 1 (5×5, 2/4×3, 3/6/7/8×2, 9×1).
  Chi-square vs uniform = 10.0 (df 9) — unremarkable overall; the missing
  0/1 pair alone has probability 0.8^20 ≈ 1.2% under uniform digits, but
  with 26 letters to cherry-pick from that is not strong evidence.
  (Baseline from the template pass: all 525 grid digits have mean 4.34 and
  counts 43–61 per digit, so `M`/`G` means are within noise of the grid.)
- **Interleaved blue digits in reading order** (M,G,M,G,…):
  `6883723413076578840275695492154657652635` (40 digits).
  As per-cycle two-digit numbers M_iG_i:
  68, 83, 72, 34, **13, 07**, 65, 78, 84, 02, 75, 69, 54, 92, 15, 46, 57,
  65, 26, 35. Cycles 5–6 read `13, 07` — exactly M=13, G=7. Recorded
  because the seat asked, but flagged as **likely coincidence**: it is a
  post-hoc pattern in one of many possible groupings, and no other cycle
  pair encodes anything recognisable (26 also appears, at cycle 19).
- **Ascending/repeated:** neither sequence is monotonic or periodic; no
  digit repeats adjacently in either; longest repeated substring is
  trivial (e.g. `65` in G). Differences M: +2,−1,−4,−2,−1,+6,+1,+1,−8,+7,
  −1,−1,+4,−8,+3,+1,+1,−4,+1 — no constant step. G differences likewise
  irregular. M_i+G_i per cycle: 14,11,9,7,4,7,11,15,12,2,12,15,9,11,6,10,
  12,11,8,8 — no constant sum. M_i−G_i also irregular.
- **A1Z26:** single digits give M → `FHGCA0FGH0GFEIADEFBC`,
  G → `HCBDCGEHDBEIDBEFGEFE` — gibberish, and M contains 0 (no letter).
  Two-digit chunks (M: 68,73,10,67,80,76,59,14,56,23;
  G: 83,24,37,58,42,59,42,56,75,65) mostly exceed 26; mod-26 reductions
  (M: 16,21,10,15,2,24,7,14,4,23; G: 5,24,11,6,16,7,16,4,23,13) also
  spell nothing.
- **As numbers:** neither 20-digit string is obviously structured
  (no repeated blocks, no ascending runs beyond chance).

### Why M and G?

No explanation is proven; candidates, all speculative:

- **Initials:** G fits "Gemfinder", but M fits nothing in the post
  (author handle, token `9vw04`, address). Weak.
- **Mg (magnesium):** the pair spells the element symbol Mg (atomic
  number 12) if case is ignored. Nothing else in the hints points at
  chemistry; and the other special letters N (nitrogen) and O (oxygen)
  are also element symbols, which cuts both ways — the special set
  {G, M, N, O} is not a clean chemical set (G is not an element).
- **13 and 7:** M=13, G=7; sum 20, difference 6, product 91. In the grid's
  own cycle they sit at positions 10 and 24 (14 apart forward M→G, 12
  apart G→M). The `13, 07` digit coincidence above is the only place
  13/7 surfaces in the data, and it looks like chance.
- **"MG" as a unit:** the strongest structural fact is not the letters'
  meanings but that they *share* a colour while N and O each stand alone.
  Whatever the colour code is, it groups M with G. Any theory of the
  colours must explain the full partition
  {M,G}=blue, {N}=lavender, {O}=grey, rest=white/pink — e.g. a property
  that M and G share and N/O have distinct values of. No such property was
  found in this seat (Base58 membership does not do it: M, G, N are all in
  Base58, only O is excluded — that explains O alone, not the rest).

## Candidates checked

0. No WIF/hex candidates were generated or tested in this seat.

## Hits

0.

## Verdict

Blue is a clean, exact marker class: all 40 blue pairs are `M` or `G`
(20 each, both characters blue, identical shade), and no other letter is
blue. The attached digit sequences — M: `68731067807659145623`,
G: `83243758425942567565` — show no convincing internal structure:
not monotonic, not periodic, no A1Z26 message, distributions consistent
with the grid's overall digit distribution. The one curiosity (`13, 07`
as consecutive per-cycle M_iG_i numbers) is most likely coincidence.
If blue matters, it is more likely as a *position/marker* signal
(which pairs to read, skip intervals of 26 pairs / 52 chars, or a
grouping cue) than as a self-contained digit message. Why M pairs with G
remains unexplained; initials and Mg readings are unsupported.

## Next step

Hand the two sequences and the colour partition to whoever owns the
N-lavender / O-grey seats and the skip-cipher seat: test blue pairs as
*indices* (e.g. read every 26th pair, or use M/G digits as skip lengths
into the full sequence) rather than as a message, and look for a single
property explaining {M,G} vs {N} vs {O} vs the rest. Do not build
candidates from the digit strings alone without such a rule.
