# Batch 51 — Agent 510 (ROSTER6): Synthesis Template

## Status as filed

- **Seat:** 510
- **Batch:** 51
- **Role:** ROSTER6 — Batch 51 synthesis template: INTAKE-LANDED / INTAKE-NOT-LANDED verdict + HINTS.md update draft or watch record
- **Template state:** **INCOMPLETE** (default as filed; fail-closed)
- **Candidates:** 0
- **Hits:** 0
- **Puzzle state carried in:** NOT SOLVED; cumulative 460 agents before Batch 51; hits 0
- **Repo HEAD carried in:** `cf02e05`
- **Weights carried in (verbatim):** K 6.4 / P 5.5 / N 88.1
- **Sibling batch-51 files read by this seat:** none
- **Author contact:** none

> Fail-closed rule: this template asserts no intake result, no hint, no
> parameter, and no theme until the coordinator fills every required slot
> below from landed seat reports and records the provenance of each fill.
> An empty, ambiguous, contradictory, or unprovenanced slot keeps the
> verdict at **INCOMPLETE** and forbids any HINTS.md update draft beyond
> the watch record in §5.

---

## 1. Coordinator fill slots — seats 501–509

Coordinator: fill one row per seat from that seat's landed report only.
Do not infer a seat's result from its roster title, from another seat, or
from prior batches. Quote or closely cite the seat's own stated outcome;
record counts exactly as the seat reported them.

| Seat | Landed? (yes/no) | Seat's stated outcome (verbatim or cited) | Candidates | Hits | Intake relevance claimed by seat (parameter / theme / none) | Provenance (file + section/line) |
|------|------------------|--------------------------------------------|------------|------|--------------------------------------------------------------|----------------------------------|
| 501 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 502 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 503 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 504 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 505 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 506 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 507 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 508 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 509 | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ | _unfilled_ |
| 510 | yes (this template) | Template only; no intake claim | 0 | 0 | none | this file |

### Fill rules

1. **All nine slots (501–509) must be filled** before any verdict other
   than INCOMPLETE may be issued. A missing seat = INCOMPLETE.
2. **Counts are transcribed, never recomputed or rounded.** If a seat
   reports no count, write `not reported` — do not write 0 on its behalf.
3. **A hit claim by any seat** (hits > 0) immediately forces
   **STOP-AND-REPORT** (§2) and halts synthesis until the coordinator
   verifies it through the programme's oracle path. Never transcribe a
   candidate key/WIF into this synthesis or into HINTS.md.
4. **Contradictions between seats** are recorded as contradictions, not
   resolved by majority vote. An unresolved contradiction on the intake
   question keeps the verdict INCOMPLETE (or STOP-AND-REPORT if it
   concerns a hit or provenance integrity).
5. **Provenance is mandatory per row.** A row without a file + section
   citation is treated as unfilled.

### Batch totals (coordinator fills after §1 is complete)

- Seats landed: _unfilled_ / 10
- Total candidates (sum of seat-reported counts only): _unfilled_
- Total hits: _unfilled_
- Cumulative agents after Batch 51: _unfilled_ (460 carried in + landed seats)
- Puzzle state after Batch 51: _unfilled_ (NOT SOLVED unless a verified hit says otherwise)

---

## 2. Verdict vocabulary (exactly one, once §1 is complete)

The coordinator selects **exactly one** verdict. No other wording may be
used for the Batch 51 intake outcome, and no verdict may be softened with
qualifiers that change its meaning (e.g. "probably landed").

### INTAKE-LANDED-PARAMETER

Use only when landed seat evidence establishes a concrete, checkable
intake parameter (a specific value, range, position, count, or mapping)
that was not already recorded, with provenance for the parameter itself.

Required attachments:
- The parameter, stated exactly as landed: _unfilled_
- Provenance (seat + file + section): _unfilled_
- How it is checkable / what would falsify it: _unfilled_
- HINTS.md update draft per §3: _unfilled_

### INTAKE-LANDED-THEME

Use only when landed seat evidence establishes a thematic/directional
intake result (what the intake is about, or which family it belongs to)
without a concrete parameter, with provenance.

Required attachments:
- The theme, stated exactly as landed: _unfilled_
- Provenance (seat + file + section): _unfilled_
- Explicit note that no parameter landed: _unfilled_
- HINTS.md update draft per §3 (theme-level wording only): _unfilled_

### INTAKE-NOT-LANDED

Use when all seats landed and none established a parameter or theme, or
when the intake hypothesis under test was examined and not supported.

Required attachments:
- What was examined: _unfilled_
- Negative evidence summary with provenance: _unfilled_
- Watch record per §5 (no HINTS.md content update): _unfilled_

### STOP-AND-REPORT

Use immediately, overriding all other verdicts, when any of these holds:
- Any seat reports hits > 0 or a candidate requiring oracle verification.
- Provenance of a claimed landed item cannot be established.
- Seats contradict each other on a fact that decides the verdict.
- A seat reports content that would require author contact, a shared-file
  edit beyond the coordinator's authority, or any law exception.

Required attachments:
- Trigger, stated plainly: _unfilled_
- Provenance: _unfilled_
- What is frozen pending the report: _unfilled_
- No HINTS.md update and no Batch 52 launch until cleared.

### INCOMPLETE (default)

The state of this template as filed, and the verdict whenever §1 is not
fully and cleanly filled. INCOMPLETE is not a negative result and must
not be reported as INTAKE-NOT-LANDED.

**Batch 51 verdict (coordinator fills):** INCOMPLETE

---

## 3. HINTS.md update rules

These rules govern any draft the coordinator prepares from this template.
This seat makes no HINTS.md edit; it supplies the draft slot only.

1. **Only verbatim landed content.** A HINTS.md draft may contain only
   content that actually landed in a seat report, quoted verbatim or
   transcribed without strengthening. Paraphrase that adds specificity,
   certainty, or scope beyond the landed wording is forbidden.
2. **Provenance labelled per item.** Every drafted line carries its
   source: seat number, file, and section. Unlabelled content is deleted,
   not kept.
3. **Verdict-gated:**
   - INTAKE-LANDED-PARAMETER → draft may state the parameter, labelled.
   - INTAKE-LANDED-THEME → draft may state the theme only; it must not
     invent, imply, or narrow to a parameter.
   - INTAKE-NOT-LANDED → **no content update**; watch record only (§5).
   - STOP-AND-REPORT → **no update** until cleared.
   - INCOMPLETE → **no update**.
4. **No silent promotion.** A theme must not be drafted as a parameter,
   a candidate count must not be drafted as progress toward a solution,
   and a negative result must not be drafted as a hint.
5. **No keys.** Never draft a candidate WIF/private key, hit or otherwise,
   into HINTS.md or this synthesis. Counts/hits only.
6. **Draft slot (coordinator fills only under rule 3):**

   > _unfilled — no HINTS.md update drafted as filed (verdict INCOMPLETE)._

---

## 4. Weights

Weights carried into Batch 51, verbatim and unchanged by this template:

- **K 6.4 / P 5.5 / N 88.1**

Coordinator fill (only if landed Batch 51 evidence justifies a change,
with the justification and provenance stated; otherwise transcribe
verbatim):

- Weights after Batch 51: _unfilled_
- Justification + provenance (or "unchanged — no landed evidence to move them"): _unfilled_

Rule: a verdict of INCOMPLETE, INTAKE-NOT-LANDED, or STOP-AND-REPORT
does not by itself move the weights. Any movement must cite the specific
landed evidence that moves them and by how much.

---

## 5. Watch record (used when no HINTS.md update is drafted)

Coordinator fills when the verdict is INTAKE-NOT-LANDED, and may fill
under INCOMPLETE to record what is being watched:

- Intake question under watch: _unfilled_
- What would count as landing (parameter form): _unfilled_
- What would count as landing (theme form): _unfilled_
- Seats/evidence already examined with negative or null outcome: _unfilled_
- Revisit trigger (new evidence type, not merely a new batch): _unfilled_
- Explicit statement: "No hint landed in Batch 51; HINTS.md unchanged." — _unfilled (coordinator confirms or deletes)_

---

## 6. Batch 52 readiness

Batch 52 may be declared ready only when every box is checked by the
coordinator. As filed, none is checked.

- [ ] All seats 501–510 landed and §1 fully filled with provenance.
- [ ] Exactly one verdict from §2 issued (not INCOMPLETE).
- [ ] If STOP-AND-REPORT: cleared in writing before any launch.
- [ ] HINTS.md draft prepared per §3, or watch record completed per §5.
- [ ] Weights after Batch 51 recorded per §4 (changed with justification, or verbatim unchanged).
- [ ] Batch totals recorded: candidates, hits, cumulative agents, puzzle state.
- [ ] Batch 52 roster direction follows from the verdict:
  - PARAMETER → seats test/exploit the landed parameter and its falsifiers.
  - THEME → seats narrow the theme toward a parameter; no seat assumes one.
  - NOT-LANDED → seats pursue the watch-record revisit trigger or the next ranked direction; no seat re-runs the closed intake question unchanged.
- [ ] No author contact planned or required.
- [ ] Counts/hits-only reporting preserved; no candidate keys in any shared file.

**Batch 52 readiness as filed:** NOT READY (template INCOMPLETE; coordinator fills pending)

---

## 7. This seat's report

- **Done:** synthesis template filed (fill slots 501–509, verdict
  vocabulary, HINTS.md rules, weights slot, watch record, Batch 52
  readiness checklist).
- **Candidates:** 0
- **Hits:** 0
- **Claims made:** none about intake outcome; default INCOMPLETE.
- **Files written:** `experiments/batch-51/agent-510.md` only.
