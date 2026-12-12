# Seat 650 — Batch 65 synthesis template (fail-closed)

Candidates checked 0, hits 0, NOT SOLVED. Authorises nothing:
no run, no search/census/enumeration, no oracle, no solver
build, no author contact, no lookup. Priceable only.
Counts/hits only; never fragments, scalars, or keys. No shared
file edited; no commit (coordinator commits, CI is judge). No
sibling batch-65 files read by this seat — seats 641-649 run
in parallel; this is a fill-in template, not a verdict on them.

State at writing: HEAD 4c26da8, cumulative 540 agents at
Batch 64 close (batch-64 README: 10/10 ran, cumulative 540,
verdict CONTROLS-OPEN-CARRIED, candidates 0, hits 0); Batch 63
and Batch 61 GATE-CLOSED-SKIP, their seats uncounted. Batch 65
class per `agents/ROSTER7.md`: LEDGER, no flip path —
"UNSET/deferred closure on new artefacts only (priceable only,
no run authorised, no flip path)". Weights K6.4/P5.5/N88.1
verbatim, no movement (§4).

Carried-in state (batch-53 README, re-asserted seat 588 as
CARRY-UNCHANGED): verdict PRICEABLE-WITH-UNSET-CELLS; gross
F_clean / removal splits / controls / gate-passers recovered
from batch-37 CI log 48933814407 at the levels batch 53
states; remaining UNSET incl. R6 all cells, R0/R1b-novel and
R3/R4 subset + per-family gate cells, R1b novel-controls,
R2 post-control rows, R0/R2/R5-L29 subsumption + control
splits, D7 unique total, seat-211 uncapped, H2 cells;
R1b 311-vs-484 unreconciled (quote only with definition
label); R3 composition settled in definition, evidence owed,
Run C scope blocker; truncated-366 correction (blanket
truncated=0 lane-false, quotable only excluding seat 366);
R3/R4 deferred rows searched 0, R4 qualifiers >=143 a floor.
Nothing above is upgraded by this template; coordinator
upgrades a cell only from a new artefact landed in 641-649,
never from elapsed batches, re-quotation, or absence.

## 1. Tier states — one line each (coordinator fills)

Exactly one line per tier, filled only from the landed seat
named. Each line states: state word (§2), gross vs unique
where set, UNSET cells by name, deferred count/status, and
reopening trigger. UNSET is never 0, never interpolated,
never zero-filled; measured 0 (R2) is a result, not UNSET;
deferred is not closed and searched stays 0 unless a landed
artefact says otherwise; gross prices nothing, F_unique
prices, lanes/tiers are never summed. Any tier line left
blank, ambiguous, or unprovenanced forces INCOMPLETE (§2).

- R0: ___ — gross/F_unique/controls/truncated as set or
  UNSET per cell (645), subset gate cell state, status
  (UNRUN-FROZEN carried or changed by named artefact),
  reopening trigger: ___.
- R1: ___ — per-length gross/F_unique/controls/truncated as
  set or UNSET per cell (645), deferred state, reopening
  trigger: ___.
- R1b: ___ — 311-vs-484 settled by ruling/artefact or
  carried named with definition label (642), novel-controls
  and novel-subset gate cells set or UNSET (645), never
  averaged or zero-filled, reopening trigger: ___.
- R2: ___ — CLOSED empty-by-supply re-asserted or changed
  by named artefact (646), F_unique measured-zero vs
  post-control rows UNSET kept distinct, reopening
  trigger: ___.
- R3: ___ — composition tension (361 vs 365 scan families)
  settled or carried as Run C scope blocker for late-run
  Batch 57 (643), admitted/deferred bands as set or UNSET
  (645/647), deferred searched 0, reopening trigger: ___.
- R4: ___ — qualifiers >=143 stated as a floor, never an
  expect value; deferred qualifiers/total as inequalities
  or UNSET (647), qualifier-subset gate cell state (645),
  reopening trigger: ___.
- R5: ___ — per-length gross/F_unique/controls/truncated
  as set or UNSET per cell (645), deferred/excluded state
  re-asserted (647), L29 subsumption cell state, reopening
  trigger: ___.
- R6: ___ — F_unique + truncated + all cells recovered
  from a new artefact or carried UNSET and excluded, no
  price (646); deferred = F_unique (UNSET if F_unique is),
  never quoted as 0, reopening trigger: ___.

Cross-tier lines (one line each, same rules):

- Truncated blanket: ___ — truncated-366 correction
  re-asserted (644); truncated=0 quoted only lane-qualified
  excluding seat 366; absence never read as a pass;
  batch-24/26 caution lanes stated or carried.
- Prices: ___ — re-priced only if a measured rate landed
  (late-run 47) with source cited, else prices carried
  verbatim (648); no hours invented, no UNSET cell priced.
- Tier-table v7: ___ — gross vs unique, deferred rows +
  reopening triggers per seat-369 format, UNSET cells
  named (649); table agrees with every tier line above or
  the disagreement is listed as an unset cell.

Seat slots 641-649 (one line each, coordinator completes;
PASS only with the named artefact in the landed file,
otherwise FAIL, which forces INCOMPLETE):

- 641 New-artefact audit since Batch 53/588: ___ — each new
  artefact named with source, or CARRY-UNCHANGED recorded;
  nothing upgraded without source.
- 642 R1b 311-vs-484: ___ — settled from artefacts or
  carried named; never averaged or zero-filled.
- 643 R3 composition (361 vs 365): ___ — settled or carried
  as Run C scope blocker for late-run Batch 57.
- 644 Truncated-366 correction: ___ — re-asserted;
  truncated=0 lane-qualified; absence not a pass.
- 645 Gross/removal/control/gate-passer cells: ___ —
  recovered from new artefacts or carried UNSET per cell.
- 646 R6 + R2: ___ — R6 recovered or carried UNSET; R2
  closed empty-by-supply re-asserted.
- 647 Deferred R3/R4: ___ — deferred not closed, searched
  0, R4 qualifiers 143 a floor, never an expect value.
- 648 Re-pricing: ___ — measured rate cited or prices
  carried verbatim; no hours invented.
- 649 Tier-table v7: ___ — gross vs unique, deferred rows +
  reopening triggers, UNSET cells named.

## 2. Verdict vocabulary (exactly one; default INCOMPLETE)

Per-cell/per-tier state words, closed set: `RECOVERED`
(set from a named new artefact) / `SETTLED` (tension closed
by ruling or artefact) / `CARRIED-UNSET` / `CARRIED-NAMED`
(tension/blocker carried with reason + close trigger) /
`CLOSED-EMPTY-BY-SUPPLY` (R2 only, measured) / `DEFERRED`
(searched 0) / `EXCLUDED` / `CARRY-UNCHANGED` (641 only) /
`UNDISPOSITIONED` (default). Any other wording, a blank
cell, or a value without its source is UNDISPOSITIONED.

Batch verdict, exactly one of:

| Verdict | Required, all of it |
|---|---|
| `PRICEABLE` | 641-649 all landed/seat-complete and CI-green; every §1 tier/cross-tier line and seat slot dispositioned; unset-cell register (§3) EMPTY — zero UNSET cells, zero carried tensions/blockers, R6 set and priced or formally excluded by ruling, prices sourced to a measured rate or carried verbatim. Authorises no run. |
| `PRICEABLE-WITH-UNSET-CELLS` | As `PRICEABLE` except the register is non-empty: every remaining UNSET cell / carried tension / blocker enumerated in §3 with pricing impact and what would set it; no UNSET cell priced, zero-filled, or absorbed silently. Authorises no run. |
| `INCOMPLETE` | DEFAULT. Any seat missing/not seat-complete, any line/slot UNDISPOSITIONED, ambiguous, contradictory, or unprovenanced, an unenumerated UNSET cell discovered, a price with invented hours, or a hit awaiting verification (then also STOP-AND-REPORT). Never reported as either verdict above. |

No intermediate verdict ("mostly priceable", "priceable
pending R6") exists. Ambiguity resolves downward to
INCOMPLETE. PRICEABLE must not be claimed while any UNSET
cell is listed, however small its stated impact. Neither
priceable verdict authorises a run: pricing readiness and
run authorisation (Gate B1/B2, Run A/C, H2, tail) are
separate owner/coordinator decisions, none taken here.

**Batch 65 verdict (coordinator fills):** INCOMPLETE

## 3. Unset-cell register (coordinator fills; empty = PRICEABLE)

Enumerate every cell/tension/blocker still UNSET or carried
after 641-649. A carried-in item (§0) absent from this
register must be shown RECOVERED/SETTLED in §1 with its new
artefact cited — silent disappearance forces INCOMPLETE.

| # | UNSET cell / carried item | Source seat(s) | Pricing / quoting impact | What would set it |
|---|---|---|---|---|
| ___ | ___ | ___ | ___ | ___ |

Register count: ___ (0 required for PRICEABLE; >=1 with
every row complete for PRICEABLE-WITH-UNSET-CELLS).

## 4. Weights and counts — verbatim, no movement

- Weights before: **K6.4/P5.5/N88.1**
- Weights after (coordinator transcribes verbatim): ___
  (must read K6.4/P5.5/N88.1, i.e. K 6.4 / P 5.5 / N 88.1;
  LR = 1)
- Confirmation "no weight movement this batch": ___

No §2 verdict moves the weights: recovering or carrying
UNSET/deferred cells is bookkeeping about pricing inputs,
not evidence for or against any weighted family. A seat
proposing a weight change is transcribed as a proposal
only. If the weights cannot be transcribed verbatim, the
verdict stays INCOMPLETE.

Cumulative count rule: count only agents that actually ran.
Cumulative was 540 at Batch 64 close; Batches 61 and 63
seats are uncounted (GATE-CLOSED-SKIP). Batch 65 adds only
its landed seats: **540 + 10 = 550 if all of 641-650 ran**;
if fewer landed, cumulative = 540 + (landed count), stated
as ___ / 10 landed, cumulative ___. Skipped/gated seats are
never counted, and this template seat counts only when
landed and CI-green, per coordinator accounting.

Batch totals (coordinator fills): seats landed ___/10;
tier lines dispositioned ___/8; UNSET cells carried ___;
cells recovered ___; undispositioned ___ (must be 0 for
any verdict other than INCOMPLETE); candidates ___ (sum of
seat-reported counts only, never recomputed); hits ___;
puzzle state ___ (NOT SOLVED unless a verified hit says
otherwise).

## 5. Batch 66 gate (named, not opened by this template)

Next per ROSTER7: Batch 66, seats 651-660, "S-row
pre-registration refresh S2/S5/S4" (LEDGER/design; no flip
path, none run). It launches only when: Batch 65 verdict is
entered (PRICEABLE or PRICEABLE-WITH-UNSET-CELLS, not
INCOMPLETE) with CI green on the exact commit; the §3
register is complete, so no Batch 66 seat assumes an UNSET
cell's value; weights transcribed verbatim per §4; and no
hit is awaiting verification. Batch 66 itself runs no
S-row and authorises nothing — Batch 67 execution stays
DECISION-GATED on an owner/coordinator adoption line naming
the row(s), and unadopted rows are not run. A hit,
parameter-bearing statement, or bar-passing separation at
any point pre-empts this order per ROSTER7 late-run/
pre-emption rules (stop-and-report first; key material
never committed).

This template authorises nothing: not Batch 66, not any
run, not any price. Coordinator: fill §1-§4 from landed
641-649, enter exactly one verdict, commit, watch CI to
green, report the verdict.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
