# Seat 450 — Batch 45 synthesis template (pre-registered, fail-closed)

Candidates checked: 0. Hits: 0. NOT SOLVED (carried; this seat
checks nothing). Priceable only — this template authorises no
run, no session, no author contact, and no solver build.

**Default state as filed: INCOMPLETE.** This is a template the
coordinator/integrator fills after seats 441–449 land. Until
every line in §2 is filled from a named seat file and §3's
verdict is selected by its stated criteria, the Batch 45 state
is INCOMPLETE and no tier state, price, or readiness claim may
be quoted from this file. Blank, "TBD", or uncited = INCOMPLETE.

Inputs fixed at filing (not sibling seats): Batch 44 README
(MAINTENANCE-CARRIED, cumulative 440, candidates 0, hits 0;
gross oracle-lane workload 660,133, no unique total exists;
CI 48935520090 GREEN) and ROSTER5 Batch 45–46 lines. Sibling
batch-45 files (441–449) were not read by this seat.

## 1. State vocabulary (exactly one state per line in §2)

- **CLOSED** — the lane/tier is closed *as scoped in its seat
  file*: the seat states the closing scope, the count basis
  (gross vs unique, never summed across lanes), and what would
  reopen it. A null over a subset closes only that subset.
  "Deferred", "priced", and "designed" are never CLOSED.
- **DEFERRED** — work is named, counted where the seat gives a
  count, and explicitly not done. Deferred ≠ closed, deferred
  ≠ null, deferred rows carry forward verbatim until a named
  reopening trigger (seat 449 format) fires. A deferred line
  must state its trigger or "no trigger on record".
- **UNSET** — a required cell/count/state could not be filled
  from the seat file (missing, unpublished, or truncated ≠ 0).
  UNSET must name the exact cell; an unnamed gap is not UNSET,
  it is INCOMPLETE (§3). UNSET is never read as 0, never
  estimated, and blocks any price that depends on it.
- **PRICEABLE-ONLY** — a price/cost/closure-value figure exists
  on a stated measured basis and nothing was run to obtain a
  result. PRICEABLE-ONLY authorises no execution; execution
  needs its own gate (Gate B1/B2, Gate A, or trigger) on
  record. A price built on an UNSET cell is not priceable —
  that line is UNSET, not PRICEABLE-ONLY.

No other state words. In particular: no "done", "ready to run",
"effectively closed", or "null" for any lane this batch did
not execute (Batch 45 executes nothing; candidates 0).

## 2. Tier/lane lines (coordinator fills one line each)

Format per line: `STATE — count basis or UNSET cell — source
seat — reopening trigger / gate`. One line each; detail lives
in the seat file, not here. Anchors below are roster-fixed
inputs to check against, not results.

- **Run A:** ____ — F = 169 census anchor (ROSTER5 seat 458);
  counts unchanged unless seat 443/448 states otherwise with
  basis. Execution: Gate B2 only; this batch prices, not runs.
- **R1:** ____ — L37–40 price refresh on measured F_unique
  (seat 443); gross vs unique stated, lanes never summed.
- **R1b:** ____ — novel L36 = 311 anchor (seat 443); priced
  separately from R1, never merged into R1's line.
- **R2:** ____ — no roster anchor in Batch 45; state taken
  only from a named seat file (448 tier table), else UNSET
  with the missing cell named. Do not infer from R1/R3.
- **R3:** ____ — 465 frozen-deferred / 261 tiled-deferred
  carried (seat 441); expected DEFERRED unless seat 441
  closes a named subset; deferred ≠ closed.
- **R4:** ____ — 143 D4-flagged lower bound, multiplicity
  route 0 (seat 442); a lower bound is not a total, and
  empty-as-result discipline applies.
- **R5:** ____ — no roster anchor in Batch 45; as R2: named
  seat source or UNSET cell named. Do not infer from R4.
- **H1 (hash lane):** ____ — per-cell counts recovered from
  CI log or carried unpublished (seat 444); unpublished =
  UNSET cells named, no estimates substituted.
- **H2 (hash lane):** ____ — design + pricing only: cells,
  caps, controls pre-registered (seat 445); execution
  decision-gated, not run. Best possible state this batch:
  PRICEABLE-ONLY (never CLOSED, never executed).
- **Tail p=10:** ____ — admissible, pricing refresh
  (seat 446); admissible ≠ run.
- **Tail p=11:** ____ — declared-decision pricing only
  (seat 446); needs the declared decision on record before
  any use; pricing alone is PRICEABLE-ONLY at best.
- **Tail p≥12:** ____ — dead, not re-spent (seat 446);
  CLOSED-as-dead only if seat 446 re-asserts the scope,
  else DEFERRED/UNSET per its text. No new spend priced.
- **Run C (R3/R4):** ____ — decision pricing refresh:
  session cost vs closure value, owner decision brief
  (seat 447); PRICEABLE-ONLY at best; the decision itself
  is the owner's, not this batch's.

Cross-checks before §3 may leave INCOMPLETE: seat 448
tier-table gross-vs-unique re-assertion (truncated = 0
everywhere or cells named UNSET) agrees with every line
above; seat 449 trigger audit covers every DEFERRED line;
no line sums gross across lanes; no unique total is claimed
(Batch 44: none exists).

## 3. Overall Batch 45 verdict vocabulary (pick exactly one)

- **INCOMPLETE** — default as filed; also the verdict if any
  §2 line is blank/uncited, any UNSET cell is unnamed, seat
  448 disagrees with a §2 line, or a DEFERRED line lacks a
  trigger statement. INCOMPLETE authorises nothing.
- **PRICEABLE-ONLY-CARRIED** — every §2 line filled and cited,
  cross-checks pass, all execution still gated, deferred and
  UNSET items named and carried. This is the strongest
  verdict Batch 45 can reach: it records prices and states,
  it does not close the puzzle, any unrun tier, or any gate.
- **PRICEABLE-WITH-UNSET-CELLS** — as above, but ≥1 named
  UNSET cell blocks a dependent price; those lines read
  UNSET, the rest are priced/carried. Still authorises no run.
- No HIT / SOLVED / NULL verdict exists for Batch 45:
  candidates checked 0, hits 0, nothing executed. Any such
  word appearing in the filled template voids it back to
  INCOMPLETE until corrected.

Weights, verbatim, no movement: **K 6.4 / P 5.5 / N 88.1**
(LEDGER, no flip path — Batch 44 README; ROSTER5 Batch 45
header). Pricing, deferral, or an UNSET cell moves no weight.
Gates A/B remain as Batch 44 left them (UNAPPROVED / NO-GO)
unless a gate decision is separately on record; this template
records gate state, it never grants it. Breakdown state
carried: INTAKE-NOT-LANDED (Batch 44). Prize unmoved as of
2026-12-12 (Batch 44); re-verify before quoting later.

Carried open items that Batch 45 does not close and must not
silently drop (Batch 44): provenance 431 mirror PNG OPEN,
432 promise screenshot OPEN (copy landed, labelled
coordinator-record), 433 HINTS row12 OPEN — all parent
live-browser legs, non-blocking, not citable as sourced;
434 gate negative controls A/B/C not run (gate items OPEN);
count discrepancies D2–D8/D10 carried named. Closed in
Batch 44 and not reopened here: 435 exit codes, 436 Batch-29
count, 437 negative ledger v5, 438 reconciliation, 439
artefact inventory.

## 4. Batch 46 readiness (Gate B1 decision-gated)

Batch 46 (seats 451–460) is the solver-build commission:
DECISION-GATED Gate B1, flip-enabling, itself checks 0 real
candidates (ROSTER5). Readiness is decided by Gate B1 state
on record, not by Batch 45 prices:

- **Gate B1 closed / no approval on record → GATE-CLOSED-SKIP.**
  Batch 46 does not launch; seats 451–460 are **not counted**
  as run agents and are not backfilled with substitute work.
  The programme advances to the 461+ gating rules as written:
  seat 461+ (Batch 47) is itself Gate B2-gated and requires
  solver built + benchmark passed + owner session approval —
  none of which a skipped Batch 46 supplies, so Batch 47
  likewise cannot launch on a skip; Batch 48 stays
  trigger-gated (GATE-CLOSED-SKIP absent a sourced
  parameter), Batch 49 stays Gate A-gated, and Batch 50
  (ledger synthesis) lists skipped gated batches explicitly
  (seat 499). A skip is recorded, never silently renumbered.
- **Gate B1 approval on record → READY-WITH-CARRIED-ITEMS**
  only if all of: §3 verdict is PRICEABLE-ONLY-CARRIED or
  PRICEABLE-WITH-UNSET-CELLS (not INCOMPLETE); Run A / R1
  lines are filled on measured counts (F = 169 anchor, R1
  L37–40) with no UNSET cell inside the Option 2 A+R1 scope
  (seat 388 scope, ROSTER5 seat 451) — an UNSET there means
  NOT-READY until resolved or scope formally narrowed;
  carried Batch 44 items above are re-listed in the Batch 46
  brief; and the commission brief repeats: synthetic inputs
  only, 0 real candidates, counts only, no key material in
  repo. Missing any one → NOT-READY, named reason, no launch.
- Either way, Batch 45 prices authorise no build and no run;
  Gate B1 approval is the owner's recorded decision, and
  Gate B2 (execution) remains a separate later decision.

## 5. Filing record

Seat 450, Batch 45. Candidates checked: 0. Hits: 0.
Template only — closes no tier, lane, gate, or carried item.
Coordinator fills §2–§4 at integration; until then the
Batch 45 state is INCOMPLETE.
