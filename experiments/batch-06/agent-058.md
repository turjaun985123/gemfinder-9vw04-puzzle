# Agent 058 — Grey digits select/order the other colour sequences

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was run;
nothing below is WIF-shaped, and no candidate is proposed.

## Hypothesis

Per the 2026-12-11 author hint (`sources/gemfinderofx-2026-12-11.md`):
"Those grey numbers aren't shift instructions — they're a map. They tell
you which characters to take, and in what order." This seat tests the
narrow reading where the map's *target* is the other special-colour
digit sequences, all length 20, verified character-for-character
against `data/grid.txt` (reading order, pairs):

- M (blue):     `68731067807659145623`
- G (blue):     `83243758425942567565`
- N (lavender): `89348895941534286895`
- O (grey):     `10219675314392290314`

Three mechanisms: (A) each grey digit `d` indexes a position in M/G/N;
(B) grey digits define a sort order that permutes M/G/N; (C) each grey
digit selects *which* colour sequence supplies the next character
(e.g. `d mod 3` over M/G/N, `d mod 4` including O).

## Method

Pure offline string transforms of the four sequences above; lengths
20 (one sequence), 40 (letter+digit pairs, or two sequences), 60
(M+G+N), 80 (M+G+N+O) considered. No oracle, no key derivation.

## Evidence

### Structural facts that constrain every variant

- Equal length 20 is **not** designed alignment evidence: 525 pairs =
  20×26 + 5 over the fixed 26-letter cycle (Batch 01), so every letter
  except the first five occurs exactly 20 times automatically. The
  i-th M, i-th G, i-th N and i-th O are at unrelated grid positions;
  aligning them by occurrence index is an assumption, not a given.
- Grey digits use only 9 distinct values — `8` never occurs;
  multiplicities: 1×4, 2×3, 3×3, 9×3, 0×2, 4×2, 5, 6, 7. Any
  selection-with-replacement therefore repeats some characters and
  never touches others; any sort has large tie groups.

### (A) Digit-as-index: half the target is unreachable

`S[d]` (0-based) or `S[d-1]` (1-based, 0 wrapping) into a 20-long
sequence only ever addresses positions 0–9 (or 19, 0–8). Positions
10–19 of M/G/N — half the supposed payload — are dead under every
single-digit indexing, and since `8` is absent from grey, even
position 8 is never selected 0-based. Illustrative 20-digit outputs
(0-based): M→`86780670381307706381`, G→`38232587433422228433`,
N→`98394958498443348498`; concatenating the three gives 60 digits,
adding grey-indexed-into-itself gives 80 — but all inherit the
dead-half flaw. Repairing it needs digit *pairs* (10 two-digit
addresses 10,21,96,75,31,43,92,29,03,14; mod 20 or into a 60-long
concatenation, where 96/75/92 overflow) — a different hypothesis
than "digit indexes sequence", with its own arbitrary mod choice.

### (B) Digit-as-sort-key: clean lengths, arbitrary ties

Stable-sorting positions 0–19 by grey digit gives one permutation
applied to each sequence, e.g. M→`85630279186673706154`,
G→`37842622549555875346`, N→`96844934295815589838` (60 concatenated;
80 with O itself). This uses every position exactly once — the only
variant here that does — but: (i) tie groups (four 1s, three 2s/3s/9s…)
make the order inside each group pure convention (stable reading
order assumed above; descending order gives different strings);
(ii) a permutation preserves each sequence's digit multiset, so it
adds no selection — "which characters to take" is unanswered, all
are taken; (iii) nothing picks ascending over descending.

### (C) Digit-selects-colour: ordering of colours is free

`d mod 3` over (M,G,N) taking the character at the same occurrence
index gives `88341055825654245665` (picks GMNGMMGNMGGMMNNMMMGG —
M-heavy because grey digits ≡0 mod 3 are common); with a per-colour
advancing pointer instead, `86838729343103467875`. `d mod 4` over
(M,G,N,O) similarly gives a 20-digit string but is circular — grey
selecting grey as data. Every variant multiplies free choices:
colour order (alphabetical G,M,N,O vs cycle order O,M,N,G vs
blue/lavender/grey), same-index vs advancing pointer, mod 3 vs 4.
Nothing in the hint fixes any of them, so the family is unfalsifiable
as stated: 6–24 colour orders × pointer rules × index bases.

### Length / alphabet mismatch (all variants)

Outputs are digit-only strings of length 20/40/60/80. None is 51/52
chars, none contains letters, and several contain `0`, which Base58
excludes. So even a "correct" variant here can only be intermediate
numeric material (indices into something else, or a number), never
the WIF itself — an extra, unspecified stage is always required.
40 arises only by re-attaching letters (which letters? the grey O's?
the source letter?) and 52 by repeating/mirroring the 20-step map
(20+20+12, or mirror-doubled 40+12) — again unspecified.

### Why grey, and not blue or lavender?

- **Author fiat is the only hard evidence**: the 2026-12-11 hint
  names grey explicitly and denies the shift reading. Without it,
  nothing in the grid privileges grey as selector.
- Blue is a poor selector candidate structurally: it spans two
  letters (M and G, 40 pairs), so "the blue sequence" is ambiguous
  between two 20-long sequences or one interleaved 40-long one.
- Lavender (N) is *not* structurally distinguishable from grey:
  single letter, 20 pairs, unique colour. A priori N could be the
  map and O the data. Two soft asymmetries favour grey: the letter
  O is confusable with digit 0 (the `R4O1`/`R401` trap noted in the
  hint file, rhyming with the `9vw04` zero and "not taking things at
  face value"), and grey is the achromatic colour — a natural
  "legend/metadata" channel against coloured data. Both are
  post-hoc; the hint, not the grid, does the privileging. That
  leaves lavender's role unexplained by this seat: if grey is the
  map, N is presumably data alongside blue, but why N alone gets
  its own colour while M/G share one is still open (Batch 01's
  joint {G,M,N,O} question).

## Candidates

0 proposed, 0 checked. The digit strings above are illustrative
transform outputs demonstrating the flaws, not candidates.

## Verdict

**Weak / underdetermined.** Digit-as-index into M/G/N is actively
damaged (half of each sequence unreachable, position 8 never
selected). Sort-order and colour-selection variants are mechanically
possible but each carries arbitrary conventions (tie-breaking,
direction, colour order, pointer rule) that the hint does not fix,
and all outputs need an unspecified extra stage to reach a 51/52-char
Base58 WIF. The grey-as-map reading itself rests on the author's
explicit statement; within this seat's target choice (other colour
sequences), no variant stands out as *the* intended one. A map into
grid positions/pairs/rows-columns — where a digit 0–9 could address
a row, column, or offset without a dead half — fits the hint's
wording better than a map into these three sequences.

## Next

- Test grey digits as addresses into the full grid (row/column/pair
  offsets, cumulative-skip walks), where 0–9 has no unreachable half.
- If sequence-targeting is retained, only the sort-order variant
  (B) is worth carrying, and only with a tie-breaking rule sourced
  from elsewhere (e.g. mirror doubling to break ties).
- Resolve lavender's role: any final theory must explain why N has
  a unique colour if it is merely data like blue.
