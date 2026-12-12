# Seat 686 — Prize detector consolidation (Batch 69, ROSTER7)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `ab7102b` (Batch 68 close, cumulative 570 entering Batch 69).
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR=1.
Consolidation only, plus the one authorised cadence-free public
explorer check riding this boundary (result below: UNRUN).
No enumeration, oracle contact, local build/test, author contact,
shared-file edit, or commit from this seat. Counts only; no
fragment/scalar/key material.

## Boundary rechecks since Batch 61: the list is empty

Seat 677 (Batch 68) flagged this in advance, and the in-tree
record confirms it. Batches that ran since Batch 61
(GATE-CLOSED-SKIP): 62, 64, 65, 66, 68 (63 and 67 also
GATE-CLOSED-SKIP). Prize-detector rechecks in that span:

| Batch | Prize rechecks run | What the record actually contains |
|---|---|---|
| 62 | 0 | Prize address named only as a design input (seats 611/612/614/616/619, signed-message/fixture drafting); no balance/UTXO measurement |
| 64 | 0 | Seat 638 restates "prize UNMOVED re-verified batches 43/51" — a citation of the old measurements, not a new one |
| 65 | 0 | Seat 641: "prize unmoved on the Batch 51 record (seat 586)"; detector/intake material landed = 0 |
| 66 | 0 | Prize appears only in fixture/blinding design (seats 652/653/654/659); no measurement |
| 68 | 0 | Seat 671 detector delta 0 fired; seat 677: 0 firings, 0 rechecks since Batch 59 |

**Total boundary rechecks since Batch 61: 0. Detector firings: 0.**
Every "unmoved" in Batches 62–68 is a restatement of the Batch 51
record (seat 502, 2026-12-12T05:27Z: 2,020,760 sats, 2 UTXOs,
4 confirmed txs, mempool 0, two explorers identical, copies
crawled 05:10 UTC). That remains the last actual measurement;
nothing since has re-measured the prize, so nothing since can
upgrade or downgrade it. Silence here is "no detector fired",
never evidence of absence (586 §4, 640 §3, 677).

## This seat's one authorised check: UNRUN (not unmoved)

The cadence-free single-seat detector 586 named and 677
sharpened ("ride the next batch boundary that runs for any
reason") was attempted once at this boundary, 2026-12-12T05:49Z,
as a single public `browser.search` for the prize address
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` balance/UTXOs.

Result: **the search did not return a page for the prize
address.** All returned explorer results were for other
addresses; no balance, UTXO count, or tx count for the prize
address was established. Per this seat's brief, that records as
**UNRUN — not unmoved.** No second check was run (one-check
authorisation), and no URL was constructed to force one.

Consequence, stated plainly: the prize state after this seat is
exactly what it was before it — **UNMOVED-as-last-measured at
Batch 51 (seat 502), unrechecked since.** This seat adds a
documented failed attempt, not a measurement. It moves no
weight (LR=1) and fires no trigger.

## Stop-and-report rule: armed, not triggered

The standing rule is unchanged: any future recheck that shows
movement (balance ≠ 2,020,760 sats, UTXO count ≠ 2, confirmed
txs ≠ 4, or mempool > 0 against the seat-502 baseline) is
**moved = stop-and-report** before any other work — counts only,
no candidate implication drawn from the movement itself. This
seat observed no movement because it observed nothing; the rule
was neither triggered nor discharged.

## Recommendation

The detector still owes one successful run. Cheapest correct
form, unchanged from 502's proven route: a parent-session text
fetch of a public explorer's address + UTXO endpoints for the
prize address (counts only), riding the next boundary that runs
for any reason — not a calendar sweep, and not a search-index
query, which this seat just showed cannot establish the address
page. Until that lands, every downstream "prize unmoved" must
carry its Batch 51 date.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED.
Boundary rechecks since Batch 61: **0** (list empty, as 677
flagged). Detector firings since Batch 61: **0**. This seat's
authorised check: **1 attempted, UNRUN** (search established
nothing for the prize address). Prize state: **UNMOVED-as-last-
measured, Batch 51 seat 502, unrechecked since.** Weights
unchanged K 6.4 / P 5.5 / N 88.1, LR=1.
