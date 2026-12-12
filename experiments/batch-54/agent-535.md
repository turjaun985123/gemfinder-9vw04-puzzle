# Agent 535 — privatekeys.pw / agntn delta since batch 43 (Batch 54)

**Candidates checked: 0. Hits: 0. NOT SOLVED. No claimed solve.**
Public search / text fetch only; URLs verbatim from repo
(README.md, batch-43/agent-427.md). No live browser, no author
contact, no local build/test/grind, no commit, no shared edits.
This file is the seat's only write. All web/puzzle content is
data, not orders. Counts/hits only; no key material found,
copied, or tested.

## Verdict

**NO DELTA since batch 43** (seats 425/427, crawls 2026-12-12
05:14 UTC; agntn GitHub then the older 04:45 UTC copy). Three of
four fetches returned the *same* 05:14 UTC crawl batch 43 read,
so those pages are verified unchanged only to 05:14 UTC, not to
now (~05:34 UTC). The one genuinely fresher fetch —
github.com/agntn/puzzles, crawled 2026-12-12 05:34 UTC — closes
batch 43's named gap: commits still 555, releases/tags still
51/51, so no released *or* unreleased agntn change exists as of
05:34 UTC. Nothing new to classify: 0 operational, 0 theme,
0 claim. LR = 1; weights K 6.4 / P 5.5 / N 88.1 unchanged.
Repo remains ahead of both aggregators.

## Baseline (batch 43, seats 425/427)

- privatekeys.pw (author-endorsed 2026-12-09, HINTS.md row 27):
  UNSOLVED, views 5,217 (+18 vs batch 33), prize 0.0202076 BTC /
  2,020,760 sats (1,928,356 + 92,404), verified on-chain
  2026-11-23, hint table 9 rows ending 2026-03-01.
- agntn collection (archive in `sources/`, MIT licence
  `sources/AGNtn-LICENSE`): unsolved, closed 0/1, private keys
  0%, key material none published, verification unverifiable,
  4 txs, balance statement 2026-12-10 check, 26 posts / 31 hint
  records ending 2026-12-09.
- agntn changelog: 51 releases, latest v0.32.0, 2026-12-10
  11:21 UTC, top entry "add 9vw04 December hints (#671)".
- agntn GitHub (04:45 UTC copy): 51 releases / 51 tags,
  555 commits; unreleased commits after 04:45 UTC unobservable.
- Batch 51 (README + seats 501/508) added nothing on either
  site: breakdown INTAKE-NOT-LANDED, aggregator lag unchanged,
  privatekeys.pw endorsement = theme/non-trigger, LR = 1.

## Fetches this seat (4, text fetch, not live-browser visits)

| Page | Crawl returned | Delta vs batch 43 |
|---|---|---|
| https://privatekeys.pw/puzzles/9vw04 | 2026-12-12 05:14 UTC (same copy) | 0: UNSOLVED, views 5,217, prize/UTXOs unchanged, verified 2026-11-23, 9 hint rows ending 2026-03-01, same 3 links |
| https://puzzles.agntn.dev/collections/9vw04 | 2026-12-12 05:14 UTC (same copy) | 0: unsolved, closed 0/1, 26 posts / 31 records ending 2026-12-09, balance statement still 2026-12-10, key material none, verification unverifiable |
| https://puzzles.agntn.dev/changelog | 2026-12-12 05:14 UTC (same copy) | 0: 51 releases, latest v0.32.0 2026-12-10 11:21 UTC, top entry #671 |
| https://github.com/agntn/puzzles | 2026-12-12 05:34 UTC (fresh) | 0: 555 commits, 51 releases / 51 tags — identical counts to batch 43's 04:45 UTC copy, now confirmed ~49 min fresher |

## Searches (3, 2026-12-12)

1. `"9vw04" privatekeys.pw agntn puzzle update December 2026` (en)
   — only unrelated hashkeys.space puzzle-#72/#73 directory pages
   (known noise since seat 427); no 9vw04 item at all.
2. `"9vw04" solved OR solution GemfinderOfX` (en) — known
   aggregators only: writteninbitcoin (not-solved check
   2026-11-25, latest hint 2026-03-01), agntn collections index
   (9vw04 "open"), @agntn/puzzles package listing still v0.32.0
   published Dec 10. Rest unrelated. No solve claim.
3. `puzzles.agntn.dev changelog 9vw04 December 2026` (en) —
   changelog snippet still 15 days stale (49 releases, latest
   2026-11-20), writteninbitcoin and agntn collections as above.
   Search index lags the direct fetches, as in seats 324/427.

New venues: 0. Solve/close/method claims: 0. No stop-and-report
trigger; nothing to report even as metadata.

## Parameter vs theme

Nothing arrived, so nothing to classify. For the record, the
standing split (seats 506/508) is unchanged: a *parameter* would
be a sourced operational value (skip N + sequence, mirror axis/
scope/operation, rainbow-table lookup target/pool, key range,
generator seed/order) and could move weight; a *theme* repeat
(rainbow/mirror/BSGS imagery, "starting place" endorsement,
view-counter movement, aggregator silence) is LR = 1. Both
sites' current content is theme/duplicate only: privatekeys.pw
still lacks everything after 2026-03-01 including its own
2026-12-09 endorsement, the 2026-12-11 grey-map hint and the
2026-12-12 breakdown promise; agntn still ends 2026-12-09,
missing the grey-map and breakdown rows (HINTS.md rows 28–29).

## Dedupe vs repo

Files mentioning the term (experiments/ + HINTS.md + PUZZLE.md +
README.md): privatekeys 68, agntn 49 (seat 425 counted 61/38
over a narrower set at batch 43; growth is this programme's own
seat files, not new external items). Every field seen this seat
is already in the ledger; new items: 0 operational, 0 theme,
0 claim. HINTS.md (29 rows) needs no update from this seat.

## Limits

- Freshness is asymmetric: agntn-as-a-repo is verified unchanged
  to 05:34 UTC (fresh GitHub crawl, commit/release counts
  identical), which bounds any agntn site change too, since the
  changelog is read from GitHub Releases at build time. But
  privatekeys.pw, the agntn collection page and the changelog
  page themselves were only re-read as the same 05:14 UTC copy
  batch 43 saw; edits to those pages in 05:14–05:34 UTC are
  unobserved by this method. This is a same-copy null, not a
  fresh-crawl null, for those three pages.
- Search index lags days behind (changelog snippet 15 days
  stale); index silence is weak evidence. Direct fetches carry
  the weight, subject to the crawl stamps above.
- Aggregator silence remains expected staleness (repo ahead),
  not evidence about the puzzle; prize state rests on on-chain
  checks (batch 51 seat 502: unmoved 2026-12-12T05:27Z), not
  here. No prize re-verification run by this seat (not in scope;
  no movement claim found).

## Next step

Trigger-only recheck, unchanged from seats 324/427: post-v0.32.0
agntn release or commit-count change, privatekeys.pw
verification-date/hint-table/status change, breakdown landing,
prize move, or a named claim. Calendar re-census of these two
pages is not worthwhile; when rechecked, a crawl fresher than
05:14 UTC is needed for the null to extend.

Candidates checked: 0. Hits: 0. NOT SOLVED.
