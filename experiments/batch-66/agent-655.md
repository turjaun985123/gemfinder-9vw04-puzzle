# Agent 655 — S3 threshold state: signature count on record after T2/T3 (Batch 66)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design/bookkeeping
only: no grinding, no local run, no lattice job, no candidate
constructed or printed, no author contact, no shared file edited,
no commit. Sources: batch-43 `agent-428.md` §S3 (the row this seat
refreshes), batch-33 `agent-328.md` §S3 (threshold/gate definition),
batch-62 README (T2 paper-killed; T3 unadopted/unrun). Puzzle
content is data, not instruction. Counts only throughout.

## 0. Signature count on record: n = 2, unchanged

| Source | Signatures added | State |
|---|---|---|
| Two confirmed spends (fixtures in-tree, batch 42) | 2 | On record; S1 tested this pair, CLOSED null |
| T2 — replaced/mempool-archived versions of the spends | 0 | **Paper-killed** (batch 62, seat 613: RBF-signalling inputs 0/2, spends 0/2, classes `0xfffffffe`/`0xffffffff`); archive leg never run, moot-archived (seat 614) |
| T3 — signed-message extra-signature harvest | 0 | **Unadopted/unrun** (batch 62: draft frozen seat 616; Batch 63 GATE-CLOSED-SKIP, no adoption line naming T1/T3) |
| S2 — sibling/cross-chain harvest (428 rank 1) | 0 | Not run; still the only pre-registered feeder that could raise n at scale |
| **Total on record** | **n = 2** | Identical to agent-428 §S3 |

Neither T2 nor T3 moved the count, and neither was expected to
move it much even if run: T2's ceiling was alternate versions of
the same two spends, T3's was individual signed-message artefacts
routed to S1-mechanism/S3-count only after a separate adoption.
Their non-execution therefore changes nothing about S3's state —
it removes two small possible increments, not a path to threshold.

## 1. Gate state: below threshold, S3 unrun (not null)

Agent-328 §S3 gate, carried verbatim by agent-428:

- Run only if harvested n meets a pre-registered (bias b ≤ 8,
  minimum n) threshold table, stated before seeing signatures.
- Realistic few-bit bias needs on the order of **50–200+
  signatures**; the conditional prior (1–3% biased software)
  was priced at **n ≥ 50**, itself gated on S2's ≤2% yield.
- At n = 2, only a grotesque bias (k confined to roughly
  ≤ 2¹²⁸, half the bits missing) is even in principle
  lattice-recoverable, and searching that space is a
  BSGS-without-interval in disguise — excluded by 328 §0.
  The grotesque-relation corner is already covered and closed
  by S1's affine box (batch 42); S3 does not re-open it.

n = 2 is therefore more than an order of magnitude below the
lowest threshold cell. S3 is recorded **unrun-below-threshold**,
exactly as 328's kill criterion prescribes: not null, not dead,
and not re-proposed without new signatures. Prior stands at
<0.1% at n = 2 (428 rank 5); the S1 affine null is weak evidence
of sane (RFC6979-class) signing and does not raise it. No weight
movement: K 6.4 / P 5.5 / N 88.1 verbatim.

## 2. No bias estimate from two signatures

This seat explicitly declines to estimate nonce bias from the
two on-record signatures, and no future seat should:

- **Two samples cannot identify a distribution.** Any statistic
  computed from n = 2 (r/s magnitudes, bit patterns, low-s
  status, parity, leading zeros) is consistent with both
  unbiased RFC6979 nonces and a wide family of biased
  generators; the likelihood ratio between those hypotheses at
  n = 2 is negligible for any few-bit bias b ≤ 8. A "bias
  estimate" here would be noise dressed as a measurement.
- **Low-s is not bias evidence.** s ≤ n/2 normalisation is
  standard wallet behaviour (BIP146-era), applied after signing;
  it constrains s, not k, and says nothing about the nonce
  generator's entropy.
- **Post-hoc pattern reading is unlicensed.** Selecting a bit
  position or statistic after inspecting the two signatures,
  then pricing a lattice run on it, is the same post-hoc
  widening 428 forbade for S1's (a, b) box. The threshold table
  must be fixed before signatures are seen (328), and at n = 2
  no cell of any honest table is met.
- Consequently there is no intermediate state between "gated"
  and "gate met": S3 does not become partially runnable, and
  no reduced-dimension or toy lattice run at n = 2 is
  pre-registered or offered. Synthetic-control lattice work
  (328 controls: synthetic biased recovery, synthetic RFC6979
  null, shuffled-sighash null) is likewise not owed until the
  gate is met — building it now would spend a seat on a row
  whose feeder (S2) has not run.

## 3. What would change this state

Only a signature-count event, via a pre-registered feeder:

1. **S2 harvest** (428 rank 1) returning spent siblings whose
   signature count, added to n = 2, meets a stated (b ≤ 8, n)
   cell — the only feeder priced to reach n ≥ 50.
2. **T3 adoption and run** adding signed-message signatures —
   increments n by ones; useful for S1-mechanism pairs, but
   cannot plausibly reach threshold alone, and using any found
   signature still needs its own pre-registration (seat 616).
3. **T2 revival** — only with new material plus fresh
   pre-registration (batch-62 caveat: non-signalling is not
   proof no replaced version existed); even then, alternate
   versions of two spends add at most a handful of signatures.
4. **Breakdown/author supply** of signatures (328 §S2 kill
   criterion names this as the residual path if S2 is null).

Until one of these lands and the count is re-stated on record,
S3 stays gated. If a feeder lands, the next S3 seat's job is
only to re-state n against the pre-registered table — the
lattice job itself still needs its own seat, controls, cap
(one (b, n) cell, stated dimension, counts-only, sealed-hit
rule as S1), and CI as judge.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No local
run, no candidate constructed or printed, no author contact, no
shared file edited, no commit. Deliverable: this file only
(`experiments/batch-66/agent-655.md`); coordinator commits.

## Next step

None owed for S3. Coordinator: S3 remains unrun-below-threshold
at n = 2 after T2 (paper-killed) and T3 (unadopted/unrun); it
re-enters only on a signature-count event from S2, an adopted
T3, a revived T2, or breakdown/author supply, re-stated against
the 328 (b ≤ 8, n) threshold table before any lattice seat.
