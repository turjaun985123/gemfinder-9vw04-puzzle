# Seat 494 — Generator/construction verdict v5 (Batch 50)

**Candidates checked 0, hits 0, NOT SOLVED.** Counts/weights only; no
candidate generation, no local run, no author contact, no commit.
Sources: `experiments/batch-40/README.md` (verdict v4, seat 394),
`experiments/batch-36/README.md` (DIR-N-SUBDIVIDED), and
`experiments/batch-41/README.md` through `experiments/batch-45/README.md`.

## Verdict v5

**GENERATOR-CLOSED (provenance-only) + DIR-N-SUBDIVIDED — no flip, no
booked weight movement in Batches 41–45.** Operative weights carry
verbatim: **K 6.4 / P 5.5 / N 88.1**. Inside N, flawed remains favoured
over metering ≈3:1 (seats 267/353) as a repartition, not new evidence.

Batches 41–45 were intake (41), S1 fixtures/nonce closure (42),
public-surface/prize watch (43), maintenance/provenance (44), and
deferred-tier/hash/tail pricing (45). None produced a construction-
direction observable, a G-layer generator naming, breakdown content, a
control-beating corroborating test, or a hit — the only routes priced
as able to move K/P/N materially (seat 358: K/P order flip LR > 1.18 is
cheap; tying N needs m_K > 13.8 / m_P > 16.0; flip bars 20/30; no
statement-type observable reaches N's price, caps ≤10). Every candidate
item below is examined for whether it *could* move K/P/N, and why it
does not.

## Δ table vs operative K 6.4 / P 5.5 / N 88.1

| Line | ΔK (pp) | ΔP (pp) | ΔN (pp) | Landing K/P/N | Booked? |
|---|---:|---:|---:|---|---|
| Operative baseline (v4, Batch 40) | — | — | — | 6.4 / 5.5 / 88.1 | — |
| Batch 41 intake repeat | 0.0 | 0.0 | 0.0 | 6.4 / 5.5 / 88.1 | yes (null) |
| Batch 42 S1 fixtures + nonce closure | 0.0 | 0.0 | 0.0 | 6.4 / 5.5 / 88.1 | yes (null, scope-bound) |
| Batch 43 surface + prize watch | 0.0 | 0.0 | 0.0 | 6.4 / 5.5 / 88.1 | yes (null) |
| Batch 44 maintenance + provenance | 0.0 | 0.0 | 0.0 | 6.4 / 5.5 / 88.1 | yes (null) |
| Batch 45 deferred tiers + hash/tail pricing | 0.0 | 0.0 | 0.0 | 6.4 / 5.5 / 88.1 | yes (null) |
| **Verdict v5 combined (41–45)** | **0.0** | **0.0** | **0.0** | **6.4 / 5.5 / 88.1** | **yes** |
| Seat-259 conditional fold (see below) | −0.8 | −2.1 | +2.9 | 5.6 / 3.4 / 91.0 | **no — separate bookkeeping line only** |

All rows sum to 100.0. Ranking N ≫ K > P is unchanged in every row,
including the unbooked conditional row.

## Item-by-item: what could have moved K/P/N, and why it does not

### Batch 41 — intake repeat: INTAKE-NOT-LANDED

- **Breakdown non-arrival** is the only item with a pre-registered
  direction channel (seat 353 bands move flawed-vs-metering on
  *content*). It did not land on the public index; the promised
  next-week window had not opened at check time. Promise and
  non-arrival are both LR = 1 schedule facts (353/358): silence is
  never deflection evidence and never flawed/metering evidence.
  Δ = 0. The unindexed live-browser X leg remains a parent leg, not a
  null — an unrun leg cannot book a delta in either direction.
- **Prize unmoved** (2,020,760 sats, 2 UTXOs, 4 txs, mempool 0, two
  explorers): confirms NOT SOLVED; it is not construction evidence.
  A prize move would be a hit/solve event, not a K/P/N update.
- **Construction watch (407): no trigger.** 0 new construction-order,
  timeline, or close-call statements; closeness LR = 1; caps frozen.
  The cheap K/P order flip (LR > 1.18) was available to any qualifying
  statement and none arrived — absence of a statement is LR = 1, not
  evidence for the incumbent order.
- **Generator watch (408): T1-NOT-FIRED/CLOSED.** 0 new tool/generator
  statements; nothing names a G-layer pipeline. Mirror parameter
  NOT-FIRED, skip-N gate CLOSED (406): no sourced parameter, so no
  lane opened whose result could move weights.

### Batch 42 — S1 fixtures + nonce closure: S1-CLOSED, scope-bound null

- The affine nonce box (a ∈ {−2,−1,1,2}, b ∈ [−1024,1024]; 8,196 real
  relations, hits 0, controls pass) is the one genuinely new *tested*
  null in 41–45, so it is the item most needing a stated reason.
  It does not move K/P/N because: (i) it is **scope-bound** — the null
  covers exactly that box; outside-box/S2/S3 remain unlicensed, so the
  null cannot be extrapolated to a construction class; (ii) the nonce-
  relation family was never assigned K/P/N mass in the direction
  model — K/P/N price *how the puzzle was constructed* (key-first /
  puzzle-first / neither-flawed), and a small-box signature-relation
  null has no pre-registered LR against any of the three; inventing
  one post hoc would be denominator laundering; (iii) the batch
  verdict itself booked "no weight movement either way." A hit inside
  the box would have been a solve, not a delta; the null is
  correspondingly not a delta. Δ = 0.
- Fixture fetching/integrity (412/413), same-k/neg-k re-assert (414),
  and controls (416) are correctness infrastructure for that null;
  they add no direction evidence.

### Batch 43 — public surface + prize watch: SURFACE-INCONCLUSIVE

- 0 new indexed author posts, aggregators unchanged (views +18 only),
  Reddit/Bitcointalk 0/0/0, video delta 0 with metadata 429-blocked
  (UNRUN, not null), prize unmoved. **SURFACE-NULL is forbidden** by
  the seat-430 precedence precisely because legs are unrun
  (REPLIES-NOT-RUN, index-blindness caveats). An inconclusive surface
  cannot book Δ ≠ 0, and booking Δ = 0 here means "no update," not
  "absence confirmed." Close claims remain LR = 1.
- Solver-theory ranking (428: S2 > S5 > S4 > S6 > S3-gated > S7 > S8)
  re-orders *solver* lanes after S1 closure; it assigns no mass to
  K/P/N and must not be read as a direction update.

### Batch 44 — maintenance + provenance: MAINTENANCE-CARRIED

- **Provenance items 431–433 are the only ones adjacent to the
  generator question** (mirror PNG still missing; promise copy
  recovered as coordinator-record, not screenshot; HINTS row 12 gloss
  unsourced). They do not move weights: a missing artefact sources no
  parameter (seat 345 test), an unlanded screenshot is not citable as
  sourced, and the batch itself labels 431–433 "not citable as
  sourced." If the mirror PNG lands, it reopens at most the
  asymmetry channel as a *test*, priced then — provenance alone
  remains LR ≈ 1 for generation (Batch 34 ceiling m ≤ 2).
- Gates (434), exit codes (435), count correction (436), negative
  ledger v5 (437), counts reconciliation (438, gross 660,133
  unchanged), and inventory (439) are bookkeeping/CI hygiene.
  Correcting our own ledger is not evidence about the author;
  discrepancies D2–D8/D10 carried by name change no weight.

### Batch 45 — deferred tiers + hash/tail pricing: PRICEABLE-WITH-UNSET-CELLS

Pricing is not evidence: a priced-but-unrun tier has produced no
oracle result, and authorising no run means no null was earned.
Item by item:

- **Run A / R1 / R1b / R5 / H2 / Run C: PRICEABLE-ONLY.** No run, no
  result, Δ = 0 by construction. Gate A UNAPPROVED, Gate B NO-GO.
- **R2 L41-44 CLOSED empty-by-supply (F_unique = 0 measured):** a
  supply census — there was nothing to test. An empty lane is not an
  oracle null against any construction hypothesis; it removes a
  *solver* option, not K/P/N mass.
- **R3 L35 F_unique = 479 not control-beating** (controls
  388/393/477/476): consistent with the standing grey demotion
  (Batch 40 seat 395, weak never control-beating). Re-confirming a
  demotion already priced books no second delta; deferred ≠ closed,
  searched 0.
- **R4/R5 deferred, tail p = 10 admissible / p = 11 decision-only /
  p ≥ 12 dead at family scale:** admissibility and family-scale death
  are solver-economics statements. "Dead" here means not worth
  re-spending, not falsified as construction; no LR against K/P/N was
  pre-registered for any tail row.
- **H1 hash lane: CLOSED as run (hits 0); per-cell counts RECOVERED
  by seat 444** from the CI log (new_real_total = 2, L40 only;
  controls new = 2 each; direct_offered = 10; truncated 0). This is
  **bookkeeping recovery of an already-closed lane**: the result
  (hits 0) was already on record and already priced as closed; seat
  444 recovered the *counts*, superseding an unpublished carry. New
  bookkeeping about an old null is not a new null, and the recovered
  counts (real 2 vs controls 2) show no control-beating signal that
  could have carried an LR anyway. Δ = 0.
- **UNSET cells named, none zero-filled (448):** explicitly not
  evidence; zero-filling them into a delta would fabricate one.
- **No reopening trigger fired for any deferred row (449);**
  breakdown still INTAKE-NOT-LANDED. Batches 46/47/49 decision-gated,
  48 trigger-gated — gate states are schedule facts, LR = 1.

## Seat-259 discrepancy — carried by name, unresolved

Unchanged from v4: operative weights are 6.4/5.5/88.1 while seat 259's
unapplied P-STRAINED conditional fold would give **5.6/3.4/91.0**
(Δ −0.8/−2.1/+2.9). Nothing in Batches 41–45 touches it — no batch
recomputed the baseline, and none of their items is the bookkeeping
correction. This verdict does not resolve it and does not bury it in
a Batch 41–45 delta. Any correction must be its own bookkeeping line,
applied to the baseline before — not inside — any future evidence
delta. Until then every Δ above is stated against operative
6.4/5.5/88.1, with the conditional baseline shown alongside.

## Generator status and reopen triggers (named)

Generator remains **CLOSED, provenance-only** (Batch 34, reaffirmed
408): provenance is null at named-tool level, only the tool class
narrowed (author-held literals implemented by a script/CSS-class
tool); renderer/encoder provenance is the explicit non-trigger and
its ceiling (m ≤ 2) sits structurally below the 20/30 flip bars.
No generator seats, seed search, or candidate work is authorised.

Reopen triggers, exhaustive as on record (seat 240 via 408):

1. **Trigger (i):** author/tool evidence naming a **G-layer**
   generator/tool specifically enough to test — a specific tool/
   language/library/function/site plus the process it implies for the
   digit stream, verbatim-recorded, with a bounded test writable from
   the statement alone. Firing authorises one bounded pre-registered
   batch testing that named thing only, not a general programme.
   Class-only answers ("I wrote code"), renderer answers, and
   literal-cycle/palette confirmations are schedule facts, LR = 1.
2. **Trigger (ii):** a named pipeline + seed reproducing all 525
   digits in CI.
3. **Trigger (iii):** independent seed↔key link evidence.
   (Seed/parameter values volunteered are not trigger (i) by
   themselves: stop and escalate to the owner; never print/commit/
   check values from a seat.)

Direction-level movers, for completeness: breakdown *content*
landing in a pre-registered seat-353 band (moves flawed-vs-metering
inside N; promise/non-arrival LR = 1), and a control-beating
corroborating test or a hit (the only routes past the LR 20/30 flip
bars). None fired in Batches 41–45.

Candidates checked 0, hits 0, NOT SOLVED.
