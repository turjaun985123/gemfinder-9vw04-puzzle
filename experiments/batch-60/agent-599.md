# Seat 599 — Reproducibility v6 (batches 51–59)

Candidates checked: 0. Hits: 0. NOT SOLVED. Weights K 6.4 / P 5.5 /
N 88.1 verbatim, no movement. Sources: `experiments/batch-51/README.md`,
`batch-52/README.md`, `batch-53/README.md`, `batch-54/README.md`,
`batch-59/README.md`, `agents/ROSTER6.md`, root `README.md`, git log at
HEAD `ae6186f`, one read-only `gh run list` confirmation (2026-12-12).
No local build/test/grind, no author contact, counts/hits only.

Correction to the seat brief, on the record: the brief's parenthetical
implied only batches 53, 54, 59 READMEs exist. On disk at HEAD all five
ran-batch READMEs exist (51, 52, 53, 54, 59); only 55–58 are absent.
This audit covers all five.

## 1. Batches 51–54 and 59 tabulation

Each batch: 10/10 seats ran, candidates checked 0, hits 0, weights
verbatim. Each landed as a content commit + a verdict commit; the
README cites the content commit's CI run. `gh` confirms all ten runs
GREEN (`success`, completed) and no RED run in the batch 51–59 window.

| Batch | Seats (cum.) | Verdict | Content commit | CI cited in README | Verdict commit | CI for verdict commit (gh, uncited in README) |
|---|---|---|---|---|---|---|
| 51 Breakdown/author intake + prize watch | 501–510 (470) | INTAKE-NOT-LANDED | `d30d6d8` | 48936338223 GREEN | `92e2697` | 48936383780 GREEN |
| 52 Gate negative controls + provenance | 511–520 (480) | CONTROLS-OPEN-CARRIED | `a445050` | 48936555994 GREEN | `02a3747` | 48936613127 GREEN |
| 53 UNSET cells + deferred-tier pricing | 521–530 (490) | PRICEABLE-WITH-UNSET-CELLS (no run authorised) | `f55539a` | 48936831325 GREEN | `6cb1793` | 48936868403 GREEN |
| 54 Public-surface delta repeat | 531–540 (500) | SURFACE-INCONCLUSIVE (SURFACE-NULL forbidden) | `32fb7eb` | 48937017476 GREEN | `a1192f8` | 48937045228 GREEN |
| 59 Decision-pack + gate-state audit | 581–590 (510) | DECISION-PACK-READY / ALL GATES CLOSED (by absence of owner lines, authorises nothing) | `b5022a9` | 48937156791 GREEN | `ae6186f` (HEAD) | 48937196741 GREEN |

Prize state as last measured (batch 51, 2026-12-12T05:27Z): UNMOVED,
2,020,760 sats, 2 UTXOs, 4 confirmed txs, mempool 0, both explorers
identical. No batch 52–59 README re-measures the prize; batch 59
carries it as trigger-only watch (seat 586), so "unmoved" is a
batch-51 measurement, not a batch-59 one. HINTS stays 29 rows;
provenance at batch 52: sources 28 .md / 26 .png, fully landed
26/29, partial 2/29, neither 1/29, carried unchanged at batch 59.

## 2. Batches 55–58 — GATE-CLOSED-SKIP, seats uncounted

Per ROSTER6 headings, batch-54 README, and batch-59 gate table; no
`experiments/batch-55..58/` directories exist, no seat files, seats
541–580 not counted in the 510 cumulative. Each may run late if its
gate opens; none is eligible now.

| Batch | Gate | Seats (uncounted) | Skip reason on record |
|---|---|---|---|
| 55 H2 hash-lane execution | Decision | 541–550 | No owner H2 line |
| 56 Tail extension p=10 or p=11 | Decision | 551–560 | No owner p line, no A+R1 verdict; p>=12 dead |
| 57 Run C deferred-tier session | Decision | 561–570 | No owner scope line, no A+R1 verdict |
| 58 Dead-lane reopening | Trigger | 571–580 | Seat-539 audit: NO TRIGGER FIRED |

Earlier skipped block, for the cumulative identity: batches 46–49
(seats 451–490) likewise GATE-CLOSED-SKIP, still uncounted and
late-run eligible (batch 59: 46 = Gate B1, 47 = Gate B2, 48 =
mirror/skip-N trigger, 49 = Gate A). Total skipped: 8 batches,
80 seats. Every flip path in Rounds 5–6 sits in a skipped batch
(seat 585); that is the cost of the closed gates, not a counting
error.

## 3. Counts traceability

- **Seat census: 510 exact at HEAD.** 510 `agent-*.md` files =
  51 ran batches (01–45, 50–54, 59) × 10, re-counted on disk at
  `ae6186f`. Cumulative chain in the READMEs: 460 (batch 50) → 470
  → 480 → 490 → 500 → 510, each step +10 with skipped seats never
  counted. Identity: highest seat reached 590 − 80 skipped below it
  = 510. Root README status line agrees verbatim (510 agents,
  batches 01–45, 50–54, 59; 46–49 + 55–58 GATE-CLOSED-SKIP).
  Seat 585 verified cumulative 500 three ways pre-batch-59; batch 59
  adds its 10 files on top with no other change.
- **Gross oracle-lane workload: 660,133, unchanged batches 51–59**
  (candidates checked 0 in every ran batch, so no increment is
  possible; figure carried from seat 499 / batch-50 README). No
  unique total exists (D7, frozen) — never quote 660,133 as unique
  candidates.
- **CI census gate is a floor, not an exact count:** floors assets
  6 / sources 55 / experiments 474 (seat 514 re-asserted 6/6,
  55/55, 517/474 at batch 52; on disk at HEAD assets 6, sources 55,
  experiments 565 files pre-batch-60). Green CI proves the floors
  hold and no hit marker is declared; exact census rests on the
  file count above, not on CI.
- **Temporary CI step, batch 53:** `tools/ci/check_529_tiers.py`
  was wired only in content commit `f55539a` (asserting the 448
  published tier figures, GREEN in 48936831325) and unwired in
  verdict commit `6cb1793`, as the README states. The script file
  remains in the repo but is not executed by `verify.yml` at HEAD,
  so batches 54/59 CI does not re-assert the tier identities.
- **D-list state (seat 519, batch 52):** D2–D8 and D10 carried
  named, none corrected in batches 51–59; D10 is
  coordinator-bookkeeping-closable, D7 needs an authorised CI
  hash-set union. No batch 53–59 README claims a D-item closure.

## 4. Untraceable / qualified figures, flagged by name

1. **Unique candidate total** — does not exist (D7). Any single
   "candidates checked" number beyond gross 660,133 is untraceable,
   and the gross inherits D2/D4 inside its split totals.
2. **Batch-53 UNSET cells, carried unchanged at batch 59:** R6 all
   cells (excluded, no price), R0/R1b subset + R3/R4 subset +
   per-family gate cells, R1b novel-controls and the 311-vs-484
   definition reconciliation (quote R1b split only with its
   definition label), R3 composition evidence (blocks Run C scope
   declaration; coordinator declaration recorded, transcription or
   counts-only re-run still owed), D7 unique total, seat-211
   uncapped, H2 cells (unrun, decision-gated). None zero-filled.
   "Truncated=0" is quotable only excluding seat 366 (capped,
   truncated=8790).
3. **Negative controls A/B/C still unrun** (batches 52 and 59:
   CONTROLS-OPEN-CARRIED, 5 scratch runs owed, B-route ruling
   owed). Green CI in §1 proves the gates pass on good input, not
   yet that they fail on bad input.
4. **Verdict-commit CI runs** (48936383780, 48936613127,
   48936868403, 48937045228, 48937196741) — GREEN per `gh` at this
   seat, cited in no README; traceable only via git log + `gh`,
   listed in §1 to close that gap.
5. **Absence legs are inconclusive, not null:** breakdown
   INTAKE-NOT-LANDED on the public index (recent X posts unindexed,
   lag >=~1.5 days), SURFACE-INCONCLUSIVE with X replies, video
   metadata (HTTP 429), and Reddit-native legs unrun; mirror PNG,
   promise screenshot, HINTS row12 source, and duplicate Shanks
   re-send still open parent legs. No SURFACE-NULL or
   "author posted nothing" claim is traceable.
6. **Prize "unmoved"** is measured at batch 51 only (§1); batches
   52–59 carry it without re-measurement.

Everything else in batches 51–59 — seats, candidates 0, hits 0,
verdicts, cited CI ids, cumulative chain to 510, skipped-batch
list — traces to a README line, a commit, or the `gh` confirmation
above with no discrepancy found.

## Candidates checked (this seat)

0. README/roster/git/`gh` read-only audit only.

## Hits

0 (programme: 510 agents ran, batches 46–49 + 55–58 skipped
uncounted, 660,133 gross oracle-lane checks incl. controls and
unsplit, hits 0, NOT SOLVED).

## Verdict

**REPRODUCIBLE-WITH-NAMED-GAPS** — batches 51–54 and 59 fully
traceable (10/10 each, 0/0, five verdicts, ten CI runs all GREEN,
no RED), batches 55–58 GATE-CLOSED-SKIP with seats 541–580
uncounted (80 skipped programme-wide), census 510 and gross
660,133 reconcile exactly; the untraceable items are the unique
total (D7), D2–D6/D8/D10 qualifications, batch-53 UNSET cells,
uncited verdict-commit CI ids (now listed), the unwired
check_529 tier asserts, batch-51-only prize measurement, and the
still-unrun negative controls A/B/C keeping CONTROLS-OPEN-CARRIED.
