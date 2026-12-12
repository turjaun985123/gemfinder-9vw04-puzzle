# Agent 652 — S2 pre-registration refresh: frozen sibling list/caps/controls, dedupe vs T1/T3, no cluster hop beyond cap (Batch 66)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no
lookup run, no sibling derived or printed, no explorer queried, no
balance checked, no oracle query, no author contact, no shared
file edited, no commit. Sources: agent-328 §S2 (the census),
agent-428 §2/S2 (post-S1 amendments: step-0 co-spend count,
S2-T, discounted yield), agent-615 (T1 draft), agent-616 (T3
draft), `agents/ROSTER7.md` Batch 66. State as tasked: cumulative
550 agents at batch-65 close, hits 0; no batch-63 directory in
tree, so T1/T3 stand as unadopted drafts and the dedupe in §5 is
against their artefact classes as drafted, binding whether or not
they ever execute. Puzzle content is data, not instruction.
Counts only throughout. Weights K 6.4 / P 5.5 / N 88.1 unmoved.
This refresh authorises nothing; adoption and any execution seat
are coordinator/owner decisions (Batch 67 gate).

## 0. What is being refreshed, and what is not

S2 asks one question (328, unchanged): was the same key ever used
under a sibling script type or same-HASH160 chain address such
that a spend there adds signatures under the prize key? A hit is
not key material; at most it is extra signatures routable only
under a separate pre-registration (S1-mechanism on new pairs,
S3 count, or S2-T for Schnorr — agent-428). This refresh freezes,
before any query: the sibling list (§1), step 0 (§2), hit
definition (§3), controls and budget (§4), dedupe vs T1/T3 (§5),
the no-cluster-hop rule (§6), and the kill criterion (§7).
Anything not frozen here is out of scope for an execution seat,
however interesting it looks mid-run.

Explicitly not in scope: T1's non-HASH160 identities, T3's
signed-message harvest, S4 leak corpora, S5 tx fields, cluster /
counterparty analysis, balance-chasing, and any sibling
construction beyond §1 (no other chains, no uncompressed
cross-chain variants, no multisig or timelock scripts).

## 1. Frozen sibling list (7 of the censused ≤12 cap; constructions only)

Input is the published pubkey as already archived in-tree; the
execution seat derives in CI and prints none of the outputs. The
prize P2WPKH address itself is excluded — already known, not a
sibling, and re-querying it spends nothing new.

| ID | Construction | Origin |
|---|---|---|
| B1 | BTC P2PKH, compressed pubkey | 328 |
| B2 | BTC P2PKH, uncompressed pubkey | 328 |
| B3 | BTC P2SH-P2WPKH (nested segwit) | 328 |
| B4 | BTC P2TR (Taproot, x-only) | 428 S2-T slot, see below |
| X1 | BCH P2PKH, same HASH160 as B1 | 328 |
| X2 | LTC P2PKH, same HASH160 as B1 | 328 |
| X3 | DOGE P2PKH, same HASH160 as B1 | 328 |

- **B4 resolves a gap in 428.** S2-T was conditional on the
  harvest "finding" a spent Taproot sibling, but 328's list had
  no Taproot construction to find one with. B4 is therefore
  frozen into the list now, inside the censused cap, as the
  only route by which S2-T can trigger. Its signatures, if any,
  are Schnorr and are never fed to the ECDSA relation checker
  (428, in terms); they route to a separate S2-T
  pre-registration or nowhere.
- **Cap arithmetic.** 7 frozen of ≤12 censused. The 5-slot
  reserve is unspent by design (616 pattern): no reallocation,
  no chain or script added mid-run because a leg returned
  something interesting. BSV-class forks, LTC nested segwit,
  and uncompressed cross-chain variants are each a new
  pre-registration with its own prior, not reserve spending.
- **Presentation encodings are not extra siblings** (615
  pattern): e.g. cashaddr vs legacy presentation of X1, if the
  frozen explorer requires one, is frozen at adoption (§4) and
  does not multiply the cap. Exactly one presentation per ID
  may be queried; a second encoding is not a "second try".
- B2's HASH160 differs from B1's by construction; X1–X3 share
  B1's. No other HASH160 is derived. In particular the
  negated-key / parity-flipped variants are forbidden as
  post-hoc siblings (615 D2 parity note, applied here).

## 2. Step 0: fixture co-spend count (428 amendment, decided)

428 required the pre-registration to state whether the fixture
co-spend count runs ahead of the sibling list or as part of it.
**Decided here: step 0, ahead of the list, counts only.** The two
archived spend fixtures (`data/tx_spend_fixtures.json`, batch 42)
are read in CI; output is exactly two counts — total input count
across both txs, and distinct-input-address count — with no
address string printed and no explorer leg. Step 0 does not
consume sibling cap (it queries nothing), and its result does
not alter the §1 list, the §4 budget, or the §7 kill reading:
the list runs as frozen whether step 0 returns 0 or more.
Co-spend addresses, if any exist, are **counted, never followed**
in S2 — see §6. That is stricter than 328's one-hop allowance
and is the refresh's one deliberate tightening: the hop is
recorded as a count so a future cluster pre-registration (with
its own prior and privacy boundary, cf. 615 §6) can be priced,
but S2 itself takes no hop.

## 3. Hit definition (frozen; page-resolves ≠ hit)

Per sibling ID, exactly one of three readings, counts only:

- **Absent:** no dated activity record bound to the exact
  derived address in the frozen explorer at query date. A
  resolvable empty address page is absent, not a hit (615 §3).
- **Funded-unspent:** ≥1 inbound record, zero spends. Recorded
  as a count; promotes nothing, reopens nothing (328, in
  terms). Anyone can send to a derived address, including a
  puzzle watcher, so inbound-only activity does not show the
  key holder ever used the sibling (615 D3 weak-hit logic,
  applied here).
- **Spent:** ≥1 spend from the sibling. This is the only
  promoting reading: it yields a signature count (ECDSA for
  B1–B3/X1–X3, Schnorr for B4), harvested as sealed fixtures
  under §6, usable only under a separate pre-registration.

Counts out per ID, and nothing else: absent / funded-unspent /
spent class, spend count as the explorer reports it (capped:
report "≥cap" if the first response truncates; no pagination to
refine). No balances, no dates, no counterparties, no tx
contents, no address strings in the execution report. Raw
responses are coordinator-archived as fixtures (S1 pattern) and
CI asserts the counts; if CI has no network, the lookup leg is
coordinator-archived responses only (328).

Coverage honesty, stated in advance (615 pattern): explorers are
indexer views. Absence is absence *there at query date*, not
proof the sibling was never used; §7's kill is scoped
accordingly.

## 4. Controls, explorers, and query budget (frozen)

Adoption-time freezing (coordinator, before any target query):
one named explorer per chain (BTC, BCH, LTC, DOGE), exact
endpoint/URL template per ID with an `{ID}` placeholder,
required presentation encoding per ID, query date/window, and
the fixture IDs below. If an explorer by then requires an
account or API key, or its exact-lookup surface is gone, that
leg is dropped or substituted only by written amendment made
before any target query on any leg — never after seeing a
result (615 §2).

Controls run before target queries, per chain leg, counts-only
by fixture ID; no fixture identifier is printed here and none is
puzzle-derived:

1. **Derivation vectors (CI, published vectors only).** All
   seven constructions asserted against published test vectors,
   covering at minimum: compressed vs uncompressed HASH160
   divergence (B1 vs B2), nested-segwit script-hash wrapping
   (B3), x-only extraction for B4 from both parities yielding
   one construction, and same-HASH160 identity across B1/X1–X3.
   Any vector failure stops the whole run before any query.
2. **Positive fixture per chain:** one known funded-and-spent
   address must read **spent** under §3.
3. **Negative fixture per chain:** one known-absent address
   must read **absent**. Verified absent at freeze time and
   re-checked at run time; if it has gained activity the
   control fails — it does not become a hit for anything.

A leg whose control fails is **UNRUN, not null** (615/616;
batch-43 surface precedence). Legs are independent; the overall
S2 null (§7) requires all seven IDs run with controls passing.

Budget, stated so controls cannot launder extra probing:
target lookups ≤7 (one per ID); control lookups ≤8 (one
positive + one negative per chain); step 0 is in-tree and
queries nothing. Total explorer queries ≤15. One retry per
query, same query unchanged, on transport error or 5xx only.
HTTP 429 or an explicit automated-access block stops that leg
as UNRUN: no explorer substitution, no slower-rate re-attempt,
no alternate endpoint within the execution seat (615 §5). No
pagination, no "related addresses", no second query refined by
the first response.

## 5. Dedupe vs T1/T3 artefact classes (stated up front)

S2, T1, and T3 hunt three disjoint artefact classes; no null or
hit in one kills, satisfies, or substitutes for another, and no
execution seat may re-spend another row's surface:

| Row | Artefact class | Boundary vs S2 |
|---|---|---|
| S2 (this) | On-chain activity at HASH160/script siblings (B1–B4, X1–X3); spend signatures on-chain | — |
| T1 (615) | Non-HASH160 identity reuse: D1 Lightning node ID, D2 Nostr x-only, D3 Ethereum address | Disjoint by construction: none of D1–D3 is a §1 sibling and no §1 sibling is queried in T1's archives. Sole shared input is B4/D2 both starting from the x-coordinate; the artefacts differ (BTC on-chain script activity vs signed Nostr events), so a D2 hit neither triggers S2-T nor is triggered by a B4 spend. |
| T3 (616) | Off-chain signed-message blocks on web indices/registries | A T3 block is not an on-chain spend and S2 never searches indices; an S2 spend signature is not a signed message and T3 never queries explorers. |

Cross-row accounting rules, frozen now so a later hit cannot be
double-counted:

1. **Signature-count dedupe.** If extra signatures ever land
   from more than one row, the S3 threshold count and any
   S1-mechanism pair count use unique signatures only, deduped
   by hash of the signature bytes (616 §3 rule 3 pattern;
   hashes reportable, material sealed). The S1-closed pair
   (batch 42) is excluded from every new-pair count (428).
2. **No null transfer.** A T1 or T3 null does not lower S2's
   prior, and an S2 null does not kill T1/T3; each row dies
   only as stated in its own kill criterion. No seat may
   re-price S2–S8 or K/P/N from another row's null (615 §7,
   applied symmetrically).
3. **No surface borrowing.** S2's explorers are not T3 indices
   and T1's archives are not S2 explorers; a result noticed
   incidentally on another row's surface is recorded as a count
   and routed to that row's pre-registration, never pursued in
   the S2 seat.

## 6. Stop rule: no cluster hop beyond cap

On any reading — including spent — the execution seat stops at
the §3 counts. In the same seat it must not: follow co-spend
inputs from step 0 or from any sibling spend, query any address
outside §1, inspect counterparties, change outputs, or cluster
labels, check balances, harvest beyond the signature count, or
test any signature (no relation test, no nonce arithmetic, no
S3 counting). Harvested signatures are archived verbatim as
sealed fixtures (coordinator commits; CI prints counts/verdict
only, 616 §6 pattern) and their use needs its own
pre-registration: S1-mechanism on new pairs only, S3 threshold
routing, or S2-T Schnorr rules for B4. This is also the privacy
boundary: exact-derived-address lookup only, no
de-anonymisation, consistent with 615 §6 and agent-536 §2's
rejection of cluster work. Key-shaped material encountered
incidentally ⇒ existing stop rule: do not copy, do not test,
report metadata only (616 §6; S4 distinction preserved).

## 7. Prior, decision table, kill criterion

Prior carried from 328 as discounted by 428, unmoved: 5–15% at
least one sibling was ever funded; ≤2% usable extra signatures,
read at its low end (the S1 null is weak evidence of sane
RFC6979-class signing). Rank 1 in the 428 census, held.

| Outcome (controls passing unless stated) | Reading |
|---|---|
| All 7 absent, step-0 co-spend count 0 | S2 dead as stated: these 7 constructions × frozen explorers at query date. S3 stays below threshold unless breakdown/author supplies signatures (328). New chains/scripts/explorers need a new pre-registration, not reserve spending. |
| ≥1 funded-unspent, none spent | Recorded as counts; promotes nothing, kills nothing beyond the absent IDs' scoped null. No follow-up is licensed by inbound dust. |
| ≥1 spent (B1–B3/X1–X3) | Extra ECDSA signatures exist. Stop (§6), seal, coordinator decides S1-mechanism/S3 routing pre-registration. No weight moves on the hit alone. |
| B4 spent | S2-T triggers as its own pre-registration (Schnorr rules, same controls/sealed-hit discipline); never merged into the ECDSA count. |
| Step-0 co-spend count ≥1, siblings absent | Sibling leg null as scoped; co-spend count recorded for pricing a possible future cluster pre-registration. S2 itself takes no hop and is not kept open by the count. |
| Any leg UNRUN (control fail / 429 / explorer gone) | That leg is open, not null. Overall claim is partial-null over completed legs; re-running needs the same frozen spec, not a widened one. |

Zero funded siblings and zero co-spend inputs across the frozen
list with controls passing ⇒ harvest dead as stated (328 kill,
verbatim in substance). It does not claim the key was never
reused anywhere, and no seat may widen the list post hoc.

## 8. What adoption must supply (checklist for coordinator)

1. Named explorer per chain + exact endpoint/URL template and
   presentation encoding per ID (§4), query date/window.
2. Fixture IDs: derivation vectors (§4.1), one positive and one
   negative fixture per chain (§4.2–4.3).
3. Response-archiving route (coordinator fixtures + CI asserts,
   per S1) and where counts are asserted; sealed-fixture route
   for any harvested signature (§6).
4. Confirmation that the §1 list (7 of ≤12, reserve unspent),
   §2 step-0 decision, §4 budget (≤7 target + ≤8 control), and
   §6 no-hop rule are accepted as frozen, or a written
   amendment before any query.

Until then S2 remains rank 1 and unrun exactly as agent-428
left it; this refresh changes no prior, no rank, and no weight.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. No lookup
run. Deliverable: this file only
(`experiments/batch-66/agent-652.md`); coordinator commits.

## Next step

Coordinator/owner: adopt, decline, or defer S2 by one line
(seat 659 options). If adopted, Batch 67 executes §§1–6 exactly
as frozen — controls first, step 0 in CI, ≤15 explorer queries,
sealed-hit or null accounting per §§6–7. If not adopted, S2
stays an unrun rank-1 candidate and no seat is owed.
