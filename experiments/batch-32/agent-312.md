# Agent 312 — Negation-tiling pricing integration (289): re-freeze proposal, frozen spec stands until its gates pass

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Proposal/synthesis
only: no local run, no candidate/fragment/scalar constructed or
oracle-checked, no author contact, no shared-file edit, no commit.
This seat authorises no owner-PC run and, by itself, re-freezes
nothing — it is the stated-reasons proposal agent-300's batch-32
entry gate requires; adoption is the coordinator's, recorded at
seat 320. Silence or non-adoption = the frozen spec stands.

Sources: agent-210 (frozen Run A spec, §3 gates, §4 command, §6
reading rules), agent-289 (negation tiling, pricing, optimality
bound), agents 295 §3 / 296 §2 (repricing + amendment deltas),
agent-300 batch-32 entry gate, `agents/ROSTER4.md` seat 312.
State entering: 310 seats ran, hits 0 (batch-31 README, CI
48931955339 GREEN, INTAKE-NOT-LANDED LR = 1); Run A not started;
no compiled solver exists in the repo (agent-296 G7/G8 OPEN).

## Verdict up front

**Propose re-freezing Run A as the tiled variant (Run A-T), effective
only when the §4 conditions below pass in CI; until then the frozen
agent-210 spec stands verbatim as the fallback, at the old price.**
Reasons, in order of weight:

1. **There is no sunk correctness to protect.** The untiled design is
   CI-proven on synthetic fragments (batch 21), but no deliverable
   solver implements agent-210 §4 (agent-296 G8). The solver must be
   built once either way; building it tiled spends the correctness
   budget once, on the cheaper algorithm. Building untiled first and
   patching tiling in later — or never — is the only path that pays
   twice or leaves a proven 1.88× on the table.
2. **The gain is real, bounded, and final.** Giant side
   2^31.514 ≈ 3.07×10^9 → ≈2^30.60 ≈ 1.63×10^9 centres at the same
   baby m = 2^24 (agent-289 §1, blended over p = 2..9; batch-29 CI
   48931520740 GREEN, 4,518 synthetic checks incl. coverage and
   minus/plus/top/bottom/boundary/corner recovery). Agent-289 §2's
   counting bound (total ≳ √(2FM) per placement) shows tiling is
   optimal among cover-by-translates schemes: no further
   split-scalar variant exists to wait for, so this re-freeze is not
   the first of a series.
3. **Scope and null meaning are unchanged.** Same R0 grand union
   F = 169 (headline 66 asserted separately), same placements
   p = 2..9, same union measure ≈2^55.4, same census assertion
   (1586/66/169, truncated 0), same exit codes, same counts-only
   reporting, controls not searched. Tiling changes cost, not what a
   hit or a completed null means (agents 289, 296 §3). The saved
   time buys session margin and retry headroom; it does **not**
   authorise scope expansion (agent-210 §5, unchanged).
4. **The added risk is specific and gateable.** Exactly three new
   failure modes (§3), each with a named synthetic proof already
   rostered in this batch (seats 314/315/317). If any gate fails,
   the proposal lapses automatically and the frozen spec stands —
   no hybrid (some placements tiled, some not) may be improvised,
   because mixed accounting is how a null's scope gets overstated.

The honest counter-argument — frozen Run A was already
single-session scale (agent-210 §5: ≈51 min at 1 M steps/s), so the
saving is not needed — is correct about need and wrong about cost:
the saving is free at build time and expensive to retrofit. It
would win if a proven untiled solver already existed. It does not.

## 1. Pricing integration (what changes, what does not)

| Quantity (F = 169, p = 2..9, M ≈ 2^45.113) | Frozen (210) | Run A-T (289) |
|---|---:|---:|
| Baby entries per placement | m = 2^24 | (U+1)(V+1) ≈ 2^24, exact count printed |
| Baby builds, 8 placements | 2^27 | ≈2^27.3 (boundary rows; still negligible) |
| Giant steps / centres | 2^31.514 ≈ 3.07×10^9 | ≈2^30.60 ≈ 1.63×10^9 (blended estimate, §2) |
| Runtime model (210 §5 rates) | 2.8 h / 51 / 17 / 5 min at 0.3/1/3/10 M/s | ≈1.5 h / 27 / 9 / 3 min, same rates |
| Memory optimum (not adopted) | 2^30.257 at m* = 2^26.26 | 2^29.757 at m* = 2^25.76 |
| Union measure / null scope | ≈2^55.4, p = 2..9 | unchanged |
| RSS cap / session plan | 4096 MiB, half-day window | unchanged |

Two pricing disciplines are part of the proposal, not details:

- **`--baby-log2 24` stays frozen.** The √2 optimum at
  m* = 2^25.76 is not adopted: it reopens the RSS envelope
  (agent-210 §3 benchmark gate) to save time the session plan does
  not need. Changing m remains a declared deviation (agent-210 §3).
- **≈2^30.60 is an estimate, never a planned count.** Exit 0
  requires completed = planned **centre** count from the solver's
  exact integer accounting, printed per placement before the run
  and summed in the run record (agent-296 §2). The old 2^31.514
  figure must not appear in a tiled run record. If the exact total
  exceeds 2^30.75 — i.e. the edge factors ate materially more than
  agent-289 priced — the re-freeze lapses to the frozen spec
  pending a new stated reason; the run does not start on a price
  nobody approved.

## 2. The amendment (deltas only; everything else is agent-210)

- **Baby set:** inclusive grid `{i0·D + j0 : 0 ≤ i0 ≤ U, 0 ≤ j0 ≤ V}`,
  x-only, shared over all 169 fragments at the placement, rebuilt
  per placement. The boundary row/column is load-bearing: a
  half-open baby set silently loses the reflected block's edge and
  voids the null (agent-289 §1). This is the single easiest way to
  build Run A-T wrong, and seat 314's boundary-column plant exists
  to catch exactly it.
- **Giant side:** diagonal centres pairing a south-west block with
  the diagonally adjacent north-east block through one centre
  (minus branch covers SW, plus branch covers NE), plus top-row
  minus-only and bottom-row plus-only streams. Centre ratio
  ½(1 + 1/C), C = W/V block rows, plus O(1/A) edge terms for
  odd/small A = B/U; partial blocks are included whole and
  range-filtered, as in seat 201.
- **Per-placement shape:** V = 4 where W allows (p = 8: W ≈ 116,
  C = 29, ratio 0.517); p = 2..7 ratio ≈ 0.5 with U capped by B
  where B is small (p = 2: B ≈ 2^3.1, U ≈ 8, baby factor 1.125);
  p = 9 is the known exception (W ≈ 2, V = 1, C = 2, ratio 0.75).
  The solver must print its chosen (U, V, A, C, planned centres)
  per placement in the preflight; a shape differing from this
  paragraph is a deviation to be declared, not tuned silently.
  Edge placements p = 2 and p = 9 are where the centre-count
  formula's even-A assumption is weakest — their exact counts are
  asserted against an independent formula in seat 314, not trusted
  from the blended exponent.
- **Classification:** sign no longer decides. Both signs are
  reconstructed (k = a + c ± b), range-checked against the
  rectangle (offset o = iD + j, j < W, i < B; D > W makes the
  representation unique), and full-WIF filtered (fragment at
  placement, checksum, compressed pubkey, derived address) before
  either token prints. Verified + in-rectangle ⇒ `HIT`; verified +
  out-of-rectangle ⇒ `RELATION_HIT`. Nothing is discarded either
  way; the sealed-hit protocol (agent-210 §3/§6) is otherwise
  verbatim. The harness `RELATION_HIT` fix (seat 202) stands; the
  solver-side wording "minus ⇒ relation" must not survive into
  Run A-T code or docs.
- **Checkpoint/resume:** unit changes from giant steps to centres;
  checkpoint stores centre indices/counts only, atomic writes;
  completed + resumed must sum exactly to planned centres, else
  incomplete (exit 4 / no verdict), never null (agent-210 §4 rule,
  new unit; seat 317 re-verifies).
- **Command spec:** agent-210 §4 verbatim — same flags, same
  `--expect-*` counts, same `--threads 6` honoured-or-rejected-
  loudly, same exit codes 0/2/3/4, same run-record fields with
  "giant steps" read as "centres". No new flag is needed; if the
  delivered solver adds one (e.g. `--tiling negation`), its absence
  must default to the re-frozen behaviour or fail loudly (exit 3),
  never silently run untiled under a tiled run record, or vice versa.

## 3. New failure modes the re-freeze must discharge

1. **Coverage holes at block edges** (half-open baby, odd A/C,
   top/bottom streams, p = 2 / p = 9 shapes). A hole voids the null
   silently — the worst outcome in this programme, worse than not
   running. Discharged by seat 314: planted recovery in
   minus-branch, plus-branch, top-row, bottom-row,
   boundary-column, and corner positions at p = 2, 5, 8, 9 through
   the whole pipeline (seat-206 shape), counts only, in CI.
   Agent-289 leg A/B toy-scale coverage (64×36, 10 centres) is
   necessary evidence, not sufficient.
2. **Misclassification by sign** (in-rectangle minus-branch hit
   reported as relation, or out-of-rectangle relation discarded).
   Discharged by seat 314/315 self-test vectors: in-rectangle
   minus plant ⇒ `HIT`; out-of-rectangle verified plant ⇒
   `RELATION_HIT`; wrong-fragment union ⇒ null with
   completed = planned centres (seat 315, seat-208 shape).
3. **Accounting drift** (planned centres from the blended exponent
   instead of exact integers; checkpoint unit mismatch on resume).
   Discharged by §1's exact-count rule, the 2^30.75 lapse bound,
   and seat 317's checkpoint/resume + sealed-hit re-verification.

Checksum/tail gate integration (seat 313, agents 282/205) is a
sibling condition for the run, not for this amendment: tiling
neither needs nor changes it, and neither seat's gate may be
waived because the other passed.

## 4. Conditions for the re-freeze to take effect

All of: (a) coordinator adoption recorded at seat 320 with this
proposal cited; (b) seats 314 and 315 green in CI at the re-frozen
spec (planted recovery + negative control, counts only); (c) seat
317 checkpoint/sealed-hit re-verification green; (d) exact planned
centre total ≤ 2^30.75 printed from solver accounting, per
placement; (e) agent-210 §3 owner-PC gates still evidenced on the
day (census assertion, self-test, benchmark + RSS, owner approval)
— re-freezing the algorithm waives none of them. Until (a)–(d)
hold, programme documents must describe Run A as **frozen
(agent-210), tiling proposed (312), run NO-GO / not started**; after
they hold, as **Run A-T re-frozen, run NO-GO pending owner-PC gates
and owner approval**. At no point does this proposal make the run
GO, expand R0 into R1/R1b/R2 (seats 318/319 price those separately,
counts never merged), or move any K/P/N weight — a cheaper test is
not evidence.

Fallback, stated once: if any condition fails, or the owner prefers
zero re-proof, running the frozen untiled spec exactly as
agent-210 wrote it remains legitimate and its null is exactly as
strong. What is not legitimate is a tiled run on untiled evidence:
correctness evidence, not speed, is the currency (agent-296 §3).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. All counts quoted are
CI-recorded synthetic/census counts from prior batch READMEs and
seats 210/289/295/296; nothing was run in this seat.

## Next step

Seat 320: adopt or decline this proposal on the record (decline =
frozen spec stands, no further tiling seat without a new reason).
Seats 314/315/317: prove against §2–§3 exactly as written —
boundary column, minus-branch classification, exact centre
accounting — since those proofs are what the re-freeze is
conditional on. Coordinator: until adoption + gates, keep Run A
described as frozen-and-unrun; the owner session pack (seat 318)
must name which spec it prices, and price only that one.
