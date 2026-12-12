# Seat 514 — Gate verdict: census / relation / inventory

Batch 52, seat 514. Candidates checked 0, hits 0, NOT SOLVED.
No local builds/tests/grinds run; find/grep counts only.
Sources read: `.github/workflows/verify.yml`,
`experiments/batch-44/README.md`, `experiments/batch-50/README.md`.
Sibling batch-52 files not read (counted only, see below).

## Verdict headline

**GATES-LANDED / CONTROLS-OPEN.** Census and relation gates are
landed in CI but their negative controls A/B/C are OPEN (unrun)
on the repo evidence read; the inventory gate is item-CLOSED
per seat 439 but likewise has no control evidence, so it is
not closed-with-controls either. Landing green CI is not proof
a gate can fail.

## Floors re-asserted vs current tree (HEAD 92e2697)

Census gate in `verify.yml` fails if assets < 6, sources < 55,
or experiments < 474, and fails if any `experiments/**/*.md`
matches `^(HIT|RELATION_HIT)$` or `Hits?: **<nonzero>`.

| Count | Floor | Current | Margin |
|---|---|---|---|
| assets (files) | 6 | 6 | 0 — exactly at floor |
| sources (files) | 55 | 55 | 0 — exactly at floor |
| experiments (files) | 474 | 517 | +43 |
| experiments excl. batch-52 (3 files, counted not read) | 474 | 514 | +40 |
| hit-marker files (excl. batch-52) | 0 allowed | 0 | — |

Floors hold today. Assets and sources sit exactly on their
floors: deleting or renaming away any single file in either
tree breaches the gate. That is the floor working as written,
but it also means those two counts have zero slack for any
future cleanup. For reference, batch 44's landing CI
(48935520090) reported census 6 / 55 / 484; batch 50's CI
(48936155522) was GREEN. Both are clean-tree passes only.

Static relation gate re-counted by grep (not executed):
195 `tools/ci/check_*.py` files; frozen allowlist 12 files, all
present; bare pubkey-compare pattern outside the allowlist in
0 files; `is_hit_scalar` outside `check_202_relation.py` in
0 files; `verify.check(`/`oracle.check(` outside
`check_376_oracle.py` in 0 files. Clean-tree state matches
what the gate asserts; this says nothing about whether the
gate fires when it should.

## Gate-by-gate state

Controls A/B/C are named but not defined in the two READMEs
read; batch 44 (seat 434) records "Negative controls A/B/C not
run; gate items stay OPEN per seat 434 §4", and batch 50
(seat 492) repeats "gates landed negative controls OPEN".
No later evidence in the sources read shows any control run.
Definitions used for closure below, fixed here so the verdict
is checkable:

- **A (sensitivity):** one planted violation, alone, in a
  throwaway commit/branch; the named CI step must go RED and
  name the planted file/violation; plant then reverted.
- **B (baseline):** the same base tree without the plant; the
  named step GREEN. (Existing green runs satisfy B only when
  paired with an A run on the same base.)
- **C (specificity):** one benign near-miss that resembles a
  violation but is permitted; the named step must stay GREEN,
  proving the gate is not merely always-red or over-broad.

| Gate (verify.yml step) | Landed | Control A | Control B | Control C | State |
|---|---|---|---|---|---|
| Census (floors + hit-marker scan) | yes, batch 44 | OPEN unrun | clean passes exist, unpaired | OPEN unrun | **OPEN** |
| Relation behavioural (`check_376_oracle.py`) | yes, batch 44 | OPEN unrun | clean passes exist, unpaired | OPEN unrun | **OPEN** |
| Relation static (12-file allowlist; 202/376 exemptions) | yes, batch 44 | OPEN unrun | clean passes exist, unpaired | OPEN unrun | **OPEN** |
| Artefact inventory (`check_378_inventory.py`) | yes, batch 44 | OPEN unrun | PASS in CI 48935520090, unpaired | OPEN unrun | **Item-CLOSED (439); controls OPEN** |
| Oracle + data unit tests | pre-existing | not assessed | green in cited CIs | not assessed | out of scope here |
| MITM synthetic proof (`check_317_mitm.py`) | yes | not assessed | green in cited CIs | not assessed | item-CLOSED per seat 435 (exit table); controls out of scope |

Note the inventory distinction: seat 439 closed the inventory
*item* (violations 0, gate wired, PASS observed). That is not
closed-with-controls — no planted-violation run is recorded
in the sources read, so its A/C remain OPEN exactly like the
others. The same logic is why census/relation stay OPEN
despite green landing CIs in batches 44 and 50: a gate that
has only ever been seen green is indistinguishable from a
gate that cannot go red.

## Exact closure criteria

A gate closes-with-controls only when A, B, and C are each
observed in CI with run IDs and step names recorded in the
repo, A and C as separate throwaway commits reverted after
observation, B on the identical base tree. Plants, per gate:

- **Census:** A1 — remove/rename one asset (or source) file so
  the count drops below floor → step RED with "census floor
  breached". A2 — add a scratch `experiments/*.md` containing
  a nonzero hit marker (a hits-count line declaring one) → step RED
  naming that file. C — scratch file with `Hits: 0` only →
  step GREEN. Both A1 and A2 required; they are different
  code paths in the same step.
- **Relation static:** three separate A plants, one per rule —
  (i) bare `pubkey_compressed(...) == TARGET`-form compare in
  a non-allowlist `check_*.py`; (ii) `is_hit_scalar` reference
  in a file other than `check_202_relation.py`; (iii)
  `verify.check(` in a file other than `check_376_oracle.py`
  — each alone → step RED naming the file. C — the same three
  patterns placed respectively in an allowlisted file, in
  `check_202_relation.py`, and in `check_376_oracle.py` →
  step GREEN, proving the exemptions are scoped, not holes.
- **Relation behavioural:** A — mutate one synthetic classify
  pin/expectation in a throwaway commit so the behavioural
  check must disagree → step RED. C — an additional correct
  synthetic pin → step GREEN.
- **Inventory:** A — plant one unclassified/violating artefact
  of the class seat 378 flagged → step RED naming it. C — a
  correctly classified artefact (cf. the public-chain-data
  fixtures classified in seat 439) → step GREEN.

Until those runs exist and are recorded, the honest state
remains: census OPEN, relation (both halves) OPEN, inventory
item-closed with controls OPEN. No gate is closed-with-controls
on current evidence. Closing them is CI work for a coordinator
with push rights; this seat ran nothing and planted nothing.

Candidates 0, hits 0.
