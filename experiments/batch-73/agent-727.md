# Agent 727 — Shared instantiation rules for mechanism skeletons

Status: NOT SOLVED. **Candidates checked by this seat: 0. Hits: 0.**
Design/paper only: no mechanism run, no lookup, no oracle, no gated
execution, no shared file edited, no commit from this seat. Sources
read: `agents/ROSTER8.md` (header pre-emption rule + Batch 73),
`experiments/batch-72/agent-715.md` (intake routing), and
`experiments/batch-72/README.md` (POST-READY-DRAFT, cumulative 610
agents, CONTROLS-OPEN-CARRIED). Weights carried verbatim:
**K 6.4 / P 5.5 / N 88.1, Δ = 0.**

Purpose: the shared rules under which any Batch 73 skeleton (seats
722–726: mirror, skip-N, rainbow-table, BSGS, token/mask) may be
instantiated **if** a parameter lands. No parameter has landed, no
skeleton is instantiated by this seat, and these rules authorise
nothing by themselves: instantiation additionally needs the
coordinator/owner line named in §2. A skeleton is a template, not a
trigger.

## 1. What counts as a landed parameter (entry condition)

Instantiation may be *proposed* only when intake (seat 715, or
late-run Batch 61 / Batch 77 intake) records a statement passing all
four seat-538 tests: **quoted** verbatim with locator/date,
**slot-valued** for one named skeleton slot, **new** after dedupe
against `HINTS.md`, the originating post/thread, and prior intake,
and **authenticated** as the author's (primary capture; solver
proposals, unverified screenshots, and author endorsement without an
anchored claim never qualify — 715 §§1, 4). Consequences by intake
state (715 §6):

| Intake state | Instantiation |
|---|---|
| `AUTHOR-PARAMETER` (≥1 grade-A statement, tests complete) | One bounded batch may be proposed (§§2–4) |
| `AUTHOR-PARTIAL` (slots filled, none grade A) | Formalisation only; open slots listed by name; checking 0; no batch |
| `AUTHOR-THEME-ONLY`, silence, `NOT-POSTED` | Nothing; theme LR = 1, silence is not data |
| `INCONCLUSIVE` (default on any gap) | Nothing; missing evidence never upgrades |
| `CLAIM-STOP` | Sealed-hit rule (§6) outranks instantiation entirely |

Missing slots stay missing. No seat fills an open axis from a solver
reply, from ingenuity, or from a dead lane's favourite values; a
parameter that needs invention to become runnable has not landed.
Pricing is unchanged: partial LR ≤ 2, complete-spec LR ≤ 10, flip
bars LR ≥ 20 / ≥ 30 above any statement-alone cap — the statement
routes to a batch; it does not flip weights, and no seat runs a
lookup on the strength of a reply (715 §4).

## 2. Pre-emption and precedence (before sizing)

Per the ROSTER8 header: a hit, a parameter-bearing author/breakdown
statement, or a bar-passing separation pre-empts everything
remaining — sealed-hit/stop-and-report first (§6), then **one**
bounded pre-registered batch sized to the mechanism, then resume at
the next unrun batch. A gate opening mid-batch never interrupts an
in-flight batch; the instantiation queues at the next batch boundary.

Precedence checks, in order, recorded in the batch's first seat:

1. **Late-run gated batches first.** Mirror/skip-N parameters route
   to late-run Batch 48 (48 before 58 for mirror/skip-N mechanisms)
   if its gate has opened; the Batch 73 skeleton is the fallback
   template, not a way around a gated batch. Likewise a BSGS
   parameter does not discharge solver-build Gate B1, and a
   rainbow-table target does not authorise a build — each gate keeps
   its own owner line.
2. **One mechanism per batch.** If several parameters land together,
   the batch instantiates the single strongest (grade, then
   dependency order); the rest queue as named open slots. Aggregate
   LR is the strongest single statement, never a product or sum
   (715 §4). Mechanisms are never combined to manufacture scope.
3. **Coordinator/owner line.** The batch launches only on a recorded
   line naming the mechanism, the quoted parameter it instantiates,
   and the scope cap. The skeleton, this file, and the intake record
   are inputs to that line, not substitutes for it.
4. **Staleness revalidation.** If instantiation happens more than one
   round after the skeleton froze, the first seat revalidates the
   skeleton's scope/caps/controls against archive drift before any
   lookup (mirroring the ROSTER8 rule for late-run 63/67); drift
   beyond the frozen cap kills the instantiation as stated rather
   than extending the cap.

## 3. One bounded batch, sized to the mechanism

The batch is sized by the mechanism, not defaulted to ten seats and
never expanded mid-flight. Sizing is declared in the pre-registration
(§4) as a seat budget with a hard cap:

- **Fixed seats (always):** 1 intake/precedence audit (§§1–2), 1
  pre-registration freeze, 1 controls seat (§5), 1 synthesis seat.
- **Variable seats:** execution slices only as the frozen scope
  requires — a narrow parameter (one slot value, small frozen bound)
  is a small batch; a wide one is capped, not stretched. If the
  honest scope exceeds the cap, the batch runs the capped slice and
  records the remainder as unrun scope, or does not launch pending a
  new owner line. It never silently widens.
- **Hard ceiling:** one batch. A negative or inconclusive outcome
  closes the instantiation; a second batch needs a *new* landed
  parameter or a new owner line naming why. No calendar re-run, no
  "one more slice" accretion.
- **Cost honesty:** seats are the unit until a measured rate exists;
  no hours are quoted for any run leg before that (seat 729 table).
  Counts of seats are counts of seats that actually ran; skipped or
  gated seats are uncounted.

## 4. Pre-registration freeze (before any checking)

Before controls or candidates, one seat freezes, in the batch
record: the quoted parameter and its intake provenance; the skeleton
and slot instantiated; exact scope and caps (bounds, slice sizes,
candidate ceiling); dedupe/dead-lane screen result (seat 728 — no
grey/generator/zoo/algebra/simulation re-spend, no seat-536 §2
rename, without its named trigger); controls to be run (§5); stop
rules (§6); counts format (§7); and the verdict vocabulary (hit /
lane-qualified negative at cap / inconclusive / aborted, with what
each would and would not prove). After the freeze, scope changes
require aborting and re-registering under a new owner line — never
an in-batch edit. Ambiguity discovered mid-batch defaults to
inconclusive, not to the more interesting reading.

## 5. Controls first

No candidate is checked until controls pass. Order inside the batch
is fixed: intake audit → pre-registration → **controls** → bounded
execution → synthesis.

- **Standing state:** CONTROLS-OPEN-CARRIED (Batch 71 design;
  Batch 76 execution is coordinator/ruling-gated, control C
  coordinator-executable, controls A/B behind the B-route ruling).
  An instantiation batch does not inherit closed controls it does
  not have: its controls seat either runs the mechanism-relevant
  controls under the Batch 71 protocols or records them UNRUN with
  the blocker named — and UNRUN controls mean the execution seats do
  not run. Readiness is not waived because a parameter is exciting.
- **What must be shown:** the pipeline detects what it claims to
  detect (planted-fixture / positive control observed behaving as
  designed in CI) and rejects what it must reject (negative control;
  planted failure observed failing). Scratch runs are never read as
  passes. Fixtures carry no key-shaped material; fixture and artefact
  accounting is counts-only.
- **Failure semantics:** a control failure is a pipeline result, not
  a puzzle result. It aborts execution, is recorded as
  control-failure vs pipeline-failure distinguished (Batch 71 seat
  705 semantics), and authorises no candidate checking "to see".
  Fixing the pipeline is a new pre-registration, not a continuation.
- **CI is the judge:** controls and any execution verify in CI;
  seats run no local builds, linters, tests, or grinds. A red CI is
  read before code is touched; green is claimed only for the exact
  commit observed.

## 6. Sealed-hit and stop rules

The sealed-hit rule (715 §2, from seat 301 §6) applies at every
stage, including mid-execution:

1. **Trigger:** any hit, claimed solve, or key/WIF/scalar/seed-shaped
   material, from intake or from the batch's own checking.
2. **Stop immediately.** Freeze the batch; do not copy, transcribe,
   screenshot, quote, or reconstruct the material in any file,
   commit, or report. A capture made before recognition is
   quarantined uncommitted and flagged to the coordinator/parent for
   deletion, recorded by name/date/reason only.
3. **Do not test it.** No seat imports, derives, or oracle-checks
   claimed material. Verification is the owner's sealed-hit
   protocol, owner-run, reported in chat only. (A hit produced by
   the batch's own frozen pipeline is reported the same way:
   counts and metadata, never the material.)
4. **Record metadata only:** source lane, locator/date, claim type,
   and prize-movement state via the parent two-source explorer leg
   (seats do not fetch it). Claim + prize unmoved, claim + prize
   moved, and prize moved + no claim are reported distinctly, never
   merged. **Solved** is recorded only on owner-confirmed oracle
   verification; hitting material is never printed or committed even
   then. The standing "don't stop" order does not override this.
5. **Resume** only on owner direction, at the next unrun roster
   batch; the interrupted instantiation does not silently continue.

Non-hit stop rules, any of which ends execution seats (synthesis
still records the state): frozen cap reached; control failure or
UNRUN controls; scope drift or parameter reinterpretation needed;
dedupe/dead-lane screen fails on re-check; CI red unresolved within
the batch; authentication or provenance of the parameter collapses.
Stopping is a recorded verdict, not a failure to be argued around.

## 7. Counts only

Every artefact of an instantiation batch — seat files, CI logs,
synthesis, chat reports — carries counts and hits only: candidates
checked (gross and unique stated separately, never summed across
lanes), hits, control counts and outcomes, seats run vs capped,
scope run vs frozen scope, open slots by name. Never candidates,
fragments, scalars, keys, or reconstructing paraphrases. A negative
is lane-qualified and cap-bound ("0 hits in N checked under frozen
scope S"), entered in the negative ledger gross-only and never
summed into a puzzle-level null; it moves no weights without a named
trigger. Zero grade-A rows, zero hits, and an aborted batch are all
clean, reportable results.

## 8. Close-out and resume

The synthesis seat records, in order: entry condition and precedence
outcome (§§1–2); frozen scope vs scope actually run; controls state
(passed / failed / UNRUN with blocker); counts (§7); verdict in the
§4 vocabulary; weights Δ table or verbatim carry; and what remains
open by name (queued parameters, unrun scope, gate states). Then the
programme resumes at the next unrun roster batch with original seat
numbers; skipped gated batches keep late-run eligibility on the
ROSTER8 terms. Nothing about a completed instantiation — positive,
negative, or aborted — authorises the next one.

## Verdict

**SHARED-INSTANTIATION-RULES-READY / NONE-INSTANTIATED — NOT
SOLVED.** Any Batch 73 skeleton instantiates only behind a landed
parameter (quoted + slot-valued + new + authenticated; theme,
solver proposals, and partial slots never qualify), late-run/gate
precedence, and a coordinator/owner line naming mechanism, parameter,
and cap. Instantiation is exactly one bounded batch sized to the
mechanism (fixed audit/freeze/controls/synthesis seats plus capped
execution slices, no mid-flight widening, no second batch without a
new parameter or owner line), pre-registered before checking, with
controls first — UNRUN or failed controls mean no candidate is
checked — under the sealed-hit/stop rule at every stage and
counts-only reporting throughout. No parameter has landed; nothing
here is instantiated or authorised. Weights K 6.4 / P 5.5 / N 88.1
carried verbatim, Δ = 0. Candidates checked: **0**. Hits: **0**.
NOT SOLVED.

## Next

1. Seats 728–730: dead-lane screen, cost table, and synthesis
   consume §§1–8 as the shared frame for the five skeletons.
2. If a parameter lands: intake classification first (715), then
   §§2–3 precedence and sizing, then the owner line — never a seat
   lookup on the strength of a statement.
3. If none lands: these rules archive with the skeletons; no weight
   movement, no calendar re-draft.
