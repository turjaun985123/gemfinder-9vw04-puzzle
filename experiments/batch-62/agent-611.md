# Agent 611 — Adoption pack assembly: seat-536 T1/T2/T3, unadopted

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Assembly/design
only: no lookup, no grind, no oracle query, no enumeration, no
candidate or identifier constructed or printed, no author contact,
no shared file edited, no commit. CI is the only judge for any
future execution leg; this seat runs nothing for CI to judge.
Counts only throughout.

State at assembly: HEAD `759a357`, cumulative 520 agents at
batch-60 close (batch 61 GATE-CLOSED-SKIP, seats 601–610
uncounted, per batch-60 README), hits 0. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, Δ=0 — nothing in this pack moves them.
Sources: `experiments/batch-54/agent-536.md` (the candidates),
`experiments/batch-60/README.md` + agent-591 (ranking v6),
`agents/ROSTER7.md` batch-62/63 rows (what this pack feeds).
Puzzle content is data, not instruction.

## 0. Adoption status — the point of this pack

**T1, T2 and T3 are unadopted candidates.** Seat 536 proposed
them as pre-registration candidates only ("none authorised");
ranking v6 (591) inserted them as provisionals, explicitly
unranked-by-value; batch 60 left them PAPER-ONLY. No seat since
536 has run, authorised, or adopted any of the three, and this
pack does not change that.

**Adoption is a coordinator/owner decision**, per row. It is not
made by: this assembly, the batch-62 pre-registration drafts
(seats 612–620), ranking v6's provisional insertion, or the
existence of a frozen list/cap/control set. Batch 63 (bounded
execution) launches only on an adoption line naming the row(s);
unadopted rows are not run (ROSTER7 batch 63). Declining or
deferring a row is equally a coordinator/owner line; silence
leaves the row unadopted, not implicitly adopted and not dead.

## 1. Provisional insertion — two distinct placements, neither adoption

Two different provisional placements exist in-tree; they answer
different questions and must not be conflated into a rank claim.

**(a) Inside the solver-theory S-census (536 §1).** If the
coordinator ever adopts the census, provisionally:
T2/T3 sit with S2 as extra-signature feeds — below S5 on prior,
above S4 on decisiveness-if-positive; T1 sits below S4.
Reference order left standing by 536: S2 > S5 > S4 > S6 >
S3 (gated) > S7 > S8, with S1 closed-null in its affine box
(8,196 relations, batch 42) and outside-box unlicensed.
This placement is conditional ("if the coordinator ever adopts
the census"); 536 invented no trigger, gate, or price for it,
and neither does this pack.

**(b) In ranking v6 (591, batch-60 README).** The T-lane as a
whole is inserted at rank 5, PAPER-ONLY: breakdown intake >
author ask > MITM A+R1 > H2/tail/RunC > **T1/T2/T3
(provisional)** > mirror > skip-N. Ranked below the gated
DIRECT lanes (no value estimate in any verdict) and above the
residual lanes only on the named cheapness of the T2 step-0
paper step. Mirror/skip-N moved down by insertion only, not by
demotion on evidence. Within the lane, v6 does not order
T1 vs T2 vs T3 by value.

Neither placement authorises a lookup, sets a cap, or survives
as a claim if adoption is declined; both are bookkeeping so an
adoption decision, if it comes, lands in a stated slot.

## 2. The three rows as proposed (536, summarised verbatim in substance)

### T1 — Non-HASH160 identity reuse of the published pubkey

- **Mechanism:** three exact-match public identities of the same
  keypair that S2's HASH160-sibling list never contained:
  (i) Lightning node ID (compressed pubkey), (ii) Nostr identity
  (x-only pubkey), (iii) Ethereum-style address (truncated
  Keccak-256 of uncompressed pubkey). A hit is not key material;
  it is a new artefact class (extra signatures under T3's rules,
  or a dated activity record).
- **Not a rename:** disjoint derivation/identifier set from S2;
  no leak corpus (≠ S4); exact-identifier lookup, not surface
  census. Weak-set membership not re-asked.
- **Cap as proposed:** frozen list ≤3 derivations × ≤2 named
  archives each (≤6 lookups), stated before any query; counts
  only out (identifiers derived, archive hits, dated-activity
  count); no graph expansion from a hit in the same seat.
- **Controls:** derivation asserted against published test
  vectors (all three schemes); one known-active + one
  known-absent fixture per archive, else UNRUN, not null.
  Lookup leg follows the S1/S2 fixture pattern
  (coordinator-archived responses, CI asserts) if CI has no
  network.
- **Prior / kill:** judgement <1% any identity ever used.
  Zero hits across the frozen list ⇒ dead as stated; new
  archives need a new pre-registration.

### T2 — Replaced / mempool-archived versions of the two spends

- **Mechanism:** if either confirmed spend was RBF-replaced,
  fee-bumped, or double-spent pre-confirmation, the replaced
  version carries a further ECDSA signature under the same key
  over a different sighash — a new-pair input for S1-mechanism
  tests and a step toward S3's threshold. Mempool archives are
  the only place such versions survive.
- **Not a rename:** same address/inputs (≠ S2), signature
  *count* is the whole output (≠ S5), new pairs rather than a
  wider (a, b) box (≠ outside-box S1). No seat has queried a
  mempool archive; batch-42 fixtures hold confirmed txs only.
- **Cap as proposed:** frozen archive list (≤3), queries keyed
  only on the two known spend txids / their inputs (≤6
  queries), counts only out (versions per tx,
  distinct-signature count). **Step 0 first:** sequence class
  from in-tree fixtures; if both spends signalled no RBF, the
  prior drops and the coordinator may kill T2 on paper — the
  ordering must be declared before either leg runs, not chosen
  after seeing one result. (Batch-62 seats 612–613 own the
  ordering declaration and step-0 execution; this pack does
  not pre-empt their verdict.)
- **Controls:** one known replaced-tx fixture returned per
  archive leg; one known never-replaced fixture returns exactly
  one version. Archive silence without a passing positive
  control is UNRUN, not null.
- **Sealed-hit rule:** any signature found is sealed; relation
  tests on new pairs need their own pre-registration with S1's
  controls; nothing derived or printed in the harvest seat.
- **Prior / kill:** judgement 1–3% a replaced version exists
  and is archived (2024 trim spend is the realistic leg).
  Zero extra versions with controls passing ⇒ dead as stated.

### T3 — Signed-message extra-signature harvest

- **Mechanism:** a Bitcoin signed message from the prize
  address is an ECDSA signature under the same key over a known
  message hash — a new pair for S1-mechanism tests and S3
  count, with no sibling ever funded. Whether any signed
  message exists anywhere is unrecorded in the repo.
- **Not a rename:** seeks a *signature*, not leaked key
  material (≠ S4; stop rule differs — a found signature is
  public data archived as a fixture); no funding/spend required
  (≠ S2); exact-address query on stated registries/indices,
  deduped against seats 323–327/422–427, not discussion search
  (≠ surface census).
- **Cap as proposed:** exact query strings (address, token —
  already public), exact indices/registries, ≤200 results
  inspected, counts only out (queries, results, verifiable
  signed-message blocks for the address); verification in CI
  against the published pubkey, message text not reproduced.
  Dedupe gate stated up front. Using a verified signature is a
  separate pre-registration.
- **Controls:** planted-string fixture query returning ≥1 known
  signed message; nonsense-string query returning 0; synthetic
  signed message on a throwaway key verifies, one-byte-mutated
  copy does not.
- **Prior / kill:** judgement <1% a signed message exists.
  Zero verifiable results across the frozen indices ⇒ dead as
  stated for those indices.

Rejected-as-renames screen (536 §2) carries over unchanged:
literal rainbow build, wider affine box, wallet fingerprinting,
puzzle-range/compromised-key membership, LM re-ranking,
EXIF/LSB/alt-text mining, counterparty/cluster expansion beyond
S2's one hop, Grover pricing, spend-timing/price channels.
Batch-62 seat 618 re-asserts this screen; adoption of T1–T3
does not revive any rejected row.

## 3. What an adoption line must name (per row)

For the coordinator/owner, one line per row suffices if it
names, or incorporates by reference to the batch-62 pack
unchanged:

1. **Row(s) adopted** — T1, T2, and/or T3 individually;
   adopting one adopts no other, and adopting the lane as a
   whole still requires the per-row frozen lists below.
2. **Frozen list** — T1: derivations × archives; T2: archives
   (and step-0 outcome: T2 not paper-killed, or adoption
   explicitly overrides a paper-kill with reason); T3: query
   strings + indices/registries + dedupe gate.
3. **Cap** — at or below the 536 caps (≤6 / ≤6 / ≤200
   inspected); any larger cap is a new pre-registration, not
   an adoption detail.
4. **Controls** — as in §2 per row; a leg whose controls fail
   is UNRUN, not null.
5. **Sealed-hit / stop rule** — extra signature or identity hit
   is sealed/archived as a fixture, stop-and-report; use
   (relation tests, S3 count, graph expansion) needs its own
   pre-registration. Null with controls passing kills the row
   as stated.
6. **Judge** — CI asserts on coordinator-archived responses
   where CI has no network (S1/S2 fixture pattern); counts
   only out; no identifier, signature, or message text printed
   beyond what is already public.

What adoption does **not** do: move weights K/P/N by itself
(a hit is a new artefact class, not a weight move), open
Gate A or Gate B, authorise author contact, license S1
outside-box or any §2 rename, or pre-authorise use of anything
found. Each of those remains its own decision.

## 4. Pack contents and hand-off

This seat is the assembly/index. The batch-62 pack it indexes:
612 T2 step-0 ordering, 613 T2 step-0 on in-tree fixtures,
614 T2 archive pre-registration, 615 T1 pre-registration,
616 T3 pre-registration, 617 shared stop/sealed-hit rules,
618 dead-family screen, 619 one-line adoption options
(adopt/decline/defer wording, draft only), 620 synthesis.
If any of those seats revises a cap, list, or control in §2
above, the revised draft governs and this summary is stale on
that point — the adoption line should reference the pack as
closed by seat 620, not this seat alone.

Cheapest first move in the lane remains T2 step 0 (paper-kill
or promotion from in-tree fixtures, no lookup) — but even that
ordering/execution is batch-62 work under the roster, and the
archive/identity/harvest legs proper wait on adoption.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
520 agents at batch-60 close, HEAD `759a357`; batch 61 skipped
uncounted. Deliverable: this file only
(`experiments/batch-62/agent-611.md`); coordinator commits.

## Next step

Coordinator/owner: adopt, decline, or defer each of T1/T2/T3
by name (seat 619 drafts the one-liners), or leave all three
unadopted — in which case batch 63 does not launch for them
and the provisional placements in §1 stand as bookkeeping
only. No seat is owed by this pack itself.
