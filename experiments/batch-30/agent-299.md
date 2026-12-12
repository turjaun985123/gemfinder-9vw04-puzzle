# Agent 299 — Reproducibility v3 + archival checklist

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
**Verdict: reproducible-with-gaps (v3) — same class as seat 199, gaps
now itemised as a closable checklist. Two pixel legs have still never
run in CI: the missing mirror image (159) and seat 274's Pillow leg.**

Method: static reading only — READMEs 21–29, `agents/ROSTER3.md`,
directory/script census, `.github/workflows/verify.yml`, seat 199,
`tools/ci/check_159_mirror.py`, `check_233/235/274`, `harness.py`
relation counters, git log/status. No script, test, build, grind or
simulation executed locally. No author contact. No shared file edited.
No candidate material reproduced.

## 1. Delta since seat 199 (190 filed → 290 filed)

What improved:

- **RELATION_HIT harness fix applied** (seat 202, per 199 §2 spec):
  `harness.py` carries `relation_hits` counter, `classify_point`
  hit/relation/None, synthetic self-test (generator = hit, `N-1` =
  relation). Batch READMEs 23/24/26/28/29 report `relation_hits 0` /
  `relation 0` explicitly. The one place a future solve could be
  silently missed is closed prospectively; pre-202 relation-lane
  nulls keep 199's caveat (negligible outside relation lanes).
- **Batch-19 verdict recorded** (run 48834764671 GREEN, commit
  `1c953d5`) — 199's largest open item closed.
- **Roster/files exact again:** 290 `agent-*.md` on disk;
  ROSTER3 seats 201–290 checked, 291–300 unchecked (batch 30 in
  flight, this seat included). READMEs 21–29 each state 10/10 with
  correct cumulative tally (210…290) and a final GREEN run ID;
  RED/cancelled runs are also listed (21, 22, 24 ×5 RED, 25
  cancelled+RED, 27, 29 ×2 RED), not hidden.
- **Scripts present:** 74 new `tools/ci/check_2*.py` (161 `check_*`
  total + `sim_076` + `harness.py` = 163 files). The 16 seats
  without scripts are exactly the analysis/synthesis/web seats
  (209, 210, 220, 230, 240, 250, 260, 262–265, 268, 270, 279, 280,
  290), consistent with their READMEs claiming census/sim/surface
  work, not oracle sweeps.

What did not improve / got worse:

- **HEAD still reproduces almost nothing.** Current `verify.yml`
  runs only oracle/data tests + census; every batch's steps were
  removed after green (stated in READMEs 21, 22, 23, 28, 29; same
  pattern throughout). Reproducing batches 21–29 = 9 historical
  checkouts. The census step is still `grep -R "HIT" experiments/`,
  which matches prose and evidences nothing (199 §1.3, unfixed).
- **No CI ledger, no archived logs** (`CI-LEDGER.md`, `ci-logs/`
  absent). READMEs 21–29 give run IDs but **no commit hashes**
  ("fix commit" unnamed in 21/22); commit mapping is inferable
  from git-log adjacency only. If GitHub expires logs, transcribed
  counts become assertions recoverable only by re-running.
- **Top-level `README.md` still Round-1-only** ("100/100 …
  275,629", "all 26 author posts") at cumulative 290 — a fresh
  reader is misled about programme state and corpus size.
- **Count labelling hazards in READMEs 21–29** (none contradicts
  its scripts; all will corrupt a naive ledger):
  - Stale "Hits 0 pending CI" header remains in 23, 24, 26 above
    their own GREEN line.
  - 21: synthetic checks only, real candidates 0 — must never enter
    an oracle total. 22: census only, oracle 0, and the one
    nonzero truncation in the round ("truncated in 211 expansion
    (cap)") with no number. 24: oracle 19,022 is seat 236 only;
    "~99k streams" is approximate sim count. 25: oracle 0,
    "~140k" sims approximate. 27: no counts at all in README
    (scripts 261/266/267/269 counts live only in logs/seat files).
  - 28: "Checked 83432" sums exactly over seats 271–278 but
    excludes 275's `struct6300` and 274's un-run pixel leg, and
    mixes encoding checks with oracle checks under one label.
  - 29: "Oracle checked ~39930+808 point" is approximate and
    mixes point checks; synthetic 282/283/287/289 listed
    separately, correctly, but a ledger must keep the classes apart.
- **Web-surface decay (batch 27):** X replies unindexed, one video
  metadata 429, alliance gated, prize-unmoved via two explorers —
  none snapshotted in-repo. Same class as 199's seat-185 gap, now
  larger. The 2026-12-12 author post ("fast breakdown … next
  week", status `2131453014422716899`, HINTS.md row) has **no
  `sources/` reading copy or screenshot at all**.
- **Target-pair proof still absent:** no HASH160/bech32 derivation
  or `N-1` vector in `tests/` (grep: none); `test_verify.py` still
  asserts `puzzle.json` equals `verify.py` constants (circular,
  199 §1.5). Pubkey check is decisive *given* the pair; repo still
  does not prove the pair.
- Environment still floats: Python 3.12 pinned, but
  `actions/checkout@v4`, `setup-python@v5`, `ubuntu-latest` are
  major-version/rolling, and no dependency version is pinned or
  recorded anywhere (see §3).

## 2. Missing mirror PNG — still missing, exact closure protocol

State unchanged since seat 159: `sources/` = 27 `.md` vs 26 `.png`;
sole unpaired record `sources/gemfinderofx-2026-12-11.md`; no
`assets/mirror.*`. The 2026-12-11 mirror image — the round's most
important hint — exists only as prose transcription. The
"identical blocks both sides" claim is transcription-level only;
`check_159_mirror.py` mode 1 prints `NOT_RUN`, exits 0, and batch
16's green must not be read as "pixel-diffed, identical".

Closure (coordinator/owner; no author contact needed — public post
`2131392651085906022`):

- [ ] Archive the original served image byte-for-byte (no
      recompress/resize) at a path `check_159_mirror.py` already
      accepts: `sources/gemfinderofx-2026-12-11.png|.jpg|.jpeg`
      (preferred, pairs with the `.md`) or `assets/mirror.*`.
- [ ] Record provenance in the `.md`: fetch date/time, status URL,
      served format + pixel dimensions, sha256 of archived bytes.
- [ ] In the same push, add the deps step (§3) + seat-159 step;
      green is accepted only if the log shows mode 2 ran (per-
      transform diff counts), not `NOT_RUN` / `PIL_MISSING`.
- [ ] Amend batch-16 README: replace `NOT_RUN` with the diff
      verdict (identical / differing cells listed by position), or
      explicitly close the line as untestable if the image is gone.
- [ ] Apply the same archive protocol to the 2026-12-12 post now,
      and pre-commit to it for the promised breakdown post the day
      it lands (`.md` + screenshot + original media + sha256),
      before X serves a different encode or the post moves.

## 3. PIL / dependency legs — what actually ran in CI

Dependency-bearing scripts now: guarded Pillow legs 159, 169, 176,
188, 274 (print `PIL_MISSING`, exit 0, **no pixel verdict**);
guarded numpy 233 (prints `NUMPY_MISSING`, no verdict; requires
numpy ≥ 1.21, prints its version); **unconditional** numpy+Pillow
235 (top-level imports — crashes without deps; its docstring also
names a stale path, `experiments/batch-24/check_235_gen.py`, vs
actual `tools/ci/`). HEAD workflow has **no pip install step**, so
from HEAD: 235 cannot run at all, 233/274 run degraded-green.

Evidence per leg: 235 must have run with deps in batch 24's green
(unconditional import; batch-24 REDs include "deps"). **274's pixel
leg explicitly did not run in CI** — batch-28 README count line
reads `274:0+PIL_MISSING pixel leg`; its bit-plane table rests on
the seat's disclosed local census + stdlib container legs. 159
never ran (image + PIL both absent). Whether 169/176/188 pixel
legs ran in their batch greens is not stated in their READMEs —
unrecorded either way.

Closure — one consolidated deps run, not per-batch rediscovery:

- [ ] Single workflow step `pip install pillow==<pin> numpy==<pin>`
      (versions chosen once, recorded in the ledger), then steps
      for 159 (after §2), 169, 176, 188, 233, 235, 274.
- [ ] Acceptance is log-based: fail the archival claim if any log
      line contains `PIL_MISSING` / `NUMPY_MISSING` / `NOT_RUN`;
      record printed numpy/Pillow versions + per-seat pixel counts.
      Guarded-exit-0 must never again be indistinguishable from a
      measured null in a README count line.
- [ ] Fix 235's docstring path; keep its unconditional import as
      the canary that deps are really installed.
- [ ] Amend batch-28 README (274 pixel leg: CI-run counts or
      "local-census only" label) and batch-24 README (deps versions
      used) once the consolidated run lands.

## 4. Archival checklist v3 (priority order, coordinator/owner)

Carried from 199 unless marked done; new items marked ★.

- [x] Batch-19 CI verdict recorded. [x] RELATION_HIT fix (202).
- [ ] ★ Mirror image archived + seat-159 mode-2 CI run (§2).
- [ ] ★ 2026-12-12 post archived; breakdown-post protocol armed (§2).
- [ ] ★ Consolidated pinned-deps run for 159/169/176/188/233/235/274
      with `*_MISSING`-free log acceptance (§3).
- [ ] `CI-LEDGER.md`: per batch 08–29 — batch commit, fix commits,
      run ID(s) incl. RED/cancelled, verdict, per-seat counts split
      by class (real / control / relation / hash160 / census /
      synthetic / sim / struct), truncated (exact number, incl.
      batch 22's 211 cap), deps versions where applicable. Backfill
      from READMEs + git log; mark inferred commits †. Approx
      counts (~99k, ~140k, ~39930) entered as approx, never summed
      as exact; synthetic/census/sim never summed into oracle.
- [ ] Archive CI logs (or count lines) in-repo, `ci-logs/<run-id>.txt`,
      for every cited run 21–29 at minimum (counts-only by design,
      safe). Priority: runs whose README counts are approx or absent
      (24, 25, 27, 29) and the deps-bearing batch-24 green.
- [ ] Fix stale "pending CI" headers (23, 24, 26); add commit hashes
      to READMEs 21–29 or point each at the ledger row.
- [ ] Update top-level `README.md` to cumulative 290 (+ batch 30 at
      close), current corpus counts (27 md / 26 png + missing
      mirror + unarchived 2026-12-12 post), ROSTER2/ROSTER3 links.
- [ ] Prove target pair in-repo: HASH160(compressed pubkey) +
      bech32 P2WPKH = prize address, and `N-1` parity vector, in
      `tests/test_verify.py`; align README law 2 with what the
      oracle actually checks.
- [ ] Replace census `grep HIT` with a real check (agent files vs
      roster checkboxes; fail if a batch README lacks a run ID) or
      delete it.
- [ ] Web snapshots for batch-27 claims (dated excerpts + fetch
      timestamps under `sources/` where licensing allows; else
      record URL + fetch date + quoted claim in the seat file).
      Live-browser X-replies check remains a parent flag, not done.
- [ ] Seed audit for `check_2*.py`: 47 import `random`; this seat
      did not verify every call is seeded (199 verified pre-201).
      Grep/CI-assert no unseeded `random.*`; record seeds in ledger.
- [ ] Annotate superseded claims in original seat files (199 list:
      fragment pricing 050/067/096/138/180 → 173/190; seat 174
      local script superseded by `check_174_shanks.py` — still no
      such note found) so correction chains are followable.
- [ ] ★ Owner-PC MITM run (210 spec, 209 checkpoint/sealed-hit
      protocol) when authorised: archive code commit, fragment-set
      identity by counts/hash only, hardware, checkpoint hashes,
      `relation_hits` outcome. A hit is never committed (law 4);
      the archive records that the protocol fired, nothing more.
- [ ] Batch-30 close: ROSTER3 291–300 checked only for seats that
      actually filed; README 30 with run ID + commit; this
      checklist's status copied into the ledger, not re-derived.

## 5. Verdict

**Reproducible-with-gaps.** The candidate-checking core got
stronger (relation hole closed, 74 more scripts, exact roster,
RED runs reported), and no count in READMEs 21–29 contradicts its
scripts. But reproduction still requires historical checkouts +
trusting transcribed run IDs, the mirror image and 2026-12-12 post
are unarchived, two pixel legs (159, 274) have never run in CI and
degraded-green (`PIL_MISSING`/`NOT_RUN`, exit 0) remains the
mechanism that hides that, deps are unpinned/unrecorded, and the
top-level README describes a programme 190 seats out of date.
None of these gaps suggests a wrong hit/miss verdict; §2–§4 close
all of them with archival work only — no new solver seats needed.

## Candidates checked

0. Static audit only; no candidate constructed, checked or printed.

## Hits

0. NOT SOLVED (290/300 seats filed at audit time, batch 30 in flight).
