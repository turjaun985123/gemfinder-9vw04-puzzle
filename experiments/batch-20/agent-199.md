# Agent 199 — Reproducibility audit (Round 1 + Round 2)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
**Verdict: reproducible-with-gaps.**

Method: static reading/grep and git-history inspection only. No script,
test, build, grind, or simulation was executed locally (CI-only law).
No candidate material is reproduced here.

## 1. Can an independent party reproduce the results from the repo alone?

Short answer: the *candidate-checking* results, yes — with effort and
with the gaps in §5. The *analytical* results, only as arguments and
citations, not as re-runnable computations. The *historical CI verdicts*,
only by trusting transcribed run IDs/counts or by re-running historical
commits; they are not reproduced by pushing current HEAD.

### 1.1 Roster vs agent files — exact

- `agents/ROSTER.md`: 100 checked, 0 unchecked.
- `agents/ROSTER2.md`: 90 checked (101–190), 10 unchecked (191–200,
  batch 20 pending — this seat included).
- Agent files on disk: exactly 190 (`experiments/batch-01..19/agent-*.md`),
  numbering 001–190 with no gaps or duplicates (verified by sorted
  sequence check). Batch READMEs 01–19 each state "10/10 ran" with the
  correct cumulative tally (10/100 … 190/200).
- So the headline tallies are internally consistent. Caveat: a checked
  box + a file proves a seat *filed a report*, not that the work inside
  is correct; that is what scripts/CI are for.

### 1.2 Scripts present for CI claims — mostly exact

- `tools/ci/` holds 88 Python files: 87 seat scripts
  (`check_NNN_*.py` / `sim_076_*.py`) + `harness.py`.
- Every seat a batch README describes as a CI/script seat has its script
  present, including all of batches 11–18's script seats and batch 19's
  181, 182, 183, 184, 188, 190. The 103 seats without scripts are the
  analysis/synthesis seats (001–070 except as pre-registered lists,
  081–091, 094–100, 130, 137, 138, 140, 150, 154, 160, 168, 170, 177,
  180, 185, 186, 187, 189) — consistent with their READMEs, which claim
  0 candidates for those batches/seats. No agent file claims
  "Candidates checked: N>0" in its header without a script behind it
  (grep), though header formats vary (12 files lack that exact phrase).
- Determinism: grep finds no unseeded `random.*` calls in `tools/ci/`;
  shuffles use fixed seeds (e.g. 20261211, 77077). Scripts are pure
  stdlib except Pillow in seats 159/169/176/188. Python is pinned to
  3.12 in the workflow; `actions/checkout@v4`, `actions/setup-python@v5`,
  `ubuntu-latest`, and `pip install pillow` (unpinned) float — a
  bit-for-bit environment reproduction is therefore approximate, though
  nothing in the scripts is plausibly version-sensitive except Pillow
  pixel decoding.
- Seat 174 deviation: the worker ran pure arithmetic locally
  (disclosed in batch-18 README; no EC/candidates). The local file it
  names (`agent-174-arith.py`) is **not in the repo**; what is archived
  is `tools/ci/check_174_shanks.py`, an 84-line arithmetic script with
  the same stated model, which CI ran. So the tables are reproducible
  from the CI script, but the exact local artefact that first produced
  them was not preserved, and this audit did not line-verify that the
  two scripts are arithmetically identical.

### 1.3 Workflow history limitation — the central structural gap

Current `.github/workflows/verify.yml` (32 lines) runs only: oracle/data
tests, batch-19 seats 181–184, 188, 190, and a census step. Every prior
batch's steps were removed after its green run (batch-08 and batch-10
READMEs say so explicitly; the pattern holds throughout — verified by
reading `verify.yml` at each batch commit in git history: each contains
exactly that batch's seat steps).

Consequences for an independent reproducer:

1. Pushing/cloning HEAD re-runs **only batch 19**. All earlier verdicts
   rest on (a) run IDs + counts transcribed into batch READMEs, and
   (b) the ability to check out the historical batch commit, whose
   workflow still contains that batch's steps, and re-run it.
2. Route (b) is real — scripts and workflows are all in git history —
   but it is 19 separate checkouts, and the README-to-commit mapping is
   incomplete (see §3). CI logs themselves are not archived in the repo
   (no log files, no hashes, no artefacts); if GitHub expires or
   restricts the logs, the transcribed counts become unverifiable
   assertions, recoverable only by re-running.
3. The census step is weak evidence: `grep -R "HIT" experiments/ ||
   echo "hits: 0"` matches the word HIT anywhere (it matches today in
   prose), so it neither proves nor disproves hits. It should not be
   cited as a check.

### 1.4 Data completeness

- Present and pinned by tests: `data/grid.txt` (21×50; shape, letter
  cycle, digit census, lag-1..3 bans asserted in `tests/test_grid.py`),
  `data/puzzle.json` (target pubkey/address/prize; consistency asserted
  in `tests/test_verify.py`), 6 files in `assets/`, 27 `.md` + 26 `.png`
  in `sources/`.
- **Missing: the 2026-12-11 mirror image** (seat 159, batch-16 README).
  `sources/gemfinderofx-2026-12-11.md` is the sole unpaired record; no
  `assets/mirror.*`. The single most important Round-2 hint exists only
  as prose transcription. Seat 159's script correctly prints `NOT_RUN`
  and exits 0, so batch 16's green CI must not be read as "pixel-diffed,
  identical" — the README states this, to its credit.
- Smaller archival inconsistencies: top-level `README.md` still
  describes only Round 1 ("100/100 … 275,629") and says `sources/`
  holds "all 26 author posts", while `HINTS.md` now has 28 dated rows
  and `sources/` has 27 reading copies. Batch-02 README already noted
  one hint row (2025-01-13 "He's close") without a source file. None of
  this affects candidate counts, but a fresh reader is misled about
  programme state and corpus size.
- Web-derived seats (e.g. 185 community mining) cite dated URLs and
  fetch dates but archive no snapshots; those claims decay with the
  live web and cannot be reproduced from the repo alone.

### 1.5 Oracle correctness argument

`tools/verify.py` (63 lines, pure stdlib) is small enough to audit by
eye, and the argument is sound as far as it goes:

- secp256k1 constants `P`, `N`, `G` are the standard ones; affine
  double-and-add `_add` is textbook; `pubkey_compressed` rejects
  out-of-range scalars and emits parity prefix + 32-byte x.
- Known-answer tests in CI: privkey 1 → generator pubkey; the well-known
  compressed WIF for privkey 1 round-trips and is not a hit; Base58
  rejects `0` (the token). `harness.self_test()` ties the fast Jacobian
  path to the oracle on 7 scalars (incl. `N-1`, `N-2`), general/mixed/
  incremental addition, and the negated generator — before any candidate
  is trusted, in every harness run. Seat 181 additionally carries a
  positive control (fixed in `1c953d5`).
- A hit is defined as compressed-pubkey equality with `TARGET_PUB`.
  That is sufficient *given the target pair is correct*.

Gaps in the argument:

1. **Target provenance is external.** Nothing in the repo derives
   `TARGET_PUB` from the prize address or from chain data; the pubkey
   (exposed by pre-puzzle spends) and address are asserted in
   `PUZZLE.md`/`data/puzzle.json` and corroborated by external records
   (seat 185: privatekeys.pw and agntn agree on pubkey, balance,
   UTXOs). `tests/test_verify.py` only asserts `puzzle.json` equals the
   constants in `verify.py` — circular. There is no in-repo
   HASH160+bech32 derivation proving `TARGET_PUB` controls
   `TARGET_ADDR` (seat 080's script checks HASH160(pubkey)==witness as
   a sanity line, which is the closest thing, but it is not in
   `tests/`). Top-level README law 2 says a solve requires pubkey AND
   address equality "verified in CI"; `verify.check()` in fact returns
   the constant `TARGET_ADDR` without deriving anything. The pubkey
   check alone is mathematically decisive if the pair is right, but the
   repo does not prove the pair.
2. No parity/negation known-answer vector in `tests/` (e.g. `N-1` →
   `02…` generator x) — the harness self-test covers it, the oracle
   test file does not.
3. Minor: `check()` treats any 64-char hex string as a privkey and
   everything else as WIF; `wif_to_priv` accepts both compressed and
   uncompressed WIF (same scalar — harmless here). Neither can produce
   a false hit; at worst a false negative for a malformed candidate,
   which the harness's shape-gating already accepts by design.

## 2. Harness parity hole — exact fix (specified, not applied)

Finding (seat 179 §5, confirmed still open by seat 190 and by this
audit's reading): `harness.is_hit_scalar(k)` returns
`x_matches(jac_mul_g(k)) and verify.pubkey_compressed(k) == TARGET_PUB`.
A candidate equal to `n-d` (negated key — a complete solve after one
negation) fires the x-match, fails parity, and is silently counted as
checked/hits 0. Same hole in `Harness.scan_range`'s inline check.
Probability was negligible in hash lanes; mirror/relation lanes are
exactly where a negated relation is the designed outcome, so
"mirror lane searched, hits 0" (batch 16) has a reporting hole at the
relation it hunted. Note the hole is wider than the harness: pre-harness
scripts that compare full pubkeys directly (071–075, 077, 079, 092,
093, and batch-19's 181) have the same silent-negation behaviour;
seat 078 already counts `x_only` separately and seat 179 reports
`RELATION_HIT`. Fixing the harness fixes future seats, not past nulls
(whose negated-key probability remains negligible outside relation
lanes, per seat 190).

Exact fix for `tools/ci/harness.py` (coordinator/shared-file change;
not applied by this seat):

1. Counters: add `"relation_hits"` to `_COUNTERS` so `report()` prints
   it per family and in the total.
2. Classification helper (parameterised so the self-test can exercise
   it against a synthetic target, since the real `n-d` is unknown):

   ```python
   def classify_point(pt, k, target_x=TARGET_X, target_pub=TARGET_PUB):
       """'hit' | 'relation' | None for point pt = k*G.
       'relation' = x matches, parity does not: k is the negated key."""
       x, _y, z = pt
       if x != target_x * (z * z % P) % P:
           return None
       return "hit" if verify.pubkey_compressed(k) == target_pub \
           else "relation"

   def classify_scalar(k):
       return classify_point(jac_mul_g(k), k)
   ```

   Keep `is_hit_scalar(k)` as a wrapper returning
   `classify_scalar(k) == "hit"` for backward compatibility, marked
   deprecated, or delete it and update callers (grep shows no seat
   script calls it directly; only `check_scalar`/`scan_range` do).
3. `HitFound` carries the kind: `class HitFound(Exception)` with
   `__init__(self, kind)` where kind ∈ {"hit", "relation"}.
   `_record_hit(family, kind)` increments `hits` or `relation_hits`
   accordingly, sets `self.hit = True`, raises `HitFound(kind)`.
4. `check_scalar`: replace the boolean test with
   `kind = classify_scalar(k)`; if `kind is not None`,
   `self._record_hit(family, kind)`.
5. `scan_range`: replace
   `if x_matches(pt) and verify.pubkey_compressed(k) == TARGET_PUB:`
   with `kind = classify_point(pt, k)` and the same recording. (This
   also removes the duplicated x-match logic.)
6. `run()`: `except HitFound as e:` → `self.report()`, then print bare
   `HIT` if `e.kind == "hit"` else bare `RELATION_HIT`, return 2 in
   both cases (same exit discipline as seat 179's script; the token,
   not the code, distinguishes them). Never print family/candidate.
7. `self_test()` additions, synthetic target = generator:
   `classify_point(jac_mul_g(1), 1, G[0], verify.pubkey_compressed(1))
   == "hit"`; `classify_point(jac_mul_g(N-1), N-1, G[0],
   verify.pubkey_compressed(1)) == "relation"`;
   `classify_scalar(2) is None`. This proves the relation path fires
   before any real candidate is trusted.
8. Docstring: update the "Output discipline" and "Checking" paragraphs
   to state that an x-match without parity is a relation hit (negated
   key = solve), reported as bare `RELATION_HIT`, exit 2.
9. Follow-up outside harness.py: apply the same x-only branch to the
   direct-compare scripts listed above if any is ever re-run, and
   require it in the seat-script template. Do not re-run past lanes
   solely for this; record the caveat in the negative census instead.

## 3. Count/verdict spot-check: script or run ID support?

Round 2 trace (README claim → support). "Commit" is the batch commit
whose workflow contains the steps; where the README omits it, it is
inferred from git log adjacency and marked †.

| Batch | README CI claim | Run ID | Commit | Script(s) present |
|---|---|---|---|---|
| 11 | real 334, controls 1208, hits 0 | 48828011337 | a93aba9 (stated) | 101–110 ✓ |
| 12 | real 270, controls 990, hits 0 | 48828320151 | bdc73f2 † | 111–120 ✓ |
| 13 | real 6035, controls 23464, trunc 0 | 48828781664 | 68565b2 † | 121–129 ✓ |
| 14 | real 9304, controls 36848, trunc 0 | 48829504424 | 28db62f † | 131–136,139 ✓ |
| 15 | generator classes rejected; 75/162, 78/162 extreme; 0 oracle | 48830548471 | e42c65e † | 141–149 ✓ |
| 16 | RED then GREEN; total 37565 (real ~20429, controls ~17136) | 48831452877 / 48831647112 | eace367, fix e3a5db3 (stated) | 151–153,155–159 ✓ (159 NOT_RUN) |
| 17 | RED then GREEN; "oracle checked 53247" | 48832495488 / 48832907757 | 2294459 †, fix c2a80be † | 161–167,169 ✓ |
| 18 | GREEN first try; 171:824, 175:6031, relations 178:15283, 179:19500 | 48833726343 | eecf830 (stated) | 171–176,178,179 ✓ |
| 19 | **no verdict yet** — "hits 0 pending CI verdict" | — | 312f29b, fix 1c953d5 | 181–184,188,190 ✓ |

Round 1: batches 01–04, 06, 07 claim 0 candidates (analysis only —
nothing to support); batch 05 cites run 48819683764 for the hint commit
`00d8d7f`; batch 08 gives both runs (48821741868 RED at 079,
48824235205 GREEN) with per-seat counts that sum as stated
(30,049 + 229,225 = 259,274); batch 09 claims 0 and re-cites batch 08;
batch 10 gives run 48826705859 and the programme total
259,274 + 3,984 + 12,371 = 275,629, arithmetic verified by reading.

Unsupported or weakly supported items found:

1. **Batch 19 has no CI verdict in its README** (status: pending) and
   HEAD contains a fix commit (`1c953d5`) after the batch commit. Any
   "190/200, hits 0" claim is therefore not yet CI-backed for seats
   181–184/188/190 at the time of this audit. This is the largest open
   reproducibility item — it is a timing gap, not a contradiction, but
   it must close before batch-20 synthesis quotes totals.
2. **Batch 16 real/control split is approximate** ("real ~20429 gross,
   controls ~17136"; total 37565 exact). The split cannot be quoted as
   exact in a census; only the total and truncated=0 are run-backed.
3. **Batch 17's label "oracle checked 53247"** sits over a batch whose
   own README says seats 162/167/169 are statistics/census. Whether
   53,247 is purely oracle checks or a mixed gross cannot be settled
   from the README; the run log or per-seat counters are needed before
   summing it into any total. (Contrast batch 18, which separates
   oracle vs relation counts, and batch 14, which warns gross offers
   must not be summed as unique.)
4. **Missing commit hashes** in READMEs for batches 12–15 and 17
   (run ID present; commit inferable from git log †). Reproduction is
   possible but requires the inference this table makes.
5. **No reconciled Round-2 total exists yet** in any README, and gross
   counts across batches overlap by design (controls re-check drivers,
   declared reference anchors, seat 131 seeding from seat 092). Any
   future total must be built per-seat from counters, not by summing
   README headlines. (That is seat 192's job; flagged here so it is not
   done naively.)
6. Analytical verdicts (batches 01–07, 09, synthesis seats) have no
   script/run support by design; they stand as argued text. Two have
   since been corrected by later seats (fragmentation tax, seat 190;
   suffix pricing, seat 173 vs 180) — the corrections are recorded in
   batch-18/19 READMEs, but the original seat files still state the
   wrong numbers, so a reader must follow the correction chain.

No count was found that contradicts its script's existence or the
arithmetic of its own README. The failures are of labelling, precision,
and archival completeness, not of fabrication.

## 4. Archival checklist to close the gaps

Coordinator/owner actions, in priority order:

- [ ] Record batch-19 CI verdict (run ID, commit `1c953d5` or successor,
      per-seat counts) in `experiments/batch-19/README.md`; same for
      batch 20 at close. Do not quote 200/200 totals before this.
- [ ] Archive the 2026-12-11 mirror image as
      `sources/gemfinderofx-2026-12-11.png` (or `.jpg` as served) from
      status `2131392651085906022`; add Pillow + seat-159 step to the
      workflow once, run it, record the diff verdict in batch-16 README
      (replacing NOT_RUN) or explicitly close the line as untestable.
- [ ] Apply the §2 `RELATION_HIT` harness fix before any further
      mirror/relation/fragment lane runs; add the synthetic self-test.
- [ ] Add a `CI-LEDGER.md` (or table in top-level README): per batch —
      batch commit, fix commits, run ID(s), verdict, per-seat
      real/control/relation/hash160/sim counts as printed, truncated.
      Backfill batches 08–19 from READMEs + git log; mark inferred
      commits. This makes the run-ID chain repo-resident instead of
      scattered across 19 READMEs.
- [ ] Archive CI logs (or at minimum the count lines) in-repo, e.g.
      `ci-logs/<run-id>.txt`, for every green/red run cited. Counts
      then survive GitHub log expiry. (Logs contain counts/hits only by
      design, so this is safe.)
- [ ] Clarify batch-17's 53,247 (oracle-only vs mixed gross) and
      batch-16's real/control split from the run logs; amend READMEs
      with exact per-seat counters or downgrade the labels.
- [ ] Prove the target pair in-repo: add to `tests/test_verify.py` a
      HASH160(compressed pubkey) + bech32 P2WPKH derivation asserting
      `TARGET_ADDR`, and a negation vector (`N-1`). Fix README law 2
      wording to match what the oracle actually checks.
- [ ] Update top-level `README.md` for Round 2 (200 seats, current
      totals once reconciled, corpus counts 27 md/26 png + missing
      image, HINTS row count) and reconcile "26 posts / 28 rows /
      31 records" terminology in `HINTS.md`.
- [ ] Pin Pillow (`pip install pillow==<version>`) in the workflow and
      note the Python/action versions used per run in the ledger.
- [ ] Replace the census `grep HIT` step with a real check (e.g. count
      agent files vs roster checkboxes; fail if a batch README lacks a
      run ID) or delete it — as written it evidences nothing.
- [ ] For web-citing seats, archive snapshots (or at least quoted
      excerpts with fetch timestamps) under `sources/`; seat 185's
      dated citations are the model, snapshots would make them durable.
- [ ] Preserve seat 174's local arithmetic script or note in
      `agent-174.md` that `tools/ci/check_174_shanks.py` supersedes it.
- [ ] Annotate superseded seat files (fragment pricing in 050/067/096/
      138/180) with a one-line pointer to seats 173/190, so the
      correction chain is followable from the original claim.

## 5. Verdict

**Reproducible-with-gaps.** The candidate-checking core — oracle,
harness, 87 seat scripts, deterministic seeds, per-batch workflows in
git history, run IDs and counts in READMEs, roster/file tallies exact
at 190 + batch 20 pending — is genuinely reproducible by an independent
party willing to check out historical commits. It is not reproducible
from HEAD alone (only batch 19 re-runs), not fully from the repo alone
(CI logs, the 2026-12-11 image, web snapshots, and target-pair
provenance live outside it), and two headline items are currently
unbacked or imprecise (batch-19 verdict pending; batch-16/17 count
labelling). None of the gaps found suggests a wrong hit/miss verdict;
the parity hole is the one place a *future* solve could be silently
missed, and §2 specifies its fix.

## Candidates checked

0. Static audit only; no candidate was constructed, checked, or printed.

## Hits

0. Puzzle remains NOT SOLVED (190/200 seats filed, batch 20 pending,
batch-19 CI verdict not yet recorded in its README).
