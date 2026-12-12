# Agent 210 — Batch 21 synthesis: solver readiness verdict + exact owner-PC command spec

> Amendment (2026-12-12, seat 435): the §4 exit-code table stands,
> extended by `5` = internal error and `1` reserved per seat 435
> §2; event mapping in seat 435 §3. No other change.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Design/synthesis only: no candidate, fragment, or scalar was
constructed, regenerated, or oracle-checked in this seat; no local
search or solver run. Sibling seats 201–209 were running in parallel
and `experiments/batch-21/` was still empty when checked, so every
sibling-dependent item below is a **gate to be evidenced**, not a
result. CI counts for batch 21 are **pending coordinator**; nothing
here quotes them.

Sources read: agent-190 (fragmentation-tax correction + reopened
lane), agent-191 (ranking v2, row 2), agent-196 (census design +
sizing function + prerequisites), agent-198 (decision pack v2,
option C), agent-199 (`RELATION_HIT` exact fix + reproducibility
audit), `agents/ROSTER3.md` (batch-21 seat list), and the batch-20
README CI verdict recorded at HEAD `590183f`.

## Verdict up front

**Design: READY. Real run: NO-GO until the §3 gates pass.**
The lane itself is fully specified and sized by measurement, not
hope: batch-20 CI (run `48837408523`, GREEN) censused 7,934 objects,
`truncated 0`, `oracle_checked 0`, and found Base58-clean real
36-char extracts **F = 66** in the seat-190-literal scope (tier 1+2,
66/746) and **F = 169** in the grand union including the tier-3
extension (169/1586), with controls equal or higher in both scopes
(tier-12 M80 G114 N99 shuffled73; grand M202 G254 N267 shuffled228).
Per the pre-registered reading (agents 190 §2, 196) that is **not
signal** — it is exactly the expected charset-pass background — but
`F > 0` means the lane is sized, not closed, and the search is the
cheapest decisive test in the programme (agent-191 row 2, #1 by
actionability). What does not yet exist in evidence is a solver
proven correct on synthetic fragments, the seat-179/199
`RELATION_HIT` reporting fix landed and self-tested, and a measured
performance/memory envelope on the owner PC. Running the real union
before those exist would spend the one decisive null on an
unverified implementation: a null from a buggy solver closes
nothing. Hence: build and prove in batch 21, then run §4 verbatim.

**Scope decision, fixed here before any run:** run the **grand
union, F = 169**, not only the 66 headline. Rationale: the tier-3
frames are declared batch-14 repaired frames under the same lane
logic (agent-196 tier 3), the grand run is a strict superset, its
null is strictly stronger, and the extra cost is a factor 2.56 on a
job that is already single-session scale (§5). The headline
tier-1+2 count (66) is still asserted and reported separately so
the seat-190-literal reading remains recoverable from the run
record. Controls are **not** searched (agents 190/196: no solve
value; their census counts are the attribution baseline).

## 1. What is being searched, exactly

For each of the 169 distinct Base58-clean real 36-char extracts
(regenerated deterministically from the batch-13/14 configs exactly
as `tools/ci/check_196_synth.py` declares them — tier 1 extracts,
tier 2 canonical repaired frames, tier 3 extension frames) and each
placement `p ∈ {2,3,4,5,6,7,8,9}` in the 52-char compressed WIF
(`p = 8` centred and `p = 5` mask-aligned motivated, the other six
counted closure; multiplicity 8 stated in the run record), test
whether the target scalar `k` lies in the matching set for that
fragment at that placement. Per agent-190 §1 that set (with the
32-bit checksum allowed free — a superset of the true matching set)
is a union of `B ≈ 2^(296−(52−p)·5.858)` intervals of width
`W ≈ 58^(52−p−36)/2^40`, measure `M = B·W ≈ 2^45.113`, whose starts
form an exact arithmetic progression because the residue-class
factor `R = 2^max(0,p−12) = 1` for all `p ≤ 9`. Splitting both the
interval index and the in-interval offset (rectangle MITM) gives,
per fragment-placement, a fragment-independent baby side
`{i0·D + j0}` of size `m = 2^24` (shared across all 169 fragments
at a given placement; rebuilt per placement because `D` depends on
`p`) and a giant side of `M/m = 2^21.113` steps carrying the
per-fragment offset. Totals for the grand scope:

```
baby entries per placement   m = 2^24        =    16,777,216
baby builds, 8 placements    8·m = 2^27      =   134,217,728 insertions
giant steps, 8 placements    8·F·M/m, F=169  = 2^31.514 ≈ 3.07×10^9
giant steps, headline only   8·66·M/m        = 2^30.157 ≈ 1.20×10^9
union measure searched       8·169·2^45.113  = 2^55.4  ≪ 2^256
```

A hit is therefore decisive regardless of controls (chance hit
negligible at union measure `2^55.4`); a null closes every censused
extract as a scalar-zone 36-char WIF fragment at all placements
`p = 2..9` and closes mask-frame claim 3 (agent-140) for the
admitted middles. A null says nothing about preimage forms,
40-char extracts, prefix/suffix placements, or undeclared configs
(agents 190/191/196). 20-char fragments and the token remain
infeasible at every placement and are not reopened by this lane.

Collision discipline: baby steps are x-only, so a collision is
classified, never discarded — full pubkey match = `HIT`, x-match
with wrong parity = `RELATION_HIT` (negated key, equally a solve;
agents 179/190/199). Every collision additionally passes a full-WIF
filter (exact fragment at the placement, checksum, compressed
pubkey, and address derived from the pubkey — closing agent-199's
target-pair provenance gap at verification time) before either
token is reported. Spurious free-checksum or wrap-mod-`n` matches
are filtered by that check; the true key, if its fragment is in the
census, is in the searched superset and is found.

## 2. Batch-21 design: what each sibling seat must evidence

Base verdict is on design + prior evidence; the table is the
acceptance contract. A seat that cannot evidence its row leaves
the corresponding gate in §3 closed, whatever its prose claims.

| Seat | Deliverable | Evidence required to count as done |
|---|---|---|
| 201 | MITM core, interval-split design + synthetic proof | Synthetic planted fragment recovered at `p = 8` **and** at the edge placements `p = 2` and `p = 9` (rectangle shapes differ most there: few wide intervals vs many width-≈2 intervals); exact-cover argument for the rectangle split incl. partial first/last intervals and `k ∈ [1,n)` clipping |
| 202 | `RELATION_HIT` harness fix per agent-199 §2 + self-test | Fix landed in `tools/ci/harness.py` (counters, `classify_point`, `HitFound(kind)`, bare `RELATION_HIT` + exit 2) **and** the synthetic self-test vectors (`k=1` → hit, `k=N−1` → relation, `k=2` → none) green in CI; same classification in the PC solver's x-only lookup |
| 203 | Baby-table builder (capped slice) + memory/IO pricing | Measured bytes/entry and build rate on a capped slice, extrapolated to `2^24` entries with the table type named (sorted array vs open-addressing hash); projected peak RSS stated against the §4 cap |
| 204 | Giant-step engine + residue factor `R` verification | Synthetic verification that `R = 1` for `p = 2..9` (integer `D`, constant interval count) and that giant enumeration is one group op + one lookup per step, incremental within a fragment-placement |
| 205 | Fragment→interval arithmetic audit, `p = 2..9`, checksum tail | Independent re-derivation of `α, D, W′, B, W, M` per placement; boundary cases (first/last partial interval, free-`chk` superset vs true `chk(k)` filter) enumerated with counts |
| 206 | Synthetic end-to-end planted recovery at reduced size | Planted synthetic fragment recovered through the **whole** pipeline (regeneration-shaped input → census-shaped counts → MITM → full-WIF filter → verdict token), not only the algebra core |
| 207 | Performance model, owner-PC runtime table | Ops/sec classes stated as a model with assumptions, separating baby-build, giant-step, and lookup costs; the §5 table confirmed or corrected with numbers, not adjectives |
| 208 | Negative control: wrong fragment must return null | Synthetic wrong-fragment union at comparable `F` returns null with completed-step counts equal to planned counts (proves the null path actually enumerates, the failure mode that would silently void §1's closure) |
| 209 | Checkpoint/resume + hit-handling protocol | Checkpoint contains counts/indices only (no strings, no scalars), atomic write, resume reproduces planned totals exactly; hit protocol: stop, verify, report token + counts only, key never printed/committed/logged |
| 210 | This synthesis | Readiness verdict + frozen command spec (§4) + reading rules (§6) |

Two cross-seat requirements, whoever owns them: (a) the solver
executable delivered to the owner PC must implement the §4 flag
contract exactly — if the delivered binary/script name differs from
`./target/release/mitm36`, the coordinator substitutes **only the
executable path** in the run record and says so; flags, expected
counts, and exit codes are frozen by this seat; (b) a compiled
giant-step loop is required — a pure-Python giant loop over
`3.07×10^9` steps is a days-to-weeks job and is **not** an
acceptable delivery (Python remains fine for regeneration, census
assertion, and orchestration around a compiled core).

## 3. Prerequisites checklist (all must hold before the real run)

- [ ] **Batch-21 CI green** on the exact commit the owner PC
      checks out, with per-seat counts recorded by the coordinator
      (pending at this writing) — including seats 201/206 synthetic
      recovery and 208 negative control. Synthetic proofs are
      counts-only; no real fragment is searched in CI, ever
      (agent-190 §2 step 3: owner PC, never CI).
- [ ] **`RELATION_HIT` fix landed + self-test green** (seat 202 /
      agent-199 §2), in both the harness and the solver.
- [ ] **Census regeneration asserted on the owner PC**: the
      `--census-only` preflight (§4) reproduces distinct `1586`,
      tier-1+2 `F = 66`, grand `F = 169`, `truncated 0` from the
      declared configs, printing counts only. Any mismatch aborts
      before search (exit 3) — searching a different set than the
      one CI censused would void the null's scope.
- [ ] **Solver self-test green on the owner PC** (`--self-test`,
      §4): planted synthetic fragments at `p = 2, 5, 8, 9`,
      a synthetic wrong-fragment null, and a synthetic relation
      collision classified as `RELATION_HIT`, all counts-only.
- [ ] **Benchmark gate passed** (`--bench`, §4): measured giant-step
      rate and peak RSS on synthetic data project the grand run
      inside one owner-approved session window (plan: half a day;
      §5) and under the 4096 MiB RSS cap. If the projection exceeds
      the window, stop and re-plan (more threads, larger `m`, or
      headline-only scope) as a new declared decision — do not
      silently start a multi-day run. `m = 2^24` is frozen from
      agents 190/196; changing it is a declared deviation, recorded
      with its new sizing, not a tuning detail.
- [ ] **Owner approval for the PC run itself** (compute + session
      time on the owner's machine), with the scope (grand, F=169),
      placements (8), and reading rules (§6) stated in advance.
      The author message (agent-198 option A) is **not** a
      prerequisite and must not delay this lane; it proceeds in
      parallel or not at all, on the owner's separate decision.
      Nobody is contacted by this seat.
- [ ] **Hit-handling ready before starting** (seat 209 protocol):
      private working directory outside the repo for checkpoint/
      report files, terminal/log capture that cannot contain key
      material because the solver never prints any, and the rule
      fixed: on `HIT`/`RELATION_HIT` the run stops, the result is
      verified locally against pubkey + derived address, and only
      the token and counts leave the machine. The hitting key is
      never committed, printed, or pasted into chat.

Explicitly **not** prerequisites: control separation in the census
(none exists; none is needed — §1), the mirror-image archival
(agent-198 option D; cheap, do it, but it gates nothing here), and
any further enumeration batch (agent-198 §5: not justified).

## 4. Exact owner-PC command spec

Inputs are **counts and public parameters only**. No fragment
string, candidate, or scalar appears on any command line, in any
log, or in any report: fragments are regenerated privately in
memory from the declared configs (the same generation
`check_196_synth.py` performs), the target is read from
`data/puzzle.json` in the checkout, and every output line is a
count, a rate, a size, or a verdict token. Checkpoint/report files
live outside the repo.

```sh
# 0. Checkout the exact CI-green batch-21 commit (coordinator names it).
cd ~/gemfinder-9vw04-puzzle
git checkout <batch21-ci-green-commit>

# 1. Census assertion — counts only, no search. Must print
#    distinct=1586 tier12_F=66 grand_F=169 truncated=0, else stop.
./target/release/mitm36 --census-only \
  --scope grand --expect-distinct 1586 \
  --expect-tier12 66 --expect-fragments 169 \
  --report-counts-only

# 2. Synthetic self-test — planted p=2,5,8,9 recovery, wrong-fragment
#    null, relation classification. Counts only, no real fragments.
./target/release/mitm36 --self-test --report-counts-only

# 3. Benchmark gate — synthetic giant steps only; prints measured
#    giant_steps_per_sec and peak_rss_mib for the §5 projection.
./target/release/mitm36 --bench --bench-giant-log2 20 \
  --baby-log2 24 --threads 6 --max-rss-mib 4096 \
  --report-counts-only

# 4. The real run — grand union, all placements, checkpointed.
./target/release/mitm36 \
  --scope grand \
  --placements 2,3,4,5,6,7,8,9 \
  --baby-log2 24 \
  --threads 6 \
  --expect-distinct 1586 \
  --expect-tier12 66 \
  --expect-fragments 169 \
  --checkpoint ~/mitm36-grand.ckpt \
  --max-rss-mib 4096 \
  --report-counts-only
```

Resume after interruption is the same command 4 with `--resume`
appended; the checkpoint (counts/indices only, atomic writes at
least every 60 s of giant-step progress) must make completed +
resumed giant-step counts sum exactly to the planned total, or the
run is reported as incomplete, never as null.

Exit codes, frozen: `0` = completed null (all 8 placements, all
169 fragments, completed giant steps = planned `2^31.514` count as
printed by the solver's exact integer accounting); `2` = `HIT` or
`RELATION_HIT` (bare token printed, counts only, stop immediately);
`3` = precondition failure (census mismatch, self-test failure,
RSS cap, checkpoint inconsistency — no search performed or search
aborted before completion); `4` = interrupted with a valid
checkpoint (resumable, no verdict). The run record reported back
to the coordinator is exactly: commit, scope, placements,
`F` asserted, baby entries per placement, planned vs completed
giant steps, collisions by class (hit/relation/filtered counts),
elapsed seconds, peak RSS MiB, exit code, verdict token. Nothing
else leaves the owner PC.

Thread count `6` matches the owner PC's physical cores (Ryzen 5
PRO 5650G, 6C/12T, ~6.7 GiB usable RAM, per programme records);
the 4096 MiB cap leaves headroom for the OS and regeneration while
fitting a `2^24`-entry table at any plausible entry size
(32 B/entry ≈ 0.5 GiB packed sorted; open-addressing at load 0.5
with 40 B slots ≈ 1.3 GiB — seat 203 to confirm measured figures).
If the delivered solver is single-threaded, `--threads 6` must
either be honoured or rejected loudly (exit 3), never silently
ignored, because the §5 runtime class depends on it.

## 5. Expected runtime class

Model, not measurement — seat 207 owns the model, step 3 of §4
owns the measurement, and the benchmark gate (§3) is what converts
this table into a go/no-go on the day. Giant steps dominate;
baby builds (`8 × 2^24` insertions) and regeneration are
minutes-class in compiled code and are included in the session
plan, not the table.

| Aggregate giant-step rate | Grand (3.07×10^9) | Headline only (1.20×10^9) | Class |
|---:|---:|---:|---|
| 0.3 M/s | ≈2.8 h | ≈1.1 h | slow compiled / lookup-bound |
| 1 M/s | ≈51 min | ≈20 min | compiled, single/few threads |
| 3 M/s | ≈17 min | ≈7 min | compiled, 6 threads |
| 10 M/s | ≈5 min | ≈2 min | compiled, well-optimised |

**Expected class: a single-session compiled job — plan a half-day
window, expect minutes-to-a-few-hours, checkpoint anyway.** Even
the pessimistic row finishes inside the window, which is why the
grand scope (§1) is affordable and why no scope reduction is
pre-authorised. A pure-Python giant loop (order 10^4–10^5 steps/s
for Jacobian addition + dict lookup) projects to days-to-weeks and
fails the benchmark gate by construction; that outcome means the
delivery is not ready, not that the lane is expensive. Conversely,
if the benchmark projects **under** an hour, do not expand scope
post hoc (more placements, 40-char extracts, controls): scope was
fixed pre-run precisely so the null's meaning is exact; expansions
are follow-on declared runs (40-char tail is agent-191 row 16).

## 6. Pre-registered reading rules

Fixed now, before any sibling result or run output exists:

- **`HIT` / `RELATION_HIT` (exit 2):** puzzle solved (relation =
  negated key, one negation from the scalar). Decisive regardless
  of controls and of which tier the fragment came from; report
  token + counts only. Tier/fragment identity is not reported —
  it is unnecessary and narrows key material for no benefit.
- **Completed null (exit 0, completed = planned):** every censused
  extract — all 169 grand, hence all 66 headline — is dead as a
  scalar-zone 36-char WIF fragment at every placement `p = 2..9`;
  mask-frame claim 3 closes for the admitted middles. This is the
  closure agent-138 aimed at and, pricing fragmentation wrongly,
  reached only for the prefix. It does not demote the grey-map
  hypothesis itself (agent-191 row 1), preimage forms, or
  undeclared mechanisms, and must not be quoted as doing so.
- **Incomplete / aborted (exit 3 or 4, or completed ≠ planned):**
  no verdict. Resume or fix and rerun; a partial null closes only
  the placements/fragments the checkpoint proves completed, and
  only if reported with those exact counts.
- **Census mismatch at preflight:** the regenerated set is not the
  censused set; stop. Reconcile generation against
  `check_196_synth.py` in CI before any search — never adjust
  `--expect-*` values on the owner PC to make the run start.
- **Synthetic proof or negative control fails in batch-21 CI:**
  solver not ready; the real run does not start, and the failure
  is a solver bug to fix, not evidence about the puzzle.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. This seat
searched nothing; batch-21 sibling counts and CI verdict are
pending coordinator and are not quoted here.

## Next step

Coordinator: integrate seats 201–209 against the §2 acceptance
table, wire batch-21 CI (synthetic proofs + negative control +
`RELATION_HIT` self-test, counts only), and record the verdict with
per-seat counts. On green, the owner runs §4 steps 1–3; if the
benchmark gate passes and the owner approves the session, §4 step 4
executes the grand-union MITM exactly as specified, and its exit
code is read only through §6. Until then the correct programme
state is: **lane sized (F = 169 grand / 66 headline), design
ready, solver readiness unproven, run NO-GO.**
