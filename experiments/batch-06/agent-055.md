# Agent 055 — Grey digits as variable skip lengths (cumulative walk)

## Hypothesis

The 20 grey (`O`-pair) digits `10219675314392290314` are variable skip
lengths: starting somewhere in the grid, repeatedly advance by the next
grey digit (or digit+1, i.e. skip that many and take the next), take the
character landed on, and read the 20 taken characters in order. This
would unify the 2026-03-01 skip-cipher hint with the 2026-12-11 hint
("Those grey numbers aren't shift instructions — they're a map. They
tell you which characters to take, and in what order."). If 20 steps are
not the whole message, the digit sequence repeats (cyclically) to reach
36 (the author's mask length) or 51/52 (WIF length).

**Correction to the seat brief:** the grey digits sum to **72**, not 57
(1+0+2+1+9+6+7+5+3+1+4+3+9+2+2+9+0+3+1+4 = 72). All displacements
below use 72 (`d`) / 92 (`d+1`).

## Method

Streams built from `data/grid.txt` (21×50 = 1050 chars, row-major):

| Stream | Elements | Element |
|---|---|---|
| flat | 1050 | single character |
| pairs | 525 | letter+digit pair, taken whole |
| letters | 525 | letters only |
| digits | 525 | digits only |

Walk: `pos = (pos ± (d or d+1)) mod N`, then take `stream[pos]`, for
`d` = grey digits in reading order. Note the two `0` digits (steps 2
and 17): under `d` they re-take the same element (forced repeat in the
output); under `d+1` they advance by 1 (classic "skip d, take next").

Orientations: **fwd** (as read), **bwd** (subtract instead of add,
mod N), **mir** (each row reversed at element level — geometric mirror;
pair-internal letter/digit order preserved — then walked forward).

Start offsets (index in the unmirrored stream, applied numerically to
the mirrored stream too):

| Start | flat | pairs | letters | digits |
|---|---|---|---|---|
| 0 | 0 (`T`) | 0 (`T9`) | 0 (`T`) | 0 (`9`) |
| first `O` | 14 (`O`) | 7 (`O1`) | 7 (`O`) | 7 (`1`, digit of first `O` pair) |
| token `9` first occurrence | 1 | 0 | — | 0 |
| token `V` first occurrence | 4 | 2 | 2 | — |
| token `W` first occurrence | 6 | 3 | 3 | — |
| token `0` first occurrence | 9 | 4 | — | 4 |
| token `4` first occurrence | 13 | 6 | — | 6 |

That is 138 named walks per length (4 streams × 3 orientations ×
2 advance rules × applicable starts; a few starts coincide, e.g.
pairs/digits start 0 = token `9`). As a supplementary check, starts 6
and 31 (the token positions in the author's 36-char mask
`******9vw04********************9vw04`) were also run for the
substring/Base58 counts. Lengths checked: 20 steps (the map itself),
36, 51, 52 steps (cyclic repeat of the grey digits, position
continuing cumulatively — resetting the position each cycle would
just duplicate the first 20 outputs verbatim), 18/26 pair-steps
(= 36/52 characters), and a direction-flip-per-cycle variant at 52
steps. No oracle check was run; any 51/52-char all-Base58 output is
masked below.

Prefix offsets (position visited = start ± offset, mod N):

- `d`:   1, 1, 3, 4, 13, 19, 26, 31, 34, 35, 39, 42, 51, 53, 55, 64, 64, 67, 68, 72
- `d+1`: 2, 3, 6, 8, 18, 25, 33, 39, 43, 45, 50, 54, 64, 67, 70, 80, 81, 85, 87, 92

Total displacement over 20 steps is only 72/92 elements — 6.9%/8.8% of
the flat grid, 13.7%/17.5% of the 525-element streams. Even repeated
to 52 steps the walk travels just 186 (`d`) / 238 (`d+1`) elements
from its start. The walk is intensely local: it samples one small
neighbourhood of the grid, not the grid as a whole.

## Evidence

### Canonical walks (forward, starts 0 and first `O`)

Positions are element indices visited over the 20 steps; "extended"
continues the cyclic map to 52 characters (52 steps; 26 pair-steps).

| Stream/start | Rule | Positions (20) | Output (20) | Extended to 52 chars |
|---|---|---|---|---|
| flat 0 | d | 1,1,3,4,13,19,26,31,34,35,39,42,51,53,55,64,64,67,68,72 | `993V46L5P79E045RR0BJ` | `993V46L5P79E045RR0BJ113H97G9U08Z794NN6AD779F60O3K81Q` |
| flat 0 | d+1 | 2,3,6,8,18,25,33,39,43,45,50,54,64,67,70,80,81,85,87,92 | `U3WYM08962SUR0MX091D` | `U3WYM08962SUR0MX091DE2GIW69583CET2WB068XQ9PAG18917LQ` |
| flat firstO=14 | d | 15,15,17,18,27,33,40,45,48,49,53,56,65,67,69,78,78,81,82,86 | `119M38D2I74V704LL0QP` | `119M38D2I74V704LL0QP115C37Y6B19H361GG8SU227W16X4A23F` |
| flat firstO=14 | d+1 | 16,17,20,22,32,39,47,53,57,59,64,68,78,81,84,94,95,99,101,106 | `B9JKN98493RBL0NE231U` | `B9JKN98493RBL0NE231UV4YZJ56752TVO0JQ902EF6ISY90581DF` |
| pairs 0 | d | 1,1,3,4,13,19,26,31,34,35,39,42,51,53,55,64,64,67,68,72 | `U3U3W2Y0L3C9T4Z2B4M8L2N9S9U0W8H0H0Q8N3D7` | `U3U3W2Y0L3C9T4Z2B4M8L2N9S9U0W8H0H0Q8N3D7E9E9G2I8O1` |
| pairs 0 | d+1 | 2,3,6,8,18,25,33,39,43,45,50,54,64,67,70,80,81,85,87,92 | `V8W2R4B9A4S0O0L2P1C7I1V4H0Q8A1V7W0O1M3X7` | `V8W2R4B9A4S0O0L2P1C7I1V4H0Q8A1V7W0O1M3X7N4P0D3F6R3` |
| pairs firstO=7 | d | 8,8,10,11,20,26,33,38,41,42,46,49,58,60,62,71,71,74,75,79 | `B9B9J2K7D3T4O0H6Q4N9D8G3R6B1J9C4C4F5G2U2` | `B9B9J2K7D3T4O0H6Q4N9D8G3R6B1J9C4C4F5G2U2V7V7Y4Z9X7` |
| pairs firstO=7 | d+1 | 9,10,13,15,25,32,40,46,50,52,57,61,71,74,77,87,88,92,94,99 | `M6J2L3Q5S0R7X0D8I1T7Z3M7C4F5S3M3J6X7N4E8` | `M6J2L3Q5S0R7X0D8I1T7Z3M7C4F5S3M3J6X7N4E8G4I0U9W2L6` |
| letters 0 | d | 1,1,3,4,13,19,26,31,34,35,39,42,51,53,55,64,64,67,68,72 | `UUWYLCTZBMLNSUWHHQND` | `UUWYLCTZBMLNSUWHHQNDEEGIOLDSVWOJCEGRRMJXQQPAUOXCFGUY` |
| letters 0 | d+1 | 2,3,6,8,18,25,33,39,43,45,50,54,64,67,70,80,81,85,87,92 | `VWRBASOLPCIVHQAVWOMX` | `VWRBASOLPCIVHQAVWOMXNPDFRLEUZOHNTWRNPEGVYZBJDUMQCETY` |
| letters firstO=7 | d | 8,8,10,11,20,26,33,38,41,42,46,49,58,60,62,71,71,74,75,79 | `BBJKDTOHQNDGRBJCCFGU` | `BBJKDTOHQNDGRBJCCFGUVVYZXDURMJXPTVYLLNPEFFISBXETWYBK` |
| letters firstO=7 | d+1 | 9,10,13,15,25,32,40,46,50,52,57,61,71,74,77,87,88,92,94,99 | `MJLQSRXDITZMCFSMJXNE` | `MJLQSRXDITZMCFSMJXNEGIUWLDVBHXCGOJLGIVYMKHQPUBNFTVOK` |
| digits 0 | d | 1,1,3,4,13,19,26,31,34,35,39,42,51,53,55,64,64,67,68,72 | `33203942482990800837` | `3320394248299080083799281137529747311021446387281543` |
| digits 0 | d+1 | 2,3,6,8,18,25,33,39,43,45,50,54,64,67,70,80,81,85,87,92 | `82494002171408170137` | `8249400217140817013740363673267865297359312042835238` |
| digits firstO=7 | d | 8,8,10,11,20,26,33,38,41,42,46,49,58,60,62,71,71,74,75,79 | `99273406498361944522` | `9927340649836194452277497393175150733862994042306326` |
| digits firstO=7 | d+1 | 9,10,13,15,25,32,40,46,50,52,57,61,71,74,77,87,88,92,94,99 | `62350708173745336748` | `6235070817374533674840926205711773052937631821973519` |

Every canonical output contains `0` and/or `O`/`I` (non-Base58) well
before 52 chars, and none contains the token or any readable fragment.

### Full enumeration (138 named walks per length)

- Token substring `9VW04` (or lowercase `9vw04`, or even its first
  three chars `9VW`): **0 occurrences** at 20, 26, 36, 51 and 52 steps,
  including the supplementary mask-position starts 6/31.
- All-Base58 outputs: 27/138 at 20 steps (40 chars for pairs), 2/138
  at 36 steps, 1/138 at 51 steps, 1/138 at 52 steps. The rate
  collapses with length exactly as chance avoidance of `0`/`O`/`I`
  predicts; there is no length at which Base58-cleanliness is
  enriched.
- The only 51/52-char all-Base58 outputs (masked, not candidates —
  none has a WIF prefix `5`/`K`/`L`, and the letters one is
  uppercase-only):
  - letters, mir, token-`W` start, `d`: `DDAP…MASKED…JR` (51),
    `DDAP…MASKED…RW` (52)
  - pairs, bwd, token-`0` start, `d`, 26 pair-steps:
    `W2W2…MASKED…F4` (52)
  - direction-flip-per-cycle variant, flat, mir, start 0, `d+1`:
    `8G63…MASKED…32` (52)
- Landings on grey `O` elements: maximum 3 in any 20-step walk, and
  only for the token-`4` start, which sits immediately before the
  first `O` — forced by the start, not a signal. The walk does not
  seek out grey (or any colour class) on its own.
- Under rule `d`, steps 2 and 17 always duplicate the previous taken
  element (see `99…`, `UU…`, `U3U3…` above). A designed extraction
  that wastes 2 of 20 slots on forced repeats, with the repeat
  positions fixed by the two grey zeros, looks unintended; rule `d+1`
  avoids this but shows no other signal either.

### Appendix: all unique 20-step outputs

Positions for any row = start ± prefix offsets above (mod N); `mir`
rows use the same offsets into the row-mirrored stream.

```
flat fwd 0 d:993V46L5P79E045RR0BJ d+1:U3WYM08962SUR0MX091D | firstO d:119M38D2I74V704LL0QP d+1:B9JKN98493RBL0NE231U
flat fwd tok9 d:UUV8OJ3N7AD6TUV77B41 d+1:3V206LPDFG057B80QPA8 | tokV d:882Y97Q7C96G593BB8JH d+1:W2ZRK14687UWB8KN957F
flat fwd tokW d:220Z60N4D32I936MM1KL d+1:Y0ROH59270VYM1HP178G | tok0 d:ZZR4KX7D6FI0YZR11H60 d+1:5R193PEITU321H25CEF1
flat fwd tok4 d:OOB9LN9F8IT5ROB66X09 d+1:1B625CGTVW206X48EGI7
flat bwd 0 d:668W76A6X42J952SS6GE d+1:Y8VUF10230RYS6FP956K | firstO d:445Z92S2E31P721RR5YV d+1:R5YWW46156LKR5WI675A
flat bwd tok9 d:TTY8SF1N0XH1RZY33I67 d+1:6Y232CQHJM653I48PQX3 | tokV d:339T05D8N64H469UU3SG d+1:U9YWI35421BRU3IC391L
flat bwd tokW d:883U37E1P50L046VV8TI d+1:V3TYS68072MOV8SD289X | tok0 d:YYW8WT2D1AN0JMB22V13 d+1:2W390GCNXL102V87ECA1
flat bwd tok4 d:RRZ0TV7F3DA5HKJ99Y21 d+1:5Z282SEANQ719Y76GED8
flat mir 0 d:IIG2AQ7M1OZ2GFE99Q06 d+1:8G635HBZWV329Q24BRZ9 | firstO d:PPN5KB0V9TF8NQX88B02 d+1:8N139ZUFDC908B75USF4
flat mir tok9 d:882F71K9O40W628NN0XH d+1:G2EDQ71083GEN0LB026V | tokV d:FFE3NL6O5ZW3EDC00L61 d+1:6E943JRWUT270L37RYW4
flat mir tokW d:EED9QH9R0YV9DCA22H38 d+1:3D470MZVTG852H12ZWV0 | tok0 d:994A32O0W89G519HH1JB d+1:C4PNK12962CPH1MY354F
flat mir tok4 d:778N79Z8U96E940JJ4BR d+1:P8QXM53687PQJ4OV505D
pairs fwd 0/tok9 d:U3U3W2Y0L3C9T4Z2B4M8L2N9S9U0W8H0H0Q8N3D7 d+1:V8W2R4B9A4S0O0L2P1C7I1V4H0Q8A1V7W0O1M3X7
pairs fwd firstO d:B9B9J2K7D3T4O0H6Q4N9D8G3R6B1J9C4C4F5G2U2 d+1:M6J2L3Q5S0R7X0D8I1T7Z3M7C4F5S3M3J6X7N4E8
pairs fwd tokV d:W2W2Z5R4Q5E6V9O0J1K3Q4A5U0W8Z3X2X2P6A1F5 d+1:Y0Z5B9J2D3U5M8Q4C7E2T7Y5X2P6D7Y4Z9M3K8N4
pairs fwd tokW d:Y0Y0R4O1N8F2W3B4K3H6N9C7V4Y5R6Q8Q8A1C4G2 d+1:Z5R4M6K7E6V9J1N9D8F6U0Z3Q8A1E9Z9R5J6H2P0
pairs fwd tok0 d:Z5Z5O1B9P7G8Y6M8H6L2P1D8W8Z3O2N3N3C4D7I8 d+1:R4O1J2H0F2W3K3P1E2G3V4R6N3C4F5R5O1K8L1A2
pairs fwd tok4 d:O1O1M6J2C9S0R7K3X0Q4C7F6Z3O2M7A1A1E9F5T6 d+1:B9M6H0X1I7Z2L2C7G3S9Y5B1A1E9I8B0M3L1Q9D3
pairs bwd 0/tok9 d:Y6Y6V2U3A1H7Z9T8G6F4A3Q1R8Y6V2C2C2N8Q4K9 d+1:W8V2S4G5L4R6I0A3X5H0O1W0C2N8L3W8V5I3F4P8
pairs bwd firstO d:R4R4Y0W2S4C9H7O4Y5W2S3F4L6K3M2T7T7G5F1A0 d+1:Z5Y0U3Y6D3L4Z9S3E7C2X5J7T7G5D6J0M6Z4W8I3
pairs bwd tokV d:U3U3Y6W8D3X0O4V7S3I0D5P8B4R8Y6E3E3A0P7L3 d+1:T9Y6U3S4Q6B0T8D5N9X5M2Z3E3A0Q4Z4Y1T0I3C1
pairs bwd tokW d:V8V8T9Y6E6Q6B0W2T8S3E7A3M2O1Z3F1F1C2A0X1 d+1:U3T9V2T0N5M3U1E7P8Q1J7R8F1C2N8R7Z4U2S6D5
pairs bwd tok0 d:W2W2U3T9F2N5M3Y5U1T8F4C2J7B4R8G5G5D6C2Q4 d+1:V8U3W8U3P8J1V7F4A3N9K3O1G5D6P7O3R7V5T0E9
pairs bwd tok4 d:Z5Z5W2V8I7A1K2R6W2V7I0E7H0J7B4S4S4F1E3P7 d+1:Y0W2T9W8C9H7Y5I0D5A3L6M2S4F1C2M6B2Y1V5G7
pairs mir 0/tok9 d:G8G8E6D3K7Z5F6P1X0L2M8R7E9C4P6B1B1Z3Y5T7 d+1:F2E6A4N8R4G3Q4M8Z2W3F5A1B1Z3V4N4Q9K8M3Y4
pairs mir firstO d:N8N8X1L3Y0F6Q4J1O0R7V9S0X2H0J9U0U0I1E8P0 d+1:Q5X1K7M6G3N9B4V9F5D7Q8K4U0I1C5M3B0Y4V7G2
pairs mir tokV d:E6E6C9A4M6W2D8Q4H6K3O0Y6C4P6Q8R6R6W8V4I1 d+1:D3C9N8X1Y0E2L2O0W3U5D7N3R6W8T7X7L1M3O1V7
pairs mir tokW d:D3D3A4P7B9V8C7X0K3J1R7W3A1N3X2Z3Z3V4U0E8 d+1:C9A4Q5L3W2D8H6R7V9T4C4Q8Z3V4S9L1H2B0R5U2
pairs mir tok0 d:C9C9P7N8O1U3A5L2J1M8Z2V9P6Q8L5Y5Y5U0T7D3 d+1:A4P7X1H0V8C7K3Z2U5S0A1X2Y5U0I1H2K8O1Z9T6
pairs mir tok4 d:P7P7Q5X1Z5G3N9K3B4O0W3T4Q8L5K4V4V4S9I1A2 d+1:N8Q5H0J2T9P1M8W3S0E9N3H0V4S9D3J6M3Z9W0I8
letters fwd 0 d:UUWYLCTZBMLNSUWHHQND d+1:VWRBASOLPCIVHQAVWOMX | firstO d:BBJKDTOHQNDGRBJCCFGU d+1:MJLQSRXDITZMCFSMJXNE
letters fwd tokV d:WWZRQEVOJKQAUWZXXPAF d+1:YZBJDUMQCETYXPDYZMKN | tokW d:YYRONFWBKHNCVYRQQACG d+1:ZRMKEVJNDFUZQAEZRJHP
letters bwd 0 d:YYVUAHZTGFAQRYVCCNQK d+1:WVSGLRIAXHOWCNLWVIFP | firstO d:RRYWSCHOYWSFLKMTTGFA d+1:ZYUYDLZSECXJTGDJMZWI
letters bwd tokV d:UUYWDXOVSIDPBRYEEAPL d+1:TYUSQBTDNXMZEAQZYTIC | tokW d:VVTYEQBWTSEAMOZFFCAX d+1:UTVTNMUEPQJRFCNRZUSD
letters mir 0 d:GGEDKZFPXLMRECPBBZYT d+1:FEANRGQMZWFABZVNQKMY | firstO d:NNXLYFQJORVSXHJUUIEP d+1:QXKMGNBVFDQKUICMBYVG
letters mir tokV d:EECAMWDQHKOYCPQRRWVI d+1:DCNXYELOWUDNRWTXLMOV | tokW d:DDAPBVCXKJRWANXZZVUE d+1:CAQLWDHRVTCQZVSLHBRU
digits fwd 0/tok9 d:33203942482990800837 d+1:82494002171408170137 | firstO d:99273406498361944522 d+1:62350708173745336748
digits fwd tok0 d:55197868621883233478 d+1:41202331234634551812 | tok4 d:11629073047632711956 d+1:96017227395119803193
digits bwd 0/tok9 d:66231798643186222849 d+1:82454603501028385348 | firstO d:44024974523463277510 d+1:50363493725775606483
digits bwd tok0 d:22392535184274855624 d+1:83838174393156737509 | tok4 d:55287126270707444137 d+1:02989750536241262157
digits mir 0/tok9 d:88637561028794611357 d+1:26484348235113449834 | firstO d:88130641079020900180 d+1:51763949578401530472
digits mir tok0 d:99781352182968555073 d+1:47108732501250128196 | tok4 d:77515393403485444912 d+1:85029183093049363908
```

## Candidates / hits

- Candidates: **0** (no output promoted; the three masked
  Base58-clean 52-char strings above lack a WIF prefix and arise at
  chance rate — not candidates).
- Hits: **0** (no oracle check run, per seat instructions).

## Verdict

Unsupported. The variable-skip walk verbally unifies the two hints,
but the evidence is against it in this form:

1. The 2026-03-01 hint says **fixed** interval skip cipher; grey
   digits as skips are variable by construction. The two hints may
   be separate mechanisms rather than one.
2. "Which characters to take, and in what order" reads as direct
   selection + ordering, not cumulative distances from an unstated
   start.
3. The walk is too local (72/92 elements in 20 steps) to be a "map"
   of a 1050-char grid, and repeating it to WIF length still covers
   under a quarter of any stream, from an arbitrary start.
4. No token substring, no readable fragment, no Base58 enrichment,
   no colour-class seeking, in any of 138 walks × 5 lengths, both
   advance rules, all three orientations, all named starts.
5. Rule `d` wastes steps 2 and 17 on forced repeats (the grey
   zeros); rule `d+1` is cleaner but equally signalless.

## Next

- Prefer direct-selection readings of the grey map (digit = index /
  rank / order within a colour class, row, column, or the alphabet
  cycle) over cumulative-distance readings.
- If the skip idea is pursued, the unit must be larger for the walk
  to traverse the grid (e.g. digit = rows, digit × 10, digit-th
  occurrence of a letter), or the start must be pinned by something
  other than the token/first-`O` guesses tried here; a full
  all-starts scan scoring only token-substring/Base58-prefix
  presence (no oracle) would falsify the remaining start freedom.
- Keep the fixed-interval skip cipher (2026-03-01) as its own seat:
  nothing here tests a constant N.
