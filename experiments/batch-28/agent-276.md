# Agent 276 — Phonetic/word encodings of pairs (NATO, BIP39-like, pronounceable)

**Status at writing: NOT SOLVED, hits 0 (270 prior seats). This seat's
candidates are pre-registered below and NOT yet oracle-checked — CI
verdict pending coordinator. Script `tools/ci/check_276_enc.py` was
written but not run locally (workspace law: no local builds/tests/
grinds). No author contact, no shared-file edits, no commit.**

## Hypothesis

The 525 letter–digit pairs are not characters to extract but symbols
to *speak*: each pair expands to words (NATO phonetic + digit word,
letter-name + digit word), or to a pronounceable syllable, or to a
BIP39-shaped word/index sequence; the resulting word string is the
passphrase/mnemonic from which the key derives (brainwallet hash, or
BIP39-style PBKDF2 seed). Sub-hypotheses, in author-plausibility order:

- **H1 NATO/digit words.** The one word-encoding a non-specialist
  author certainly knows. It also natively explains the token's
  lowercase: spoken `9vw04` = "nine victor whiskey zero four", whose
  initials are the token — the grid needs no lowercase because the
  words supply it (cf. the BINGO reply to exactly that question,
  2026-11-27).
- **H2 BIP39-like.** 12/24-pair windows as 12/24 "words" through the
  BIP39 seed lane (PBKDF2-HMAC-SHA512, salt `mnemonic[+passphrase]`),
  and pair values packed base-260 into 11-bit indices (0–2047, the
  BIP39 index range) rendered as decimal words. This is BIP39-*shaped*
  only: the real 2048-word list is not in the repo, is not embedded
  here, and a true wordlist mapping is explicitly **not** tested.
- **H3 Pronounceable syllables.** Pair value `v` (letter·10+digit, or
  digit·26+letter; 0–259) mapped bijectively to consonant+diphthong
  syllables (260 = 20 consonants × 13 vowel sounds; bijection
  asserted in-script). Bubble-babble/proquint in spirit, but a code
  invented here — an author would have had to invent or know one,
  which is precisely what makes H3 the weakest prior.
- **H4 Token phonetics.** `9vw04` spelled out (nine/niner ×
  victor/vee × whiskey/double-u/doubleyou × zero/oh/o × four),
  singly and doubled (mask shows the token twice), as passphrase.

## Method

Deterministic generation, harness oracle (`tools/ci/harness.py`,
counts/hits only, relation hits reported, cap **20,000** EC checks).
Pair sequences: 10 core readings (row, row-reversed, column,
column-reversed, boustrophedon, mirror, grey-`O` subset, blue-`M/G`,
lavender-`N`, non-`O`) + 21 rows + 25 pair-columns = 56 whole
sequences; plus all 12- and 24-pair windows of the row-major stream
(514 + 502 = 1,016 windows, the BIP39 word counts). Eight renderings
(NATO space/hyphen-title/digit-concat/initials, digit-first,
letter-name, pronounceable LD, pronounceable DL). Lanes: SHA256 and
SHA256d brainwallet scalars; PBKDF2 seed lane on core space-renderings
(salts `mnemonic`, `mnemonic9vw04`; outputs seed[:32], seed[32:],
BIP32-master left half) and on windows (salt `mnemonic`, seed[:32]).

**Controls (mandatory, ~40% of offers):** (i) 10 seeded shuffles of
the pair multiset through the same whole/window pipeline (window
stride 17); (ii) wrong codebook — every letter spoken as the *next*
letter's NATO word, every digit as the next digit's word, on whole
sequences and all windows; (iii) letter+1 and digit+1 transformed
grids. Controls exist so a null is interpretable (pipeline exercised
at comparable volume on known-wrong material) and so any hit in a
control family would indict the pipeline, not crown a solution —
a control hit is still a hit against the pubkey and would be
reported as such, never silently discarded.

## Evidence (prior, before CI)

Against: no hint in 26 posts mentions words, phonetics, mnemonics or
seed phrases; the repeated mechanisms are rainbow table / BSGS /
skip cipher / grey map, none of which a word expansion feeds (a
hashed passphrase has no interval for BSGS and no exposed hash for a
rainbow table — seat 025's incoherence argument applies unchanged).
The 2026-12-11 grey hint ("which characters to take, and in what
order") describes character extraction, not word expansion. Pair
value range 260 > 256 is awkward for byte-word codes (PGP word list
would collide on 4 values); 525 pairs is not a mnemonic length, so
H2 needs an unhinted window choice. Seat 020 already falsified NATO
as a *literal* token reading (`9VW04` ∉ Base58 WIF) and left the
passphrase reading open; brainwallet seats checked post-derived
phrases, not pair-expanded word streams — that gap is this seat.

For, weakly: "Every word is a clue" (2025-01-04) and "the spelling
is incorrect on purpose" (2025-01-13) are the only word/spelling
hints, and both are at least as well explained by the Brian/brain
pun (seats 015/025). H1's lowercase-token explanation is real but
post-hoc: any spoken-letter scheme explains it, and the author
answered BINGO, not "phonetic". Net prior: low, H1 > H2 > H4 > H3;
this is a bounded falsification slice, not a favoured lane. Batches
21–27 context: fragment/MITM and grey lanes lead, construction
verdict is null-leaning (259: N ≈ 88%), surface is null (270) — a
word-encoding hit would have to overcome that whole picture, which
is why the slice is capped and control-heavy rather than expanded.

## Candidates

Planned offers (generated, before dedupe; harness prints actuals):

| Family | Offers |
|---|---:|
| whole (56 seq × 8 renderings × 2 lanes) | 896 |
| seed_lane (10 core × 5 space renderings × 2 salts × 3 outputs) | 300 |
| index11 (10 core × 2 packings × 2 lanes) | 40 |
| windows (1,016 × 3 renderings × {SHA256, PBKDF2}) | 6,096 |
| token (36 spellings × 3 separators × 2 cases × single/doubled × 2 lanes) | 864 |
| **Real subtotal** | **8,196** |
| ctrl_shuffle (whole 160 + windows 610 seq × 3 × 2) | 3,820 |
| ctrl_codebook (whole 112 + windows 1,016) | 1,128 |
| ctrl_shift (56 × 2 transforms × 2 renderings × 2 lanes) | 448 |
| **Control subtotal** | **5,396** |
| **Total planned** | **13,592 ≤ cap 20,000** |

Not tested, by design: real BIP39/PGP/Diceware/EFF wordlists (no
list in repo; embedding one needs provenance + its own seat);
word-length/initial back-encodings (identity-shaped, seat 272/277
territory); skip-cipher-selected pairs spoken aloud (composes two
unhinted choices); non-English phonetics.

## Hits

**Hits: 0 known. Relation hits: 0 known.** This seat has checked
**0 candidates so far** — the 13,592 above are pre-registered, not
run. Puzzle remains NOT SOLVED. If CI reports HIT/RELATION_HIT, the
harness prints only the bare token and counters; the candidate is
reproduced privately from generation order and reported to the owner
in chat only, never committed (repo law 4).

## Verdict

Pending CI. Decision rule, frozen now: if CI is green with hits 0
and truncated 0, H1–H4 are **closed as enumerated** (these
renderings/lanes/windows only — not "word encodings" in general,
and not real wordlists). A null here should not be re-opened by
adding separators/cases; the only legitimate reopening is a real
wordlist seat with list provenance, or an author hint naming
words/phonetics. If truncated > 0, the slice was under-run and the
verdict is "inconclusive", not null. Prior expectation: null,
consistent with batches 21–27.

## Next

Coordinator: add `tools/ci/check_276_enc.py` to the batch-28 CI
share, report generated/checked/duplicates/truncated/hits/
relation_hits per family, then remove the step after green (batch
convention). Seat 279 (encoding ranking): price this lane at its
low prior regardless of the null; seat 280: record closure scope
exactly as the decision rule above, with the real-wordlist gap
named. No follow-up seat proposed from here unless CI surprises.
