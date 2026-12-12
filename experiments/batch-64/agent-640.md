# Seat 640 — Batch 64 synthesis template (fail-closed)

Candidates checked 0, hits 0, NOT SOLVED. Authorises nothing:
no author contact, no parent live-browser leg, no control run,
no lookup, no oracle. Counts/hits only; never fragments,
scalars, or keys. No shared file edited; no commit
(coordinator commits, CI is judge). No sibling batch-64 files
read by this seat — seats 631-639 run in parallel; this is a
fill-in template, not a verdict on them.

State at writing: HEAD 247c6d2, cumulative 530 agents at
Batch 62 close (batch-62 README: 10/10 ran, cumulative 530,
CI 48937579302 GREEN), Batch 63 GATE-CLOSED-SKIP in
`agents/ROSTER7.md` (no adoption line naming T1/T3, T2
paper-killed seat 613; seats 621-630 uncounted, late-run
eligible T1/T3 only), Batch 61 likewise GATE-CLOSED-SKIP.
Batch 64 class per ROSTER7: LEDGER, no flip path — "Gate
controls + provenance parent-leg closure". Weights
K 6.4 / P 5.5 / N 88.1 verbatim, no movement (§4).

Carried-in state (batch-52 README, re-asserted batch-59
seat 587): verdict CONTROLS-OPEN-CARRIED; controls A/B/C
STILL-OPEN/unrun (5 scratch runs, B-route ruling owed,
green CI is not proof); mirror PNG STILL-MISSING/OPEN;
promise screenshot PARTIAL/OPEN; HINTS row12 2025-01-13
OPEN (provisional GLOSS-ONLY marking applied); duplicate
Shanks re-send + remaining seat-537 gap legs open;
provenance 29 rows, fully landed 26/29, partial 2/29,
neither 1/29, 6 open legs. Nothing above is upgraded by
this template; coordinator re-asserts or closes per item
from landed 631-639 files only.

## 1. Fill-in table — controls + provenance, closed/open per item

Coordinator: one row per item, filled only from the landed
evidence seat named. `state` is exactly one of
CLOSED-WITH-CONTROLS / CLOSED / OPEN-CARRIED / STILL-OPEN /
STILL-MISSING / PARTIAL / UNRUN / UNDISPOSITIONED (default).
A landed seat report is not a closed item; a scratch run is
never a pass; silence/absence is never closure. Any row left
UNDISPOSITIONED, ambiguous, or unprovenanced forces
INCOMPLETE (§2). Add rows for items 631/638/639 raise; do
not merge distinct items or split one item to inflate counts.

| Item | State | Evidence seat | Close trigger |
|---|---|---|---|
| Controls A/B/C overall (631 re-assertion vs Batch 52/587) | _unfilled_ | 631: ___ | All of A, B, C below CLOSED-WITH-CONTROLS in CI; else CONTROLS-OPEN-CARRIED with B-route ruling owed named if still owed |
| Negative control A (632) | _unfilled_ | 632: ___ | Observed failing in CI under the ruled route, CI run id cited; else STILL-OPEN with blocker named |
| Negative control B (633) | _unfilled_ | 633: ___ | Observed failing in CI (B1/B2 as ruled; fake-marker/private-mirror route per coordinator ruling), CI run id cited; else STILL-OPEN named |
| Negative control C (634) | _unfilled_ | 634: ___ | Observed failing in CI, CI run id cited; else STILL-OPEN named |
| Mirror PNG (635; seats 431/515) | _unfilled_ | 635: ___ | Parent live-browser leg outcome recorded with artefact landed and sourced; else STILL-MISSING carried, not citable as sourced |
| Promise screenshot (636; seats 432/516) | _unfilled_ | 636: ___ | Parent leg outcome recorded, screenshot landed; else PARTIAL state carried explicitly |
| HINTS row12 2025-01-13 (637; seats 433/517) | _unfilled_ | 637: ___ | Parent replies-check outcome recorded; else gloss-only marking retained with reason |
| Duplicate Shanks leg (638; seat 537) | _unfilled_ | 638: ___ | Closed by named trigger with evidence cited; else carried named, never silently dropped |
| Remaining seat-537 gap legs, each named (638) | _unfilled_ (one sub-row per leg: ___) | 638: ___ | Each leg closed by its named trigger, or carried named with owner; none silently dropped |
| Provenance ledger rows (639) | _unfilled_ (rows ___; sources ___ .md / ___ .png; fully landed ___/___; partial ___; neither ___) | 639: ___ | Every row source/screenshot counts re-asserted; every open leg named with owner + close trigger |
| B-route ruling (512/587 carry) | _unfilled_ | 631/633: ___ | Coordinator ruling on record naming the B route; until then owed, and B cannot close under an unruled route |

Seat slots 631-639 (one line each, coordinator completes;
PASS only with the named artefact in the landed file,
otherwise FAIL, which forces INCOMPLETE):

- 631 Controls A/B/C re-assertion: ___ — CONTROLS-OPEN-CARRIED
  or closed-with-controls, B-route ruling owed named if owed.
- 632 Control A: ___ — CI-observed failing or still-open+blocker.
- 633 Control B: ___ — CI-observed failing or still-open named.
- 634 Control C: ___ — CI-observed failing or still-open named.
- 635 Mirror PNG: ___ — parent-leg outcome or still-missing.
- 636 Promise screenshot: ___ — parent-leg outcome or PARTIAL.
- 637 Row12: ___ — parent replies-check outcome or gloss-only.
- 638 Shanks + seat-537 legs: ___ — each closed-by-trigger or
  carried named, none dropped.
- 639 Provenance ledger: ___ — counts re-asserted, open legs
  with owner/close trigger.

## 2. Verdict vocabulary (exactly one; default INCOMPLETE)

| Verdict | Required, all of it |
|---|---|
| `CONTROLS-OPEN-CARRIED` | 631-639 all landed/seat-complete and CI-green; every §1 row dispositioned, at least one OPEN-CARRIED/STILL-OPEN/STILL-MISSING/PARTIAL/UNRUN, none UNDISPOSITIONED; each open item carries reason + close trigger. A completed synthesis with open items, not a partial one. |
| `ALL-LEGS-CLOSED` | As above, and every §1 row CLOSED / CLOSED-WITH-CONTROLS with CI ids or landed parent-leg artefacts cited, B-route ruling on record, provenance fully landed with zero open legs. Only then may SURFACE-NULL even be considered (§3). |
| `INCOMPLETE` | DEFAULT. Any seat missing/not seat-complete, any row UNDISPOSITIONED/ambiguous/contradictory, a scratch run read as a pass, a parent leg claimed but not landed, or a hit awaiting verification (then also STOP-AND-REPORT). Never reported as either verdict above. |

No intermediate verdict ("mostly closed", "closed pending
controls") exists. Ambiguity resolves downward to INCOMPLETE.

**Batch 64 verdict (coordinator fills):** INCOMPLETE

## 3. SURFACE-NULL rule

SURFACE-NULL is **forbidden while any leg is unrun** — any
§1 row in OPEN-CARRIED / STILL-OPEN / STILL-MISSING /
PARTIAL / UNRUN / UNDISPOSITIONED state, any seat-537 gap
leg carried, or any parent leg (mirror PNG, promise
screenshot, row12 replies, Shanks) not landed. This restates
ROSTER7 ("SURFACE-NULL stays forbidden while the seat-537
legs are unrun"; SURFACE-INCONCLUSIVE stands) and batch-59
seat 586/587. Detector/parent-leg silence is recorded as
"no detector fired" / leg unrun, never as evidence of
absence, and never upgrades SURFACE-INCONCLUSIVE. Only an
`ALL-LEGS-CLOSED` verdict with every leg's closing evidence
cited lifts the prohibition — and lifting it is a separate
coordinator statement, not automatic in this batch.

Coordinator fill: SURFACE-NULL still forbidden? ___
(yes unless ALL-LEGS-CLOSED above; legs still unrun: ___)

## 4. Weights and counts — verbatim, no movement

- Weights before: **K 6.4 / P 5.5 / N 88.1**
- Weights after (coordinator transcribes verbatim): ___
  (must read K 6.4 / P 5.5 / N 88.1; LR = 1)
- Confirmation "no weight movement this batch": ___

No §2 verdict moves the weights: closing (or carrying)
controls/provenance items is bookkeeping about evidence
quality, not evidence for or against any weighted family.
A seat proposing a weight change is transcribed as a
proposal only. If the weights cannot be transcribed
verbatim, the verdict stays INCOMPLETE.

Cumulative count rule: count only agents that actually ran.
Cumulative was 530 at Batch 62 close; Batch 63 seats
621-630 are uncounted (GATE-CLOSED-SKIP). Batch 64 adds
only its landed seats: **530 + 10 = 540 if all of 631-640
ran**; if fewer landed, cumulative = 530 + (landed count),
stated as ___ / 10 landed, cumulative ___. Skipped/gated
seats are never counted, and this template seat counts only
when landed and CI-green, per coordinator accounting.

Batch totals (coordinator fills): seats landed ___/10;
items closed ___; items open-carried ___; undispositioned
___ (must be 0 for any verdict other than INCOMPLETE);
candidates ___ (sum of seat-reported counts only, never
recomputed); hits ___; puzzle state ___ (NOT SOLVED unless
a verified hit says otherwise).

## 5. Batch 65 gate (named, not opened by this template)

Next per ROSTER7: Batch 65, seats 641-650, "UNSET/deferred
closure on new artefacts only" (LEDGER; priceable only, no
run authorised, no flip path). It launches only when:
Batch 64 verdict is entered (not INCOMPLETE) with CI green
on the exact commit; every carried §1 item is either
assigned its close trigger/owner or explicitly parked (no
seat assumes a carried item's answer); weights transcribed
verbatim per §4; and no hit is awaiting verification.
Batch 65 itself upgrades nothing without a new artefact
(seat 641 audit; else CARRY-UNCHANGED), authorises no run,
and moves no weights. A hit, parameter-bearing statement,
or bar-passing separation at any point pre-empts this order
per ROSTER7 late-run/pre-emption rules (stop-and-report
first; key material never committed).

This template authorises nothing: not Batch 65, not any
control run, not any parent leg. Coordinator: fill §1-§4
from landed 631-639, enter exactly one verdict, commit,
watch CI to green, report the verdict.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
