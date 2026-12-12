# Agent 427 — privatekeys.pw / agntn delta since batch 33 (Batch 43)

**Candidates checked: 0. Hits: 0. NOT SOLVED. No claimed solve.**
Public search / text fetch only; URLs verbatim from repo
(batch-33/agent-324.md) or search results. No commit, no other writes.

**Verdict: NO SUBSTANTIVE DELTA since batch 33.** Unlike batch 33,
which re-read the same 2026-12-12 04:21 UTC snapshot as batch 27,
this seat's fetches are fresher — crawled 2026-12-12 05:14 UTC —
so the ~53-minute window since that snapshot is genuinely covered
for the three main pages. The only changed field anywhere is the
privatekeys.pw view counter. Everything else is duplicate/stale,
LR = 1. Repo remains ahead of both aggregators.

## 1. Baseline (dedupe target)

Batch-33 seat 324, snapshot crawl 2026-12-12 04:21 UTC (agntn
GitHub page 04:45 UTC):

- privatekeys.pw: UNSOLVED, views 5,199, prize 0.0202076 BTC /
  2,020,760 sats (1,928,356 + 92,404), on-chain verification
  2026-11-23, hint table 9 rows ending 2026-03-01.
- agntn collection: unsolved, closed 0/1, private keys 0%, key
  material none published, verification unverifiable, balance
  check 2026-12-10, 26 posts / 31 hint records ending 2026-12-09.
- agntn changelog: 51 releases, latest v0.32.0, 2026-12-10
  11:21 UTC, top entry "add 9vw04 December hints (#671)".
- agntn GitHub: 51 releases / 51 tags, 555 commits (04:45 UTC).

## 2. Fetches and searches this seat

Fetches (text fetch, not live-browser visits):

| Page | Crawl stamp returned |
|---|---|
| https://privatekeys.pw/puzzles/9vw04 | 2026-12-12 05:14 UTC |
| https://puzzles.agntn.dev/collections/9vw04 | 2026-12-12 05:14 UTC |
| https://puzzles.agntn.dev/changelog | 2026-12-12 05:14 UTC |
| https://github.com/agntn/puzzles | 2026-12-12 04:45 UTC (unchanged copy) |

Searches (3): `"9vw04" puzzle privatekeys.pw agntn December 2026`;
`"9vw04" solved OR solution Gemfinder`; `puzzles.agntn.dev
changelog 9vw04`. Relevant hits only the known aggregators
(agntn authors/collections/changelog, writteninbitcoin) plus
unrelated hashkeys.space puzzle-#72/#73 directory pages. No new
aggregator, no solve claim, no new method write-up. Search-index
copies lag the fetches (changelog snippet still 15 days old,
showing 2026-11-20 as latest; agntn package snippet still
v0.32.0 published Dec 10) — consistent with seat 324 §4.

## 3. Field-by-field delta vs batch 33

### privatekeys.pw
- Views **5,199 → 5,217 (+18)** — the sole delta on either site.
  A counter increment carries no hint/method/claim content, LR = 1.
- Unchanged: UNSOLVED; prize 0.0202076 BTC / 2,020,760 sats in
  1,928,356 + 92,404 UTXOs; no spend since 2024-11-28; verified
  on-chain 2026-11-23; same grid description and cautions; hint
  table still 9 rows, 2024-12-22 → 2026-03-01; same 3 links.
- Still missing vs repo: everything after 2026-03-01, incl. its
  own 2026-12-09 endorsement, the 2026-12-11 grey-map hint and
  the 2026-12-12 breakdown announcement.
- Classification: duplicate/stale apart from counter, LR = 1.

### agntn (collection + changelog)
- Collection unchanged: unsolved, closed 0/1, private keys 0%,
  key material none published, verification unverifiable, 4
  transactions, balance statement still the 2026-12-10 check
  (2,020,760 sats), 26 posts / 31 hint records ending 2026-12-09
  (records 30–31 the privatekeys.pw endorsement).
- Changelog unchanged: 51 releases, latest v0.32.0,
  2026-12-10 11:21 UTC, top entry #671. No post-v0.32.0 release
  as of the fresh 05:14 UTC crawl.
- GitHub page returned the same 04:45 UTC copy seat 324 read
  (51 releases / 51 tags, 555 commits), so an unreleased commit
  after 04:45 UTC remains unobservable by this method; the fresh
  changelog/collection crawls bound any *released* change.
- Classification: duplicate/stale, LR = 1.

### Claimed-solve check
No page or search result claims a solve, found key, range or
close-call method. Nothing to report even as metadata.

## 4. Limits

1. Freshness is real but narrow: the covered window is
   04:21 → 05:14 UTC on 2026-12-12. Edits after 05:14 UTC are
   unobserved; aggregator silence remains weak evidence (seat 324
   §4 stands — prize state rests on on-chain checks, not here).
2. Search index lags days behind (see §2); a brand-new page or
   image-only update would be invisible to search, though the
   direct fetches above do not depend on the index.
3. The +18 view increment is not attributable (could include
   this programme's own fetches); no inference drawn from it.

## 5. Conclusion

- Delta since batch 33: **view counter +18 only**; statuses, hint
  tables, verification/balance dates and changelog head
  (v0.32.0) identical, now confirmed on a fresher crawl.
- New hint/method/claim: **none; LR = 1.** No claimed solve.
- Recheck trigger unchanged from seat 324: post-v0.32.0 agntn
  release, privatekeys.pw verification-date or hint-table change,
  or the author's promised breakdown landing. Calendar re-census
  of these two pages is not worthwhile.
- Candidates checked: 0. Hits: 0. NOT SOLVED.
