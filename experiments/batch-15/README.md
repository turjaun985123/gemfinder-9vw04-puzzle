# Batch 15 — Digit-generator fingerprint (seats 141-150)

Actual 10/10 ran (cumulative 150/200). Seats 141-149 CI simulation
scripts (cap 20,000 offers each, statistics only, 0 oracle candidates by
design); seat 150 synthesis. Question: what process generated the
525-digit stream (no equal digits lags 1-3, +1 step count 6 vs -1 28,
+-3/+-4 share 62.6%, P-arc {0,1,6,7,8}, marginals near-uniform)?

Analytic verdicts pre-CI: rejection sampler dead as sole mechanism
(label-permutation symmetry forces uniform nonzero steps, agent 142);
memoryless step kernel dead (forces ~69 lag-2 repeats vs 0, agent 143);
shuffle-bag dead at every block size (symmetry + marginals + lag, 144);
no letter-arc system — P alone distinct=5, phase/letter unidentifiable
(145); raw human/keyboard dead on +1 sign (146); plain PRNG extraction
dead by counting, P(lag ban)~10^-81 (147); Kronecker/Beatty dead by
construction, low-discrepancy explains only marginals (148); ciphertext/
fixed-width payload dead, capacity fine but shape fails (149).
Seat 150: generator NOT identified; residual gap is a conjunction
(asymmetry + hard lag bans + gap clock + per-digit tilt + phase effects);
composite PRNG+asymmetric-postprocess fits all but is underdetermined;
generator ID would not help key recovery (digits already known) absent
an evidenced seed=key/payload link. Pre-registered CI reading rules in
agent-150.md section 6.

CI run 48830548471 GREEN: all generator classes rejected as sole mechanism (real extreme 75/162 metrics iid, 78/162 shuffled); 0 oracle candidates, hits 0. NOT SOLVED.
