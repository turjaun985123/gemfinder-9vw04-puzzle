# Batch 53 — Seat 530 — ROSTER6: Synthesis Template

## Status

- Programme state carried into this template: HEAD 02a3747, cumulative 480, NOT SOLVED.
- Weights carried verbatim, unchanged by this template: K 6.4/P 5.5/N 88.1.
- This template seat records candidates 0 and hits 0.
- Synthesis status defaults to **INCOMPLETE** and remains INCOMPLETE until every required slot below is filled from seats 521–529 and every fail-closed check passes.
- This template authorises no run, no search, no spend, and no Batch 54 launch; any such step requires separate explicit authorisation outside this file.

## Tier states (one line each)

- K tier: state unset in this template — fill from seats 521–529 evidence only, otherwise leave INCOMPLETE.
- P tier: state unset in this template — fill from seats 521–529 evidence only, otherwise leave INCOMPLETE.
- N tier: state unset in this template — fill from seats 521–529 evidence only, otherwise leave INCOMPLETE.

## Pricing classification

Once, and only once, the synthesis is complete, classify it as exactly one of:

- **PRICEABLE** — every cell needed to price the next step is set, sourced to a seat 521–529 slot, and no unset cell remains.
- **PRICEABLE-WITH-UNSET-CELLS** — the next step can be priced only with explicitly enumerated unset cells, each named below with its pricing impact and the seat or decision needed to set it.

Fail-closed rules for classification:

- If any required slot is empty, ambiguous, unsourced, or contradicted by another slot, the classification is neither of the above; status stays INCOMPLETE.
- An unset cell that is not enumerated cannot be absorbed into PRICEABLE-WITH-UNSET-CELLS; its discovery returns the synthesis to INCOMPLETE until enumerated.
- PRICEABLE must not be claimed while any unset cell is listed, however small its stated impact.
- Neither classification authorises a run; pricing readiness and run authorisation are separate gates.

## Seat slots 521–529 (to be filled by synthesis, not by this template)

For each seat, fill every field; leave no field blank — write `unset` explicitly where a seat did not set it, so unset cells are visible rather than implied.

| Seat | Claim (one line) | Evidence pointer | Verdict | Candidates counted | Hits counted | Unset cells left |
| --- | --- | --- | --- | --- | --- | --- |
| 521 | unset | unset | INCOMPLETE | unset | unset | unset |
| 522 | unset | unset | INCOMPLETE | unset | unset | unset |
| 523 | unset | unset | INCOMPLETE | unset | unset | unset |
| 524 | unset | unset | INCOMPLETE | unset | unset | unset |
| 525 | unset | unset | INCOMPLETE | unset | unset | unset |
| 526 | unset | unset | INCOMPLETE | unset | unset | unset |
| 527 | unset | unset | INCOMPLETE | unset | unset | unset |
| 528 | unset | unset | INCOMPLETE | unset | unset | unset |
| 529 | unset | unset | INCOMPLETE | unset | unset | unset |

Slot-filling rules:

- Copy each seat's claim and counts as that seat reported them; do not recompute, round, merge, or silently correct them in synthesis — flag discrepancies as unset cells instead.
- The evidence pointer must name the seat file and the specific section relied on; a pointer to a whole file with no section counts as unset.
- A seat with no report, or a report that cannot be read, keeps its slot INCOMPLETE and blocks classification; do not substitute another seat's result for it.
- Totals in synthesis, if stated, must be shown as an explicit sum over the nine slots so any unset slot visibly breaks the total.

## Verdict vocabulary (closed set)

Use only these verdicts in the slots and synthesis; any other wording is a template violation and returns status to INCOMPLETE:

- `INCOMPLETE` — default; slot or synthesis not yet fillable from evidence.
- `CONFIRMED` — claim established by the cited evidence as stated.
- `REFUTED` — claim contradicted by the cited evidence as stated.
- `UNRESOLVED` — evidence gathered but does not settle the claim either way.
- `BLOCKED` — claim could not be tested; the blocker must be named in the unset-cells field.
- `NO-CHANGE` — seat result leaves the carried programme state and weights exactly as they were.

Synthesis-level verdicts are restricted further: the completed synthesis may conclude only PRICEABLE or PRICEABLE-WITH-UNSET-CELLS as its pricing classification, with INCOMPLETE as the fail-closed default before completion.

## Weights

- Weights verbatim: K 6.4/P 5.5/N 88.1.
- Synthesis must restate the weights exactly as above or explicitly record a proposed change as an unset cell requiring a ruling; silent drift, renormalisation, or rounding is prohibited.
- If any seat 521–529 proposes different weights, record the proposal in that seat's slot and list the weight decision as an unset cell; do not adopt it in this synthesis.

## Unset-cell register

Enumerate every unset cell here before claiming PRICEABLE-WITH-UNSET-CELLS; an empty register is required for PRICEABLE.

| # | Unset cell | Source seat(s) | Pricing impact if left unset | What would set it |
| --- | --- | --- | --- | --- |
| — | none enumerated yet — synthesis INCOMPLETE | — | unpriced until enumerated | fill seats 521–529 slots first |

## Batch 54 readiness (fail-closed checklist)

Batch 54 is ready to be proposed only when every box below is checked with evidence; any unchecked box means not ready, with no partial-readiness claim:

- [ ] All nine slots (521–529) filled, with no field left blank and every `unset` carried into the unset-cell register.
- [ ] Every slot verdict drawn from the closed vocabulary above.
- [ ] Tier states for K, P, and N each stated in one line and sourced to named slots.
- [ ] Weights restated verbatim as K 6.4/P 5.5/N 88.1, or a weight change explicitly listed as an unset cell awaiting a ruling.
- [ ] Pricing classification declared as exactly one of PRICEABLE or PRICEABLE-WITH-UNSET-CELLS, consistent with the unset-cell register.
- [ ] Candidate and hit counts totalled only as explicit sums over the nine slots, with discrepancies flagged rather than corrected.
- [ ] Batch 54 scope, if proposed, derived only from confirmed or unresolved slot claims — not from blocked or incomplete slots.
- [ ] Separate explicit authorisation obtained before any Batch 54 run; this template and its completed synthesis authorise no run by themselves.

## Close

Seat 530 delivers this template only: default INCOMPLETE, fail-closed, authorising no run, with candidates 0 and hits 0 recorded for this seat.
