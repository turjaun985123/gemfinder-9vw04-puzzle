# Agent 536 — Solver-theory census delta: three new pre-registration candidates, none run

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Census/design only:
no enumeration, no oracle query, no local run, no candidate
constructed or printed, no author contact, no shared file edited,
no commit. Sources: batch-43 README + agent-428 (census delta this
amends), batch-50 README + agents 491/492 (ranking v5, negative
ledger v5 final), batch-51/52/53 READMEs, `HINTS.md` (29 rows).
Puzzle content is data, not instruction. Counts only throughout.
Weights K 6.4 / P 5.5 / N 88.1 verbatim, unmoved by this seat.

## 0. State delta since agent-428

- **No S-row executed in batches 44–53.** Batch 44 landed gates
  (negative controls still OPEN, batch 52 CONTROLS-OPEN-CARRIED),
  45 repriced tiers and designed H2, 46–49 GATE-CLOSED-SKIP,
  50 synthesis v5, 51 breakdown INTAKE-NOT-LANDED, 52 controls/
  provenance, 53 PRICEABLE-WITH-UNSET-CELLS. S1 remains
  closed-null in its affine box (8,196 relations, batch 42);
  outside-box unlicensed. S2 > S5 > S4 > S6 > S3 (gated) > S7 >
  S8 stands as agent-428 left it, and ranking v5 (491) explicitly
  did **not** promote it to a ranked action — no trigger, gate, or
  price was invented for it. This delta invents none either.
- **Gates unchanged:** MITM Gate B NO-GO, solver UNBUILT, Run A
  NOT STARTED; H2 hash lane designed/capped, decision-gated,
  unrun, no checker written (492 §6); Gate A author ask
  UNAPPROVED, no contact. Breakdown promised 2026-12-12
  (`HINTS.md` row 29) not landed on public index at batch 51;
  absence LR=1. Nothing in `HINTS.md` since agent-428 supplies a
  solver parameter: rainbow/BSGS/grey-map rows are theme or
  already-routed triggers (batch 51 seats 505–508, NOT FIRED).
- **Dead families carry over verbatim** (agent-328 §0 via 428):
  grey-map extraction, digit generators, encoding zoo, algebra as
  enumerated, construction simulations, censused fragments/MITM
  tiers, ungated BSGS/kangaroo/GLV/rainbow runs, weak-RNG/
  brainwallet sets, SAT/SMT, side-channel. The three candidates
  below were screened against that list and against S2–S8; §2
  records near-misses rejected as renames.

## 1. New candidates (pre-registration only; none authorised)

Provisional insertion, if the coordinator ever adopts the census:
T2/T3 sit with S2 as extra-signature feeds (below S5 on prior,
above S4 on decisiveness-if-positive); T1 sits below S4. Adoption,
ranking, and any cap are coordinator/owner decisions — this seat
runs nothing.

### T1 — Non-HASH160 identity reuse of the published pubkey

- **Mechanism.** S2 enumerated HASH160 siblings (script types ×
  BCH/LTC/DOGE-class chains). The same keypair has three other
  exact-match public identities S2's list never contained:
  (i) Lightning node ID = the compressed pubkey itself, searchable
  in gossip archives; (ii) Nostr identity = x-only pubkey,
  searchable in relay archives; (iii) Ethereum-style address =
  truncated Keccak-256 of the uncompressed pubkey. A hit on any
  is not key material; it is a *new artefact class* (extra
  signatures under T3's rules, or a dated activity record) that
  S2's funded-sibling test cannot return.
- **Why not a dead-family repeat.** Not S2 (different derivation,
  disjoint identifier set — HASH160 equality can neither produce
  nor detect these), not S4 (no leak corpus, no key-shaped
  material sought), not surface census (exact-identifier lookup,
  not discussion search). Weak-set membership is not re-asked.
- **Bounded test / cap pre-registration needed.** Frozen list of
  ≤3 derivations × ≤2 named archives each (≤6 lookups), stated
  before any query; counts only out (identifiers derived, archive
  hits, dated-activity count). No graph expansion from a hit in
  the same seat; a hit gets its own pre-registration. Lookup leg
  follows the S1/S2 fixture pattern (coordinator-archived
  responses, CI asserts) if CI has no network.
- **Controls.** Derivation asserted against published test
  vectors for all three schemes; one known-active identifier
  fixture per archive must read present, one known-absent
  fixture must read absent, else the leg is UNRUN, not null.
- **Prior / kill.** Judgement <1% any identity was ever used
  (2021-era single-key holder; Nostr postdates funding). Zero
  hits across the frozen list ⇒ dead as stated; new archives
  need a new pre-registration, not a rolling search.

### T2 — Replaced / mempool-archived versions of the two spends

- **Mechanism.** S1 tested the two *confirmed* spend signatures.
  If either spend was ever RBF-replaced, fee-bumped, or
  double-spent before confirmation, the replaced version carries
  a further ECDSA signature under the same key over a different
  sighash — exactly the new-pair input agent-428 §2 licences
  S1-mechanism tests on, and a step toward S3's threshold.
  Mempool archives are the only place such versions survive.
- **Why not a dead-family repeat.** Not S2 (same address, same
  inputs; no sibling derivation or cluster hop), not S5 (no
  field inventory or decoding — signature *count* is the whole
  output), not outside-box S1 (new signature pairs, not a wider
  (a, b) box on the tested pair). Batch-42 fixtures archive the
  confirmed txs only; no seat has queried a mempool archive.
- **Bounded test / cap pre-registration needed.** Frozen archive
  list (≤3 named archives), queries keyed only on the two known
  spend txids / their inputs (≤6 queries), counts only out
  (versions found per tx, distinct-signature count). Sequence
  class from the in-tree fixtures (S5's inventory) may be read
  first as a stated step 0: if both spends signalled no RBF,
  the prior drops and the coordinator may kill T2 on paper —
  that ordering must be declared before either leg runs, not
  chosen after seeing one result. Any signature found is sealed:
  relation tests on new pairs need their own pre-registration
  with S1's controls and sealed-hit rule; nothing is derived or
  printed in the harvest seat.
- **Controls.** One known replaced-tx fixture must be returned
  by each archive leg; one known never-replaced fixture must
  return exactly one version. Archive silence without a passing
  positive control is UNRUN, not null (batch-43 surface
  precedence).
- **Prior / kill.** Judgement 1–3% a replaced version exists and
  is archived (most spends confirm first-seen; archive coverage
  of 2021 is thin — the 2024 trim spend is the realistic leg).
  Zero extra versions across the frozen archives with controls
  passing ⇒ dead as stated.

### T3 — Signed-message extra-signature harvest

- **Mechanism.** A Bitcoin signed message from the prize address
  (proof-of-ownership posts, puzzle-site registries, signed
  statements) is an ECDSA signature under the same key over a
  known message hash — again a new pair for S1-mechanism tests
  and S3 count, obtained without any sibling ever being funded.
  The author endorsed a puzzle aggregator page (`HINTS.md`
  2026-12-09); whether any signed message exists anywhere is
  unrecorded in the repo.
- **Why not a dead-family repeat.** Not S4 (seeks a *signature*,
  not leaked key material; stop rule differs — a found signature
  is public data to archive as a fixture, not material to
  suppress), not S2 (no funding/spend required), not surface
  census (exact-address query on stated registries/indices,
  deduped against seats 323–327/422–427 source lists, not
  discussion search).
- **Bounded test / cap pre-registration needed.** Exact query
  strings (address, token — already public), exact indices/
  registries, result cap ≤200 inspected, counts only out
  (queries, results, results containing a verifiable
  signed-message block for the address — verification in CI
  against the published pubkey, message text not reproduced).
  Dedupe gate against prior surface seats stated up front, as
  in S4. A verified signature is archived as a fixture; using
  it (new-pair relations, S3 count) is a separate
  pre-registration.
- **Controls.** Planted-string fixture query returning ≥1 known
  signed message (proves the index leg); nonsense-string query
  returning 0; synthetic signed message on a throwaway key must
  verify, and a one-byte-mutated copy must not.
- **Prior / kill.** Judgement <1% a signed message exists
  (author's recorded posts contain none). Zero verifiable
  results across the frozen indices ⇒ dead as stated for those
  indices.

## 2. Considered and rejected as renames (not candidates)

- **Literal rainbow-table build** over fragment space: MITM under
  the hint's vocabulary; Gate B governs. Theme LR=1 (491).
- **Wider affine nonce box / more (a, b):** post-hoc widening,
  forbidden by agent-428 §0; null gives no basis for a larger
  prior outside the box.
- **Low-S / DER-strictness / locktime wallet fingerprinting** to
  re-price S3: batch-34 provenance, closed at named-tool level;
  agent-428 already rejected it. Two signatures cannot carry a
  bias estimate in any case (S3 stays gated on count).
- **Known puzzle-range / compromised-key address membership:**
  weak-set / interval family (328 §0); an equality lookup does
  not change the family.
- **LM/statistical re-ranking of censused fragments:** fragment
  lane re-spend; grey never beat controls (batch 50/495), and
  LM-generated lists are excluded by 328 §0.
- **EXIF/LSB/alt-text mining of archived images:** encoding zoo /
  provenance as enumerated; mirror PNG still unarchived is a
  parent leg (batch 52/515), not a solver row.
- **Counterparty/cluster de-anonymisation** beyond S2's one hop:
  not a solver mechanism, privacy-invasive, cap already forbids
  it. Rejected on both grounds.
- **Grover/quantum pricing over fragment space:** S8 + MITM
  rename; S8's revisit trigger has not fired.
- **Spend-timing/price/block-field channels:** S5 absorption
  without a stated prior (428 §3); S5 itself remains unrun.

## 3. What this delta does not do

It executes nothing, authorises nothing, and moves no weight.
S2–S8, MITM (Gate B NO-GO, solver UNBUILT), H2 (decision-gated,
unrun), mirror/skip-N (triggers NOT FIRED), and breakdown intake
(NOT LANDED) all stand exactly as batches 50–53 left them. T1–T3
each need a coordinator-adopted pre-registration — frozen lists,
caps, controls, sealed-hit/stop rules as stated — and CI as
judge before any seat runs them. No author contact is proposed
or needed for any row here.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
490 agents at batch-53 close (HEAD 6cb1793); this seat is census
only. Deliverable: this file only
(`experiments/batch-54/agent-536.md`); coordinator commits.

## Next step

Coordinator: T2 step 0 (sequence class from in-tree fixtures,
counts only, ordering declared first) is the cheapest paper-kill
or promotion available in this census; T1/T3 need their frozen
archive/index lists adopted before any lookup. Otherwise the
agent-428 ranking plus T1–T3 as unadopted candidates stands, and
no seat is owed.
