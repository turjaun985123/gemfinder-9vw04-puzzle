# Batch 52 — Agent 520 (ROSTER6): Synthesis Template

## Status as filed

- **Seat:** 520
- **Batch:** 52
- **Role:** ROSTER6 — Batch 52 synthesis template: controls + provenance
  closed/open per item, no weight movement
- **Template state:** **INCOMPLETE** (default as filed; fail-closed)
- **Candidates:** 0
- **Hits:** 0
- **Puzzle state carried in:** NOT SOLVED; cumulative 470 agents before
  Batch 52; hits 0
- **Repo HEAD carried in:** `92e2697`
- **Weights carried in (verbatim):** K 6.4 / P 5.5 / N 88.1
- **Weight movement this batch:** none — forbidden by this template (§5)
- **Sibling batch-52 files read by this seat:** none
- **Author contact:** none

> Fail-closed rule: this template asserts no control result and no
> provenance result for any item until the coordinator fills every
> required slot below from landed seat reports and records the
> provenance of each fill. An empty, ambiguous, contradictory, or
> unprovenanced slot keeps the verdict at **INCOMPLETE**. In
> particular, an unfilled item is *not* "open-carried" and a landed
> seat report is *not* a closed item (§2).

---

## 1. Coordinator fill slots — seats 511–519

Coordinator: fill one row per seat from that seat's landed report only.
Do not infer a seat's result from its roster title, from another seat,
or from prior batches. Quote or closely cite the seat's own stated
outcome; record counts exactly as the seat reported them.

| Seat | Landed? (yes/no) | Seat-complete? (§2) | Seat's stated outcome (verbatim or cited) | Candidates | Hits | Items raised by seat (IDs from §3) | Provenance (file + section/line) |
|------|------------------|---------------------|--------------------------------------------|------------|------|------------------------------------|----------------------------------|
| 511 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 512 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 513 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 514 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 515 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 516 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 517 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 518 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 519 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 520 | yes (this template) | yes (template only) | Template only; no controls/provenance claim | 0 | 0 | none | this file |

### Fill rules

1. **All nine slots (511–519) must be filled** before any verdict other
   than INCOMPLETE may be issued. A missing seat = INCOMPLETE.
2. **Counts are transcribed, never recomputed or rounded.** If a seat
   reports no count, write `not reported` — do not write 0 on its behalf.
3. **A seat reporting a hit** halts synthesis: keep the verdict at
   INCOMPLETE, flag STOP-AND-REPORT to the coordinator's report, and do
   not close any item or launch Batch 53 until it is verified through
   the programme's oracle path. Never transcribe a candidate key/WIF
   into this synthesis.
4. **Contradictions between seats** are recorded as contradictions, not
   resolved by majority vote. An unresolved contradiction on any item
   keeps that item from closing and keeps the verdict INCOMPLETE,
   unless the contradiction is itself dispositioned in §3 with
   provenance for both sides.
5. **Provenance is mandatory per row.** A row without a file + section
   citation is treated as unfilled.
6. **No weight movement may be entered anywhere in §1–§4.** A seat
   proposing a weight change is transcribed as a proposal only; it has
   no effect this batch (§5).

### Batch totals (coordinator fills after §1 and §3 are complete)

- Seats landed: _unfilled_ / 10
- Seats complete (§2): _unfilled_ / 10
- Items total (§3): _unfilled_
- Items closed: _unfilled_
- Items open-carried: _unfilled_
- Items undispositioned: _unfilled_ (must be 0 for any verdict other
  than INCOMPLETE)
- Total candidates (sum of seat-reported counts only): _unfilled_
- Total hits: _unfilled_
- Cumulative agents after Batch 52: _unfilled_ (470 carried in + landed seats)
- Puzzle state after Batch 52: _unfilled_ (NOT SOLVED unless a verified
  hit says otherwise)

---

## 2. Item-closed vs seat-complete (the distinction this batch turns on)

These are two different axes. Conflating them is the failure mode this
template exists to prevent.

### Seat-complete

A seat is **seat-complete** when all of the following hold:

- its report has landed;
- its §1 row is fully filled, including counts transcribed as reported
  (or `not reported`) and a file + section provenance citation;
- every controls/provenance item it raised appears in §3 with an ID;
- it makes no unresolved claim that contradicts another seat's §1 row
  without that contradiction being recorded in §3.

Seat-complete is a statement about the *report*, not about the puzzle.
A seat-complete seat may leave every one of its items open.

### Item-closed

An item in §3 is **item-closed** only when all of the following hold:

- the item's question is stated exactly, with provenance;
- for a **controls** item: the control was actually run or examined as
  described, the control outcome is stated, and the comparison it
  licenses (or forbids) is stated — a control merely proposed, named,
  or assumed is not closed;
- for a **provenance** item: the source chain is established end to
  end (origin, each transformation/copy, and the artefact examined),
  with a citation for each link — a plausible origin or a single
  endpoint citation is not closed;
- the closing evidence is cited by seat + file + section;
- no landed seat contradicts the closing evidence without that
  contradiction being dispositioned in §3.

### Consequences

- Seat-complete ⇏ item-closed. All ten seats can be complete with
  every item still open; that outcome is CONTROLS-OPEN-CARRIED (§4),
  not a failure and not INCOMPLETE — provided each open item is
  explicitly dispositioned as carried in §3.
- Item-closed requires seat-complete evidence behind it. An item whose
  only supporting seat is not seat-complete cannot be closed.
- An item with no disposition in §3 is **undispositioned**, which is
  neither closed nor open-carried: it forces INCOMPLETE.
- Closing an item moves no weights (§5) and, by itself, lands no hint,
  parameter, or theme.

---

## 3. Item ledger — controls + provenance, closed/open per item

Coordinator: one row per item. Every item raised by seats 511–519 must
appear; add rows as needed (B52-C01, B52-C02, … for controls items;
B52-P01, B52-P02, … for provenance items). Do not merge distinct items
into one row to make closure easier, and do not split one item to
inflate the closed count.

| Item ID | Kind (controls / provenance) | Item question (exact) | Raised by (seat) | Disposition (closed / open-carried / undispositioned) | Closing evidence, or carry reason + next test | Provenance (seat + file + section) |
|---------|------------------------------|------------------------|------------------|---------------------------------------------------------|------------------------------------------------|-------------------------------------|
| B52-C01 | controls | _unfilled_ | _unfilled_ | undispositioned | _unfilled_ | _unfilled_ |
| B52-P01 | provenance | _unfilled_ | _unfilled_ | undispositioned | _unfilled_ | _unfilled_ |
| _add rows_ | _unfilled_ | _unfilled_ | _unfilled_ | undispositioned | _unfilled_ | _unfilled_ |

### Ledger rules

1. **Default disposition is `undispositioned`.** The coordinator must
   actively change it to `closed` or `open-carried`, with the evidence
   or carry reason filled in the same edit. Changing the disposition
   word alone, without evidence/reason + provenance, leaves the item
   undispositioned for verdict purposes.
2. **`closed` requires §2 item-closed in full** — control actually run
   or source chain complete, closing evidence cited, contradictions
   dispositioned.
3. **`open-carried` requires an explicit carry record:** why the item
   remains open, what evidence would close it, and the next test or
   revisit trigger (a new evidence type, not merely "next batch").
   "Still open" with no carry reason is undispositioned.
4. **Negative control / broken provenance chain is a closable result.**
   An item may close as "control fails / provenance does not hold" if
   that is what the evidence shows; closure records the answer, not a
   favourable answer. State which way it closed in the evidence column.
5. **No silent promotion.** A closed controls item does not close any
   provenance item (and vice versa) unless the §3 row for that other
   item cites its own closing evidence. Cross-references are allowed;
   inherited closure is not.
6. **Counts/hits only.** No candidate key/WIF in any ledger row.

---

## 4. Verdict vocabulary (exactly one, once §1 and §3 are complete)

The coordinator selects **exactly one** verdict. No other wording may
be used for the Batch 52 controls/provenance outcome, and no verdict
may be softened with qualifiers that change its meaning (e.g.
"mostly closed").

### CONTROLS-CLOSED

Use only when:

- all seats 511–520 are seat-complete (§2);
- every item in §3 is dispositioned `closed` under §2/§3 rules
  (controls and provenance items alike);
- batch totals are filled and no undispositioned item remains.

Required attachments:

- Item count closed / total: _unfilled_
- For each item, which way it closed (holds / fails), by ID: _unfilled_
- Explicit statement that weights are unchanged (§5): _unfilled_

### CONTROLS-OPEN-CARRIED

Use only when:

- all seats 511–520 are seat-complete (§2);
- every item in §3 is dispositioned, with at least one `open-carried`
  and none undispositioned;
- each open-carried item has its carry reason, closing evidence
  needed, and next test / revisit trigger recorded in §3.

Required attachments:

- Items closed (IDs): _unfilled_
- Items open-carried (IDs) with carry reasons: _unfilled_
- What Batch 53 must do about each carried item (§6): _unfilled_
- Explicit statement that weights are unchanged (§5): _unfilled_

Note: CONTROLS-OPEN-CARRIED is a completed synthesis with open items,
not a partial one. If any seat is not seat-complete or any item is
undispositioned, the verdict is INCOMPLETE instead — open items may
not be "carried" by default or by silence.

### INCOMPLETE (default)

The state of this template as filed, and the verdict whenever §1 is
not fully filled, any seat is not seat-complete, any item is
undispositioned, a contradiction deciding an item is unresolved, or a
seat reporting a hit is awaiting oracle verification. INCOMPLETE is
not a negative result and must not be reported as
CONTROLS-OPEN-CARRIED or CONTROLS-CLOSED.

**Batch 52 verdict (coordinator fills):** INCOMPLETE

---

## 5. Weights — verbatim, no movement

Weights carried into Batch 52, verbatim:

- **K 6.4 / P 5.5 / N 88.1**

Coordinator fill (transcription only):

- Weights after Batch 52: _unfilled_ (must read verbatim: K 6.4 / P 5.5 / N 88.1)
- Confirmation: "Unchanged — no weight movement this batch." — _unfilled_

Rules:

1. **No verdict in §4 moves the weights** — not CONTROLS-CLOSED, not
   CONTROLS-OPEN-CARRIED, not INCOMPLETE. Closing controls/provenance
   items is bookkeeping about evidence quality; it is not, by itself,
   evidence for or against any weighted family.
2. A seat proposing a weight change is recorded in §1 as a proposal
   only. Any future movement requires its own batch, its own
   justification, and provenance for the evidence that moves them.
3. If the coordinator cannot transcribe the weights verbatim, the
   verdict stays INCOMPLETE until the discrepancy is explained in
   writing.

---

## 6. Batch 53 readiness

Batch 53 may be declared ready only when every box is checked by the
coordinator. As filed, none is checked.

- [ ] All seats 511–520 landed, seat-complete, and §1 fully filled
      with provenance.
- [ ] Every §3 item dispositioned `closed` or `open-carried`; zero
      undispositioned; each closure meets §2 and each carry has a
      reason, needed evidence, and next test / revisit trigger.
- [ ] Exactly one verdict from §4 issued (not INCOMPLETE).
- [ ] If a seat reported a hit: oracle verification completed and
      reported before any launch; otherwise synthesis remains frozen.
- [ ] Weights after Batch 52 transcribed verbatim per §5
      (K 6.4 / P 5.5 / N 88.1), with the no-movement confirmation.
- [ ] Batch totals recorded: seats landed/complete, items
      closed/open-carried/undispositioned, candidates, hits,
      cumulative agents, puzzle state.
- [ ] Batch 53 roster direction follows from the verdict:
  - CONTROLS-CLOSED → seats proceed on the closed controls/provenance
    basis; no seat re-opens a closed item without new evidence stated
    up front, and no seat treats closure as a hint, parameter, or
    weight movement.
  - CONTROLS-OPEN-CARRIED → each carried item is either assigned a
    seat with its §3 next test, or explicitly parked with its revisit
    trigger; no seat assumes a carried item's answer in either
    direction.
  - INCOMPLETE → Batch 53 is not ready; the missing fills, seats, or
    dispositions are completed first.
- [ ] No author contact planned or required.
- [ ] Counts/hits-only reporting preserved; no candidate keys in any
      shared file.

**Batch 53 readiness as filed:** NOT READY (template INCOMPLETE;
coordinator fills pending)

---

## 7. This seat's report

- **Done:** synthesis template filed (fill slots 511–519, item-closed
  vs seat-complete distinction, controls + provenance item ledger,
  verdict vocabulary CONTROLS-OPEN-CARRIED / CONTROLS-CLOSED /
  INCOMPLETE default, weights verbatim with no movement, Batch 53
  readiness checklist).
- **Candidates:** 0
- **Hits:** 0
- **Claims made:** none about any control or provenance item; default
  INCOMPLETE; weights unchanged.
- **Files written:** `experiments/batch-52/agent-520.md` only.
