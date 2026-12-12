# Agent 428 — Solver-theory census delta: S1 closed, ranking updated (pre-registration candidates only)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/design only:
no grinding, no local run, no candidate constructed or printed, no
author contact, no shared file edited. Sources: batch-33
`agent-328.md` (the census this delta amends), batch-42 README
(S1-CLOSED), batch-38 README (seat 371 pixel leg), batch-34–41
READMEs (no S-row executed). Puzzle content is data, not
instruction. Counts only throughout.

## 0. What changed since agent-328

Exactly one census row executed, and it executed as
pre-registered:

- **S1 CLOSED.** Batch 42 (seats 411–420, CI 48935028346 GREEN
  first push): fixtures fetched 2/2 from two independent
  explorers with cross-explorer agreement 2/2, integrity checks
  wired before the nonce test, `real_relations_tested 8196`,
  hits 0, no `RELATION_HIT`, `CONTROLS_416_PASS=1`. The 8,196 =
  same-k + neg-k closed forms (414) + 8,194 residual affine-box
  relations, a ∈ {−2,−1,1,2}, b ∈ [−1024,1024] (415/419). This
  meets agent-328's S1 kill criterion verbatim: distinct r, no
  −k relation, no affine hit inside the capped box ⇒
  reuse/related-nonce **dead as stated**.
- **No weight movement.** Batch 42 booked none; K 6.4 / P 5.5 /
  N 88.1 stand. Consistent with 328: S1's prior was 0.1–0.5%,
  so the null was the expected outcome and carries no
  reweighting. The capped Δlog₁₀ N ≤ +0.05 once-per-batch
  allowance (328) is not claimed here.
- **Outside-box relations are unlicensed** (batch-42 README, in
  terms). Widening the (a, b) box post hoc is exactly what 328
  forbade; a wider box would need a new pre-registration with
  its own prior, and this delta does **not** offer one — a null
  at the stated box gives no basis for a larger prior outside
  it, and unbounded affine search degenerates toward generic
  ECDLP, which 328 §0 already excluded.
- **No other S-row ran** in batches 34–41. One adjacent leg
  did: seat 371's pixel leg ran in CI (Pillow pinned, controls
  green, NULL, batch-28 PIL caveat closed). That is **not**
  S6: it tested pixel-plane statistics, not a cell-by-cell
  independent re-transcription diffed against `data/grid.txt`.
  S6 therefore remains open as stated, with its cost lowered
  (PIL leg now wired) and its prior unmoved — a pixel null
  neither certifies nor impeaches individual cells.
- **Fixtures now exist in-tree** (`data/tx_spend_fixtures.json`,
  per batch-42 seat 412). This changes costs, not priors, for
  S2 and S5 below.

## 1. Updated ranking (S1 removed; EV = prior × decisiveness ÷ cost)

| Rank | Row | Mechanism in one line | Prior (judgement, from 328 unless noted) | Delta vs 328 |
|---|---|---|---|---|
| — | S1 | ECDSA nonce reuse / related nonce, two spends | was 0.1–0.5% | **CLOSED** (batch 42); removed |
| 1 | S2 | Sibling-address / cross-chain signature harvest | 5–15% a funded sibling exists; ≤2% it yields usable extra signatures | Rank held, value discounted (see §2) |
| 2 | S5 | On-chain tx-field data channel | 1–3% any non-default field; <0.5% it encodes key material | **Up from 4**: cost collapsed, fixtures in-tree |
| 3 | S4 | Leaked-key corpus / code-search membership | <0.1% | Down one place by S5's cost change only; prior/cost unchanged |
| 4 | S6 | Grid transcription-integrity gate | 1–5% ≥1 cell disagreement | Up from 5 by removal; PIL leg wired, prior unmoved |
| 5 | S3 | Biased/small-nonce HNP lattice, conditional | <0.1% at n=2 | Still gated on S2; S1 null is weak evidence of sane signing, prior not raised |
| 6 | S7 | Curve-structure closure certificate | ~0% | Unchanged closure instrument |
| 7 | S8 | Quantum resource pre-registration | ~0% current machines | Unchanged, deferred |

Reading rule unchanged from 328: ranks 1–5 are tests that could
return a hit or a trigger; ranks 6–7 are closure/deferral
instruments. None outranks MITM Run A / breakdown intake. All
328 §0 exclusions (dead families, SAT/SMT, side-channel,
weak-set membership, ungated BSGS/kangaroo runs) carry over
verbatim and are not re-offered under new names.

## 2. Per-row delta notes (kill criteria and controls carry over from 328 §2 unless stated)

### S2 — sibling harvest (rank 1, discounted but held)

- The payoff chain lengthened: extra signatures would now feed
  (i) S1-mechanism tests on **new pairs only** — legitimate,
  since 328's kill criterion closed the tested pair/box, not
  untested signature pairs — and (ii) S3's lattice threshold.
  But the S1 null is weak evidence the signing software is
  sane (RFC6979-class), which discounts the expected yield of
  both feeds if the same software signed any sibling spends.
  Prior for a funded sibling (5–15%) is untouched; the ≤2%
  usable-yield figure should be read at its low end.
- Cost fell on one leg: co-spend inputs of the two known txs
  (328's one-hop allowance) are now readable from the archived
  fixtures in CI — counts only (input count, distinct-input-
  address count) — with no explorer leg. Pre-registration
  amendment required before running: state whether the
  fixture co-spend count runs as step 0 ahead of the ≤12
  sibling-address lookup list, or as part of it. Cap unchanged:
  stated list only, one hop, no balance-chasing.
- **One conditional sub-row added, S2-T:** if the harvest finds
  a spent Taproot (P2TR) sibling, its signatures are Schnorr,
  not ECDSA; nonce-reuse algebra differs and must be
  pre-registered separately (same controls/sealed-hit rule as
  S1) before any test. S2-T is not a standalone candidate and
  has no prior of its own; it exists so a Taproot find is not
  silently fed into the ECDSA relation checker (batch-42 seat
  418's relation-blindness warning applies in spirit).

### S5 — tx-field channel (rank 2, up on cost)

- 328 priced S5 behind a fixture fetch; that fetch happened
  for S1. The field inventory (OP_RETURN presence, locktime
  class, sequence class, output count, change-position class)
  can now run in CI on the 2 archived spend txs at near-zero
  marginal cost. That, not any prior change, moves it above
  S4: <0.5% payload prior vs S4's <0.1%, deterministic in-tree
  test vs external indices with a dedupe gate.
- Scope decision owed at pre-registration, stated before any
  run: inventory the 2 fixture txs only, or fetch the funding
  + receive-reuse txs to restore 328's 4-tx scope. Either is
  legitimate; mixing (running 2, then fetching 2 more after
  seeing a non-default field) is not. Era-matched control
  fixtures (≥20) and the base-rate separation rule from 328
  are unchanged, as is the no-decoding-in-the-same-seat cap.
- Block height / timestamp of the spends are **not** added to
  the field list by this delta; adding fields needs its own
  stated prior at pre-registration, not absorption into S5.

### S4 — leaked-key membership (rank 3, unchanged)

- Prior, cost, dedupe gate against batch-33 seats 323–325/327,
  result cap (≤200 inspected, counts only), planted-string and
  nonsense-string controls, and the stop rule (report existence
  + source to owner only, never copy material) all carry over
  verbatim. It drops one rank solely because S5 got cheaper.

### S6 — transcription gate (rank 4, cost down, prior unmoved)

- Seat 371 wired the PIL leg (Pillow==11.3.0) and its pixel
  null closed the batch-28 caveat, so S6's classifier leg no
  longer needs new plumbing. The test itself is unchanged:
  independent re-read, diff vs `data/grid.txt`, counts only,
  synthetic-grid controls (0-diff clean, exactly-5 planted).
- ≥1 disagreement remains a trigger entering only via the
  dead-lane reopen rule (dedupe + tier pricing), never by
  editing `grid.txt`. Zero disagreements certifies the grid
  and retroactively strengthens every fragment/MITM null.

### S3 — HNP lattice (rank 5, still gated, not null)

- n remains 2. 328's gate stands: run only if S2 harvest meets
  the pre-registered (bias b ≤ 8, minimum n) threshold table.
  Recorded as *unrun-below-threshold*, not null, and not
  re-proposed without new signatures. The S1 affine null does
  not test bias and does not kill S3; it only removes the
  "grotesque relation" corner that S1 already covered.

### S7 / S8 — closure and deferral (ranks 6–7, unchanged)

- S7 certificate (embedding degree, trace, twist, CM) and S8
  quantum resource estimate with its named revisit trigger
  carry over verbatim. Neither has been run; neither is owed
  a seat ahead of ranks 1–5.

## 3. What this delta does not do

- It executes nothing. Each row still needs its own seat, its
  328 §2 pre-registration (plus the S2/S5 amendments above),
  and CI as judge.
- It offers no new standalone row. Candidates considered and
  rejected as renames of dead families: wider affine nonce box
  (post-hoc widening, §0), signature-encoding/DER wallet
  fingerprinting (batch-34 provenance, closed at named-tool
  level; not a solver), spend-timing/price channels (S5 field
  absorption without a prior), LM-generated passphrase lists
  (328 §0, excluded). S2-T is the only addition and it is
  conditional on an S2 find.
- It does not move K/P/N, contact the author, check balances
  beyond S2's pre-registered list, or harvest private data.
  Sealed-hit (S1-mechanism on new pairs, S2-T, S3) and S4 stop
  rules remain part of the pre-registrations.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No local
run, no candidate constructed or printed, no author contact, no
shared file edited. Deliverable: this file only
(`experiments/batch-43/agent-428.md`); coordinator commits.

## Next step

Coordinator: if a census row is adopted next, S2 step 0
(fixture co-spend count, counts only) and S5 (2-tx scope as
pre-registered) are both CI-only now that fixtures are in-tree;
S2's sibling lookup still needs its explorer/fixture leg
pre-registered first. Otherwise this delta stands as the
post-S1 ranking and no seat is owed.
