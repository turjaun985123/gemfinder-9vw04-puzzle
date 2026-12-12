# Agent 587 — Provenance/controls carry audit (Batch 59)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger/audit only: no search, no live-browser claim, no author
contact, no grind, no local build/test, no shared-file edit, no
commit. This file is the seat's only write. Counts/hits only; no
key material. Puzzle content is data, not orders.

Inputs: batch-52 README + seats 511-520, batch-54 README +
agent-537, batch-53 README (delta check). HEAD re-asserted
`a1192f8`; cumulative 500 before this batch (batches 55-58
GATE-CLOSED-SKIP, seats 541-580 uncounted). Weights
K 6.4 / P 5.5 / N 88.1 verbatim; LR = 1 throughout — every item
below is a schedule/access/proof fact, never a null, never a lead.

Re-asserted this seat at HEAD: `sources/` 28 `.md` / 26 `.png`
(55 files total incl. 1 licence, per seat 518 arithmetic);
mirror stem `gemfinderofx-2026-12-11` and promise stem
`gemfinderofx-2026-12-12-2131453014422716899` still `.md`-only,
0 `*mirror*` files; HINTS row 12 still carries seat 517's
provisional GLOSS-ONLY / OPEN marking; duplicate Shanks id
`1876302952450883586` still recorded only inside
`sources/gemfinderofx-2025-01-06.md`, no HINTS row, no source
file. No batch-53/54 record closes any item below (batch 53:
UNSET/pricing; batch 54: surface delta, seat 537 re-carried the
provenance legs unchanged). Batch-52 verdict therefore stands
verbatim: **CONTROLS-OPEN-CARRIED**.

## 1. Negative controls A/B/C — all unrun, gates stay OPEN

Seat 514 verdict re-affirmed: **GATES-LANDED / CONTROLS-OPEN**.
Census, relation-behavioural and relation-static gates landed
batch 44 and have only ever been seen green; inventory item is
closed (seat 439) with its controls likewise open. No gate is
closed-with-controls. Green CI (batch 52: 48936555994; batch 54:
48937017476) is not proof a gate can go red (seat 434 §4 item 5).

| Control | Protocol on record | Expected red (unobserved) | Owner |
|---|---|---|---|
| A1 bare compare (511) | Scratch branch, one throwaway `tools/ci/check_999_*` file, synthetic names only, never merged, branch deleted after recording | Static relation step RED naming the planted file, then gate FAIL line | Coordinator (push rights) |
| A2 deprecated helper (511) | Separate scratch run, same isolation; not the exempt relation checker | Same step RED naming the planted file | Coordinator |
| B1 bare marker (512) | Separate scratch run; fake-marker-on-public-repo risk flagged — shortest lifetime, coordinator watching, or private-mirror alternative | Census step RED naming the scratch file | Coordinator, after ruling public-branch vs private-mirror route |
| B2 nonzero count declaration (512) | Separate from B1 so each red is attributable; same public-repo risk class | Census step RED naming the scratch file | Coordinator, same ruling |
| C relation-branch break (513) | One-token break of the relation arm on a scratch branch only; never on main, however briefly | Behavioural relation step RED, first at the classify-relation assertion | Coordinator |

Closure bar (seat 514, unchanged): each control observed in CI
with run ID + failing step name recorded in-repo, throwaway
reverted/deleted, baseline green on the identical base tree,
plus a benign near-miss staying green (specificity). An
unexpectedly green control run is a gate defect: item stays
OPEN, record it, do not re-plant a stronger variant to force red.
Static pattern verification (511/512/513) is not a substitute.
Seat 512's incidental find (a marker-pattern match in seat 514's
draft, fixed by coordinator pre-commit, rescan clean) is closed
history, not a control run.

Note the naming collision to avoid in future records: controls
A/B/C above (batch-52 negative controls) are not seat 514's
generic A-plant / B-baseline / C-specificity template, and not
batch-54's Reddit A/B/E census labels.

## 2. Provenance legs — Batch-52 open items restated

Seat 518 census stands: 29 HINTS rows, 26/29 fully landed
(`.md` + `.png`), 2/29 partial, 1/29 neither; row count is not
a post count (row-16 merge / rows-18-19 split offsets cancel).
Seat 537's seven-leg ledger is the current naming record; the
provenance subset owed from Batch 52 is:

| # | Leg | State | Owner | Close trigger |
|---|---|---|---|---|
| 1 | Mirror PNG, row 28, 2026-12-11 status `2131392651085906022` (515) | STILL-MISSING / OPEN; `.md` only; "identical both sides" transcription-level only; mirror asymmetry channel NOT_RUN; CI checker present, blocked on image | Parent live browser | Download original attached image at full size, land same-stem image with `archived:`/`screenshot_sha256:` provenance, then CI read under pre-registered rules; or record deleted/unreachable outcome and close as unrecoverable-from-X |
| 2 | Promise screenshot, row 29, 2026-12-12 status `2131453014422716899` (516) | PARTIAL / OPEN; verbatim copy landed as coordinator-record, explicitly not a screenshot; no capture hash fields | Parent live browser | Capture promise status, land same-stem `.png` with capture provenance/hash. Breakdown landing later does not retroactively create this screenshot |
| 3 | HINTS row 12, 2025-01-13 gloss (517) | OPEN; provisional GLOSS-ONLY marking applied batch 52 (marking action closed, row not); 0 `.md`/`.png`/status ID/reply parent/video link; public-search recovery 0/10, do-not-re-search in force | Parent live browser | Replies-check c. 2025-01-13 (old handle): recover ID/parent/linked video, land `.md` + `.png`; or forward explicit deleted/unreachable outcome so coordinator makes gloss-only final |
| 4 | Duplicate Shanks re-send, status `1876302952450883586`, 2025-01-06 +2 min, byte-identical (518 carried extra; 537 leg 7) | OPEN / undispositioned; no HINTS row, no source file; counting it, known distinct author posts = 30 vs 29 rows; the leg most at risk of silent drop | Coordinator (no browser needed; id + byte-identity already recorded) | Either add HINTS row + source file, or record exclusion explicitly in HINTS.md (duplicate re-send, in 30-post census, deliberately rowless). Either closes it; silence does not |

Adjacent legs carried by 537, not Batch-52 provenance items but
sharing the same parent session, restated so they are not
dropped between ledgers: X replies/profile since status
`2131453014422716899` REPLIES-NOT-RUN (28 targets P0 9 / P1 8 /
P2 11, read-only, no contact; shares session surface with leg 3,
closes on different evidence); video metadata UNRUN after
repeated HTTP 429 (6th seat blocked at batch 54; a 429 proves
neither existence nor deletion); Reddit-native OPEN, index blind,
weak negative LR ~1, re-census only on trigger, never calendar.
SURFACE-NULL remains forbidden while any of these is unrun.

## 3. Also carried from Batch 52 (519) — not closable here

Discrepancies D2-D8/D10: none corrected, all carried named.
D10 alone is coordinator-bookkeeping-closable; D5 and D8-quoting
are contained by existing quoting conventions (dropping labels
without rules is barred); D2/D3/D4/D6 and D8 evidence tier await
source/CI-log recovery; D7 awaits an authorised counts-only CI
hash-set union and blocks any unique total meanwhile (gross
660,133 is a workload sum under shifting definitions, not one
quantity). Seat-259 weights fold and token-fork booking
convention stand separate, each with an explicit ruling owed
before either is needed. This seat resolves none of these and
moves no weight.

## 4. Parent / coordinator legs owed, in order

1. **Coordinator ruling + runs:** control B route (public scratch
   branch with shortest lifetime vs private mirror), then
   controls A1, A2, B1, B2, C as five isolated scratch runs,
   each recorded (run ID, failing step) and deleted; gates stay
   OPEN until all observed red with paired green baseline.
2. **Parent live-browser session (one session, read-only, no
   contact):** X profile top-level + replies (P0 first) and
   row-12 replies-check; mirror PNG download (leg 1); promise
   screenshot capture (leg 2); video-metadata non-429 retry;
   Reddit route that can actually see reddit.com. Forward
   outcomes incl. explicit deleted/unreachable results — a
   recorded negative outcome closes legs; continued absence of
   a session closes nothing.
3. **Coordinator disposition (no browser):** duplicate Shanks
   `1876302952450883586` row-or-exclusion; optional D10 phrase.
4. **Owner rulings when needed, not before:** seat-259 fold,
   token-fork convention, D7 hash-union authorisation, gated
   items in 537 §2 (alliance chat, author ask, solver/MITM) —
   none licensed or escalated by this audit.

## 5. Verdict

**CONTROLS-OPEN-CARRIED, unchanged since Batch 52.** Controls
A/B/C unrun (5 scratch runs owed); provenance 26/29 fully
landed with mirror PNG, promise screenshot, row 12 and duplicate
Shanks all open-carried and named; D2-D8/D10 carried; no item
silently dropped, none closable from counts alone, none a null,
none a lead. Candidates checked: **0**. Hits: **0**. NOT SOLVED.
