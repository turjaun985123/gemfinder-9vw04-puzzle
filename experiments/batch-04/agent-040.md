# Agent 040 — privatekeys.pw as author-endorsed starting place: what it implies

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The author's 2026-12-09 endorsement of
https://privatekeys.pw/puzzles/9vw04 ("This is a good starting place if
you are attempting my puzzle!", HINTS.md) might signal that the intended
method is the one privatekeys.pw is normally associated with: a
private-key *range* puzzle, attacked by interval search
(BSGS / Pollard kangaroo / brute force over a published bit range, as
with the Bitcoin puzzle transaction). If so, the page should disclose or
imply a range, a bit length, or search tooling for `9vw04`. The rival
hypothesis is that the endorsement only approves the page as an accurate
orientation summary (facts, hints, oracle), implying nothing about
range search.

## Method

1. Read `PUZZLE.md`, `HINTS.md`, and the batch-01, batch-02 and
   batch-03 `README.md` syntheses.
2. Fetched the endorsed page text directly (browser.open,
   https://privatekeys.pw/puzzles/9vw04; page crawled 2026-12-11) and
   transcribed its contents below (paraphrase, with short verbatim
   quotes for the load-bearing lines).
3. Two web searches for site context
   (`privatekeys.pw puzzles Bitcoin private key range BSGS kangaroo`;
   `privatekeys.pw Private Keys Directory Bitcoin puzzle transaction
   ranges`) to characterise what the site normally does, for contrast
   with this page. No candidates generated, no keys tested, no builds.

## Evidence

### What the page actually says (transcription)

- Title/branding: "Gem Finder's 9vw04 Puzzle - Private Keys Directory".
- Header line: status UNSOLVED, 4,955 views, prize 0.0202076 BTC,
  start date 2024-12-21, address
  `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`.
- Description: an unsolved Bitcoin WIF puzzle by Gem Finder
  (2024-12-21); everything needed is said to be in the short message
  plus the attached coloured character grid (image reproduced).
- Prize wallet: balance 0.0202076 BTC (2,020,760 sats) in two UTXOs of
  1,928,356 and 92,404 sats; no spend since 2024-11-28; prize/unsolved
  status verified on-chain 2026-11-23.
- "What Is Published" table: target format = WIF; puzzle text =
  `9vw04`; grid = 21 visible rows of 50 alternating letters/digits,
  coloured by pair; public key =
  `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`.
  The page stresses the pubkey (exposed by pre-puzzle spends) is "not a
  solution" but an exact offline oracle: derive the compressed pubkey
  from a candidate WIF, compare, then confirm the prize address.
- Grid observations: 1,050 alternating characters; letters in one
  repeating order beginning with `T`; colour by pair (white/pink
  default, blue `M`/`G`, lavender `N`, grey `O`); bottom row touches
  the image edge, so the grid may be a cropped longer sequence.
- Published-hints table: 2024-12-22 rainbows; 2025-01-01 all clues in
  the post; 2025-01-02 token twice in masked example; 2025-01-04
  mirror; 2025-01-05 small overlooked detail + WIF; 2025-01-09 no
  software, "just your Brian"; 2025-01-13 WIF/rainbow/Shanks/BSGS
  important and spelling intentional; 2026-03-01 every-Nth skip cipher.
  Note the table **stops at 2026-03-01**: it omits the later hints in
  HINTS.md (2026-11 rainbow GIF/`0`-in-WIF/BINGO, 2026-12-08 rainbow
  table + chain diagram, the 2026-12-09 endorsement itself).
- Two caveat blockquotes (the most important lines on the page):
  - `9vw04` cannot be copied literally into a WIF (Base58 excludes
    `0`; the 36-char mask is shorter than a 51/52-char WIF), so token,
    spelling, mirror, colours and skip interval are clues to a
    *transformation*, not known key positions.
  - Verbatim: "The Daniel Shanks reference is a published clue, not a
    disclosed private-key range." And, since the author also said no
    software was needed, there is no evidence an unrestricted BSGS
    search is intended.
- Links: only the original X announcement, the agntn/puzzles research
  record, and the prize address on mempool.space. **No range, no bit
  length, no interval bounds, no BSGS/kangaroo instructions, no search
  tools or downloads, no key-listing pages for this puzzle.**

### Site context (why the question arises at all)

privatekeys.pw is a private-key directory: for the Bitcoin puzzle
transaction it enumerates keys by published range (search surfaced e.g.
its "Bitcoin Puzzle #239" key-listing pages, "The complete list of all
possible Bitcoin Puzzle #239 private keys"). That ecosystem is exactly
where interval methods live: known range + exposed pubkey → BSGS or
Pollard kangaroo in ~sqrt(range) steps. So an author pointing solvers
at this site *could* have been hinting "treat mine like those". But the
`9vw04` page is not built like a range-puzzle page: it is a curated
summary record, and it explicitly disclaims the range reading (above).
PUZZLE.md agrees: "No reduced key range has been published."

### What the endorsement therefore implies

1. **Accuracy of the summary, not a method.** "Good starting place"
   most plausibly endorses the page's fact set (prize, address, pubkey
   oracle, grid observations, hint list, Base58 contradiction) as a
   correct orientation for newcomers. It adds no new clue content:
   everything on the page is already in PUZZLE.md/HINTS.md, and its
   hint table is actually *behind* HINTS.md (stops 2026-03-01).
2. **Weak positive for the pubkey-oracle workflow.** The one
   methodological thing the page teaches is verifying a candidate WIF
   offline against the exposed compressed pubkey. Endorsing the page
   is consistent with: derive a candidate from the post/grid, check it
   against the oracle. That matches batch-02/03's picture (token as
   filter/marker, grid-extracted material, transformation clues).
3. **Evidence against unrestricted interval BSGS/kangaroo.** If the
   intended solve were "search a range with BSGS/kangaroo", the
   endorsed page would be a strange place to send people: it publishes
   no range to search and warns there is no evidence unrestricted BSGS
   is intended, citing the author's own "no software / just your
   Brian" line. The author endorsing that page on 2026-12-09, after
   the 2026-12-08 rainbow-table hints, did not correct that caveat.
   BSGS/rainbow remain live only in the bounded forms batch-02/03
   already carry (e.g. BSGS over a grid-bounded/reduced space, rainbow
   table as lookup over some derived set) — the endorsement does not
   widen them.
4. **Not proof of anything stronger.** Endorsement is also cheap
   social signalling (a listing legitimises the puzzle, gathers
   solvers, states the prize). It cannot by itself confirm the page's
   interpretive caveats are the author's own view, only that he was
   content to send solvers there. Treat the caveats as the page
   author's analysis, author-approved as a starting point, not as new
   author hints.

## Candidates / hits

- Candidates checked: 0 (no key material generated or tested).
- Hits: 0.

## Verdict

**Range/interval-search reading: unsupported, and mildly contradicted.**
The endorsed page discloses no range, bit length or tooling, and
explicitly says the Shanks reference is not a disclosed private-key
range and unrestricted BSGS has no supporting evidence. The endorsement
implies the page is an approved *orientation* (facts + pubkey oracle +
contradictions), consistent with a derive-then-verify solve from the
post/grid material. It contributes no new constraint beyond
PUZZLE.md/HINTS.md and should not be cited as author support for
kangaroo/BSGS over an assumed interval.

## Next

1. Do not spend compute on assumed-interval BSGS/kangaroo unless a seat
   first derives a concrete bounded interval from the grid/post (the
   batch-03 hybrid "grid-bounded scalar + BSGS" is the only form this
   evidence leaves open); any such interval must be pre-registered
   before searching.
2. If the page is revisited, watch for updates past its 2026-03-01 hint
   table / 2026-11-23 on-chain verification — a future range or tool
   addition there, given the endorsement, would be a genuine signal.
3. Keep using the page only as a cross-check of public facts (prize,
   UTXOs, pubkey oracle); HINTS.md remains the fuller hint canon.
