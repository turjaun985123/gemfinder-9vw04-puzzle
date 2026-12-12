# Agent 421 — Prize re-verification (Batch 43)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Prize UNMOVED — no STOP.**

Public explorer text fetch only; counts/amounts only; no commit.
This file is the seat's only write.

## Verdict

Prize address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` still
holds **2,020,760 sats (0.0202076 BTC) in 2 UTXOs**, with
**4 confirmed transactions** and **0 mempool transactions**.
Identical to `data/puzzle.json` (prize 2,020,760 sats; UTXOs
1,928,356 + 92,404 sats) and to agent-329 (batch-33,
2026-12-12T04:44:58Z–04:45:03Z). No movement.

## Sources

Two independent public explorers, text fetch of address + UTXO
endpoints on each (4 fetches, all returned data):

- mempool.space address + `/utxo`
- blockstream.info address + `/utxo`

Fetch time: 2026-12-12T05:14Z (system clock); both explorers'
copies crawled 2026-12-12 05:10 UTC (~4 minutes before fetch).
Both explorers returned identical statistics and the same UTXO
amounts in the same order.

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
| UTXOs confirmed | 2 / 2 |

Arithmetic: 5,081,908 − 3,061,148 = 2,020,760 and
1,928,356 + 92,404 = 2,020,760. Both agree with the recorded prize.

## Limits

Third-party explorer indexes, cross-checked on two services; no
local node consulted; copies ~4 minutes old at fetch, so a
mempool transaction arriving after 05:10 UTC would not show.
Counts/amounts only per seat law; no candidate work, no solving
implication claimed.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
