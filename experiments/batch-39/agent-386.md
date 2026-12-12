# Agent 386 — Response-classification pre-registration: any author answer → trigger → LR cap

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Desk
pre-registration only: no author contact, no search, no script,
no candidate constructed or checked, no shared file edited, no
commit from this seat. Sources read: batch-31 agent-302
(statement taxonomy), batch-31 agent-303 (LR + routing rules),
batch-35 README (hint-contradiction formalisation), batch-36
README (construction-direction discriminators), `agents/ROSTER4.md`
Batch 39 roster (seats 381–390).

This file is frozen **before** any author answer exists or is read.
It covers every channel by which author material could arrive:
a reply to the approval-gated Decision A ask (seats 381–385
questions), the promised breakdown post, an unsolicited post or
reply, or a partial answer to any of these. The channel confers
no premium and no penalty: identical content is classified
identically however it arrives. If a coder has already seen an
answer's content before applying this file, that fact is disclosed
in the intake table; the rules still apply verbatim, amendments
are versioned and dated, and no amendment is ever applied
retroactively to upgrade a class, grade, or LR (agent-302 rule).

Seat 386 does not re-price. LR ceilings, flip bars, and the capped
Δ are inherited from agent-303 and are not re-derived here:
entering weights **K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%**; flip bars
LR ≥ 20 (K over N) and LR ≥ 30 (P over N); **no uncorroborated
author statement alone clears either bar** (303 §2–§3; batch-36
seat 358: no statement-type observable reaches N's price — only a
control-beating corroborating test or a hit can). A parameter-
bearing answer is a flip *instrument* because it authorises the
bounded test that can flip, never a flip by assertion.

## 1. Answer-level classes (exactly one per answer event)

Classification is two-level. First the **answer event** gets one
class below. Then its content is split into statements and coded
under agent-302 (primary class `OP`/`RK`/`TH`/`TL`/`TG`/`GS`,
actionability grade A/B/C, quote-or-theme). The event class sets
the handling; the statement codes set the LR within the caps of
§2. Secondary tags carry no LR and no trigger.

| Code | Answer class | Definition |
|---|---|---|
| `ANS-SILENCE` | Silence / non-response | No author material by whatever observation deadline seat 387 sets; includes undelivered, wrong channel, inactive account, read/seen receipts, "online" status. |
| `ANS-ACK` | Acknowledgement / theme only | Thanks, closeness, recap, imagery, promises, engagement, restated known hints — every statement `TH`/C. |
| `ANS-PARTIAL` | Partial answer | Answers some asked slots, or supplies some axis values, with named slots left open; or answers a different question than the one asked. |
| `ANS-EVASIVE` | Evasive answer | Responds without addressing the asked slot: topic change, immuniser ("not at face value"), closeness, joke/GIF, counter-question. No explicit refusal. |
| `ANS-REFUSAL` | Explicit refusal | States they will not answer / will not provide the worked example / asks not to be contacted. Words, not inference. |
| `ANS-PARAM` | Parameter-bearing answer | ≥1 statement grade A: sourced slot value(s) enough to pre-register a bounded test, or a named trigger met (303 §2). |
| `ANS-EXAMPLE` | Worked (dummy) example | Toy-pool worked example pinning down the slots it actually exercises, listed one by one (302 §3). |
| `ANS-RIVAL` | Rival-killing only | No grade-A statement; ≥1 `RK-NEW` against a live rival. |
| `ANS-CONTRA` | Contradiction / retraction | Contradicts a prior ledger record, contradicts itself on the same slot, or retracts a prior hint. May co-occur with other content; the contradicted slot is handled by §4. |
| `ANS-CLAIM` | Claimed solve / key material | Any source purports to print a key/WIF/solution, or prize movement is observed. Not classified. |
| `ANS-UNVERIFIED` | Unauthenticated material | Second-hand quote, screenshot without primary capture, account not established as the author's, impersonation possible. |

Precedence when several fit, for handling only: `ANS-CLAIM` >
`ANS-UNVERIFIED` > `ANS-PARAM`/`ANS-EXAMPLE` > `ANS-CONTRA` >
`ANS-RIVAL` > `ANS-PARTIAL` > `ANS-REFUSAL` > `ANS-EVASIVE` >
`ANS-ACK` > `ANS-SILENCE`. Precedence never raises an LR: a
partial answer containing one grade-A statement is `ANS-PARAM`
for routing, and its unanswered slots remain unanswered (§4).

## 2. Trigger → LR cap table (ceilings, not entitlements)

Every LR quoted at intake states numerator hypothesis,
denominator hypothesis with alternatives named (including N where
N is the claim), judgement-vs-measured label, and a sensitivity
range (303 §1). An LR with no named alternatives is recorded as
LR = 1 until supplied. A p-value is not an LR. Caps below are
agent-303 §2 ceilings applied to answers; batch-35/36 verdicts
narrow what may count as new (see §5).

| Answer content (statement level) | Trigger fired | LR cap (statement alone) | Routing |
|---|---|---|---|
| Silence, delay, seen-receipt, undelivered (`ANS-SILENCE`) | None | **LR = 1, Δ = 0** | Record schedule fact only (§3). |
| Theme / closeness / recap / imagery / promise (`TH`, grade C) | None | **LR = 1, Δ = 0** | Archive. Weights verbatim, however warmly worded. |
| Evasive non-answer (`ANS-EVASIVE`), no parameter | None | **LR = 1, Δ = 0** | Archive; §4. Not a refusal, not deflection evidence. |
| Explicit refusal of the dummy-example ask (`ANS-REFUSAL`) | Decision A deflection, once | No LR; the single pre-registered deflection Δ = (−0.10, −0.10, +0.15) (249 via 303 §3.5), applied at most once ever, then park | Seat 387/390 record; no re-ask. Refusal of anything else, or a second refusal: LR = 1, Δ = 0. |
| Partial parameter: one sourced axis value, others open (`OP-PARAM`/`GS-PARAM` incomplete, grade B) | Candidate only | **LR ≤ 2** (compatibility) | Batch-35-style formalisation, checking 0. **No sweep over the missing axes** — that sweep is the dead batch-23 enumeration renamed (303 §2). |
| Complete operational specification (`OP-FULL`, grade A) | One bounded follow-up (303 §5) | Judgement **LR ≤ 10** (material, not a flip) | Exactly one pre-registered follow-up batch sized to the mechanism; flip only via its corroborating test clearing LR 20/30. |
| Complete grey worked example (`GS-PARAM` + dummy example, grade A) | One bounded follow-up (303 §5) | Judgement **LR ≤ 10** for the package its output type implies | As above, with matched M/G/N/shuffled controls and the 280 §2.2 separation bar. |
| Worked example pinning only some slots (`ANS-EXAMPLE` partial) | Candidate only | **LR ≤ 2**; grade A only for slots actually pinned | Formalisation of pinned slots; unpinned slots stay open, never filled by seat ingenuity. |
| Rival-killing, live rival (`RK-NEW`, grade B) | Ledger update | Judgement LR 2–3 against the named rival; weight movement only via shared capped Δ (Δlog₁₀ N ≤ +0.05, once per batch, 303 §4) | No follow-up batch. A denial is not a construction. |
| Rival-killing, already-dead lane (`RK-REPEAT`) | None | **LR = 1** (already priced) | Ledger confirmation only. |
| Timeline/token, checkable (`TL`, e.g. token predates / came from key) | Seat-307-style pricing | Token-predates alone **LR ≈ 3–5, K/P order only**; restating booked facts (2021 funding, old-wallet LR ≈ 10.5) **LR = 1** | No enumeration follows from chronology alone. |
| Tool/generator named testably (`TG-NAMED`, 240 trigger (i)) | Reopens testing that named thing only | Compatibility **LR ≤ 2** for naming alone | Provenance lane; exact reproduction of all 525 digits is IDENTIFIED, still not a key lead without seed↔key evidence (240 triggers (ii)/(iii)). |
| Tool/generator vague ("a script", "AI", "my Brian") | None | **LR = 1** (`TH` unless a mechanism is excluded, then `TG-NEG`/B, Δ = 0) | Archive / ledger. |
| Close-call with reconstructible method | Pre-registration candidate | **LR ≤ 2** until tested; method inside dead families LR = 1 for direction | Reconstruction seat; enters follow-up only if it independently passes the operational test. |
| Retraction of a prior hint (`ANS-CONTRA`) | Ledger correction | **LR ≤ 2** against the package the retracted hint supported, and only if that hint was carrying booked weight; retracting already-demoted material (e.g. grey-as-enumerated) **LR = 1** | Shared capped Δ only; the retracted hint's old LR is removed, never kept alongside the retraction update. |
| Self-contradictory slot (two values for one slot) | None for that slot | **LR = 1** for that slot; grade C until resolved by a further author statement | Both statements recorded verbatim; §4. Other, non-contradicted statements code normally. |
| Claim contradicted by existing record (on-chain dates, ledger) | Reliability downgrade | That claim **LR = 1**; priced as evidence about statement reliability, not for K/P/N directly | Record; top-of-range pricing (303 §3.2) is unavailable to the rest of that answer. |
| Unauthenticated / second-hand (`ANS-UNVERIFIED`) | None | **LR = 1, Δ = 0** | Inconclusive until primary capture from the established author account; no seat acts on it meanwhile. |
| Claimed solve / prize moved (`ANS-CLAIM`) | Stop-and-report | No LR, not scored | Record source/date/claim type only; never copy key material; no seat verifies by importing it. |

## 3. Silence / non-response: no update, full stop

- **LR = 1, Δ = 0, weights K 6.4 / P 5.5 / N 88.1 carried
  verbatim.** Silence is a schedule fact, never a null result,
  never deflection, never evidence for flawed-over-metering or
  the reverse (303 §3.5; batch-36 seat 353: only content
  discriminates — absence is not content).
- The deflection Δ in §2 is reachable **only** through an
  explicit verbal refusal of the dummy-example ask. Silence,
  delay, evasiveness, a theme-only reply, and a missed deadline
  never borrow it, in whole or in part. No fractional deflection
  for "soft" non-response.
- Latency carries no LR in either direction. A late answer is
  classified exactly as an on-time one; a fast answer earns no
  bonus. Timestamps are recorded for the ledger, not priced.
- Seen/read receipts, follower counts, posting elsewhere, and
  activity on other topics are LR = 1. They are not partial
  answers and do not convert silence into evasion.
- Non-response does not authorise a re-ask, a nudge, a different
  channel, or a reworded question. Any further contact is a new
  Decision A requiring its own approval (seat 387 owns wording
  and non-response handling; this seat fixes only the pricing).
- If the ask was never approved/sent, there is no non-response to
  record: the state is "not asked", LR = 1, and no intake verdict
  is entered.

## 4. Partial and evasive handling

- **Decompose, don't average.** A partial answer is split into
  statements (302 §1); answered slots code at their grade,
  unanswered slots are listed by name as still open. Completeness
  is reported as a slot list (filled / open), never as a
  percentage that could be mistaken for evidence strength.
- **Strongest statement only.** One answer event, one evidence
  event: aggregate LR = the strongest single statement's LR,
  never the product (303 §3.1). Statements pointing at different
  families are reported side by side, never netted, never
  multiplied. Ten partial hints do not sum to one parameter.
- **Missing slots stay missing.** No seat supplies an open axis
  from ingenuity, analogy, or the dead enumeration's favourite
  values. A partial specification routes to formalisation
  (checking 0), not to a sweep. If the missing axis is later
  supplied by the author, that is a new answer event coded under
  this same table, deduped against the first.
- **Evasive = theme until a parameter is quoted.** Topic change,
  immunisers, closeness, and counter-questions are `TH`/C,
  LR = 1, Δ = 0. Evasiveness is not priced as consciousness of
  flaw, metering, or guilt; batch-36's flawed-vs-metering bands
  (seat 353) are entered only by content, and an evasive reply
  contains none. Repeated evasion is still LR = 1 each time and
  in aggregate — repetition is one evidence event (batch-35
  seat 349), and here the event is empty.
- **Answering a different question** is coded by its content,
  not its compliance. It neither earns a bonus for volunteering
  nor a penalty for ignoring the ask; the asked slot remains
  open in the slot list.
- **Contradiction within an answer** (§2, `ANS-CONTRA`): the
  contradicted slot drops to LR = 1 / grade C; coders do not
  pick the favourable half, do not average the two values, and
  do not treat the pair as two independent statements. A
  clarification, if ever sought, is a new approval-gated ask
  naming the exact ambiguous parameter (seat 383 lane) — never
  an improvised follow-up thread.
- **No iterative extraction.** One approved ask, one answer
  event. Follow-up questions that adapt to the answer to mine
  further slots are new contact requiring new approval; seats do
  not conduct a conversation by increments under the original
  approval. Unsolicited further author posts are new events,
  coded fresh, deduped against all prior records.

## 5. Anti-overfitting rules

1. **Frozen before contact.** This table, agent-302's taxonomy,
   and agent-303's ceilings are the rules. Amendments after an
   answer is seen are deviations: recorded, dated, and the
   affected claim drops to inconclusive. Thresholds (LR 20/30),
   caps (§2), and the shared Δ cap (+0.05 once) do not move.
2. **Quote or theme.** A non-theme class requires the quoted
   words (or transcribed media labels) passing agent-302 §3's
   test. Ambiguous = `TH`. Disagreement between coders defaults
   to the lower grade, and between a subject class and `TH`, to
   `TH`, until the stronger reading's quote is produced.
3. **Dedupe before pricing.** Restatements of the 26-post /
   31-record hint ledger, the grey-map sentence, the old wallet,
   or any batch 21–38 verdict are LR = 1. An item that cannot be
   shown new is not new. Repeats are listed, flagged `REPEAT`,
   counted once as evidence (zero new times).
4. **Already-formalised contradictions earn nothing twice**
   (batch-35): mask arithmetic, `0`/lowercase vs Base58, BINGO
   semantics, spelling errors, mirror classes, rainbow utility,
   BSGS-vs-Brian, and skip-N sourcing are priced classes, not
   open doors. An answer touching one is new only if it supplies
   the specific missing parameter that batch froze as its
   trigger — e.g. an author-sourced skip N enters seat 348's
   pre-registered test as written; mirror content enters only
   seat 345's specified residual lane (≤360 offers, controls
   attached) if its trigger terms are met. Resolving a
   contradiction narratively, without the parameter, is
   grade B at most, LR ≤ 2, and revives no dead lane.
5. **Multiplicity is counted.** Readings considered and discarded
   at intake are counted and reported; selecting the best of
   many readings after seeing the answer is multiplicity, and an
   unpriced selection voids the trigger (303 §3.4). Primary-
   mechanism priors must sum ≤ K+P ≈ 11.9% (batch-35 seat 349);
   an answer may not be priced as if eight 5% mechanisms were
   each live.
6. **No narrative-force updates.** Length, confidence, warmth,
   production quality, "finally revealing" framing, and solver
   enthusiasm carry LR = 1. No statement moves a weight by how
   it reads.
7. **Statement vs test stay separate.** Stage-A (statement) LR is
   capped in §2 and cannot alone flip N off the top, given the
   record's unresolved contradictions and immunising moves. Only
   the bounded follow-up test — separation from each control
   family under the 280 §2.2 bar, exact reproduction, or a hit —
   corroborates, and it is priced by its own arithmetic against
   LR 20/30 (303 §5). Base58-clean passers and near-misses in
   any follow-up are non-signal by pre-registration.
8. **One follow-up, sized to the mechanism.** A grade-A answer
   authorises exactly one bounded, pre-registered follow-up
   batch (cap, controls, metric, prior, multiplicity count,
   dedupe vs dead lanes, stop rule — 303 §5 entry gate), after
   which the roster resumes. Several triggers: rank by
   completeness/checkability, run one primary, queue the rest
   with quotes. No neighbouring-parameter sweep, no interval
   run, no seed search, and no MITM Run A change is authorised
   by an answer alone; interval claims still pass the hard
   interval gate in full.
9. **Authentication before classification.** Material is coded
   only from primary capture of the established author account,
   with locator and date. Anything else is `ANS-UNVERIFIED`,
   LR = 1, however operational it looks. Key material is never
   copied into the repo; counts, quotes, dates, and parameters
   only.
10. **Weights quoted only with their Δ table**, or carried
    verbatim with "Δ = 0" stated. The seat-259 discrepancy
    (operative 6.4/5.5/88.1 vs unapplied conditional fold
    5.6/3.4/91.0, batch-36) is carried by name and never settled
    inside an answer's Δ.

## 6. Intake verdict mapping for any answer

Exactly one state per answer event, precedence top-down
(303 §6 vocabulary, extended only by the silence/refusal states
this seat was assigned):

| State | Entered when | Consequence |
|---|---|---|
| `ANS-CLAIM` handling | Claimed solve / prize moved | Stop-and-report; no LR; classification only if owner directs. |
| `INTAKE-OPERATIONAL` | ≥1 grade-A statement passing a §2 trigger complete | Stage-A LR ≤ 10 judgement with sensitivity; one bounded follow-up proposed; flip only via corroboration. |
| `INTAKE-RIVAL-KILLING` | No grade A; ≥1 `RK-NEW` vs a live rival | Ledger update; shared capped Δ ≤ +0.05 once, with Δ table; no follow-up. |
| `INTAKE-PARTIAL` | Some slots filled, none grade A; or evasive/ack with grade-B content | LR ≤ 2 compatibility at most; formalisation routing, checking 0; open slots listed; Δ = 0. |
| `INTAKE-THEME-ONLY` | Landed, captured, classified; every statement `TH`/C (includes pure evasion and acknowledgement) | LR = 1 throughout; weights and lane states verbatim, Δ = 0. |
| `INTAKE-REFUSED` | Explicit refusal of the dummy-example ask | Single deflection Δ once (§2), then park; no re-ask. Any other refusal: LR = 1, Δ = 0, recorded as theme-only handling. |
| `INTAKE-NOT-LANDED` | Silence / non-response by deadline, or ask never sent | Schedule fact, **LR = 1, Δ = 0**; explicitly not a null, not deflection, not evidence about the puzzle. |
| `INTAKE-INCONCLUSIVE` (default) | Unauthenticated material, capture/classification incomplete, readings uncounted, dedupe not shown, self-contradiction on the only grade-A candidate, or any deviation from §§1–5 | Authorises nothing; Δ = 0; missing evidence never upgrades a verdict. |

Per-statement table required at intake (one row per statement):
verbatim quote + locator/date · dedupe result vs ledger ·
302 primary class + subclass + grade · answer-event class ·
trigger named or "none" · LR with alternatives, judgement/
measured label, sensitivity, or LR = 1 · route taken. Rows
without an LR justification default to LR = 1 in the aggregate.
Counts reported: statements total, per class, per grade, repeats
deduped, grade-A rows listed individually, open slots listed by
name. Class/grade counts are never summed into an
"operationality score"; zero grade-A rows is a clean result.

## Verdict

Response classification pre-registered for any author answer:
eleven answer-event classes (§1) over agent-302's statement
taxonomy, each content type bound in advance to a named trigger
and an LR cap inherited from agent-303 (§2) — theme/evasive/
silence LR = 1, partial LR ≤ 2, complete parameter or worked
example LR ≤ 10 and flip only through its bounded corroborating
test, rival-killing through the once-only capped Δ, explicit
refusal of the dummy-example ask through the single deflection
Δ, claimed solve to stop-and-report. Silence and non-response
are **no update, LR = 1, Δ = 0**, never deflection and never a
null (§3). Partial answers decompose by slot with missing axes
left missing; evasive answers are theme until a parameter is
quoted (§4). Anti-overfitting is structural: frozen rules,
quote-or-theme, dedupe, counted multiplicity, batch-35's priced
contradictions and batch-36's no-statement-flips-N bound, one
answer one evidence event, strongest statement only, no
iterative extraction (§5). Nothing in this file authorises
contact; Decision A remains approval-gated (seat 387).
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Seats 381–385: question wording may name the slots this file
   prices; no question may promise the author a follow-up,
   a second round, or a reaction contingent on answer content.
2. Seat 387: Decision A brief owns channel, exact approval
   wording, observation deadline, and non-response handling —
   priced here as LR = 1 whatever deadline is chosen.
3. Seat 390: synthesis carries this table as the answer-handling
   commitment; if an answer ever lands, intake codes it under
   §§1–6 as written and reports the §6 state with the
   per-statement table and Δ table or "Δ = 0, carried verbatim".
