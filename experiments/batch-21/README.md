# Batch 21 — MITM fragment solver (seats 201-210)
Actual 10/10 ran (cumulative 210 programme seats: prior 200 + batch21 10). Hits 0, NOT SOLVED. Real candidates checked 0 (synthetic proofs only, CI counts in verdict).
- 201 MITM core design + synthetic proof (2D baby table warning)
- 202 RELATION_HIT harness fix per seat199 + self-test
- 203 baby table: 8 builds (per placement), usable formats, lookup pricing
- 204 giant engine; correction: R survives as stream count, cost ~2sqrt(M) all placements
- 205 interval audit p=0..16; new tail attainability gate p=10..16, O(R) pre-check
- 206 synthetic e2e planted fragment recovery reduced size + relation leg + negative control
- 207 perf model: compiled batched 6-core grand union minutes class (estimates)
- 208 negative control deterministic nulls + FP taxonomy
- 209 checkpoint/resume + sealed hit protocol
- 210 readiness: design READY, real run NO-GO until CI gates; owner-PC command spec frozen
CI: first run 48925855755 RED (seat204 assert L=44 M<1), fix commit, run 48925898510 GREEN. Synthetic checks: 201:10657, 202:3, 203:16409, 204:1318, 205:14279, 206:15670, 207:0 oracle, 208:11895; real candidates 0, hits 0. Steps removed from push workflow after green (scripts remain).
