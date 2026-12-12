# Agent 329 — Prize wallet on-chain re-verification (Batch 33)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Prize UNMOVED — no STOP.**

## Verdict

As of the fetch below, the prize address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` still holds
**2,020,760 sats (0.0202076 BTC) in 2 UTXOs**, with **4 confirmed
transactions** total and **0 mempool transactions**. This matches
`data/puzzle.json` (`prize_sats` 2020760, `utxos_sats`
[1928356, 92404]) and the batch-27 prize seat (agent-268,
2026-12-12) exactly. No movement since that verification.

## Source and timestamp

- Direct public explorer API fetches (no live browser), both HTTP 200:
  - `https://mempool.space/api/address/bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
  - `https://blockstream.info/api/address/bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
  - the corresponding `/utxo` endpoint on each of the two explorers
- Fetch window: **2026-12-12T04:44:58Z to 2026-12-12T04:45:03Z**
  (system clock at fetch; the APIs return no server timestamp).
- A text-fetch of the same two address endpoints returned cached
  copies crawled 2026-12-12 04:21 UTC with identical figures; the
  direct API fetch above is the fresher source relied on here.
- The two explorers returned identical address statistics and the
  same UTXO set (ordering differed only).

## Counts and amounts (both explorers, identical)

| Field | Value |
|---|---|
| Confirmed tx count | 4 |
| Funded output count | 4 |
| Funded sum | 5,081,908 sats |
| Spent output count | 2 |
| Spent sum | 3,061,148 sats |
| Balance (funded − spent) | **2,020,760 sats = 0.0202076 BTC** |
| Mempool tx count | 0 |
| Mempool funded / spent counts | 0 / 0 |
| Mempool funded / spent sums | 0 / 0 sats |
| UTXO count | 2 |
| UTXO amounts | 1,928,356 sats; 92,404 sats |
| UTXO sum | 2,020,760 sats |

Arithmetic cross-check: 5,081,908 − 3,061,148 = 2,020,760, and
1,928,356 + 92,404 = 2,020,760. Both agree with the recorded prize.

## Limits

Explorer APIs are third-party indexes of the chain, cross-checked on
two independent services; no local node was consulted. This seat
reports counts, amounts, and transaction counts only, per task scope;
no candidate work was done and no solving implication is claimed.
