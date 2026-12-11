# Batch 10 — Synthesis + grind (agents 091–100) — FINAL

Actual agents ran: **10/10** (cumulative **100/100** — all roster
seats actually ran). Hits 0 before this batch's CI. NOT SOLVED.
Generators 092/093 wired into CI by coordinator; exact counts read
from CI log and recorded in the closing commit.

- **091 ranking:** 33 hypotheses — 6 live (narrowed), 9 weak, 18 dead.
  Live: grey-digit map (mechanism unknown), `9vwo4` filter,
  20-picks→36-char preimage, grid-passphrase brainwallet, digit-stream
  structure, conditional BSGS/kangaroo.
- **092 generator v1:** 066 A–E picks inside 069 mask frame +
  single-mutation scans, ≤4,041 generated, cap 20,000, counts/hits only.
- **093 generator v2:** grid-passphrase extractions disjoint from 071
  (mechanically excluded), 15,656 generated: skip strides, mirror/
  dihedral readings, colour-class streams.
- **094 harness:** reusable `tools/ci/harness.py` — Jacobian EC,
  self-test vs oracle, dedupe, cap, counts/hits only, bare HIT + exit 2.
- **095 rainbow:** literal table dead final; TMTO irrational at every
  space size for single target (dominated by direct grind).
- **096 BSGS plan:** NO-GO today (no interval; token 48.7 bits ~128
  short); GO mechanically if checklist-complete interval ≤2^90 appears.
  Real run on owner PC, never CI (hit would publish key).
- **097 negative ledger:** all closures by kill type with exact bounds;
  259,274 oracle-checked reconciled; explicit NOT-ruled-out residual.
- **098 hint cross-check:** all 28 HINTS rows vs grey-map hypothesis:
  +11.5/28 (+10.5/27 excl. definitional hint); residuals listed.
- **099 final report draft:** NOT SOLVED; single unknown = grey-map
  extraction function (pool, per-digit semantics, output encoding).
- **100 owner decision pack:** ask author (5 questions) now, park as
  default, grind only after narrowing; pre-committed decision rule.

## CI final (run 48826705859, commit 32a02d9) — GREEN

- 092 gen1: picks 36 unique; standalone checked 489, frame36 checked
  3,456, extend52 checked 39; total generated 4,021, checked 3,984,
  hits 0. NOT SOLVED.
- 093 gen2: generated 15,656, excluded_071 258, duplicates 3,027,
  unique/checked 12,371, hits 0.

Programme total oracle-checked: 259,274 + 3,984 + 12,371 =
**275,629** (+5,320 shuffled control +14,869 HASH160). Hits 0.
100/100 agents actually ran. NOT SOLVED.
Generator CI steps removed from push workflow after this green run
(scripts remain in tools/ci/, counts recorded here).
