# Agent 028 — Bio + username `GemfinderOfX` clues

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The handle `GemfinderOfX` and bio "I love Bitcoin. I hope you enjoy my
puzzle :)" encode a clue — via word choice (`Gem`/`finder`/`Of`/`X`),
capitalisation, anagrams, letter/word lengths, first letters, the
smiley, or a link from "gem" to the grid colours or from the text to
the token `9vw04` — beyond their plain meaning.

## Method

Read `README.md`, `PUZZLE.md`, `HINTS.md`, all of `sources/` (26 posts),
and the batch-01/02 READMEs. Parsed the handle and bio mechanically
(lengths, capitals, A1Z26 values, repeats, reversals, first/last
letters, token-character overlap) and cross-checked every letter
against the grid's colour classes from batch 01 (`data/grid.txt`).
One web search for the phrase "gem finder" in crypto usage. No
candidates were generated, so the oracle was not run.

## Evidence

### 0. Provenance problem (decisive)

- `PUZZLE.md` records the bio with no date; it is the profile text as
  collected 2026-12-11, not shown to be the December 2024 bio.
- The handle was **not** `GemfinderOfX` when the puzzle was posted:
  Wayback captures of the author's January 2025 posts sit under
  `twitter.com/IrrationalLibs/...`, and the source files repeatedly
  call `IrrationalLibs` "the name the account went by in January 2025"
  (e.g. `sources/gemfinderofx-2025-01-01.md`,
  `sources/gemfinderofx-2025-01-13-1878634169410203733.md`; same author
  ID throughout). `GemfinderOfX` is a later rename (in use by the
  2026-02-13 capture).
- The author insists "Everything for the private key can be found
  within this message" / "All the clues are in the post" (`HINTS.md`).
  A handle adopted after January 2025 cannot be part of the original
  post. Caveat: the *display name* in Dec 2024 is unknown from the
  repo — "Gem Finder" could have been the display name while the
  handle was `IrrationalLibs`. Until an archived profile settles that,
  every handle reading below is provisional.

### 1. Username parse and capitalisation

- `GemfinderOfX` = `Gem` + `finder` + `Of` + `X`, lengths 3+6+2+1 = 12.
  Capitals are exactly the segment initials **G** (pos 1), **O**
  (pos 10), **X** (pos 12); note `finder` keeps a lowercase `f`, so
  the segmentation is `Gemfinder|Of|X`, not `Gem|Finder|Of|X` —
  ordinary camel-case handle styling, no extra signal.
- `OfX` reads plainly as "of X" (the platform). `X` as Roman 10,
  unknown variable, or multiplication sign: nothing in the post,
  token, or hints selects one. A skip-cipher N=10 (2026-03-01 hint
  leaves N unspecified) is compatible but unsupported — 10 is also
  the count of digit symbols and of agents per batch; post hoc.
- A1Z26: `Gem`=25, `finder`=56, `Of`=21, `X`=24, total 126. 21 =
  grid rows and 126 = 21x6 are the kind of hits any 12-letter string
  produces against this puzzle's many numbers (21, 50, 26, 36, 52,
  525, 1050); no mechanism attaches to them. Capital-position binary
  `100000000101` = 2053, nothing.
- Repeats: `e` and `f` each occur twice, all other letters once.
  Superficially echoes the token hint ("all 5 appear 2 times"), but
  the repeats fall out of the English words (`G**e**m`/`find**e**r`,
  `**f**inder`/`O**f**`); no reading uses them.
- Anagrams/reversal: letter multiset `deeffgimnorx`; reversal
  `XfOrednifmeG`. No clean anagram or mirror reading (the author's
  mirror hint does not rescue it).

### 2. "Gem" and the grid colours — the one real coincidence

- Batch 01: colour is a pure function of letter; the special set is
  {G, M} blue, {N} lavender, {O} grey, everything else white/pink.
  **All four special letters occur in `GemfinderOfX`** — **G**e**m**-
  fi**n**der**O**fX — in the order G, M, N, O (which is also simply
  alphabetical). The handle has 10 distinct letters; a random
  10-letter subset of 26 containing all 4 specials has probability
  C(22,6)/C(26,10) = 74,613/5,311,735 ≈ 1.4%.
- Why this is still weak: (a) the handle is English words, not a
  random letter set — `Gem`, `finder`, `Of` bring G/M/N/O for free;
  (b) the overlap was noticed post hoc among many possible
  coincidences; (c) only G and O are initials/capitals — M and N are
  buried mid-word, so no initials mechanism; (d) the rename timing
  (point 0) means the handle may have been chosen *after* the grid,
  in which case it can at most reflect the puzzle, not encode it.
- Gemstone-colour reading: blue ≈ sapphire, lavender ≈ amethyst,
  pink/white ≈ rose quartz/diamond, grey ≈ ? The palette is pastel
  (batch 01 medians ~(170,197,233), ~(199,197,235), ~(219,135,224)),
  with no ruby-red or emerald-green; colour carries zero bits beyond
  letter identity. "Gem" needs no puzzle explanation: in crypto slang
  a "gem" is a little-known, undervalued token and "gem hunting /
  finder" is generic vocabulary for seeking one
  (https://crypto-economy.com/glossary/gem/,
  https://blockspot.io/crypto-dictionary/gem/). A person posting a
  0.02 BTC puzzle calling himself a gem finder is branding, and the
  puzzle itself is the hidden gem.

### 3. Bio mechanics

- "I love Bitcoin. I hope you enjoy my puzzle :)" — 45 chars, 36
  without spaces, 33 letters. The 36 equals the mask-example length
  (`******9vw04********************9vw04`), but only by counting the
  period and the smiley; no alignment mechanism is suggested, and 36
  is one of many numbers in play. Coincidence until proven otherwise.
- Word lengths: 1-4-7 / 1-4-3-5-2-6. First letters `IlBIhyemp`,
  last letters `IenIeuyye` — no acrostic. Capitals are just `I`, `I`,
  and the proper noun `Bitcoin`. A1Z26 letter sum 462; vowels 15,
  consonants 18. Nothing maps to 9/4/0, the mask offsets (6, 20, 25),
  or the grid (21, 50).
- Content mirrors the post ("I've loved it", "best of luck", enjoy
  the puzzle) — consistent with a friendly profile line, and with
  the author's plain statements elsewhere. No misspellings, unlike
  the deliberate `Brian`/`hit`/`imagine` in the hints (batch 02), so
  the bio does not participate in that flagged channel.
- Smiley `:)`: colon + parenthesis. Its mirror `(:` is the only
  tie to the mirror hint, and it is generic punctuation, also used
  in spirit by the author's later emoji (`😊`, `😉`, `😂` in
  `HINTS.md`). No digit/letter value attaches.

### 4. Token link

- Handle contains none of `9 v w 0 4`; bio contains `v` once
  ("love") and no `w`, `9`, `0`, `4`. `X` pairs in the grid are
  ordinary white/pink (20 pairs, batch 01), so `X` is not a marked
  grid letter. No path from handle/bio to `9vw04` or its batch-02
  repair `9vwo4` (the handle's capital `O` is the ordinary letter in
  "Of", not a zero substitute).

## Candidates / hits

Candidates checked: **0**. Hits: **0**. Nothing here produced a
testable candidate; no oracle run.

## Verdict

**Dead as a standalone clue channel; one weak coincidence carried.**
The handle is a post-puzzle rename (handle was `IrrationalLibs` in
January 2025) and the bio is undated, so neither is established as
part of the original post the author says contains everything. All
mechanical readings (lengths, capitals, A1Z26, acrostics, anagram,
smiley, X=10) are null or post hoc. The sole non-trivial observation
is that the handle contains all four special-colour grid letters
{G, M, N, O} (≈1.4% under a random-letter null, but the words explain
the letters and the rename may postdate the grid) — a marker-grade
coincidence, not a mechanism.

## Next

- Seats 085/086 (account history / `IrrationalLibs` era): date the
  rename and recover the Dec 2024 display name and bio from archived
  profiles. If "Gem Finder" was the display name at posting time,
  re-open the {G,M,N,O} overlap as a possible deliberate marker for
  the special-colour set; if the name and bio both postdate the
  puzzle, close this channel permanently.
- Do not spend candidate generation on handle/bio strings
  (brainwallet-style) unless that provenance check revives them.
