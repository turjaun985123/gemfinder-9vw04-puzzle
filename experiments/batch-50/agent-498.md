# Seat 498 — Decision pack v5 (Decisions A/B)

**Gate A (author ask) is UNAPPROVED** — no owner approval lines
A1–A5 on record, so Batch 49 (seats 481–490) was recorded
GATE-CLOSED-SKIP and its seats were not counted. **Gate B (MITM)
is NO-GO** — solver UNBUILT, Run A NOT STARTED, no build or
session approval on record, so Batch 46 (Gate B1 solver build,
seats 451–460) and Batch 47 (Gate B2 run, seats 461–470) were
likewise GATE-CLOSED-SKIP, seats not counted; all three batches
may run late only if their gate opens. **Breakdown watch is
pending**: the author's promised breakdown is still
INTAKE-NOT-LANDED (batch-44/45 READMEs), so no breakdown
parameter has pre-empted the roster and no clarification
template is live. Cumulative 450 agents, candidates checked 0,
hits 0, NOT SOLVED, weights K 6.4 / P 5.5 / N 88.1 verbatim,
prize unmoved at last record (2026-12-12).

Brief for coordinator/parent only. This seat asks the owner
nothing directly, contacts nobody, authorises no send, build,
or run, and writes only this file. Counts only; no key material.
Sources: batch-39 README + seats 387–389, batch-44 README +
seats 431–435, batch-45 README + seats 445–446,
agents/ROSTER5.md skip records for batches 46–49.

## 1. Decision A — bundle-of-3 ask, owner lines A1–A5

Unchanged in price since seat 387 (batch 39): one outbound
message to the author asking up to three questions, none
requesting key material — (Q1) a worked dummy example of the
grey map on a fake grid, (Q2) the output's type/length/alphabet
and whether it is the WIF, part of it, or something
hashed/searched to reach it, (Q3) whether `9vw04` existed
before the grid or was taken from the key. It remains the only
named action that can reach the flip thresholds (LR ≥ 20
K-over-N, ≥ 30 P-over-N), and only indirectly: statement-LR is
capped ≤ 10 (seat 386 classification, 11 classes, silence
LR = 1); a parameter answer buys a corroborating test, and
only a control-beating test or a hit overturns N. Judgement
odds unchanged: ~70% theme/refusal/closeness, ~20% usable
partial, ~10% a parameter. Recommendation stands:
**bundle of three** (independent axes; the scarce resource is
the contact, not the word count; "even answering just one
would help"), public reply on X (timed to the breakdown post
if it lands in-window) over DM unless the owner prices privacy
of a parameter answer above reply odds and archivability.
Do not bundle beyond three; pool-identity (382) and
generator/tool (385) questions stay reserve material.

Approval is valid only for a frozen text quoted verbatim to
the owner, naming sender, channel, and follow-up cap; silence,
"continue", or approval of other decisions is not approval of
A, and any text change after approval lapses it. The five
owner lines (seat 387 §2, for the parent to present — one line
moves one gate):

- **A1 — approve the bundle (recommended form):** one message,
  exactly the three-question text shown, channel picked by
  owner (public reply / DM), owner-sent or explicitly
  delegated, at most one follow-up (Q2 alone) after 4 weeks of
  silence, then stop; no reserve questions, no second
  follow-up, no other channel without new approval.
- **A2 — approve one question only:** Q2 alone, exactly as
  shown, no bundling; no follow-up or one identical re-send
  after 4 weeks (owner picks), then stop.
- **A3 — approve with owner edits:** owner's edited text
  verbatim, sent once via named channel/sender, one follow-up
  maximum after 4 weeks. Edits adding questions or asking for
  anything from the real grid/key change the risk profile and
  are re-priced before sending.
- **A4 — defer with a named trigger:** deferred until the
  breakdown lands and is recorded, or a named date;
  re-presented then with breakdown content priced in. No
  contact before that. Open-ended deferral is drift, not A4.
- **A5 — decline, recorded:** no author contact, recorded as
  declined not pending; re-presented only on a named trigger
  (e.g. breakdown lands with ambiguous parameters, prize
  changes, owner asks).

Non-response is pre-committed: silence = LR 1, no weight
movement; 4-week window; one Q2 follow-up maximum if the
approval included it; then parked/closed with outcome class
recorded — no third message, no channel switch, no re-ask.
If the breakdown lands first and sharpens Q1/Q2, that is a
text change and approval is re-sought on the new frozen text.

## 2. Decision B — solver build, Option 2, gates G8/G9/G11

Unchanged in structure since seat 388, refreshed with
batch-45 pricing: **do not approve a run today, because there
is nothing to run.** Order is (B1) build commission first —
one compiled solver, one declared variant (tiled or untiled),
synthetic recovery + negative control + checkpoint/sealed-hit
legs CI-green on the exact checkout commit; then (B2) owner
approval of scope + session window + caps; then on the owner
PC, census assertion → synthetic self-test → benchmark gate,
real run in that session only if all three pass.

**Recommended scope when the ask is put: Option 2, Run A +
R1.** Run A frozen: L=36, F=169, tier12=66, distinct=1586,
p=2..9 ungated, planned ≈2^31.514 giant steps untiled. R1
L37–40: F_unique 348/346/338/336, whole tier ≈2^27.9,
**≈+8.0% over Run A alone** (batch-45 seat 443 refresh) —
cheap closure of the whole L37–40 tier. R1b novel L36
(F_unique=311, 2^30.9) makes A+R1+R1b ≈1.61× Option 2 and is
better taken as its own decision after the A+R1 verdict. R2
L41–44 is CLOSED empty-by-supply (F_unique=0). Run C is in no
option: whole R3 ≈46× Run A, R4 qualifiers ≈889× Run A
(seat 447) — separate later decision, not authorised today.
Sequencing inside the session: R1 only after Run A completes
null; a HIT/RELATION_HIT cancels everything after it
(sealed-hit protocol: stop, verify locally twice, seal, report
bare token + counts only, never key/fragment/scalar anywhere);
an incomplete stage blocks the next; per-tier counts and
verdicts never merged.

Open gates that decide B (seat 388 table, batch-44/45 state):

- **G8 — compiled loop, flag contract, exit codes: OPEN,
  solver UNBUILT.** Spec is frozen; a pure-Python giant loop
  is FAIL by construction. One update since v4: the exit-code
  table is now settled and implemented in the harness record
  (seat 435, CI 48935520090 GREEN) as **0 completed null /
  2 HIT or RELATION_HIT / 3 precondition-or-refused /
  4 paused-resumable / 5 internal** — the build must honour
  exactly this table, not seat 388's earlier 0/2/3/4 sketch.
  While G8 is open, do not ask the owner to benchmark or
  approve a non-delivery.
- **G9 — benchmark + RSS gate on owner PC: OPEN, unpassable
  today (no solver).** Window `W` declared by the owner
  *before* the benchmark; measured rate must project
  `T_upper ≤ W` under 4096 MiB peak RSS, zero swap, rate
  ≥ 100k units/s, threads 6 frozen (12 only as declared
  deviation). FAIL/CONDITIONAL stops the session for a new
  declared decision — never a silent scope downgrade, window
  extension, or multi-day run.
- **G11 — owner approval for the PC session: OPEN, not
  granted.** The exact ask/reply wording is seat 388 §4
  (commit, variant, Option 1/2/3, `W`, caps, sealed-hit
  protocol; brackets filled before the owner replies; silence
  is not approval; approval of one option is not approval of
  a wider one; no Run C, no author contact, no extension if
  the bench is fast). A green G1–G10 table makes the ask
  exact; it does not grant it. G7 (variant integrated
  end-to-end) and G10-as-implementation (sealed-hit embodied)
  are likewise OPEN until the B1 build lands.

## 3. Sequencing

Seat 389's recommendation stands, now with its predicted
state realised: **S1 — A behind a bounded breakdown gate, B1
build in parallel, B2 session after A's response window
closes or a parameter lands.** A and B are independent
instruments with one asymmetric interaction: a parameter
answer can resize/retarget/moot a B session; a B null barely
changes A's wording. Safe parallelism is A-send ∥ B1-build;
the overlap to exclude is A-window ∥ B2-session. If the owner
declines A, S1 collapses to S2 (B first) cleanly; if B is
declined, A stands alone. Breakdown watch interacts only
informationally: it gates A briefly and boundedly (decision
taken regardless; send as-is or defer to a named expiry —
never open-ended waiting), does not gate B1, and a breakdown
parameter triggers a declared B2 re-freeze, never a silent
widening. Prize movement or a claimed solve pre-empts A, B,
and the roster (stop-and-report). Batch 48 (mirror/skip-N)
also sits GATE-CLOSED-SKIP for want of a sourced parameter
(seat 449 audit) — it is trigger-gated, not a decision the
owner can open by approval alone.

## 4. Doing neither — now the realised default, still a decision

No A-line and no B approval are on record, so "neither" is
currently true by default, not by recorded choice. Seat 389
§2's costs apply and are no longer hypothetical:

1. **The two whole-game instruments stay holstered.** Batches
   46/47/49 skipped; the programme advanced to ledger
   synthesis (Batch 50) exactly as ROSTER5 designed. No ledger
   batch reaches N's flip price; weights K 6.4 / P 5.5 /
   N 88.1 are the expected steady state. That buys ledger
   completeness and trigger-watch, not flip probability, and
   must not be mistaken for progress toward a solve.
2. **Time is not neutral.** The prize sits at a public address
   in a public puzzle; another solver who asks or runs first
   can take it (no rate claimed; direction one-way). Author
   hint cadence has decayed and the breakdown promise may be
   the last scheduled evidence; a later ask meets an author
   further from the construction.
3. **Preparedness decays.** Tier table, ask pack, and gate
   states are current as of batches 44–45; revival later pays
   re-verification (census assertion, gate re-evidence,
   wording refresh against intervening posts) before anything
   else. Skipped batches may run late, but their seat specs
   age.
4. **What neither does not cost:** no weight movement is owed
   (declining/defaulting is not evidence, LR = 1), no roster
   work is invalidated, and both decisions remain available
   later at re-verification cost. Reversibility is its genuine
   value — A-sent and B2-spent are not reversible.

Coordinator action (not an owner ask from this seat): record
the state explicitly — "A neither approved nor declined, B1/B2
not approved, as of [date]; review trigger = breakdown
landing | Round 6 launch | prize movement; expiry = [date/
batch]" — so silence reads as compliance with a recorded
decision, not an open question re-asked every batch. A
deferral without trigger and expiry defaults to
neither-by-default, named as such.

## 5. New items since v4

Four decision-relevant items landed in batches 44–45 that v4
did not carry. None opens Gate A or B; each is its own narrow
decision or parent leg, and none is implied by approving
another.

- **H2 hash-lane execution decision (seat 445).** H2 is now
  fully designed and priced: MIRROR / POST / PREFIX cells
  (L37–40, PREFIX L37–39), caps 20,000 real + 20,000 control
  direct checks + 100,000 enumeration, controls mandatory,
  Phase-0 census before any oracle contact, automatic
  re-close if caps do not fit. Execution is decision-gated
  and **not run**; no checker written. The decision needed
  is explicit and narrow: an owner/coordinator line naming H2
  execution authorises H2's ≤40,000 direct checks only — not
  author contact, not solver build, not any MITM run. H1 is
  CLOSED as run (hits 0; per-cell counts recovered by seat
  444: new_real_total=2, L40 only, controls new=2 each), so
  H2 would not merge into an unknown H1. If the gate never
  opens, H2 stays a priced deferred row — deferred ≠ closed,
  unrun never reported as null.
- **Tail p=11 declared decision (seat 446).** Tail states
  refreshed, no input movement: p=10 ADMISSIBLE as its own
  priced row alongside a declared family run (expected
  2^28.667 at F=169; admissible is not approved, and p=10 is
  not inside frozen Run A p=2..9); **p=11 DECLARED-DECISION
  only** — gate-testing and recording survivors is free, but
  searching any passer needs a prior explicit owner decision
  naming p=11, on recorded evidence (placement-specific
  motivation independent of the gate; a survivor count alone
  is not evidence, controls pass at the same 0.450% rate).
  One passer costs ≈1.24× the whole Run A giant, which is
  exactly the spend a declared decision exists to own; no
  such decision and no independent motivation are on record,
  and a generic Run A / Gate B approval does not carry p=11
  with it. p≥12 DEAD at family scale, not deferred, not
  re-spent without a named trigger.
- **Gate negative controls outstanding (seat 434).** The
  census, relation (behavioural + static), and inventory
  gates landed as permanent CI steps and are green
  (CI 48935520090, batch 44; CI 48935921385, batch 45), but
  negative controls A/B/C — scratch artefacts that must turn
  each gate red, then be removed — have **not been run**, so
  the census-gate and relation-gate items stay OPEN until
  observed in CI. This is a coordinator/CI leg, not an owner
  decision; it blocks no decision in this pack, but it bounds
  what any future execution report (H2 included) may claim
  about gate strength. A gate never seen to fail is priced as
  unproven, however green.
- **Parent live-browser legs (seats 431–433).** Three
  provenance items are seat-complete but item-OPEN and cannot
  be closed by programme seats: (431) mirror PNG
  2026-12-11 still missing (sources 28 .md / 26 .png, 0 files
  for that status; public fetch blocked, search 0 relevant) —
  parent leg: live-browser download of the original image;
  (432) breakdown-promise verbatim copy recovered from HINTS
  row 29, provenance coordinator-record, but the promise
  screenshot is still OPEN — parent live-browser leg;
  (433) HINTS row 12 (2025-01-13 gloss) has 0 .md, 0 .png,
  0 status ID, 10 public queries 0/10 — parent leg:
  live-browser replies check around 2025-01-13, else mark
  gloss-only. Until landed, none of the three is citable as
  sourced; in particular "identical both sides" for the
  mirror image remains transcription-level, and H2's MIRROR
  cell must not cite the missing image as sourced.

## 6. Headline for the coordinator

Decision pack v5 headline: **both flip-path gates are closed
by absence of an owner line, not by evidence** — Gate A
UNAPPROVED (Batch 49 skipped), Gate B NO-GO with solver
UNBUILT (Batches 46/47 skipped), breakdown INTAKE-NOT-LANDED
with watch pending; the ask (bundle-of-3, lines A1–A5) and
the build-then-session path (Option 2 A+R1 at ≈+8%, gates
G8/G9/G11 named) are decision-ready at unchanged prices, S1
sequencing stands, neither-by-default is the realised state
with its costs now accruing, and four narrower items (H2
execution, p=11 declared decision, gate negative controls,
parent live-browser legs) wait on their own lines/legs, none
implied by any other. One owner line moves exactly one gate;
until one exists, the programme correctly stays on ledger
work and no seat improvises contact, a build, or a run.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
