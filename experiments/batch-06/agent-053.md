# Agent 053 — Grey digits as an order permutation (stable sort)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No oracle checking locally; no WIF-shaped output was produced
(nothing below needs masking — all outputs are 20 or 40 chars,
uppercase/digits, several containing Base58-excluded `0`/`O`/`I`).

## Hypothesis

Author (2026-12-11): grey numbers "tell you which characters to
take, and in what order." This seat tests only the *order* half in
its most literal form: the 20 grey digits
`10219675314392290314` (agent-008) are a sort key over some
20-element set — take the set's elements grouped by digit,
ascending or descending, ties in original (stable) order — the
classic columnar-transposition-key reading.

## Method

Pure computation over `data/grid.txt` (21x50, 525 pairs) and the
grey digit sequence. For each candidate 20-set: `asc_take` /
`desc_take` (output[i] = input[order[i]]) and the inverse
`asc_place` / `desc_place` (input[i] placed at position order[i]),
since "in what order" does not fix direction. Also: the same
permutation applied to 20 pair-units (40 chars), and chunked
(20-char blocks) over the whole flat/letter/digit streams,
scanning for `9vw04`/`VW04`. No builds, tests, keys, or oracle.

## Evidence

### The permutation is only partial/grouped

Counts: 0:2, 1:4, 2:3, 3:3, 4:2, 5:1, 6:1, 7:1, **8:0**, 9:3.
Only 9 distinct values for 20 positions, so this is not a true
permutation: it fixes 9 groups (sizes 2,4,3,3,2,1,1,1,3) and
their relative order, but says nothing within a group. Only the
5, 6, 7 singletons are fully placed. If the tie-break is not
"stable/reading order", there are 2!·4!·3!·3!·2!·3! = 20,736
(~14.3 bits) orderings consistent with the digits. Stable sort
is a convention imported by us, not stated by the author.

Groups (0-based positions in the grey sequence):
0:[1,16] 1:[0,3,9,18] 2:[2,13,14] 3:[8,11,17] 4:[10,19]
5:[7] 6:[5] 7:[6] 8:[] 9:[4,12,15]

- asc order (0-based):  `1 16 0 3 9 18 2 13 14 8 11 17 10 19 7 5 6 4 12 15`
- desc order (stable):  `4 12 15 6 5 7 10 19 8 11 17 2 13 14 0 3 9 18 1 16`
- Note desc-stable ≠ reverse(asc): reversing also flips ties
  (reverse-asc = `15 12 4 6 5 7 19 10 17 11 8 14 13 2 18 9 3 0 16 1`).
  "Descending" is therefore itself two different orderings.
- The missing 8 means one group is empty: under a 0–9 columnar
  reading, column 8 simply never fires — possible, but a designed
  20-position key would more naturally use each rank ~twice with
  a stated tie-break, or distinct ranks.

### Applied to candidate 20-sets (single chars)

Degenerate first: the pair before every `O` is always `R` and
after always `B` (fixed letter cycle), and `M`/`G`/`N`/`O` letter
sets are constant — permuting them yields `RRR…`, `BBB…`, etc.
Only their *digits* (each colour class has exactly 20) vary.

| Set (input, reading order) | asc_take | desc_take |
|---|---|---|
| O digits `10219675314392290314` | `00111122233344567999` | `99976544333222111100` |
| prev-pair (R) digits `47653128646074653786` | `73454864660766812375` | `37521866607646454873` |
| next-pair (B) digits `94104542131936429240` | `49903416419210254432` | `43245210192164903449` |
| M digits `68731067807659145623` | `85630279186673706154` | `15460773866791630285` |
| G digits `83243758425942567565` | `37842622549555875346` | `34657855495225842637` |
| N digits `89348895941534286895` | `96844934295815589838` | `83898515958342844996` |
| coloured pairs, first 20 letters `OMNGOMNGOMNGOMNGOMNG` | `MOOGMNNMNOGMNGGMNOOG` | `OOGNMGNGOGMNMNOGMNMO` |
| coloured pairs, first 20 digits `16880893273213449183` | `69187883422133389014` | `01498333221834187869` |
| coloured pairs, last 20 digits `94860567368512964355` | `44966582935385756016` | `01665785353829966544` |
| row-start letters, 20 O-rows `TSIGFEDCAPNQXLHKJMOR` | `SJTGPOILHAQMNRCEDFXK` | `FXKDECNRAQMILHTGPOSJ` |
| row-start digits, 20 O-rows `90126758264634001516` | `01926114026546875630` | `63057846265140926101` |
| row-end letters, 20 O-rows `IGFEDCAPNQXLHKJMBOZY` | `GBIEQZFKJNLOXYPCADHM` | `DHMACPXYNLOFKJIEQZGB` |
| row-start letters, rows 1–20 `TSIGFEDCAPNQXLHKJMBO` | `SJTGPBILHAQMNOCEDFXK` | `FXKDECNOAQMILHTGPBSJ` |
| first 20 chars `T9U3V8W2Y0Z5R4O1B9M6` | `9BT30MU4OY59Z628WVR1` | `VR1W82Z6Y59U4OT30M9B` |
| first 20 letters (= cycle first 20) `TUVWYZROBMJKHLXQNPAC` | `UNTWMAVLXBKPJCOZRYHQ` | `YHQRZOJCBKPVLXTWMAUN` |
| first 20 digits `93820541962703158749` | `38926483197729154005` | `00545129977831926438` |
| last 20 letters `KHLXQNPACDEFGISTUVWY` | `HUKXDWLISCFVEYANPQGT` | `QGTPNAEYCFVLISKXDWHU` |
| last 20 digits `27406581936257403286` | `73203847492266158650` | `65085166922474203873` |
| cycle last 20 `ROBMJKHLXQNPACDEFGIS` | `OFRMQIBCDXPGNSLKHJAE` | `JAEHKLNSXPGBCDRMQIOF` |
| alphabet A–T | `BQADJSCNOILRKTHFGEMP` | `EMPGFHKTILRCNOADJSBQ` |
| alphabet G–Z | `HWGJPYITUORXQZNLMKSV` | `KSVMLNQZORXITUGJPYHW` |

Inverse (`place`) direction was computed for every set too;
e.g. first-20-letters asc_place `VTRWPQNXMYHJAOBCUKZL`,
row-start-letters asc_place `ITDGMKJHPFXNOCARSQEL`,
M-digits asc_place `76636451015727838609`. No direction of any
set produced readable text, a `9vw04`/`VW04` fragment, or
anything WIF-shaped. Sorting the grey digits themselves is of
course just `00111122233344567999` — information-free.

### Applied to 20 pair-units (40 chars) and chunked streams

Pair-unit examples (asc_take): O pairs →
`O0O0O1O1O1O1O2O2O2O3O3O3O4O4O5O6O7O9O9O9` (trivially sorted);
M pairs → `M8M5M6M3M0M2M7M9M1M8M6M6M7M3M7M0M6M1M5M4`;
coloured first 20 → `M6O9O1G8M7N8N8M3N4O2G2M1N3G3G3M8N9O0O1G4`;
row-start pairs (O-rows) → `S0J1T9G2P6O1I1L4H0A2Q6M5N4R6C8E7D5F6X3K0`;
first 20 pairs → `U3N8T9W2M6A4V8L3X1B9K7P7J2C9O1Z5R4Y0H0Q5`.
40 chars matches neither the 36-char mask nor a 51/52-char WIF,
and every pair-unit output is single-letter-dominated or
gibberish. Chunked 20-block transposition of the full flat
(52 blocks), letter (26) and digit (26) streams, asc and desc:
no `9vw04` (any case) and no `VW04` anywhere.

### Structural objections

1. Length: a 20-key permutes 20 things. Nothing natural here is
   20 long *and* key-like except the colour-class digit sets,
   whose outputs are bare digit strings with `0`s — at best an
   intermediate, never a WIF fragment as-is.
2. Permutation preserves the multiset: it cannot create the
   lowercase `v`/`w` of `9vw04`, remove `0`/`O`/`I`, or change
   length toward 51/52. Whatever set it orders still needs a
   further transform (case, substitution, expansion/mirroring).
3. Ties + missing 8: as a designed order key this is under-
   specified by 20,736 variants. Either the author intended
   groups (take all the 0s first, then all the 1s… — i.e. the
   digit is a *bucket*, and within-bucket order comes from
   somewhere else, e.g. grid position), or the digits are not
   a sort key at all.
4. One parsing that *does* give a true permutation: two-digit
   chunks `10 21 96 75 31 43 92 29 03 14` are all distinct,
   sorting to positions `8 0 9 1 7 4 5 3 6 2` (0-based) — a
   clean 10-permutation with no ties. Not tested here (outside
   this seat's single-digit brief); flagged for another seat.

## Candidates

0. No candidate keys constructed or checked; no oracle used.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Stable-sort-by-grey-digit is computable and the grouped orderings
above are exact, but on every natural 20-set (O-adjacent digits,
M/G/N/O colour-class digits, coloured-pair sequences, row
starts/ends, first/last 20 of chars/letters/digits, cycle and
alphabet windows), in both directions and both asc/desc, the
output is gibberish or bare digits — no readable text, no token
fragment, nothing WIF-shaped, and length/multiset arguments say
a further transform would still be required. The tie structure
(9 groups, no 8, 20,736 within-group variants) makes "sort key"
a weak reading unless within-group order is supplied by grid
geometry. This does not refute the author's map claim: the
*selection* half ("which characters to take") may identify a
20-set not guessed here, to which asc_take above applies
verbatim once known.

## Next

1. Selection seats: if a principled 20-character set emerges,
   apply asc_take first, then desc-stable, then the two `place`
   inverses — four orderings, no tie-brute-force (20,736 oracle
   checks would be unjustified without a set-level reason).
2. Test the two-digit-chunk permutation `8 0 9 1 7 4 5 3 6 2`
   over 10-sets (e.g. 10 rows/columns/pairs) — it is the only
   parsing of the grey digits that is a true permutation.
3. Bucket reading: digit = group label, within-group order from
   grid position (column, diagonal step) rather than reading
   order — check whether that yields a designed-looking order.
