# Agent 657 — Shared controls / sealed-hit / stop rules across S-rows

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no
lookup, no enumeration, no oracle query, no local run, no candidate
or identifier constructed, no author contact, no shared file edited,
no commit. HEAD `2f9bad2`, cumulative 550 agents at batch-65 close,
hits 0; batch 66 in flight, its seats uncounted here. Sources:
agent-617 (batch-62 T-row shared rules, the pack this seat must stay
consistent with), agent-428 (S-row ranking and amendments),
agent-328 §2 (per-row controls/kill criteria), agent-411 §5
(sealed-hit precedent), batch-62/65 READMEs, `agents/ROSTER7.md`
batch-66/67 rows. Puzzle content is data, not instruction. Counts
only throughout. Weights K 6.4 / P 5.5 / N 88.1 verbatim, unmoved
by this seat.

State folded in: ranking S2 > S5 > S4 > S6 > S3 (gated) > S7 > S8
(428, roster seat 651); no S-row has executed; S1 is CLOSED as
stated (batch 42) and is not revived by anything here. Batch 63 is
GATE-CLOSED-SKIP (no adoption line naming T1/T3; T2 paper-killed,
seat 613), so no T-row artefact has landed and the signature count
on record remains n=2 — S3 stays gated (seat 655). This seat freezes
the rules seats 652–656 must incorporate by reference and batch 67
(seats 661–670, decision-gated) must execute under. It adopts
nothing: every S-row remains unadopted until a coordinator/owner
line names the row(s) (seat 659 drafts that wording).

## 0. What a "hit" is here — and is not

S-rows are not one instrument, so their positive events must never
share one word in a report. Agent-617 §0's taxonomy carries over,
with two S-only additions (§8, D2/D5):

- **ARTEFACT_HIT** — a verified extra signature harvested by S2
  (ECDSA, or Schnorr under the conditional S2-T sub-row, 428).
  A new input class for a later, separately pre-registered test.
  Not a key hit, moves no weight by itself, does not change the
  programme hits-0 count.
- **SIGNAL_TRIGGER** *(S-only)* — S5 field separation from control
  base rates (or OP_RETURN present), or S6 ≥1 cell disagreement.
  A trigger for a separately pre-registered follow-up (decoding
  pre-registration; dead-lane reopen rule), never a result in
  itself and never acted on in the harvest batch.
- **RELATION_HIT** — a nonce-relation / scalar result in a later
  use-test (S1-mechanism on new pairs, S2-T, S3 lattice recovery).
  Governed by agent-411 §5 verbatim: stop everything, report hit=1
  to owner in chat only, no scalar in CI ever, no
  spending/probing authorised. Nothing here weakens that.
- **KEY_MATERIAL_STOP** — anything key-shaped encountered en route.
  For S4 this is the target event, not an accident; for every
  other row it is incidental. Either way: hard stop, §4. Never
  copied, never tested, never archived as a fixture.
- **CLOSURE** — S6 zero disagreements (grid certified) or S7
  certificate green with controls firing. A closure instrument
  succeeding is not a hit and is not reported as one.

Non-events, counted as such and never upgraded: a funded-but-
unspent S2 sibling (count only, does not reopen anything, 328);
a single S5 non-default field at control base rate (null, 328);
name/avatar/activity similarity to any account (not recorded,
617 §1 T1 rule applied); a re-encoded copy of a known signature
(extra-signature count +0, 617 §1 T2 rule applied). Near-misses
have no category (411 §5, in miniature).

## 1. Verification before anything is called a hit or trigger

An unverified candidate pauses its row; it does not promote it:
no follow-up query, no expansion, no announcement beyond counts
until the row's frozen verification passes in CI.

- **S2:** derivation asserted against a published test vector;
  known-funded fixture reads funded, known-empty reads empty
  (328). An extra signature counts only if CI recomputes it from
  archived raw bytes as a distinct signature over a distinct
  sighash under the published pubkey (411 pattern: fetcher-
  supplied r/s/z never trusted). DER re-encoding / low-S flip /
  witness re-serialisation of a known spend is the same signature.
  Schnorr signatures from a spent Taproot sibling are S2-T:
  sealed as a separate artefact class, never fed to an ECDSA
  checker (428). Co-spend inputs are counts only (input count,
  distinct-input-address count); no cluster identity is asserted.
- **S5:** inventory is counts/classes only (OP_RETURN present
  0/1 per tx, locktime class, sequence class, output count,
  change-position class, as refreshed by seat 653). Signal counts
  only on a field pre-registered before the run separating from
  era-matched control base rates (≥20 control fixtures, 328).
  OP_RETURN present is a SIGNAL_TRIGGER, not a payload: no bytes
  reproduced, no decoding in the harvest batch. Fields without a
  stated prior are not absorbed into S5 (428; seat 653).
- **S4:** planted-string control returns ≥1, nonsense-string
  returns 0, dedupe gate against seats 323–325/327 (and T3's
  artefact class) passed before any query (328; seat 654).
  Verification paradox, resolved fail-closed: key-shaped material
  is **not** verified by copying, downloading, or testing it.
  Its mere appearance stops the leg (§4); whether it matches is
  the owner's question, outside the repo and CI. An unverifiable
  key-shaped result is therefore a stop, not a near-miss.
- **S3:** synthetic biased signatures at the frozen (b, n) recover
  the synthetic scalar; synthetic RFC6979 signatures at same n
  return null; shuffled-sighash control null (328). The threshold
  table (bias b ≤ 8, minimum n) is frozen before any new
  signature is seen; at n=2 the row does not start (§5).
- **S6:** synthetic grid diffs 0; synthetic grid with exactly 5
  planted errors diffs exactly 5 (328). Ambiguous cells are
  counted, not adjudicated by eye in the harvest seat.
- **S7:** toy anomalous and toy small-embedding-degree fixtures
  must be *detected* by the same code (328) — a certificate whose
  controls cannot fire certifies nothing.
- **S8:** paper estimate only; toy key sizes scale as the model
  predicts and a deliberately wrong exponent fails the assert
  (328). No simulation beyond toy sizes, no seat while deferred.

## 2. Shared control rules (all rows)

- **Controls first, in CI** (roster seat 662): each named row's
  positive and negative fixtures (§1) must pass before real
  queries/inventories are read. A leg whose controls fail — or
  were never run — is **UNRUN**, not null, however silent the
  source was (617 §4). Archive/index silence without a passing
  positive control proves nothing.
- **Frozen before the run:** sibling list and cap (S2, ≤12, one
  hop, no balance-chasing), index/query/window/result cap (S4,
  ≤200 inspected), tx scope and field list (S5: 2-tx vs 4-tx
  scope chosen at pre-registration, never mixed after seeing a
  non-default field, 428), threshold table (S3), classifier and
  one-pass cap (S6), factorisation/order caps (S7). The adoption
  line (seat 659) names the row(s), the §3.4 cap-completion
  default, and any scope choice seats 652–654 left to it.
  Cap extension mid-batch is forbidden (roster seat 663 rule);
  a bigger list is a new pre-registration.
- **Fetch/fixtures pattern:** chain artefacts are fetched outside
  CI by the coordinator, archived as fixtures with provenance
  (source, retrieval time, raw-byte length + sha256, second-
  source cross-check where the row requires it — 411 §2/§3
  pattern), and CI asserts over fixtures. Two-source disagreement
  or provenance/schema violation archives nothing and the leg is
  UNRUN_INCOMPLETE, never a null.
- **Dedupe gates up front:** S2 vs T1/T3 artefact classes
  (seat 652), S4 vs seats 323–325/327 and T3 (seat 654). A
  duplicate artefact is count +0. A leg run without its dedupe
  gate is UNRUN, not null.
- **Counts only out.** Reports carry counts and the §6 outcome
  word: addresses derived / funded / spends / signatures
  harvested (S2); queries / results / key-shaped count (S4);
  per-field class counts vs control base rates (S5); cells
  compared / disagreements by class / ambiguous count (S6);
  booleans and cap counts (S7). No sibling address string, no
  signature, no payload bytes, no corrected cell values, no
  counterparty or activity graph is printed in a seat file.
  (The sealed fixture is the archive; the report is not a
  second copy — 617 §2.2.)
- **Multiplicity on record:** total siblings, queries, fields,
  and (in any later use-batch) relation pairs tested are stated,
  so a positive is never read without its denominator.
- **Partial outcomes stay partial** (617 §4): mixed legs are
  reported per leg; the row is neither killed nor null until
  every frozen leg resolves, and the unresolved leg is carried
  named with its blocker (roster seat 666). Averaging legs into
  a row verdict is forbidden.

## 3. Sealed-artefact / sealed-trigger rule (the shared core)

On a verified ARTEFACT_HIT or SIGNAL_TRIGGER, in the harvest seat
and the whole harvest batch (617 §2, adapted per §8):

1. **Archive and seal.** The artefact (S2 signature fixture; S5
   field-inventory record; S6 disagreement counts by class) is
   archived by the coordinator/integrator with provenance, then
   sealed: present as proof of method, unedited thereafter, not
   an input to anything in-batch. S6 sealing never edits
   `data/grid.txt`; corrected cells are not printed. S4 is the
   exception: key-shaped material is never archived (§8, D1).
2. **Counts only out** (§2). No second copy in the report.
3. **No use in-batch.** No relation test, no S3 bias estimate, no
   S5 decoding, no grid correction, no cluster hop beyond the
   frozen list, no counterparty identification, no contact with
   author or holder, no new archive/index/chain/field added
   because the first one paid. A hit or trigger buys a
   pre-registration (§7), nothing else.
4. **Finish the frozen cap, then stop.** Queries/inventory
   already frozen before the run may complete so the count is a
   total, not a lower bound (matters for S2 signature count vs
   S3's gate; S5/S6 inventories are deterministic one-pass
   counts). This default must be stated in the adoption line;
   stop-at-first-hit is the only permitted alternative — chosen
   before any query, never after seeing a result. Either way,
   unsearched remainder is recorded as unsearched, never as null.
   Other adopted rows may finish their own frozen caps; a hit
   stops expansion, not independent counting. **Exceptions:**
   KEY_MATERIAL_STOP and RELATION_HIT stop everything
   immediately (§4, 411 §5), and S4 stop-at-first is mandatory,
   not an adoption-line choice (§8, D1).
5. **No weight claim.** Artefact/trigger landed ≠ K/P/N movement;
   routing is seat 668's, capped, theme/absent LR=1 (617 §2.5).

## 4. Stop rules (any row, any time)

Stop the affected leg at once, report counts only, and do not
route around the stop in the same batch, on any of:

- **Key-shaped material** appears in any result: do not copy,
  download, test, or archive it; report existence + source class
  to the owner only (328 S4 stop rule). The leg that surfaced it
  is closed for the batch — for S4 the row itself ends there;
  resuming any row needs a new pre-registration excluding the
  source. KEY_MATERIAL_STOP supersedes the row's other outcome
  words for that batch.
- **Control failure** (§2): the leg is UNRUN, its results void.
- **Cap reached:** frozen list exhausted = the row ends, hit,
  trigger, or null. No mid-batch extension (§2).
- **Scope temptation:** a result suggests a new chain, script
  type, archive, index, field, query string, hop, classifier, or
  threshold cell not in the frozen list. Recordable in one line
  for a future census; acting on it in-batch converts the run
  into an unregistered search and voids the row's verdict
  (617 §3).
- **Privacy boundary:** any step that would identify, locate, or
  contact a person beyond the already-public address/pubkey.
  Not a solver mechanism; stop, record no identifying detail.
- **Row-specific hard edges:** S2 balance-chasing or second hop;
  S5 decoding attempt; S6 grid edit or eye-adjudication of
  ambiguous cells; S3 starting below its threshold table or
  estimating bias from two signatures (seat 655); S7 check
  firing on secp256k1 (stop, verify under §1 controls, route to
  §7 — no exploitation step is pre-registered here); S8 any
  seat at all while its revisit trigger is absent.

## 5. Null kills the row as stated — per row

Frozen scope exhausted at cap, controls passing, zero verified
artefacts/triggers ⇒ the row is dead **as stated**, for exactly
the scope searched (617 §4). No rolling search, no "one more
archive/chain/field" revival. A future row needs a new
pre-registration naming what is new (source, derivation, field,
or prior) and why it is not a rename (seat 658 screen); the null
itself supplies no basis for a larger prior (428 §0 box rule,
applied to lists). Per row, "as stated" means:

- **S2:** zero funded siblings and zero co-spend inputs across
  the frozen list ⇒ harvest dead as stated; S3 then stays below
  threshold unless breakdown/author material supplies signatures
  (328). Funded-but-unspent >0 with zero spends is neither that
  null nor a hit: FUNDED_UNSPENT_COUNT_ONLY (§6), no watch
  authorised, a future spend is new material, not a revival.
- **S5:** inventory within control base rates and no OP_RETURN
  ⇒ channel dead as stated (328). Amounts already analysed are
  not re-litigated; fields outside the frozen list are unsearched,
  not null.
- **S4:** zero key-shaped results across the frozen indices/
  window ⇒ dead as stated for those indices (328). If results
  returned exceed the ≤200 inspected cap, the null covers the
  inspected set as pre-registered (ordering/truncation stated
  before the run) and the uninspected remainder is named as
  unsearched — never folded into the null.
- **S3:** gate not met ⇒ **UNRUN_BELOW_THRESHOLD**, recorded as
  unrun, not null, and not re-proposed without new signatures
  (328). Gate met and lattice null with controls green ⇒
  biased-nonce dead at that (b, n) only. The S1 affine null does
  not kill S3 (428); neither does any S2/S5/S4 null beyond
  keeping its gate closed.
- **S6:** zero disagreements at stated confidence ⇒ grid
  certified, row dead, MITM/fragment nulls inherit the
  certification (328) — reported as CERTIFIED_CLOSED, not as a
  searched null (§8, D5). Ambiguous-cell count above the frozen
  bound ⇒ UNRUN_INCOMPLETE, no certification claimed.
- **S7:** certificate green with controls firing ⇒ non-generic
  curve attacks dead permanently; reopen only on a published
  secp256k1-specific cryptanalysis result, cited (328).
- **S8:** deferred is not dead and not null. DEFERRED_TRIGGER_
  ABSENT until its named trigger (peer-reviewed fault-tolerant
  ECDLP at ≥128-bit scale, or a resource-estimate revision
  bringing 256-bit within a stated factor of announced hardware,
  328).

Null moves no weight by itself: S-row priors are low (428) and
null is the expected outcome, so a null is weak evidence routed
by seat 668, not converted into a K/P/N claim by the harvest
seat. Symmetrically, a hit/trigger is an artefact/trigger class,
not a weight jump (§3.5).

## 6. Outcome vocabulary (exactly one per row, counts first)

617 §5's vocabulary, extended only where S-rows force it (§8):

- **ARTEFACT_HIT_SEALED** — ≥1 verified S2 signature (ECDSA or
  S2-T Schnorr, class named), archived/sealed per §3, use
  pending its own pre-registration (§7).
- **SIGNAL_TRIGGER_SEALED** — S5 separation/OP_RETURN or S6 ≥1
  disagreement, sealed per §3, follow-up pending §7.
- **FUNDED_UNSPENT_COUNT_ONLY** — S2 funded >0, spends 0; row
  neither killed nor reopened, no watch authorised.
- **NULL_AS_SEARCHED_ROW_DEAD** — §5 null; row dead as stated.
- **CERTIFIED_CLOSED** — S6 zero disagreements or S7 green
  certificate, controls firing.
- **UNRUN_CONTROLS** — control failure/absence; verdict void.
- **UNRUN_INCOMPLETE** — cap not exhausted, leg unresolved, or
  fixture/provenance invalid; searched-vs-cap counts stated,
  remainder named.
- **UNRUN_BELOW_THRESHOLD** — S3 gate not met (n on record
  stated); not a null.
- **DEFERRED_TRIGGER_ABSENT** — S8 (and any row carried with a
  named revisit trigger, seat 656); not a null.
- **GATE_CLOSED_SKIP** — row not adopted; seats uncounted, no
  inference drawn.
- **KEY_MATERIAL_STOP** — §4; supersedes the row's other words
  for that batch. (RELATION_HIT belongs to a later use-batch
  under 411 §5, never to a harvest report.)

Batch-67 mapping: seat 662 proves controls, 663–664 execute at
cap, 665 does sealed-hit accounting under §3, 666 null accounting
under §5, 667 S1-mechanism/S3-count routing, 668 LR/weight
routing, 669 negative-ledger entry, 670 synthesis in this
vocabulary. Unadopted rows are not run and report nothing.

## 7. Use needs its own pre-registration

A sealed artefact/trigger may be *used* only under a new
pre-registration, adopted before any test runs, stating at
minimum (617 §6, S-adapted):

- **S2 signatures:** exact pairs tested (new-vs-known,
  new-vs-new), relation family and box frozen before testing
  (the S1 affine box as stated, or a stated successor — widening
  after a null is forbidden, 428 §0), total relation count for
  multiplicity. S2-T Schnorr is a separate mechanism with its
  own controls/sealing, never fed to an ECDSA checker (428).
  S1's closure covers the tested pair/box, not untested pairs.
- **S3 routing:** whether the new signature count meets the
  frozen threshold table for b ≤ 8, or S3 stays gated; two-to-
  four signatures cannot carry a bias estimate by assertion.
- **S5 payload:** decoding method, controls, and prior stated
  before any decoding; the inventory trigger alone licences no
  decode, and a decoding null kills the decoding as stated, not
  the inventory fact.
- **S6 disagreement:** corrected cells enter only via the
  dead-lane reopen rule (dedupe + tier pricing, 328) — never by
  editing `data/grid.txt`, never as a direct fragment source.
- **S4:** no use is pre-registrable by a seat. Existence +
  source class to the owner only; any owner-directed step is
  outside this programme's seats (411 §5.5 in spirit).
- **S7 firing check:** independent verification first; any
  follow-on needs its own pre-registration and a cited published
  result. No exploitation step is authorised by the certificate
  seat.
- **Controls + sealing inherited:** planted/distinct/shuffled
  controls in CI (411 §4 pattern), counts only out, RELATION_HIT
  under 411 §5, one bounded batch sized to the mechanism
  (roster seat 667), then resume or stop per its own verdict.
  No open-ended follow-on programme is authorised by a harvest
  hit or trigger.

## 8. Consistency with the Batch 62 pack — divergences named

Same core as agent-617, unchanged: hit taxonomy separation,
verification-before-hit in CI, controls-first with UNRUN-not-null,
frozen caps with no mid-batch extension, archive-and-seal with
counts-only reporting, no use in-batch, cap-completion default
chosen before the run, key-shaped/privacy/scope-temptation stops,
null kills the row as stated with no rolling revival, outcome
vocabulary counts-first, use only under its own pre-registration,
no weight claim from harvest outcomes. Divergences, each forced
by an S-row mechanism and none a loosening:

- **D1 — S4 stop-at-first, nothing archived.** 617's
  cap-completion default assumes counting more is harmless; for
  a leak corpus it risks surfacing and handling more key-shaped
  material. S4 therefore stops at the first key-shaped result,
  archives nothing, and reports existence + source class to the
  owner only (328 stop rule). Unsearched remainder is recorded
  as unsearched.
- **D2 — SIGNAL_TRIGGER class.** S5/S6 positives are neither
  artefacts nor hits; naming them separately prevents a field
  separation or a cell disagreement being read as signature-
  class evidence.
- **D3 — FUNDED_UNSPENT_COUNT_ONLY.** S2 can confirm existence
  without yield; 328's kill criterion (zero funded) and hit
  definition (extra signatures) leave that middle state, which
  gets its own word instead of being rounded either way.
- **D4 — UNRUN_BELOW_THRESHOLD.** S3 below its gate is unrun by
  design, distinct from UNRUN_CONTROLS/UNRUN_INCOMPLETE, so a
  gated row is never misread as a searched null (328).
- **D5 — CERTIFIED_CLOSED / DEFERRED_TRIGGER_ABSENT.** S6/S7
  closure success and S8 deferral are not searched nulls and
  are not reported as NULL_AS_SEARCHED_ROW_DEAD.

## 9. Change control

These rules are frozen for the batch-66 refresh. Seats 652–656
may tighten row specifics; loosening any rule here (cap, sealing,
controls, vocabulary, D1) needs a coordinator note before
adoption, and any amendment after a batch-67 query has run voids
that row's verdict back to UNRUN_INCOMPLETE (617 §7 rule). Seat
659's adoption lines name the §3.4 cap-completion default per
row (S4 exempt per D1); seat 660 records per-row adoptable/
not-adoptable and names the batch-67 gate.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
550 agents at batch-65 close (HEAD `2f9bad2`); batch 66 in flight
uncounted here; this seat is design only. Deliverable: this file
only (`experiments/batch-66/agent-657.md`); coordinator commits.

## Next step

Seats 652–656 incorporate §§1–6 by reference into the per-row
refreshes; seat 658 screens the refreshed rows against dead
families; seat 659's adoption lines name rows + §3.4 default
(S4 exempt, D1); seat 660 records adoptable/not-adoptable per
row. Batch 67 runs only on an adoption line naming the row(s) —
until then all S-rows stay unadopted and no lookup is owed.
