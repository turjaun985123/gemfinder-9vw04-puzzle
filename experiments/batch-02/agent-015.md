# Agent 015 — "Spelling is incorrect on purpose": which words?

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The author's 2025-01-13 post "Also the last hint. the spelling is
incorrect on purpose 😉" (`sources/gemfinderofx-2025-01-13-1878635172754788512.md:22`)
points at specific misspelled words, and the wrong/missing/extra
letters either (a) encode something, (b) flag/pun the concepts they
sit in, or (c) license reading the token `9vw04` as a deliberately
misspelled Base58/grid string. This seat inventories every
misspelling and odd word in all 26 archived posts and tests (a)-(c).

## Method

Read `README.md`, `PUZZLE.md`, `HINTS.md`,
`experiments/batch-01/README.md`, and the transcript block of every
file in `sources/` (26 `.md` files; archivist provenance/screenshot
notes excluded — only author text counted). Each transcript was
checked word by word for misspelling, case anomaly, grammar slip,
slang/abbreviation, and odd phrasing. Edit operations were computed
by hand against the obviously intended word; token/grid shape checks
were done on `data/grid.txt` as text. No builds, tests, or candidate
keys.

Corpus discrepancy found: `HINTS.md` has 27 dated rows but `sources/`
has 26 post files. The 2025-01-13 row `"He's close ngl 😂"`
(`HINTS.md:19`) has no source file, and the two 2026-11-21 rows are
one post in one file (`sources/gemfinderofx-2026-11-21.md:19-23`).
The `ngl` row is inventoried from `HINTS.md` only and marked as such.

## Evidence

### 1. Complete inventory, all 26 posts (+1 HINTS-only row)

Tier A = clear misspelling (wrong word). B = case anomaly.
C = grammar/syntax slip. D = slang/abbreviation/idiom.
"—" = nothing odd found. Missing final periods are pervasive
(15+ posts) and are noted once here, not per row.

| Date | Source file (transcript line) | Oddities |
|---|---|---|
| 2024-12-21 | `gemfinderofx-2024-12-21.md:19-23` | C: "I want to have you all the chance to win" (word order); "0.02 bitcoin ≈ $2,000.00 best of luck" (no punctuation break). B: "Bitcoin" capitalised, then "bitcoin" lowercase, same post; "best" lowercase mid-flow. Fragment: "Address⬇️ showing proof of funds. 9vw04". Token `9vw04` itself (see §4). |
| 2024-12-22 | `gemfinderofx-2024-12-22.md:19` | — "I don't really like rainbows." (plural "rainbows" throughout the corpus, never "rainbow" until 2026-12-08 "Rainbow table".) |
| 2025-01-01 | `gemfinderofx-2025-01-01.md:22` | — |
| 2025-01-02 | `gemfinderofx-2025-01-02.md:22-26` | C/ambiguity: "All 5 of these numbers and letters appear 2 times in the private key example" — each character twice, or the 5-char block twice, is left ambiguous; mask `******9vw04********************9vw04` is 36 chars, not WIF length. |
| 2025-01-04 | `gemfinderofx-2025-01-04-1875410257754882121.md:22` | C: run-on "Every word is a clue sometimes you just need to look in the mirror" (no comma/period). |
| 2025-01-04 | `gemfinderofx-2025-01-04-1875574373853360303.md:22` | — ("I don't like rainbows. Everything else is in the post") |
| 2025-01-05 | `gemfinderofx-2025-01-05-1875737695177339343.md:22` | C: run-on "It's there you just need to find the small thing everybody has overlooked so far". |
| 2025-01-05 | `gemfinderofx-2025-01-05-1875982446598181044.md:22` | — "WIF" (correct acronym, all caps). |
| 2025-01-06 | `gemfinderofx-2025-01-06.md:22` | Image only, no author text. Meme caption "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" (`HINTS.md:16`) is image text, not author-typed; D: "PPL" abbreviation is the meme's, not evidence about author spelling. |
| 2025-01-09 | `gemfinderofx-2025-01-09.md:19` | **A+B: "Nope just your Brian and everything in the post"** — "Brian" for "brain": letters 3-4 transposed (br**ai**n → Br**ia**n) and capitalised like a proper name, mid-sentence. D: "Nope". Context: answer that no software is needed (file line 11). |
| 2025-01-13 | `gemfinderofx-2025-01-13-1878634169410203733.md:22-26` | **A: "I don't like rainbows is a hit"** and **"another hit was a imagine of Daniel shanks"** — "hit" for "hint" twice (missing `n`), "imagine" for "image" (inserted `in`: imag**in**e). C: "a imagine" (wrong article + wrong word); unquoted phrase as subject ("I don't like rainbows is…"). B: "shanks" lowercase surname after capital "Daniel"; "baby step giant step" unhyphenated. Note: same post line 22 spells "hints" correctly: "Some additional hints for you guys." |
| 2025-01-13 | `HINTS.md:19` only, no source file | D: "He's close ngl 😂" — "ngl" slang abbreviation. Unverifiable against a transcript. |
| 2025-01-13 | `gemfinderofx-2025-01-13-1878635172754788512.md:22` | The spelling announcement itself: "Also the last hint. the spelling is incorrect on purpose 😉" — "hint" spelled correctly here; B: lowercase "the" after a full stop; C: fragment "Also the last hint." Archived 4 minutes after the hit/imagine post (02:48:23 vs 02:44:23 UTC, frontmatter of both files). |
| 2026-02-13 | `gemfinderofx-2026-02-13.md:22` | D: "Grind" (imperative slang). Otherwise clean. |
| 2026-03-01 | `gemfinderofx-2026-03-01.md:22` | C: run-on "Every Nth character has something to say there could be a fixed interval skip cipher…". "Nth" capital N is standard. |
| 2026-11-16 | `gemfinderofx-2026-11-16-2122181658984284485.md:19` | GIF only (rainbow over clouds), no text. |
| 2026-11-16 | `gemfinderofx-2026-11-16-2122360200921550936.md:19` | — "Yes" |
| 2026-11-16 | `gemfinderofx-2026-11-16-2122436606015713739.md:22` | "Yes it is a 0 ( zero ) not a "o" and yes it appears as is in the WIF" — B/typography: spaces inside "( zero )", lowercase quoted "o". Content: author insists the token's `0` is zero, not letter o. |
| 2026-11-21 | `gemfinderofx-2026-11-21.md:19-23` | C: "it's meant to be a puzzle remember?" (comma splice); "Everything I've said and wrote has a reason even if technically not "correct"" — "wrote" for "written", scare-quoted "correct". This post (reply to the Base58-has-no-zero objection, file line 11) is the 2026 restatement of the spelling principle: "The main idea of this is not taking things at face value." |
| 2026-11-24 | `gemfinderofx-2026-11-24-2125092863038124541.md:19` | — (rainbow-table/`#`-plate image attached; image text not author spelling). D: "leeway". |
| 2026-11-24 | `gemfinderofx-2026-11-24-2125356189613781186.md:19` | B: "ai" lowercase. C: "the main thing is utility of the repeated hints" (missing "the" before "utility"); "(ai can do it if you couldn't)" (tense). |
| 2026-11-27 | `gemfinderofx-2026-11-27.md:22` | BINGO GIF only, in reply to how `9vw04` fits a WIF when the grid has no lowercase (file line 11; `PUZZLE.md` token section). No author text. |
| 2026-12-08 | `gemfinderofx-2026-12-08-2130391382930112544.md:19` | — D: "headway". |
| 2026-12-08 | `gemfinderofx-2026-12-08-2130427801325154716.md:22` | — "Rainbow table my friend 😊" (first singular "Rainbow"). |
| 2026-12-08 | `gemfinderofx-2026-12-08-2130433759522791891.md:22` | Image only (rainbow-table chain diagram H, R1–R3), no text. |
| 2026-12-09 | `gemfinderofx-2026-12-09-2130463673206616566.md:19` | C: comma splice/run-on "Wouldn't be much of a puzzle if I said so, you got it a few people are so so close"; D: reduplicated "so so". |
| 2026-12-09 | `gemfinderofx-2026-12-09-2130716105316642937.md:19-21` | — |

Outside the posts: bio "I love Bitcoin. I hope you enjoy my puzzle :)"
(`PUZZLE.md`, original-post section) is clean. The account's January
2025 handle was `IrrationalLibs` (provenance notes, e.g.
`gemfinderofx-2025-01-01.md:18`) — an odd word, but a handle, with no
corpus evidence tying it to the spelling hint.

Headline count: exactly **three distinct clear misspellings**
(tier A), four tokens total — `Brian` (2025-01-09), `hit` ×2 and
`imagine` (2025-01-13). Every other oddity in 26 posts is case,
grammar, punctuation, or slang. No tier-A misspelling occurs after
2025-01-13; the 2026 posts' slips are grammatical ("said and wrote",
"is utility", lowercase "ai").

### 2. Scope of the spelling hint

- The announcement was posted minutes after the `hit`/`imagine` post
  and calls itself "the last hint" — its immediate referent is that
  post's spellings (plus lowercase "shanks" in the same sentence).
- `Brian` (2025-01-09) is the only earlier tier-A misspelling, so it
  is almost certainly inside the hint's scope too.
- Deliberateness is provable from the corpus alone: the author
  spells "hints" correctly in the very post containing "hit" ×2
  (`...1878634169410203733.md:22` vs `:24-26`) and "hint" correctly
  in the announcement itself. This is not inability or autocorrect
  noise the author is unaware of; the wrong words are chosen.
- The 2026-11-21 post generalises the principle ("Everything I've
  said and wrote has a reason even if technically not "correct"",
  "not taking things at face value") in direct reply to the
  Base58/`0` objection — i.e. by 2026 the author applies the same
  licence to the token, not just to English words.

### 3. Do the wrong letters encode something?

Edit operations, intended → posted:

| Intended | Posted | Operation | Edit position | Result is |
|---|---|---|---|---|
| brain | Brian | transposition a↔i + capitalise | letters 3–4 of 5 | a man's name |
| hint | hit | deletion of `n` | letter 3 of 4 | a real word (a strike / a match) |
| hint | hit | deletion of `n` | letter 3 of 4 | same |
| image | imagine | insertion of `in` | after letter 4 of 5 | a real word (to picture mentally) |

Tests:

- **Letter stream**: chronological anomaly letters are swap(a,i),
  −n, −n, +(i,n). No ordering of {a,i,i,n,n,n} spells an English
  word or an obvious code ("ainn in", "nnin" for Jan-13-only).
  Including case anomalies (B, s, t, ai) makes it worse, not better.
  No encoding found.
- **Positions/lengths**: edit positions 3, 3, 3, 4 and posted lengths
  5, 3, 3, 7 vs intended 5, 4, 4, 5 show no pattern matching the
  token digits 9, 0, 4 or the mask positions. The repeated identical
  deletion (`hit` twice) reads as consistency of the joke, not data.
- **Common structure**: each error is exactly one Damerau edit and
  lands on another real English word/name. That is the signature of
  a *pun/flag*, not a letter channel: the sentence stays readable,
  the wrong word is deniable, and each wrong word comments on its
  own sentence —
  - "just your **Brian**" (no software needed) → *brain*: think;
    in Bitcoin vocabulary also *brainwallet* (key from a memorised
    passphrase) — noted as a hypothesis only; nothing in the corpus
    says "wallet", and rainbow tables are classically a brainwallet
    attack, which is why this is worth handing to the rainbow seats
    rather than asserting here.
  - "I don't like rainbows is a **hit**" / "another **hit** was…"
    → *hint*, but a "hit" is also exactly what a rainbow-table or
    BSGS search produces when it matches. The misspelling flags
    *which* earlier posts are hints (the rainbow statement, the
    Shanks image) while punning on the search vocabulary.
  - "a **imagine** of Daniel shanks" → *image*: the Shanks meme is
    an image, the puzzle itself is an image, and "imagine" pairs
    with the 2025-01-04 mirror hint ("look in the mirror") and
    "Brian" as mental-picture vocabulary.
- **"Brian" as a name clue**: unsupported. No surname, no other
  Brian, and no person-reference anywhere in the 26 posts; the
  capital B is the only name signal and is equally explained by the
  pun (a name is what makes the transposition land on a real word).
  In the grid, `B` pairs are ordinary white/pink (Batch 01), so the
  grid gives `Brian` no emphasis either. Verdict: name reading is
  the joke's surface, not a pointer to a person.

### 4. Is `9vw04` itself a "misspelling"?

Yes — relative to both alphabets it is claimed to live in, and this
is the same device as §3 applied to the key string:

- **Base58**: `9`, `v`, `w`, `4` are all valid Base58 characters
  (lowercase `v`/`w` included); only `0` is invalid. Correcting
  `0`→`o` or `0`→`O` does **not** fix it — Base58 excludes both,
  which is precisely why they are excluded (look-alikes). The
  author explicitly denies the o-reading anyway: "Yes it is a 0
  ( zero ) not a "o" and yes it appears as is in the WIF"
  (`gemfinderofx-2026-11-16-2122436606015713739.md:22`), then
  concedes the face-value point on 2026-11-21. So if `9vw04` is a
  misspelling of a WIF substring, the correction is not the obvious
  glyph swap; it is some other one-edit (or case) transformation,
  exactly as `hit` is one edit from `hint`.
- **Case**: uppercase `9VW04` is equally Base58-invalid (still the
  `0`), so case-flipping alone fixes nothing — yet when asked how
  lowercase `v`/`w` fit a grid with no lowercase, the author replied
  with a BINGO GIF (2026-11-27), signalling the case mismatch itself
  is a found clue, not an accident.
- **Grid shape**: the grid strictly alternates letter/digit
  (525 pairs, Batch 01). The token's shape digit-letter-letter-
  digit-digit cannot occur in it in any case: `VW` is never adjacent
  in `data/grid.txt` (V and W are adjacent in the letter cycle
  `TUVWYZ…` but always separated by a digit, e.g. row 1 `V8W2`),
  and `9VW04` does not occur. The boundary bigrams `9V` and `W0`
  do occur. So the token is not a grid substring mis-copied; it is
  spelled in a different alphabet/shape on purpose.
- Leetspeak/word readings (`9`→g, `0`→o, `4`→a giving `gvwoa`, etc.)
  produce nothing; `vw` as a word fragment has no corpus support.

## Candidates checked

0. No candidate WIF/keys were constructed or tested in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

The spelling channel is real, tiny, and deliberate: three distinct
misspellings (`Brian`, `hit` ×2, `imagine`), all in 2025-01-09/13,
each one edit from the intended word and landing on another real
word, with correct spellings of "hint(s)" in the same posts proving
intent. The wrong letters do not spell or encode anything testable;
their function is flagging + punning — they mark the brain/no-
software claim, the rainbow hint, and the Shanks image as the load-
bearing clues, in search vocabulary ("hit") and mental-image
vocabulary ("Brian", "imagine", mirror). "Brian" as a person's name
is unsupported by the corpus. The token `9vw04` is the same device
applied to the key: deliberately misspelled relative to Base58
(the `0`, which no o/O swap can repair) and relative to the grid
(lowercase, digit-letter-letter-digit-digit shape), with the author
confirming both the `0` and, via BINGO, the case mismatch are
intentional. What the correct "spelling" of the token inside a real
WIF is remains open — that is a transformation question, not a
letter-extraction one.

## Next step

Hand to the token seats: enumerate one-edit corrections of `9vw04`
as the spelling hint licenses — `0`→each Base58 character, case
flips of `v`/`w`, transpositions/deletion/insertion mirroring the
three English edit types (swap, delete, insert) — and test each
corrected block at the mask's two positions against WIF structure,
rather than searching for the literal string. Hand the
brain/brainwallet pun to the rainbow-table seats as a labelled
hypothesis. Fix the corpus gap when convenient: archive the
2025-01-13 "He's close ngl 😂" post into `sources/` (currently
`HINTS.md:19` only).
