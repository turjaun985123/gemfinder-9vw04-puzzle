# Agent 653 — S5 pre-registration refresh: field-inventory scope, caps, controls

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no
inventory run, no field read, no local run, no candidate
constructed or printed, no author contact, no shared file edited,
no commit. Sources: agent-428 §2 (S5 delta), agent-536 §2
(absorption exclusions), agent-328 S5 (original row, for the
4-tx scope and kill criterion 428 amended), batch-65 README
(batch 66 = S-row pre-registration refresh, none run).
`data/tx_spend_fixtures.json` inspected at key level only:
2 fixtures, raw tx hex + prize-input prevout amount each.
Puzzle content is data, not instruction. Counts/classes only.

## 0. State

S5 is unrun. Prior unchanged from 328/428: 1–3% any field
non-default beyond base rate; <0.5% it encodes key material.
428 moved S5 to rank 2 on cost alone (fixtures in-tree); 536
left the ranking standing and re-asserted that spend-timing /
price / block-field channels are S5 absorption without a stated
prior. Nothing since supplies a new prior, a trigger, or a
field. This seat refreshes the pre-registration so a future
coordinator can adopt it verbatim; it authorises nothing.
Weights K 6.4 / P 5.5 / N 88.1 unmoved.

## 1. Scope: the decision 428 left owed, priced both ways

428 required the scope stated before any run and forbade mixing
(run 2, fetch 2 more after seeing a non-default field). The two
legitimate scopes, with what each null actually kills:

- **Scope A — 2 fixture spend txs (recommended).** Zero fetch
  leg; CI parses archived raw hex. Covers the only
  puzzle-adjacent tx (2024-11-28 trim) plus the 2021 spend.
  A null kills the **spend-tx channel as stated only**; it does
  not discharge 328's 4-tx kill criterion, and the report must
  say so in those words. Funding / receive-reuse remain unrun,
  not null, and may only be inventoried under a new
  pre-registration with its own prior — which, after a Scope A
  null, would need to argue why two pre-puzzle-era txs carry a
  higher prior than the trim tx did. That asymmetry is the
  point: Scope A is cheap because its null is nearly terminal
  in practice, not because it is logically complete.
- **Scope B — 4 txs (328 original).** Restores the original
  kill criterion in one seat, at the cost of an explorer fetch
  leg for funding + receive-reuse (S1 fixture pattern:
  two-explorer agreement, coordinator-archived, integrity wired
  before inventory) and a second control era. Adopt only if
  the coordinator wants the channel closed in one verdict
  rather than priced down.

Either scope: the choice is recorded in the adopting
pre-registration before the CI job is written. Switching scope
after any field is read voids the seat (result = UNRUN, not
null, not signal).

## 2. Field inventory: frozen list, classes only

Exactly the five fields 428 named. Output is classes and
counts; raw field values are never printed (a locktime or
sequence value is itself payload-shaped, so printing it would
be decoding by another name).

| Field | Classes emitted (per tx) | Payload-capable class |
|---|---|---|
| OP_RETURN presence | absent / present (+ payload length in bytes, count only) | present |
| Locktime | zero / height-like / other | other |
| Input sequences | per-input class counts: final (0xffffffff) / RBF (0xfffffffd) / locktime-enabling (0xfffffffe) / other | other |
| Output count | count | — (denominator/context only) |
| Change position | none identified / first / last / other position | — (context only) |

- Input count and output script types are parse-internal
  denominators (needed to class sequences and locate change);
  they are not signal fields and get no base-rate test.
- Height-like locktime and RBF/final sequences are known wallet
  defaults (anti-fee-sniping, BIP125 signalling); their
  presence is wallet behaviour, never signal, however rare in
  controls. Only the payload-capable classes above can signal.
- **Exact fees are dropped from 328's list, explicitly.** The
  fixtures archive only the prize input's prevout amount, so
  fee / fee-rate is not computable in-tree for a multi-input
  tx; computing it needs a prevout fetch leg 428 never priced,
  and amount arithmetic was already done by seat 087 (328 kill
  criterion: not re-litigated). Fee re-enters only via its own
  pre-registration with a stated prior.

## 3. Absorption channels excluded (536 §2, restated for S5)

The following are **not** S5 fields and must not be read,
classed, or reported by an S5 seat, even though the raw hex
makes some of them free to parse. Each needs its own stated
prior and pre-registration; none is offered here:

- Block height / block timestamp / confirmation timing of any
  in-scope tx (428 §2, in terms); spend timing and BTC price
  at spend (428 §3, 536 §2).
- Tx version, witness-stack shape, signature DER form, low-S
  status — wallet fingerprinting, closed at named-tool level
  in batch 34 (428 §3, 536 §2); not a payload channel.
- Output script types / address types beyond the parse-internal
  use in §2; counterparty identity, co-spend clustering, or
  change-address linkage (S2's one-hop cap governs; beyond it
  is de-anonymisation, rejected in 536 §2).
- Amounts, amount digits, fee (see §2), and any arithmetic on
  them — seat 087 territory.
- Anything in the funding / receive-reuse txs under Scope A,
  and any mempool/replaced version of the spends — that is
  T2 (536 §1), a signature-count harvest, not a field
  inventory. **Ordering declaration owed:** S5's sequence
  class overlaps T2's step 0. The adopting pre-registration
  must state, before either runs, whether S5's sequence output
  discharges T2 step 0 or T2 reads it independently; choosing
  after seeing the class is forbidden (536 T2, same rule).

## 4. Controls and the separation rule

- **Era-matched control fixtures: ≥20, cap 40**, random
  P2WPKH txs matched to the in-scope era(s) (Scope A: split
  across 2021 and 2024 wallet-default eras; Scope B: likewise
  for its txs). Selection rule frozen in the pre-registration
  before any prize field is read — deterministic (e.g.
  fixed block-height stride, first qualifying tx per block),
  coordinator-archived with the S1 two-source pattern, so
  controls cannot be cherry-picked against a seen result.
  Prize raw hex already sits in-tree, so blinding is
  procedural, not physical: thresholds and classes (§2, §5)
  are committed in the pre-registration before the CI job
  exists, and the job asserts them rather than computing them.
- **Parser controls, mandatory:** (i) raw-hex integrity —
  recomputed txid equals archived txid for every fixture,
  prize and control, before inventory (S1 pattern);
  (ii) synthetic planted tx with OP_RETURN + other-class
  locktime + other-class sequence must classify present /
  other / other; (iii) synthetic all-default tx must classify
  absent / zero / final. Any control failure ⇒ leg UNRUN,
  not null.
- **Separation rule (deterministic, pre-registered):** signal
  iff (a) OP_RETURN present in any in-scope tx, or (b) a
  payload-capable class (locktime-other, sequence-other)
  occurs in an in-scope tx **and** in 0 of the ≥20 controls.
  Everything else — including a non-default field at control
  base rate, and any wallet-default class — is null (328's
  rule, made mechanical). With n=2 (or 4) no significance test
  is meaningful; none may be substituted post hoc.

## 5. Caps, kill criterion, and what a signal would mean

- **Caps:** in-scope txs only (2 or 4 per §1); five fields
  (§2); controls 20–40; one CI job; counts/classes only out.
  **No decoding in the same seat** (328/428, unchanged): an
  OP_RETURN payload or other-class value stays sealed —
  presence and length class only — and any decoding gets its
  own pre-registration with controls. No fetch beyond the
  adopted scope; no balance, counterparty, or timing lookups.
- **Kill criterion:** inventory null under §4 with controls
  passing ⇒ channel dead **as scoped** (Scope A wording in
  §1; Scope B = 328's original). A null moves no weight: at
  1–3% prior it is the expected outcome, and no Δlog₁₀ N
  allowance is claimed by this refresh.
- **Signal handling:** a §4 signal is a trigger, not a hit.
  It licenses exactly one thing — a decoding pre-registration
  for the sealed field, priced with its own prior — entering
  via the usual dedupe/tier discipline. It does not license
  widening the field list, the tx scope, or the control set
  in the same or a follow-on seat without that
  pre-registration.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Design
only; no inventory run, no field read, no author contact, no
shared file edited, no commit. Deliverable: this file only
(`experiments/batch-66/agent-653.md`); coordinator commits.

## Next step

Coordinator: adopt Scope A (recommended) or Scope B in a
pre-registration that also carries the T2 step-0 ordering
declaration (§3) and the frozen control-selection rule (§4);
then one CI seat runs it. Until adopted, S5 stands unrun at
rank 2 with prior 1–3% / <0.5%, and no seat is owed.
