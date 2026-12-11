# Batch 14 — Mask-middle preimage deep dive (seats 131-140)

Actual 10/10 ran (cumulative 140/200). Seats 131-136, 139 CI scripts
(cap 20,000 each, counts/hits only, M/G/N + shuffled-grey seed 20261211
controls); seats 137, 138, 140 analysis/synthesis.

Scope: 20-char middle sources pre-registered by agent 130 (exact-20 or
declared first-20, identity form, never tiled) in the 36-char frame
[head6][9vw04][middle20][9vw04] and variants: hash lanes (131), head
rules x token 9vw04/9vwo4 (132), each-char-twice filter + type-constrained
chance accounting (133), frame lengths 36/40/51/52 + literal-WIF gate
census (134), passphrase forms (135), hex/base58/base36/base62 decoding
lanes (136), paired-control separation census (139). Analysis: token-twice
designability/filter maths (137), 36-char WIF-prefix BSGS union width
(138), mask-middle synthesis with enumeration bounds (140).

Known overlaps declared in-seat (reference anchors, not new coverage):
canonical-frame sha256 repeats batches 11-13 E2 on some middles; seat 131
seeds harness seen-set with seat 092 frame scalars. Gross CI offers must
not be summed as unique candidates.

CI run 48829504424 GREEN: real checked 9304, controls 36848, truncated 0, hits 0. NOT SOLVED. Mask-middle demotes to weak per agent-140 reading.
