# Agent 709 — Owner/coordinator one-line options: rule B-route / run C only / defer (Batch 71)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 590 agents at Batch 70 close, HEAD `f93cdb4`, CI
`48938548042` GREEN (coordinator-supplied). Weights
K 6.4 / P 5.5 / N 88.1 verbatim, LR = 1.

**DRAFT ONLY.** This file drafts wording for the coordinator /
parent to present. It authorises **no control run, no lookup,
no oracle contact, no author contact, no build, and no other
execution**, and it asks the owner nothing directly. No line
below is in force until the owner (or, where stated,
coordinator) sends that line, brackets filled, and it is
recorded with signer and date. Silence, "continue", the
standing order, or approving any other gate is **not** a
ruling: **one line moves exactly one control decision**
(seat 679, after seat 589). Counts/hits only; no candidate,
fragment, scalar, or key material. No local build/test/grind
was run for this seat; CI is judge. This file is the seat's
only write; coordinator commits.

Sources read: `agents/ROSTER8.md` header + Batch 71 (seat 709)
and Batch 76 gate; seat 633 (four B-route ruling options);
Batch 68 decision pack — README + seat 679 §2.2/§5 (owner
one-lines, one-line-one-gate, defer-needs-trigger);
`experiments/batch-70/README.md` (SYNTHESIS-V7, controls open,
B-route ruling owed). Supporting state: Batch 64 README +
seats 632/634 (A queued behind the B ruling per seat 587
sequencing; C coordinator-executable, no ruling needed).

How to use (seat 679, unchanged): copy **one** line, fill
every bracket, delete the unchosen alternatives inside it.
A line with a bracket left blank, or both alternatives kept,
is not a decision. Defer lines must name a trigger or date —
open-ended deferral is drift / neither-by-default, recorded
as such. Wanting two families below (e.g. rule B **and** run
C) means sending **two** lines, separately recorded; no line
here bundles them.

State the lines decide over, unchanged since Batch 64/70:
controls A/B/C all STILL-OPEN, 0 observed failing in CI,
CONTROLS-OPEN-CARRIED; green main CI proves only that the
clean tree passes, never that a gate can go red; scratch or
static results are never read as passes (seats 632–634).
Batch 71 is LEDGER/design with no flip path; Batch 76
(controls execution, readiness flip only, no puzzle flip)
launches only on a coordinator line for control C and/or a
B-route ruling for A/B, with the Batch 71 run-book unchanged
(ROSTER8 seats 751–760) — otherwise it is GATE-CLOSED-SKIP,
seats uncounted.

---

## 1. Rule the B-route (owner/coordinator ruling; seat 633 verbatim cores)

Seat 633's four options are preserved verbatim as the core
of options 1a–1c; 633's option (iv) (defer B) is not
duplicated here — it collapses into family 3 below, so the
same decision is never offered twice under two numbers.
The scope clause after each core is new drafting for this
seat and tightens seat 679 §2.2 (which read a ruling as
authorising the seat-512 protocol): under ROSTER8 the ruling
is the Batch 76 **launch gate**, so ruling ≠ execution here,
mirroring adoption ≠ execution in seat 679 §§3–4. A
coordinator wanting one-step ruling-plus-execution must say
so in a new line, not reinterpret a ruling line afterwards.
Control A rides this ruling only as sequencing (seat 587:
A queued behind B, though A itself needs no route ruling,
seat 632); the ruling decides nothing about A's closure bar
(seat 514 third-plant ambiguity, seat 703's paper scope).

- **1a — public scratch branch (strongest evidence; brief
  public exposure of a planted declaration, shortest
  lifetime):**
  > "Control B route: public scratch branch, shortest
  > lifetime, seat-512 §3-4 protocol binding; recorded
  > [signer, date]; this rules the route only — execution
  > still needs the Batch 76 coordinator line against the
  > frozen Batch 71 run-book [commit], and authorises no
  > puzzle search, no other control, and no other gate."
- **1b — private mirror (no public exposure; weaker than
  this repo's CI, so acceptance as closure evidence must be
  explicit, seat 633):**
  > "Control B route: private mirror with identical
  > verify.yml, accepted as closure evidence for seat-434
  > §4 item 3; recorded [signer, date]; this rules the
  > route only — execution still needs the Batch 76
  > coordinator line against the frozen Batch 71 run-book
  > [commit], and authorises no puzzle search, no other
  > control, and no other gate."
- **1c — private mirror first, then public confirmation
  (most runs; mirror rehearsal plus this-repo evidence):**
  > "Control B route: private mirror first, then one public
  > confirmation run per form; recorded [signer, date];
  > this rules the route only — execution still needs the
  > Batch 76 coordinator line against the frozen Batch 71
  > run-book [commit], and authorises no puzzle search, no
  > other control, and no other gate."

Consequence of any 1a–1c line: the B-route blocker is
removed and Batch 76 may launch for A/B once its coordinator
execution line lands; until the runs are observed failing
in CI with run IDs recorded, A/B remain STILL-OPEN and
CONTROLS-OPEN-CARRIED stands. A ruling alone closes
nothing, moves no weight, and does not touch control C.

## 2. Run C only (coordinator line; no ruling needed)

Control C is the one control executable today: protocol
frozen (seat 513 §3 via seat 634; Batch 71 seat 702 design),
no fake-marker public-repo risk, blocker is coordinator
execution only (ROSTER8 seat 701). This line is therefore
coordinator-sendable without an owner ruling — but it is
still a line that must actually be sent and recorded; this
draft does not send it.

- **2 — execute C, nothing else:**
  > "Control C only: coordinator to execute the frozen
  > seat-513 §3 / seat-634 protocol as designed in Batch 71
  > [run-book commit] in Batch 76 [or: coordinator session
  > on (date)], counts/hits-only recording (run ID, failing
  > step, scratch SHA; scratch deleted after observation,
  > main untouched); a green planted run is a gate defect —
  > record it, C stays OPEN, stop, do not plant stronger;
  > controls A/B remain STILL-OPEN, the B-route ruling
  > remains owed, and this authorises no other control, no
  > puzzle search, and no other gate; recorded [signer,
  > date]."

Consequence: at most one control closes (relation gate
proven able to go red); the static and census gates stay
unproven, CONTROLS-OPEN-CARRIED stands for A/B, SURFACE-NULL
stays forbidden, and no weight moves. "C passed" must never
be reported as "controls closed".

## 3. Defer (recorded, with trigger; seat 633 (iv) + seat 679 §5)

Deferral is a decision only if recorded with a named
trigger or date and an expiry; otherwise the realised state
is neither-by-default and must be recorded as such, not
upgraded to a decision after the fact. No permanent-decline
line is offered here: declining controls outright would need
its own wording and is not smuggled into a defer line.

- **3a — defer B-route only (C unaffected either way):**
  > "Control B deferred until [named trigger / date];
  > CONTROLS-OPEN-CARRIED stands for A/B meanwhile;
  > re-present the seat-633 route options then; this line
  > decides nothing about control C or any other gate;
  > recorded [signer, date]."
- **3b — defer all controls (the recorded-neither form,
  controls scope only — it bundles no other gate, unlike
  seat 679 §5's whole-pack line):**
  > "Controls deferred: A/B/C not executed and the B-route
  > not ruled, CONTROLS-OPEN-CARRIED stands, as of [date];
  > review trigger = [named trigger / date]; expiry =
  > [date / batch]; Batch 76 is GATE-CLOSED-SKIP unless a
  > family-1 or family-2 line lands before it; recorded
  > [signer, date]."

Consequence: no readiness flip, no control closes, Batch 76
skips cleanly with seats uncounted if no other line lands,
and the item re-presents at the named trigger — silence
past expiry is drift, not a renewed deferral.

---

## Decision table (what each line does and does not do)

| Line | Unlocks | Does not authorise / close |
|---|---|---|
| 1a/1b/1c rule B-route | Batch 76 A/B launch gate (with its coordinator execution line) | Any run by itself; control C; closing A/B without observed-red records; any puzzle search or other gate |
| 2 run C only | C execution in Batch 76 / named coordinator session | A/B execution; the B-route ruling; reporting controls as closed; any other gate |
| 3a defer B | Recorded pause on the ruling until trigger | C either way; closing or killing A/B; silence past expiry as consent |
| 3b defer all | Recorded neither-state; clean Batch 76 skip | Any execution; reporting controls null/dead; bundling other gates' decisions |
| No line (silence) | Nothing — CONTROLS-OPEN-CARRIED, Batch 76 GATE-CLOSED-SKIP | Selecting a route, a deferral, or an execution by default |

Lapse rule (all families): a line naming a run-book commit
lapses if the Batch 71 design (seats 701–708, synthesis 710)
changes the protocol it references — re-present against the
frozen text rather than executing under a stale line.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Draft only — no control run, lookup, or other execution
authorised or performed; no shared-file edit, no commit;
this file (`experiments/batch-71/agent-709.md`) is the
seat's only write; coordinator commits.
