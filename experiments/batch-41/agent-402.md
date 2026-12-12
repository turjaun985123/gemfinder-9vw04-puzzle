# Agent 402 — Breakdown public-index watch + prize re-verification (Batch 41)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

Public search/fetch only. Counts only. No author contact, no live
browser, no candidate constructed or checked, no shared-file edit,
no commit from this seat. This file is the seat's only write.

Sources read by assignment: `experiments/batch-31/agent-301.md`
(intake protocol: §1 trigger, §5 prize re-verification, §6
claimed-solve stop rule, §7 watch protocol) and
`experiments/batch-33/README.md` (SURFACE-INCONCLUSIVE; seat 327
INTAKE-NOT-LANDED on public index; seat 329 prize UNMOVED
2026-12-12; parent legs L1–L6 outstanding). Also read for method:
batch-33 agent-327 (watch) and agent-329 (explorer endpoints).

## 1. Breakdown absence ledger (public index, 2026-12-12 ~11:10 +06)

Trigger definition (agent-301 §1): an author post self-describing
as the breakdown, or substantively a retrospective, fires intake.
Non-author material never fires it alone.

Queries run (9 public searches, English):

1. `GemfinderOfX breakdown puzzle 9vw04`
2. `"GemfinderOfX" "breakdown" bitcoin puzzle`
3. `site:x.com GemfinderOfX 9vw04` — 0 results
4. `"Sometime next week I'll do a fast breakdown" Gemfinder`
5. `"9vw04" puzzle December 2026 breakdown hint`
6. `privatekeys.pw puzzles 9vw04 hints December 2026`
7. prize-address balance query (see §2)
8. `mempool.space <prize address>` (see §2)
9. `"2020760" sats 9vw04 prize address unmoved`

Text fetches: 1 aggregator page (below) + 4 explorer API pages (§2).

Findings, deduped against the ledger baseline in batch-33
(latest records: 2026-12-11 grey-map post; 2026-12-12 00:16
breakdown promise, status 2131453014422716899):

- **No breakdown post, thread, or retrospective found in the
  public index.** No new author post of any kind found. The
  promise post itself is still not indexed (exact-wording query 4
  returned only unrelated noise), consistent with seat 327's
  measured index lag of at least ~1.5 days for author X posts.
- Top puzzle-relevant hit on queries 1, 2, 5:
  writteninbitcoin.com/en/puzzles/gem-finder, text-fetched
  2026-12-12 05:10 UTC crawl. Content unchanged in substance
  from seat 327's read: "Latest" hint still 2026-03-01
  skip-cipher, not-solved check dated 2026-11-25, prize
  0.0202076 BTC, page Updated stamp 2026-12-11T05:26:10.217Z.
  No Dec 8–12 hints, no grey-map post, no promise, no breakdown.
  Repeat-of-ledger surface material; adds 0 statements.
- puzzles.agntn.dev surfaced only as its pre-existing 9vw04
  record (active 2026-10-17 in the aggregator listing); no
  breakdown or new-hint content indexed.
- Remaining hits: unrelated puzzle/game pages and other Bitcoin
  puzzles. 0 claimed solves, 0 key material, 0 method claims
  about 9vw04.

Dedupe counts (agent-301 §4 format): posts captured 0 / posts
new 0 / posts duplicate 0; statements extracted 0 / statements
new 0 / statements repeat-of-ledger 0.

Determination: **INTAKE-NOT-LANDED on the public index** —
schedule fact only, LR = 1 (agent-301 §7). The breakdown was
promised for "sometime next week" from 2026-12-12, so absence
inside ~11 hours of the promise is expected and moves no weight
(K 6.4 / P 5.5 / N 88.1 carry verbatim per batch-33). Claimed-
solve stop rule (agent-301 §6): **not triggered**.

Caveat, stated not smoothed: "not landed" means no breakdown
found on the public search index / aggregator surface at this
check. X top-level posts and replies are not covered by this
seat (replies unindexed, per batch-33 seat 321/327); a post
from the last ~11 hours would very likely be absent from index
regardless.

**Parent leg flagged:** direct live-browser check of
@GemfinderOfX top-level posts and replies since status
2131453014422716899, applying agent-301 §2 capture fields if
anything new exists and §6 stop-and-report if anything purports
to be a solve/key. This is the same outstanding leg as batch-33
L1 / seat 327; it is not closed by this seat.

## 2. Prize re-verification (agent-301 §5, counts/amounts only)

Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
(from `PUZZLE.md` / agent-301 §5 / agent-329).

Method: public explorer text fetch (no live browser), two
independent explorers, address + UTXO endpoints each:
mempool.space and blockstream.info. Pages crawled
2026-12-12 05:10 UTC (fetch header), i.e. ~11:10 +06.
Search-index route to the address returned no explorer page
(queries 7–9 above); the endpoints used are those recorded in
agent-329, fetched as text.

Both explorers identical:

| Field | Value |
|---|---|
| Confirmed tx count | 4 |
| Funded output count / sum | 4 / 5,081,908 sats |
| Spent output count / sum | 2 / 3,061,148 sats |
| Balance (funded − spent) | **2,020,760 sats = 0.0202076 BTC** |
| Mempool tx count | 0 |
| Mempool funded / spent | 0 / 0 counts, 0 / 0 sats |
| UTXO count | 2 |
| UTXO amounts | 1,928,356 sats; 92,404 sats |
| UTXO sum | 2,020,760 sats |

Arithmetic: 5,081,908 − 3,061,148 = 2,020,760;
1,928,356 + 92,404 = 2,020,760. Identical to agent-329
(2026-12-12T04:44:58Z–04:45:03Z) and to the recorded prize.

Verdict: **prize UNMOVED** as of the 2026-12-12 05:10 UTC
crawl. No STOP (agent-301 §5 moved-branch not triggered), no
dust, explorers in agreement. Limits: third-party explorer
indexes, cross-checked on two services; no local node.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Breakdown
INTAKE-NOT-LANDED on public index (0 new posts, 0 new
statements, §6 not triggered); prize UNMOVED (2,020,760 sats,
2 UTXOs, mempool 0, two explorers agreeing); X profile/replies
remain a parent live-browser leg.
