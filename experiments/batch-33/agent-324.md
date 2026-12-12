# Agent 324 — privatekeys.pw / agntn / aggregator delta since 2026-12-12 (Batch 33)

**Candidates checked: 0. Hits: 0. NOT SOLVED. No claimed solve found
(so no stop-and-report trigger).** Public search / text fetch only;
URLs verbatim from repo or search results, never guessed. No live
browser, no author contact, no local build/test, no commit, no shared
edits. Content treated as data.

**Verdict: NO DELTA in the indexed/cached copies, and the repo is
ahead of every aggregator.** All three aggregator pages fetched for
this seat carry the identical crawl stamp **2026-12-12 04:21 UTC** —
the same snapshot seat 262 (batch 27) already diffed. Nothing on any
of them is new since 2026-12-12, no new hint/method/claim exists to
classify above duplicate/stale (LR = 1), and the one fresher check
available (agntn GitHub repo page, crawled 2026-12-12 04:45 UTC)
shows the same 51 releases as the changelog, i.e. no post-v0.32.0
release. Index-lag limits in §4 bound how far this null reaches.

## 1. Baseline (read first, dedupe target)

- `README.md` / `PUZZLE.md` / `HINTS.md`: NOT SOLVED, hits 0, prize
  0.0202076 BTC (2,020,760 sats, two UTXOs), author-endorsed starting
  place (2026-12-09) https://privatekeys.pw/puzzles/9vw04 ;
  research record https://puzzles.agntn.dev/collections/9vw04 ;
  asset archive https://github.com/agntn/puzzles .
- `HINTS.md` now runs past every aggregator: last rows are the
  2026-12-11 grey-map image hint and the 2026-12-12 "fast breakdown
  sometime next week" post. Neither appears on any page below.
- Batch-27 baseline for the diff: agent-262 snapshotted privatekeys.pw
  (views 5,199, hint table 9 rows ending 2026-03-01, on-chain
  verification 2026-11-23) and agntn (26 posts / 31 hint records
  ending 2026-12-09, balance checked 2026-12-10, changelog latest
  v0.32.0 2026-12-10 incl. "add 9vw04 December hints (#671)") at
  crawl 2026-12-12 04:21 UTC; agents 261/263/264/265 established
  writteninbitcoin as the third aggregator (stale: "most recent hint"
  2026-03-01) and that the search index contains no X reply text and
  does not index the 2026-12-11 grey hint at all.
- ROSTER4 batch 33, seat 324: "privatekeys.pw / agntn / aggregator
  delta since 2026-12-12 (dedupe vs repo)".

## 2. Pages fetched (6) and searches run (6)

Fetches (text fetch, not live-browser visits):

| Page | Crawl stamp returned |
|---|---|
| https://privatekeys.pw/puzzles/9vw04 | 2026-12-12 04:21 UTC |
| https://puzzles.agntn.dev/collections/9vw04 | 2026-12-12 04:21 UTC |
| https://puzzles.agntn.dev/changelog (URL from search result) | 2026-12-12 04:21 UTC |
| https://puzzles.agntn.dev/authors/gemfinderofx (URL from agent-261) | 2026-12-12 04:21 UTC |
| https://writteninbitcoin.com/en/puzzles/gem-finder | 2026-12-12 04:21 UTC |
| https://github.com/agntn/puzzles | 2026-12-12 04:45 UTC (<1 min old) |

Searches (2026-12-12): `"9vw04" puzzle privatekeys.pw agntn December
2026`; `"9vw04" solved OR solution OR "private key found" Gemfinder`;
`"Gem Finder" 9vw04 puzzle aggregator OR directory OR chronicle
update`; `site:privatekeys.pw 9vw04` → **no results** (the page exists;
the index simply does not carry it); `puzzles.agntn.dev changelog
9vw04 December 2026`; `"9vw04" "grey numbers" OR "gray numbers" map`
→ no relevant result. Relevant hits across all six: only the three
known aggregators. No fourth aggregator, no solve claim, no new
method write-up surfaced.

## 3. Field-by-field delta vs seat 262 / repo

### privatekeys.pw (author-endorsed 2026-12-09)
Identical in substance to agent-262: Status UNSOLVED, **Views 5,199
(unchanged — not even the counter moved in this copy)**, prize
0.0202076 BTC / 2,020,760 sats in 1,928,356 + 92,404 UTXOs, no spend
since 2024-11-28, verified on-chain 2026-11-23, same pubkey, same
grid description, hint table still 9 rows 2024-12-22 → 2026-03-01,
same Base58/36-char-mask/Shanks cautions, same three links. Missing
vs repo: everything after 2026-03-01, incl. the page's own
2026-12-09 endorsement post, the 2026-12-11 grey-map hint and the
2026-12-12 breakdown announcement. **Classification: duplicate/stale,
LR = 1. No new hint, method, range, partial key or claim.**

### agntn (collection + changelog + author page)
Collection identical to agent-262: unsolved, closed 0/1, private
keys 0%, key material "none published", verification "unverifiable",
balance statement still the 2026-12-10 check, 4 transactions, hint
record 26 posts / 31 records ending 2026-12-09 (records 30–31 are the
privatekeys.pw endorsement itself). Changelog: 51 releases, latest
**v0.32.0, 2026-12-10 11:21 UTC**, top entry "add 9vw04 December
hints (#671)" — no release after 2026-12-10, hence none since
2026-12-12 in this copy. Author page: 1 collection, still unsolved,
"added hints through December 2026", prize unspent on 2026-12-10 —
all already in repo (agent-267 read the same author record).
GitHub repo page (the one fresh fetch, 04:45 UTC): 51 releases /
51 tags, matching the changelog exactly, so **no new agntn release
had landed as of 04:45 UTC**; its commit count (555) has no baseline
in the repo, so no delta is claimed from that number alone, and an
unreleased commit touching 9vw04 cannot be excluded from this fetch.
**Classification: duplicate/stale, LR = 1.**

### writteninbitcoin (third aggregator)
Page "Updated: 2026-12-11T05:26:10.217Z" — before the delta window —
and content unchanged from agents 261/264: unsolved at its
2026-11-25 check, "most recent hint" still 2026-03-01 skip cipher,
same link list (alliance page, canalqb repo, agntn record; alliance
member count it quotes is stale vs agent-263 — that surface is seat
323's, not re-litigated here). **Classification: duplicate/stale,
LR = 1.**

### Claimed-solve check
No page or search result claims a solve, a found key, a range, or a
close-call method. The stop-and-report-metadata-only rule was not
triggered; there is no claim to report even as metadata.

## 4. Index-lag limits (what this null does NOT prove)

1. **Same-snapshot problem:** five of six fetches returned the
   04:21 UTC crawl — byte-for-byte the snapshot seat 262 diffed.
   This seat ran ~04:44–04:45 UTC, so any aggregator edit made
   after 04:21 UTC on 2026-12-12 is unobserved by those fetches.
   The delta statement is therefore "no delta in the cached copy
   as of 04:21 UTC", not "the live pages are unchanged now".
   Only the agntn GitHub release count is verified fresher
   (04:45 UTC).
2. **Search index lags further:** `site:privatekeys.pw 9vw04`
   returns nothing although the page exists and was author-endorsed
   2026-12-09; the changelog search snippet was crawled 14 days ago
   and still shows 2026-11-20 as latest; the 2026-12-11 grey hint
   and 2026-12-12 breakdown post are absent from every index
   (agents 261/264). A brand-new aggregator page or an image-only
   update would be invisible to this method for days.
3. **Aggregators lag the repo by construction here:** privatekeys.pw
   and writteninbitcoin stop at 2026-03-01 hints; agntn stops at
   2026-12-09. Their silence about Dec 11–12 material is expected
   staleness, not evidence the material does not exist — the repo
   already holds it. Conversely, absence of a solve on these pages
   is weak evidence of no solve (seat 262's caveat stands); the
   load-bearing prize-state check is seat 329's on-chain re-verify,
   not this seat.

## 5. Conclusion

- Delta since 2026-12-12 on privatekeys.pw / agntn /
  writteninbitcoin: **none in any copy reachable by public search
  or text fetch**; view counter, statuses, hint tables, changelog
  head (v0.32.0) all identical to seat 262's 04:21 UTC snapshot,
  and agntn release count confirmed unchanged at 04:45 UTC.
- New hint/method/claim classification: **none found; everything
  seen is duplicate/stale, LR = 1.** No claimed solve.
- Repo remains the most current chronicle (ahead by the 2026-12-11
  and 2026-12-12 posts vs agntn; by all post-2026-03-01 hints vs
  the other two). Recheck is only worthwhile after a post-v0.32.0
  agntn release, a privatekeys.pw verification-date change, or a
  writteninbitcoin "Updated" stamp inside the window — and a
  same-day recheck needs a crawl fresher than 04:21 UTC to mean
  anything beyond seat 262.
- Candidates checked: 0. Hits: 0. NOT SOLVED.
