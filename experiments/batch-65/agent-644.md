# Agent 644 — Truncated-366 correction re-asserted (Batch 65)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/audit only: no search, no census, no local build/test, no
author contact, no shared-file edit, no commit. This file is the
seat's only write. Counts/hits only; no key material. LR = 1;
weights unchanged.

**Verdict: CORRECTION-CARRIED.** Seat 588 §5 is re-asserted with
its evidence chain intact at HEAD `4c26da8` (Batch 64 close,
540 agents, hits 0): "truncated = 0 everywhere" is **lane-false
for seat 366** and quotable only excluding 366; every
truncated = 0 claim stays lane-qualified; absence of a truncated
value is UNSET, never read as a pass. No intervening artefact
(Batches 60–64) supersedes, cures, or re-blankets the correction,
and no uncapped 366 re-run exists on the record.

## 1. Evidence chain, in order

1. **The blanket claim.** Batch-37 README line 3: "CI
   48933814407 GREEN first push (seats 361-368 census all pass,
   truncated=0 everywhere)." This is the sentence under
   correction; it still stands unedited in that README and must
   never be quoted without the exclusion below.
2. **Seat 366 pre-registered against exactly this failure.**
   Agent-366 §4–§5: cap 20,000 distinct census objects,
   `truncated` counted per cell and printed; empty may only be
   declared at truncated = 0; if the cap binds, the verdict is
   `QUALIFIERS_LOWER_BOUND` / `INDETERMINATE_TRUNCATED`, never
   an empty/exact claim. The lane behaved as designed — the
   blanket summary, not the lane, is what was wrong.
3. **The cap bound.** Seat 524 §4, transcribing the 366 step of
   the same CI log 48933814407: `total
   census_objects_admitted=20000 cap=20000
   distinct_generated=28790 truncated=8790`, capped real union
   `F_unique=426` (vs seat-361's uncapped 490), per-cell
   truncation in scan/mask rows for real and controls alike,
   consistent with `R4_VERDICT=QUALIFIERS_LOWER_BOUND`.
   Seat 523 independently records the same figures: 366 union
   426, truncated = 8790, "a capped, lower-bound census under a
   different family set; it recovers no R4 split," while §3's
   R4 row rests on seat-361 alone (truncated = 0 in its lane).
4. **Disposition.** Batch-53 README: "Correction dispositioned:
   'truncated=0 everywhere' is lane-false for seat 366 (capped,
   truncated=8790, union 426 lower bound); quotable only
   excluding 366."
5. **Carry.** Seat 588 §5 restated it (Batch 59); seat 592
   restated it again (Batch 60) with the same figures and the
   added line "Lower-bound counts support no closure." This
   seat is the Batch-65 re-assertion; figures unchanged at
   every step: **truncated = 8790, union 426 = lower bound**.

Arithmetic sanity (published counts only): 28790 − 20000 =
8790, exact. The 426-vs-490 gap is consistent with a capped
lane under a different family set and is not a discrepancy to
reconcile by subtraction — 366 recovers no R4 split (seat 523).

## 2. What stays lane-qualified (the correction's positive half)

- Seat-361 census cells recovered in Batch 53 carry
  truncated = 0 **in their own lane** and stay quotable only
  with that qualification travelling with every reuse
  (seat 588 §5). The correction does not touch them; it also
  does not let them lend their 0 to any other lane.
- Gate-passers at union level (144 real rows,
  gate_truncated = 0, seat 525) likewise: lane-qualified,
  union-level only.
- R5 truncated = 0 is measured-blanket, not per-cell
  (seat 448 ¶): it rests on the same Batch-37 blanket sentence
  plus 437 §6, with per-length values unpublished. Because the
  blanket sentence is now known lane-false for 366, R5's 0 must
  be quoted as blanket-derived, never upgraded to per-cell.
  This is the correction's sharpest downstream edge: the very
  sentence that overclaimed for 366 is load-bearing for R5.
- R6 truncated is UNSET, never censused (seat 526; script
  lengths start at L29). Not 0, not excluded-by-measurement —
  excluded and unmeasured.

## 3. Absence is never a pass

- **Unstated truncated = UNSET, not 0.** Batch-24/26 oracle
  lanes: logs accessible, per-script semantics unchecked
  (seat 521 caution groups, carried seat 588 §1, seat 592).
  No truncated = 0 may be asserted for those lanes until
  transcribed row by row. Silence in a log is not a zero.
- **A missing lane in a blanket claim is not covered by it.**
  "Everywhere" claims inherit the weakest lane they span; one
  capped lane (366) falsifies the blanket for the whole span
  until the exclusion is named. Future blanket wording must
  enumerate lanes or carry the exclusion in the same sentence.
- **Lower-bound counts support no closure** (seat 592). The
  366 union 426 and its qualifier count bound from below only;
  they close no tier, demote no fragment, and price nothing
  exact. R4 deferred/qualifier accounting rests on seat-361's
  uncapped lane, with the lower-bound caveat travelling with
  any 366-derived quotation (seat 448 ‡).
- **Elapsed batches cure nothing.** Batches 60–64 contain no
  366 re-run, no raised-cap enumeration, and no new truncated
  transcription; re-quotation (592) and this re-assertion are
  carries, not sources. The correction stands at full strength
  until a named source lands (§4).

## 4. What would change this carry (none present)

1. A pre-registered counts-only CI re-run of the 366 lane,
   split or cap-raised, printing truncated = 0 — only then may
   366 counts be quoted exact, and only for that new lane.
2. Row-by-row transcription of batch-24/26 oracle-lane
   truncated semantics from their logs.
3. Per-length R5 truncated rows from a source that prints
   them, retiring the blanket-derived 0.
4. An authorised R6 census (a decision, not a seat action).

Until one lands: truncated = 0 is lane-qualified or it is not
quoted; the Batch-37 blanket is quotable only excluding 366;
absence reads UNSET, never pass.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
