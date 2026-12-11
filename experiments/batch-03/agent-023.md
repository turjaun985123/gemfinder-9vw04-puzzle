# Agent 023 — Acrostics / nth word / nth letter of post

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

"Everything for the private key can be found within this message"
(2024-12-21), "Every word is a clue sometimes you just need to look
in the mirror" (2025-01-04), and "Every Nth character has something
to say there could be a fixed interval skip cipher hidden in the
sequence" (2026-03-01) might apply to the **post text itself**, not
only to the grid: a hidden readable message (or key material) in
sentence/word initials or finals, capitals, every Nth word or
letter for small N, or word lengths read as A1Z26. If so, at least
one canonical, pre-specifiable extraction should read as English
clearly better than chance. Batch 01 left the grid digit stream as
the payload candidate and batch 02 left `9vwo4`/each-char-twice as
filters; this seat tests whether the prose is a second payload
channel. It is not, on any extraction tried.

## Method

Desk analysis of the archived transcript
(`sources/gemfinderofx-2024-12-21.md`), cross-checked against
PUZZLE.md. No builds, tests, oracle calls, or candidate
construction. A throwaway local script (not committed) enumerated
the streams below; all strings quoted are its verbatim output.

Scopes, kept separate so the address/token cannot smuggle in
signal: (a) prose paragraph only — 47 alpha-words, 185 letters;
(b) prose + "Address⬇️ showing proof of funds. 9vw04" — 53
alpha-words, 213 letters; (c) whole post incl. address — 246
letters. Tokenisation variants (numbers `0.02`/`2,000.00` as words,
`I've` split) were also run for the nth-word families; they change
offsets after the numbers and change no verdict.

Families enumerated exhaustively within their bounds:

- Sentence first/last letters, first/last words, interleaved;
  paragraph first/last letters; capital-letter sequence and its
  positions.
- Word initials and finals (whole scope); 1st/2nd/3rd/4th and
  last/2nd-last/3rd-last letter of each word.
- Every Nth word, N=2..10, **all** offsets (54 streams, prose),
  read as full words and as initials; N=4 and N=9 (token digits)
  also on scope (b) and both tokenisation variants.
- Every Nth letter of the alpha-only prose stream, N=2..20, all
  offsets, forward and reversed (mirror hint): 418 streams.
  Canonical offset-1 streams also on alnum-whole-post, raw
  characters incl. spaces/punctuation, and scope (b).
- Word lengths as A1Z26, as a digit string, sentence word-counts
  and letter-counts as A1Z26, cumulative-length walks.
- All 26 Caesar shifts of the canonical streams (sentence
  initials, capitals, initials, finals, length-A1Z26).

Readability scoring, deliberately crude and stated so it can be
discounted: score = 0.5·(fraction of bigrams in a fixed 80-item
common-English list) + 0.3·(fraction of trigrams in a fixed
50-item list) + 0.2·(vowel-ratio closeness to 0.40). No dictionary
was available on this machine, so this is a screening statistic,
not a language model; every top stream was also read by eye.
Crucially, a permutation null was run: the 185 prose letters
shuffled 2,000 times, max score over the same N=2..12 all-offset
family recomputed each time. With hundreds of streams, *some*
readable-looking fragment is guaranteed; only a stream beating
its own null counts as signal.

## Evidence

### Canonical acrostics: gibberish

| Extraction | Result | Score |
|---|---|---|
| Sentence initials, 5 prose sentences | `TIAIE` (+`A` for Address line: `TIAIEA`) | — |
| Sentence finals | `lwtle` (+`s`: `lwtles`) | — |
| Sentence first words | Today I've And I Everything Address | not a phrase |
| Sentence last words | special now it all message funds | not a phrase |
| First/last interleaved | `TlIwAtIlEeAs` | — |
| Paragraph first/last letters | T…e, A…w, b…v | — |
| Capitals, prose | `TIIBAIIE` (+Address `A`: `TIIBAIIEA`) | 0.168 |
| Word initials, prose (47) | `TIwtdssIbiBfmynAIliIwthyatctwbboltyaEftpkcbfwtm` | 0.204 |
| Word finals, prose (47) | `yIdooglennnryswdedtItoeuleeonntfkoulgreeynednse` | 0.365 |
| Word lengths → A1Z26 | `EAFBBIGCDBGCDECCCEBADBDCCCFBCGDBDBCCJCCGCCBEFDG` | 0.129 |
| Sentence word-counts 7,8,4,17,11,5 → A1Z26 | `GHDQKE` | — |
| Sentence letter-counts | 32,31,13,56,53,26 | no pattern |

Reversals (mirror) and all 26 Caesar shifts of each canonical
stream are equally unreadable; the best Caesar of the initials
(shift 15, score 0.253) is `IXLISHHXQXQUBNCPXAXXLIWNPIRILQQDAINPTUIEZRQULIB`.
The finals stream scores highest of the canonical set only because
English word endings are vowel-heavy morphology, not because it
says anything — read it: it does not. Its `oogle` substring
(finals of to/do/something/special/I've) and the `BIG` inside the
length stream (lengths 2,9,7 = do/something/special) are exactly
the post-hoc fragments this seat was told to flag: 3–5 letter
English-looking runs are expected in any 47-char stream over this
alphabet, and neither sits at a marked position.

Capitals deserve one honest note: of the 8 prose capitals, seven
are forced (sentence starts, pronoun `I`) and one is not —
`Bitcoin` capitalised at word 11 vs lowercase `bitcoin` at word
30. That is the single capitalisation anomaly in the post. It is
one bit, it has a mundane explanation (authorial inconsistency,
consistent with batch 02's deliberate-misspelling findings), and
the capital sequence around it (`TIIBAIIE`, alpha-stream positions
1,6,33,42,64,67,77,133) spells nothing in either direction.
Capital-position differences `5,27,9,22,3,10,56` contain `9,22`
(=9,v) adjacently — flagged as post-hoc: with 7 differences drawn
from 1..56, some token-shaped pair is unremarkable, and no
extraction using those differences was specified in advance.

### Nth letter of each word: morphology, not message

1st = initials above (0.204). 2nd `oaooop'enioaeon'otaoaolhhoiiefuoolvohreaeoihe`
(0.209, vowel-flooded as English second letters are), 3rd
`dnmevetrnawdvvnvuleantsculereiynutis` (0.384), 4th
`atecencyreetenctkrvnhss` (0.440), 2nd-last
`aetdnaveiionronveintvolhctiisoctolnohteabniig` (0.403). The
higher scores are inherited English letter-position statistics;
none of the strings segments into words.

### Every Nth word (N=2..10, all 54 offsets): no phrase

No stream is grammatical or instructional. The most
sentence-shaped, quoted so later seats need not rediscover them —
all short, all selected post-hoc from 54 tries, i.e. expected:

- N=9 offset 1: "Today in it to Everything this" (initials
  `TiitEt`, score 0.550 on 6 chars — meaningless at that length)
- N=7 offset 1: "Today I've now to win all be" (`TIntwab`, 0.536)
- N=5 offset 2: "I special for I've to chance of Everything can
  message" (`IsfItcoEcm`, 0.422)
- N=3 offset 1: "Today to special in many And it to all to best to
  Everything private be this" (`TtsimAitatbtEpbt`, 0.356)

Token-digit intervals specifically: every 4th word gives
"Today do been many I've want all win luck Everything key
within" / "I something in years loved to the bitcoin to for can
this" / etc.; every 9th gives the streams above. Including the
Address line or counting numbers as words produces the same
word-salad ("…to the 0.02 of all private found"). A hidden
instruction would have to survive at one of these canonical
parameters; none does.

### Every Nth letter (N=2..20, all offsets, fwd+rev): below chance

Canonical offset-1 alpha streams, e.g. N=4
`TyntstgcIencfaenneeItaolccwiisltuEynrpaenowiise` (0.350), N=5
`TIeotsabnoryndottvaecicelolrntiknuths` (0.398), N=9
`TtmeeoyAetanityrrtehs` (0.340), N=10 `Tetanrnotaccllnints`
(0.472), N=12 `TtgefneacilErews` (0.476). Raw-character and
alnum-whole-post variants are the same gibberish with digits and
spaces interleaved. A keyword scan (bitcoin, private, key,
rainbow, mirror, skip, brain, shanks, address, funds, proof,
message, found, luck, nine, gem, finder, wif, …; ≥4 letters)
over all 418 streams found **zero** hits. The single best-scoring
stream of all 418 is reversed N=16 offset 13, `ientilIncct`
(0.665, 11 chars) — a cherry-picked fragment that is not a word,
found only by searching 418 streams × 2 directions; presenting
it as a clue would be pure post-hoc selection.

The permutation null settles it: observed max score over
N=2..12 all offsets = **0.476**; shuffled-letter null (2,000
trials) mean 0.507, median 0.503, p95 0.576, max 0.700; **82% of
random shuffles of the same letters produce a "more readable"
best nth-letter stream than the real post does.** Whatever
English structure the prose has, fixed-interval letter sampling
destroys it at exactly the rate chance predicts. There is no
hidden English in this family at small N, in either direction.

### Word-length encoding: dead

Lengths (prose): `5 1 6 2 2 9 7 3 4 2 7 3 4 5 3 3 3 5 2 1 4 2 4 3 3
3 6 2 3 7 4 2 4 2 3 3 10 3 3 7 3 3 2 5 6 4 7` — an ordinary
English length profile (fifteen 3s, nine 2s; only `something`=9
and `Everything`=10 exceed 7, which caps any A1Z26 reading at
letters A–J and already makes a general message impossible).
A1Z26 stream above scores 0.129, the worst canonical stream;
digit string `516229734273453335214243336237424233103373325647`
contains no token pattern; cumulative-length walks land on word
finals by construction, and the length+1 walk
(`Iadotaninrrwvdwtvlhcewtntuulropveafdma`) is gibberish.

### Token-shaped probes (all post-hoc, all negative)

No `vw` or `wv` adjacency in initials, finals, capitals, or the
full alpha stream. Initials as A1Z26 numbers contain `9,23`
twice — that is just "I wanted"/"I want" (I=9, W=23), forced by
the surface text — and never `9,22,23,4`. Words at token
positions 9/22/23/4 are been/to/have/to; letters there spell
`nhia`. Nothing here survives a multiplicity correction, and
none of it was specified before looking.

## Candidates checked

0. No candidate WIF, key, or passphrase was constructed or
tested. Extracted strings above are evidence, not candidates.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Dead as a payload channel. Every canonical acrostic (sentence,
word, capital, length) is gibberish; every-Nth-word streams are
word salad at all 54 small-N parameters; every-Nth-letter
streams contain no keyword in 418 tries and score **below** the
shuffled-letter null (observed max 0.476 vs null mean 0.507,
82nd percentile of chance). The prose reads as exactly what it
appears to be: a plain announcement whose only textual anomalies
are the already-catalogued ones (lowercase `9vw04`, one
capitalised `Bitcoin`). This does not falsify the skip-cipher
hint itself — "hidden in the sequence" (2026-03-01) most
naturally points at the grid's 1,050-char sequence, where batch
01 found real structure in the digit layer — but it does falsify
the prose as the sequence. Nor can this seat exclude a
non-English, numeric, or keyed extraction from the post; it can
only say no unkeyed readable message is there at small N, and
any future claim of one must beat the null above, not just look
readable after searching hundreds of streams.

## Next step

Do not re-run prose acrostics. If a grid/skip seat independently
derives a specific N (and offset convention) from the grid or
token, that single pre-registered parameter may be applied to
the post text once, as a cross-check — a hit then would mean
something precisely because it was not searched for. Otherwise
the post text's remaining role is the one batch 02 assigned it:
passphrase/filter material (`9vwo4`, each-char-twice), not a
hidden-message carrier.
