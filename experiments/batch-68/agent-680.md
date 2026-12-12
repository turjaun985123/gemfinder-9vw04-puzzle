# Seat 680 — Batch 68 synthesis template (fail-closed)

Candidates checked 0, hits 0, NOT SOLVED. Authorises nothing:
no gate opened, no run, no search/census/enumeration, no
lookup, no oracle, no solver build, no author contact, no
T/S adoption. Counts/hits only; never fragments, scalars, or
keys. No shared file edited; no commit (coordinator commits,
CI is judge). No sibling batch-68 files read by this seat —
seats 671-679 run in parallel; this is a fill-in template,
not a verdict on them.

State at writing: HEAD d6801e5, cumulative 560 agents at
Batch 66 close (REFRESH-COMPLETE, S2/S5/S4 adoptable as
drafted, adoptable != adopted, hits 0); Batches 61, 63 and
67 GATE-CLOSED-SKIP, their seats uncounted. Batch 68 class
per `agents/ROSTER7.md`: STATE-CHANGE-GATED LEDGER, no flip
path, authorises nothing — "Decision-pack refresh"; seat 680:
"gate table one line per gate, decision pack ready for
Batch 70, or GATE-CLOSED-SKIP record". Weights K6.4/P5.5/
N88.1 verbatim, no movement (§4).

Carried-in pack (batch-59 README, verdict DECISION-PACK-READY
/ ALL GATES CLOSED by absence of owner lines, not by
evidence): Gate A UNAPPROVED, A1-A5 absent; Gate B1 ABSENT/
NO-GO, solver UNBUILT, G8/G9/G11 open; Gate B2 ABSENT, G11
not granted, benchmark unmeasured, Run A+R1 priceable only,
no hours until measured rate; H2 / tail p=10 / p=11 / Run C
owner lines absent, batches 55-57 GATE-CLOSED-SKIP, p>=12
dead; skipped seats then 80 uncounted (46-49, 55-58); watch
trigger-only, no calendar rounds; CONTROLS-OPEN-CARRIED,
provenance legs open; UNSET/deferred CARRY-UNCHANGED. Since
Batch 59, on record: Batch 62 T-pack (T2 paper-killed, T1/T3
drafts frozen unadopted), Batch 64 controls/provenance
carried, Batch 65 PRICEABLE-WITH-UNSET-CELLS carry-unchanged,
Batch 66 S-refresh above, Batch 67 GATE-CLOSED-SKIP (no
adoption line). Nothing above is upgraded by this template;
coordinator upgrades a gate only from a landed 671-679
artefact naming the owner line / detector delta / late run /
T/S outcome, never from elapsed batches, re-quotation, or
absence. A refreshed pack is not an opened gate: opening is
an owner/coordinator line naming the gate (§5), taken
nowhere in this batch.

## 1. Gate table — one line per gate (coordinator fills)

Exactly one line per gate, filled only from the landed seat
named. Each line states: state word (§2), the owner line /
trigger present or absent by name, late-run batch status,
and what would open or close it. Any gate line left blank,
ambiguous, or unprovenanced forces INCOMPLETE (§2) and that
gate is CLOSED by default. Silence/theme is never an owner
line; an unrun leg is never a null.

- Gate A (author ask): ___ — A1-A5 present/absent each named,
  late-run Batch 49 status, silence/theme rules unchanged
  (672); open only on the named owner line, else CLOSED.
- Gate B1 (solver build): ___ — solver UNBUILT or built,
  G8/G9/G11 state, late-run Batch 46 status (673); B1 does
  not open B2.
- Gate B2 (MITM session): ___ — G11 granted or not, benchmark
  measured or not, late-run Batch 47 status, Run A+R1 price
  one line, no hours until measured rate (673).
- H2 execution: ___ — owner line present/absent, late-run
  Batch 55 status, prerequisites named (674).
- Tail p=10/p=11 extension: ___ — owner line present/absent,
  late-run Batch 56 status, A+R1 verdict + measured rate
  prerequisites named, p>=12 dead (674).
- Run C: ___ — owner line present/absent, late-run Batch 57
  status, prerequisites incl. R3 composition scope blocker
  named (674, 678).
- T-row adoption (T1/T3; T2 paper-killed): ___ — adoption
  line naming row(s) present/absent, Batch 63 GATE-CLOSED-
  SKIP carried or superseded by named artefact (671/675);
  unadopted rows are not run.
- S-row adoption (S2/S5/S4 adoptable; S3 gated; S6/S7/S8
  carried): ___ — adoption line naming row(s) present/absent,
  Batch 67 GATE-CLOSED-SKIP carried or superseded by named
  artefact, ranking S2 > S5 > S4 > S6 > S3(gated) > S7 > S8
  verbatim or Δ sourced (671/675); adoptable != adopted.
- Trigger gates (Batch 58/61; mirror/skip-N -> late-run 48):
  ___ — each trigger fired or not by name, precedence to
  late-run Batch 48 re-asserted, detector silence recorded
  as "no detector fired", never evidence of absence (675).

Carry lines (one line each, same rules; not gates, never
upgraded without source):

- State change since Batch 59: ___ — each owner line,
  detector delta, late run, or T/S outcome named with source
  (671), or none, in which case §2 GATE-CLOSED-SKIP record
  applies and the Batch 59 pack stands.
- Skipped-seat audit: ___ — gated batches skipped to date,
  seats uncounted, cumulative verified, precedence queue
  applied or empty named (676).
- Watch ledger: ___ — detector firings/silence since Batch
  59 listed, doing-neither cost restated only if state
  changed, no calendar rounds (677).
- Provenance/controls + UNSET/deferred: ___ — Batch 64/65
  open items restated (CONTROLS-OPEN-CARRIED, mirror PNG /
  promise screenshot / row12 / Shanks; UNSET register,
  R1b 311-vs-484, truncated-366 correction), none upgraded
  without source (678).
- Owner one-line options: ___ — refreshed per changed gate,
  seat-589 wording carried where unchanged, one line moves
  one gate, draft only (679).

Seat slots 671-679 (one line each, coordinator completes;
PASS only with the named artefact in the landed file,
otherwise FAIL, which forces INCOMPLETE):

- 671 State-change audit since Batch 59: ___ — owner line /
  detector delta / late run / T/S outcome named, or none and
  GATE-CLOSED-SKIP with Batch 59 pack standing.
- 672 Gate A: ___ — A1-A5 present/absent, late-run 49,
  silence/theme rules unchanged.
- 673 Gates B1/B2: ___ — solver state, G8/G9/G11, late-run
  46/47, Run A+R1 price one line, no hours unmeasured.
- 674 H2/tail/Run C: ___ — owner lines, prerequisites,
  late-run 55-57 status.
- 675 Triggers: ___ — Batch 58/61 fired or not, mirror/
  skip-N precedence to late-run 48 re-asserted.
- 676 Skipped-seat audit: ___ — skipped batches, uncounted
  seats, cumulative verified, queue applied or empty.
- 677 Watch ledger: ___ — firings/silence since Batch 59,
  cost restated only if state changed.
- 678 Provenance/controls + UNSET/deferred carry: ___ —
  Batch 64/65 open items restated, none upgraded unsourced.
- 679 Owner one-line options: ___ — per changed gate,
  seat-589 wording carried where unchanged, draft only.

## 2. Verdict vocabulary (exactly one; default INCOMPLETE)

Per-gate state words, closed set: `OPEN` (named owner/
coordinator line on record for that gate, cited) / `CLOSED`
(owner line absent, prerequisite absent, or trigger unfired,
each named) / `PAPER-KILLED` (T2 only, seat 613) / `GATED`
(S3 only, count threshold unmet) / `UNDISPOSITIONED`
(default; any other wording, a blank line, or a claim
without its landed source). UNDISPOSITIONED gates are
treated as CLOSED for gating and force INCOMPLETE below.
ALL GATES CLOSED, if entered, is by absence of owner lines,
not by evidence, and is stated as such.

Batch verdict, exactly one of:

| Verdict | Required, all of it |
|---|---|
| `DECISION-PACK-READY` | 671-679 all landed/seat-complete and CI-green; state change since Batch 59 named (671); every §1 gate/carry line and seat slot dispositioned; owner options drafted (679); weights verbatim (§4). Pack ready for Batch 70 (seat 698: Batch 68 table). Authorises nothing, opens no gate. |
| `GATE-CLOSED-SKIP` | 671 records no state change since Batch 59: batch does not launch as a refresh, Batch 59 pack stands and is the table Batch 70 carries; the §1 lines are entered as carried-verbatim from Batch 59/62/64/65/66 records or left as the skip record, never as a refreshed pack. |
| `INCOMPLETE` | DEFAULT. Any seat missing/not seat-complete, any line/slot UNDISPOSITIONED, ambiguous, contradictory, or unprovenanced, a gate claimed OPEN without its cited owner line, or a hit awaiting verification (then also STOP-AND-REPORT). Never reported as either verdict above. |

No intermediate verdict ("mostly ready", "pack ready pending
options") exists. Ambiguity resolves downward to INCOMPLETE
and CLOSED. DECISION-PACK-READY opens nothing: every gate
still needs its own owner/coordinator line (§5), taken
nowhere here.

**Batch 68 verdict (coordinator fills):** INCOMPLETE

## 3. Decision pack for Batch 70 — handoff state

- Table Batch 70 carries (coordinator fills, exactly one):
  ___ Batch 68 gate table (§1, DECISION-PACK-READY) — or
  Batch 59 table carried (GATE-CLOSED-SKIP) — or neither,
  INCOMPLETE, with the undispositioned lines named.
- Gates OPEN by cited owner line: ___ (list, or "none").
- Gates CLOSED / GATED / PAPER-KILLED: ___ (list with the
  named absent line/prerequisite per gate).
- Confirmation "pack authorises nothing; one line moves
  one gate": ___

A pack refresh is not a ranking move, not a weight move,
and adopts/opens nothing.

## 4. Weights and counts — verbatim, no movement

- Weights before: **K6.4/P5.5/N88.1**
- Weights after (coordinator transcribes verbatim): ___
  (must read K6.4/P5.5/N88.1, i.e. K 6.4 / P 5.5 / N 88.1;
  LR = 1)
- Confirmation "no weight movement this batch": ___

No §2 verdict moves the weights: refreshing a decision pack
is bookkeeping about gate states, not evidence for or
against any weighted family. A seat proposing a weight
change is transcribed as a proposal only. If the weights
cannot be transcribed verbatim, the verdict stays
INCOMPLETE.

Cumulative count rule: count only agents that actually ran.
Cumulative was 560 at Batch 66 close; Batches 61, 63 and 67
seats are uncounted (GATE-CLOSED-SKIP). Batch 68 adds only
its landed seats: **560 + 10 = 570 if all of 671-680 ran**;
if fewer landed, cumulative = 560 + (landed count), stated
as ___ / 10 landed, cumulative ___. If §2 enters
GATE-CLOSED-SKIP, seats that did not run are uncounted and
the 570 figure is not claimed. Skipped/gated seats are
never counted, and this template seat counts only when
landed and CI-green, per coordinator accounting.

Batch totals (coordinator fills): seats landed ___/10; gate
lines dispositioned ___/9; carry lines dispositioned ___/5;
gates OPEN ___; gates CLOSED/GATED/PAPER-KILLED ___;
undispositioned ___ (must be 0 for DECISION-PACK-READY);
candidates ___ (sum of seat-reported counts only, never
recomputed); hits ___; puzzle state ___ (NOT SOLVED unless
a verified hit says otherwise).

## 5. Batch 69 gate (trigger-watch, named, not opened here)

Next per ROSTER7: Batch 69, seats 681-690, "Surface-gap legs
closure on unblock triggers only" (TRIGGER-WATCH; no
calendar sweep, no flip path without new material). It is
not a surface round: seat 681 audits each seat-537 leg for
its named unblock (X replies parent leg run, video 429
lifted, Reddit-native run, mirror/promise/row12/Shanks
closed), and a leg runs only where its unblock is named by
a landed artefact; legs without unblock are not re-swept,
are carried unrun by name, and are never read as null.
SURFACE-NULL stays forbidden while any leg is unrun, and
detector silence is "no detector fired", never evidence of
absence. Batch 69 launches as that trigger-watch audit only
when: Batch 68 verdict is entered (DECISION-PACK-READY or
GATE-CLOSED-SKIP, not INCOMPLETE) with CI green on the exact
commit; weights transcribed verbatim per §4; and no hit is
awaiting verification. Parent live-browser legs are flagged
to the parent, never performed or claimed by a seat. A hit,
parameter-bearing statement, or bar-passing separation at
any point pre-empts this order per ROSTER7 late-run/
pre-emption rules (stop-and-report first; key material
never committed). Batch 70 (seats 691-700, synthesis v7)
then carries the §3 table via seat 698.

This template authorises nothing: not Batch 69, not any
gate, not any adoption. Coordinator: fill §1-§4 from landed
671-679, enter exactly one verdict, commit, watch CI to
green, report the verdict and the gate table.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
