# Seat 390 — Decision-pack synthesis template (pre-registered)

**Status: PRE-REGISTERED. Written before reading any sibling batch-39 file.
Inputs: batch-37 README, batch-38 README only. Candidates checked 0, hits 0,
NOT SOLVED. No contact made or authorised by this seat. Counts only.**

This file fixes, in advance, the shape of the batch-39 decision pack: what
leads it, which verdict words it may use, and the exact one-line decisions
the owner can give. The synthesis seat fills the placeholders; it does not
invent new verdicts, new gates, or new options at fill time.

## 1. Lead: both gate states, first, always

The decision pack opens with this table, before any batch-39 result. A pack
that leads with results and buries the gates is non-conforming.

| Gate | State at pack time | What has NOT happened | What changes it |
|---|---|---|---|
| **A — Author ask** | **UNAPPROVED** | No ask drafted for sending, none sent, no contact of any kind | Owner one-line approval naming Gate A (§5); silence or ambiguity = still unapproved |
| **B — MITM / Run A** | **NO-GO** | Run A NOT STARTED, solver UNBUILT, nothing run on any machine | Owner one-line approval naming Gate B (§5); pricing/finalising is not approval |

Gate facts carried verbatim from batch-37/38, to be re-asserted unchanged
unless a batch-39 seat measured otherwise (with truncated=0):

- Gate B measured basis: Run A L=36, F=169, tier12=66, distinct=1586,
  truncated=0, p=2..9 ungated. Run B/C tier table TIER-TABLE-FINALISED
  (batch-37, CI 48933814407 GREEN) — **priceable only, no run authorised**.
  R2 L41–44 empty-by-supply (measured zero, not UNSET).
- Gate A basis: asking the author has been recommended and remains
  unanswered; no author contact without explicit owner approval.
- Weights verbatim, no movement: K 6.4 / P 5.5 / N 88.1 (batch-38).
- Cumulative at last close: 380 agents, candidates 0 in batch-38, hits 0,
  NOT SOLVED (batch-38, CI 48934367398 GREEN).
- Open items carried into the pack, named, not silently dropped: S1
  fixtures (`data/tx_spend_fixtures.json` owed), mirror PNG, promise
  source, HINTS row12 source, census-gate fix, exit-code 209-vs-210
  ruling, batch-29 count correction.

## 2. Invariants the synthesis must not break

1. **Priceable ≠ authorised ≠ built ≠ run.** Four different states; the
   pack names exactly one per run (A/B/C) and never upgrades by implication.
2. **Deferred ≠ closed ≠ unranked ≠ empty** (batch-37 seat 369). A subset
   null carries its deferred count in its first sentence.
3. **Gross ≠ unique.** Gross 660,133 is workload only; no unique total
   exists (batch-38 seats 373–374). Never present a summed unique count.
4. **Truncated > 0 blocks closure.** Any seat count with truncated>0 is
   reported as a lower bound / incomplete, never as a null or a final.
5. **Measured zero ≠ UNSET.** Empty-by-supply (R2) is a result; an unfilled
   cell is UNSET. Estimated cells are forbidden (batch-37 seat 361).
6. **No weight movement** without a measured, truncated=0 basis stated in
   the pack; otherwise K 6.4 / P 5.5 / N 88.1 verbatim.
7. **Counts only.** No candidate strings, keys, or fragments in the pack.
   A hit, if one ever occurs, is reported as a count and routed to the
   owner privately — never printed.
8. **Silence is not approval.** Either gate changes only on an explicit
   owner line naming that gate (§5).

## 3. Verdict vocabulary (controlled list)

The pack uses only these tokens. New tokens require a pre-registration
amendment, not synthesis-time invention.

### 3.1 Gate verdicts (exactly one per gate, in the lead table)

| Token | Meaning |
|---|---|
| `GATE-A-UNAPPROVED` | No approval on record; no contact. Default until owner line. |
| `GATE-A-DRAFT-ONLY` | Owner approved drafting for review; sending still forbidden. |
| `GATE-A-APPROVED-SEND` | Owner approved sending an exact, quoted text. |
| `GATE-A-DECLINED` | Owner closed the ask; do not re-propose without new evidence. |
| `GATE-B-NO-GO` | No build, no run. Default until owner line. |
| `GATE-B-BUILD-ONLY` | Solver may be built and costed; running it still forbidden. |
| `GATE-B-RUN-APPROVED` | Named run (A/B/C), named machine, named caps approved. |
| `GATE-B-PRICE-ONLY` | Further pricing/measurement approved; build/run forbidden. |

### 3.2 Batch verdicts (exactly one per batch, by precedence in §4)

| Token | Meaning |
|---|---|
| `DECISION-PACK-READY` | Both gates stated, options priced/stated, owner line is the only blocker. |
| `MAINT-OPEN-ITEMS` | Maintenance progressed; named open items remain (batch-38 precedent). |
| `TIER-TABLE-FINALISED` | Measured tier cells complete, truncated=0; priceable only (batch-37 precedent). |
| `BLOCKED-ON-OWNER` | Next step is an owner decision, not agent work. |
| `BLOCKED-ON-FIXTURE` | Next step needs an external fixture/source fetch (e.g. S1). |
| `INCOMPLETE-TRUNCATED` | Some count truncated>0; no closure claim may be made. |
| `NOT-SOLVED` | Standing result line; accompanies every batch verdict until a verified hit. |

### 3.3 Seat/result verdicts (per seat or per lane)

| Token | Meaning |
|---|---|
| `NULL` | Ran to completion, truncated=0, nothing found. A real result. |
| `EMPTY-AS-RESULT` | Zero qualifiers/supply, truncated=0, zero cost (R2, R4 precedent). |
| `DEFERRED` | Explicitly postponed with reason code and count (seat-369 ledger). |
| `UNRUN` | Designed, never executed. Never reported as null. |
| `CONDITIONAL` | Valid only under a named assumption/gate. Assumption stated inline. |
| `LOWER-BOUND` | Count is a floor (truncation or qualifier route), e.g. `QUALIFIERS_LOWER_BOUND`. |
| `UNSET` | Cell not yet measured. Never filled with an estimate. |
| `PRICEABLE-ONLY` | Cost known; execution not authorised. |

Forbidden phrasings: "essentially closed", "ready to run" (for an unbuilt
solver), "approved" without naming the gate, "unique candidates" for a
gross sum, "null" for an unrun or truncated lane.

## 4. Verdict precedence (synthesis applies top-down, first match wins)

1. **Integrity**: any contact made, candidate printed, or count fabricated
   → pack leads with the breach; no other verdict until owner rules.
2. **Truncation**: any load-bearing count truncated>0 →
   `INCOMPLETE-TRUNCATED`; gate states still lead, unchanged.
3. **Gate change**: a gate token other than the defaults appears only if
   an owner line (§5) is quoted verbatim in the pack.
4. **Blocker**: if the only next step is the owner's → `BLOCKED-ON-OWNER`;
   if it is an external fixture → `BLOCKED-ON-FIXTURE`.
5. **Open items**: named maintenance items remain → `MAINT-OPEN-ITEMS`.
6. **Ready**: both gates stated with priced options and no other blocker
   → `DECISION-PACK-READY`.
7. `NOT-SOLVED` is appended in all cases short of a verified hit.

## 5. Owner one-line decision options

Each option is copyable as a single line. One line moves one gate, unless
it names both. Anything else — silence, "ok", "continue" — moves neither
gate; agent work continues only inside already-authorised scope.

**Gate A — author ask**

- `Gate A: draft only — write the author ask for my review, do not send.`
- `Gate A: send approved — send exactly this text: "<owner-supplied text>".`
- `Gate A: declined — no author contact; do not re-propose.`
- `Gate A: defer — revisit after <named event/batch>.`

**Gate B — MITM / runs**

- `Gate B: NO-GO held — no solver build, no run.`
- `Gate B: build only — build and cost the Run A solver, do not run it.`
- `Gate B: run approved — Run A (L=36) on my PC, caps <owner-set caps>.`
- `Gate B: price only — price Run B/C further, no build, no run.`

**Whole-programme**

- `Maintenance only — close the named open items, gates unchanged.`
- `Park it — stop batches until I say resume.`
- `Both gates: <Gate A line> + <Gate B line>.`

Routing on receipt: draft-only → next batch drafts, sending remains
forbidden; send-approved → send verbatim, report delivery as a count of
messages (1) with no candidate content; build-only → solver work scoped
to build+cost report, run remains NO-GO; run-approved → run exactly the
named run/machine/caps, any expansion needs a new line; declined/park →
record verbatim in the next README and stop proposing that path.

## 6. Fill-in template for the synthesis seat

```markdown
# Batch 39 — Decision pack (seats 381–390)

**Gate A — Author ask: GATE-A-UNAPPROVED.** No contact made.
**Gate B — MITM / Run A: GATE-B-NO-GO.** NOT STARTED, solver UNBUILT,
priceable only.
**Batch verdict: <token by §4 precedence>. Candidates checked <n>,
hits <n>, NOT SOLVED. Weights K 6.4 / P 5.5 / N 88.1 <verbatim|moved: basis>.**

## What changed this batch
- <seat>: <one line; counts only; truncated=<n>; seat verdict token>

## What did not change
- Gate A / Gate B states, Run A/B/C authorisation, weights, open items
  carried: <list, each still open or closed-with-evidence>

## Counts reconciliation
- Gross workload <n> (workload only, no unique total); deferred <n>
  by reason code; truncated seats: <none|list>.

## Owner decision (one line, §5)
- <repeat the applicable options verbatim; recommend at most one,
  labelled RECOMMENDATION, with its cost/risk in one sentence>
```

Checklist before the pack ships: gates lead (§1) ☐ · every verdict token
from §3 ☐ · precedence applied (§4) ☐ · deferred counts in first sentence
of any subset null ☐ · no estimated cells, UNSET where unmeasured ☐ ·
gross never called unique ☐ · open items named, none dropped ☐ · options
verbatim from §5 ☐ · candidates/hits stated as counts ☐.

## 7. This seat

Seat 390 only: template pre-registered from batch-37/38 READMEs; no
sibling batch-39 file read; no contact; candidates checked 0, hits 0,
NOT SOLVED. Gate A remains UNAPPROVED, Gate B remains NO-GO, until an
owner one-line decision says otherwise.
