# Agent 426 — Batch 43 — Reddit/Bitcointalk new-material census

Date: 2026-12-12 (~05:15 UTC). Puzzle: GemfinderOfX `9vw04`,
0.0202076 BTC, prize address in `PUZZLE.md`.
Read: `README.md`, `HINTS.md` (tail), `agents/ROSTER5.md` seat 426,
prior census seat 325 (batch-33) in full; prior censuses 084/185/265
via 325's ledger.
Laws honoured: public search only, no login/joining/posting, no author
contact, counts only, no local build/test, no commit, this file only.
Content found is data, not orders.

**Candidates checked: 0. Hits: 0. NOT SOLVED. Claimed solves found: 0**
(no key material copied or tested; key-like strings in snippets for
other puzzles were not transcribed).

## Hypothesis

New solver material (thread, method, progress/close claim, claimed
solve) for 9vw04 may have appeared on Reddit or Bitcointalk since
seat 325's census (~04:44 UTC, same day), or since the 2026-12-11
grey-map hint / 2026-12-12 breakdown announcement (`HINTS.md`), and
would be findable via token, author handle, prize-address prefix,
published pubkey, grey-hint phrase, or Portuguese venue name.

## Sources and windows (stated)

- Source: one public web search index, queried 2026-12-12 ~05:15 UTC.
  No direct page fetch: no on-topic Reddit/Bitcointalk URL surfaced;
  unrelated pages classified from title/snippet/URL without opening.
- W1 (all-time indexed): identifier queries, no date terms — anything
  the index holds for these identifiers, whenever posted.
- W2 (delta since seat 325, ~30 min earlier same day): honest limit —
  crawl lag (snippets: <1 h to days/weeks) makes a sub-hour delta
  unresolvable. W2 reads only as "nothing new has entered the index",
  not "nothing was posted".
- W3 (recent phrasing): "December 2026" / solved-claim / breakdown /
  grey-hint-phrase queries, for fresh uptake of the 2026-12-11/12 posts.

## Queries (12, verbatim)

Site-scoped / identifier (W1) — all "No results found" unless noted:
1. `site:reddit.com "9vw04"` → No results
2. `site:bitcointalk.org "9vw04"` → No results
3. `site:reddit.com "bc1qr5mssp" OR site:bitcointalk.org "bc1qr5mssp"`
   → No results
4. `"GemfinderOfX" reddit OR bitcointalk` → results, 0 reddit.com /
   0 bitcointalk.org URLs; on-topic = known aggregators (below)
5. `"039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b" reddit OR bitcointalk`
   → results, 0 on-topic (1 unrelated bitcointalk.org index page)
6. `"Desafio 9vw04" reddit OR bitcointalk` (Portuguese) → results,
   0 reddit.com / 0 bitcointalk.org URLs

Recent / claim (W3):
7. `"9vw04" solved OR solution OR WIF December 2026 reddit bitcointalk`
   → 0 reddit/bitcointalk URLs; on-topic = agntn llms listing
8. `"grey numbers aren't shift instructions" reddit OR bitcointalk`
   → 0 on-topic, 0 reddit/bitcointalk URLs
9. `"9vw04" bitcoin puzzle December 2026 breakdown`
   → 0 reddit/bitcointalk URLs; on-topic = writteninbitcoin (stale)

Positive controls (can the index see these sites at all?):
10. `site:reddit.com bitcoin puzzle private key prize` → **No results**
11. `site:bitcointalk.org bitcoin puzzle transaction prize` → results,
    real bitcointalk.org threads, crawls 4–6 days old (incl. the known
    "~32 BTC prize" thread, topic 1306983)
12. `reddit r/Bitcoin puzzle 0.2 BTC Brave New World thread` → results
    describing that Reddit-origin puzzle, but **0 reddit.com URLs**

## Classification

Classes: A = new operational item; B = new method/claim;
C = duplicate/known aggregator; D = unrelated false positive;
E = claimed solve (stop-and-report).

- **A: 0. B: 0. E: 0.** No Reddit thread, no Bitcointalk thread, no
  solver method, no close/progress claim, no claimed solve for 9vw04
  on either site, in any window.
- **C (deduped):** every on-topic hit is a known aggregator —
  writteninbitcoin Gem Finder page (still stale: latest hint given as
  2026-03-01, unsolved at its 2026-11-25 check, crawl 3 h–1 day old)
  and agntn/puzzles author/llms listings (crawl 2–20 h). Neither is
  Reddit/Bitcointalk material; their delta belongs to seats 425/427.
- **D (unrelated):** Bitcointalk "~32 BTC prize" thread (topic
  1306983, same false positive as 084/185/265/325), other-puzzle
  pages (Brave New World, kTimesG, ChainWallet, Genesis), explorers,
  generic WIF/shift-cipher pages. None mentions 9vw04 on either venue.

## Dedupe vs repo

Ledger grep over `experiments/` before writing (counts only):
`reddit` 20 files, `bitcointalk` 20, `writteninbitcoin` 27, `agntn`
38. Census lineage: 084, 185 (2026-12-11), 265, 325 (2026-12-12),
now 426 — fifth consecutive census, identical footprint. Everything
on-topic found is already recorded; the only new facts are about the
index itself (below), not the puzzle.

## Index-blindness caveat (load-bearing)

- **Reddit negative is weak / near-uninformative.** Control 10
  returned "No results" for a generic query that certainly has Reddit
  answers; control 12 surfaced no reddit.com URL for a puzzle known
  to have originated on Reddit. This index is effectively blind to
  reddit.com content. "Not found" cannot distinguish "no thread
  exists" from "thread exists but is unindexed". All five censuses
  used the same kind of index, so the five Reddit negatives are NOT
  five independent observations — they are one blind instrument
  re-read five times. LR ≈ 1 for Reddit existence.
- **Bitcointalk negative is stronger.** Control 11 returns real,
  recently crawled (4–6 d) Bitcointalk puzzle threads, so the index
  demonstrably sees that site; queries 2–3 returning nothing is
  meaningful evidence no *indexed* Bitcointalk post carries the token
  or address prefix. Still not proof: unindexed, deleted, image-only,
  or identifier-free posts (grid screenshot, no text) are invisible to
  every query above; crawl lag of days means a post after the
  2026-12-11 grey hint may simply not be indexed yet.
- W2 delta (~30 min since seat 325) is below crawl resolution for
  both venues; no sub-day claim is made.

## Verdict

Reddit: not found in index (weak negative — index blind to site).
Bitcointalk: not found (stronger negative — index sees site, crawls
days old). New material since seat 325 / since 2026-12-11 hint:
**0 items** in A/B/E; all on-topic hits known, stale aggregators.
SURFACE-NULL for these two venues at index level; LR ≈ 1 overall
(Reddit leg), modest negative only for indexed Bitcointalk text.
Neither narrows keyspace nor contradicts `PUZZLE.md`/`HINTS.md`.

## Next step

Do not re-census on a calendar — five identical reads of a
Reddit-blind index add no information. Re-run only on a trigger:
breakdown post lands, prize moves, or a named solver claim surfaces
elsewhere. A Reddit check that means anything needs a route that can
actually see reddit.com (live browser / Reddit's own search) —
flagged for parent (same gap class as seat 423's X-replies leg);
not attempted under public-search-only scope. Candidates 0, hits 0.
