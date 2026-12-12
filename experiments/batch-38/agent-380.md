# Seat 380 — Batch 38 synthesis design (PRE-REGISTERED template)

**Status: design only, written before reading any sibling batch-38 file.
Candidates checked 0, hits 0. Counts only. No weight movement. NOT SOLVED.**

Inputs the synthesis may use, and only these: seats 371–379 as landed,
batch-37 README verdict (TIER-TABLE-FINALISED, CI 48933814407 GREEN,
Run A NOT STARTED / solver UNBUILT / NO-GO, weights unchanged), and
ROSTER4 batch 38–40 lines. Batch 38's roster framing is binding:
"Unrun-leg + reproducibility closure (maintenance, no flip path)".
A maintenance batch can close bookkeeping debt; it cannot, by
construction, flip a hypothesis weight, authorise a run, or contact
the author. Anything in 371–379 that looks like it wants to do one of
those things routes out of this synthesis (§4), it does not get
absorbed into a maintenance verdict.

## 1. Maintenance-ledger template (closed / open per item)

One row per roster item 371–379, plus two carried rows (S1, Run A)
that batch 38 does not own but must not silently drop. Every row gets
exactly one state. No row may be omitted because it is inconvenient;
an item that produced nothing is `OPEN-NO-OUTPUT`, not absent.

| # | Item (owner seat) | CLOSED iff (all must hold) | OPEN state if not |
|---|---|---|---|
| M1 | Seat-274 pixel leg re-run with PIL (371) | CI log shows PIL present (no `PIL_MISSING`), leg executed, counts printed, truncated=0, verdict stated as null-as-enumerated or signal (§4) | `OPEN-PIL-STILL-MISSING` if PIL absent again; `OPEN-TRUNCATED` if truncated>0; `OPEN-NO-OUTPUT` |
| M2 | Stale top-level README status-line correction (372) | Draft supplied AND coordinator-applied diff identified (commit or explicit "applied, pending commit"); corrected line matches batch-37 status (370 agents, NOT SOLVED, Run A NO-GO) | `OPEN-DRAFT-ONLY` (draft exists, not applied — this is the expected state if coordinator has not acted; it is open, not closed-by-draft); `OPEN-STALE-REMAINS` |
| M3 | Negative ledger v4 (373) | Per-lane ledgers present; truncated / duplicate / unrun listed as such, never folded into nulls; lanes never summed into one coverage number; seat-274 leg state matches M1 outcome | `OPEN-LANE-SUMMED`, `OPEN-UNRUN-FOLDED`, `OPEN-NO-OUTPUT` |
| M4 | Counts reconciliation seats 1–370 gross vs unique (374) | Gross and unique both stated with dedupe artefacts cited; every discrepancy either explained by a named artefact or listed as an unexplained delta with size; no silent adjustment of historical counts | `OPEN-UNEXPLAINED-DELTA(n)` with n; `OPEN-GROSS-ONLY` |
| M5 | CI workflow/step audit (375) | Removed temporary steps inventoried; counts-only artefacts confirmed; each batch verdict traceable to a CI id; any verdict without a CI id named explicitly | `OPEN-UNTRACEABLE(batch list)`; `OPEN-STEP-REMAINS` |
| M6 | Oracle + data-integrity test audit (376) | tools/verify.py and tests/ audited; oracle accepts/rejects behaviour stated from code, not assumed; any gap (e.g. untested reject path) named with severity | `OPEN-ORACLE-GAP(list)`; `OPEN-NO-OUTPUT` |
| M7 | Sources/HINTS ledger completeness (377) | Ledger checked against 26 posts + breakdown post; missing/extra entries enumerated by post, count of each; theme-only entries carry LR=1 marking | `OPEN-MISSING(n)`, `OPEN-EXTRA(n)` |
| M8 | Artefact inventory: no key material (378) | Repo scanned; result stated as counts (files scanned, hits by class); zero key material / fragments / scalars, or each find named by path+class (never by value) and routed to coordinator for removal | `OPEN-KEY-MATERIAL-FOUND(n)` — this state blocks MAINT-CLOSED regardless of all other rows and is reported first |
| M9 | Batch-README bookkeeping audit 21–37 (379) | Each batch 21–37 checked for actual-ran count, CI id, verdict state; mismatches enumerated per batch; cumulative agent count reconciles with 370 at batch-37 close (or delta named) | `OPEN-MISMATCH(batch list)` |
| M10 | S1 ECDSA nonce-reuse / related-nonce leg (carried; batch-33 seat 328 rank-1 candidate, prior 0.1–0.5%, named untested by seat 087 §5; NOT on batch-38 roster) | Only closable by an actual CI run on archived tx fixtures with counts printed (§4). Batch 38 cannot close it. | Default and expected: `OPEN-UNRUN-CARRIED`. Synthesis must list it open; omitting it is a synthesis defect. |
| M11 | Run A / Run B / Run C state (carried from batch 37) | Not closable in batch 38. Restated verbatim: Run A NOT STARTED, solver UNBUILT, NO-GO; Run B/C priceable only, no run authorised. | `OPEN-BY-DESIGN` (decision-gated, not maintenance debt) |

State vocabulary per row: `CLOSED`, or one of the named `OPEN-*`
states above. No third category. In particular: "mostly closed",
"closed pending CI", and "closed in spirit" are forbidden — a row
whose evidence is CI-pending is `OPEN-CI-PENDING`, and the synthesis
says so. Drafts do not close rows (M2); intentions do not close rows;
a green batch CI does not close a row whose own leg printed a
degraded marker (the batch-28 lesson: green ≠ pixel leg ran).

## 2. No-weight-movement rule

Batch 38 moves no hypothesis weight, in either direction, for any
reason internal to maintenance:

1. Closing M1–M9 changes confidence in the *record*, not in any
   construction/generator/grey/fragment hypothesis. The synthesis
   must not restate weights with new numbers, new orderings, or
   softened/strengthened adjectives. Weights are carried by
   reference ("unchanged from batch-37 close") or not mentioned.
2. A null result inside a maintenance leg (e.g. M1 pixel null) is
   recorded as closing that leg's enumeration; it is not converted
   into an LR, a demotion, or a "further evidence against" sentence.
   If a future ranking batch wants to price it, it does so there,
   citing this ledger — batch 40 seat 391 owns ranking v4.
3. An open row likewise moves nothing: `OPEN-UNRUN-CARRIED` (M10)
   keeps S1's batch-33 prior exactly as stated there; staleness is
   not evidence.
4. The only exits from this rule are the §4 signal routes, and they
   exit the maintenance frame entirely — they do not become weight
   movements inside this synthesis. A signal is reported as a
   signal with counts, and its pricing is deferred to a named
   future seat. The synthesis never prices its own surprise.

## 3. Verdict vocabulary

Exactly one batch verdict, chosen by this precedence (first match
wins):

1. **`MAINT-OPEN-ITEMS [M8]`** — if M8 is `OPEN-KEY-MATERIAL-FOUND`,
   it leads the verdict line and the open-items list, whatever else
   is true. Safety/bookkeeping integrity outranks completeness.
2. **`MAINT-OPEN-ITEMS [list]`** — if any of M1–M9 is open, or M10
   is open (it will be, unless §4's S1 run happened outside this
   roster). The list names every open row by M-number and state,
   e.g. `MAINT-OPEN-ITEMS [M2 OPEN-DRAFT-ONLY, M10 OPEN-UNRUN-CARRIED]`.
   An open-items verdict with an incomplete list is invalid.
3. **`MAINT-CLOSED`** — only if M1–M9 are all `CLOSED` **and** M10
   is closed by an actual run **and** M11 is restated unchanged.
   Given M10 is not on this roster, `MAINT-CLOSED` is unreachable
   from batch 38 alone unless the coordinator ran S1 separately and
   supplies its CI evidence to the synthesis. Pre-registering an
   unreachable-by-default verdict is deliberate: it prevents
   "maintenance done" from being claimed while a named decisive leg
   sits unrun.

Forbidden verdicts: `MAINT-CLOSED-EXCEPT…`, `ESSENTIALLY-CLOSED`,
`CLOSED-PENDING-CI`, any verdict mentioning weights, runs, or author
contact as authorised. The verdict line must also carry, verbatim in
substance: candidates checked (sum of seats 371–379 actuals, with
per-seat split), hits, truncated total, CI id(s), cumulative agents
(380 if all ten seats ran; otherwise actual), NOT SOLVED unless §4
sealed-hit route fired.

## 4. Routing: S1 nonce leg and PIL leg outcomes

### 4a. PIL leg (M1, seat 371) — four outcomes

- **PIL present, null, truncated=0:** M1 `CLOSED`. Batch-28's
  `ENC-NULL-AS-ENUMERATED` caveat "pixel leg unrun" is retired;
  negative ledger (M3) must reflect the leg as run-null, not unrun.
  No weight movement (§2.2). Stego/pixel lane is thereafter closed
  as enumerated; reopening needs a new named mechanism, not a re-run.
- **PIL present, signal (counts above its pre-registered threshold):**
  M1 `CLOSED-WITH-SIGNAL` — counts only in this synthesis, no
  interpretation, no LR. Routes to: coordinator immediately;
  a dedicated follow-up seat in the next roster (batch 39 is
  author-ask/decision pack and must not absorb it silently — either
  a named inserted seat or batch 40 gap list, seat 397). Verdict
  remains from §3 list logic with M1 shown as closed-with-signal;
  signal does not convert the batch into a flip.
- **PIL still missing:** M1 `OPEN-PIL-STILL-MISSING`. This is a
  CI-environment defect, second occurrence (batch 28, now 38); the
  synthesis must say the fix is an install step in the workflow,
  owned by coordinator, and that the leg has now been deferred
  across ten batches. It must not be re-described as a null.
- **Truncated > 0:** M1 `OPEN-TRUNCATED`; partial counts reported as
  partial; no null claim over the unrun remainder.

### 4b. S1 nonce leg (M10) — three outcomes

- **Not run (expected):** `OPEN-UNRUN-CARRIED`, listed in the
  verdict's open-items. Synthesis states what closing it takes, from
  batch-33 seat 328: one CI job on archived tx fixtures, counts
  only, sealed-hit rule. It recommends a roster home (batch 40
  Round-5 design, seat 400, or an inserted seat) but does not
  schedule it — scheduling is the coordinator's.
- **Run elsewhere, null:** M10 `CLOSED` on presentation of CI id +
  counts (pairs checked, relation count, truncated). Null is
  recorded as enumeration-closed; S1's prior is retired by the
  ranking seat (391), not repriced here.
- **Run elsewhere, relation found / sealed hit:** counts-only report,
  no scalar, no key material, no derivation in the synthesis —
  sealed-hit rule from seat 328 governs. Synthesis verdict is
  superseded by coordinator handling; this template's only job is
  to not print anything beyond counts and the CI id.

Cross-rule: PIL and S1 outcomes are independent; neither's closure
compensates for the other's openness, and the verdict list shows
both states separately. A closed PIL leg plus open S1 is
`MAINT-OPEN-ITEMS [M10 …]`, never `MAINT-CLOSED`.

## 5. Batch 39 / 40 readiness checklist

The synthesis closes with this checklist, each line PASS / FAIL /
N-A with the M-row evidence cited. A FAIL does not block the next
batch from starting; it must be carried into that batch's README as
a named caveat. Readiness is reported, not gated, except line R1.

Batch 39 (author-ask + decision pack refresh, prepare only, NO contact):
- R1. No key material in repo (M8 CLOSED). **Hard gate:** decision
  pack work does not proceed on a repo with M8 open.
- R2. Top-level README status line correct (M2 CLOSED), so any
  quoted status in ask drafts (381–385) is current; if M2 is
  draft-only, drafts must quote batch-37 numbers directly, not the
  stale line.
- R3. Sources/HINTS ledger complete (M7), so clarification questions
  (383) cite only named ambiguous parameters actually in the ledger.
- R4. Negative ledger v4 available (M3) for response-classification
  pre-registration (386) to reference lane states without re-deriving.
- R5. Run A/B/C gate states restated (M11) for Decision A/B briefs
  (387/388); batch 38 authorises neither decision nor contact.

Batch 40 (synthesis v4 + Round 5 design):
- R6. Counts reconciliation (M4) and README audit (M9) closed, so
  ranking v4 (391) and negative ledger v4 final (392) inherit
  reconciled gross/unique numbers, never summed across lanes.
- R7. CI/verdict traceability (M5) closed, so reproducibility v4
  (399) can cite CI ids for batches 31–39 without gaps; any
  `OPEN-UNTRACEABLE` batches are named as 399's first task.
- R8. Oracle audit (M6) closed, so any Round-5 seat (400) that
  relies on tools/verify.py inherits a known-good oracle; gaps
  become Round-5 seats, not assumptions.
- R9. Open items at batch-38 close (verdict list) each have a named
  home: batch-39 seat, batch-40 seat, Round-5 roster candidate, or
  coordinator-owned (M2 apply, PIL install step). An open item with
  no home is listed under "unhomed" — the checklist FAILs that line
  explicitly rather than dropping the item.
- R10. S1 (M10) explicitly placed: run, scheduled, or carried into
  Round-5 design with its batch-33 prior intact. Silence on S1
  FAILs R10.

## 6. Fill-in skeleton for the synthesis seat

```
Batch 38 verdict: MAINT-OPEN-ITEMS [Mx STATE, …]   (or MAINT-CLOSED, §3)
Seats ran: n/10 (list). Cumulative agents: N.
Candidates checked: total (per-seat split). Hits: 0. Truncated: t.
CI: <id> GREEN/RED (per run). NOT SOLVED. Weights unchanged (§2).
Run A NOT STARTED / solver UNBUILT / NO-GO; Run B/C priceable only.
Ledger: M1..M11 states, one line each, evidence = seat + CI id.
PIL route taken: §4a outcome. S1 route taken: §4b outcome.
Readiness: R1..R10 PASS/FAIL/N-A with M-row citations.
Unhomed open items: list or "none".
```

Anti-patterns the synthesis must not commit: summing lane counts
into one coverage number; calling a draft a fix; calling
`PIL_MISSING` a null; omitting M10/M11 because batch 38 didn't own
them; moving or re-adjectiving any weight; authorising Run A/B/C,
author contact, or a Round-5 roster (400 owns that); printing any
fragment, scalar, or key material found by M8 (path + class only).

**Seat 380 totals: candidates checked 0, hits 0. Design only; the
ledger it defines is filled by the synthesis from seats 371–379
as landed, under the vocabulary and precedence above.**
