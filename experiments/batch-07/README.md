# Batch 07 — Grey map II + WIF construction

**Actual agents ran: 10/10 (cumulative 70/100). Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Coordinator synthesis

- 52 never emerges naturally from 20 grey digits; principled lengths
  10/20/36/40/72/80. Grey map literal = fragment/intermediate.
  Only principled 20->52 route is scalar/hash encoding (0 evidence).
- Controls: grey is NOT special under batch-06 mechanisms
  (M/G/N score same/better; grey token bigrams 0). Claims must beat
  control range through identical pipeline.
- Grey map on post/address/token: dead. Colour->case: dead
  (lowercase only {g,m,n,o} or uppercase only {G,M,N,O}).
- Pair-collapse: token structurally unreachable in grey-20/special-80;
  all-525 zero token trigrams.
- Author-plausibility ranking (066): top untested = next-matching-digit
  scan (read grey digit, scan forward, take letter/pair of next pair
  with that digit; repeat to 36/52), then per-O skip-d-take-next,
  take-d runs, bucket reading. Batch 08 tests these in CI.
- Placement maths: 36-char fragment feasible only as prefix
  (union-BSGS 2^27.9), 40 feasible any scalar-zone placement,
  20 dead everywhere. Mask middle 20 = grey picks -> strongest shape
  is 36-char preimage/passphrase hashed to WIF.
- Uncompressed WIF (51, '5') cannot be excluded; carry both targets.
- Token filter correction: type-constrained p_w 370x uniform;
  T1 is chance at core sweep, T2-independent remains decisive.
