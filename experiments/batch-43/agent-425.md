# Agent 425 — Alliance/bitcoinpuzzles + aggregator delta since batch 33 (Batch 43)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Public search/text
fetch only; no live browser, no login/join, no contact, no commit.
Counts only; no key material found, copied, or tested; no claimed
solve found (no stop-and-report trigger).

## Verdict

**NO DELTA** in operational/theme/claim items since batch 33
(seats 323/324, snapshot crawls 2026-12-12 04:21–04:45 UTC).
This seat's fetches returned fresher crawls (2026-12-12 05:10–05:14
UTC for 5 of 7 pages), so the null now covers ~30 min past batch 33
on those pages, not merely the same cached snapshot. Only counter
movement: privatekeys.pw views 5,199 → 5,217 (+18). LR = 1.

## Baseline (batch 33)

- 323: alliance 76 members, leader CRS, same 5 outbound links,
  chat members-only, "last message ~3h ago" at 04:21 UTC crawl;
  alliances index (04:45 UTC) exactly one 9vw04 alliance.
- 324: privatekeys.pw UNSOLVED, views 5,199, hint table 9 rows
  ending 2026-03-01, on-chain verified 2026-11-23; agntn 26 posts /
  31 hint records ending 2026-12-09, balance checked 2026-12-10,
  changelog head v0.32.0 (2026-12-10), 51 releases; writteninbitcoin
  Updated 2026-12-11T05:26:10Z, latest hint 2026-03-01, unsolved at
  2026-11-25 check. Repo ahead of all three.

## Fetches (7, URLs verbatim from batch-33 seats)

| Page | Crawl returned | Delta vs batch 33 |
|---|---|---|
| bitcoinpuzzles.io/en/puzzles/aliancas/7 | 2026-12-12 05:14 UTC | 0: 76 members, CRS, same links, chat gated; "last message about 4 hours ago" — consistent with no new message since ~01:21 UTC implied by 323 |
| bitcoinpuzzles.io/en/puzzles/aliancas | 2026-12-12 04:45 UTC (same copy as 323) | 0: one 9vw04 alliance, 76, CRS |
| privatekeys.pw/puzzles/9vw04 | 2026-12-12 05:14 UTC | views +18 only; UNSOLVED, 9 hint rows ending 2026-03-01, verified 2026-11-23, prize/UTXO counts unchanged (2 UTXOs) |
| puzzles.agntn.dev/collections/9vw04 | 2026-12-12 05:14 UTC | 0: unsolved, closed 0/1, 26 posts / 31 records ending 2026-12-09, balance statement still 2026-12-10 |
| puzzles.agntn.dev/changelog | 2026-12-12 05:14 UTC | 0: 51 releases, latest v0.32.0 2026-12-10 |
| writteninbitcoin.com/en/puzzles/gem-finder | 2026-12-12 05:10 UTC | 0: Updated stamp still 2026-12-11T05:26:10Z, latest hint 2026-03-01, alliance count still stale ~55 |
| github.com/agntn/puzzles | 2026-12-12 04:45 UTC (same copy as 324) | 0: 51 releases/tags, 555 commits |

## Searches (3, 2026-12-12)

1. `"9vw04" GemfinderOfX solved OR solution OR breakdown December 2026` (en)
2. `"Desafio 9vw04" bitcoinpuzzles aliança resolvido` (pt)
3. `"9vw04" privatekeys.pw agntn puzzle update` (en)

Relevant results: only known aggregators (writteninbitcoin,
agntn collections index showing 9vw04 "open"). Rest unrelated
puzzle noise. New venues: 0. Solve/close/method claims: 0.

## Dedupe vs repo (files mentioning term, experiments/ + top docs)

bitcoinpuzzles 19, privatekeys 61, agntn 38, writteninbitcoin 26,
KryoTutorias 17, canalqb 21. Every venue/item seen is already in
the ledger; new items to classify: 0 operational, 0 theme, 0 claim.

## Limits

- Gated alliance chat remains unobserved (joining needs owner
  approval; not attempted) — public fields only.
- Alliances-index and agntn-GitHub copies are the same 04:45 UTC
  crawl batch 33 read; edits there after 04:45 UTC are unobserved.
  The other 5 pages are verified fresh to 05:10–05:14 UTC.
- Search index lag (323/324) unchanged: index silence is weak
  evidence; direct fetches carry the weight here.
- Aggregator silence remains expected staleness (repo ahead by
  2026-12-11/12 posts vs agntn; by all post-2026-03-01 hints vs
  the other two), not evidence about the puzzle.

## Next step

Trigger-only recheck (per batch-33 recommendation): breakdown
landing, prize move, named claim, post-v0.32.0 agntn release, or
alliance link-list change. No calendar re-census.

Candidates checked: 0. Hits: 0. NOT SOLVED.
