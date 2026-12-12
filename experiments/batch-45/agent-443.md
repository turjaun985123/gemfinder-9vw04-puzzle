# Agent 443 — R1/R1b price refresh on measured F_unique; Run A unchanged

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Reading, grep and
arithmetic on published counts only: no local build, test, grind,
search, or oracle check; no fragment, scalar or key printed; no
author contact; no shared-file edit; no commit from this seat.
Priceable only — this seat authorises no build and no run.

Assignment: ROSTER5, Batch 45, seat 443. Sources read:
`experiments/batch-37/README.md`, `agent-361.md`, `agent-362.md`
(R1), `agent-363.md` (R1b), `experiments/batch-39/README.md`
(Gate B Option 2 A+R1, with its seat-388 pricing basis checked by
grep), and `experiments/batch-44/README.md`. HEAD `a878fe4`,
cumulative 440 agents before this batch, weights
K 6.4 / P 5.5 / N 88.1.

## Verdict up front

**PRICE-REFRESH-CONFIRMED, RUN-A-UNCHANGED, GATE-B-NO-GO.**
The R1/R1b cells that agents 361–363 correctly left UNSET before
Batch 37 CI are now priced on the measured, deduplicated
`F_unique` counts published in the Batch 37 verdict
(CI `48933814407` GREEN, `truncated=0`). Nothing in Batch 44
changes those counts: it carries maintenance/provenance items and
states Batch 45 scope is priceable only, no run authorised, gates
A/B still UNAPPROVED / NO-GO. Run A counts are unchanged (below).
Option 2 (A+R1, ~+8% over A alone) and A+R1+R1b (~1.6x Option 2)
pricing bases are restated and arithmetically re-checked from the
published rounded exponents. No build or run is authorised here.

## 1. R1 refreshed pricing (L37–40, measured F_unique)

Agent 362 defined the pricing input exactly: `F_unique(L)` is the
deduplicated clean count across all R1 families at that length —
gross offers and per-family sums price nothing — at ungated
placements `p = 2..45-L` (P = 4/5/6/7 at L40/39/38/37), priced at
full `F_unique x P` before any Run A verdict (subsumption vs R0
removes placements only after a completed Run A null, never
before). Agent 361's ranked table left these rows UNSET pending
that census; the Batch 37 verdict filled them:

| Tier | L | F_unique (measured, truncated=0) | Ungated P | Total (published) |
|---|---:|---:|---:|---:|
| R1 | 40 | 336 | 4 | 2^18.0 |
| R1 | 39 | 338 | 5 | 2^21.3 |
| R1 | 38 | 346 | 6 | 2^24.5 |
| R1 | 37 | 348 | 7 | 2^27.7 |

Reading, unchanged from Batch 37: the whole R1 tier is cheaper
than Run A. Summing the published rounded totals,
2^18.0 + 2^21.3 + 2^24.5 + 2^27.7 = 2^27.87, i.e. R1 as a whole
prices at approx. 2^27.9, dominated by L37 (the three longer
lengths together add only about 12% on top of L37 alone). These
are sizing numbers, not signal: clean counts at these lengths
occur in controls by construction, and no census count moves the
weights (K 6.4 / P 5.5 / N 88.1 verbatim).

## 2. R1b refreshed pricing (novel L36)

Agent 363 defined R1b as a subtraction, not a discovery: the
deduplicated union of the 11 candidate new L36 families minus
R0's clean set, with renamed rows (above all `scan_exact`, novel
must be 0) never summed as new coverage. Measured result
(Batch 37 verdict):

| Tier | L | Union F | Minus R0 overlap | Novel F_unique | Total (published) |
|---|---:|---:|---:|---:|---:|
| R1b | 36 | 471 | 160 | **311** | 2^30.9 |

Arithmetic check: 471 - 160 = 311, exact. R1b sits at ungated
`p = 2..9`, the same placement set as Run A, carries its own
expect-values, and never joins or re-freezes R0. Because the R0
overlap is already subtracted, a later Run A null removes 0
further fragments from this set; conversely R1b's price does not
depend on Run A's outcome. At 2^30.9 it is Run-A-class per
session — roughly 5.4x the entire R1 tier (2^(30.9-27.87)) —
which is why it is priced as a separate decision step, not folded
into Option 2.

## 3. Run A counts unchanged (confirmation)

Confirmed against Batch 37 and Batch 39/44, field by field:

- Frozen spec: **L36, F = 169** (grand union), **tier-1+2 = 66**,
  **distinct = 1586**, `truncated = 0`, ungated **`p = 2..9`**.
  Anchors reproduced in Batch 37 CI: real 169, controls
  202 / 254 / 267 / 228 (controls never searched).
- State: **NOT STARTED**, solver **UNBUILT**, Gate B **NO-GO**
  (Batch 39 verdict; Batch 44: gates A/B still UNAPPROVED / NO-GO,
  Batch 45 priceable only).
- Pricing basis for the ratios below (seat 388, Batch 39):
  Run A alone approx. **2^31.514** giant steps untiled. This seat
  does not re-price or re-freeze Run A; it only uses the published
  basis to check the Option 2 / Option 3 ratios.

No count in this section moved. In particular, R1/R1b measurement
did not mutate R0: R1 identity overlap with R0 is 0 by length
(L37–40 vs L36), and R1b is defined minus R0.

## 4. Option pricing basis restated (arithmetic re-check)

From the published rounded exponents (A = 2^31.514,
R1 = 2^27.87 summed above, R1b = 2^30.9):

| Option | Scope | Total | vs A alone | vs Option 2 |
|---|---|---:|---:|---:|
| 1 | Run A alone | approx. 2^31.514 | 1.00x | — |
| 2 (recommended scope, Batch 39) | A + R1 (R1 only after A completes null) | approx. 2^31.62–31.63 | **~+8%** (computed +8.0%) | 1.00x |
| 3 | A + R1 + R1b (each only after the previous completes null) | approx. 2^32.31 | ~1.73x (R1b alone ~+65% of A; computed +65.3%) | **~1.6x** (computed 1.61x) |

The recomputed ratios match the Batch 39 decision pack
(Option 2 ~+8% over A; A+R1+R1b ~1.6x Option 2) within the
rounding of the published exponents; no re-pricing is declared.
Sequencing is part of the basis, not decoration: R1 runs only
after a Run A null, R1b only after that, counts and verdicts
reported per tier and never merged; a longer-fragment null closes
nothing shorter. There is no R2 session to price (L41–44 = 0,
empty-by-supply, Batch 37), and R3/R4/tail placements are outside
all three options.

## 5. What this seat does not do

It does not authorise building the solver, starting Run A, or
running R1/R1b in any combination; Gate B remains NO-GO and the
build commission remains the first decision (Batch 39). It does
not re-census, re-derive, or estimate any cell: every count above
is quoted from the Batch 37 measured verdict or the Batch 39
pricing basis, and the only new numbers are the ratio arithmetic
in sections 1, 2 and 4. It moves no judgement weight, contacts
no author, and closes no deferred item from Batch 44.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Key pricing states: R1 L40 = 336 (2^18.0), L39 = 338 (2^21.3),
L38 = 346 (2^24.5), L37 = 348 (2^27.7), whole tier approx.
2^27.9; R1b novel L36 = 311 (union 471 - R0 overlap 160,
2^30.9); Run A frozen L36 F = 169, tier-1+2 = 66, distinct 1586,
p = 2..9 ungated, NOT STARTED, solver UNBUILT, Gate B NO-GO;
Option 2 A+R1 ~+8% over A; A+R1+R1b ~1.6x Option 2.
Priceable only; no build/run authorised.

## Next step (exact)

None from this seat beyond coordinator synthesis: quote the
section 1/2 measured rows and section 4 ratios verbatim in the
Batch 45 verdict, keep Run A frozen and first in every option,
and leave Gate B NO-GO until the owner takes the build-commission
decision. Any future session still needs its own declared window,
benchmark projection, and owner approval — none is granted here.
