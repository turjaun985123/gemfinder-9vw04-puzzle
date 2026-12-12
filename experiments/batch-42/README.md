# Batch 42 — S1 fixtures + nonce closure (seats 411–420)

**Status: 10/10 seats ran. Cumulative 420 agents. Candidates 0, hits 0, NOT SOLVED. CI 48935028346 GREEN first push.**

Verdict: **S1-CLOSED** — CI log pinned lines asserted by wrapper: FIXTURES_OK=1, real_relations_tested 8196, hits 0, no RELATION_HIT, CONTROLS_416_PASS=1. Affine nonce box a in {-2,-1,1,2} b in [-1024,1024] null on real signatures; outside-box/S2/S3 remain unlicensed. No weight movement either way (K 6.4/P 5.5/N 88.1).

- 411 fixture spec freeze v1, forbidden key/scalar fields, sealed-hit rules.
- 412 fixtures FETCHED: raw tx hex 2/2 from two independent explorers (mempool.space + blockstream.info) 2026-12-12 05:12 UTC, cross-explorer agreement 2/2, data/tx_spend_fixtures.json written.
- 413 integrity checker 52 checks (txid recompute, amounts, chain link, witness pubkey=target, script, DER r-prefix) wired before nonce.
- 414 same-k/neg-k closed-form re-assert (degenerate gap in 371 box walk closed), controls 8.
- 415 residual list = 8,194 box-minus-414, no expansion, controls 49,164 design.
- 416 controls checker: 24 negative pairs null + 5 positive pairs fire, 237,684 relations synthetic.
- 417 wiring trap: checker exits 0 missing/null/hit alike — coordinator wrapper asserts pinned lines, hit goes red.
- 418 relation-blindness: permanent gate required not waived (OPEN, coordinator shared edit owed); legacy 12 blind families re-run waived with reason.
- 419 ledger: closed 2, still-open 8,194 pre-CI; transfers specified.
- 420 synthesis template fail-closed precedence.
