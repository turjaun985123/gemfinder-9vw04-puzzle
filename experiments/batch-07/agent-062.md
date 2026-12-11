# Agent 062 — Other colours as maps too? (controls for grey)

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
No oracle check was run. No output is WIF-shaped (all 20 or 80 chars,
uppercase/digits), so no masking was triggered.

## Hypothesis

The author (2026-12-11, `sources/gemfinderofx-2026-12-11.md`) singled
out the grey (`O`) numbers as "a map". This seat is the control: if
batch 06's cleanest grey-map mechanisms are run unchanged on the blue
`M`/`G` and lavender `N` digit sequences, do they score worse than
grey on token fragments and Base58 cleanliness? If grey is uniquely
the map, it should stand out; if the controls score the same or
better, those scores are generic artefacts of the mechanisms and
cannot be used as evidence for any colour — grey's specialness would
then rest on the author's word alone, not on output quality.
Also tested: one combined 80-digit map (all four colours).

Sequences (verified character-for-character against `data/grid.txt`,
reading order, 20 pairs each):

- M (blue):     `68731067807659145623` (sum 94, mean 4.7, all 10 digits)
- G (blue):     `83243758425942567565` (sum 100, mean 5.0, no 0/1)
- N (lavender): `89348895941534286895` (sum 118, mean 5.9, no 0/7)
- O (grey):     `10219675314392290314` (sum 72, mean 3.6, no 8)

## Method

Four batch-06 mechanisms, two pre-declared variants each, applied
identically to each colour anchored at its own pairs (8 outputs of
20 chars per colour, 32 total). No variant was added or dropped after
seeing scores.

1. **Row-index** (051): `C-L0` = character at 0-based column `d` of
   the pair's own row; `C-R0` = character at column `49-d` (mirror).
2. **Offset** (052): letter of the pair at flat pair index `+d` /
   `-d` from the anchor pair. All 160 targets are in bounds for every
   colour, so no wrap/drop convention is needed.
3. **Cycle-select** (057): `cycle[d]` and `cycle[d-1]` into the fixed
   letter cycle `TUVWYZROBMJKHLXQNPACDEFGIS`.
4. **Sort** (053): stable ascending sort by digit, applied to (a) the
   colour's own digits and (b) a common fixed target, the first 20
   cycle letters, so all four colours permute the same string.

Scoring, fixed in advance: Base58-clean count (excludes `0 O I l`),
and token bigrams = overlapping occurrences of `9V`, `VW`, `W0`, `04`
(case-insensitive; grid has no lowercase) — the length-2 substrings
of `9vw04`. Longest token substring was also recorded; it never
exceeded 2 anywhere below, so it is not tabulated per row.

Combined 80-digit map: digits concatenated `M+G+N+O`
(`6873…0314`, sum 384), mechanisms applied per colour and outputs
concatenated (80 chars); plus a true 80-position stable sort of the
combined digits; plus an occurrence-interleaved ordering
(`M_i G_i N_i O_i`) as an ordering-sensitivity check.

## Evidence

### Score table — Base58-clean /20 and token bigrams, per variant

| Mechanism | M (blue) | G (blue) | N (lavender) | O (grey) |
|---|---|---|---|---|
| row `C-L0` | 18, **1** | 15, 0 | 19, 0 | 19, 0 |
| row `C-R0` | 18, 0 | 19, 0 | 20, 0 | 19, 0 |
| offset `+d` | 20, 0 | 20, **2** | 15, 0 | 18, 0 |
| offset `-d` | 19, **1** | 20, 0 | 16, 0 | 15, 0 |
| `cycle[d]` | 17, **1** | 18, 0 | 20, 0 | 19, 0 |
| `cycle[d-1]` | 18, 0 | 18, 0 | 15, **2** | 20, 0 |
| sort own digits | 18, 0 | 20, 0 | 20, 0 | 18, 0 |
| sort cycle-20 | 19, 0 | 19, 0 | 19, 0 | 19, 0 |
| **total (160 chars)** | **147 (91.9%), 3** | **149 (93.1%), 2** | **144 (90.0%), 2** | **147 (91.9%), 0** |

Grey is **last** on token bigrams (0 across all 8 variants) and tied
second on Base58. Every control colour produces isolated `VW`
bigrams somewhere; grey produces none under these variants. (Grey's
batch-06 `WV` sightings are the reversed bigram and were not counted
here — counting them would still leave grey mid-pack, not ahead.)

### Outputs (for reproducibility)

```
M row-L0  WW086EG1FP3A570L1KB4   G row-L0  Y4II073FCP81QL6L40J0
M row-R0  67CDD15X77K2JOJ9Z05W   G row-R0  3F39AQQ752KB91O6YY7V
M off+d   QPNHJMQNPMNQXAJLXQKH   G off+d   ZTSUTYVZUSVRUSVWYVWV
M off-d   WUVRBMWVUMVWYTBZYWOR   G off-d   QDECDNAQCEAXCEAPNAPA
M cyc[d]  RBOWUTROBTORZMUYZRVW   G cyc[d]  BWVYWOZBYVZMYVZROZRZ
M cyc[d-1]ZORVTSZROSRZYBTWYZUV   G cyc[d-1]OVUWVRYOWUYBWUYZRYZY
M sort-dig00112334556666777889   G sort-dig22233444555556677889
M sort-cycZMYXAWCQHNTRKPVOJUBL   G sort-cycVMLUYWBHRJXPCQAZNTOK

N row-L0  Y39STS436A658XHXHH30   O row-L0  9SS21I7376A11XL8J21B
N row-R0  3CE584XQH5LJJ42712UV   O row-R0  I39EN8QQQQ5HB31Z9RZ2
N off+d   ISCDIISESDPECDAIFISE   O off+d   BOMBNLXHJBKJNMMNOJBK
N off-d   BOLHBBOKOHQKLHXBJBOK   O off-d   ROZRIUTVYRWYIZZIOYRW
N cyc[d]  BMWYBBMZMYUZWYVBRBMZ   O cyc[d]  UTVUMROZWUYWMVVMTWUY
N cyc[d-1]OBVWOOBYBWTYVWUOZOBY   O cyc[d-1]TSUTBZRYVTWVBUUBSVTW
N sort-dig12334445556888889999   O sort-dig00111122233344567999
N sort-cycJXVHWMLOKCNTYZQPURBA   O sort-cycUNTWMAVLXBKPJCOZRYHQ
```

Why the controls' `VW`s are artefacts, not signal: offset and
cycle-select outputs are letters of the fixed cycle at positions
driven by `d`, and the cycle itself contains `…TUVW…`, so `VW`
appears whenever consecutive digits land on cycle indices 2,3 (or the
equivalent offset step). It is a property of the mechanism + digit
adjacencies, available to any colour. Likewise Base58 ≈ 90–93% is
the chance level for grid letters/digits (24/26 letters and 9/10
digits are Base58-clean), so no colour's score needs explaining.

Digit-distribution differences are also unremarkable: each colour
misses 0–2 digit values, and the means (3.6–5.9) span what four
20-digit samples do by chance. Grey having the lowest mean is the
only mild outlier, and it works *against* grey in cycle-select
(small `d` → head-of-cycle letters, but no `VW` adjacency resulted).

### Combined 80-digit map

| Variant (80 chars) | Base58 /80 | Token bigrams |
|---|---|---|
| row `C-L0` (M+G+N+O concat) | 71 | 1 |
| row `C-R0` | 76 | 0 |
| offset `+d` | 73 | 2 |
| offset `-d` | 70 | 1 |
| `cycle[d]` | 74 | 1 |
| `cycle[d-1]` | 71 | 2 |
| true 80-sort of combined digits | 76 | 0 |
| interleaved row `C-L0` / `C-R0` | 71 / 76 | 0 / 0 |
| interleaved offset `+d` / `-d` | 73 / 70 | 0 / 0 |
| interleaved `cycle[d]` / `cycle[d-1]` | 74 / 71 | 2 / 1 |

Longest token substring is still 2. Interleaving destroys the offset
bigrams and creates cycle bigrams — adjacency scores move with the
arbitrary ordering choice, confirming they carry no information.
The 80-sort is trivially the sorted digit multiset
(`00001111111…99999999`, 76/80 only because four `0`s occur).
Nothing at 80 chars is closer to WIF shape (51/52) or the 36-char
mask than the 20-char outputs were.

## Candidates checked

0. No candidate was constructed or oracle-checked.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Under batch 06's cleanest mechanisms, **grey is not special — the
scores are generic**. Blue and lavender controls match or beat grey
on both pre-declared metrics (token bigrams: M 3, G 2, N 2, grey 0;
Base58: 90.0–93.1% for all, grey tied mid-pack), and the combined
80-digit map adds nothing. This does not contradict the author —
grey may still be the intended map — but it kills a whole style of
argument: an isolated `VW`, a Base58-clean-ish output, or a
"nice-looking" fragment from any of these mechanisms is expected
noise for *every* colour and must never be reported as progress.
Any future grey-map claim needs a score the controls cannot reach
(e.g. token substring ≥3, or a length/charset the mechanism cannot
produce generically), judged against M/G/N run through the identical
pipeline, per agent 060's control requirement.

## Next

- Apply this control table as the null for batch-07 grey mechanisms:
  a new mechanism should be run on M/G/N in the same seat, and only
  a grey score outside the control range counts as evidence.
- If a mechanism's target is non-grid (post text, address, cycle),
  the same control logic applies with M/G/N digits substituted.
- Do not pursue blue/lavender as rival maps on this evidence: their
  wins are mechanism artefacts, and the author named grey.
