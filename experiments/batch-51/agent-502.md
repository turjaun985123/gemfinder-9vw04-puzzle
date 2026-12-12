# Agent 502 — Prize re-verification (Batch 51, ROSTER6)

**Candidates checked: 0. Hits: 0. NOT SOLVED. Prize UNMOVED — no STOP.**

Public explorer text fetch only; counts/amounts only; no commit.
This file is the seat's only write.

## Verdict

Prize address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` still
holds **2,020,760 sats (0.0202076 BTC) in 2 UTXOs**, with
**4 confirmed transactions** and **0 mempool transactions**.
Identical to the task brief's last-verified state (2026-12-12:
2,020,760 sats; UTXOs 1,928,356 + 92,404; 4 confirmed txs;
mempool 0) and to agent-421 (batch-43). No movement.

## Sources and timestamps

Two independent public explorers, text fetch of address + UTXO
API endpoints on each (4 fetches, all returned data):

- mempool.space `/api/address/<prize>` + `/api/address/<prize>/utxo`
- blockstream.info `/api/address/<prize>` + `/api/address/<prize>/utxo`

- Fetch time: 2026-12-12T05:27Z (system clock,
  11:27 +06 Asia/Dhaka).
- Crawl time reported by the fetch tool for all 4 pages:
  2026-12-12 05:10 UTC ("16 minutes ago" at fetch).

Both explorers returned byte-identical statistics and the same
UTXO amounts in the same order.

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

UTXO confirmation metadata (counts/times only):

| Amount (sats) | Block height | Block time (UTC) |
|---|---|---|
| 1,928,356 | 708,029 | 2021-11-03T13:51:15Z |
| 92,404 | 872,331 | 2024-11-28T10:54:45Z |

Arithmetic: 5,081,908 − 3,061,148 = 2,020,760 and
1,928,356 + 92,404 = 2,020,760. Both agree with the recorded prize.

## Limits

Third-party explorer indexes, cross-checked on two services; no
local node consulted; copies crawled 2026-12-12 05:10 UTC, so a
mempool transaction arriving after that crawl would not show in
this fetch. Counts/amounts only per seat law; no candidate work,
no solving implication claimed.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
