# Seat 417 — Fixture CI wiring plan (Batch 42, S1)

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
Counts only; no script run locally (CI is the judge); no commit.
Coordinator wires. This seat edits no workflow, checker, or fixture.

## Verdict first: `FIXTURES_MISSING` is STILL-OPEN, twice over

At read time, neither retirement condition holds:

1. **Fixture uncommitted.** At first read `data/` held 2 files and
   `data/tx_spend_fixtures.json` count was 0; during this seat it
   landed in the working tree (sibling seats 411-414, untracked,
   contents not inspected by this seat). Until the coordinator
   commits it, CI checkouts still see count = 0.
2. **Checker not wired.** `.github/workflows/verify.yml` at HEAD is
   18 lines / 4 steps (checkout, setup-python 3.12, oracle+data
   unittest, census) / 2 `run:` steps. `tools/ci/check_371_nonce.py`
   exists (1 file, seat 371) but no step executes it — batch 38 wired
   it as a temporary step and the batch-38 verdict commit removed
   the temp steps, per programme pattern. So current CI green says
   nothing about S1, not even "controls pass".

Therefore: **S1-STILL-OPEN** is the only honest label from this seat,
but Phase 2 below is now immediately executable by the coordinator:
commit fixture + wire step + read the CI log. No CI log yet exists
showing `NONCE_LEG_RUN=1`, so retirement-as-executed is not yet
earned, let alone retirement-as-code.
Simulated/synthetic spends never count as closure (seat 410 §4);
the checker's 24,588 synthetic control relations are controls, not
real relations. Same-k / k2=−k1 remain pre-closed by seat 268
(differing r prefixes); the unrun part is the affine box,
4 a-values × 2,049 b-values = **8,196 real relations**, cap 10,000.

## The trap the wiring must avoid

`check_371_nonce.py` exits 0 in all three states: fixtures missing
(`FIXTURES_MISSING` + `NONCE_LEG_UNRUN=1`), fixtures present + null
(`NONCE_LEG_RUN=1`, candidates 0 hits 0), and relation hit
(`RELATION_HIT`, hits 1). A bare `run: python tools/ci/check_371_nonce.py`
step (the batch-38 form) therefore turns green identically for
unrun, null, and hit. **CI colour alone can never retire
`FIXTURES_MISSING`, and must never be quoted as an S1 null.**
The wrapper below asserts the exact state lines so the log, not
the colour, carries the verdict. The census step's
`grep -R "HIT" experiments/` is likewise not evidence (it matches
prose in experiment files and cannot fail the job; census-gate fix
is seat 434's, not this seat's).

## Exact wiring for the coordinator

Insert after the "Oracle + data tests" step, before "Census".
No new dependency: checker is pure stdlib (RIPEMD160 via
`check_080_hash160` fallback), Python 3.12 already set up, no
network, no secrets, no artefact upload. One step handles both
fixture states, so fixture landing (seats 411–413) needs no
workflow edit to flip the leg from unrun to run:

```yaml
      - name: Batch42 S1 nonce fixtures (seat 417)
        run: |
          set -o pipefail
          python tools/ci/check_371_nonce.py | tee /tmp/check_371_nonce.log
          grep -Fx "control_relations_tested 24588" /tmp/check_371_nonce.log
          if [ -f data/tx_spend_fixtures.json ]; then
            ! grep -Fx "FIXTURES_MISSING" /tmp/check_371_nonce.log
            grep -Fx "NONCE_LEG_RUN=1" /tmp/check_371_nonce.log
            grep -E "^real_signatures_parsed 2 r_equal 0 real_relations_tested 8196 degenerate_a [0-9]+$" /tmp/check_371_nonce.log
            grep -Fx "candidates 0 hits 0" /tmp/check_371_nonce.log
            echo "S1_FIXTURE_STATE=RUN"
          else
            grep -Fx "FIXTURES_MISSING" /tmp/check_371_nonce.log
            grep -Fx "NONCE_LEG_UNRUN=1" /tmp/check_371_nonce.log
            grep -Fx "real_signatures_parsed 0 real_relations_tested 0" /tmp/check_371_nonce.log
            grep -Fx "candidates 0 hits 0" /tmp/check_371_nonce.log
            echo "S1_FIXTURE_STATE=STILL-OPEN"
          fi
```

Notes on the assertions:

- `r_equal 0` is asserted exactly, not `[01]`: differing r prefixes
  are already on record (seat 268), so `r_equal 1` would mean the
  fixture contradicts the archive and must fail loudly, not pass.
- `degenerate_a` is the only free count (0–4 by construction);
  every other number is pinned: controls 24,588 = 3 × 8,196,
  real signatures 2, real relations 8,196.
- **Hit = red by design.** On `RELATION_HIT` the
  `candidates 0 hits 0` grep fails and the job goes red with only
  counts in the log (checker prints no scalar, no (a, b), no
  r/s/z). That red is the sealed-hit signal, not a defect: stop,
  report hit=1 to the owner, no re-run, no box widening, no log
  archaeology (seat 371 protocol).
- Fixture-present but malformed (wrong txid/amount/r-prefix,
  bad witness, signature not verifying) already fails inside the
  checker via asserts — never silently skipped. Good; keep.

## Two phases, and what "retired" requires

**Phase 1 — fixtures absent from the committed tree.** Wire the step as above.
Expected log: controls 24,588, `FIXTURES_MISSING`,
`NONCE_LEG_UNRUN=1`, real relations 0, `S1_FIXTURE_STATE=STILL-OPEN`,
job green. That green proves only that the controls fire/miss
correctly. Synthesis (seat 420) must carry S1-STILL-OPEN with the
`FIXTURES_MISSING` leg named; quoting this run as a nonce null
would be a synthesis defect (seat 380 M10 discipline).

**Phase 2 — fixtures land (411 spec → 412 fetch outside CI,
public chain data only → 413 integrity, counts only).** Same step,
no edit, must now print `NONCE_LEG_RUN=1`, real signatures 2,
real relations 8,196, candidates 0 hits 0,
`S1_FIXTURE_STATE=RUN`. Only that log (run id recorded) converts
S1 from unrun to null-as-searched for the stated box; the box is
not widened post hoc (seat 328 kill criterion).

**Retirement proper** needs one further change, in the same push
as the fixtures or the immediately following one: make absence
fail. Either delete the wrapper's `else` branch (replace with
`echo "S1_FIXTURE_STATE=REGRESSION"; exit 1`) or change the
checker's missing-fixture return from 0 to 1. Until then the path
is merely not-taken: a later accidental fixture deletion would
silently revert CI to green-unrun, indistinguishable from Phase 1.
Distinguish in the ledger (seat 419):

- *Retired-as-executed*: a CI log shows `S1_FIXTURE_STATE=RUN`
  with the pinned counts. Achievable in Phase 2.
- *Retired-as-code*: missing-fixture state can no longer pass,
  and the step stays wired. Only this is full retirement.
  Whether the step becomes a permanent gate or is removed with
  the batch's temp steps is seat 418's call; if removed, the
  archived CI run id is the sole proof and the ledger must say so.
  Do not prove the new failure mode with an intentional red push
  to the default branch; a throwaway branch/PR without the
  fixture, or plain inspection of the one-line change, suffices.

## Counts-only artefact discipline

- Log whitelist: control counts, state lines, real
  signatures/relations counts, `r_equal`, `degenerate_a`,
  candidates/hits. Nothing else is printed by the checker, and
  the wrapper adds only `S1_FIXTURE_STATE=…`.
- No `upload-artifact`, no fixture echo, no raw-tx hex in logs.
  The fixture file itself is public chain data archived in-tree
  under seat 412 provenance (source + retrieval date, no key
  material); z is recomputed in CI, so no fetched sighash is
  trusted.
- No candidate, fragment, scalar, or (a, b) pair appears in any
  state, including hit.

## Open items handed on

1. Fixture file is in the working tree (untracked); coordinator
   commit + wiring + CI log are the sole remaining blockers to
   Phase 2. This seat inspected no fixture contents (counts only).
2. Permanent-gate vs temp-step removal: seat 418.
3. Ledger wording retired-as-executed vs retired-as-code: 419.
4. Batch verdict S1-CLOSED only on a Phase-2 log; otherwise
   S1-STILL-OPEN: seat 420.

## Counts / hits / verdict

- Verify.yml read: 18 lines, 4 steps, 2 run steps, 0 nonce steps.
- Fixture files: 1 in working tree (untracked), 0 committed.
  Checker files present: 1 (`check_371_nonce.py`).
- Control relations encoded: 24,588. Real relations run: **0**.
- Candidates checked: **0**. Hits: **0**. NOT SOLVED.
- Verdict: **`FIXTURES_MISSING` STILL-OPEN** (fixture uncommitted,
  checker unwired at HEAD, no RUN log); plan above retires it in two
  phases, retirement-as-code only when absence fails CI.
- Unverified until coordinator wires the step and a CI log shows
  the pinned state lines; no local run was made or claimed.
