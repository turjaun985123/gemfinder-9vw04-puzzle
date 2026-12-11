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
