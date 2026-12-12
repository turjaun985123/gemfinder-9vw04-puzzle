# Seat 399 — Reproducibility v4 (batches 31–39)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
**Verdict: REPRODUCIBLE-WITH-GAPS (v4) — same class as seats 199/299.
Batches 31–39 are the cleanest-recorded span yet (every batch: 10/10
seats, explicit zero-candidate line, GREEN run id in README and in the
verdict-commit subject), but reproduction still means historical
checkouts plus trusting transcribed run ids: no CI ledger, no archived
logs, verdict-commit runs unrecorded, and the permanent census gate
still cannot fail.**

Method: static reading only — batch READMEs 31–39, seats 299/374/375/379,
`git log`, `.github/workflows/verify.yml`, `tools/ci/` and agent-file
censuses, top-level `README.md`, `agents/ROSTER4.md`. No script, test,
build or simulation executed locally. Counts only; no candidate
material reproduced. No shared file edited, no commit from this seat.

## 1. CI ids / verdicts, batches 31–39

Commits from `git log` (batch → fix → verdict); run ids and verdicts
from the batch READMEs. Every GREEN id below also appears verbatim in
its verdict-commit subject — README ↔ history agree 9/9.

| Batch | Seats (cum.) | Batch / fix / verdict commit | CI run(s) in README | Verdict | Oracle cand. / hits |
|---|---|---|---|---|---|
| 31 | 301–310 (310) | `01a119d` / — / `b31f0f4` | 48931955339 GREEN first push | INTAKE-NOT-LANDED (LR=1) | 0 / 0 |
| 32 | 311–320 (320) | `c5d1a4b` / `d157fab` / `d4878a6` | 48932249666 RED → 48932294101 GREEN | MITM-NOT-READY-SOLVER-UNBUILT | 0 / 0 |
| 33 | 321–330 (330) | `0c086f4` / — / `d9e5cac` | 48932589940 GREEN first push | SURFACE-INCONCLUSIVE | 0 / 0 |
| 34 | 331–340 (340) | `6ed22ae` / `1439eaa` / `5670e0c` | 48932961967 RED → 48932995383 GREEN | T1-NOT-FIRED/CLOSED | 0 / 0 |
| 35 | 341–350 (350) | `536ba54` / — / `79cf00b` | 48933283866 GREEN first push | HINT-NULL-AS-ENUMERATED | 0 / 0 |
| 36 | 351–360 (360) | `05816d3` / — / `18b3a6c` | 48933498062 GREEN first push | DIR-N-SUBDIVIDED | 0 / 0 |
| 37 | 361–370 (370) | `0a3009c` / — / `f4a4015` | 48933814407 GREEN first push | TIER-TABLE-FINALISED | 0 / 0 |
| 38 | 371–380 (380) | `4c46608` / — / `ca5a210` | 48934367398 GREEN first push | MAINT-OPEN-ITEMS | 0 / 0 |
| 39 | 381–390 (390) | `f4624a5` / — / `ba532f2` | 48934563641 GREEN | DECISION-PACK-READY | 0 / 0 |

Totals: 9 batches × 10 = 90 seats, cumulative 300 → 390 exact; 390
`agent-*.md` on disk programme-wide, 10 per batch 31–39; ROSTER4
90 checked / 10 open (batch 40). RED runs: 2 (32, 34), both recorded
with named causes and fix commits — none hidden. First-push GREEN
claimed explicitly in 6/9 (31, 33, 35, 36, 37, 38); batch 39's README
states GREEN without a first-push claim.

Structural gap, unchanged from seat 375 §3: **the verdict commit's own
CI run is recorded nowhere** (a commit cannot contain its own run id,
and no README retro-records the previous batch's). For batches 31–38
the next batch's first push is de facto proof the stripped workflow
stayed green; batch 39's verdict run `ba532f2` has no such proof until
batch 40's first push, and its id will still go unrecorded unless the
batch-40 README retro-records it.

## 2. Counts traceability, batches 31–39

Oracle-lane gross stays **660,133** (seat 374 reconciliation, batches
01–30; batches 31–39 add 0 each — every README states candidates 0
explicitly). Nothing below may be added to that gross. Checker scripts
on disk: 29 `check_3*.py` of 192 `tools/ci/*.py` total.

| Batch | Scripts wired | Counts in README (lane) | Traceability |
|---|---|---|---|
| 31 | 0 | none | Clean zero; README is 4 lines, no commit hash |
| 32 | 4 (313/314/315/317) | synthetic 13,529+16,184+5,242+54 = **35,009** | Sum exact; per-seat split given; real candidates 0 stated |
| 33 | 0 | none (prize/surface figures are observations, not checks) | Clean zero; commit hash given |
| 34 | 6 (331–335/337) | only 337 planned 18,716 / cap 20,000 | Other 5 scripts' counts live in seat files / CI log only |
| 35 | 4 (341/342/344/346) | 341 planned ~4,149; 342 cap 5,000 | 344/346 counts absent from README; "~" on 341 |
| 36 | 2 (354/358) | none | Both scripts named, zero counts in README |
| 37 | 8 (361–368) | F_unique tiers (R1 336/338/346/348, R1b novel 311, R3 479, R4 490/143 qualifiers), truncated=0 | Distinct-fragment census, not candidates; measured values in header, but 362–368 unnamed in README and their seat lines still say "Counts CI-pending" |
| 38 | 5 (371×2/374/376/378) | 371 controls 24,588 relations; pixel bounds <0.50; gross 660,133 re-asserted | Scripts described by topic, not filename; pixel leg finally CI-run with Pillow==11.3.0 pinned |
| 39 | 0 | none (design counts only: asks, classes, gates) | Clean zero; no commit hash, no first-push claim |

Pattern: batches 32/34/35/36 name every script they ran (seat 375's
good pattern); 37/38 regress to topic-level description. Count
completeness is inverse to script count — the one batch with a full
per-seat count split is 32, and it is synthetic-lane. For 34–36/38 a
future ledger cannot be built from READMEs alone; it needs the CI logs,
which are not archived (defect R2).

## 3. What improved since v3 (seat 299, at 290 filed)

- Commit hashes now in READMEs 32–36 (batch + fix); RED→fix→GREEN
  chains fully named where they occurred (32, 34).
- Seat 274's pixel leg **ran in CI** (batch 38, Pillow==11.3.0 pinned
  by coordinator) — one of v3's two never-run pixel legs closed; the
  mirror-image leg (159) remains open (R4).
- HINTS header corrected to 29 rows (batch 38, seat 372); top-level
  README updated from Round-1-only to 370 agents — then drifted again
  (R6).
- `.gitignore` added and a defective test vector fixed (batch 38,
  seats 376/378); counts reconciliation (374) and CI/bookkeeping
  audits (375/379) now exist as citable record.
- Temporary workflow steps: current `verify.yml` (18 lines, oracle/data
  tests + census) contains zero batch-specific steps — removal claims
  in READMEs 32/34/35/36/37 verified as end state (seat 375 §1,
  re-confirmed this seat).

## 4. Open record defects (priority order)

- **R1 — Census gate still decoration.** `verify.yml` census leg is
  `grep -R "HIT" experiments/ || echo "hits: 0"`: 201 doc lines match,
  0 bare `HIT`/`RELATION_HIT` lines exist, grep success exits 0, so the
  step can never fail and never prints `hits: 0`. Unfixed since seat
  199. Fix per seat 375 §5.1 (bare-line match with failing exit) or
  delete the leg.
- **R2 — No CI ledger, no archived logs.** `CI-LEDGER.md` and
  `ci-logs/` still absent (v3 checklist item, untouched). Counts for
  batches 34–36/38 exist only in GitHub logs; when they expire those
  batches become assertions. The §1 table above is the ledger row set
  for 31–39; backfill 08–30 from READMEs + git log, mark inferred
  commits, archive count lines per run.
- **R3 — Verdict-run ids unrecorded (9/9 batches).** Retro-record each
  verdict commit + its run id in the *next* batch README, starting with
  batch 39's `ba532f2` in batch 40's. One line per batch closes the
  structural gap permanently.
- **R4 — Mirror image still missing.** `sources/` = 27 `.md` / 26
  `.png`; the 2026-12-11 mirror post remains prose-only, seat 159's
  pixel diff still NOT_RUN. Also open from batch 38: breakdown-promise
  source copy, HINTS row 12 (2025-01-13) source, S1 spend fixtures
  (`data/tx_spend_fixtures.json` absent; `data/` holds only grid +
  puzzle files).
- **R5 — Stale text inside otherwise-clean READMEs.** Batch 32 seat
  lines 313/314/315/317 and batch 37 lines 362/363/365/366 still say
  "CI-pending" under their own GREEN ids; batch 37 prints its run id
  twice; batch 32 cites foreign run ids (batch-20/22 provenance,
  labelled in context but inflating naive scans); batches 31/37/38/39
  name no commit hash; batch 39 makes no first-push claim. All cosmetic,
  none affects a verdict — but each corrupts a naive automated ledger.
- **R6 — Top-level README stale again.** States "370 agents ran
  (batches 01-37), batch 38 in progress" at cumulative 390 with batch
  39 closed. Seat 372's fix lasted one batch; the status line needs a
  per-batch-close update rule, not another one-off edit.
- **R7 — Carried numeric discrepancies.** Batch-29 README headline
  still reads ~39,930+808 against a 38,930 seat sum (exact 1,000 gap,
  seat 374 D1; correction recorded only in batch-30 README). Seat-259
  weights discrepancy (operative K6.4/P5.5/N88.1 vs unapplied
  conditional fold) carried by name in batches 34/36, still unresolved.
  Exit-code 209 vs 210 (batches 32/38) still open. Unique-candidate
  total still does not exist (seat 374 D7) — 660,133 is gross workload
  under three lane definitions, never coverage.
- **R8 — Environment still floats.** Python 3.12 pinned and Pillow
  pinned for one leg, but `actions/checkout@v4`, `setup-python@v5`,
  `ubuntu-latest` are mutable/rolling and no other dependency version
  is recorded. HEAD reproduces only oracle/data tests + census;
  batches 31–39 each need their historical checkout with temporary
  steps re-added by hand.

None of R1–R8 suggests a wrong hit/miss verdict: candidates 0 and
hits 0 are stated identically in all nine READMEs, both REDs are
accounted for, and no count in §2 contradicts its script. Closure is
archival work only — ledger + log archive + one-line retro-records +
census-gate fix — no new solver seats needed.

## Candidates checked

0. Static audit only; no candidate constructed, checked or printed.

## Hits

0. NOT SOLVED (390 seats filed through batch 39; programme gross
660,133 oracle-lane checks, batches 31–39 adding 0).
