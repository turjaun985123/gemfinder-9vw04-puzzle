# Agent 084/100 — Batch 09 — Reddit / Bitcointalk / YouTube solver-thread census

Date of census: 2026-12-11. Puzzle: GemfinderOfX `9vw04`, 0.0202076 BTC,
address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (PUZZLE.md, HINTS.md read).

## Hypothesis

If a public solver community exists off X, it should be discoverable by
searching the unique token `9vw04`, the author handle `GemfinderOfX`, and the
prize address on Reddit, Bitcointalk, and YouTube; any such thread/video
would record dates, claimed progress, and methods tried, and might contain
progress not in the author's own hint posts.

## Method

Web search only (no local runs, no keys, no other edits). Search terms used,
verbatim:

1. `9vw04 GemfinderOfX Bitcoin puzzle reddit`
2. `9vw04 Bitcoin puzzle bitcointalk`
3. `"9vw04" Bitcoin puzzle YouTube`
4. `GemfinderOfX puzzle bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
5. `site:reddit.com 9vw04 OR GemfinderOfX`
6. `site:bitcointalk.org 9vw04 Gemfinder`
7. `site:youtube.com 9vw04 bitcoin puzzle`
8. `"Desafio 9vw04" Bitcoin Puzzles youtube` (Portuguese)
9. `"9vw04" privatekeys.pw puzzle`
10. `"9vw04" bitcoin desafio 0.02 BTC` (Portuguese)
11. `"GemfinderOfX" OR "Gem Finder" bitcoin puzzle solver close`
12. `canalqb puzzle bc1qr5mssp github 9vw04`
13. `KryoTutorias 9vw04 ZVqCO1ZCHus youtube bitcoin` (Portuguese)
14. `"bc1qr5mssp" reddit OR bitcointalk OR youtube`

Followed result links only to the two chronicle pages and, from one of them,
to the bitcoinpuzzles.io alliance page and the canalqb GitHub repo (URLs
below). One attempt to open the YouTube video page returned HTTP 429, so its
title/date/description are **not** verified here; it is not retried.

"Verified-found" below means a search result or opened page directly shows
the item is about this puzzle. "Not-found" means no such item appeared for
the terms above — it does **not** prove none exists (unindexed, deleted,
members-only, or differently titled content would be missed).

## Evidence

### Reddit — NOT FOUND

- `site:reddit.com 9vw04 OR GemfinderOfX`: "No results found."
- General queries 1, 4, 11, 14 returned no reddit.com result about this
  puzzle (results were the agntn/writteninbitcoin chronicles and unrelated
  pages). No r/bitcoinpuzzles or other subreddit thread verified.

### Bitcointalk — NOT FOUND

- `site:bitcointalk.org 9vw04 Gemfinder`: "No results found."
- Query 12 surfaced one bitcointalk.org result,
  https://bitcointalk.org/index.php?topic=1306983.6160 — that is the
  long-running "~32 BTC prize" puzzle-transaction thread, **not** a 9vw04
  thread; excluded as unrelated. No dedicated 9vw04 Bitcointalk thread
  verified.

### YouTube — ONE verified video (via third-party link); no others found

- `site:youtube.com 9vw04 bitcoin puzzle` and query 3 returned only
  unrelated Bitcoin-puzzle videos (none mentioning 9vw04/GemfinderOfX in
  title/description snippets).
- Verified-found indirectly: the bitcoinpuzzles.io alliance page (below)
  lists, under "analise de terceiros" (third-party analysis):
  https://www.youtube.com/watch?v=ZVqCO1ZCHus attributed to **KryoTutorias**.
  Title, upload date, claimed progress, and method could not be verified
  (page fetch HTTP 429; search query 13 found no indexed copy).
- HINTS.md records the author on 2025-01-13 saying "He's close ngl 😂"
  about a Portuguese YouTube overview. It is plausible that is this
  KryoTutorias video, but nothing retrieved in this census proves the
  identity, so they are **not** merged here.
- No other YouTube video about 9vw04 verified.

### Adjacent solver venues found instead (not Reddit/Bitcointalk/YouTube)

These surfaced repeatedly and are the actual public solver footprint:

1. **bitcoinpuzzles.io alliance "Desafio 9vw04 (0.02 BTC)"** —
   https://bitcoinpuzzles.io/en/puzzles/aliancas/7
   Public page, members-only chat. Live page (crawled 2026-12-11) shows
   **75 members**, leader CRS, "Last message 2 days ago" (relative to
   crawl); writteninbitcoin's summary said "about 55 members", so it grew.
   Page links the original X post, the KryoTutorias video, canalqb GitHub,
   https://privatekeys.pw/puzzles/9vw04 and the agntn record. No public
   claimed progress/method visible outside the members-only chat.
2. **canalqb GitHub (Portuguese)** —
   https://github.com/canalqb/puzzle_bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
   Created 2025-10-29, 14 commits, writteninbitcoin lists it active
   2025-10-30. Method: `puzzle_analyzer_01.py` splits the grid image into
   cells, flags colours **outside the rainbow hue spectrum**, concatenates
   them to hex, derives demonstrative WIFs, plus a Mersenne (2^31-1)
   pseudo-inverse WIF; repo also has a `Baby_step_Giant_step` directory.
   README itself calls the WIFs demonstrative/fictitious — no claimed
   solution or partial-key progress.
3. **privatekeys.pw** — https://privatekeys.pw/puzzles/9vw04 — author-endorsed
   2026-12-09 as "a good starting place" (HINTS.md); search did not surface
   solver discussion content from it.
4. **Chronicles (status, not solver threads)** —
   https://puzzles.agntn.dev/collections/9vw04 (26 author posts, unsolved;
   address still held 2,020,760 sats on 2026-12-10) and
   https://writteninbitcoin.com/en/puzzles/gem-finder (unsolved at check
   2026-11-25; its "Where to follow and discuss it" list contains only X
   posts, the bitcoinpuzzles.io alliance, canalqb GitHub, and agntn — no
   Reddit, Bitcointalk, or YouTube entry, corroborating the not-found
   results above).

### Claimed progress (all sources)

- No thread/video found claiming a solve or a verified partial key.
- Author-side claims only (HINTS.md): "1 person was really close"
  (2026-11-21), "a few people are so so close" (2026-12-09), Portuguese
  YouTube overview "close" (2025-01-13). Identities/methods behind these
  claims are not in any retrieved public thread.
- Prize unmoved since 2024-11-28 per PUZZLE.md / chronicles above.

## Candidates

0. This was a census seat; no candidate keys generated or tested.

## Hits

0.

## Verdict

Reddit: not found. Bitcointalk: not found. YouTube: exactly one verified
video (KryoTutorias, linked from bitcoinpuzzles.io; metadata unverified due
to HTTP 429), plausibly but not provably the Portuguese overview the author
called "close" on 2025-01-13. The real public solver community lives on
bitcoinpuzzles.io (75-member alliance, chat gated), one Portuguese GitHub
image-analysis repo (non-rainbow-colour → hex → demonstrative WIF method,
no claimed progress), and X replies. No public claimed progress beyond the
author's own "close" remarks exists in anything retrieved; nothing here
narrows the keyspace or contradicts PUZZLE.md/HINTS.md.

## Next step

If solver-community intel is wanted, the only gated source is the
bitcoinpuzzles.io alliance chat (joining = outward action, needs user
approval) and a later retry of the KryoTutorias video page/transcript to
capture its title, date, and method and test the "close" identity. Otherwise
treat off-X public progress as nil and keep effort on the grid/hint
mechanics (rainbow table, BSGS, skip cipher, grey-O map).
