# Seat 499 — Reproducibility v5 (batches 41–49)

Candidates checked: 0. Hits: 0. NOT SOLVED. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, no movement. Sources: `experiments/batch-41..45/README.md`,
`agents/ROSTER5.md`, git log at HEAD `4b7268b`, one read-only
`gh run list` confirmation (2026-12-12). No local build/test/grind,
no author contact.

## 1. Batches 41–45 tabulation

Each batch: 10/10 seats ran, candidates 0, hits 0. Each landed as a
content commit + a verdict commit; the README cites the content
commit's CI run. `gh` confirms both runs GREEN (success) and no RED
run in the batch 41–45 window.

| Batch | Seats (cum.) | Verdict | Content commit | CI cited in README | Verdict commit | CI for verdict commit (gh, uncited in README) |
|---|---|---|---|---|---|---|
| 41 Breakdown intake repeat | 401–410 (410) | INTAKE-NOT-LANDED | `751bbb7` | 48934857451 GREEN | `a71a9a7` | 48934893249 GREEN |
| 42 S1 fixtures + nonce closure | 411–420 (420) | S1-CLOSED (real relations 8,196, hits 0) | `fc52cd3` | 48935028346 GREEN first push | `0720908` | 48935078854 GREEN |
| 43 Public-surface + prize watch | 421–430 (430) | SURFACE-INCONCLUSIVE (SURFACE-NULL forbidden) | `123499e` | 48935256475 GREEN | `9cc7124` | 48935290844 GREEN |
| 44 Maintenance + provenance r2 | 431–440 (440) | MAINTENANCE-CARRIED | `31bbdc1` | 48935520090 GREEN | `a878fe4` | 48935579430 GREEN |
| 45 Deferred tiers + hash/tail pricing | 441–450 (450) | PRICEABLE-WITH-UNSET-CELLS (authorises no run) | `e159abd` | 48935921385 GREEN | `4b7268b` (HEAD) | 48935975502 GREEN |

Prize state carried through 41/43: UNMOVED 2026-12-12 05:10 UTC,
two explorers identical, 2,020,760 sats / 2 UTXOs / 4 txs / mempool 0.
HINTS unchanged at 29 rows (batch 41). Breakdown promise window not
yet open at batch-41 check; still INTAKE-NOT-LANDED at batch-45 close.

## 2. Batches 46–49 — GATE-CLOSED-SKIP, seats uncounted

Per ROSTER5 headers + batch-45 README §Triggers; no
`experiments/batch-46..49/` directories exist, no seat files, seats
not counted in the 450 cumulative. Each may run late if its gate opens.

| Batch | Gate | Seats (uncounted) | Skip reason on record |
|---|---|---|---|
| 46 Solver-build commission | B1 decision | 451–460 | No owner build approval on record |
| 47 MITM Run A+R1 execution | B2 decision | 461–470 | No solver/benchmark/session approval |
| 48 Mirror residual + skip-N | Trigger | 471–480 | No sourced mirror/skip parameter (seat 449 audit; seats 406/408 concur) |
| 49 Author-ask execution | A decision | 481–490 | No owner approval lines A1–A5 on record |

Gate states at skip: Gate A UNAPPROVED, Gate B NO-GO, solver UNBUILT,
Run A NOT STARTED.

## 3. Counts traceability

- **Gross oracle-lane workload: 660,133, unchanged batches 30–45**
  (zero oracle candidates in each). Two independent partitions both
  reconcile exactly: by round 275,629 + 207,557 + 176,947 + 0 =
  660,133; by split 337,826 known-split real + 90,930 known-split
  control + 231,377 unsplit = 660,133 (seat 438, CI-verified in
  48935520090 as `gross_seats_1_430=660133`; batches 44–45 added 0).
- **No unique total exists** — cross-seat overlap unquantified (D7,
  frozen; only a CI hash-set union could retire it). Never quote
  660,133 as unique candidates.
- **Seat census: 450 exact.** 450 `agent-*.md` files, seats 1–450,
  10 per batch × 45 batches (seat 438 censused 1–430 exact; batches
  44/45 READMEs state 440/450; file count re-confirmed at HEAD).
  Skipped seats 451–490 have no files and are uncounted. Root README
  agrees: 450 agents, batches 01–45 (D9 stale line fixed in batch 44).
- **Relation lane is separate, never summed into candidates:**
  8,196 real nonce-box cells tested once (batch 42, CI-pinned lines
  `real_relations_tested 8196`, hits 0, `CONTROLS_416_PASS=1`).
- **D-list state (seat 438, carried by batch-45 README):**
  D1 batch-29 headline **corrected** (38,930 seat sum; 808 point
  checks separate lane; synthetic 31,164); D9 root README **fixed**.
  **Carried open: D2** (seat 074 checked 486 > generated 460),
  **D3** (batch-26 ≤4 offer/check gap), **D4** (batch-16 split
  approximate), **D5** (lane definitions shift across rounds),
  **D6** (truncation refrain lane-false), **D7** (unique total
  blocker), **D8** (relation control evidence tiers differ),
  **D10** (cumulative phrase missing in batch 08/09/10 READMEs,
  cosmetic).
- **Permanent CI gates** (`.github/workflows/verify.yml` at HEAD,
  all green in 48935921385/48935975502): oracle + data tests;
  relation behavioural gate `tools/ci/check_376_oracle.py`; relation
  static gate (frozen 12-file allowlist + 202/376 exemptions);
  census gate (floors assets 6 / sources 55 / experiments 474,
  anchored hit-marker scan); artefact inventory gate
  `tools/ci/check_378_inventory.py`; MITM synthetic proof
  `tools/ci/check_317_mitm.py` (exit table 0/2/3/4/5 per seat 435).
  Temporary steps (seat-438 counts, seat-448 tiers) were removed in
  their verdict commits, as both READMEs state.
- **Negative controls outstanding:** seat-434 controls A/B/C (scratch
  break-it proofs for census + relation gates) have **not run**;
  batch-44 README keeps the gate items OPEN until observed, and
  batch-45 readiness repeats this. Green CI therefore proves the
  gates pass on good input, not yet that they fail on bad input.

## 4. Untraceable / qualified figures, flagged by name

1. **Unique candidate total** — does not exist (D7). Any single
   "candidates checked" number beyond gross 660,133 is untraceable.
2. **337,826 "real" split** — inherits D2 (seat-074 over-check inside
   Round-1 real) and D4 (batch-16 approximate split); not pure real.
3. **Relation control workload 311,444** — gross designed-plus-asserted
   only (D8): seats 414/415 control counts (8; 49,164) are design
   counts not evidenced at those exact values in batch-42 CI; only
   seat 416's 237,684 and the 8,196 real box are CI-pinned. Never
   quote as unique relations.
4. **Batch-45 UNSET cells** — gross F_clean for R1/R3/R4/R5/R6,
   removal-class splits, controls for R1/R1b/R2/R4/R5/R6, gate-passers
   per placement, R6 F_unique/truncated: named UNSET, none zero-filled.
   Truncated=0 holds lane-qualified only (batch-37 census,
   CI 48933814407). R4 qualifiers 143 is a floor, never an expect value.
5. **Verdict-commit CI runs** (48934893249, 48935078854, 48935290844,
   48935579430, 48935975502) — GREEN per `gh` at this seat, but cited
   in no README; traceable only via git log + `gh`, listed in §1 to
   close that gap.
6. **Provenance items still open, not citable as sourced:** mirror PNG
   (431), promise screenshot (432, verbatim copy landed as
   coordinator-record only), HINTS row12 source (433). Parent
   live-browser legs owed; counts 28/29 .md, 26/29 .png, 26/29 fully
   landed.
7. **Surface nulls are inconclusive, not null:** batch-43
   SURFACE-INCONCLUSIVE with unrun legs named (X replies, video
   metadata HTTP 429); no SURFACE-NULL claim is traceable.

Everything else in batches 41–45 — seats, candidates 0, hits 0,
verdicts, cited CI ids, gross 660,133 arithmetic, census 450,
skipped-batch list — traces to a README line, a commit, or the
`gh` confirmation above with no discrepancy found.

## Candidates checked (this seat)

0. README/roster/git/`gh` read-only audit only.

## Hits

0 (programme: 450 agents ran, batches 46–49 skipped uncounted,
660,133 gross oracle-lane checks incl. controls and unsplit,
hits 0, NOT SOLVED).

## Verdict

**REPRODUCIBLE-WITH-NAMED-GAPS** — batches 41–45 fully traceable
(10/10 each, 0/0, five verdicts, ten CI runs all GREEN, no RED),
batches 46–49 GATE-CLOSED-SKIP with seats 451–490 uncounted, gross
660,133 and census 450 reconcile exactly; the untraceable items are
the unique total (D7), D2–D6/D8/D10 qualifications, batch-45 UNSET
cells, uncited verdict-commit CI ids (now listed), and the
still-unrun negative controls A/B/C keeping the batch-44 gates OPEN.
