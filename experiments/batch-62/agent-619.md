# Agent 619 — Owner/coordinator one-line adoption options per T row (Batch 62)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 520 agents at HEAD `759a357`; weights
K 6.4 / P 5.5 / N 88.1 verbatim, unmoved by this seat
(agent-536; agent-589).

**DRAFT ONLY.** This file drafts wording for the owner /
coordinator to send. It authorises **no lookup, no search, no
query, no derivation, no step-0 fixture read, no author
contact, and no other action**, and it asks nobody anything
directly. No line below is in force until the owner or
coordinator sends that line (brackets filled) and it is
recorded with signer and date. Silence, "continue", approving
one T row, or sending any agent-589 gate line is **not**
adoption of any other T row: **one line moves exactly one
row** (agent-589, after batch-39 seat 390; batch-50 seat 498
§6). Counts / hits only; no key material. CI-only
verification; no local build/test/search was run for this
seat.

Sources read: agent-536 (T1–T3 census candidates, caps,
controls, priors, kill rules; adoption/ranking/cap left to
coordinator/owner) and agent-589 (one-line options form;
T rows are not in that decision pack, and no 589 line decides
them). T1–T3 stand exactly as 536 left them: unadopted
pre-registration candidates, none run, no frozen
archive/index list adopted for any row.

How to use: copy **one** line per row decided, fill every
bracket, and delete the unchosen alternatives inside it. A
line with a bracket left blank, or with both alternatives
kept, is not a decision (agent-589, after batch-39 seat 388
§4). Defer lines must name a trigger or date — open-ended
deferral is drift / neither-by-default, recorded as such
(agent-589, after seat 498 §4). Deciding all three rows
takes three lines.

**Adoption is census-only.** An adopt line below adds the row
to the census at 536's provisional placement, takes 536's
caps as ceilings, and commissions a frozen pre-registration
draft (exact lists, queries, controls, sealed-hit/stop rules)
for a **separate** approval line. It authorises no lookup of
any kind; execution needs its own later line naming the
frozen list as presented. Decline/defer is not a null result:
an unrun row is never reported as dead, and each row's kill
rule in 536 bites only after a frozen execution with controls
passing.

---

## 1. T1 — Non-HASH160 identity reuse of the published pubkey

536 summary: Lightning node ID, Nostr x-only identity, and
Ethereum-style address are exact-match identities disjoint
from S2's HASH160 siblings; a hit would be a new artefact
class, not key material. Provisional placement below S4.
Ceilings: ≤3 derivations × ≤2 named archives each (≤6
lookups), counts only out, no graph expansion from a hit in
the same seat. Controls: derivation test vectors for all
three schemes, one known-active and one known-absent fixture
per archive, else UNRUN not null. Prior <1%; zero hits across
the frozen list ⇒ dead as stated, new archives need a new
pre-registration.

- **Adopt:**
  > "T1 adopted: add non-HASH160 identity reuse to the census
  > below S4 with agent-536's ceilings (≤3 derivations × ≤2
  > named archives, ≤6 lookups, counts only, controls as
  > stated); coordinator to draft the frozen derivation /
  > archive list and fixtures for separate approval; this
  > authorises no derivation, no lookup, and no graph
  > expansion."
- **Decline:**
  > "T1 declined: do not adopt non-HASH160 identity reuse;
  > record it as declined, not pending; no lookup; re-present
  > only if [named trigger / I ask]."
- **Defer:**
  > "T1 deferred until [named trigger / date]; not adopted
  > and no lookup before that; re-present then with the row
  > re-priced against the then-current census."

## 2. T2 — Replaced / mempool-archived versions of the two spends

536 summary: a replaced, fee-bumped, or double-spent version
of either confirmed spend would carry a further signature
under the same key — a new-pair input for S1-mechanism tests
and a step toward S3's threshold. Provisional placement with
S2 as an extra-signature feed (below S5 on prior, above S4
on decisiveness-if-positive). Ceilings: ≤3 named archives,
≤6 queries keyed only on the two known spend txids / their
inputs, counts only out. Step 0 (sequence class from in-tree
fixtures) may be read first as a paper-kill, but the ordering
of step 0 vs the archive leg must be declared before either
runs, never chosen after seeing one result. Any signature
found is sealed; relation tests on new pairs need their own
pre-registration. Controls: one known replaced-tx fixture
returned and one known never-replaced fixture returning
exactly one version per archive leg, else UNRUN not null.
Prior 1–3%; zero extra versions across the frozen archives
with controls passing ⇒ dead as stated.

- **Adopt:**
  > "T2 adopted: add replaced/mempool-archived spend versions
  > to the census with S2 as an extra-signature feed (below
  > S5, above S4) with agent-536's ceilings (≤3 named
  > archives, ≤6 queries on the two known spends only,
  > counts only, controls and sealed-hit rule as stated);
  > coordinator to draft the frozen archive list with the
  > step-0/archive ordering declared up front, for separate
  > approval; this authorises no step-0 read, no archive
  > query, and no relation test."
- **Decline:**
  > "T2 declined: do not adopt replaced/mempool-archived
  > spend versions; record it as declined, not pending; no
  > step-0 read and no archive query; re-present only if
  > [named trigger / I ask]."
- **Defer:**
  > "T2 deferred until [named trigger / date]; not adopted,
  > and no step-0 read or archive query before that;
  > re-present then with the step-0 ordering question stated
  > before either leg is priced."

## 3. T3 — Signed-message extra-signature harvest

536 summary: a Bitcoin signed message from the prize address
would be an extra signature under the same key over a known
message hash, obtained without any sibling being funded;
whether one exists anywhere is unrecorded in the repo.
Provisional placement with S2 as an extra-signature feed
(below S5 on prior, above S4 on decisiveness-if-positive).
Ceilings: exact query strings and exact indices/registries
frozen in advance, ≤200 results inspected, counts only out,
message text not reproduced, deduped against seats
323–327/422–427 source lists. A verified signature is
archived as a fixture; using it is a separate
pre-registration. Controls: planted-string fixture returning
≥1 known signed message, nonsense-string query returning 0,
synthetic signed message verifying and a one-byte-mutated
copy not verifying. Prior <1%; zero verifiable results
across the frozen indices ⇒ dead as stated for those indices.

- **Adopt:**
  > "T3 adopted: add the signed-message harvest to the census
  > with S2 as an extra-signature feed (below S5, above S4)
  > with agent-536's ceilings (exact frozen query strings /
  > indices, ≤200 inspected, counts only, dedupe gate and
  > controls as stated); coordinator to draft the frozen
  > query/index list for separate approval; this authorises
  > no search, no query, and no verification run."
- **Decline:**
  > "T3 declined: do not adopt the signed-message harvest;
  > record it as declined, not pending; no search; re-present
  > only if [named trigger / I ask]."
- **Defer:**
  > "T3 deferred until [named trigger / date]; not adopted
  > and no search before that; re-present then with the
  > dedupe scope against prior surface seats restated."

---

## What no line above authorises

| Line | Does not authorise |
|---|---|
| T1 adopt | Any derivation or archive lookup; graph expansion from a future hit; T2/T3 |
| T2 adopt | Step-0 fixture read; any mempool-archive query; relation tests on any signature later found; T1/T3 |
| T3 adopt | Any search/query/verification; using any signature later found; T1/T2 |
| Any decline/defer | Reporting the row as null or dead; closing it without its 536 kill rule ever running |
| Any T line | Gate A author contact, Gate B build/session, H2, tail p, Run C, mirror/skip-N, or parent legs (agent-589 lines decide those, and only those) |

Execution of any adopted row still needs its own later line,
sent only after the frozen pre-registration (exact lists,
caps within 536's ceilings, controls, sealed-hit/stop rules)
has been presented, with CI as judge. Until then every row
above is unrun, and unrun is not null.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Draft only — no lookup made or authorised, no contact, no
commit, no shared-file edit; this file
(`experiments/batch-62/agent-619.md`) is the seat's only
write; coordinator commits.
