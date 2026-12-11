# Agent 064 — Colour -> case mapping under grey-map extraction

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was run;
no WIF-shaped string is produced or quoted below.

## Hypothesis

The grid is all-uppercase and the token `9vw04` has lowercase `v`,`w`
(PUZZLE.md contradiction 4). Maybe colour supplies the missing case
bit: a letter's pair colour decides upper vs lower when the grey map
("which characters to take, and in what order", 2026-12-11) extracts
characters. Variants tested, as subsets of the four letter-colour
classes lowercased (all 16 subsets, so every named variant is inside):

- special = lowercase: blue `M,G` + lavender `N` + grey `O` lower,
  white upper, pink digit unchanged (digits have no case).
- single-colour = lowercase: blue only, lavender only, or grey only
  (grey = dimmest = "small" case, the "small overlooked thing").
- coloured = lowercase: blue + lavender (`M,G,N`), grey/white upper.
- inverse: white = lowercase (equivalently: pink digit signals its
  white letter is lower; monochrome special pairs stay upper).
- white + grey, all-lower, none, and the remaining subsets.

## Method

Colour census from Batch 01 (agent 002), re-derived from
`data/grid.txt` pair letters: 525 pairs = 445 white-letter/pink-digit,
40 blue (`M`,`G` x20 each), 20 lavender (`N`), 20 grey (`O`).
Colour is a pure function of the letter (525/525), so colour->case is
exactly a letter-set->case map and adds zero bits beyond letter
identity; for a digit-only extraction output the digit's colour is
its pair letter's colour and is not recoverable from the digit, and
case does not apply to digits at all.

Applied all 16 subset maps to whole-grid readings (row-major,
reversed, column-major both ways, letters-only, digit-first pairs)
and scanned every 52-char window for Base58 cleanliness and for
`9vw04` / `9vwo4` / `vw`. Compared lowercase counts against WIF
statistics: Base58 has 9 digits, 24 uppercase (no `I`,`O`), 25
lowercase (no `l`), so a uniform 52-char WIF expects ~8.1 digits,
~21.5 upper, ~22.4 lower (sd of lower count ~3.6; prefix/checksum
constraints shift this only slightly).

## Evidence

### Lowercase proportions: no colour subset is near WIF-like

Letter-colour class shares of 525 letters: white 445 (84.8%), blue
40 (7.6%), lavender 20 (3.8%), grey 20 (3.8%). Every subset sum is
one of 0, 3.8, 7.6, 11.4, 15.2, 84.8, 88.6, 92.4, 96.2, 100% —
none near the ~43% of WIF characters (or ~51% of WIF letters) that
are lowercase. Concretely, for an unbiased extraction:

| Extraction shape | Map | Lower | Upper | Digit | WIF expects |
|---|---|---|---|---|---|
| 26 pairs = 52 chars | special lower | ~4.0 | ~22.0 | 26 | 22.4 / 21.5 / 8.1 |
| 26 pairs = 52 chars | white lower | ~22.0 | ~4.0 | 26 | 22.4 / 21.5 / 8.1 |
| 26 pairs = 52 chars | blue / lav / grey only | ~2.0 / 1.0 / 1.0 | rest | 26 | — |
| 52 letters only | special lower | ~7.9 | ~44.1 | 0 | 22.4 / 21.5 / 8.1 |
| 52 letters only | white lower | ~44.1 | ~7.9 | 0 | 22.4 / 21.5 / 8.1 |

Special-lower in pair shape is ~5.2 sd below the WIF lower count;
white-lower matches the lower count only by swapping upper and
digit counts (26 digits vs ~8 expected is ~6.9 sd out — the
alternating letter/digit grid shape is itself WIF-unlike, whatever
the case map). Single-colour maps are worse. Reaching ~43% lower
under special-lower needs the grey-map extraction to select special
pairs at ~43% vs their 15.2% base rate (2.8x enrichment); under
white-lower it needs special pairs at ~57%. No Batch 06 grey-map
mechanism showed such enrichment, and most of its outputs were
20-char digit-only strings where case never applies.

### Alphabet restriction: lowercase letters would be only {g,m,n,o}

Because colour = letter, special-lower means the only lowercase
letters that can ever appear are `g,m,n,o` (blue/lavender/grey-only
maps: subsets of that). A real WIF has ~22 lowercase positions over
a 25-letter lowercase alphabet; all of them landing in a 4-letter
set has probability ~(4/25)^22 ~ 3e-18 under uniformity. Inverse
white-lower restricts uppercase to `G,M,N,O` — `O` is not even
Base58 — probability ~(3/24)^21 ~ 1e-19 for the ~21 upper
positions, and it never produces lowercase `g,m,n,o` (~2% on its
own). So colour->case cannot be the *final* case layer of a literal
grid-letter extraction; it could only survive if a later
letter-changing transform (position-varying shift, substitution)
diversifies the letters after case is assigned, and even then the
proportion mismatch above remains.

### Token test: `v`,`w` are white letters

`V` and `W` occur 21 times each, always white/pink. Special-lower,
blue-only, lavender-only, grey-only and coloured-lower therefore
render every grid `V,W` uppercase — they can never yield the
token's lowercase `vw` from grid letters. Only maps that lowercase
white (white-lower, white+grey, all-lower, etc.) produce `vw`, and
indeed letters-only white-lower contains `vw` 21 times (the `V,W`
adjacency is forced by the letter cycle). But those are exactly the
maps with 85-100% lowercase and the uppercase-alphabet restriction
above. No map gives both token case and WIF-like case statistics.

No reading contains `9vw04` or `9vwo4` under any of the 16 maps, in
any stream tested. This is partly structural: the grid alternates
letter/digit, so digit-letter-letter-digit-digit cannot occur
contiguously; a grey-map extraction would have to assemble it
non-contiguously, and case mapping alone does not assemble anything.
Nearest constructed fragment (preceding digit + `V` + `W` + the two
pair digits, white-lower): `3vw04` occurs once, `9vw52` once —
never `9vw04`.

### Base58-clean 52: none in whole-grid readings, under any map

Case mapping interacts with Base58 exclusions asymmetrically:
lowercasing `O`->`o` and `I`->`i` rescues them, but lowercasing
`L`->`l` creates an invalid character, and digit `0` (52 in the
grid) is unrescuable. White contains both `I` and `L`, so white is
Base58-dirty in either case; special-lower/white-upper is the
validity-optimal colour map (only `I` and `0` remain invalid).
Even so: zero Base58-clean 52-char windows in every stream x every
one of the 16 maps. Longest Base58-clean run anywhere is 45
(column-major, any map that lowercases grey, e.g. special-lower);
row-major best is 32 (white-lower/all-lower), and the longest
zero-free row-major run is 33. A non-contiguous grey-map extraction
could in principle skip `0`/`I` (Batch 06 agent 055 already found
rare all-Base58 extended walks with no case layer), so this kills
colour->case as a *sufficient* mechanism, not extraction itself —
but adding special-lower to an already-clean extraction only
lowercases its `G,M,N,O` letters (~15% of letters), leaving a case
profile no real WIF has.

One point in special-lower's favour, for completeness: a compressed
WIF starts `K`/`L`, both white letters, so special-lower keeps the
prefix uppercase while white-lower would give `k`/`l` (`l` invalid).
That is a 1-character argument against a ~22-character deficit.

## Candidates

0 proposed, 0 checked. Nothing above is WIF-shaped; nothing needed
masking.

## Verdict

**Dead as the case mechanism.** Colour is a function of letter, so
colour->case only ever lowercases a fixed letter set: either
{g,m,n,o} at 15.2% of letters (never the token's `v,w`, lowercase
count ~5 sd low, 4-letter lowercase alphabet) or the 22 white
letters at 84.8% (token case OK, but uppercase collapses to
{G,M,N,O} and `L`->`l` breaks Base58). No subset of colour classes
lands near WIF lowercase statistics, no whole-grid reading under
any map contains `9vw04`/`9vwo4` or a Base58-clean 52 window
(longest clean run 45). Colour's role, if any, remains
marking/emphasis of {M,G,N,O} (Batch 01), not case.

## Next

- If a future extraction produces a candidate letter sequence,
  check its case profile against the table above before promoting:
  a colour-case layer predicts lower in {g,m,n,o} only — one
  lowercase letter outside that set falsifies special-lower, one
  uppercase outside {G,M,N,O} falsifies white-lower.
- The lowercase source must be sought outside colour: e.g. digit
  parity/value of the pair, position in cycle, or a transform that
  changes letters after extraction. Any such proposal should be
  required to hit ~43% lowercase and to lowercase `V,W` specifically.
