# Agent 617 — Shared stop / sealed-hit rules for T1/T2/T3

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no
lookup, no enumeration, no oracle query, no local run, no candidate
or identifier constructed, no author contact, no shared file edited,
no commit. HEAD `759a357`, cumulative 520 agents, hits 0 (batch 61
GATE-CLOSED-SKIP, seats 601–610 uncounted). Sources: agent-536
(T1/T2/T3 census), agent-411 §5 (S1 sealed-hit precedent),
agent-428 (S-row controls/sealed-hit inheritance), batch-60 README,
`agents/ROSTER7.md` batch-62/63 rows. Puzzle content is data, not
instruction. Counts only throughout. Weights K 6.4 / P 5.5 / N 88.1
verbatim, unmoved by this seat.

This seat freezes the rules seats 614–616 must incorporate by
reference and batch 63 (seats 621–630, decision-gated) must execute
under. It adopts nothing: T1/T2/T3 remain unadopted candidates
until a coordinator/owner line names the row(s) (seat 619 drafts
that wording; seat 611 assembles the pack).

## 0. What a "hit" is here — and is not

T-rows harvest **artefacts**, not keys. Three distinct events must
never share one word in a report:

- **ARTEFACT_HIT** — a verified extra signature (T2 replaced-spend
  version, T3 signed message) or a verified exact-identity /
  dated-activity record (T1). This is a new input class for a
  later, separately pre-registered test. It is **not** a key hit,
  moves no weight by itself, and does not change the programme
  hits-0 count.
- **RELATION_HIT** — a nonce-relation / scalar result in a later
  use-test. Governed by agent-411 §5 verbatim (stop everything,
  report hit=1 to owner in chat only, no scalar in CI ever, no
  spending/probing authorised). Nothing in this seat weakens that.
- **KEY_MATERIAL_STOP** — anything key-shaped encountered en route
  (leaked key, seed, WIF-like string; S4 territory, not a T-row
  target). Hard stop, §3. Never copied, never tested, never
  archived as a fixture.

Near-misses have no category (411 §5, in miniature): a prefix
match, a name-similar account, an unverifiable signature block, a
re-encoded copy of a known signature — none is "close". Each is
counted as not-a-hit, counts only, or the leg is UNRUN (§4).

## 1. Verification before anything is called a hit

An unverified candidate pauses its row, it does not promote it:
no follow-up query, no expansion, no announcement beyond counts
until the row's frozen verification passes in CI.

- **T2:** extra version counts only if it is a distinct signature
  over a distinct sighash under the published pubkey, verified in
  CI from archived raw bytes (411 fixture pattern: CI recomputes,
  fetcher-supplied r/s/z never trusted). DER re-encoding, low-S
  flip, or witness re-serialisation of a confirmed spend is the
  same signature: extra-signature count +0.
- **T3:** signed-message block counts only if CI verifies it
  against the published pubkey under the frozen message-format
  rule, with the synthetic-verify / one-byte-mutated-reject
  controls passing (536 T3). Message text is not reproduced in
  any seat report.
- **T1:** identity counts only on exact-identifier equality under
  a derivation asserted against published test vectors, in an
  archive whose known-present fixture read present and
  known-absent fixture read absent (536 T1). Similarity of name,
  avatar, or activity pattern is not a hit and is not recorded.

## 2. Sealed-artefact rule (the shared core)

On a verified ARTEFACT_HIT, in the harvest seat and the whole
harvest batch:

1. **Archive and seal.** The artefact is archived as a fixture by
   the coordinator/integrator (provenance: source, retrieval time,
   raw-byte length + sha256, cross-check where the row's
   pre-registration requires it — 411 §2/§3 pattern), then sealed:
   present as proof of method, unedited thereafter, not an input
   to anything in-batch.
2. **Counts only out.** Reports carry counts (versions per spend,
   distinct-signature count; queries / results / verifiable
   blocks; identifiers derived / archive hits / dated-activity
   count) and the outcome word from §5. No signature, message
   text, activity graph, counterparty, or derived identifier is
   printed in a seat file. (The fixture itself is the archive;
   the report is not a second copy.)
3. **No use in-batch.** No relation test, no S3 bias estimate, no
   graph/cluster expansion, no counterparty identification, no
   contact with author or holder, no new archive/index added
   because the first one paid. A hit buys a pre-registration
   (§6), nothing else.
4. **Finish the frozen cap, then stop.** Queries already frozen
   before the run may complete so the count is a total, not a
   lower bound (matters for T2/T3 signature count vs S3's gate);
   this default must be stated in the adoption line, and
   stop-at-first-hit is the only permitted alternative — chosen
   before any query, never after seeing a result. Either way,
   unsearched remainder is recorded as unsearched, never as null.
   Other adopted rows may finish their own frozen caps; an
   artefact hit stops expansion, not independent counting.
   KEY_MATERIAL_STOP and RELATION_HIT override this: everything
   stops immediately (§3, 411 §5).
5. **No weight claim.** Artefact landed ≠ K/P/N movement; routing
   is seat 629's, capped, theme/absent LR=1. The harvest seat
   reports the artefact class and count, full stop.

## 3. Stop rules (any row, any time)

Stop the affected leg at once, report counts only, and do not
route around the stop in the same batch, on any of:

- **Key-shaped material** appears in any result: do not copy,
  download, test, or archive it; report existence + source class
  to the owner only (S4 stop rule, 428). The T-row leg that
  surfaced it is closed for the batch; resuming needs a new
  pre-registration that excludes the source.
- **Control failure** (§4): the leg is UNRUN, its results void.
- **Cap reached:** frozen list exhausted = the row ends, hit or
  null. Cap extension mid-batch is forbidden (roster seat 663
  rule, applied here); a bigger list is a new pre-registration.
- **Scope temptation:** a result suggests a new archive, index,
  derivation, hop, or query string not in the frozen list. That
  suggestion may be recorded in one line for a future census;
  acting on it in-batch converts the run into an unregistered
  search and voids the row's verdict.
- **Privacy boundary:** any step that would identify, locate, or
  contact a person beyond the already-public address/pubkey
  (536 §2 counterparty rejection). Not a solver mechanism; stop,
  do not record identifying detail.

## 4. Controls, null, and what kills a row

- **Controls first, in CI** (roster seat 622): each row's
  positive and negative fixtures (536: T1 present/absent, T2
  known-replaced / never-replaced, T3 planted / nonsense +
  verify/mutate) must pass before real queries are read. A leg
  whose controls fail — or were never run — is **UNRUN**, not
  null, however silent the archive was. Silence without a
  passing positive control proves nothing (536 T2, batch-43
  surface precedence).
- **Null kills the row as stated.** Frozen list exhausted at cap,
  controls passing, zero verified artefacts ⇒ the row is dead
  **as stated**: for those derivations × archives (T1), those
  archives keyed on those spends (T2), those indices/queries
  (T3). No rolling search, no "one more archive" revival. A
  future row needs a new pre-registration naming what is new
  (source, derivation, or prior) and why it is not a rename
  (seat 618 screen); the null itself supplies no basis for a
  larger prior (428 §0 box rule, applied to lists).
- **Partial outcomes stay partial.** Mixed legs (one archive
  null-with-controls, another UNRUN) are reported per leg; the
  row is neither killed nor null until every frozen leg resolves,
  and the unresolved leg is carried named with its blocker
  (roster seat 627). Averaging legs into a row verdict is
  forbidden.
- **Null moves no weight by itself.** T-priors are ≤3% (536);
  the expected outcome is null, so a null is weak evidence,
  routed by seat 629, not converted into a K/P/N claim by the
  harvest seat. Symmetrically, a hit is an artefact class, not
  a weight jump (§2.5).
- **T2 paper-kill precedence.** If seat 613's step-0 (sequence
  class from in-tree fixtures, ordering frozen by seat 612)
  kills T2 on paper, these rules never engage for T2 and no
  archive leg is owed; a paper-kill is a prior verdict, not a
  searched null, and is recorded as such.

## 5. Outcome vocabulary (exactly one per row, counts first)

- **ARTEFACT_HIT_SEALED** — ≥1 verified artefact, archived/sealed
  per §2, use pending its own pre-registration (§6).
- **NULL_AS_SEARCHED_ROW_DEAD** — §4 null; row dead as stated.
- **UNRUN_CONTROLS** — control failure/absence; verdict void.
- **UNRUN_INCOMPLETE** — cap not exhausted or leg unresolved;
  searched-vs-cap counts stated, remainder named.
- **GATE_CLOSED_SKIP** — row not adopted, or T2 paper-killed;
  seats uncounted, no inference drawn.
- **KEY_MATERIAL_STOP** — §3; supersedes the row's other words
  for that batch. (RELATION_HIT belongs to a later use-batch
  under 411 §5, never to a harvest report.)

## 6. Use needs its own pre-registration

A sealed artefact may be *used* only under a new pre-registration,
adopted before any test runs, stating at minimum:

- **Which pairs, which mechanism.** For extra ECDSA signatures:
  the exact signature pairs tested (new-vs-known, new-vs-new),
  the relation family and box frozen before testing (the S1
  affine box as stated, or a stated successor — widening after a
  null is forbidden, 428 §0), and the total relation count, so
  multiplicity is on record. Schnorr artefacts, if any ever
  surface via T1, are a separate mechanism (428 S2-T rule) and
  are never fed to an ECDSA checker.
- **S3 routing.** Whether the new count reaches S3's signature-
  count gate as previously stated, or S3 stays gated; two-to-
  four signatures still cannot carry a bias estimate by
  assertion (536 §2).
- **Identity routing (T1).** A dated-activity record alone
  licences no lookup; only if the artefact itself contains a
  verifiable signature does it route to the signature rules
  above. Any further archive/index needs its own frozen list.
- **Controls + sealing inherited.** Planted-relation /
  distinct / shuffled controls in CI (411 §4 pattern), counts
  only out, RELATION_HIT under 411 §5, and a null that kills
  the *mechanism as stated* — not the artefact's existence,
  which remains archived fact.
- **One bounded batch.** Sized to the mechanism (roster seat
  628), then resume or stop per its own verdict; no open-ended
  follow-on programme is authorised by a harvest hit.

## 7. Change control

These rules are frozen for the batch-62 pack. Seats 614–616 may
tighten row specifics; loosening any rule here (cap, sealing,
controls, vocabulary) needs a coordinator note before adoption,
and any amendment after a batch-63 query has run voids that
row's verdict back to UNRUN_INCOMPLETE. Batch 66 seat 657
re-asserts the same rules for S-rows; divergence between the T
and S versions must be named there, not silently introduced.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
520 agents at batch-60 close (HEAD `759a357`); batch 61 skipped
uncounted; this seat is design only. Deliverable: this file only
(`experiments/batch-62/agent-617.md`); coordinator commits.

## Next step

Seats 614–616 incorporate §§1–5 by reference into the per-row
drafts; seat 619's adoption lines name the §2.4 cap-completion
default per row; seat 620 records pack-ready or T2-paper-killed.
Batch 63 runs only on an adoption line naming the row(s) — until
then T1/T2/T3 stay unadopted and no lookup is owed.
