# Agent 026 — Misspellings inventory: independent verification + extension

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

Agent 015's inventory (`experiments/batch-02/agent-015.md`) is either
complete — exactly three distinct clear misspellings (`Brian`,
`hit` ×2, `imagine`), everything else case/grammar/slang — or it
missed a second channel: punctuation, capitalisation, emoji, line
breaks, or repeated phrases encoding data across the 26 posts, or a
style fingerprint showing generated/template text (which would make
surface anomalies artefacts, not clues).

## Method

Re-extracted the transcript block of all 26 `sources/*.md` files
independently (22 text posts, 4 media-only: 2025-01-06 Shanks photo,
2026-11-16 rainbow GIF, 2026-11-27 BINGO GIF, 2026-12-08 chains
diagram), re-checked every agent-015 row against its cited line, then
counted mechanically: terminal punctuation, commas/quotes/parens,
capitalised words, emoji (codepoints), paragraph breaks, repeated
word n-grams (n=2–6), first/last words, sentence initials. Archivist
provenance, screenshot notes, markdown escapes (`\*` in the mask) and
image-internal text excluded from author counts. No builds, tests,
or candidate keys.

## Evidence

### 1. Agent 015 verified, with three corrections

Confirmed exactly as cited:

- `Brian` for brain, transposed + capitalised mid-sentence
  (`sources/gemfinderofx-2025-01-09.md:19`).
- `hit` ×2 for hint and `imagine` for image, with correct `hints`
  in the same post (`sources/gemfinderofx-2025-01-13-1878634169410203733.md:22-26`),
  lowercase `shanks` after capital `Daniel` (same file `:26`).
- Spelling announcement 4 minutes later, lowercase `the` after a
  full stop, `hint` spelled correctly
  (`sources/gemfinderofx-2025-01-13-1878635172754788512.md:22`;
  archive times 02:44:23 / 02:48:23 UTC in the two frontmatters).
- No clear misspelling after 2025-01-13; 2026 slips are grammatical
  only: `said and wrote`
  (`sources/gemfinderofx-2026-11-21.md:19`), `is utility` + lowercase
  `ai` (`sources/gemfinderofx-2026-11-24-2125356189613781186.md:19`).
- Every other agent-015 row (run-ons 2025-01-04/05 and 2026-03-01,
  `Bitcoin`/`bitcoin` in one post
  `sources/gemfinderofx-2024-12-21.md:19`, `( zero )` spacing
  `sources/gemfinderofx-2026-11-16-2122436606015713739.md:22`,
  `so so` 2026-12-09) checks out at the cited line.

Corrections / omissions in agent 015:

1. **Corpus arithmetic.** `HINTS.md` has 27 dated rows vs 26 source
   files, but not only for the stated reasons. Full reconciliation:
   26 files + 1 HINTS-only row (`He's close ngl 😂`, `HINTS.md:19`)
   + 1 split (the single 2026-11-21 post is two rows, `HINTS.md:25-26`)
   − 1 merge (the 2026-11-16 rainbow GIF and the separate `Yes` post
   are one row, `HINTS.md:23`) = 27.
2. **Two sign-offs missed**, both load-bearing for §4–5 below:
   `Good luck` as its own paragraph
   (`sources/gemfinderofx-2025-01-02.md:26`) and `Best of luck 💪`
   (`sources/gemfinderofx-2026-11-21.md:23`, absent from `HINTS.md`
   entirely). Agent 015's 2026-11-21 row cites `:19-23` but never
   mentions line 23.
3. **The 2026-11-21 post re-attaches the spelling note.** Its image
   is "a cropped screenshot of the author's own January 13 note that
   the spelling is incorrect on purpose"
   (`sources/gemfinderofx-2026-11-21.md:29`). So the author did not
   merely restate the principle in words in 2026 — they re-posted
   the 2025 spelling announcement itself, in reply to the Base58
   `0` objection. This strengthens agent 015 §2/§4 (spelling licence
   applied to the token) beyond what agent 015 claimed.

Also missed, minor: `Address⬇️` has no space before the emoji
(`sources/gemfinderofx-2024-12-21.md:21`); sentence-initial `And`
twice (2024-12-21 `:19`, 2025-01-13 `:26`); `headway`/`leeway` are
ordinary words, not slang.

### 2. Punctuation: one strong habit, no channel

Across the 22 text posts: only **2 prose commas total** (2026-11-21
`correct, it's…` and `…so, you got it…` 2026-12-09; the third comma
in the corpus is the numeric separator in `$2,000.00`), 1 question mark, 2 exclamation marks, 1 ellipsis
(`post… you`, `sources/gemfinderofx-2025-01-01.md:22`), 2 parenthesis
pairs (`( zero )`, `(ai can do it…)`), 4 quote pairs (`“baby step
giant step”`, `“o”`, `“correct”`, `“🌈”`), zero semicolons, zero
hyphens/dashes, zero straight apostrophes/quotes (all 15 apostrophes
are curly `’`, all quotes curly — consistent with platform/archivist
typography, so glyph shape is **not** usable as author encoding).

Terminal punctuation: only 3 of 22 text posts end with a full stop
(2024-12-22, 2025-01-01, 2026-11-24 leeway post); 18 end with no
terminal `.`/`!`/`?` at all (bare word, emoji, quote, address, or
link). Agent 015's "15+ posts" understates it. But the pattern is
uniform — missing final period is the default in both 2024-25 and
2026 posts, present-period posts are scattered (Dec, Jan, Nov) with
no clustering around hint posts. A binary channel needs contrast;
here the "marked" state (period present) is 3/22 and correlates with
nothing (one is the rainbow post, two are not). Verdict: habit, not
encoding. The same applies to run-ons/comma splices (≥6 posts,
both eras): they are what comma-avoidance looks like, not placed
anomalies. The single `( zero )` spacing is the only space-before-
punctuation in the corpus — isolated, and in the one post whose
whole job is pointing at a character, so emphasis is the parsimonious
reading.

### 3. Capitalisation: confirms agent 015, adds nothing new

Capitalised-word census is fully explained by sentence starts, `I`
(×14), `WIF` (×3, the only all-caps word), `Bitcoin` ×2 vs `bitcoin`
×1, `Daniel`/`shanks`, `Nth`, `Rainbow` (sentence-initial,
2026-12-08) vs `rainbows` ×3 lowercase, `Best` (2026-11-21) vs
`best` (2024-12-21, after `$2,000.00` with no full stop). Exactly
one lowercase sentence start in the corpus: `the spelling…`
(2025-01-13). That singularity cuts both ways: it is either part of
the deliberate-incorrectness display in the announcement itself
(most likely — the post performs its own claim) or noise; it cannot
be a channel, being n=1. `Brian` remains the only capitalised
common noun mid-sentence. No capital-letter acrostic: sentence
initials across all text posts read
`TIAIEAIAAREIEIWNSYIAtTAGEYYYIEBGIIARWT`, post initials
`TIAARIIWNSATEYYYGIARWT` — no word, no Base58-shaped string, and
the three `YYY` are just the three `Yes…` replies of Nov 2026.

### 4. Emoji: five tokens, all final or deictic, no sequence

Author emoji in sources, complete list: `⬇️` (2024-12-21, glued to
`Address`, pointing at the address/token below), `😉`
(2025-01-13 spelling announcement, final), `💪` (2026-11-21
sign-off, final), `🌈` (2026-11-24, quoted as the hint symbol
itself, final), `😊` (2026-12-08, final). Plus HINTS-only `😂`
(`HINTS.md:19`, unverifiable). Properties: never more than one per
post, never repeated, always post-final except the deictic arrow,
each semantically transparent (wink = "on purpose", rainbow = the
hint, flex/smile = encouragement). Five distinct symbols in five
posts over two years cannot carry a key channel; their placement
(final, after unpunctuated text) is exactly the author's
full-stop substitute, consistent with §2. The `😉` is the only one
with meta meaning and it reinforces, not extends, the spelling hint.

### 5. Line breaks: functional blocks only

17 of 22 text posts are single-paragraph. The 5 multi-paragraph
posts break only at functional boundaries: original post
(prose / `Address…9vw04` / address,
`sources/gemfinderofx-2024-12-21.md:19-23`), mask post
(claim / mask / `Good luck`,
`sources/gemfinderofx-2025-01-02.md:22-26`), hit/imagine post
(intro / rainbow-hit line / Shanks line,
`sources/gemfinderofx-2025-01-13-1878634169410203733.md:22-26`),
2026-11-21 (reply / thesis sentence / sign-off, `:19-23`), link
post (sentence / URL,
`sources/gemfinderofx-2026-12-09-2130716105316642937.md:19-21`).
Paragraph counts 3,3,3,3,2 look temptingly regular but each break
is forced by content type (a mask, an address, a URL cannot sit
mid-sentence); the hit/imagine isolation of `I don't like rainbows
is a hit` on its own line is emphasis of the flagged hint, already
counted by agent 015. No break falls mid-phrase anywhere. Not a
channel.

### 6. Repeated phrases: a small, stable idiolect

Longest repeated n-gram in the corpus is 4 words; no 5-gram repeats.
The repeats, with counts: `in the post` ×3, `I don't like rainbows`
×2 (+ `really` variant ×1), `all the clues are` ×2, `you just need
to` ×2, `yes it is a` ×2, `you guys` ×3, `everything` ×6, `luck` ×4
(`best of luck` ×2 — lowercase 2024, capitalised 2026 — `good luck`
×2), `close` in `really close` / `so so close` (+ HINTS-only
`He's close`). Two near-parallel encouragement templates a fortnight
apart: "I've seen a handful of you guys making some leeway"
(`sources/gemfinderofx-2026-11-24-2125092863038124541.md:19`) and
"A few of you guys are making good headway on the puzzle!"
(`sources/gemfinderofx-2026-12-08-2130391382930112544.md:19`) —
same frame, `leeway`/`headway` swapped. All repeats are either the
puzzle's own slogans (rainbows, clues-in-post, everything) repeated
*because they are the hints being re-asserted*, or social filler
(luck, you guys, close). Nothing repeats with a one-word mutation
of the `hit`/`hint` type except the deliberate misspellings
themselves; `leeway`→`headway` is the closest and both are correct
spellings in parallel slots. No phrase-level encoding found.

### 7. Generated/template fingerprint? No — human, with planted errors

Against generated text: comma rate near zero, run-ons in both eras,
missing terminal periods as default, fragments (`WIF`, `Yes`,
`Grind`, `Also the last hint.`), contractions throughout (15),
slang (`Nope`, `ngl` per HINTS, `Grind`), tense/grammar slips that
persist unchanged in kind from 2024 to 2026 (`have you all the
chance` → `said and wrote`, `is utility`), and a tiny stable
vocabulary (~420 word tokens, `everything`/`clues`/`post`/`luck`
recurring for two years). LLM/template output punctuates, varies
synonyms, and does not keep the same comma allergy and sign-off
habits across a 13-month silence (2025-01-13 → 2026-02-13) and
resume identical. For template: only the encouragement frame (§6)
and the slogan repeats — both explained by a human re-asserting
hints to successive askers. The one non-human-looking feature is
the misspellings themselves: three distinct, each exactly one edit,
each landing on a real word, clustered 2025-01-09/13, announced
4 minutes after the last one, and re-posted as an image in
2026-11-21. That is not a generation artefact; it is the planted
device agent 015 described, and its isolation (nothing else in
26 posts is that clean) is itself the fingerprint of intent.

## Candidates checked

0. No candidate WIF/keys were constructed or tested in this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Agent 015's inventory is verified: `Brian`, `hit` ×2, `imagine`
are the only clear misspellings in 26 posts, deliberate, clustered,
and flagged by the author. The extension finds no second channel:
punctuation (2 prose commas, 3/22 terminal full stops), capitalisation
(one lowercase sentence start — in the spelling announcement
itself), emoji (5 single, final, transparent tokens), line breaks
(functional blocks only), and repeated phrases (max 4-gram, all
slogans or filler) are a consistent human idiolect, not encoding,
and not generated/template text. Two agent-015 omissions matter
for other seats: the `Best of luck 💪` sign-off and, more
importantly, that the 2026-11-21 reply re-attached a screenshot of
the 2025 spelling note — the author personally re-issued the
spelling licence against the Base58 objection, which is the
strongest corpus evidence that `9vw04`'s wrongness is the same
device as `hit`/`Brian`/`imagine`.

## Next

No further spelling/punctuation seat is warranted; this channel is
exhausted at the text level. Remaining text-side loose end is
archival only: capture the HINTS-only `He's close ngl 😂` post
(`HINTS.md:19`) into `sources/` and add the `Best of luck 💪` line
to `HINTS.md`, so counts reconcile 1:1. The actionable handoff
stays agent 015's: token seats should treat `9vw04` as a deliberate
one-edit-class misspelling (swap/delete/insert, as in the three
English cases) rather than a literal WIF substring.
