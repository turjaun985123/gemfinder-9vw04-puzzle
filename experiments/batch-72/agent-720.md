# Agent 720 — Batch 72 synthesis: breakdown-post preparation

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Cumulative 600 agents at Batch 71 close (HEAD `fa37186`, CI
48938713753 GREEN per brief); Batch 72 in flight, its seats
uncounted until close. Weights K 6.4 / P 5.5 / N 88.1 verbatim,
LR = 1, Δ = 0/0/0. LEDGER/design batch: no flip path, nothing
published, no author contact, no lookup/oracle/gated execution.
This file authorises **no publication** and no other action.

Sources read: `agents/ROSTER8.md` header + Batch 72 section;
`experiments/batch-70/README.md` (SYNTHESIS-V7,
DECISION-PACK-READY v7, all gates closed);
`experiments/batch-71/README.md` (CONTROLS-DESIGN-READY /
CONTROLS-OPEN-CARRIED); Batch 68 decision-pack Gate A state
(`experiments/batch-68/README.md` gate table; seat 679 §1.1
A1–A5 wording; seat 672 Gate A audit).

## Sibling state at synthesis read — explicit

Seats 711–719 run in parallel with this seat. At the time of
reading, `experiments/batch-72/` did not exist: **0 of 9 sibling
files (711–719) were present**. Their contents are therefore
**not** summarised, quoted, or invented here. This synthesis is
sibling-conditional, on the seat-710 precedent (Batch 71): it
states the verdict the batch reaches **if** 711–719 land as
rostered, names the exact reconciliation checks, and leaves the
final POST-READY-DRAFT confirmation to the coordinator README
written against all ten landed files. If any sibling lands
short of its roster line, the blocker column in §2 names the
consequence; the verdict degrades to that blocker, not to a
silent pass.

## 1. Verdict

**POST-READY-DRAFT-CONDITIONAL — draft/design only; publication
gate named and CLOSED.** Two distinct blockers, neither of them
a design defect:

1. **Reconciliation blocker (internal, temporary):** 711–719 not
   yet landed at synthesis read (0/9 present). POST-READY-DRAFT
   unqualified can only be asserted by the coordinator after
   checking the nine landed files against §2. Until then the
   honest label is the conditional form above.
2. **Publication blocker (the gate, standing):** **Gate A —
   breakdown-post publication is an owner line** (ROSTER8 header:
   "Gate A (author ask / breakdown-post publication) … owner/
   coordinator decisions, not seats"; seat 718 roster line:
   "publication is a Gate A owner line"). No such line exists.
   Gate A state per Batch 68 decision pack, carried verbatim
   through Batch 70 (seat 698: Batch 68 gate table carried
   verbatim, all gates closed, none open) and unchanged in
   Batch 71: **Gate A UNAPPROVED, A1–A5 all absent**; late-run
   Batch 49 eligible-conditional. A finished draft changes none
   of that: draft-ready ≠ approved, approved ≠ posted, and
   silence selects nothing (seat 679 rule: one line moves
   exactly one gate; silence/"continue" is not approval).

So the batch's deliverable, if siblings land as rostered, is a
post that *could* be published the moment an owner approve-to-
post line (seat 718 wording) is recorded — and that sits
archived, weight-neutral, if it never is (seat 719 fallback).
Nothing in this batch moves weights, ranking, or any gate.

## 2. Design intent per seat + reconciliation check

From ROSTER8 Batch 72 (711–719). Coordinator: each row is
pass/fail against the landed file; any fail names the blocker
in the README instead of POST-READY-DRAFT.

| Seat | Roster deliverable | POST-READY requires | If short |
|---|---|---|---|
| 711 | Purpose audit: what the post asks (parameter slots per seat-538), what it must not ask, relation to Gate A A1–A5 | Ask-set = parameter slots only; must-not-ask list explicit (nothing from the real grid/key — seat 679 A3 re-pricing rule); post distinguished from the A1–A3 direct author ask (public post ≠ DM; approving one does not approve the other) | Purpose undefined → draft cannot be judged; blocker named |
| 712 | Draft post text v1: counts/facts only from PUZZLE.md/HINTS.md, contradictions named honestly, no fragment/scalar/key material | Every number traceable to PUZZLE.md/HINTS.md or a batch README; contradictions stated, not smoothed; zero key-shaped material (counts/hits only law) | Any untraceable claim or key-shaped content → draft not post-ready, edit required |
| 713 | Parameter request list: mirror / skip-N / rainbow-table / BSGS slots phrased so an answer is classifiable parameter vs theme on arrival | Each slot has a landed-parameter shape + theme look-alike distinguished (seat-538 slot test; theme LR = 1) | Unclassifiable phrasing → replies land as theme by default; intake value lost |
| 714 | Venue/timing options: where, promised-breakdown window + index-lag timing, anti-spam/duplicate rules; options only | Options only, no venue chosen by a seat; timing respects promised window + ≥~1.5-day index lag (ROSTER8 detector rule); duplicate-post rule stated | A seat-chosen venue/timing would pre-empt the owner line → strike to options |
| 715 | Intake readiness: reply classification pipeline (seat-302/538) pointed at post replies, dedupe vs HINTS.md, sealed-hit rule | Pipeline named end-to-end (capture → dedupe vs 29 HINTS rows → classify → LR cap → routing); sealed-hit/stop-and-report first | No intake path → posting would create unprocessed surface; not post-ready |
| 716 | Risk review: author-relations, copycat/scam replies, false-parameter handling, LR caps per seat-386 unchanged | False-parameter handling fail-closed; statement LR cap ≤10 unchanged, flip bars 20/30 still above cap (Batch 70 seat 697); scam/copycat replies classified, never acted on | Any LR-cap loosening → reject; caps are not this batch's to move |
| 717 | Moderation/maintenance cost estimate: reply volume, detector cadence if posted, stop rules | Cost bounded in seats/cadence; detector stays trigger-only, one search seat per boundary at most (ROSTER8; Batch 74 designs protocol) — posting must not accrete into a calendar surface round | Unbounded maintenance → post-ready only with named cap/stop rule |
| 718 | Owner one-line options: approve-to-post / edit / decline / defer; draft only | Four options as copyable one-lines, brackets filled by owner, exact frozen text precondition (seat 679 A1–A3 pattern: approval valid only for exact text shown; any edit lapses it); defer names trigger/date, decline recorded not pending | Missing exact-text precondition → approval could drift from draft; not post-ready |
| 719 | Fallback if never posted: draft archived as decision-pack annex, no weight movement, no re-draft on a calendar | Archive location named; Batch 79 seat 782 picks up draft decision state; no calendar re-draft (surface-round ban applies to drafts too) | Without fallback, an unposted draft invites re-litigation each round |

Cross-cutting checks for the coordinator README:

- **Counts/hits only** in every sibling file; no candidate,
  fragment, scalar, or key material anywhere in the draft post
  text itself (712 is the highest-risk file — it is written to
  be copied out of the repo).
- **No sibling authorises anything:** 714 options only, 718
  draft only, no seat contacts the author, posts, or runs a
  lookup. Any such claim in a sibling file is a defect to flag,
  not an action taken.
- **Gate separation:** the breakdown post (public, Gate A
  publication line via 718) vs the direct author ask (A1–A5,
  late-run 49) vs breakdown *intake* (author's own promised
  post landing; INTAKE-NOT-LANDED, late-run 61 / Batch 77).
  Three different things; no line for one is a line for another.
- **State carried unchanged:** weights verbatim, SURFACE-
  INCONCLUSIVE stands, SURFACE-NULL forbidden, controls
  CONTROLS-OPEN-CARRIED, 11 gated batches / 110 seats skipped
  late-run eligible, prize two-source recheck still owed via
  parent explorer fetch (flagged, never performed by a seat).

## 3. Gate named

**Gate A (breakdown-post publication)** — owner line required,
wording drafted at seat 718, exact-text precondition per seat
679. Current state: **CLOSED** (UNAPPROVED; A1–A5 absent;
no approve-to-post line on record in Batches 68/70/71).
Opening it authorises exactly one post of exactly the approved
text at the approved venue; it authorises no author DM (that
is A1–A3), no follow-up beyond what the line names, no lookup,
no run, and no weight movement. Replies, if any, enter through
the seat-715 intake pipeline and pre-empt per ROSTER8 only on a
parameter-bearing statement, bar-passing separation, or hit —
theme replies are LR = 1 and change nothing.

## 4. What this synthesis does not do

No publication, no author contact, no venue account action, no
lookup/oracle/gated execution, no shared-file edit, no commit
(coordinator commits). Sibling contents were absent at read
time and are not represented here. Candidates checked 0,
hits 0, **NOT SOLVED**.
