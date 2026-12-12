# Agent 259 — Construction-direction likelihood synthesis (Batch 26)

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Synthesis only: `tools/ci/check_259_puz.py` (written, syntax-checked,
**not run locally**; CI only, counts/statistics only, 10,000 simulated
draws ≤ 20,000 cap). No candidate constructed, checked, or printed.
No commit from this seat. Sources: agent-249, agent-250, batch-25
README close (10/10, CI 48929721987 GREEN, hits 0). Seats 251–258 are
parallel/unknown here; nothing below asserts their results — §4 prices
their possible outcomes conditionally, per agent-250 P1–P6.

**Verdict up front: K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%. Batch 25's
K-STRAINED close cost key-first roughly a third of its mass and nearly
erased the K-over-P lead (odds 1.6 → 1.18, a coin-flip-grade margin),
while the operational null strengthened. The batch-26 *design* moves
nothing — a design has LR 1 — it only fixes what seats 251–258 must
show. Agent-249's pre-registered flip criteria stand unmoved (LR ≥ 20
for K, LR ≥ 30 for P), but from the new base LR 20 now buys K only
≈58%, not declaration grade; that needs LR ≈ 29 (K) / ≈ 35 (P).**

## 1. Starting point and discipline

Agent-249 operative weights (incremental synthesis, §3b there):
**K 10.2 / P 6.5 / N 83.4**, with K = key-first retrofit with a
recoverable fixed extraction, P = puzzle-first ditto, N = operational
null (no recoverable fixed extraction as intended). This seat updates
*only* with evidence post-dating 249's sources, i.e. batch 25's close,
to avoid re-spending E1–E8. Judgement log₁₀ deltas, correlation
discount d = 0.5 as in 249; the script propagates judgement
uncertainty, it does not convert opinion into measurement. Per
agent-250 P6, one prior set, both families; per P2, symmetric
accounting — a strain charged to K in batch 25 must be charged to P
in batch 26 for the same failure shape, and vice versa.

## 2. Batch-25 delta blocks

Batch-25 close (README): key-first **K-STRAINED as simulated**; 241
embedding-A fingerprint comes from filler, not key; 242 token-twice
grind infeasible, mask schematic; 243 grey embedding integrated only
(with a P-distinct correction); 244 direction-identifiability gate;
245 colour MNO+G post-hoc; 246 dimensions coincidence/crop; 247 tweak
families fail; 248 WIF-cycle retrofit dead by I/O membership, manual
A-skip survives. ~140k sims, oracle 0, hits 0.

| Block | K | P | N | Basis / double-count guard |
|---|---:|---:|---:|---|
| B1 embedding strain A/B/C | −0.15 | 0.00 | +0.06 | K-STRAINED family state (250 §2): instances miss transfer fingerprints / need fitted choices. Scoped to A/B/C as simulated — hence −0.15, not −0.5; untested K variants remain. P untouched: batch 25 did not simulate it (250 P3) |
| B2 token/mask schematic | −0.06 | −0.08 | +0.04 | 242: forcing `9vw04` twice by grind is infeasible (K-B cost) and the 36-char mask reads schematic, not literal (P frame cost — new beyond 249's E2, which priced literalness as P's asset). Both fixed models pay; N, which already expects loose talk, gains |
| B3 colour/dimensions post-hoc | −0.04 | −0.04 | +0.05 | 245 colour assignment post-hoc, 246 grid dimensions coincidence/crop: two "designed-looking" features priced as defaults/coincidence. Symmetric per 250 S5 — removes apparent design evidence from both K and P, credits neither |
| B4 tweak/WIF-cycle vs manual | −0.05 | +0.07 | 0.00 | 247 tweak families fail and 248 WIF-cycle retrofit dead (K mechanisms), but manual alphabet-skip construction survives (248) — the one batch-25 result that is positively P-shaped. Small: survival is compatibility, not support (250 §2) |
| B5 identifiability gate (244) | 0.00 | 0.00 | 0.00 | Direction is weakly identifiable from fingerprints at all. No weight shift; widens judgement sd in the script and caps what any fingerprint LR may claim (§5) |
| **Sum (raw)** | **−0.30** | **−0.05** | **+0.15** | |

Not re-charged: grey nulls (249 E4; 243's integrated-only grey is
already inside B1, and 250 §5 forbids quoting C as a further grey
kill), digit-generator fingerprint (E5, provenance-only), wallet
biography (E1 — still K's sole load-bearing asset, now carrying a
smaller total).

## 3. Updated weights

Discount d = 0.5 on the raw delta (effective −0.15 / −0.025 / +0.075)
applied to 249's operative weights:

**K 6.4% / P 5.5% / N 88.1%.** Odds: N:K ≈ 13.7, N:P ≈ 16.1,
K:P ≈ 1.18.

Reading: batch 25 did what a strain verdict should — it demoted the
tested family without pretending to refute it, and the freed mass
went mostly to N, not to P, because B2/B3 taxed P too and B4's manual
survival is compatibility-grade. K > P survives only as a residue of
wallet biography (249 §4: drop E1 and the order flipped even before
batch 25). Quote K-over-P as *nominal*, N-over-both as *robust*.

## 4. Batch-26 design: conditional pricing (not evidence)

Agent-250's P1–P6 (frozen 244 metric vector, symmetric accounting,
outcome matrix, no re-simulation creep, single prior set) and the
251–258 roster are a *measurement instrument*, LR = 1 until results
land. What each landing would do to §3, pre-registered here so seat
260 applies it mechanically:

| Batch-26 family outcome | Update | Resulting K/P/N |
|---|---|---|
| P-SUPPORTED at 250 S3 material bar (log₁₀ LR ≥ 1 vs named alternatives, transfer metrics only) | LR 10 for P | 4.3 / 36.6 / 59.1 — material, **not a flip**; N still top |
| P-COMPATIBLE (expected ceiling for "looks like the real thing") | capped null-grade delta only | ≈ §3, N +≤1pt; direction undecided per 250 matrix (Strained × Compatible = weak favour P, no direction claim) |
| P-STRAINED/REJECTED-AS-SIMULATED, symmetric to B1–B3 | raw (0, −0.30, +0.15), d = 0.5 | 5.6 / 3.4 / 91.0 — both families strained; nulls gain, neither rescued by the other's failure |
| Null enumeration batch, controls declared | 249 confirm-and-park cap: Δlog₁₀ N ≤ +0.05 | 5.5 / 4.7 / 89.8 |
| P-INCONCLUSIVE / missing bookkeeping | no update | §3 stands; direction open, comparable run owed |

Symmetrically, no batch-26 outcome re-credits K: K's strain is
already booked, and 250 P5 bars re-running batch-25 embeddings with
tweaked choices to claw it back outside a new pre-registration.

## 5. Flip criteria — 249's LR 20/30, unmoved, repriced

249 pre-registered: flip to K on top requires LR ≥ 20 (K over N);
flip to P on top requires LR ≥ 30 (P over N); "interesting/close"
is LR ≤ 2 in advance and flips nothing. **Those thresholds are not
moved here** — moving them after batch 25 would be the goalpost
shift 250 exists to prevent. Their *meaning* from the §3 base:

- Tie with N now needs LR ≈ 13.7 (K) / ≈ 16.1 (P), up from 8.2/12.9.
- LR 20 for K → K ≈ 57.8% (top, not declaration grade; 249's base
  would have given ≈69%). Declaration grade (≥ 2/3) needs LR ≈ 29.
- LR 30 for P → P ≈ 63.4% (top). Declaration grade needs LR ≈ 35.
- K/P order flips on LR ≥ 1.18 for P over K — i.e. almost any
  P-compatible batch-26 landing, a token-predates author answer
  (249: LR 3–5), or B4-style manual-construction evidence at modest
  strength. Treat the order as already effectively tied.
- Qualifying evidence is unchanged from 249 §5: pre-registered
  control-beating separation (Bonferroni p < 0.001, excess ≥ 5, rate
  ratio ≥ 3× vs each of M/G/N/shuffled) with WIF-shaped output, a
  sourced head-6 rule, or a parameter-bearing author answer.
  Explicit non-flips unchanged: generator reproduction without a
  seed=key link, Base58-clean census passers, hash-lane near-misses,
  theme hints/closeness claims (LR = 1), and — new from batch 25 —
  any further fingerprint-only direction claim that ignores 244's
  identifiability gate (B5): fingerprint compatibility alone is
  capped at 250's COMPATIBLE state and cannot reach LR 20/30.

## 6. Sensitivity (analytic; script asserts and extends)

| Variant | K | P | N |
|---|---:|---:|---:|
| Base (d = 0.5) | 6.4 | 5.5 | 88.1 |
| d = 0.35 | 7.4 | 5.8 | 86.8 |
| d = 0.65 | 5.6 | 5.2 | 89.3 |
| d = 1.0 (no discount) | 4.0 | 4.5 | 91.5 |
| Delta halved | 8.1 | 6.0 | 85.9 |
| Delta doubled | 4.0 | 4.5 | 91.5 |
| Instance-only K (raw K −0.10: strain says nothing about family) | 8.8 | 5.9 | 85.3 |
| P-credit (raw P +0.10: manual survival priced as support) | 6.7 | 6.7 | 86.6 |

N is top in every variant (85–92%); the script asserts N > 80%
throughout and Monte-Carlo-propagates per-block judgement error
(sd 0.08, B5 sd 0.10, latent per-hypothesis sd 0.06) over
d ∈ {0.35, 0.5, 0.65, 1.0}, reporting medians, N p10–p90,
P(N top), P(K > P) — pre-registered reading: P(K > P) near 0.5 is
the honest statement of the K/P order; a scenario is not a finding,
the spread is. If CI's base differs from §3 by >0.3pt, script or
arithmetic is wrong — stop and reconcile, do not average. The two
judgement calls a critic should attack first: B1's −0.15 (instance
vs family scope) and B4's +0.07 (compatibility vs support); the
instance-only and P-credit rows bound both, and neither rescues a
fixed-construction majority.

## 7. Limitations

- Deltas are one seat's judgement on batch-25's README-level close;
  per-seat detail beyond the README was out of assigned sources.
  A blind re-scoring of B1–B4 would be a real check; re-running
  this script is not.
- N remains a composite (flawed-fixed vs no-fixed unseparated);
  batch 25/26 simulation cannot split it — only the author ask
  (249 §5 / 198 §3–4 lineage) or a hit does.
- Weights price *recoverable-as-intended* construction direction,
  not authorial intent, and authorise no candidate lane (250 S6).

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**.
- Simulated draws in script: 10,000 ≤ 20,000 cap; counts/statistics
  only; no candidate constructed or printed.

## Verdict

Construction direction, priced honestly: **N ≈ 88%, K ≈ 6%, P ≈ 5%**
— the null strengthened, key-first strained down toward puzzle-first,
and the K/P order reduced to a nominal residue of wallet biography.
Batch 26's design is sound and symmetric (250 P1–P6) but is not
evidence; its strongest plausible landing (P-SUPPORTED at the
material bar) still leaves N on top, and flipping the ranking still
requires 249's LR 20/30 class of result — control-beating separation
or a parameter-bearing author answer — which no simulation batch,
this one included, can manufacture. Direction verdict for seat 260:
apply §4's table mechanically; absent an LR-20/30 event, the honest
close is *both fixed families minority, null dominant, K/P tied for
second*.

## Next step

Coordinator: run `tools/ci/check_259_puz.py` in the batch-26 CI share
(base must match §3 within 0.3pt; report MC spread, P(N top),
P(K > P)). Seat 260: fold 251–258 through §4's conditional table and
250's outcome matrix without re-pricing B1–B5. Keep 249's flip
thresholds and non-flip list verbatim in the batch-26 README.
