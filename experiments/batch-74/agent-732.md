# Seat 732 — Prize detector protocol (Batch 74, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
HEAD `3853792`, cumulative 620 agents at Batch 73 close.
Weights unchanged verbatim: **K 6.4 / P 5.5 / N 88.1**, LR = 1.
TRIGGER-WATCH design only: this seat designs the prize-detector
protocol. It does **not** run the detector, perform any explorer
fetch, sweep, lookup, or oracle contact, edit shared files, or
commit. Counts/amounts only; no candidate, fragment, scalar, or
key material.

## Verdict

**PROTOCOL-READY — recheck still owed, none performed here.**
Prize state carried unchanged: **UNMOVED-as-last-measured at
Batch 51 (seat 502, 2026-12-12T05:27Z), unrechecked since.**
Seat 686's one authorised boundary check was UNRUN (a search-index
query established nothing for the prize address) and discharged
nothing. The explorer fetch below is a **parent leg**: flagged to
the parent, never performed or claimed by a seat (ROSTER8 header).

## 1. Baseline the detector compares against

Frozen from seat 502, the last actual two-source measurement:

| Field | Baseline value |
|---|---|
| Balance | 2,020,760 sats |
| UTXO count | 2 |
| UTXO amounts (multiset) | 1,928,356 sats; 92,404 sats |
| Confirmed tx count | 4 |
| Funded output count / sum | 4 / 5,081,908 sats |
| Spent output count / sum | 2 / 3,061,148 sats |
| Mempool tx count | 0 |
| Mempool funded/spent counts and sums | 0 / 0, 0 / 0 sats |

Internal consistency at baseline: funded − spent =
5,081,908 − 3,061,148 = 2,020,760, and UTXO sum =
1,928,356 + 92,404 = 2,020,760. Both identities are part of the
protocol (§4), not decoration: a fetch whose own fields do not
reconcile is not a measurement.

The baseline is never silently re-based. It changes only (a) in
date, when a two-source agreed UNMOVED run refreshes the as-of
timestamp with identical values, or (b) by an explicit
coordinator line after a moved = stop-and-report cycle (§5) has
been reported and the owner has ruled on resuming. Re-basing to
absorb a delta without that cycle would erase exactly the event
the detector exists to catch.

## 2. The two-source rule

A prize recheck counts as **run** only if all of the following
hold; anything less records as UNRUN or INDETERMINATE (§6),
never as unmoved:

1. **Two independent explorers.** Distinct operators running
   distinct indexes. The proven pair from seat 502 is the
   default: `mempool.space` and `blockstream.info`. A substitute
   source is admissible only if it is a different operator from
   the other source and is named in the record; two mirrors,
   two search snippets, or two cached copies of one crawl are
   one source, however many URLs they arrived by.
2. **Address + UTXO endpoints on each** (4 fetches total, as
   seat 502): the address statistics and the UTXO list, so
   balance, funded/spent counts and sums, confirmed and mempool
   tx counts, and the UTXO amount multiset are all observed,
   not inferred from a single balance figure.
3. **Field-by-field agreement.** Both sources must return
   identical values for every baseline field in §1. Agreement
   on balance alone with disagreement on UTXO set or tx counts
   is disagreement, full stop.
4. **Timestamps recorded per source**: fetch time and, where the
   fetch tool reports it, crawl/copy time. The verdict is
   **as-of the earlier of the two crawl times**, never as-of
   fetch time — seat 502's copies were already ~17 minutes old
   at fetch, and a mempool transaction arriving after the crawl
   is invisible to that run by construction.
5. **Freshness floor (proposed, coordinator may tighten):** if
   either copy's crawl time is more than ~1 hour before fetch,
   the run records as STALE: the values may be reported as
   unmoved-as-of that crawl time, but the recheck remains owed
   for cadence purposes. Stale agreement is not a discharged
   detector run.

A search-index query is **not** a source. Seat 686 proved this
the expensive way: the search returned explorer pages for other
addresses and established nothing. No future seat re-spends a
check on that route; the route is the parent fetch in §3.

## 3. Parent explorer fetch: the flagged request

Seats do not fetch. When the coordinator rides this detector at
a batch boundary, the request to the parent is, verbatim in
substance:

> Prize detector recheck (parent leg). Text-fetch address +
> UTXO endpoints for the prize address
> `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` on two
> independent explorers (default pair: mempool.space,
> blockstream.info). Return counts/amounts only: per source,
> fetch time, crawl/copy time if reported, confirmed tx count,
> funded/spent output counts and sums, mempool tx count and
> funded/spent counts and sums, UTXO count and amounts. No
> transaction ids, no counterparty addresses, no candidate
> implication. If either source fails, is rate-limited, or
> returns another address's page, report that as the result —
> do not substitute a search snippet.

Rules around the leg:

- **One run per boundary at most** for this detector, riding a
  boundary that runs for any reason (seat 586: the only leg
  worth any regular cadence; seat 686: still owed). It does not
  own a batch, does not repeat mid-batch, and does not become a
  calendar sweep. Overall detector cost caps and which boundary
  carries it are seats 737/739's design, not this seat's.
- **Extraordinary trigger:** a claimed solve, a breakdown/author
  intake (cf. Batch 77 seat 767), or a suspected-movement report
  from any source justifies one out-of-cadence run — that is
  escalation, not cadence creep, and is recorded as such.
- **The seat/coordinator records, the parent fetches.** Until
  the parent returns the counts, every downstream mention stays
  "UNMOVED-as-last-measured, Batch 51 seat 502" with its date.
  A requested-but-unreturned fetch is UNRUN, identical in
  standing to seat 686's attempt.
- **No retry hammering.** A failed or rate-limited source ends
  the run as UNRUN/INDETERMINATE (§6); the next attempt rides
  the next boundary. The single exception is §5 confirmation of
  a suspected movement, which is a stop-and-report action, not
  a detector re-run.

## 4. UNMOVED: counts only, and what it does not mean

If both sources agree field-by-field with the §1 baseline, both
arithmetic identities reconcile (funded − spent = balance;
UTXO sum = balance), and the freshness floor holds, the record
is exactly:

> Prize UNMOVED as-of \<earlier crawl time\>: 2,020,760 sats,
> 2 UTXOs, 4 confirmed txs, mempool 0; two sources identical
> (\<source A\>, \<source B\>); fetch \<time\>. Candidates
> checked 0, hits 0, NOT SOLVED. LR = 1.

That line, plus the per-source field table, is the whole
artefact. In particular an UNMOVED run:

- moves **no weight** and supports no inference about
  solvability, author intent, or any mechanism — it says the
  prize had not moved as of a stated crawl time, nothing else;
- refreshes only the baseline's as-of date (§1a); values are
  identical by definition of the verdict;
- is recorded in the boundary silence ledger (seat 736's
  format) as a detector run with no firing — monitored silence
  for this one leg, never upgraded to evidence of absence for
  any other surface. SURFACE-INCONCLUSIVE stands;
  SURFACE-NULL stays forbidden.

## 5. MOVED: stop-and-report, before anything else

**Movement is any delta from the §1 baseline in either
direction**, observed under the two-source rule: balance ≠
2,020,760 sats, UTXO count or amount multiset changed,
confirmed tx count ≠ 4, funded/spent counts or sums changed,
or mempool tx count > 0. An inbound dust payment is movement
exactly as an outbound spend is; the detector does not
classify motive, and no candidate or solver implication is
drawn from the movement itself.

On movement, in order:

1. **Stop.** No new batch launches and no in-flight batch
   expands scope until the report lands. This pre-empts the
   roster (ROSTER8 header; seat 586 §3: prize movement =
   stop-and-report first, no LR).
2. **Report counts only**, immediately, to coordinator/owner:
   per-source field tables, fetch and crawl times, and the
   delta against baseline stated as counts/amounts. No
   transaction ids, no destination addresses, no speculation
   about who moved it or whether the puzzle is solved —
   movement is consistent with a solve, an author action, or
   a third-party payment, and the detector cannot distinguish
   them.
3. **Mempool-only movement is reported as MOVED-PENDING** at
   once; nobody waits for confirmation to report, and nobody
   treats an unconfirmed delta as settled fact either. A
   follow-up two-source run after the mempool state resolves
   is part of the stop-and-report cycle, authorised by the
   stop itself, not by cadence.
4. **Resume only on an owner/coordinator line.** That line
   also decides whether a new baseline is frozen (§1b). Until
   it exists, the programme state is stopped-with-prize-moved,
   and weights are not adjusted by the movement alone (no LR
   is assigned to it in either direction by this protocol).

**Suspected movement** — one source shows a delta, the other
does not, or the two disagree on any field — is treated as
movement for stopping purposes and as unproven for reporting
purposes: stop, report as SUSPECTED with both tables verbatim,
and let one confirmation fetch (parent leg, same two-source
rule) resolve it. Disagreement is never averaged, never
resolved by picking the more comfortable source, and never
recorded as unmoved.

## 6. UNRUN and INDETERMINATE: fail-closed labels

| Outcome | Label | Consequence |
|---|---|---|
| Parent fetch not yet returned, or never requested | UNRUN | Recheck still owed; baseline date unchanged |
| Search-index query only (seat 686 shape) | UNRUN | Route retired; does not count as an attempt at cadence |
| One source only, however clean | UNRUN (single-source) | Values may be noted as provisional; verdict withheld |
| Either source failed / 429 / wrong address page | UNRUN | Next boundary; no retry hammering (§3) |
| Sources disagree on any field | SUSPECTED (§5) | Stop-and-report path, confirmation fetch |
| Fields within a source do not reconcile (§1 identities) | INDETERMINATE | Not a measurement; report the inconsistency, recheck owed |
| Agreement but crawl lag > ~1 h | STALE | Unmoved-as-of crawl time only; recheck still owed (§2.5) |
| Two-source agreement, fresh, reconciled, = baseline | UNMOVED (§4) | Baseline date refreshed; LR = 1 |
| Two-source agreement, any delta | MOVED (§5) | Stop-and-report before any other work |

No label in this table except UNMOVED discharges the owed
recheck, and no run of UNMOVED results accumulates into
evidence about anything beyond the prize's own state at the
stated times.

## 7. Boundaries of this design

- Escalation routing for detector deltas generally is seat
  735's table; this seat fixes only the prize leg's own
  stop-and-report semantics, which ROSTER8 already names as
  pre-emptive.
- Silence-ledger format is seat 736's; cost caps seat 737's;
  failure-mode taxonomy seat 738's; boundary checklist seat
  739's. This protocol supplies the prize fields those designs
  consume: run label (§6), as-of time, source pair, delta
  counts.
- Nothing here authorises author contact, a claim on the
  prize, a solver build, or any run. A moved prize changes
  programme state to stopped-and-reported; what happens next
  is an owner decision, not a detector output.

## Counts

Candidates checked **0**, hits **0**, NOT SOLVED.
Detector runs performed by this seat: **0** (design only;
parent fetch flagged, not performed). Prize state:
**UNMOVED-as-last-measured, Batch 51 seat 502, recheck still
owed.** Weights unchanged K 6.4 / P 5.5 / N 88.1, LR = 1.
