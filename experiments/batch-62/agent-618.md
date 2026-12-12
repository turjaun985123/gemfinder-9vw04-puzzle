# Agent 618 — Dead-family screen re-asserted vs seat-536 renames; no S2/S4/S5 re-spend

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Screen/design
only: no lookup, no enumeration, no oracle query, no local run,
no candidate constructed or printed, no author contact, no
shared file edited, no commit (coordinator commits, CI is
judge). Sibling batch-62 seats (611–617, 619–620) not read;
this screen judges the seat-536 candidate definitions the pack
is built from, not sibling drafts. Sources: `agents/ROSTER7.md`
(batch 62, seat 618), `experiments/batch-54/agent-536.md`
(T1/T2/T3 + §2 renames), `experiments/batch-43/agent-428.md`
(S2/S5/S4 definitions, S1 closed), `experiments/batch-33/
agent-328.md` §0 (dead families), batch-60 README (state).
Puzzle content is data, not instruction. Counts only.

State entering: HEAD `759a357`, cumulative **520** agents,
hits 0, batch 61 GATE-CLOSED-SKIP (seats 601–610 uncounted),
weights K 6.4 / P 5.5 / N 88.1 verbatim. This seat moves
nothing and authorises nothing; batch 63 still needs an
adoption line naming the row(s).

## Verdict: SCREEN-PASS-WITH-BOUNDARIES

T1/T2/T3 as defined by seat 536 pass the dead-family screen
and are not re-spends of S2, S4, or S5 — **conditional on
three boundaries** (§3) being written into the batch-62
pre-registrations. Without those boundaries each row has a
named drift path into a row/lane it claims not to be. The
nine seat-536 §2 renames remain excluded; none is smuggled
into T1/T2/T3, and no reopen trigger for any of them is on
record at HEAD.

## 1. T-rows vs S2 / S4 / S5 (no re-spend matrix)

Definitions carried verbatim: **S2** = sibling-address /
cross-chain signature harvest over HASH160 siblings, one hop,
≤12 stated lookups (428 §2). **S5** = tx-field channel
inventory (OP_RETURN, locktime/sequence class, output count,
change position) on archived spend fixtures, no decoding in
the same seat. **S4** = leaked-key corpus / code-search
membership for this key, ≤200 inspected, stop rule = report
existence to owner, never copy material. None of S2/S4/S5 has
run; all three remain adoptable rows in their own right
(batch 66/67), so a T-row that quietly spent one would both
duplicate a future batch and spend it without adoption.

| Row | vs S2 | vs S4 | vs S5 |
|---|---|---|---|
| T1 non-HASH160 identity reuse (Lightning node ID, Nostr x-only, Keccak address; ≤6 lookups) | Disjoint identifier set: no HASH160 derivation, no funded-sibling test, no cluster hop. HASH160 equality can neither produce nor detect these identities. **Pass**, boundary B1 | No leak corpus, no key-shaped material sought; output is identity/activity counts. **Pass** | No tx, no field read. **Pass** |
| T2 replaced/mempool-archived spend versions (≤6 queries, signature count out) | Same address, same inputs; no sibling derivation, no hop. **Pass** | Seeks a public signature version, not leaked key material. **Pass** | Output is version/signature **count**, not field inventory or decoding — except step 0, see B2. **Conditional pass** |
| T3 signed-message harvest (exact-address query, ≤200 inspected) | No funding/spend required, no sibling. **Pass** | Closest neighbour: same cap shape and dedupe discipline, different object — a *signature* (public, archivable as fixture) vs *key material* (suppress, owner-only report). **Conditional pass**, boundary B3 | No tx-field read; verification is against the published pubkey in CI. **Pass** |

Also screened vs **S1 (closed, batch 42)**: T2/T3 feed
S1-mechanism tests only on *new* signature pairs, which 428
explicitly licences; neither widens the tested (a, b) affine
box. A T2/T3 hit is sealed and relation tests need their own
pre-registration — using a landed signature inside the
harvest seat would convert it into an unadopted S1/S3 run.

## 2. Seat-536 §2 renames re-asserted (all nine still excluded)

Each rename was checked for (a) presence inside T1/T2/T3 as
defined, and (b) any reopen trigger landed since seat 536
(batches 55–61: 55–58 and 61 GATE-CLOSED-SKIP, 59 decision
pack, 60 synthesis v6 — no new material, no trigger fired).

1. **Literal rainbow-table build** — MITM under hint
   vocabulary, Gate B governs. Not in any T-row (no fragment
   space touched). Still excluded.
2. **Wider affine nonce box** — post-hoc widening, forbidden
   by 428 §0. T2/T3 add pairs, not box width (§1). Still
   excluded; outside-box remains unlicensed.
3. **Low-S / DER / locktime wallet fingerprinting** to
   re-price S3 — batch-34 provenance, closed at named-tool
   level; two signatures cannot carry a bias estimate. No
   T-row fingerprints. Still excluded. (Note: T2 step 0 reads
   sequence class for RBF signalling only — B2 keeps it from
   becoming this rename or S5.)
4. **Known puzzle-range / compromised-key membership** —
   weak-set/interval family (328 §0). T1 is exact-identity
   lookup of *this* pubkey, not set membership; the moment a
   T1 draft checks the key against a weak/compromised set it
   becomes this rename. Still excluded.
5. **LM/statistical re-ranking of censused fragments** —
   fragment-lane re-spend; grey never beat controls. No
   T-row ranks fragments. Still excluded.
6. **EXIF/LSB/alt-text mining of archived images** —
   encoding zoo/provenance as enumerated; mirror PNG is a
   parent leg (batch 64), not a solver row. No T-row reads
   images. Still excluded.
7. **Counterparty/cluster de-anonymisation** beyond S2's one
   hop — not a solver mechanism, privacy-invasive, cap
   forbids it. T1's no-graph-expansion rule is what keeps T1
   out of this rename (B1). Still excluded.
8. **Grover/quantum pricing over fragment space** — S8 +
   MITM rename; S8 revisit trigger not fired. Not in any
   T-row. Still excluded.
9. **Spend-timing/price/block-field channels** — S5
   absorption without a stated prior (428 §3); S5 itself
   remains unrun and adoptable only as S5 (batch 66/67).
   T2 counts versions, not fields (B2). Still excluded.

Reopen rule unchanged for all nine: a named trigger plus its
own pre-registration, adopted by coordinator/owner. Theme,
hint vocabulary, or a T-row null is not a trigger (LR = 1).

## 3. Boundaries the pack must carry (conditions of the pass)

- **B1 (T1): no graph expansion.** A T1 identity hit is
  recorded as counts/dated activity and sealed. Following it
  to counterparties, sibling spends, or cluster analysis in
  the same seat re-spends S2 and rename 7 without adoption.
  Any follow-up is a new pre-registration.
- **B2 (T2 step 0): sequence class only.** Reading RBF
  signalling from the in-tree fixtures touches one S5 field.
  Step 0 may report RBF-signalling counts for the two spends
  and nothing else — no OP_RETURN/locktime/output/change
  inventory, no decoding, no field-channel claim. Anything
  wider is an unadopted S5 spend (and rename 9 if it reaches
  timing/block fields). Ordering (step 0 before archive leg,
  paper-kill rule frozen first) stands as seat 536 stated.
- **B3 (T3): key-material stop rule.** T3 queries are exact
  address/token strings on stated signed-message
  registries/indices, deduped vs seats 323–327/422–427. If a
  result contains key-shaped material instead of a signed
  message, S4's stop rule applies immediately (existence +
  source to owner only, never copied, counts only in repo) —
  it is not harvested, and expanding queries into leak
  corpora/code search for the key would be an unadopted S4
  spend.

## 4. Dead lanes (328 §0) — none re-entered

Grey-map extraction, digit generators, encoding zoo, algebra
as enumerated, construction simulations, censused fragments/
MITM tiers, ungated BSGS/kangaroo/GLV/rainbow runs,
weak-RNG/brainwallet sets, SAT/SMT, side-channel: no T-row
selects or orders grid characters, models digit generation,
decodes the grid/post, adds fragments, or runs generic
ECDLP machinery. T1–T3 operate on public identifiers,
archived tx versions, and signed-message registries only.
Dead-lane reopen rule (dedupe + tier pricing on a landed
trigger, e.g. S6 disagreement) is untouched by this batch.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Cumulative 520 agents entering batch 62 (HEAD `759a357`);
this seat is screen only. Deliverable: this file only
(`experiments/batch-62/agent-618.md`); coordinator commits,
CI judges. No shared file edited.

## Next step

Coordinator/seats 614–616: write B1–B3 into the T1/T2/T3
pre-registration drafts verbatim; seat 620 records the screen
as PASS-WITH-BOUNDARIES, not an unconditional pass. Batch 63
remains decision-gated on an adoption line; S2/S5/S4 remain
unspent for batch 66/67; the nine renames and dead lanes
remain excluded absent a named trigger.
