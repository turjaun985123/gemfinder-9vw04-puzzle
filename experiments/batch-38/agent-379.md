# Seat 379 — Batch-README bookkeeping audit, batches 21–37

Scope read: `experiments/batch-21..37/README.md`, `agents/ROSTER3.md`,
`agents/ROSTER4.md` checkboxes; cross-checked against the on-disk
`agent-NNN.md` file census and `git log` commit subjects (CI ids/verdicts).
Counts only. Candidates checked 0, hits 0. No commit made by this seat.

## Headline

Bookkeeping is **arithmetically exact and roster-accurate**; every batch
21–37 has a GREEN CI run id recorded in its README and corroborated by a
verdict commit subject. Discrepancies are **stale-text only** (pre-CI
"pending" wording left in 5 READMEs, one duplicated CI id, one foreign CI
id) — no seat-count, cumulative, checkbox, or verdict-state error found.

## Per-batch table (actual vs claimed, CI ids, verdict state)

"Actual" = `agent-NNN.md` files present on disk with matching seat number
in the file head (all non-empty; smallest 2,237 B in batch 33, largest
38,093 B in batch 29). "Claimed" = README header line.

| Batch | Seats | Actual | Claimed | Cumulative claimed | CI ids in README (RED/cancelled → GREEN) | Verdict state in README |
|---|---|---|---|---|---|---|
| 21 | 201–210 | 10/10 | 10/10 | 210 | 48925855755 RED → **48925898510 GREEN** | Design READY, real run NO-GO |
| 22 | 211–220 | 10/10 | 10/10 | 220 | 48926181939 RED → **48926232343 GREEN** | Ranked tiers, R0 frozen F=169 |
| 23 | 221–230 | 10/10 | 10/10 | 230 | **48926512066 GREEN** first push | All 9 residual cells null as enumerated |
| 24 | 231–240 | 10/10 | 10/10 | 240 | 48926982431, 48927156372, 48927252638, 48927434868, 48927600696 RED → **48927716865 GREEN** | Generator CLOSED (provenance-only) |
| 25 | 241–250 | 10/10 | 10/10 | 250 | 48928215617 cancelled, 48929602642 RED → **48929721987 GREEN** | K-STRAINED as simulated |
| 26 | 251–260 | 10/10 | 10/10 | 260 | **48930083342 GREEN** first push | D-BOTH-STRAINED, N leads (K6.4/P5.5/N88.1) |
| 27 | 261–270 | 10/10 | 10/10 | 270 | 48930400844 RED → **48930438893 GREEN** | SURFACE-NULL (index) |
| 28 | 271–280 | 10/10 | 10/10 | 280 | **48930753420 GREEN** first push | ENC-NULL-AS-ENUMERATED |
| 29 | 281–290 | 10/10 | 10/10 | 290 | 48931372409 RED, 48931417576 RED → **48931520740 GREEN** | ALG-CONDITIONAL-ONLY, no interval |
| 30 | 291–300 | 10/10 | 10/10 | 300 | **48931793792 GREEN** first push | Synthesis v3; ROSTER4 designed |
| 31 | 301–310 | 10/10 | 10/10 | 310 | **48931955339 GREEN** first push | INTAKE-NOT-LANDED (LR=1) |
| 32 | 311–320 | 10/10 | 10/10 CLOSED | 320 | 48932249666 RED → **48932294101 GREEN** (+ foreign id, see D4) | MITM-NOT-READY-SOLVER-UNBUILT |
| 33 | 321–330 | 10/10 | 10/10 | 330 | **48932589940 GREEN** first push | SURFACE-INCONCLUSIVE |
| 34 | 331–340 | 10/10 | 10/10 | 340 | 48932961967 RED → **48932995383 GREEN** | T1-NOT-FIRED/CLOSED (provenance null) |
| 35 | 341–350 | 10/10 | 10/10 | 350 | **48933283866 GREEN** first push | HINT-NULL-AS-ENUMERATED |
| 36 | 351–360 | 10/10 | 10/10 | 360 | **48933498062 GREEN** first push | DIR-N-SUBDIVIDED |
| 37 | 361–370 | 10/10 | 10/10 | 370 | **48933814407 GREEN** first push (id printed twice, see D3) | TIER-TABLE-FINALISED (measured) |

Totals: 17 batches × 10 = **170 seats actual = 170 claimed**; seat numbers
201–370 continuous, no gaps, no duplicates, no misnumbered file heads.
Every README states hits 0 / NOT SOLVED. Every GREEN id above also appears
in the corresponding `git log` verdict-commit subject — README ↔ history
agree on all 17. RED/cancelled ids: 13 RED + 1 cancelled recorded, none
hidden; batches with first-push GREEN (23, 26, 28, 30, 31, 33, 35, 36, 37)
say so explicitly.

## Cumulative arithmetic 210 → 370

Prior base 200 (batch-21 README states "prior 200 + batch21 10"; batch-20
verdict commit records 200/200). Each batch adds exactly its 10 actual
seats: 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330,
340, 350, 360, 370. **200 + 17×10 = 370. No step error, no skipped or
double-counted batch.** Wording shifts at batch 32 from "cumulative N"
(programme seats) to "Cumulative N agents" — same quantity, label only.

## Roster checkbox accuracy

- `ROSTER3.md` (seats 201–300, batches 21–30): **100 checked, 0 open** —
  exactly 10 per batch section. Matches 100 agent files on disk. Accurate.
- `ROSTER4.md` (seats 301–400, batches 31–40): **70 checked, 30 open** —
  batches 31–37 fully checked (10 each = seats 301–370, matching files),
  batches 38/39/40 fully open (seats 371–400). Accurate as of audit start:
  `experiments/batch-38/` was empty before this file, so seat 379 itself
  is correctly still unchecked; coordinator ticks 371–380 at batch close.
- Roster headers agree with READMEs: ROSTER3 "Hits 0 at round start
  (200/200 prior)", ROSTER4 "Hits 0 at round start (300 programme seats
  ran)" — both match the cumulative chain above.

## Discrepancies table

| # | Where | Discrepancy | Severity |
|---|---|---|---|
| D1 | batch-23, 24, 26 README header | "Hits 0 **pending CI**" left in header although the same README records the GREEN run below (48926512066 / 48927716865 / 48930083342) | Stale text; verdict unambiguous from CI line + verdict commit |
| D2 | batch-32 (seats 313/314/315/317 lines), batch-37 (362/363/365/366 lines) | Per-seat "CI-pending" / "Counts CI-pending" not updated after GREEN (48932294101 / 48933814407); batch-37 header/footer carry the measured counts, so the pending tags contradict the same file | Stale text |
| D3 | batch-37 README | CI id 48933814407 printed twice (status line + CI footer) — one run, not two | Cosmetic; could inflate a naive id count |
| D4 | batch-32 README seat-311 line | Cites batch-22's CI 48926232343 (census regression provenance) inside batch-32's README; a naive per-file id scan attributes 3 runs to batch 32 instead of 2 | Cosmetic; provenance is labelled in context |
| D5 | batch-25, 26, 27 README titles | Title omits "seats" range format used elsewhere ("(241-250)" vs "(seats 201-210)") | Cosmetic |
| D6 | batch-27 vs batch-33 verdict vocabulary | Batch 27 closed SURFACE-NULL (index) with X-replies leg unrun; batch 33 tightened the rule (null requires every leg run) and closed SURFACE-INCONCLUSIVE on the same unrun legs. Batch-27 README does flag the parent leg, so this is a recorded rule change, not a contradiction — but the two states are not directly comparable | Noted, already self-documented in batch-33 README |

No discrepancy affects seat counts, cumulative totals, checkbox state, CI
verdicts, or hits (0 throughout).

## Verdict

**BOOKKEEPING-CLEAN-WITH-STALE-TEXT**: 170/170 seats actual vs claimed
(batches 21–37), cumulative 210→370 exact, ROSTER3 100/100 and ROSTER4
70/100 checkboxes accurate, 17/17 batches carry a GREEN CI id corroborated
by git history. Only fixes owed are text hygiene (D1/D2 pending tags) —
coordinator's call, no weight movement. Candidates checked 0, hits 0.
