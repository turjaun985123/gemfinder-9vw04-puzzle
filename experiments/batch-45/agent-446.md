# Agent 446 — Tail gate refresh: p=10 admissible / p=11 declared-decision / p≥12 dead

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Reading and arithmetic on published counts only. No fragment was
generated, gate-tested, or oracle-checked; no author contact; no
shared edits; no commit by this seat. This seat authorises no run.
Sources: seat 368 (batch 37, final tail pricing p=10..16), batch-37
README (tier table finalised, Run A unchanged), batch-44 README
(cumulative 440 agents, weights K 6.4 / P 5.5 / N 88.1 unchanged,
Gates A/B UNAPPROVED / NO-GO, Batch 45 priceable only).

## Verdict up front

Refresh finds **no input movement and no state change** since seat
368: family scales, gate fractions, the Run A yardstick, and the
weights are all as frozen, and no placement-specific evidence for
any tail placement has been recorded in the interim. The three
states therefore stand exactly as priced in 368:

- **p=10 — ADMISSIBLE** (gate-test alongside a declared family run;
  search passers budgeted by actual survivor count). Admissible is
  a pricing state, not an approval: nothing is authorised now, and
  p=10 is not inside Run A (frozen p=2..9 ungated; adding it would
  change that run's scope and null).
- **p=11 — DECLARED-DECISION ONLY.** Gate-test and record survivors
  free; searching any passer requires a prior declared decision by
  the owner, on evidence itemised below. No such decision and no
  independent motivation are on record.
- **p≥12 — DEAD at family scale; must not be re-spent** without a
  named trigger from the list below. Gate-test/record only; a
  survivor count of 0 is a completed null for that placement,
  obtained free, and is the only family-scale value on offer.

## Units (seat 368's, unchanged)

All prices are log2 capped-giant steps for a single L=36 placement,
baby table `m=2^24` shared per placement, built only if survivors
`S ≥ 1`. Two prices per placement, and the distinction is the whole
gate: **expected giant** (linear in `E[S]`, the planning average)
vs **giant per passer** (the commitment actually incurred once the
free gate returns a survivor; also the price of a true fragment,
which passes its gate with probability 1). Cost is bimodal — most
fragments die free at the gate (`O(R)`, `R ≤ 16`), each passer is a
full width-1 rectangle — so budgets are set from actual `S` after
gating, never from `E[S]`. Yardstick: whole Run A (8 placements,
p=2..9, F=169) `2^31.514`; one ungated interior placement expected
`2^28.514` at F=169. Family scale F=66 (headline) / F=169 (grand
census); F=1000 remains a hypothetical scaling column (+2.565 bits
on every expected giant), not a census count.

## Refreshed table (368 cells re-derived, no movement)

| p | gate g | giant / passer | × Run A / passer | E[S] F=66 | E[S] F=169 | P(S≥1) F=169 | exp. giant F=66 | exp. giant F=169 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 3.853% | 2^25.965 | 0.021× | 2.54 | 6.51 | 99.9% | 2^27.310 | 2^28.667 |
| 11 | 0.450% | 2^31.823 | 1.24× | 0.30 | 0.76 | 53.4% | 2^30.074 | 2^31.431 |
| 12 | 0.392% | 2^37.681 | ≈72× | 0.26 | 0.66 | 48.5% | 2^35.729 | 2^37.086 |
| 13 | 0.781% | 2^42.539 | ≈2.1×10^3× | 0.52 | 1.32 | 73.4% | 2^41.583 | 2^42.940 |
| 14 | 1.563% | 2^47.397 | ≈6.0×10^4× | 1.03 | 2.64 | 93.0% | 2^47.441 | 2^48.798 |
| 15 | 3.125% | 2^52.255 | ≈1.8×10^6× | 2.06 | 5.28 | 99.5% | 2^53.299 | 2^54.656 |
| 16 | 6.250% | 2^57.113 | ≈5.1×10^7× | 4.13 | 10.56 | ~100% | 2^59.157 | 2^60.514 |

Shape, restated because it drives every state below: from p=11 on,
`58^s < 2^32` (checksum floor), so the free-checksum superset stops
shrinking and expected cost climbs ≈5.86 bits per step right; the
reopening gate at p=14..16 (residue classes R doubling) buys more
passers, each more expensive — it never buys relief. A gate pass
is not signal at any placement: controls pass at the same rate
(368, after 205 §4).

## p=10 — why admissible

- Expected giant `2^28.667` at F=169 sits 0.153 bit from an ungated
  interior placement (`2^28.514`) and 2.847 bits (≈7×) below the
  whole Run A giant; at F=66 it is `2^27.310`. In expectation p=10
  is interior-priced, not tail-priced.
- The committed price is also bounded: one passer is `2^25.965`,
  ≈2% of Run A. Even the expected 6.51 passers at F=169 (sd ≈2.5)
  sum, in expectation, to the interior-scale figure above. There
  is no bimodal trap: the bad branch is cheap.
- Passers are near-certain (P(S≥1)=99.9% at F=169), so admission
  must be budgeted by the actual `S` the gate returns — plan for
  the count, not the mean — but no plausible `S` reaches Run A
  scale (that would need ≈47 passers against E[S]=6.51).
- Robustness: even at the hypothetical F=1000, expected giant is
  `2^31.232`, still below Run A. Admission does not depend on the
  family staying at 169.
- Boundary: admissible to gate-test and search **alongside a
  declared family run**, as its own priced row. It is not admitted
  into Run A itself (p=2..9 ungated, unchanged per batch-37/44),
  and this refresh authorises neither.

## p=11 — why a declared decision, whose, on what evidence

p=11 is the last tail placement in session range, and it is priced
per actual passer, not in expectation. The trap is that the
expectation looks admissible — `2^31.431` at F=169, a hair below
Run A — while the commitment is not: E[S]=0.76 yet P(S≥1)=53.4%,
so more often than not the gate returns a passer, and that single
passer costs `2^31.823`, ≈1.24× the entire 8-placement Run A
giant. Two passers double that. Averaging hides a coin flip whose
losing branch is a whole extra Run A; that is exactly the spend a
declared decision exists to own. At F=1000 the expectation itself
crosses to `2^33.996`, so growth in supply only hardens the gate.

**Whose decision:** the owner's, explicitly, naming p=11. It is
not a coordinator or seat call, it is not implied by any standing
"don't stop" order, and it is separate from Gate B / Run A approval
(batch 44: Gates A/B UNAPPROVED / NO-GO; Batch 45 priceable only).
A generic approval of Run A (p=2..9) or of a family run does not
carry p=11 with it.

**On what evidence** — all four, recorded before any passer is
searched (gate-testing and recording `S` are free and may precede
the decision; `S ≥ 1` alone is not evidence, since controls pass
at the same 0.450% rate):

1. **Placement-specific motivation** independent of the gate:
   something that singles out p=11 over p=10/p=12 (a declared
   extract at that placement, an author/source statement, a
   structural argument). Seat 368 recorded none; batch-37 and
   batch-44 READMEs record none since, and weights are unmoved.
2. **Actual survivor count** `S` from the free gate, with the
   budget stated as `S × 2^31.823` capped-giant steps — not the
   `2^31.431` expectation.
3. **Session acceptance at that price**: explicit acknowledgement
   that one passer ≈1.24× Run A, in the same units, on top of
   whatever run it accompanies.
4. **Scope sentence**: what a completed null at p=11 would close
   (the gated family at that placement only) and what it would
   not (every other placement, every other family).

Until those exist, p=11 stays gate-record-only.

## p≥12 — why dead, and the named triggers for any re-spend

Dead three ways, as in 368, all against the Run A yardstick:
(1) expectation — `2^35.729` at p=12/F=66 already (≈18.6× Run A),
`2^37.086` at F=169 (≈47.6×), rising ≈5.86 bits/step to
`2^60.514` at p=16, so any sweep containing a p≥12 placement is
dominated by that placement alone; (2) per passer — one p=12
passer is `2^37.681` (≈72× Run A), p=13..16 run
`2^42.539 … 2^57.113`, and attainability triggers rather than
rescues this price, since a true fragment there pays it in full;
(3) passers are not a rare escape — P(S≥1) at F=169 is 48.5% at
p=12 rising to ~100% at p=16, E[S] > 1 from p=13 on, so "gate
first and hope for zero" fails as a plan (at p=12 it is a coin
flip whose losing branch costs 72× Run A). The memory-unbounded
optimum does not reopen the tail either (baby tables
`2^29.865 … 2^43.540` entries at p=12..16, past owner-PC memory).
Deferred ≠ closed: these per-passer prices are the re-entry cost,
held in the ledger, not spent.

**Re-spend requires a named trigger, declared in advance.** Any
one of:

- **T1 — Placement-specific evidence:** a future extract declared
  at an exact p≥12 placement with evidence singling out that
  placement (author/source statement or equivalent), converting
  the spend to a single-fragment exception priced from the
  per-passer column × actual `S` — never a family sweep.
- **T2 — Measured pricing-model change:** a solver/hardware change
  *measured* (benchmark in the same capped-giant unit) to close
  the gap — ≥6.167 bits (≈72×) for a single p=12 passer merely to
  reach Run A scale, more per step right — or to make the
  memory-unbounded baby feasible on the owner's PC. Asserted
  speedups do not count.
- **T3 — Owner declaration at full price:** an explicit owner
  decision naming the placement, the actual `S`, the multiple of
  Run A being accepted, and the independent motivation (the p=11
  evidence list, at p≥12 prices). Willingness without motivation,
  or a standing continue-order, is not this trigger.

**Non-triggers** (must not be treated as reopening): a gate pass
or `S ≥ 1` by itself; elapsed batches/agents (440 and counting);
weights movement (none — K 6.4 / P 5.5 / N 88.1 verbatim); a
future Run A null (it would close p=2..9 only and says nothing
placement-specific about the tail); cheaper tiers elsewhere
(R1/R1b pricing does not discount the tail); family growth (it
raises every expected giant); re-deriving this arithmetic.

## Candidates checked / Hits

0 / 0. Pricing refresh only; no candidate, fragment, or scalar was
constructed, gate-tested, or oracle-checked.

## Next step

Coordinator: carry the three states into the Batch 45 synthesis
verbatim — p=10 admissible (own priced row, budgeted by actual
`S`, not inside Run A), p=11 declared-decision-only (owner, four
evidence items above, none on record), p≥12 dead/gate-record-only
with triggers T1–T3 as the sole re-entry path. No run authorised.
