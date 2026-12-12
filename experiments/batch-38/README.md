# Batch 38 — Unrun-leg + reproducibility closure (seats 371–380)

**Status: 10/10 seats ran. Cumulative 380 agents. Candidates checked 0, hits 0, NOT SOLVED. CI 48934367398 GREEN first push (pixel/nonce/counts/oracle/inventory all pass).**

Verdict: **MAINT-OPEN-ITEMS** (per seat 380 precedence; no weight movement, weights K 6.4/P 5.5/N 88.1 verbatim).

- 371 pixel+nonce: pixel leg script 274-exact + shuffled/M/G/N/O controls, PIL pinned Pillow==11.3.0 wired by coordinator — RAN in CI: puzzle printable 0.035-0.054 planes, masked 0.32, all cells <0.50 bound — pixel leg NULL, batch-28 PIL caveat closed. S1 nonce: agent-268 already closed same-k/k2=-k1 (differing r prefixes); full (r,s,z) not in repo so FIXTURES_MISSING path, controls 24,588 relations CI-asserted; fixture spec data/tx_spend_fixtures.json owed (fetch outside CI).
- 372 README/HINTS stale draft — coordinator applied status line (370 agents, batch37 verdict, weights, breakdown) + HINTS header 29 rows.
- 373 negative ledger v4: per-lane closed/deferred/unrun/conditional, truncated/duplicate/unrun never closure; gross 660,133 workload only.
- 374 counts reconciliation script: gross sums exact 275,629+207,557+176,947=660,133, batches 31-37 zero; no unique total exists; discrepancies D1-D7 (batch29 1,000 gap etc).
- 375 CI audit: temporary steps removed yes; census grep HIT is decoration not gate (188 doc lines, never fails); traceability gaps named.
- 376 oracle audit: core sound; circular target integrity in permanent gate; relation blindness in 11 old checkers; exit-code 209 vs 210 open; property script wired. Coordinator fixed defective uncompressed scalar-1 test vector flagged by 378.
- 377 sources/HINTS: 29 rows, 26/29 fully landed, row12 2025-01-13 missing both (new), mirror PNG + promise copy missing; breakdown INTAKE-NOT-LANDED.
- 378 inventory: violations 0, target-scalar hits 0 all encodings; .gitignore was missing — coordinator added minimum.
- 379 bookkeeping: 170/170 seats batches 21-37, cumulative exact, CI ids 17/17 GREEN recorded, stale-text discrepancies only.
- 380 synthesis design pre-registered: MAINT verdict precedence, S1/PIL routing, no-weight-movement.

Open items carried: S1 fixtures, mirror PNG, promise source, row12 source, census-gate fix, exit-code ruling, batch29 count correction. Run A/B/C unchanged NOT STARTED/UNBUILT/NO-GO, priceable only.
