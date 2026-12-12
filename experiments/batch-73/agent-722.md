# Agent 722 — Mirror skeleton: pre-registration template (Batch 73)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 610 agents, HEAD `6857fe0`, CI `48938885861` GREEN
(coordinator-supplied). Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0.

**LEDGER / DESIGN ONLY — NO MECHANISM RUN.** No mirror parameter
has landed, so nothing below is instantiated, executed, looked
up, or oracle-checked, and this file authorises none of those.
It is a fill-in pre-registration template: if a mirror parameter
ever lands, the blanks are completed and frozen *before* any
test, under the precedence rule in §1. Counts/hits only; no
candidate, fragment, scalar, or key material appears here or is
asked for. No local build/lint/test/grind was run; CI is judge.
This file is the seat's only write; coordinator commits.

Sources read: `agents/ROSTER8.md` header + Batch 73 section;
seat 713 §3 (mirror questions Q-M1–Q-M3 and arrival table);
Batch 48 gate record (ROSTER5: TRIGGER-GATED,
GATE-CLOSED-SKIP 2026-12-12, "no sourced mirror/skip parameter
(seat 449 audit)", seats 471–480 uncounted, late-run eligible);
`experiments/batch-72/README.md` (POST-READY-DRAFT, Gate A
closed, Batch 73 next, none run).

## 1. Precedence: this skeleton fills late-run Batch 48, it does not rival it

The single most important line in this template, fixed in
advance so a landing cannot be double-spent:

- A landed mirror parameter is a **late-run Batch 48 trigger**
  (ROSTER8 header: late runs of 46–49/55–58/61/63/67 pre-empt
  this roster, keep original seat numbers 471–480, queue at the
  next batch boundary — a gate opening mid-batch never
  interrupts an in-flight batch; **48 before 58** for
  mirror/skip-N mechanisms).
- Instantiating this skeleton therefore means: complete §3's
  template as the pre-registration *inside* late-run 48
  (mapping in §6), not launching a second, Batch-73-shaped
  mechanism batch alongside it. One landing, one bounded batch,
  counted once, under 471–480.
- If mirror and skip-N parameters land in the same answer
  event, Batch 48 already covers both (472–473 mirror, 474–475
  skip-N, shared 476–480): the two skeletons (this seat, seat
  723) are filled as two sections of one pre-registration, and
  aggregate LR is the strongest single statement, never the
  product (seat 713 §1).
- If a mirror parameter lands *after* Batch 48 has already run
  late for skip-N alone (or vice versa), that is a new trigger
  event, not a silent extension of the consumed batch: it
  routes to coordinator decision (Batch 58 dead-lane reopening
  shape, seats 571–580, is the standing vehicle; 48-before-58
  no longer applies because 48 is spent). This template is
  reusable verbatim for that case; its seat cost is then
  58's, not double-counted against 48.
- A hit, prize movement, or bar-passing separation at any
  point pre-empts everything: sealed-hit / stop-and-report
  first (ROSTER8 header), template abandoned mid-fill if
  necessary. Key material never committed.

## 2. Instantiation trigger: what counts as "a mirror parameter lands"

Per seat 713 §3 / seat 538, applied as a gate on the template
itself. The template may be instantiated **only** on:

| Arrival | Instantiate? | Route |
|---|---|---|
| Object + axis/operation + stage (+ count) all supplied, quoted, new vs `HINTS.md`, authenticated | **Yes** — grade-A candidate, LR ≤ 10 | Fill §3, freeze, late-run 48 |
| Dummy worked example on author-invented data, consistent, from which object/axis/stage are unambiguous | **Yes** — grade-A form, LR ≤ 10 | Transcribe slots from example into §3; example itself is the provenance |
| Object only, or axis only, or stage only | **No** | Partial parameter, LR ≤ 2; formalisation only, open slots named; **no sweep over the missing axis** to "complete" it |
| "Look in the mirror" / mirror image / emoji again (incl. the 2026-12-11 identical-grid image) | **No** | Theme / `REPEAT`, LR = 1; imagery is not an operation and no seat fills slots from a picture |
| Mirror claimed, object/axis refused ("won't say") | **No** | Evasion on the slot, LR = 1 |
| "Not used / metaphor" (Q-X1), referent unnamed | **No** | Negative/theme per seat 713 §2; capped shared Δ at most, only if a live rival dies |
| "Metaphor", referent named with a slot value | **No** (not here) | Re-route to the referent's slot/skeleton; classify there |
| Unauthenticated or community-supplied "parameter" | **No** | `ANS-UNVERIFIED` / not classifiable, LR = 1, however operational it looks |

Two traps pre-committed against: (i) the identical-both-sides
grid image makes "the mirror image" a repeat, not a value —
object + axis must arrive **in words or in a dummy example**;
(ii) a yes-answer to a solver-proposed mirror reading is not a
parameter (newness test, seat 713 rule 1) and does not
instantiate anything. Partial arrivals never instantiate a
"partial run": the missing slot is the whole point, and
sweeping it re-spends the enumerated mirror/dihedral space
that Batch 48 seat 472 explicitly does not re-run.

## 3. The template (copy, fill every blank, freeze before any test)

```text
MIRROR PRE-REGISTRATION — instantiated from seat 722 skeleton
Date frozen: ____  Frozen by (coordinator line): ____
Vehicle: late-run Batch 48 (seats 471-480) / Batch 58 (571-580) [circle one]
Batch boundary queued at: ____  (never mid-batch)

A. PROVENANCE (seat 471 trigger audit / seat 479 record)
   Verbatim quote: ____
   Locator + date + account: ____
   Authentication (primary capture from author account): ____
   Dedupe vs HINTS.md frozen at ____ : new / repeat [repeat = STOP]
   Classification (seat 538): grade ____  LR cap ____ (<=10; partial <=2 = no run)
   Answer event id (aggregate = strongest single statement): ____

B. SLOTS (seat 713 Q-M1/Q-M2; every slot sourced, none inferred)
   Object mirrored: ____        [whole grid / each row / read-off
                                 sequence / other-as-stated]
   Axis / operation: ____       [reverse order / flip as image /
                                 mirror each symbol / other-as-stated]
   Stage: ____                  [before selection / after selection /
                                 other-as-stated, vs which step]
   Count: ____                  [once / stated number of stages]
   Input pool + reading order feeding the operation: ____
   Output shape (what the mirrored thing then is / feeds): ____
   Dummy example supplied? Y/N; if Y, slots transcribed from it: ____
   Any slot blank, ambiguous, or picture-inferred = STOP (partial).

C. FORMAL CLASS (seat 472; seat-345 classes, sourced parameter only)
   Formal definition of the one class tested, in one paragraph: ____
   Equivalence/dedupe vs enumerated space: is this class already
     covered by the dihedral census / enumerated mirror combos?
     checked against: ____   verdict: new / already-enumerated [STOP]
   Variants NOT tested (named, to prevent silent widening): ____
   Symbol-level mapping, if operation is per-symbol: sourced? ____
     [unsourced mapping = missing slot = STOP, partial]

D. SCOPE + CAPS (frozen; no extension mid-batch)
   Classes tested: exactly the one class in C (count: ____)
   Candidate cap (count only, frozen): ____
   Priced space size (count only) and how priced: ____
   If priced space > cap: STOP-AND-REPORT for re-pricing;
     cap is a bug guard, not a target; no truncation read as null.
   Multiplicity: number of classes/looks priced into pass bar: ____
   Seat budget: within 471-480 (or 571-580); extra seats: 0 unless
     a new coordinator line names them.
   Time/rate: no hours quoted until a measured rate exists.

E. CONTROLS (seat 473; run FIRST, before the real class)
   Shuffled-input control: definition ____  expected: null
   Wrong-parameter controls (wrong axis / wrong object / wrong
     stage — at least the axis neighbour): ____  expected: null
   Synthetic/planted control if applicable: ____  expected: ____
   Control pass = observed null/failing as pre-registered in CI;
     a control that "passes" the mechanism = STOP, pipeline
     failure distinguished from mechanism failure (Batch 71 §705
     semantics); scratch runs never read as passes.
   CONTROLS-OPEN-CARRIED state at freeze: ____ (Batch 76 verdict
     if landed; open controls do not block this template but are
     recorded, and no SURFACE-NULL-style claim may be made).

F. PASS BAR + ROUTING (seats 476-478)
   Separation/pass bar vs controls, stated before any test: ____
   Author-plausibility + multiplicity audit (seat 349/476): ____
   If bar passes: surviving class priced into tiers (seat 477);
     LR still capped (<=10 statement; flip needs corroboration
     vs LR 20/30 bars) — a pass proposes, it does not flip alone.
   If bar fails / null as searched: lane closed-as-enumerated
     for THIS sourced class only; trigger consumed; negative-
     ledger entry (seat 478) closed vs conditional, gross only,
     never summed; searched vs priced vs deferred counts stated,
     subset null never read as full null.
   Counts-only logging throughout; no fragment/scalar/key in repo.

G. STOP RULES (any one stops the batch; §5)
   Sealed hit / claimed solve / key material: stop-and-report.
   Prize movement: stop-and-report, pre-empts roster.
   Provenance fails (unauthenticated / repeat / retracted): stop.
   Cap breach or priced-space overflow: stop, re-price, new line.
   Control failure: stop; do not "fix and continue" in-batch.
   Scope drift (new variant/axis/object proposed mid-batch):
     stop; that is a new trigger needing its own line.
```

## 4. Scope, caps, and controls — design notes behind the blanks

- **One class, as sourced.** The cap that matters most is not
  numeric: exactly the object/axis/stage/count combination the
  parameter states, once. Neighbouring combinations are
  controls (wrong-parameter) or named non-variants, never
  extra looks. This is what keeps a landed parameter from
  decaying into the enumerated mirror sweep already priced
  dead (dihedral census; mirror as one axis of the enumerated
  cross-product space) — seat 728's dead-lane screen applies
  at fill time, and §C's dedupe verdict is its checkpoint.
- **Numeric cap is filled, not pre-set here.** A skeleton
  cannot honestly name a candidate cap before the class is
  known; what it fixes is the *discipline*: cap + priced space
  frozen in §D before any test, overflow = stop-and-reprice
  under a new coordinator line, truncation never booked as a
  null, deferred remainder counted and named (Batch 48/58
  null-accounting shape). Any cap invented now would be a
  number in search of a mechanism.
- **Controls precede the real class and can kill the batch.**
  Shuffled + wrong-parameter controls returning null is the
  only evidence a later separation means anything; multiplicity
  (how many classes/looks the bar must survive) is priced in
  §D/F before, not explained after. If controls misbehave, the
  verdict is pipeline failure, not "mirror disproven" — and
  conversely a clean null with clean controls closes only the
  sourced class, not "mirror" as a theme.
- **No hours, no rate.** Until a measured rate exists (late-run
  47 territory), cost is stated in seats (§6) and counts only.

## 5. Stop rules (summary; §G of the template is operative)

Stop-and-report, in order of precedence: sealed hit / key
material → prize movement → provenance failure → control
failure → cap breach → scope drift. Every stop records counts
checked so far, which rule fired, and what state the lane is
left in (trigger consumed vs still live); a stopped batch is
never silently restarted or resumed under the same freeze —
resumption is a new coordinator line with a re-frozen template
(staleness revalidation if the freeze is more than one round
old, per ROSTER8 late-run rule applied by analogy).

## 6. Instantiation mapping and cost class

| Template section | Late-run 48 seat | Batch 58 seat (if 48 spent) |
|---|---|---|
| A provenance + §2 trigger gate | 471 (+479 record) | 571 |
| B slots + C formal class | 472 | 572–573 |
| D caps + F bar (freeze) | 472/476 (pre-reg before test) | 573 |
| E controls | 473 | 574 |
| Bounded test at frozen cap | 472/475-shape execution seat* | 575 |
| F routing / ledger | 476–478 | 576–579 |
| Synthesis | 480 | 580 |

\* Batch 48's roster lines fold the bounded test into the
formal-class seats (472/475) rather than naming a separate
execution seat as Batch 58 does (575); the coordinator line
that launches late-run 48 should name which seat carries the
test so counts have an owner. Flagged here, not resolved by
this seat — resolving it now would edit a gated batch's roster
on paper authority this seat does not have.

Cost class (for seat 729's table): **zero marginal seats
beyond the already-rostered late-run batch** — 10 seats
(471–480) if mirror lands alone or with skip-N, 10 seats
(571–580) in the spent-48 case. A partial arrival costs
formalisation only (1–2 seats inside whichever intake batch
classifies it) and instantiates nothing. No other skeleton in
Batch 73 may also claim these seats for the same landing.

## 7. What this skeleton deliberately does not do

- Does not enumerate mirror variants, rank objects/axes, or
  assign priors to slot values — that would pre-spend the
  sweep and contaminate the newness test seat 713 protects.
- Does not treat the mirror image, cartoon, or emoji as a
  parameter, a control, or evidence (LR = 1, repeat).
- Does not authorise author contact, post publication, a
  solver build, or any run: Gate A / B1 / B2 states are
  untouched, and even a grade-A landing only *proposes* the
  bounded batch — the coordinator/owner line launching
  late-run 48 is still required.
- Does not move weights: K 6.4 / P 5.5 / N 88.1 verbatim.

## Verdict

Mirror skeleton ready: instantiation trigger gated to a
sourced, slot-complete (object + axis + stage + count) or
dummy-example parameter per seat 713 §3, with partials,
imagery, repeats, and unauthenticated arrivals pre-classified
as non-instantiating; a copy-and-freeze pre-registration
template covering provenance, slots, one formal class deduped
against the enumerated dihedral/mirror space, frozen caps with
overflow-as-stop, controls-first (shuffled + wrong-parameter,
multiplicity priced), pass bar with LR caps below the flip
bars, tier/ledger routing, and ordered stop rules headed by
sealed-hit. **Late-run Batch 48 precedence is explicit:**
instantiation fills seats 471–480 at the next batch boundary
(48 before 58; mirror + skip-N share the one batch), creating
no parallel Batch-73 mechanism batch and no double-count; the
spent-48 case reuses the template under Batch 58. Nothing is
instantiated — no parameter has landed. Candidates checked:
**0**. Hits: **0**. NOT SOLVED.

## Next

1. Seat 727 (shared instantiation rules) and seat 728
   (dead-lane screen) may cite §1–§2 as the mirror instance;
   seat 729 books the §6 cost class; seat 730 synthesis
   records skeleton-ready, none instantiated.
2. If a mirror parameter lands (breakdown, post reply, author
   answer): classify under seat 713 §8 first; only a grade-A
   arrival fills §3, frozen before any test, inside late-run
   48 — never a mid-batch interruption, never an axis sweep
   to complete a partial.
3. If none lands: template archives with Batch 73; no
   calendar re-draft; Batch 48 stays GATE-CLOSED-SKIP,
   late-run eligible.
