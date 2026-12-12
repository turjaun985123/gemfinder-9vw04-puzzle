# Agent 261 — New author posts since 2026-12-11 grey hint (Batch 27, seat 261)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Public web search/fetch only. No live browser, no contacting the
author, counts only, cap 20,000 (0 candidates used). No commit.
Script: `tools/ci/check_261_pub.py` (offline count assertions only,
no network; not run locally per CI-only law, syntax to be CI-checked).

**Verdict: no new operational item found in the public web index
as of 2026-12-12 ~04:21 UTC.** That is *not* proof no new post
exists: the 2026-12-11 grey-map hint itself is absent from every
public index fetched, so an image-only follow-up would be equally
invisible. A live-browser check of the author's X timeline/replies
is still required to close this seat's question (flagged in §4;
no such visit was made or is claimed here).

## 1. Baseline in repo (read first)

- `HINTS.md`: header "26 posts, 31 hint records"; last row
  2026-12-11, image-only mirror cartoon: "Those grey numbers
  aren't shift instructions — they're a map. They tell you which
  characters to take, and in what order."
- `sources/gemfinderofx-2026-12-11.md`: url
  https://x.com/GemfinderOfX/status/2131392651085906022 ,
  date 2026-12-11, time shown 8:16 PM Dec 11, 2026 (reader
  local), read live 2026-12-11 21:57 +06, 0 replies / 3 likes /
  96 views at reading. This is the cutoff for "new since".
- `sources/` listing: 54 entries, 27 of them `.md`; newest
  source file is the 2026-12-11 one above (no 2026-12-12 file,
  no screenshot for it in the listing). Previous newest:
  2026-12-09 privatekeys.pw post
  (2130716105316642937) and 2026-12-08 rainbow-table posts.

## 2. Searches run (11) and fetches (5 pages)

Queries (all 2026-12-12, public search only):

1. `GemfinderOfX 9vw04 puzzle hint`
2. `"GemfinderOfX" December 2026`
3. `"9vw04" Bitcoin puzzle grey numbers map`
4. `site:x.com GemfinderOfX` → **no results**
5. `"grey numbers aren't shift instructions" OR "grey numbers" "9vw04"`
   → no relevant result (generic grey-numbering pages)
6. `"Gem Finder" "9vw04" December 11 2026 OR December 12 2026`
7. `"2131392651085906022" OR "GemfinderOfX" rainbow table December 2026`
   → the grey-hint status id itself is **not indexed**
8. `"privatekeys.pw/puzzles/9vw04" OR "9vw04" WIF puzzle hints`
   → no relevant result
9. `GemfinderOfX X post hint mirror grey` → no relevant result
10. `"9vw04" puzzle solved OR unsolved December 2026`
11. `"GemfinderOfX" OR "Gem Finder" rainbow table privatekeys`

Relevant hits across all 11: exactly 2 sites
(writteninbitcoin.com, puzzles.agntn.dev). Everything else was
unrelated (hashkeys.space directories, Gemini/Gems news, etc.).

Pages fetched (text fetch, not a live-browser visit; crawl stamp
2026-12-12 04:21 UTC on each):

- https://writteninbitcoin.com/en/puzzles/gem-finder
- https://puzzles.agntn.dev/authors
- https://puzzles.agntn.dev/authors/gemfinderofx
- https://puzzles.agntn.dev/collections/9vw04
- https://puzzles.agntn.dev/llms.txt (index only; lists the
  9vw04 collection, no dated hint content)

## 3. What the public record actually shows (archive)

### writteninbitcoin.com — stale, pre-dates even Nov/Dec hints

- URL: https://writteninbitcoin.com/en/puzzles/gem-finder
- Page "Updated: 2026-12-11T05:26:10.217Z" (i.e. before the
  grey hint that evening), last crawl ~23 h before fetch.
- Claims: "Latest: The author's most recent hint, on 1 March
  2026" (skip cipher,
  https://x.com/GemfinderOfX/status/2027938957112279215 );
  "not been solved at our check on 25 November 2026"; prize
  address not spent since posting; holds 0.0202076 BTC.
- Its official/discussion list ends at 1 Mar 2026. It does not
  mention the Nov 16–27 or Dec 8–11 posts already in repo
  `HINTS.md`, let alone anything after Dec 11.
- Reading: this index lags the author by >9 months of hints.
  Its silence about post-Dec-11 posts carries ~no weight.

### puzzles.agntn.dev — current to 2026-12-09, no Dec 11 grey hint

- Author page: https://puzzles.agntn.dev/authors/gemfinderofx
  — "Published the 9vw04 Bitcoin puzzle on X in December 2024
  and added hints through December 2026"; "December brought
  'Rainbow table my friend 😊' and a rainbow table diagram.
  The prize was still unspent on December 10, 2026."
  Still unsolved, 0.0202076 BTC, 1 collection.
- Collection page: https://puzzles.agntn.dev/collections/9vw04
  — "The record keeps twenty-six posts, from the announcement
  to December 2026"; hint table and numbered hint list (31
  records) end at:
  - 2026-12-08 "A few of you guys are making good headway…"
    (2130391382930112544), "Rainbow table my friend 😊",
    rainbow-table diagram (2130433759522791891)
  - 2026-12-09 "…a few people are so so close"
    (2130463673206616566)
  - 2026-12-09 "This is a good starting place…"
    + https://privatekeys.pw/puzzles/9vw04
    (2130716105316642937)
  - **No 2026-12-11 grey-map entry, nothing dated after
    2026-12-09.** Prize: "On December 10, 2026, the address
    still held 2,020,760 sats… record remains `unsolved`."
- Authors index: https://puzzles.agntn.dev/authors — same
  one-line summary ("added hints through December 2026"),
  crawled 2026-12-12 04:21 UTC.
- Reading: best public index found, and it is already 1 known
  author post behind the repo (missing Dec 11). Absence of a
  Dec 12 post here is weak evidence only.

### Direct X indexing

- `site:x.com GemfinderOfX`: no results. The grey-hint status
  id and its exact quoted phrase return no relevant hit.
  Conclusion: X posts by this author — especially image-only
  ones with no caption — are not reachable via public search
  in this environment.

## 4. Flagged: live-browser check still needed (not done here)

To actually answer "any new author post since 2026-12-11
20:16 reader-local / status 2131392651085906022", a live
browser session must check, and archive with URL/date/screenshot
into `sources/` if found:

1. https://x.com/GemfinderOfX timeline (posts + replies tabs)
   for anything after 2026-12-11, including image/GIF-only
   posts and replies to other users (most prior hints were
   replies).
2. Replies/quote-posts under status 2131392651085906022
   (0 replies at repo reading 2026-12-11 21:57 +06).
3. Whether the Dec 11 post was edited, deleted, or pinned.

This seat did not visit X and claims no such check. No author
contact of any kind was made.

## 5. Verdict

- New author posts since the 2026-12-11 grey hint found in
  public search/fetch: **0**.
- New operational item (new hint, correction, solve claim,
  prize movement) in the public record: **none**. Latest
  public-index facts remain: unsolved, prize unspent as of
  2026-12-10 (agntn) / 2026-11-25 (writteninbitcoin).
- Confidence limit, stated plainly: both indexes lag the repo
  (agntn by the Dec 11 post itself; writteninbitcoin by all
  Nov–Dec posts), and X is unindexed here. The only way to
  close the gap is the live-browser check in §4. Until then,
  batch work should treat the Dec 11 grey-map hint as the
  latest known author word, with this seat as a dated
  negative search (2026-12-12), not as proof of silence.
