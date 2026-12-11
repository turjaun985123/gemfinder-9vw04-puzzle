# Agent 098/100 — Every author hint vs the grey-map hypothesis

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Desk cross-check only; no local runs, no keys, no other files touched.

## Hypothesis under test (top hypothesis, as inherited)

The grey `O` pairs in the grid (20 pairs; digits in reading order
`10219675314392290314`, per Agent 008 via
`sources/gemfinderofx-2026-12-11.md`) are **not shift instructions but a
map**: the digits select characters from the grid and fix their order,
yielding a **fragment or preimage** (principled length ~20, or ~36 in the
mask shape `******9vw04` + 20 unknown + `9vw04`), which is then completed
to the WIF by hashing (preimage/passphrase route) and/or search
(BSGS / rainbow table / grind). Batch 07: 52 never emerges naturally from
20 grey digits; grey map literal = fragment/intermediate; strongest shape
is a 36-char preimage/passphrase hashed to WIF; a 20-char fragment alone
is dead at every placement, 36 feasible only as prefix, 40 feasible in any
scalar-zone placement. Batch 09 (090): the 20-digit → 20-char →
mask-middle length match is the cleanest structural fit, and the grey
digits' role (shift vs map) is the likeliest near-miss locus.

Two sub-variants are kept distinct where hints discriminate:
**(F)** fragment of the final WIF/scalar, completed by search;
**(P)** preimage/passphrase, hashed to the WIF.

## Method

Every row of the `HINTS.md` table was scored against the hypothesis —
28 rows (the file's header counts 26 posts / 31 hint records; scoring per
table row avoids double-counting same-post records and omitting none),
including the 2026-12-11 grey-map row. Scale: **Fit +1**, **Partial fit
+0.5**, **Neutral 0**, **Partial conflict −0.5**, **Conflict −1**.
Quotes are as recorded in `HINTS.md` (author's spelling preserved).
The defining 2026-12-11 hint is scored but flagged: it *states* the
hypothesis, so it is not independent evidence for it. "Close/headway"
remarks carry no disclosed method (Batch 09, 083/090), so they score
Neutral unless their timing/content bears on the mechanism.

## Evidence — hint-by-hint table

| # | Date | Hint (quote) | Verdict | Why |
|---|---|---|---|---|
| 1 | 2024-12-21 | "Everything for the private key can be found within this message", token `9vw04`, grid image | Fit +1 | Grid is the selection pool; token anchors the fragment/preimage. |
| 2 | 2024-12-22 | "I don't really like rainbows." | Partial +0.5 | Fits "use the grey (non-rainbow) cells"; but later rainbow-table hints force a second, search-side meaning of "rainbow". |
| 3 | 2025-01-01 | "All the clues are in the post… you just aren't looking hard enough." | Fit +1 | Map + pool both in the original grid. |
| 4 | 2025-01-02 | "All 5 of these numbers and letters appear 2 times in the private key example" + `******9vw04********************9vw04` | Neutral 0 | Structural fit is exact (20 unknown middle = 20 grey picks; token twice), but the 36-char mask is not a 51/52-char WIF and literal `0` cannot occur in Base58Check WIF (Batch 09, 081). Fits (P)/fragment-shape, conflicts with literal (F). |
| 5 | 2025-01-04 | "Remember everything and I mean everything. Every word is a clue sometimes you just need to look in the mirror" | Fit +1 | Mirror recurs in the 2026-12-11 image (identical grid on both faces); plausibly doubling/reversal of the 20 picks. Exact mirror operation still unspecified. |
| 6 | 2025-01-04 | "I don't like rainbows. Everything else is in the post" | Partial +0.5 | As #2. |
| 7 | 2025-01-05 | "It's there you just need to find the small thing everybody has overlooked so far" | Fit +1 | Grey `O` pairs are exactly a small, overlooked element; also the Shanks meme's "overlook the obvious" (#9). |
| 8 | 2025-01-05 | "WIF" | Partial +0.5 | Correct endpoint; but hypothesis says the map yields a fragment/preimage, not the WIF directly. |
| 9 | 2025-01-06 | Daniel Shanks meme: "THE FACE YOU MAKE WHEN PPL OVERLOOK THE OBVIOUS" | Partial +0.5 | BSGS fits completing a fragment by search (F); under (P) BSGS has no obvious role. |
| 10 | 2025-01-09 | "Nope just your Brian and everything in the post" (no software needed) | Conflict −1 | Extraction-by-eye fits, but hashing, BSGS, and rainbow tables are software. Full pipeline contradicts the literal claim (Batch 09, 081/082 catalogue this as non-literal). |
| 11 | 2025-01-13 | "Yes it is a WIF and it may not seem possible but I can assure you that it is 100% possible. I don't like rainbows is a hit. And another hit was a imagine of Daniel shanks the creator of 'baby step giant step' and trust me that's very important here" | Partial +0.5 | BSGS "very important" supports (F)-completion; "100% possible" is an assertion, not evidence; rainbow negation still needs the dual-meaning reading. |
| 12 | 2025-01-13 | "He's close ngl 😂" (Portuguese YouTube overview) | Neutral 0 | Method not disclosed in the sources read; cannot be scored for/against (Batch 09, 083/084). |
| 13 | 2025-01-13 | "Also the last hint. the spelling is incorrect on purpose 😉" | Fit +1 | Licenses the `O`/`0` conflation at the heart of the grey map, plus "Brian"/"hit"/"imagine". |
| 14 | 2026-02-13 | "The Bitcoin is still there. All the clues are too. Grind" | Partial +0.5 | "Grind" fits search-completion of a fragment; neutral for pure (P). |
| 15 | 2026-03-01 | "Every Nth character has something to say there could be a fixed interval skip cipher hidden in the sequence" | Partial +0.5 | Selection-from-sequence is the same family as the map; tension: *fixed interval* vs variable grey-digit order. Either the skip cipher is the map's disguise or a rival mechanism. |
| 16 | 2026-11-16 | Rainbow-over-clouds GIF; confirmed "Yes" it is a hint | Partial +0.5 | Rainbow table = completion search; conflicts with literal #2/#6 unless "rainbow" splits into colours (disliked) vs table (used). |
| 17 | 2026-11-16 | "Yes it is a 0 ( zero ) not a 'o' and yes it appears as is in the WIF" | Partial conflict −0.5 | Literally impossible: Base58Check excludes `0` (and `O`). Rescued only under (P), where `0` sits in the preimage, or as a declared technically-not-correct statement (#18). Directly strains (F). |
| 18 | 2026-11-21 | "…it's meant to be a puzzle remember? I've given a lot of clues and 1 person was really close. Everything I've said and wrote has a reason even if technically not 'correct'" | Fit +1 | The author's own licence for the non-literal readings the hypothesis needs (#10, #17); "really close" + later grey correction fits Batch 09/090's near-miss locus. |
| 19 | 2026-11-21 | "The main idea of this is not taking things at face value." | Fit +1 | Grey `O` read as digit `0`; numbers as map, not shifts. |
| 20 | 2026-11-24 | "Good luck to all of you still working on this. I've seen a handful of you guys making some leeway." + rainbow table / `#` plate image | Partial +0.5 | Rainbow table fits completion; the `#` plate element is unexplained by the hypothesis. |
| 21 | 2026-11-24 | "I'd say a little bit of understanding with math would be helpful (ai can do it if you couldn't) but the main thing is utility of the repeated hints '🌈'" | Neutral 0 | Math/AI fits BSGS/hash completion, but "the **main thing** is … 🌈" demotes the grey map from main mechanism to ingredient — a ranking tension, not a contradiction. |
| 22 | 2026-11-27 | BINGO GIF in reply to: how does `9vw04` appear in WIF when grid has no lowercase? | Partial conflict −0.5 | Confirms the question hits the right locus, but grey selection from an uppercase grid cannot itself produce lowercase `v`,`w`. (P) can (hash output), at the cost of token-twice-in-output becoming un-designable; (F) needs an unstated case transform. |
| 23 | 2026-12-08 | "A few of you guys are making good headway on the puzzle!" | Neutral 0 | No method disclosed. |
| 24 | 2026-12-08 | "Rainbow table my friend 😊" | Partial +0.5 | Completion-search ingredient, as #16/#20. |
| 25 | 2026-12-08 | Rainbow-table chain diagram image (H, R1–R3), no text | Partial +0.5 | Hash/reduction chains fit both (P) hashing and rainbow completion; the specific H/R1–R3 structure is not yet mapped to any step. |
| 26 | 2026-12-09 | "Wouldn't be much of a puzzle if I said so, you got it a few people are so so close" | Neutral 0 | No method; timing (two days before the grey-map correction) is circumstantially consistent with 090's near-miss reading but is not scored as fit. |
| 27 | 2026-12-09 | "This is a good starting place if you are attempting my puzzle!" + https://privatekeys.pw/puzzles/9vw04 | Neutral 0 | Role of the site in the pipeline is not established by the sources read; not scored either way. |
| 28 | 2026-12-11 | Image-only (wikiHow mirror cartoon, identical grid both faces): "Those grey numbers aren't shift instructions — they're a map. They tell you which characters to take, and in what order." | Fit +1 ⚠ | States the hypothesis directly — definitional, **not independent evidence**. Mirror framing also re-asserts #5. |

## Score

- Fit (+1): 8 rows (#1, 3, 5, 7, 13, 18, 19, 28)
- Partial fit (+0.5): 11 rows (#2, 6, 8, 9, 11, 14, 15, 16, 20, 24, 25)
- Neutral (0): 6 rows (#4, 12, 21, 23, 26, 27)
- Partial conflict (−0.5): 2 rows (#17, 22)
- Conflict (−1): 1 row (#10)

**Total: +11.5 / 28. Excluding the definitional #28: +10.5 / 27.**
No hint is a hard refutation once the author's own non-literal licence
(#18) is admitted — but that licence is doing real work: without it,
#10 and #17 alone falsify the literal pipeline (Batch 09, 081/082).
The score measures *narrative consistency*, not truth: Batch 07's
controls found grey is **not special** under batch-06 mechanisms (M/G/N
score same/better), so hint-fit must not be mistaken for empirical
confirmation. Any concrete map instantiation still has to beat the
control range through an identical pipeline.

## Residual unexplained hints / open tensions

1. **Literal `0` in the WIF (#17) and lowercase `v`,`w` (#22):** the two
   sharpest residuals. (P) absorbs both only by moving them into the
   preimage, which then makes "appears 2 times in the private key
   example" (#4) a statement about the preimage, not the WIF; (F) needs
   an unstated case/encoding transform. The hypothesis does not yet say
   which, and the hints pull opposite ways.
2. **Map domain unspecified (#28):** digits select/order *what* — grid
   positions, pairs, rows/columns, alphabet cycle? And 20 digits vs
   51/52-char WIF: repeat, per-colour-class, or mirror-double to 40?
   Batch 07 lengths (10/20/36/40/72/80) leave this open.
3. **"Main thing is 🌈" (#21) vs "I don't like rainbows" (#2, #6, #11):**
   the dual-meaning reading (colours disliked, table essential) is
   coherent but is an interpretation, and #21 ranks rainbow above the
   grey map the hypothesis treats as primary.
4. **Fixed-interval skip cipher (#15)** vs variable grey-digit order:
   same mechanism in disguise, or a second selection layer?
5. **No-software (#10)** vs BSGS/rainbow/hash completion (#9, #11, #16,
   #24, #25): reconciled only via #18's non-literal licence.
6. **Unmapped specifics:** the `#` plate (#20), H/R1–R3 chain structure
   (#25), the exact mirror operation (#5/#28 — reverse, double, or
   identity), and whether "Brian"/"hit"/"imagine" (#10/#11) encode
   anything beyond the `O`/`0` device (#13).
7. **Unscorable by design:** "close/headway" remarks (#12, #23, #26) and
   the privatekeys.pw pointer (#27) disclose no method in the sources
   read; they neither support nor strain the hypothesis.

## Verdict

The grey-map → fragment/preimage hypothesis is the most hint-consistent
reading available (+10.5/27 independent of its own defining hint; 19 of
27 rows fit or partially fit, 1 outright conflict), and it is the only
hypothesis the author has stated in falsifiable form. It is **not**
confirmed: its two hardest hints (#17, #22) force a choice between
fragment and preimage sub-variants that the hints themselves pull in
opposite directions, its map domain and 20→52 length route remain
unspecified, and Batch 07 controls deny grey any demonstrated specialness
under mechanisms tested so far. Candidates 0, hits 0.

## Next step

Pin one concrete, author-plausible map instantiation (Batch 07 ranking:
next-matching-digit scan first) with the sub-variant declared in advance
— (F) fragment-with-search or (P) 36-char preimage — and run it in CI
through the identical pipeline as M/G/N controls, with the token-twice
and lowercase/`0` handling specified *before* checking, so a hit or a
clean null both discriminate between sub-variants instead of being
absorbed by the non-literal licence after the fact.
