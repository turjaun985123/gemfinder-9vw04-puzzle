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

- [ ] Agent 011: 9vw04 as Base58-with-0-substitution variants
- [ ] Agent 012: 9vw04 positions in 36-char mask vs 52-char WIF
- [ ] Agent 013: Mirror/reverse readings of token + mask
- [ ] Agent 014: 9vw04 in grid: find v,w,9,4,0 analogues
- [ ] Agent 015: Spelling-incorrect-on-purpose: which words? Brian/hit/imagine
- [ ] Agent 016: Token as hex/base36/base62 number
- [ ] Agent 017: Token twice = repeated substring constraint maths
- [ ] Agent 018: BINGO GIF frame analysis
- [ ] Agent 019: Token + address substring relations
- [ ] Agent 020: 'Not face value': token transformations catalogue

## Batch 03 — Text of post

- [ ] Agent 021: Every-word-clue: word list + first/last letters
- [ ] Agent 022: Mirror text: reversed post readings
- [ ] Agent 023: Acrostics / nth word / nth letter of post
- [ ] Agent 024: Numbers in post: 0.02, 2000, dates, counts
- [ ] Agent 025: 'Brian' = brain anagram / Shanks link
- [ ] Agent 026: Misspellings inventory across all 26 posts
- [ ] Agent 027: Emoji/arrow ⬇️ and punctuation clues
- [ ] Agent 028: Bio + username GemfinderOfX clues
- [ ] Agent 029: Post timestamp / status ID as numbers
- [ ] Agent 030: YouTube overview 'he is close': find + transcribe claims

## Batch 04 — Rainbow table I

- [ ] Agent 031: Rainbow table theory applied: hash of what?
- [ ] Agent 032: Hash candidates: post text variants (sha256)
- [ ] Agent 033: Hash candidates: address / pubkey / token
- [ ] Agent 034: Reduction functions R1-R3 mapping to WIF charset
- [ ] Agent 035: Chains diagram pixel-exact reading
- [ ] Agent 036: Table.jpg (# plate) pixel-exact reading
- [ ] Agent 037: Rainbow = colour order in grid (spectrum sort)
- [ ] Agent 038: 'I don't like rainbows' = negation/inversion clue
- [ ] Agent 039: Known rainbow tables for BTC WIF / brainwallets
- [ ] Agent 040: privatekeys.pw starting-place: what it implies

## Batch 05 — Shanks / BSGS

- [ ] Agent 041: BSGS feasibility vs published pubkey (range needed)
- [ ] Agent 042: BSGS if key in small/structured range: bounds
- [ ] Agent 043: Shanks = square-root / factorisation clue instead?
- [ ] Agent 044: Daniel Shanks other work: Tonelli-Shanks
- [ ] Agent 045: Baby-step = small steps in grid sequence?
- [ ] Agent 046: Pollard kangaroo vs BSGS for this target
- [ ] Agent 047: Grid digits as BSGS interval endpoints
- [ ] Agent 048: 'Overlook the obvious': obvious key candidates list
- [ ] Agent 049: Brainwallet passphrase candidates from post
- [ ] Agent 050: WIF prefix K/L + checksum constraint analysis

## Batch 06 — Skip cipher

- [ ] Agent 051: Every Nth char of grid: N=2..26 readings
- [ ] Agent 052: Every Nth char of post text
- [ ] Agent 053: Skip cipher on pairs, colours as selector
- [ ] Agent 054: Diagonal / column-major grid readings
- [ ] Agent 055: Spiral / boustrophedon grid readings
- [ ] Agent 056: Colour-filtered subsequences (blue only etc)
- [ ] Agent 057: Digit-only and letter-only subsequences
- [ ] Agent 058: Fixed interval in alphabet-order sequence
- [ ] Agent 059: Skip + mirror combinations
- [ ] Agent 060: Skip cipher output scored as Base58/WIF-like

## Batch 07 — WIF construction

- [ ] Agent 061: WIF anatomy: which chars grid could supply
- [ ] Agent 062: Uppercase grid letters -> WIF charset mapping
- [ ] Agent 063: Digits in grid -> WIF digits positions
- [ ] Agent 064: Colour -> case (upper/lower) mapping hypothesis
- [ ] Agent 065: Pair -> single WIF char encoding (25x10=250)
- [ ] Agent 066: Grid 1050 chars -> 52 WIF chars selection rules
- [ ] Agent 067: Checksum-first construction constraints
- [ ] Agent 068: Compressed vs uncompressed WIF (52 vs 51)
- [ ] Agent 069: Mask 36 chars = truncated WIF? which 36?
- [ ] Agent 070: Repeated 9vw04 in WIF: probability/structure

## Batch 08 — Crypto transforms

- [ ] Agent 071: SHA256(post) / SHA256(grid) as privkey checks
- [ ] Agent 072: Brainwallet variants (sha256 passphrase list)
- [ ] Agent 073: Hash of token / address / pubkey variants
- [ ] Agent 074: XOR grid-derived bytes with token
- [ ] Agent 075: Grid pairs as bytes (letter*10+digit)
- [ ] Agent 076: Base conversions of grid digit stream
- [ ] Agent 077: Colour values as base-5 number
- [ ] Agent 078: Letter positions (A1Z26) stream decodings
- [ ] Agent 079: Date/time-derived key candidates
- [ ] Agent 080: Address hash160 relations to grid numbers

## Batch 09 — Adversarial / meta

- [ ] Agent 081: Is puzzle solvable as stated? author-error analysis
- [ ] Agent 082: 'Technically not correct' statements catalogue
- [ ] Agent 083: Close-call solvers: public discussion mining
- [ ] Agent 084: Reddit/Bitcointalk/YouTube solver threads census
- [ ] Agent 085: Author's other posts / account history clues
- [ ] Agent 086: IrrationalLibs era posts
- [ ] Agent 087: Prize wallet history: key reuse / related addresses
- [ ] Agent 088: Pubkey point analysis (small x/y? structure?)
- [ ] Agent 089: Timing: Nov 28 spend -> Dec 21 post meaning
- [ ] Agent 090: What would 'one person really close' have found?

## Batch 10 — Synthesis + grind

- [ ] Agent 091: Rank all batch 1-9 hypotheses by evidence
- [ ] Agent 092: Build candidate generator v1 (top hypothesis)
- [ ] Agent 093: Build candidate generator v2 (runner-up)
- [ ] Agent 094: CI grind harness: candidate -> oracle, hits only
- [ ] Agent 095: Rainbow-table build plan with real parameters
- [ ] Agent 096: BSGS run plan if range hypothesis survives
- [ ] Agent 097: Negative-results ledger: ruled-out space census
- [ ] Agent 098: Cross-check every hint against top hypothesis
- [ ] Agent 099: Final report draft: solved or exact remaining gap
- [ ] Agent 100: Owner decision pack: next grind / stop / ask author
