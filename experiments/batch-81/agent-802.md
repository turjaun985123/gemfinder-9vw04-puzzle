# Seat 802 — Prize detector outcome (Batch 81)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
Counts/amounts only; no candidate, fragment, scalar, or key
material. This seat performed **no** explorer fetch, sweep,
lookup, or oracle contact: the fetch below is the **parent leg**
under seat 732's protocol (Batch 74), flagged to and landed by
the parent, recorded here, and never claimed by this seat.

## Verdict

> Prize UNMOVED as-of parent fetch 2026-12-12 ~12:03 +06:
> 2,020,760 sats (0.02020760 BTC), 2 UTXOs, received
> 5,081,908 sats, spent 3,061,148 sats, last tx 2024-11-28;
> two sources identical (mempool.space, blockstream.info).
> Candidates checked 0, hits 0, NOT SOLVED. LR = 1.

This **discharges the owed prize recheck** carried since seat
686's UNRUN boundary check (seat 732 §§2–3, 6): the route was
the parent two-source explorer fetch, not a search-index query,
and it has now landed. Baseline values are unchanged; only the
baseline as-of date refreshes (seat 732 §1a), from Batch 51
seat 502 (2026-12-12T05:27Z) to this run.

## Parent fetch, as handed to this seat

Parent fetch landed 2026-12-12 ~12:03 +06. Both independent
explorers — `mempool.space` and `blockstream.info`, the proven
pair from seat 502 / seat 732 §2.1 — **agree exactly** on every
field returned:

| Field | mempool.space | blockstream.info | Seat 502 baseline | Delta |
|---|---|---|---|---|
| Balance | 2,020,760 sats | 2,020,760 sats | 2,020,760 sats | 0 |
| UTXO count | 2 | 2 | 2 | 0 |
| UTXO amounts | 1,928,356; 92,404 sats | 1,928,356; 92,404 sats | 1,928,356; 92,404 sats | 0 |
| Received (funded sum) | 5,081,908 sats | 5,081,908 sats | 5,081,908 sats | 0 |
| Spent sum | 3,061,148 sats | 3,061,148 sats | 3,061,148 sats | 0 |
| Last tx | 2024-11-28 | 2024-11-28 | — | — |

Arithmetic identities reconcile (seat 732 §§1, 4):
received − spent = 5,081,908 − 3,061,148 = 2,020,760 sats, and
UTXO sum = 1,928,356 + 92,404 = 2,020,760 sats. Both equal the
reported balance, in both sources.

Recording limits, stated plainly: per-source crawl/copy times
and the confirmed/mempool tx-count fields were not in the
parent handoff to this seat, so none are claimed here; the
as-of above is the parent fetch time, and the last-tx date
(2024-11-28, both sources) is the newest activity either
source reports. No transaction ids and no counterparty
addresses were returned or are recorded.

## What this does and does not mean

Per seat 732 §4: an UNMOVED run moves **no weight** (LR = 1),
supports no inference about solvability, author intent, or any
mechanism, and is monitored silence for this one leg only —
SURFACE-INCONCLUSIVE stands, SURFACE-NULL stays forbidden. It
says the prize had not moved as of the parent fetch, nothing
else. No stop-and-report trigger (§5) fires: no delta in either
direction on any returned field.

The next recheck rides a future batch boundary under the
seat 732 §3 cadence (one run per boundary at most, parent leg);
it does not become a calendar sweep, and no seat re-spends a
check on the retired search-index route.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED.
Detector runs performed by this seat: **0** (parent leg: 1,
landed 2026-12-12 ~12:03 +06, two sources in exact agreement).
Prize state: **UNMOVED**, baseline as-of refreshed to this run;
seat-686 owed recheck **discharged**. Weights unchanged
K 6.4 / P 5.5 / N 88.1, LR = 1.
