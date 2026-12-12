# Seat 398 — Decision pack v4 (Decisions A/B)

**Gate A — Author ask: `GATE-A-UNAPPROVED` — no contact made, none sent, none authorised by this pack. Gate B — MITM / Run A: `GATE-B-NO-GO` — Run A NOT STARTED, solver UNBUILT, priceable only, no run authorised. Candidates checked by this seat: 0. Hits: 0. NOT SOLVED. Weights K 6.4 / P 5.5 / N 88.1 verbatim, no movement. Cumulative at batch-39 close: 390 agents; batch-39 verdict `DECISION-PACK-READY`.**

Prepare-only seat: no author contact, no solver build, no MITM run,
no search, no candidate/fragment/scalar constructed or checked,
counts only, no shared file edited, no commit. Sources: batch-39
README and seats 387 (Decision A), 388 (Decision B), 389
(sequencing / doing-neither), 390 (synthesis template, controlled
verdict vocabulary, one-line routing). This pack v4 re-presents
that decision unchanged in price; it invents no new gate, option,
or verdict token. Silence, "ok", or "continue" moves neither gate
(seat 390 §5); each owner line below moves exactly one gate unless
it names both.

## 1. What is actually being decided

**Decision A** is one outbound message to the author asking up to
three questions, none requesting key material (seat 387 §1):
(1) a worked dummy example of the grey map on a fake grid,
(2) the output's type/length/alphabet and whether it is the WIF,
part of it, or something hashed/searched to reach it,
(3) whether `9vw04` existed before the grid or was taken from the
key. It leads because it is the only named action that can reach
the pre-registered flip thresholds (LR ≥ 20 K-over-N, ≥ 30
P-over-N) — not via any answer's statement-LR (capped ≤ 10), but
because a parameter answer buys a corroborating test, and only a
control-beating test or a hit overturns N. Odds unchanged since
agent-198: ~70% locus-confirmation / theme / refusal-with-closeness,
~20% usable partial, ~10% a parameter. Plan for the 70%.
Recommendation (seat 387 §5): the three-question bundle with an
"even answering just one would help" line, public reply on X
(timed to the breakdown post if it lands in-window; DM only if
privacy of a parameter answer outweighs reply odds and
archivability), frozen text approved verbatim, owner-sent or
explicitly delegated, at most one follow-up (the single output
question) after 4 weeks of silence, then parked — no chasing, no
channel switch, no reserve questions. Silence = LR = 1, no weight
movement. The breakdown promise remains INTAKE-NOT-LANDED in the
batch-39 record; the gate on A is bounded (seat 389 §3), not
open-ended waiting.

**Decision B** is today a two-step decision, not a runnable
session (seats 388 §1, 389 §0): (B1) commission the solver build
first — one compiled solver, one declared variant (tiled or
untiled), synthetic recovery + negative control +
checkpoint/sealed-hit legs CI-green on the exact checkout commit,
closing G7/G8/G10-as-implementation; then (B2) approve the
owner-PC session (G11) with scope, session window `W` declared
before the benchmark, and caps, after which census assertion →
synthetic self-test → benchmark gate (G9) must all pass in-session
before any real run starts. Approving a run today would approve a
non-delivery. Gates G8/G9/G11 are open (G9 unpassable until a
solver exists). Measured basis, priceable only: Run A L=36,
F=169, tier12=66, distinct=1586, truncated=0, p=2..9 ungated,
planned ≈2^31.514 giant steps untiled. Recommended scope when
the B2 ask is put (seat 388 §3): Option 2, Run A + R1 — R1 closes
the whole L37–40 tier for roughly +8% over Run A alone (untiled
unit); R1b (Option 3, ≈+65% of Run A again) as its own later
decision; Run C is in no option. A completed null closes exactly
the tiers named for the option, nothing wider; a hit cancels
everything after it under the sealed-hit protocol (seat 388 §6:
stop, verify locally, report bare token + counts only, never print
key material).

**Sequencing** (seat 389 §1, recommended S1): A taken at decision
point behind the bounded breakdown gate, B1 build in parallel
(build time is the long pole; an A answer changes session scope,
not the solver's flag contract), B2 only after solver gates pass
and A's response window has closed or its parameter has been
folded into a declared re-freeze. A and B are independent
instruments with one asymmetric interaction: A's outcome can
change B's spec; B's outcome barely changes A's. The one overlap
to exclude is B2-session ∥ A-window. If A is declined, S1
collapses to B-first cleanly; if B is declined, A stands alone.

## 2. Owner one-line options (verbatim-ready; copy one line)

Bracketed fields must be filled before the line counts as an
approval; a line sent with a bracket blank approves nothing
(seats 387 §2, 388 §4). For A, approval is valid only for the
exact frozen text quoted back to the owner at approval time — if
the text changes after approval, approval lapses and is re-sought.

**Gate A — author ask (pick at most one):**

- A1 (recommended): `Decision A approved: send ONE message to @GemfinderOfX on X, [public reply to the breakdown/original post / DM], with exactly the three-question text shown to me, no edits; [I will send it myself / I delegate sending to you from my account]; at most ONE follow-up (the single output question) after 4 weeks of silence, then stop; no reserve questions, no second follow-up, no other channel without new approval from me.`
- A2 (single question): `Decision A approved, single-question form: send ONE message to @GemfinderOfX on X via [channel], exactly the output question (Q2) as shown to me, no other questions bundled; [I will send it myself / I delegate sending to you from my account]; [no follow-up at all / one identical re-send after 4 weeks, then stop]; anything further needs new approval.`
- A3 (owner edits): `Decision A approved with my edits: [owner's edited text, verbatim]; send once via [channel], [sender], one follow-up maximum after 4 weeks, then stop.`
- A4 (defer, named trigger): `Decision A deferred until [the breakdown post lands and is recorded / a date]; re-present it to me then with the breakdown content priced in; no contact before that.`
- A5 (decline, recorded): `Decision A declined; no author contact; record it as declined, not pending; re-present only if [named trigger: e.g. breakdown lands with ambiguous parameters / prize changes / I ask].`

**Gate B — MITM (B1 now; B2 only after B1 gates pass):**

- B1 (build commission, the only B line takable today): `Gate B: build only — build the MITM solver, variant [tiled/untiled] declared before the build, with synthetic recovery, negative control, and checkpoint/sealed-hit legs CI-green on the exact checkout commit, and cost it; do not run it on real fragments; running still needs my separate B2 line.`
- B2 (session approval, put only when G7/G8/G10-as-implementation pass with artefacts named; recommended Option 2): `Approved: one session on my PC, solver commit [commit], variant [tiled/untiled], Option [1: Run A alone / 2: Run A + R1 / 3: Run A + R1 + R1b], window W = [ ] hours declared before the benchmark, caps and abort rules as in seat 388 §5, sealed-hit protocol as in seat 388 §6, counts-only reporting; start the real run only if census, self-test, and benchmark all pass, otherwise stop and report — do not change scope, window, threads, or expected counts without asking me again; this approval covers this session and scope only: no Run C, no author contact, no extension if the bench is fast.`
- B-hold: `Gate B: NO-GO held — no solver build, no run.`
- B-price: `Gate B: price only — price Run B/C further, no build, no run.`
- B-defer/decline: `Decision B [deferred until <date or named trigger> / declined]; record it as such, not pending; re-present only if [named trigger].`

**Whole-programme:**

- `Both gates: <one Gate A line above> + <one Gate B line above>.`
- `Maintenance only — close the named open items, gates unchanged.`
- `Park it — stop batches until I say resume.`

Routing on receipt follows seat 390 §5: draft/build/price lines
authorise only that scope; a send line sends verbatim and reports
delivery as a count of messages (1); a run line runs exactly the
named scope/machine/caps; decline/park lines are recorded verbatim
in the next README and that path stops being proposed. A
benchmark landing CONDITIONAL (fits only at headline F=66, only
at 12 threads, or only under a longer window) is a new ask with
the changed field named, never a silent adjustment (seat 388 §4).

## 3. Doing neither — cost, stated plainly

Doing neither by default is also a decision (seats 387 §2, 389
§2); if chosen, it is recorded with a review trigger and expiry,
so silence afterwards is compliance with a recorded decision, not
an open question re-asked every batch. A deferral without a
date/trigger and expiry is drift and is named "neither by
default". The costs accepted by that record:

1. **The two whole-game instruments stay holstered.** No roster
   batch reaches N's flip price by statement-type evidence
   (caps ≤ 10 vs flip bars 20/30). Neither ⇒ weights
   K 6.4 / P 5.5 / N 88.1 are the expected steady state, and
   further batches buy ledger completeness, maintenance closure,
   and trigger-watch, not flip probability. That may be the right
   trade; it must not be mistaken for progress toward a solve.
2. **Time is not neutral.** The prize sits at a public address in
   a public puzzle; every week neither runs is a week any other
   solver — including one who asks the author or runs the fragment
   union first — can take it. No rate is claimed (none is
   measured); the direction is one-way. Author-side, hint cadence
   has already decayed (operational share 33%→14%, seat 354): a
   later ask meets an author further from the construction, and
   the breakdown promise may be the last scheduled evidence —
   after it, silence is the base rate.
3. **Preparedness decays.** The tier table is measured and frozen
   (batch 37), the ask pack is fresh at batch-39 close, gate
   states are current. Deferral past Round 5 design means seats
   401–500 are designed around two un-taken decisions, and any
   later revival pays re-verification (census assertion, gate
   re-evidence, wording refresh against intervening posts) before
   it pays anything else.
4. **What neither does not cost:** no weight movement is owed
   (declining is not evidence about the puzzle; LR = 1), no
   roster work is invalidated, and both decisions remain available
   later at re-verification cost. Neither is reversible; A-sent
   and B2-spent are not. That reversibility is its genuine value
   and the honest reason to choose it.

Record form if neither/deferred is chosen (coordinator files
verbatim): `Decision A: DEFERRED until <date/trigger> / DECLINED. Decision B1: DEFERRED until <date/trigger> / DECLINED. Decision B2: not taken until B1 gates pass. Neither-decision recorded <date>, costs §3.1–3.3 accepted, review trigger = <breakdown landing | batch-40 close | Round 5 launch | prize movement (stop-and-report, immediate)>, expiry = <date/batch>; silence before expiry = decision stands, not re-asked.`

## 4. Invariants held by this pack

Priceable ≠ authorised ≠ built ≠ run; deferred ≠ closed;
gross ≠ unique (no summed unique total is presented);
truncated > 0 blocks closure (no load-bearing count here is
truncated); measured zero ≠ UNSET (R2 L41–44 empty-by-supply);
no weight movement without a measured, truncated=0 basis; counts
only — no candidate strings, keys, or fragments; silence is not
approval (seat 390 §2). Open items carried from batch 39, named,
not dropped: breakdown INTAKE-NOT-LANDED, booking-convention flag
(mass-transfer vs m_K) ruling owed before booking any token-fork
answer (seat 384), gates G8/G9/G11 open (seat 388).

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**. NOT SOLVED.
- No contact made, none authorised by this file; no build, no run.

## Verdict

`DECISION-PACK-READY` (v4) with `NOT-SOLVED` appended: Gate A
`GATE-A-UNAPPROVED`, Gate B `GATE-B-NO-GO`, weights
K 6.4 / P 5.5 / N 88.1 verbatim. Recommendation, labelled as
such: sequence S1 — owner line A1 (bundle of three, public reply,
frozen text, one Q2 follow-up cap) behind the bounded breakdown
gate, plus B1 build commission in parallel, B2 (Option 2,
A + R1) only after solver gates pass and the A window closes.
The only blocker is the owner's one line per gate in §2 — or an
explicit neither record in §3 with trigger and expiry.
