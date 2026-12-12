# Agent 533 — Alliance/bitcoinpuzzles + aggregator delta since batch 43 (Batch 54)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Public search/text
fetch only; no live browser, no login/join, no author contact, no
local grind, no commit/shared edits. Counts only; no key material
copied or tested. No claimed solve or prize-movement claim found,
so no stop-and-report trigger. All web content treated as data.

## Verdict

**NO DELTA** in operational/parameter, theme, or claim items since
batch 43 (seats 425/427), corroborated against batch 51 (seat 501)
and HINTS.md (29 rows, latest 2026-12-12 breakdown promise).
New material to classify: **0 parameter, 0 theme, 0 claim; LR = 1**
(weights K 6.4 / P 5.5 / N 88.1 unchanged, per batch-51 README).
Repo remains ahead of every aggregator.

Freshness is asymmetric (see Limits): the alliance page, alliances
index, and agntn GitHub page returned fresh crawls at
2026-12-12 05:34 UTC (~20 min past batch 43's 05:14 UTC snapshot),
while the three aggregator content pages returned the *same cached
crawls* batch 43/51 already read. The null is therefore genuinely
extended only on the first three pages.

## Baseline (batch 43, seats 425/427; batch 51, seat 501)

- Alliance: 76 members, leader CRS, same outbound links
  (original X post, blockchain.com explorer, KryoTutorias video,
  canalqb repo, privatekeys.pw, agntn), chat members-only,
  "last message about 4 hours ago" at 05:14 UTC crawl; alliances
  index exactly one 9vw04 alliance (04:45 UTC crawl).
- privatekeys.pw: UNSOLVED, views 5,217 (5,199 + 18 in batch 43),
  prize 0.0202076 BTC / 2,020,760 sats in 2 UTXOs, on-chain
  verified 2026-11-23, hint table 9 rows ending 2026-03-01.
- agntn collection: unsolved, closed 0/1, private keys 0%, key
  material none published, verification unverifiable, balance
  statement dated 2026-12-10, 26 posts / 31 hint records ending
  2026-12-09. Changelog: 51 releases, latest v0.32.0
  (2026-12-10 11:21 UTC, top entry #671 "add 9vw04 December
  hints"). GitHub: 51 releases/tags, 555 commits (04:45 UTC copy).
- writteninbitcoin: Updated 2026-12-11T05:26:10Z, latest hint
  2026-03-01, unsolved at 2026-11-25 check, alliance count stale
  ~55 (seat 501 re-confirmed at 05:27 UTC crawl).

## Fetches (7 text fetches, 2026-12-12)

| Page | Crawl returned | Delta vs batch 43/51 |
|---|---|---|
| bitcoinpuzzles.io/en/puzzles/aliancas/7 | 05:34 UTC (fresh) | 0: 76 members, leader CRS, same link list, chat members-only, "Last message about 4 hours ago" — same rounded value as 05:14 UTC, consistent with no new message since ~01:xx UTC; no solve/close/method text |
| bitcoinpuzzles.io/en/puzzles/aliancas | 05:34 UTC (fresh; batch 43 had 04:45 copy) | 0: exactly one 9vw04 alliance, 76 members, led by CRS; other alliances unrelated |
| github.com/agntn/puzzles | 05:34 UTC (fresh; batch 43 had 04:45 copy) | 0: 51 releases, 51 tags, 555 commits — no post-v0.32.0 release and no new commit observable |
| privatekeys.pw/puzzles/9vw04 | 05:14 UTC (same copy as batch 43) | 0 by construction: UNSOLVED, views 5,217, 9 hint rows ending 2026-03-01, verified 2026-11-23, 2 UTXOs totalling 2,020,760 sats |
| puzzles.agntn.dev/collections/9vw04 | 05:14 UTC (same copy as batch 43) | 0 by construction: unsolved, closed 0/1, 26 posts / 31 records ending 2026-12-09, balance statement still 2026-12-10, key material none published |
| puzzles.agntn.dev/changelog | 05:14 UTC (same copy as batch 43) | 0 by construction: 51 releases, latest v0.32.0, top entry #671 |
| writteninbitcoin.com/en/puzzles/gem-finder | 05:27 UTC (same copy as seat 501) | 0 by construction: Updated stamp still 2026-12-11T05:26:10.217Z, latest hint 2026-03-01, unsolved at 2026-11-25 check, alliance count still ~55 |

## Searches (3, 2026-12-12)

1. `"9vw04" GemfinderOfX solved OR solution OR breakdown December 2026` (en)
2. `"Desafio 9vw04" bitcoinpuzzles aliança resolvido` (pt)
3. `"9vw04" privatekeys.pw agntn puzzle update` (en)

Puzzle-relevant results: only the known aggregators
(writteninbitcoin gem-finder page, agntn collections index showing
9vw04 "open"). Remaining hits were unrelated puzzle noise
(including other puzzles' directory/solution pages, excluded
without copying any key material). New venues: 0. Solve, close,
breakdown, or method claims for 9vw04: 0.

## Classification and dedupe vs repo

- Parameter items (sourced axis/interval/order/endpoint/pool
  values): **0 new.** Nothing on any page names a new N, axis,
  ordering, hash, or range; the aggregators' hint tables still end
  at or before 2026-12-09 (agntn) / 2026-03-01 (privatekeys.pw,
  writteninbitcoin), all duplicates of HINTS.md rows. The
  2026-12-11 grey-map hint and 2026-12-12 breakdown promise remain
  absent from every aggregator — repo ahead, as in batches 43/51.
- Theme items: **0 new** (theme would be LR = 1 regardless). No
  new rainbow/mirror/Shanks framing appeared; existing mentions
  are the same stale copies.
- Claim items: **0.** No claimed solve, no prize-movement claim,
  no close-call method. Aggregator status fields all still read
  unsolved/open with the prize intact at their last checks.
- Dedupe counts (files mentioning term, experiments/ + top docs,
  this seat): bitcoinpuzzles 25, privatekeys 68, agntn 49,
  writteninbitcoin 38, KryoTutorias 23, canalqb 27 (batch 43:
  19/61/38/26/17/21 — growth is the programme's own later seats).
  Every venue/item seen is already in the ledger.

## Limits

- Gated alliance chat remains unobserved (joining needs approval;
  not attempted) — public fields only. "Last message about 4
  hours ago" is a rounded relative stamp; a message inside the
  rounding window cannot be excluded from this field alone, but
  member count, leader, links, and index entry are all unchanged
  on a fresh crawl.
- privatekeys.pw, agntn collection/changelog, and
  writteninbitcoin returned cached crawls identical to batch
  43/51; edits to those pages after 05:14 / 05:27 UTC are
  unobserved by this seat. The fresh agntn GitHub crawl (555
  commits, 51 releases/tags) bounds any *released or committed*
  agntn change up to 05:34 UTC.
- Search-index lag unchanged (batches 43/51): index silence is
  weak evidence; direct fetches carry the weight here.
- Aggregator silence remains expected staleness, not evidence
  about the puzzle; prize state rests on on-chain seats, not here.

## Next step

Trigger-only recheck (unchanged from seats 425/427): breakdown
landing, prize move, named claim, post-v0.32.0 agntn release or
commit-count change, alliance member/link-list change, or a
privatekeys.pw verification-date/hint-table change. No calendar
re-census of these pages is worthwhile; the cached-crawl ceiling
means repeat fetches inside the same hour add nothing.

Candidates checked: 0. Hits: 0. NOT SOLVED.
