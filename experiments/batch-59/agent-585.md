# Seat 585 — Skipped-seat audit (batches 46-49, 55-58)

Batch 59, LEDGER, no flip path, authorises nothing. Counts/hits only;
no candidate checked by this seat. Sources read: `agents/ROSTER5.md`,
`agents/ROSTER6.md`, `experiments/batch-50/README.md`,
`experiments/batch-54/README.md`, repo `README.md` status line, and a
directory/roster-checkbox census at HEAD `a1192f8`. Gate-presence
re-audit itself belongs to seats 581-584; this seat takes the recorded
gate states as given and audits the seat accounting around them.

**Verdict: SKIPPED-SEATS-CONSISTENT / 80 UNCOUNTED / ALL 8 LATE-RUN
ELIGIBLE-CONDITIONAL, NONE ELIGIBLE NOW / CUMULATIVE 500 VERIFIED.**
Hits 0, NOT SOLVED.

## 1. The eight skipped batches

All eight are recorded `GATE-CLOSED-SKIP` in their roster headings,
all ten seats per batch unchecked, and no `experiments/batch-NN/`
directory exists for any of them at HEAD. 8 batches × 10 = **80 seats
uncounted**, in two blocks: 451-490 (Round 5) and 541-580 (Round 6).

| Batch | Seats | Type | Recorded reason for skip |
|---|---|---|---|
| 46 Solver-build commission | 451-460 | DECISION-GATED Gate B1 | No owner build approval on record |
| 47 MITM Run A+R1 support | 461-470 | DECISION-GATED Gate B2 | No solver/benchmark/session approval |
| 48 Mirror residual + skip-N | 471-480 | TRIGGER-GATED | No sourced mirror/skip parameter (seat-449 audit; re-checked seats 507/508/539, still none) |
| 49 Author-ask support | 481-490 | DECISION-GATED Gate A | No owner approval lines A1-A5 on record |
| 55 H2 hash-lane execution | 541-550 | DECISION-GATED | No owner H2 line (skip recorded at batch-54 close) |
| 56 Tail extension p=10/p=11 | 551-560 | DECISION-GATED | No owner p line, no A+R1 verdict |
| 57 Run C deferred-tier session | 561-570 | DECISION-GATED | No owner scope line, no A+R1 verdict |
| 58 Dead-lane reopening | 571-580 | TRIGGER-GATED | Seat-539 audit: NO TRIGGER FIRED |

Flip-path note, verbatim from the rosters: ROSTER5 names only batches
46/47/49 as able to flip the puzzle state (48 is trigger-gated but not
listed as a flip path); ROSTER6 names 55/56/57 (decision-gated) and 58
(trigger-gated). Every flip path in both rounds sits inside a skipped
batch — that is the honest cost of the closed gates, not a counting
error.

## 2. Cumulative 500 — verified three independent ways

1. **Roster checkboxes.** ROSTER.md 100 checked / 0 open; ROSTER2 100/0;
   ROSTER3 100/0; ROSTER4 100/0; ROSTER5 60 checked (batches 41-45, 50)
   / 40 open (46-49); ROSTER6 40 checked (51-54) / 60 open (55-58
   skipped, 59-60 not yet run). Checked total = 400+60+40 = **500**.
2. **Agent files on disk.** Exactly 500 `agent-NNN.md` files: batches
   01-45 and 50-54 present (50 batches), 10 files each, seat ranges
   contiguous within every batch (e.g. batch-45 = 441-450,
   batch-50 = 491-500, batch-54 = 531-540). No directory or file
   exists for any skipped batch; batch-59 was empty at audit time
   (in flight, correctly uncounted — this seat is not in the 500).
3. **Batch README increments.** Batch-50 README: cumulative 460
   (= 450 at batch-45 close + 10, seats 451-490 uncounted).
   Batch-54 README: cumulative 500 (= 460 + batches 51-54 × 10,
   seats 541-580 uncounted). Both agree with (1) and (2).

Seat-number identity, whole programme: 600 rostered seats (501-600
Round 6 included) = 500 ran + 80 skipped-uncounted + 20 pending
(batches 59-60). Equivalently, highest seat number reached (540)
minus the 40 skipped seats below it = 500. No seat is double-counted:
late runs keep original numbers and are explicitly not re-rostered
(ROSTER6 header), so if all eight skipped batches eventually run,
cumulative rises by exactly 80 to 580, and to 600 with batches 59-60 —
never above the 600 rostered.

Caveat stated plainly: a checked box alone is not proof an agent ran;
the corroboration is that checked count, file count, and per-batch
seat ranges agree 1:1 with no gaps or duplicates.

## 3. Late-run eligibility per batch (conditional, none now)

No batch below is eligible to launch at HEAD: every gate is closed by
absence of an owner line or trigger, per the roster headings and the
batch-54 README. Eligibility is conditional and has **no stated
expiry** in either roster.

- **46 (B1):** eligible when an owner build-approval line exists.
  No other prerequisite. Produces the solver + benchmark that 47,
  56 and 57 all depend on.
- **47 (B2):** eligible only after 46 completes (solver built,
  benchmark passed — seat 461 re-asserts both) **and** an owner
  session-approval line exists. Cannot partially launch ahead of 46.
- **48 (trigger):** eligible when a sourced mirror/skip parameter
  lands (breakdown, author answer, or provenance — seat 471 audit is
  the launch test). Theme repetition does not fire it.
- **49 (Gate A):** eligible when owner approval lines A1-A5 exist
  (seat 481 re-asserts). Independent of every other batch; an answer
  carrying a parameter could in turn fire 48/58 or the general
  pre-emption rule.
- **55 (H2):** eligible when an owner H2 line exists; seat-445 design
  and caps (20,000 real + 20,000 control + 100,000 enum) are frozen
  and not re-spent. No A+R1 prerequisite is stated — independent of
  46/47.
- **56 (tail):** eligible only after an A+R1 verdict is on record
  (hence after 46+47) **and** an owner line names exactly one p
  (10 admissible, 11 declared-decision; p>=12 dead, excluded). The
  unnamed p is not run and stays uncounted; the batch still counts
  10 seats for the named p. An A+R1 hit pre-empts instead of
  unlocking.
- **57 (Run C):** eligible only after A+R1 verdict + measured rate
  **and** an owner line naming the exact scope; the seat-527 R3
  composition tension must be settled or the unsettled part excluded
  from scope (seat 562). Whole-R3 ~46x / R4-qualifiers ~889x Run A
  costs are stated in the roster, not softened.
- **58 (trigger):** eligible when a named trigger fires for a dead
  lane (sourced parameter, author/breakdown statement, or
  bar-passing separation — seat 571 audit). Mirror/skip-N mechanisms
  yield to late-run batch 48 precedence (seat 572); enumerated or
  simulated forms are not re-run.

## 4. Pre-emption and ordering

- **Explicit:** late runs of 46-49 pre-empt Round 6 **in batch order**
  and are not re-rostered (ROSTER6 header). General rule in both
  rosters: a hit, a parameter-bearing author/breakdown statement, or
  a bar-passing separation pre-empts the roster — one bounded
  pre-registered batch sized to the mechanism first, then resume.
- **Dependency order overrides arrival order:** 46 → 47 → {56, 57}
  is a hard chain regardless of which owner line arrives first;
  48 before 58 for mirror/skip mechanisms. 49 and 55 are free
  agents and may run whenever their gate opens.
- **Hit handling:** a hit inside any late run triggers that batch's
  sealed-hit seat (466/549/559/568 pattern), stop-and-report, and
  pre-empts everything remaining; key material is never committed.
- **Gap named, not papered over:** ROSTER6 does not explicitly state
  whether a late run of 55-58 pre-empts batches 59/60 (or a future
  Round 7) the way 46-49 pre-empt Round 6, nor what happens if a
  gate opens mid-batch. Recommendation for seat 590/600 to record:
  late runs queue at the next batch boundary (never interrupt an
  in-flight batch), in batch-number order subject to the dependency
  chain above. Until recorded, that ordering is a recommendation,
  not a rule.

## 5. What this audit does not claim

Gate states are taken from the rosters/READMEs at HEAD `a1192f8`;
whether an owner line has since appeared is seats 581-584's audit,
not this one. No weight movement (K 6.4 / P 5.5 / N 88.1 verbatim),
no run authorised, no author contact. Candidates checked by this
seat: 0. Hits: 0. NOT SOLVED.
