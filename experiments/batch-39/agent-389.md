# Agent 389 — Sequencing pack: Decisions A (author ask) / B (MITM) alongside Round 4/5

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Prepare-only seat:
no author contact, no MITM run, no solver build, no search, no
candidate/fragment/scalar constructed or oracle-checked, no shared
file edited, no commit from this seat. Counts only. This file prices
the *order* in which the two owner-gated decisions are taken — and
what recording "neither" costs — so that drift cannot masquerade as
a decision (agent-300 batch-39 close rule; agent-298 rule carried
forward).

Sources read, by assignment: `experiments/batch-37/README.md`,
`experiments/batch-38/README.md`, `agents/ROSTER4.md` (batch 39
seats 381–390, batch 40 seats 391–400). Supporting record cited
where a gate state is asserted: batch-31/32/36 READMEs, agent-300
(sequencing + pre-emption), agent-320 (Decision B gate table),
`HINTS.md` breakdown row, top-level `README.md` status line.

**Sibling status at writing:** `experiments/batch-39/` was empty —
seats 381–388 and 390 had not landed. Nothing below asserts,
predicts, or pre-counts their wording (381–385 questions, 386
response classification, 387/388 exact approval wording, 390
synthesis). Where this pack says "the ask" or "the session spec",
it means whatever 387/388 issue, judged by their own gates. If a
sibling lands contradicting a gate state below, the coordinator
reconciles on the record before batch 39's verdict is stated.

## 0. State entering this seat (not re-litigable by sequencing)

- Cumulative: **380 agents ran** (batches 01–38, 10/10 each in
  37 and 38). **Candidates 0 in batches 37–38, hits 0, NOT
  SOLVED.** Weights **K 6.4 / P 5.5 / N 88.1** verbatim (batch 36
  DIR-N-SUBDIVIDED; batch 38 MAINT-OPEN-ITEMS, no weight
  movement). Prize recorded 0.0202076 BTC, unmoved at last verify
  in the record read here.
- **Decision A (author ask): UNAPPROVED, unsent.** Batch 39 is
  prepare-only by roster; sending requires explicit owner approval,
  separately (ROSTER4 header; agent-300). Seat 358 priced A as the
  whole game alongside B: no statement-type observable reaches N's
  flip price (breakdown/author-ask caps ≤10 vs flip bars 20/30);
  A is a *test-buying instrument* — its value is a parameter that
  makes a decisive test possible, not the answer's LR alone.
- **Decision B (MITM session): UNAPPROVED and not yet launchable.**
  Batch 32 verdict MITM-NOT-READY-SOLVER-UNBUILT: design READY,
  solver UNBUILT, run NO-GO, owner approval ungranted. Batch 37
  finalised the tier table (measured, truncated=0) without
  authorising any run: Run A unchanged (L=36, F=169, p=2..9
  ungated, distinct=1586); R1 L37–40 whole tier cheaper than
  Run A; R1b novel L36 F_unique=311; R2 L41–44 empty-by-supply;
  R3 L35 admitted 14/465 deferred (frozen ≤32) or 218/261
  (tiled ≤35); R4 L34 qualifiers=143 lower-bound. Batch 38:
  Run A/B/C unchanged NOT STARTED / UNBUILT / NO-GO, priceable
  only. **Sequencing consequence:** "do B" is today a two-step
  decision — (B1) commission the solver build + synthetic
  re-proof in CI, then (B2) approve the owner-PC session against
  the gate table (agent-320 G1–G11). Any sequencing that treats B
  as immediately runnable is pricing a fiction.
- **Decision C (breakdown watch): passive, INTAKE-NOT-LANDED.**
  Author post 2026-12-12: "Sometime next week I'll do a fast
  breakdown on the puzzle so far." Batch 31 closed
  INTAKE-NOT-LANDED (LR=1, schedule fact; CI 48931955339 GREEN);
  batch 38 still carries breakdown INTAKE-NOT-LANDED, with
  sources/HINTS open items (mirror PNG, promise copy, row-12
  source). Intake protocol, taxonomy, and LR/routing rules are
  pre-registered (seats 301–303) *before* content is read.
- **Round 4 remainder:** batch 39 (this decision pack) then
  batch 40 synthesis v4 + Round 5 design (391–400; seat 400
  designs seats 401–500 from ranked gaps, flip path per batch).
  Standing order 2026-12-12: continuous programme, Round 5+
  follows if unsolved. Dead lanes are not re-spent without their
  named trigger (ROSTER4 header).

## 1. The four sequences, priced

A and B are **independent instruments with one information
interaction**: neither is a prerequisite for the other (agent-320:
the ask "is not a prerequisite for Run A and must not delay it"),
but a parameter-bearing A answer (pool identity, operation, order,
endpoint — seats 381–385 territory) could resize, retarget, or
moot a B session, and a completed B null could sharpen A's wording
only marginally (the ask already knows the census never beat
controls; a null closes searched fragments × declared placements
and demotes nothing else — batch 32 seat 319 pricing). The
interaction is therefore asymmetric: **A's outcome can change B's
spec; B's outcome barely changes A's spec.** That asymmetry, plus
B's unbuilt solver, drives the ordering below.

| # | Sequence | What it buys | What it costs / risks |
|---|---|---|---|
| S1 | **A first** (approve+send after §3 breakdown gate), B1 build in parallel, B2 session after A's response window closes or a parameter lands | Highest information per unit effort first (agent-300 ranking #3); a parameter answer arrives before any session is spent, so B2 is sized once, correctly; B1 build time overlaps A's silence window instead of serialising after it | A is irreversible once sent: wording spent is spent (hence 381–386 refresh + classification pre-registration *before* sending); silence/deflection = no update (386 rule), and the programme must not stall waiting — response window is a deadline, not a hope |
| S2 | **B first** (B1 build, B2 Run A session), A after | A decisive-tier null (or hit) with no dependence on author goodwill; closure value is real even at modal null: R0 searched-and-closed is a permanent ledger fact, and R1 is now measured cheaper than Run A, so a same-session extension is priceable (batch 37) | Longest path to first information: build + CI re-proof + bench gate + session, all before learning anything A might have given in one reply; if A later names a pool/operation outside R0's fragments × p=2..9, the session's closure scope is exactly as narrow as pre-registered — correct, but possibly beside the point; owner-PC time is the scarcest resource in the programme and S2 spends it first |
| S3 | **Both in parallel, no ordering** (send A and run B2 whenever each is ready) | No idle time on either track | The one bad overlap: B2 session running *while* a parameter answer is in flight wastes the session if the answer retargets it; also two simultaneous owner-attention demands (reply handling + session supervision/sealed-hit readiness) compete on the same days. Parallelism is safe for A-send ∥ B1-build; it is the A-window ∥ B2-session overlap that must be excluded |
| S4 | **Neither** (explicit decision, §2) | Zero owner-PC time, zero author-relations risk, programme continues on roster work alone | Priced in §2 — it is a real option with real costs, not a free default |

**Recommended sequence (owner decides; this seat authorises
nothing): S1 with S3's safe half** — (i) batch 39 closes the pack;
(ii) breakdown gate per §3; (iii) Decision A taken at batch-39
close (send / defer-with-date / decline, §2 record either way);
(iv) Decision B1 (build commission) taken independently at the
same sitting, since build time is the long pole and an A answer
changes session scope, not the solver's flag contract; (v) B2
session approval only after solver gates pass *and* A's response
window has closed or its parameter has been folded into a declared
re-freeze. If the owner declines A, S1 collapses to S2 cleanly —
nothing in B1/B2 depended on A. If the owner declines B, A stands
alone and Round 5 design (seat 400) must say so.

## 2. Doing neither, recorded as an explicit decision

"Neither" by drift — pack delivered, no ruling, batches roll on —
is the failure mode agent-298/300 named. If the owner chooses
neither (or defers both), it is recorded as a decision with the
costs below accepted, a review trigger, and an expiry. Silence
after batch 39 is then *compliance with a recorded decision*, not
an open question re-asked every batch.

**Costs of neither, stated plainly:**

1. **The two whole-game instruments stay holstered.** Seat 358:
   Decisions A/B remain the whole game; no roster batch in
   Round 4 — and no Round 5 batch seat 400 can design from ranked
   gaps — reaches N's flip price by statement-type evidence.
   Neither ⇒ weights K 6.4 / P 5.5 / N 88.1 are the expected
   steady state, and further batches buy ledger completeness,
   maintenance closure (batch 38 open items), and trigger-watch,
   not flip probability. That may be the right trade; it must not
   be mistaken for progress toward a solve.
2. **Time is not neutral.** The prize sits at a public address in
   a public puzzle; every week neither runs is a week any other
   solver — including one who asks the author or runs the
   fragment union first — can take it. No rate is claimed here
   (none is measured); the direction is one-way. Author-side,
   hint cadence has already decayed (operational share 33%→14%,
   seat 354): a later ask meets an author further from the
   construction, and the breakdown promise itself may be the
   last scheduled evidence — after it, silence is the base rate.
3. **Preparedness decays.** The tier table is measured and frozen
   (batch 37), the ask pack is fresh at batch-39 close, gate
   states are current at batch 38. Deferral past Round 5 design
   means seat 400 designs 401–500 around two un-taken decisions,
   and any later revival pays re-verification (census assertion,
   gate re-evidence, wording refresh against intervening posts)
   before it pays anything else. Batch 38's open items (S1
   fixtures, mirror PNG, census-gate fix, exit-code ruling) do
   not block A or B1, but they are the visible part of this decay.
4. **What neither does *not* cost:** no weight movement is owed
   (declining is not evidence about the puzzle; LR=1), no roster
   work is invalidated, and both decisions remain available later
   at re-verification cost. Neither is reversible; A-sent and
   B2-spent are not. That reversibility is its genuine value and
   the honest reason to choose it.

**Decision record (coordinator files verbatim at batch-39 close;
owner wording, any of the three forms):**

> Decision A (author ask): APPROVED to send as issued by seat 387
> / DEFERRED until <date or named trigger> / DECLINED.
> Decision B1 (solver build commission): APPROVED / DEFERRED
> until <…> / DECLINED. Decision B2 (owner-PC session): not
> taken until B1 gates pass; approval wording per seat 388.
> If both deferred/declined: neither-decision recorded
> <date>, costs §2.1–2.3 accepted, review trigger =
> <breakdown landing | batch-40 close | Round 5 launch |
> prize movement (stop-and-report, immediate)>, expiry =
> <date/batch>. Silence before expiry = decision stands, not
> re-asked.

A deferral without a date/trigger and expiry is drift wearing a
decision's clothes and defaults, in batch 40's decision pack v4
(seat 398), to "neither by default" — named as such, per the
agent-300 close rule.

## 3. Breakdown-watch interaction (Decision C)

The watch is **passive and cheap** — public-record intake under
pre-registered protocol (301–303), no contact, no run — so it
never competes with A or B for owner resources. Its interactions
are purely informational, and they cut in opposite directions:

- **Watch → A: gate, briefly.** The ask pack was sequenced after
  intake for a reason (agent-300): the breakdown may sharpen or
  moot questions 381–385, and spending the one irreversible ask
  days before a promised breakdown risks asking what the post was
  about to answer. But the gate must be **bounded**: promise was
  "sometime next week" from 2026-12-12, and INTAKE-NOT-LANDED is
  already the batch-31/38 state. Rule: A decision is taken at
  batch-39 close regardless; if the breakdown has not landed by
  then, the owner either sends as-is (accepting possible
  redundancy) or defers A to a named expiry (e.g. breakdown
  landing or a fixed date, whichever first) under the §2 record.
  An open-ended "wait for the breakdown" is neither-by-drift.
- **Watch → B: no gate on B1, declared re-freeze gate on B2.**
  A breakdown parameter (pool/order/endpoint) is a named trigger
  that pre-empts the roster (ROSTER4 header): one bounded
  pre-registered batch sized to the mechanism first, then resume.
  For B that means: B1 build proceeds (flag contract unaffected);
  B2 session scope is re-frozen on the record if the parameter
  changes F, L, or placements — never silently widened, counts
  never merged across scopes (agent-320 §1). A theme-only
  breakdown (LR=1) changes nothing for B and must not delay it.
- **A/B → watch: none.** Sending A does not discharge the watch
  (the breakdown may still land and is classified under 302/303
  independently; an author reply and a breakdown post are
  separate evidence items, deduped, never double-counted).
  Running B does not discharge it either. A claimed solve in the
  breakdown or anywhere fires the seat-310 stop rule and prize
  re-verify before anything else; prize movement is
  stop-and-report, pre-empting A, B, and the roster alike.
- **Watch expiry:** if the breakdown never lands, that absence is
  a schedule fact (LR=1), recorded once at the §2 review trigger —
  not re-litigated per batch, and not converted into evidence
  about construction direction beyond what seat 353/354 already
  priced.

## 4. Alongside Round 4 remainder and Round 5

| Point | A | B | Watch / roster |
|---|---|---|---|
| Batch 39 close (390 synthesis leads with both gate states) | **Decision point 1:** send / defer-with-expiry / decline (§2 record) | **Decision point 1:** B1 build commission yes/no; B2 not yet takable (solver unbuilt) | Watch continues; breakdown landing pre-empts per §3 |
| Batch 40 (391–400 synthesis v4 + Round 5 design) | If sent: response classified under 386 (parameter → trigger batch; silence/deflection → no update, window closes on schedule). If deferred: expiry checked, not re-argued | If B1 approved: build + synthetic re-proof is Round-5-early work or a named inserted batch — seat 400 must place it explicitly, not assume it. Gate table re-issued in seat 396 | Seat 398 decision pack v4 leads with A/B gate states; seat 400 roster carries flip path per batch and states which batches exist *because* A/B were declined |
| Round 5 launch (401+) | Un-sent A with expired deferral = decision point 2, taken before 401 launches or recorded as declined | B2 session approval (388 wording) only on PASS gate table + A-window closed (§1) | Neither through Round 5 ⇒ roster is ledger/maintenance/trigger-watch by design; seat 400 must label it so, and dead lanes stay dead without named triggers |
| Any time | Parameter-bearing answer ⇒ pre-emption: one bounded batch sized to mechanism, then resume | Hit ⇒ sealed-hit protocol, stop, owner-only report; completed null ⇒ closure recorded at searched scope only, Run B/C each separately approved, never auto-escalated | Prize movement / claimed solve ⇒ stop-and-report, all else suspended |

Two anti-patterns this pack exists to prevent: (i) Round 5
designed as if A/B will "probably happen soon", leaving its flip
paths imaginary; (ii) A or B approved mid-round without the §2
record, so a later null/silence gets quoted at whatever scope is
widest. Both are bookkeeping failures, and both are cheaper to
prevent here than to correct at seat 500.

## 5. Verdict

**SEQUENCING-PACK-ISSUED** — S1 (A at batch-39 close behind a
bounded breakdown gate; B1 build in parallel; B2 after gates +
A-window) recommended, S2/S3/S4 priced, neither recorded as an
explicit decision with costs and expiry if chosen. No contact, no
run, no weight movement. Candidates checked 0, hits 0, NOT SOLVED.
