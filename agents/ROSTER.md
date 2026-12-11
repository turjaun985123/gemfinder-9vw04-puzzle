# ROSTER.md — 100 agents, 10 batches x 10

Seats are assignments. Count only agents that actually ran; coordinator
reports actual tally per batch. Each agent writes
`experiments/batch-NN/agent-NNN.md` with: hypothesis, method, evidence,
candidates checked (count), hits (must be 0 unless oracle-verified),
verdict (promising / dead / inconclusive), next step.

**Law: never write a hitting WIF/privkey into the repo. Report to owner.**


## Batch 01 — Grid transcription

- [x] Agent 001: OCR grid rows 1-21 exactly
- [x] Agent 002: Colour-per-pair census (5 colours, exact RGB)
- [x] Agent 003: Letter-order sequence from T: period/structure
- [x] Agent 004: Digit sequence statistics per column
- [x] Agent 005: Pair (letter,digit) frequency table
- [x] Agent 006: Blue M/G pairs: positions + digits
- [x] Agent 007: Lavender N pairs: positions + digits
- [x] Agent 008: Grey O pairs: positions + digits
- [x] Agent 009: Crop/continuation: rows before/after visible grid
- [x] Agent 010: Grid image metadata/stego (EXIF, LSB, palette)

## Batch 02 — Token 9vw04

- [x] Agent 011: 9vw04 as Base58-with-0-substitution variants
- [x] Agent 012: 9vw04 positions in 36-char mask vs 52-char WIF
- [x] Agent 013: Mirror/reverse readings of token + mask
- [x] Agent 014: 9vw04 in grid: find v,w,9,4,0 analogues
- [x] Agent 015: Spelling-incorrect-on-purpose: which words? Brian/hit/imagine
- [x] Agent 016: Token as hex/base36/base62 number
- [x] Agent 017: Token twice = repeated substring constraint maths
- [x] Agent 018: BINGO GIF frame analysis
- [x] Agent 019: Token + address substring relations
- [x] Agent 020: 'Not face value': token transformations catalogue

## Batch 03 — Text of post

- [x] Agent 021: Every-word-clue: word list + first/last letters
- [x] Agent 022: Mirror text: reversed post readings
- [x] Agent 023: Acrostics / nth word / nth letter of post
- [x] Agent 024: Numbers in post: 0.02, 2000, dates, counts
- [x] Agent 025: 'Brian' = brain anagram / Shanks link
- [x] Agent 026: Misspellings inventory across all 26 posts
- [x] Agent 027: Emoji/arrow ⬇️ and punctuation clues
- [x] Agent 028: Bio + username GemfinderOfX clues
- [x] Agent 029: Post timestamp / status ID as numbers
- [x] Agent 030: YouTube overview 'he is close': find + transcribe claims

## Batch 04 — Rainbow table I

- [x] Agent 031: Rainbow table theory applied: hash of what?
- [x] Agent 032: Hash candidates: post text variants (sha256)
- [x] Agent 033: Hash candidates: address / pubkey / token
- [x] Agent 034: Reduction functions R1-R3 mapping to WIF charset
- [x] Agent 035: Chains diagram pixel-exact reading
- [x] Agent 036: Table.jpg (# plate) pixel-exact reading
- [x] Agent 037: Rainbow = colour order in grid (spectrum sort)
- [x] Agent 038: 'I don't like rainbows' = negation/inversion clue
- [x] Agent 039: Known rainbow tables for BTC WIF / brainwallets
- [x] Agent 040: privatekeys.pw starting-place: what it implies

## Batch 05 — Shanks / BSGS

- [x] Agent 041: BSGS feasibility vs published pubkey (range needed)
- [x] Agent 042: BSGS if key in small/structured range: bounds
- [x] Agent 043: Shanks = square-root / factorisation clue instead?
- [x] Agent 044: Daniel Shanks other work: Tonelli-Shanks
- [x] Agent 045: Baby-step = small steps in grid sequence?
- [x] Agent 046: Pollard kangaroo vs BSGS for this target
- [x] Agent 047: Grid digits as BSGS interval endpoints
- [x] Agent 048: 'Overlook the obvious': obvious key candidates list
- [x] Agent 049: Brainwallet passphrase candidates from post
- [x] Agent 050: WIF prefix K/L + checksum constraint analysis

## Batch 06 — Grey map I (re-aimed 2026-12-11: grey numbers = map, not shifts)

- [x] Agent 051: Grey digit as index into its own row (char/pair column)
- [x] Agent 052: Grey digit as offset from O pair (fwd/back/mirror)
- [x] Agent 053: Grey digits as order permutation (stable sort by digit)
- [x] Agent 054: Grey digit pairs as coordinates (row/col, flat index)
- [x] Agent 055: Grey digits as variable skip lengths (cumulative)
- [x] Agent 056: Mirror doubling: map on mirrored grid, 20+20 lengths
- [x] Agent 057: Grey map into alphabet cycle / letter positions
- [x] Agent 058: Grey digits select/order other colour sequences M/G/N
- [x] Agent 059: Grey map chained/repeated application
- [x] Agent 060: Grey-map outputs scored vs WIF shape + 9vwo4 filter; CI set design

## Batch 07 — Grey map II + WIF construction (re-aimed)

- [x] Agent 061: 20 grey digits -> 52-char WIF: length arithmetic options
- [x] Agent 062: Other colours as maps too? blue/lavender digit maps
- [x] Agent 063: Grey map on post text / address / token strings
- [x] Agent 064: Colour -> case mapping under grey-map extraction
- [x] Agent 065: Pair -> single WIF char under map selection
- [x] Agent 066: Map selection rules ranked by author-plausibility
- [x] Agent 067: Checksum-first: which map outputs can be valid WIF
- [x] Agent 068: Compressed vs uncompressed under map lengths
- [x] Agent 069: Mask 36 vs grey 20+16 / mirror 40 / token positions
- [x] Agent 070: Repeated 9vwo4 in map outputs: filter design

## Batch 08 — CI candidate checks (re-aimed)

- [ ] Agent 071: CI implement agent-032+049 brainwallet lists (1343)
- [ ] Agent 072: CI implement agent-033 hash constructions (232)
- [ ] Agent 073: CI implement agent-048 trivial scalars
- [ ] Agent 074: CI implement grey-map candidate set v1 (batch 06)
- [ ] Agent 075: CI grey-map candidate set v2 (batch 07 variants)
- [ ] Agent 076: Digit-generator simulation vs fingerprint (agent 045)
- [ ] Agent 077: Colour-sequence maps M/G/N/O joint extraction CI set
- [ ] Agent 078: Letter-position / A1Z26 stream decodings under map
- [ ] Agent 079: Date/time + obvious scalar CI closure
- [ ] Agent 080: Address hash160 relations to map outputs

## Batch 09 — Adversarial / meta (grey-map aware)

- [ ] Agent 081: Is puzzle solvable as stated? author-error analysis
- [ ] Agent 082: 'Technically not correct' statements catalogue
- [ ] Agent 083: Close-call solvers: public discussion mining
- [ ] Agent 084: Reddit/Bitcointalk/YouTube solver threads census
- [ ] Agent 085: Author account history: rename dating, display name
- [ ] Agent 086: IrrationalLibs era posts
- [ ] Agent 087: Prize wallet history: key reuse / related addresses
- [ ] Agent 088: Pubkey point analysis (small x/y? structure?)
- [ ] Agent 089: Timing: Nov 28 spend -> Dec 21 post; hint cadence
- [ ] Agent 090: What would 'one person really close' have found? grey-map fit

## Batch 10 — Synthesis + grind

- [ ] Agent 091: Rank all batch 1-9 hypotheses by evidence
- [ ] Agent 092: Build candidate generator v1 (top hypothesis) for CI
- [ ] Agent 093: Build candidate generator v2 (runner-up) for CI
- [ ] Agent 094: CI grind harness: candidate -> oracle, hits only
- [ ] Agent 095: Rainbow-table verdict / build plan if space shrinks
- [ ] Agent 096: BSGS run plan if range hypothesis survives
- [ ] Agent 097: Negative-results ledger: ruled-out space census
- [ ] Agent 098: Cross-check every hint against top hypothesis
- [ ] Agent 099: Final report draft: solved or exact remaining gap
- [ ] Agent 100: Owner decision pack: next grind / stop / ask author
