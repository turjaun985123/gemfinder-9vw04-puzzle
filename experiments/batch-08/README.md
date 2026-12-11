# Batch 08 — CI candidate checks (agents 071–080)

Actual agents ran: **10/10** (cumulative **80/100**). All ten seats
implemented pre-registered candidate families as CI scripts under
`tools/ci/`; nothing was run locally (CI-only law). Scripts print
counts/hits only — never a candidate, scalar, passphrase or WIF — so a
hit cannot leak into the public CI log. Exact candidates checked and
hits are read from the CI log of this batch's commit and reported to
the owner; they are recorded here in the next integration commit.

| Seat | Script | Family |
|---|---|---|
| 071 | check_071_brainwallet.py | Agent 032+049 brainwallet lists, 1,343 generated |
| 072 | check_072_hashes.py | Agent 033 hash constructions, 232 registered |
| 073 | check_073_trivial.py | Agent 048 trivial scalars, 2,270 generated |
| 074 | check_074_greymap.py | Agent 066 A–D grey-map mechanisms + M/G/N controls, ~490 deduped expected |
| 075 | check_075_greymap2.py | Pair-collapse windows, take-d truncations, 36-char preimage shapes |
| 076 | sim_076_generator.py | Digit-generator simulation vs fingerprint (no oracle candidates) |
| 077 | check_077_colours.py | Colour-sequence joint maps + shuffled control, cap 20,000 |
| 078 | check_078_positions.py | Letter-position/A1Z26 stream decodings, cap 20,000 |
| 079 | check_079_dates.py | Date/time/obvious closure + small scalars [1, 200000] |
| 080 | check_080_hash160.py | Address HASH160 relations / partial-prefix test |

Status before CI: NOT SOLVED, hits 0, candidates checked 0 (all prior
batches). A green CI run with hits=0 in every step closes these
families by exhaustion of their stated enumerations; any hits>0 stops
the programme line immediately per law 3.

## CI results (run 48821741868, commit fccc737) — RED at seat 079

Steps 071–078 passed, all hits=0. Seat 079 failed its Jacobian
self-test (mixed-addition Z3 formula had an extra factor of z; fixed
in the follow-up commit). Seat 080 was skipped. Counts printed by CI:

- 071 brainwallet: generated 1343, unique 852, hits 0
- 072 hashes: registered/distinct/checked 232, hits 0
- 073 trivial: generated 2270, unique 2095, hits 0
- 074 grey-map A–D + controls: generated 460, checked 486, literal_valid 0, hits 0
- 075 grey-map v2: generated 15806 (pair_collapse 5472 gate_pass 0,
  take_d 1118 gate_pass 0, preimage36 9216 ec_checked 9216), hits 0
- 076 generator sim: no oracle candidates; every simulated generator
  leaves ~24–31 fingerprint metrics in the extreme tail vs the real
  stream — no tested label-symmetric/constrained sampler reproduces
  the digit fingerprint (incl. +1 suppression, P-arc, lag equality)
- 077 colours: real checked 5320 hits 0; shuffled control checked
  5320 hits 0; total 10640
- 078 positions: generated 16524, unique/checked 11848, x_only 0, hits 0
- 079 dates: FAILED self-test before checking (0 checked this run)
- 080 hash160: skipped

Oracle-checked subtotal this run (071–078, excl. control):
852+232+2095+486+9216+5320+11848 = 30,049. Hits 0. NOT SOLVED.

## CI final (run 48824235205, commit 3fe98fe) — GREEN

All steps passed. Seat 079: self_test ok; dates/datetimes/ids/obvious/
affixed families 29,225 unique scalars + small range [1,200000]
200,000 checked; total checked 229,225, hits 0. Seat 080: generated
19,751, checked_unique 14,869 HASH160 relations, hits 0, best prefix
2 bytes / 4 nibbles (chance), relation_hits 0, sanity
HASH160(pubkey)==witness true.

Batch 08 oracle-checked total: 30,049 + 229,225 = **259,274**
(+5,320 shuffled control +14,869 HASH160 checks). Hits 0. NOT SOLVED.
Batch-08 CI steps removed from push workflow after this green run
(scripts remain in tools/ci/, counts recorded here) so later batch
pushes do not re-run the 12-minute sweep.
