# Agent 063 — Grey map on post text / address / token strings

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was run.

## Hypothesis

Per the 2026-12-11 author hint ("grey numbers … tell you which
characters to take, and in what order"), the 20 grey digits
`10219675314392290314` might index into a non-grid string from the
original post: its words, its characters, the 42-char address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, the token `9vw04`, the
36-char mask, or the post's own alphabet. Variants: 0-based vs 1-based
(0 invalid, shown `?`, or wrapped modulo length), reversed digit
order, two-digit chunks (`10 21 96 75 31 43 92 29 03 14`), grey digits
as sort keys over the first 20 words, indexing into alphabetically
sorted / de-duplicated word lists, and taking word *d* from each
sentence (sentence *i* with digit *i*, and digits cycling sentences).

## Method

Post text taken verbatim from `sources/gemfinderofx-2024-12-21.md`
(338 chars, 57 whitespace tokens, 61 alphanumeric words, 7 sentences
splitting on `. `). Every variant above was computed exactly; outputs
scored only for readability (recognisable words/phrase) and token
content (`9vw04` or its bigrams `9v vw w0 04`), plus Base58-cleanliness
as a shape check. No candidate was formed or oracle-checked.

Structural fact governing all single-digit variants: a digit is 0–9,
so absolute indexing can only ever reach the **first 10** words /
characters / alphabet letters of any target. The rest of the post and
address is unreachable without an extra mechanism (pairs, cumulative
offsets, modulo) that the hint does not state.

## Evidence

### Address (42 chars) and token strings

| Target | Base | Output |
|---|---|---|
| address | 0 | `cb1cpms5qcrqp11pbqcr` |
| address | 1, wrap | `bvcbs5mr1bq1sccsv1bq` (the two `v`s are just wrap-to-last-char on digit 0) |
| address | 0, reversed digits | `rcqbp11pqrcq5smpc1bc` |
| address | two-digit chunks | `6x??q??kqd` — chunks 96, 75, 92 exceed 42; modulo rescue `6xn8qcskqd` |
| `9vw04` | 0, modulo 5 | `v9wv4vw90v404ww490v4` |
| `9vw04` | 1, modulo 5 | `94v909v4w90w0vv04w90` |
| mask `******9vw04…9vw04` | 0 | `****09v*****0**0****` |

Address outputs are Base58-clean only because the bech32 alphabet
subset is; zero vowels, no token bigram, no readability. Token/mask
outputs contain token bigrams trivially — indexing into the token
itself can only return token characters; the mask's `09v` is digits
9,6,7 landing on mask positions 9,6,7 inside the first embedded
`9vw04`. That is circular, not evidence.

### Post characters and post alphabet

| Target | Base | Output |
|---|---|---|
| post chars (with spaces) | 0 | `oTdoaI  aoyaaddaTaoy` |
| post chars (no spaces) | 0 | `oTdotwaIaoyatddtTaoy` |
| unique chars, appearance order (48) | 0 | `oTdotIw aoyatddtTaoy` |
| unique letters, appearance order (25; post has no `j`) | 0 | `otdoswniaoyasddstaoy` |
| sorted unique letters (= a–z minus `j`) | 0 | `bacbkghfdbedkcckadbe` |
| plain a–z | 0 / 1 | `bacbjghfdbedjccjadbe` / `a?baifgecadcibbi?cad` |
| post chars, two-digit chunks | 0 | `ehlvlByiad` |

All are confined to the first 10 symbols (`Today I wa…` / `a`–`j`).
Vowel-rich but wordless; no token bigram in any of them. The a–z
1-based form is the only one with a vowel pattern resembling text
(`a?baifgecadcibbi?cad`) and it still contains no recognisable
syllable run — chance shape from low digits mapping to early letters.

### Post words

- Words indexed by digit, 0-based (clean words):
  `I Today wanted I been special I something to I do to been wanted
  wanted been Today to I do` — initials `ITwIbsIstIdtbwwbTtId`.
  1-based has two invalid zeros and is no better. Only the first 10
  words are reachable, so the "phrase" is a reshuffle of the opening
  clause; no new information, no token word.
- Alphabetically sorted word list, 0-based: `00 0 000 00 And Address
  all 9vw04 02 00 2 02 And 000 000 And 0 02 00 2`. The `9vw04` here is
  a sorting artifact: numeric tokens sort first, putting `9vw04` at
  index 5, and digit 5 occurs once. Same for `Address`/`all` at
  indices 6/7. Not a signal — any token beginning with a digit would
  land in digit range.
- De-duplicated words, 0-based: same opening-clause reshuffle
  (`I Today wanted I in special ve something to I …`).
- Two-digit chunks into words: `in I ? ? 0 Everything ? to to years`
  (96, 75, 92 out of range for 61 words); modulo rescue inserts
  `000`/`0`. No phrase.

### Order-sort of words (grey digits as sort keys, first 20 words, stable)

- Ascending: `I And Today to been ve wanted many years ve Bitcoin I
  in loved I something special do for now` — initials
  `IATtbvwmyvBIilIssdfn`.
- Descending: `do for now special something I in loved ve Bitcoin I
  wanted many years Today to been ve I And`.
- Raw-token version differs only in punctuation/`I’ve` handling.
  Neither ordering reads as a phrase; ties (digits repeat: 1×5, 2×3,
  3×3, 9×3, 0×2, 4×2) mean the sort is not a true permutation anyway
  (cf. Batch 06 agent 053).

### Take word *d* from each sentence

7 sentences (word counts 7, 9, 5, 22, 11, 5, 2). Sentence *i* taking
word digit-*i*, 0-based: `I I ve want this ? ?` — the last two
sentences (`Address showing proof of funds`, `9vw04 bc1q…`) are too
short for digits 6 and 7. Digits cycling through sentences, 0-based:
`I I ve want this ? ? something in I you private ? ? wanted ? And
have for funds` (initials `IIvwt??siIyp??w?Ahff`); 1-based similar
with different holes. Modulo rescue "works" only by wrapping short
sentences, which manufactures the address and `9vw04` as picks
(wrap artifacts of the 2-word last sentence), and the resulting word
sequence still does not read. Char-*d*-of-word-*i* (first 20 words):
`oIno?i???e?c?na?A?ed`, modulo `oInooisIeeicfnanAIed` — gibberish.

## Verdict

Dead as a direct mechanism. Every non-circular output is either
confined to the first 10 symbols of its target (single digits cannot
address further), wordless, or both; no output contains a token
bigram except where the target already was the token/mask or a
sorting/wrap artifact placed `9vw04` in digit range. Nothing here is
WIF-shaped (all outputs 20 chars or word lists, several containing
`0`/spaces/`?`), and no readability signal rises above reshuffled
opening-clause words. This closes the post/address/token-string
targets for absolute digit indexing, consistent with Batch 06's grid
results; the map, if literal, needs a reach mechanism (pairs failed
here too: out-of-range chunks, gibberish where in range) or a target
whose first 10 symbols are themselves meaningful.

## Next

- Do not re-run absolute indexing into post/address/token/alphabet in
  any base/order variant — space exhausted above.
- If a text target is revisited, it needs a stated reach mechanism
  first (e.g. cumulative offsets into the address, digit = count to
  take rather than position) and must beat the shuffled-digit control
  from Batch 06 agent 060 before any oracle use.
- Candidates: 0. Hits: 0.
