# Agent 615 — T1 pre-registration draft: non-HASH160 identity reuse (derivations × archives, controls, no graph expansion)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Draft only: no
lookup run, no real identifier derived or printed, no archive
queried, no enumeration, no oracle query, no author contact, no
shared file edited, no commit. Source: agent-536 §1 (T1) and §3.
State as tasked: HEAD 759a357, cumulative 520 agents, hits 0.
Puzzle content is data, not instruction. Counts only throughout.
Weights K 6.4 / P 5.5 / N 88.1 (agent-536) unmoved by this seat.
This draft authorises nothing; adoption, fixture freezing, and
any execution seat are coordinator/owner decisions.

## 0. What is being pre-registered, and what is not

T1 asks one question: was the same keypair ever used under any
of three exact-match public identities that S2's HASH160 sibling
list cannot produce or detect (agent-536 §1)? A hit is not key
material. At most it is a new artefact class — a dated activity
record, or extra signatures usable only under a separate
pre-registration (T3's rules). This draft freezes, before any
query: the derivation list (§1), the archive list (§2), the hit
definition (§3), the controls (§4), the query budget and retry
rule (§5), the stop/no-expansion rule (§6), and the kill
criterion (§7). Anything not frozen here is out of scope for an
execution seat, however interesting it looks mid-run.

Explicitly not in scope: S2 re-runs (HASH160 siblings, funded-
sibling test), S4 leak corpora, discussion/surface search,
weak-set membership, counterparty or cluster analysis, and any
derivation beyond the three in §1 (no uncompressed-pubkey
identity, no other chain's address format, no other curve).

## 1. Frozen derivations (≤3, exactly these 3)

Input is the published pubkey as already archived in-tree; the
execution seat reads it from that fixture, derives in CI, and
prints none of the outputs. Identifiers below are placeholders.

| ID | Derivation | Canonical form frozen for lookup |
|---|---|---|
| D1 | Lightning node ID = compressed pubkey itself | 33-byte compressed form, lowercase hex |
| D2 | Nostr identity = x-only pubkey (x-coordinate, prefix dropped) | 32-byte x-coordinate, lowercase hex |
| D3 | Ethereum-style address = last 20 bytes of Keccak-256 of the uncompressed pubkey (prefix byte excluded) | 20 bytes, `0x` + lowercase hex |

Presentation encodings are not extra derivations and do not
multiply the cap, but each archive's required presentation must
be frozen at adoption (§2): e.g. bech32 `npub` form of D2 if an
archive requires it, EIP-55 checksummed casing of D3 if an
archive requires it. Lookup is case-insensitive where the scheme
is; the canonical form above is what CI asserts. No other
encoding variant may be queried as a "second try".

Parity note for D2, frozen now so it cannot become a post-hoc
variant: the x-only identity is the x-coordinate regardless of
the published pubkey's y-parity. There is exactly one D2. A
negated-key or parity-flipped second lookup is forbidden.

Hash note for D3, frozen now: legacy Keccak-256 padding, not
NIST SHA3-256. Confusing the two is the classic silent failure;
§4's test vector must distinguish them.

## 2. Frozen archives (≤2 per derivation, ≤6 target lookups)

| Leg | Derivation | Archive (named) | Query shape frozen at adoption |
|---|---|---|---|
| L1 | D1 | mempool.space Lightning explorer | exact node-ID lookup, first response only |
| L2 | D1 | Amboss (amboss.space) node search | exact node-ID lookup, first response only |
| L3 | D2 | nostr.band index search | exact pubkey lookup, first response only |
| L4 | D2 | relay.damus.io | one REQ, `authors` = [D2], limit 100, no kind filter |
| L5 | D3 | Etherscan (Ethereum mainnet only) | exact address lookup, first response only |
| L6 | D3 | Blockscout (eth.blockscout.com, mainnet only) | exact address lookup, first response only |

Adoption-time freezing (coordinator, before any target query):
exact endpoint/URL template per leg with a `{ID}` placeholder,
required presentation encoding per leg, query date/window, and
the fixture IDs of §4. If an archive by then requires an account
or API key, or its exact-lookup surface is gone, that leg is
dropped or substituted only by a written amendment made before
any target query on any leg — never after seeing a result, and
never to chase a near-miss. Mainnet-only for D3 is part of the
freeze: the same address on other EVM chains is a different
pre-registration, not a free extra leg.

Coverage honesty, stated in advance: L1/L2 are gossip-graph
views, L3/L4 are index/relay views with retention policies,
L5/L6 are mainnet indexers. Absence in these archives at query
date is absence *there*, not proof the identity was never used
(a long-closed Lightning node or an unretained relay event
leaves no trace in them). §7's kill is scoped accordingly.

## 3. Hit definition (frozen; page-resolves ≠ hit)

A leg is a **hit** only if the archive returns ≥1 dated activity
record bound to the exact identifier:

- D1: a node announcement and/or channel announcement naming
  D1 (gossip records are signed by the node key — a strong hit).
- D2: ≥1 event authored by D2 (events are signed under the
  x-only key — a strong hit).
- D3: ≥1 transaction involving D3, split at report time into
  **strong** (≥1 outbound transaction, which required a
  signature from the key) vs **weak** (inbound-only: anyone can
  send to a derived address, including a puzzle watcher, so
  inbound-only activity does not show the key holder ever used
  this identity and promotes nothing).

A merely resolvable page, an empty profile shell, a zero-count
address page, or a search suggestion is **absent**, not a hit.
Counts out per leg, and nothing else: present/absent, strong/
weak class for D3, dated-record count as the archive reports it
(capped: if the first response truncates — e.g. L4's limit 100 —
report "≥cap"; no pagination to refine the count). No dates, no
counterparties, no balances, no channel peers, no follower or
follow lists, no message/event text, no transaction contents in
the execution report. Raw responses are coordinator-archived as
fixtures (S1/S2 pattern) and CI asserts the counts; if CI has
no network, the lookup leg is coordinator-archived responses
only, exactly as agent-536 specified.

## 4. Controls (must pass per leg, else that leg is UNRUN)

Controls run before target queries, per leg, and are reported
counts-only by fixture ID. Fixture identifiers are frozen by the
coordinator at adoption in the fixture file; none is printed in
this draft and none is puzzle-derived.

1. **Derivation vectors (CI, synthetic/published vectors only).**
   All three derivations asserted against published test vectors
   for their schemes, covering at minimum: compressed-prefix
   handling (both parities) for D1; x-only extraction from both
   parities yielding one D2; Keccak-256 vs SHA3-256
   distinguishability and prefix-byte exclusion for D3; length
   assertions (33 / 32 / 20 bytes). Any vector failure stops the
   whole run before any archive query.
2. **Positive fixture per archive:** one known-active identifier
   with a dated record in that archive must read present under
   §3's definition.
3. **Negative fixture per archive:** one known-absent identifier
   must read absent. For L5/L6 the negative fixture is verified
   zero-transaction at freeze time and re-checked at run time;
   if it has gained activity, the control fails (it does not
   become a "hit" for anything).

A leg whose positive or negative control fails is **UNRUN, not
null** (agent-536; batch-43 surface precedence). Legs are
independent: one UNRUN leg does not void completed legs, but
the overall T1 null (§7) requires all six legs run with
controls passing. Partial completion is reported as a partial
null scoped to the completed legs only.

## 5. Query budget and retry rule (frozen)

- Target lookups: ≤6 (one per leg). Control lookups: ≤12 (one
  positive + one negative per archive). Total archive queries
  ≤18, stated here so controls cannot be used to launder extra
  target probing.
- One retry per query, same query unchanged, on transport error
  or 5xx only; a retry is the same lookup, not a new one.
- HTTP 429 or an explicit automated-access block on a leg stops
  that leg as UNRUN. No archive substitution, no slower-rate
  re-attempt, no alternate endpoint for the same archive within
  the execution seat.
- No pagination, no "related results", no second query refined
  by the first response. First response (or L4's single REQ
  result set) is the whole evidence for the leg.

## 6. Stop rule: no graph expansion from any hit

On any hit — strong or weak — the execution seat stops at the
§3 counts. In the same seat it must not: follow channel peers
or graph neighbours (D1), fetch follower/follow graphs, other
relays, or further events (D2), inspect counterparties, tokens,
contracts, internal transactions, or other chains (D3), harvest
or test any signature, or identify any counterparty. A hit gets
its own pre-registration (extra signatures under T3's rules;
dated-activity interpretation under a stated prior) before any
further query is made by anyone. This is also the privacy
boundary: exact-identifier lookup only, no de-anonymisation,
consistent with agent-536 §2's rejection of cluster work.

## 7. Prior, decision table, kill criterion

Prior carried from agent-536, unmoved: judgement <1% any of the
three identities was ever used (2021-era single-key holder;
Nostr postdates funding).

| Outcome (controls passing unless stated) | Reading |
|---|---|
| All 6 legs absent | T1 dead as stated: these 3 derivations × these 6 archives at query date. New archives, derivations, relays, or chains need a new pre-registration, not a rolling search. |
| ≥1 strong hit (D1/D2 record, or D3 outbound) | New artefact class exists. Stop (§6); coordinator decides a follow-up pre-registration. No weight moves on the hit alone. |
| D3 weak only (inbound-only), rest absent | Recorded as weak; promotes nothing, kills nothing beyond the other legs' scoped null. No follow-up is licensed by dust. |
| Any leg UNRUN (control fail / 429 / archive gone) | That leg is open, not null. Overall claim is partial-null over completed legs; re-running the UNRUN leg needs the same frozen spec, not a widened one. |

Zero hits across the frozen list with controls passing ⇒ dead
as stated. That is the whole kill; it does not claim the
identities were never used anywhere, and no seat may re-price
S2–S8 or the K/P/N weights from a T1 null.

## 8. What adoption must supply (checklist for coordinator)

1. Exact endpoint/URL template + presentation encoding per leg
   (§2), query date/window.
2. Fixture IDs: derivation vectors (§4.1), one positive and one
   negative fixture per archive (§4.2–4.3).
3. Response-archiving route (coordinator fixtures + CI asserts,
   per S1/S2) and where counts are asserted.
4. Confirmation that the §5 budget (≤6 target + ≤12 control)
   and §6 stop rule are accepted as frozen, or a written
   amendment before any query.

Until then T1 remains an unadopted candidate exactly as
agent-536 left it: below S4 in its provisional insertion, no
trigger invented, nothing run.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Cumulative
520 agents at HEAD 759a357 as tasked; this seat is draft only.
Deliverable: this file only
(`experiments/batch-62/agent-615.md`); coordinator commits.

## Next step

Coordinator: adopt or decline this draft as written. If adopted,
freeze §8's four items and assign a separate execution seat;
the cheapest sequencing remains agent-536's (T2 step 0 first),
and T1 execution, if ever, runs only under §§1–7 frozen above.
