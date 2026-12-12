# Agent 659 — Owner/coordinator one-line adoption options per S row (Batch 66)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 550 agents at batch-65 close (HEAD `2f9bad2`);
batch 66 in flight, its seats uncounted until close. Weights
K 6.4 / P 5.5 / N 88.1 verbatim, unmoved by this seat
(agent-428; batch-65 README).

**DRAFT ONLY.** This file drafts wording for the owner /
coordinator to send. It authorises **no lookup, no search, no
query, no derivation, no fixture read, no author contact, and
no other action**, and it asks nobody anything directly. No
line below is in force until the owner or coordinator sends
that line (brackets filled) and it is recorded with signer and
date. Silence, "continue", approving one S row, or sending any
agent-619 T-row line or agent-589 gate line is **not** adoption
of any other S row: **one line moves exactly one row**
(agent-619, after agent-589). Counts / hits only; no key
material. CI-only verification; no local build/test/search was
run for this seat.

Sources read: agent-328 (S-row census: mechanisms, caps,
controls, priors, kill criteria), agent-428 (post-S1 ranking
S2 > S5 > S4 > S6 > S3 (gated) > S7 > S8, S2/S5 amendments,
S2-T conditional sub-row), agent-536 (ranking carried; T-row
placement against S rows), agent-619 (one-line options form),
batch-62 README (T2 paper-killed seat 613; Batch 63
GATE-CLOSED-SKIP, no T1/T3 adoption line), batch-65 README
(cumulative 550; Batch 66 = S-row pre-registration refresh,
none run), `agents/ROSTER7.md` (seat 659 scope; Batch 67
decision-gated). Batch-66 siblings 651–658 deliberately **not
read**: the refreshed frozen lists they draft are named below
as coordinator-fill references, never assumed. S2/S5/S4 stand
exactly as 428 left them: ranked census rows, none executed,
no frozen list adopted for any row; S3 gated (note in §4).

How to use: copy **one** line per row decided, fill every
bracket, and delete the unchosen alternatives inside it. A
line with a bracket left blank, or with both alternatives
kept, is not a decision (agent-619, after agent-589). Defer
lines must name a trigger or date — open-ended deferral is
drift / neither-by-default, recorded as such (agent-619).
Deciding all three rows takes three lines.

**Adoption is pre-registration-only.** An adopt line below
adopts the row at its 428 rank, takes 328's caps (as amended
by 428) as ceilings, and commissions the frozen
pre-registration as refreshed in this batch (exact lists,
queries, controls, sealed-hit/stop rules) for a **separate**
approval line. It authorises no run of any kind and does not
launch Batch 67; execution needs its own later line naming
the row and the frozen list as presented. Decline/defer is
not a null result: an unrun row is never reported as dead,
and each row's kill criterion in 328 bites only after a
frozen execution with controls passing.

---

## 1. S2 — Sibling-address / cross-chain signature harvest (rank 1)

328/428 summary: the same scalar deterministically yields
HASH160 sibling addresses (BTC script types; same-HASH160 on
BCH/LTC/DOGE-class chains); a funded sibling that spent adds
ECDSA signatures under the same key — new pairs for
S1-mechanism tests and a step toward S3's threshold. Prior
5–15% a funded sibling exists, ≤2% usable extra signatures
(read at its low end after the S1 null, 428). Ceilings:
exact sibling list frozen before any lookup, ≤12 addresses,
stated list only, one hop (co-spend inputs of the two known
txs), no balance-chasing, counts only out. 428 amendment:
whether the in-tree fixture co-spend count runs as step 0
ahead of the lookup list or as part of it must be declared
before either runs, never chosen after seeing one result.
S2-T is conditional only: a spent Taproot sibling's Schnorr
signatures need their own pre-registration before any test,
never fed silently into the ECDSA checker. Controls: known
funded fixture reads funded, known empty fixture reads
empty, derivation asserted against a published test vector,
else UNRUN not null. Zero funded siblings and zero co-spend
inputs across the frozen list ⇒ dead as stated; a
funded-but-unspent sibling is a count and reopens nothing.

- **Adopt:**
  > "S2 adopted: sibling-address / cross-chain signature
  > harvest adopted at rank 1 with agent-328's ceilings as
  > amended by agent-428 (frozen list ≤12 addresses, one
  > hop, counts only, controls and sealed-hit rule as
  > stated, S2-T conditional only); coordinator to present
  > the Batch-66 refreshed frozen list with the step-0 /
  > lookup ordering declared up front, for separate
  > approval; this authorises no derivation, no lookup, no
  > fixture read, and no Batch 67 launch."
- **Decline:**
  > "S2 declined: do not adopt the sibling harvest; record
  > it as declined, not pending; no derivation and no
  > lookup; re-present only if [named trigger / I ask]."
- **Defer:**
  > "S2 deferred until [named trigger / date]; not adopted,
  > and no derivation, fixture read, or lookup before that;
  > re-present then with the step-0 ordering question stated
  > before either leg is priced."

## 2. S5 — On-chain tx-field data channel (rank 2)

328/428 summary: field inventory (OP_RETURN presence,
locktime class, sequence class, output count, change-position
class) over the known txs, now runnable in CI on the 2
archived spend fixtures at near-zero marginal cost — the cost
collapse, not any prior change, ranks it above S4. Prior
1–3% any non-default field beyond base rate, <0.5% it encodes
key material. Ceilings: inventory only, counts only out, no
decoding attempt in the same seat (a payload, if present,
gets its own pre-registration). Scope decision owed before
any run: the 2 fixture txs only, or fetch funding +
receive-reuse to restore 328's 4-tx scope — either legitimate,
mixing (fetching more after seeing a non-default field) is
not. Fields not in the 328/428 list (block height, timestamp,
spend-timing/price channels) need their own stated prior, not
absorption into S5 (428; agent-536 §2). Controls: ≥20
era-matched control fixtures inventoried identically; the
prize txs must separate from that base rate on a
pre-registered field to count as signal, else null. Inventory
within control base rates and no OP_RETURN ⇒ dead as stated.

- **Adopt:**
  > "S5 adopted: tx-field inventory adopted at rank 2 with
  > agent-328's ceilings as amended by agent-428 (inventory
  > only, counts only, ≥20 era-matched controls and the
  > base-rate separation rule as stated, no decoding in the
  > same seat); coordinator to present the Batch-66
  > refreshed frozen scope with the 2-tx vs 4-tx choice
  > declared up front, for separate approval; this
  > authorises no fixture read, no fetch, and no Batch 67
  > launch."
- **Decline:**
  > "S5 declined: do not adopt the tx-field inventory;
  > record it as declined, not pending; no fixture read;
  > re-present only if [named trigger / I ask]."
- **Defer:**
  > "S5 deferred until [named trigger / date]; not adopted,
  > and no fixture read or fetch before that; re-present
  > then with the 2-tx vs 4-tx scope question stated before
  > the row is priced."

## 3. S4 — Leaked-key corpus / code-search membership (rank 3)

328/428 summary: the scalar/WIF, or address/pubkey paired
with key material, may exist in a public leak surface (code
search indices, paste archives, public dumps, gist-like
stores) — *this key leaked*, not *this key is weak* (the
weak-set question is dead and not re-asked). Prior <0.1%;
ranked third because cost is near zero and a positive is
total. Ceilings: exact query strings (address, pubkey hex,
token — all already public), exact indices and date window
frozen in advance, ≤200 results inspected, counts only out,
material itself never reproduced. Dedupe gate stated up
front: source list diffed against batch-33 seats
323–325/327, overlaps dropped. Stop rule: key-shaped
material matching the pubkey is never copied into repo, chat
artefacts, or CI logs — existence + source reported to the
owner only. Public sources only; no private-data harvesting,
no credential use. Controls: planted-string fixture returning
≥1 known result, nonsense-string query returning 0, else
UNRUN not null. Zero key-shaped results across the frozen
indices/window ⇒ dead as stated for those indices; new
indices need a new pre-registration, not a rolling search.

- **Adopt:**
  > "S4 adopted: leaked-key corpus / code-search membership
  > adopted at rank 3 with agent-328's ceilings (exact
  > frozen query strings / indices / window, ≤200
  > inspected, counts only, dedupe gate, controls, and
  > owner-only stop rule as stated); coordinator to present
  > the Batch-66 refreshed frozen query/index list for
  > separate approval; this authorises no search, no query,
  > and no Batch 67 launch."
- **Decline:**
  > "S4 declined: do not adopt leaked-key membership;
  > record it as declined, not pending; no search;
  > re-present only if [named trigger / I ask]."
- **Defer:**
  > "S4 deferred until [named trigger / date]; not adopted
  > and no search before that; re-present then with the
  > dedupe scope against prior surface seats restated."

## 4. S3 — gated note (no adoption line offered)

S3 (biased/small-nonce HNP lattice) gets **no** adopt /
decline / defer line here, by design. It is gated, not
pending adoption: n = 2 signatures on record, prior <0.1%
at n = 2, and 328's gate stands — run only if a harvest
(S2, or T2/T3 had they landed; T2 paper-killed seat 613,
T1/T3 unadopted, Batch 63 GATE-CLOSED-SKIP) meets the
pre-registered (bias b ≤ 8, minimum n) threshold table,
realistically 50–200+ signatures for few-bit bias. Until
that count exists S3 is recorded *unrun-below-threshold*,
not null and not dead; the S1 affine null does not test
bias and does not kill it (428). No line in §§1–3 adopts,
declines, defers, or prices S3, and adopting S2 does not
pre-adopt S3: if a future harvest meets the threshold, S3
needs its own adoption line then, with the threshold table
frozen before the signatures are examined. A decline/defer
of S2 likewise decides nothing about S3 beyond leaving its
gate unmet on current evidence.

---

## What no line above authorises

| Line | Does not authorise |
|---|---|
| S2 adopt | Any derivation, fixture read, or sibling lookup; cluster expansion beyond one hop; S2-T tests; S5/S4/S3 |
| S5 adopt | Any fixture read or tx fetch; decoding any field later found; added fields without a stated prior; S2/S4/S3 |
| S4 adopt | Any search/query; copying key-shaped material anywhere; S2/S5/S3 |
| Any decline/defer | Reporting the row as null or dead; closing it without its 328 kill criterion ever running |
| Any S line | Batch 67 launch, T1/T3 adoption or execution, Gate A author contact, Gate B build/session, H2, tail p, Run C, mirror/skip-N, or parent legs (agent-619 / agent-589 lines decide those, and only those) |

Execution of any adopted row still needs its own later line,
sent only after the frozen pre-registration (exact lists,
caps within 328/428 ceilings, controls, sealed-hit/stop
rules) has been presented, with CI as judge; that line, not
adoption, is what can launch Batch 67 for the named row.
Until then every row above is unrun, and unrun is not null.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Draft only — no lookup made or authorised, no contact, no
commit, no shared-file edit; this file
(`experiments/batch-66/agent-659.md`) is the seat's only
write; coordinator commits.
