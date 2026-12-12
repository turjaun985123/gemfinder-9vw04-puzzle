# Agent 320 — Batch 32 synthesis design: gate table, Run A status line, exact owner session spec

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Synthesis/design
only: no search, no script, no local run, no candidate, fragment, or
scalar constructed, regenerated, or oracle-checked, no author
contact, no shared file edited, no commit from this seat. This file
fixes, in advance, how Batch 32 (MITM Run A/B readiness re-evidence
+ owner session pack, seats 311–320) must be judged at close, and
the exact owner session it may — or may not — authorise asking for.

Sources read, by assignment: `agents/ROSTER4.md` (Batch 32 roster),
agent-210 (frozen readiness verdict + owner-PC command spec §§3–6),
agent-220 (ranked tiers R0–R6, decision rules D1–D8, run sequencing
§6), agent-296 (gate re-evidence G1–G11 + negation-tiling amendment
§2), agent-289 (tiling pricing), agent-282 (checksum algebra),
agent-205 (placement attainability gates), agent-298 Decision B,
agent-300 §3 (Batch 32 entry/close rules), batch-21/22/29/30/31
READMEs.

**Sibling status at writing:** `experiments/batch-32/` was empty —
seats 311–319 had not landed. Nothing below asserts, predicts, or
pre-counts sibling results. A seat with no landed result stays
**undecided**, never interpolated as "gate passes"; a gate with no
artefact is an **open** gate, whatever prose claims (agent-298
Decision B rule). If 311–319 land with a re-freeze, pricing, or
protocol that contradicts §§2–5 below, the coordinator reconciles
on the record before the batch verdict is stated — running both
specs is how a null gets quoted at whichever scope is wider.

## 0. State entering Batch 32 (not re-litigable by readiness work)

- Cumulative: **310 seats ran** (batches 1–31; batch-31 README
  10/10, CI 48931955339 GREEN, INTAKE-NOT-LANDED, LR = 1).
  **Hits 0, NOT SOLVED.** Prize unmoved at last verify (batch 27,
  seat 269; batch 31 watch found no breakdown in the public index).
- Direction: **D-BOTH-STRAINED / NULL LEADS**, judgement weights
  **K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%** (seat 259, carried through
  batches 26–31). Readiness work moves no weight (§6). The MITM
  lane's value is closure of a declared tier, not expected hit
  probability: the census never beat controls (F = 169 real vs
  202/254/267/228, batch-22 CI 48926232343 GREEN) and grey has
  since failed its nine residual cells (batch 23). A null is the
  modal outcome, priced in advance (agent-298).
- Frozen Run A (R0, agents 210 §1 / 220 §4): **L = 36, grand-union
  F = 169** (headline tier-1+2 F = 66 asserted separately),
  **placements p = 2..9**, distinct 1586, truncated 0, controls
  never searched, union measure ≈ 2^55.4. Untiled giant side
  2^31.514 ≈ 3.07×10^9 at baby m = 2^24; negation tiling (289)
  prices ≈ 2^30.60 blended at the same m (optimum total
  2^30.257 → 2^29.757), optimal among cover-by-translates schemes.
  Tiling changes cost, not scope (agent-296 §3).
- Evidence already in hand (agent-296 §1): untiled synthetic
  recovery + negative control + `RELATION_HIT` harness fix are
  **CI-proven** (batch 21, run 48925898510 GREEN; 201:10657,
  202:3, 203:16409, 204:1318, 205:14279, 206:15670, 208:11895
  synthetic checks, real candidates 0); census anchor reproduced
  (batch 22); tiling coverage/recovery **CI-proven at toy scale**
  (batch 29, run 48931520740 GREEN, 4,518 synthetic checks).
- What does **not** exist: **no compiled solver in the repo.**
  `mitm36` appears only in agent-210's spec (re-checked at this
  seat: `tools/ci/` holds synthetic proof scripts, no deliverable
  implementing the §4 flag contract). Tiling is not integrated
  into any end-to-end pipeline; 206/208/209 evidence is for the
  untiled rectangle and does not transfer automatically
  (agent-296 G7). Benchmark on the owner PC is unmeasured
  (seat 207 is a model); owner approval is ungranted.
- Decisions A (author ask), B (MITM Run A session), C (breakdown
  watch) remain owner-gated (agent-298). Batch 32 is the readiness
  machinery for B's object; it authorises neither A nor C, and a
  green gate table does not grant B — it only makes the ask exact.

**Run A status, one line (entering Batch 32, and the form the
batch README must carry at close):**

> **Run A: NOT STARTED — design READY, solver UNBUILT, run NO-GO
> (gates G7–G9 open, owner approval G11 ungranted), real
> candidates checked 0, hits 0.**

At close the line is re-issued in exactly this shape with the
gate states as evidenced (§3); "ready" without the gate states,
or a status line that omits an open gate, is a bookkeeping
failure and defaults the verdict per §4.

**The question Batch 32 can answer is narrow:** is every
agent-side gate evidenced against an artefact such that the only
remaining steps are the owner-PC preflights (census assertion,
self-test, benchmark) and the owner's own approval — and if not,
which named gate is open or failed? Batch 32 cannot run Run A,
cannot check real candidates (synthetic proofs in CI only, counts
only — agent-210 §3: owner PC, never CI), cannot grant Decision
B, and cannot substitute readiness prose for the run. "Not ready,
solver unbuilt" is a clean, expected-possible result and must be
stated plainly, not padded into "nearly ready".

## 1. Hard boundaries (all seats 311–319, and this synthesis)

- **No real run by agents, on any machine.** No seat searches a
  real fragment, in CI or locally. Synthetic planted fragments
  and synthetic wrong-fragment controls only, counts only.
  Standing law: never commit/print a hitting WIF/privkey, fragment
  strings, or scalars — in code, logs, checkpoints, or reports.
- **No author contact** from any seat, for any reason arising in
  this batch. The author ask is Decision A, separately approved
  or not at all; it is not a prerequisite for Run A and must not
  delay it (agent-210 §3).
- **Frozen spec, or declared re-freeze — nothing between.** Any
  change to scope (F, L, placements), baby size m, planned-count
  unit, classification rule, flag contract, or exit codes is a
  re-freeze stated with reasons and new sizing before it is built
  or run (agent-300 §3). Silence = frozen spec stands. In
  particular the tiling adoption decision (312) is declared
  **before** the solver is built: build one variant, once
  (agent-296 verdict) — tiled with its synthetic re-proof, or
  untiled exactly as CI-proven if the owner/coordinator prefers
  zero re-proof. Building untiled and patching tiling in after
  spends the decisive null's correctness budget twice and is not
  an authorised path.
- **Counts never merge.** Run A / B / C counts, verdicts, and
  `--expect-*` assertions are separate (agent-220 §6). Gross is
  never summed as unique; deferred is never quoted as closed
  (220 D2/D7). Controls are never searched.
- **CI is the only judge** for synthetic proofs: GitHub Actions
  green on the exact commit, verified at job level; no local
  builds/tests as evidence. A proof that did not run in CI green
  is unrun, not null and not pass.

## 2. What each sibling seat must evidence (acceptance contract)

A seat that cannot evidence its row leaves the corresponding gate
in §3 open or failed, whatever its prose claims (agent-210 §2
pattern). Counts-only artefacts throughout.

| Seat | Deliverable | Evidence required to count as done |
|---|---|---|
| 311 | Seat-210 §3 gate re-evidence vs artefacts | Each §3 item mapped to a named artefact (CI run id + commit, file, count) or marked OPEN with the missing artefact named; RELATION_HIT fix located in harness **and** its solver-side status stated; census assertion F = 169 traced to batch-22 CI counts (1586/66/169, truncated 0), not re-asserted from prose |
| 312 | Negation-tiling pricing integration (289) | Declared decision: **adopt tiling** (re-freeze with reasons: inclusive baby grid, centre-count unit, sign-independent classification, per-placement V/C pricing incl. p = 9 ratio 0.75 and p = 2 U-cap, blended giant ≈ 2^30.60 at m = 2^24) or **frozen untiled spec stands** (giant 2^31.514, batch-21 evidence carries). Either way the planned-count unit and classification rule for §5 are named in one place. "Tiling later" is not a decision |
| 313 | Checksum/tail gate integration (282/205) | Solver spec states: p = 2..9 interior is provably ungated (205 §2) so Run A needs **no** attainability gate; full-WIF filter (fragment at placement, checksum, compressed pubkey, derived address) is the only checksum use in Run A; checksum bits cannot be spent before candidate generation (282 §4 — no checksum-first lane); tail/prefix gates (205: p = 0 ≈0.255%, p = 1 ≈14.79%, p = 10..16 ≈0.39%–6.25%) apply only to Run B gated placements, gate-first, passers priced separately, pass ≠ signal (282 §3: at L ≤ 44 a pass certifies alignment only). Synthetic proof in CI: planted fragments pass the filter 100%, tail mutants fail |
| 314 | Synthetic planted-fragment recovery re-proof at the (re-)frozen spec | CI-green recovery through the **whole** pipeline (206 shape) at p = 2, 5, 8, 9; if tiled, additionally minus-branch, plus-branch, top-row, bottom-row, boundary-column, and corner positions (289 leg B cases) — toy-scale leg B alone does not discharge this (agent-296 §2). Exact-cover argument incl. partial first/last intervals and k ∈ [1, n) clipping; inclusive baby boundary row/column load-bearing under tiling |
| 315 | Negative-control re-proof | Synthetic wrong-fragment union at comparable F returns null with **completed = planned** counts in the §5 unit (centres if tiled, giant steps if untiled), CI-green. A null with incomplete counts proves nothing and fails the gate |
| 316 | Benchmark gate spec | Owner-PC measurement protocol fixed in advance: synthetic giant/centre steps only, measured rate + peak RSS printed counts-only, projection formula stated (§5 step 3), session window (plan: half a day) and 4096 MiB RSS cap as pass/fail lines, `--threads 6` honoured-or-rejected-loudly (exit 3, never silently ignored). Model tables (210 §5 / 296 §2) labelled model, never measurement |
| 317 | Checkpoint/resume + sealed-hit protocol re-verification | Checkpoint contains counts/indices only (no strings, no scalars), atomic writes ≥ every 60 s of progress, completed + resumed sums **exactly** to planned or the run is incomplete, never null; hit protocol embodied in the solver, not just prose: stop, verify locally vs pubkey + derived address, only token + counts leave the machine, key never printed/committed/logged/pasted |
| 318 | Run B session pack | R1 (L37–40 ungated) + R1b (new L36 families) + R2 (L41–44 gate-passers) counts from **measured** census artefacts only — no estimated cells (220 §2 input contract; a row missing a field is unranked, missing field named); own census assertion (`--expect-*` per row), dedupe/overlap/subsumption accounting (220 D6), gated placements priced per 313, sequencing: Run B only after Run A completes, may share the session, never merged into Run A counts |
| 319 | Run C decision pricing | R3 (L35 subset) / R4 (L34 top fragments) session cost vs closure value from measured F_unique (220 §4 bands: ≤32 same-session, 32–35 deliberate long session + bench projection, >35 subset-or-defer; R4 admission multiplicity ≥2 or control-excess flag, else empty-as-result); owner decision brief with exact approval wording; Run C is a **separate** owner decision after Run B's verdict — Batch 32 does not pre-approve it |
| 320 | This synthesis | Gate table (§3) + Run A status one line (§0 form) + exact owner session spec (§5) + one verdict state (§4) |

Cross-seat requirements, whoever owns them: (a) the delivered
solver implements the §5 flag contract exactly — if the delivered
executable name differs from `./target/release/mitm36`, the
coordinator substitutes **only the executable path** in the run
record and says so; flags, expected counts, and exit codes are
frozen; (b) a compiled giant/centre-step loop is required — a
pure-Python loop over ~10^9 steps is days-to-weeks and fails the
benchmark gate by construction; that outcome means the delivery
is not ready, not that the lane is expensive (agent-210 §5).

## 3. Gate table (agent-210 §3 via agent-296 G1–G11, re-evidenced by Batch 32)

States are exactly **PASS** (artefact named), **OPEN** (artefact
missing, named), or **FAIL** (artefact exists and contradicts the
gate). "Mostly pass" does not exist. Entering states are
agent-296's; Batch 32's job is to move G7–G10 by building and
proving, or to record honestly that it did not.

| # | Gate | Owner seat(s) | Entering state | PASS requires (artefact) | If OPEN/FAIL at close |
|---|---|---|---|---|---|
| G1 | Lane sized, scope frozen (F = 169/66, p = 2..9, R0) | 311 | PASS | 210 §1 + 220 §4 + batch-22 census counts cited | Scope dispute = re-freeze decision before any build; no session ask |
| G2 | Synthetic recovery, untiled | 311 (cite), 314 (re-prove if re-frozen) | PASS (CI 48925898510) | Batch-21 counts; if tiling adopted, superseded by G7 evidence — untiled pass does not carry into a tiled solver | Solver not ready; failure is a solver bug, not puzzle evidence |
| G3 | Negative control (wrong fragment → null, counts complete) | 315 | PASS (CI, untiled) | 208 counts untiled; tiled build needs 315's completed = planned centres in CI | Null path unproven — a real null would close nothing; NO-GO |
| G4 | `RELATION_HIT` classification + self-test | 311, 314 | PASS (harness) | Harness fix + 202 self-test; solver-side rule per 312 decision (untiled: x-match wrong parity = relation; tiled: verified + out-of-rectangle = relation, both signs range-checked + full-WIF filtered, 296 §2) | Misclassification risk on the one decisive event; NO-GO |
| G5 | Census regeneration asserted | 311 (CI leg), owner PC (preflight leg) | PASS in CI / OPEN on owner PC | Batch-22 anchor 1586/66/169 truncated 0; owner-PC `--census-only` prints the same counts or aborts exit 3 before search | Mismatch = regenerated set ≠ censused set; stop, reconcile in CI, never adjust `--expect-*` on the owner PC |
| G6 | Tiling coverage + recovery at toy scale | 312 (cite) | PASS at toy scale (CI 48931520740, 4,518 checks) | 289 legs A/B/D/E counts cited; only relevant if 312 adopts tiling | If tiling adopted without G6, adoption is void — revert to untiled or re-prove |
| G7 | Chosen variant integrated: solver + e2e recovery (314) + negative control (315) + checkpoint totals (317), CI-green | 312–315, 317 | OPEN (no solver in repo) | One compiled solver implementing §5, synthetic e2e + negative control + classification self-test green in CI on the exact commit the owner would check out, per-leg counts recorded | **The Batch 32 question.** OPEN = NOT-READY verdict (§4); no session ask beyond "build first" |
| G8 | Compiled loop, flag contract, exit codes 0/2/3/4/5 | 314–317 | OPEN (spec frozen, unimplemented) | Solver honours/rejects every §5 flag loudly; exit codes as frozen; pure-Python giant loop = FAIL by construction | Delivery not ready; do not ask the owner to benchmark a non-delivery |
| G9 | Benchmark + RSS gate on owner PC | 316 (spec), owner (measurement) | OPEN | `--bench` measured rate projects the run inside one approved session window under 4096 MiB (§5 step 3 formula) | Projection over window = stop and re-plan as a new declared decision (threads / m / headline-only scope); never silently start a multi-day run |
| G10 | Hit-handling / sealed-hit protocol embodied | 317 | PASS as design / OPEN as implementation | Solver never prints key material; private checkpoint/report dir outside repo; token + counts only leave the machine | NO-GO regardless of other gates — the hit path is fixed before starting, not improvised on the day |
| G11 | Owner approval for the PC session (Decision B) | owner | OPEN — not granted here | Explicit owner approval of scope, placements, session window, reading rules (§6) stated in advance | NO-GO. A green G1–G10 table makes the ask exact; it does not grant it |

Run B/C readiness is **not** a Run A gate: 318/319 packs may be
complete, partial, or deferred without moving G1–G11, and a Run A
session ask must not be held hostage to Run C pricing. Conversely
a complete Run B pack authorises nothing until Run A completes
(220 §6 sequencing).

## 4. Batch verdict states (exactly one at batch close)

There is no "promising", "nearly ready", or "ready modulo
details" state. **Default entering the batch is
MITM-INCONCLUSIVE**; missing evidence never upgrades a verdict.

| State | Meaning | Entered only by |
|---|---|---|
| **MITM-READY-FOR-OWNER-SESSION** | Every agent-side gate PASS; only owner-side steps remain (preflights G5-PC/G9 measurement, approval G11) | G1–G8 + G10 PASS with artefacts named in §3 form; 312 variant decision declared; §5 spec issued with the chosen variant's planned-count unit; Run A status line re-issued. Consequence is exactly the §5 session ask to the owner — it authorises no run by itself |
| **MITM-NOT-READY-SOLVER-UNBUILT** | Design and synthetic evidence stand, but no deliverable solver exists (G7/G8 OPEN) | Honest artefact check (311) showing no solver implementing §5, with G1–G6 states as evidenced. The expected state if Batch 32 produces packs and pricing but no build. Next step is a build commission, not a session ask |
| **MITM-NOT-READY-GATE-FAILED** | A built artefact contradicts a gate: synthetic recovery or negative control red in CI, classification self-test fails, checkpoint totals do not sum, census anchor does not reproduce | Named failing artefact + CI run id. Failure is a solver/spec bug to fix in a follow-up batch; it is **not** evidence about the puzzle and moves no weight |
| **MITM-INCONCLUSIVE** (default) | Siblings missing, gate states asserted without artefacts, variant decision undeclared, counts estimated instead of measured, or rules changed after results were read | Any material deviation from §§1–3 or missing bookkeeping in §7. Authorises nothing. A batch part-evidenced, part-inconclusive is inconclusive with the evidenced gates listed as partial — passing gates do not average away missing ones |

**Aggregation is mechanical, not a vote.** Precedence:
GATE-FAILED (a red artefact is reported immediately, §below) >
INCONCLUSIVE (bookkeeping/evidence failure) >
NOT-READY-SOLVER-UNBUILT > READY-FOR-OWNER-SESSION, where READY
is reachable only through every agent-side gate PASS. One open
agent-side gate among ten passing is NOT-READY (or INCONCLUSIVE
if the openness itself is unevidenced); the ten passes are
recorded and are not summed as near-readiness. Per-seat
sub-verdicts (311–319 each: evidenced / open-artefact-named /
failed-artefact-named / undecided) are recorded before the batch
state.

**Gate-failure asymmetry, stated once:** a FAIL artefact (e.g. a
red synthetic leg, a census anchor that does not reproduce) is
reported to the parent immediately as a named failure even if
the rest of the batch closes INCONCLUSIVE — but the batch
**state** recorded still follows the precedence above until the
table is complete. Speed of reporting and honesty of the verdict
are separate obligations; neither trades against the other.

## 5. Exact owner session spec (Decision B ask, frozen)

Issued only under MITM-READY-FOR-OWNER-SESSION. Under any other
state this section is the build target, not an ask. Inputs are
**counts and public parameters only**: no fragment string,
candidate, or scalar on any command line, in any log, or in any
report. Fragments are regenerated privately in memory from the
declared configs (as `tools/ci/check_196_synth.py` declares
them), the target is read from `data/puzzle.json` in the
checkout, every output line is a count, a rate, a size, or a
verdict token, and checkpoint/report files live outside the repo.

**Approval wording (the whole ask, nothing bundled):**

> "Approve one session on your PC for MITM Run A — frozen spec
> R0, L = 36, grand-union F = 169 fragments, placements p = 2..9,
> exact commands below, checkpoint/resume and sealed-hit protocol
> ready before starting. Plan a half-day window; expect
> minutes-to-a-few-hours by the model, decided by the benchmark
> preflight on your PC before the real run starts. A clean null
> is the modal outcome and closes exactly that tier. Approve the
> session / decline / defer?"

Run B (R1 + R1b + R2, seat 318 pack) may be approved in the same
conversation as a **separate** line with its own counts, to run
only after Run A completes; Run C is not in this ask at all
(seat 319 brief, separate decision after Run B). Author contact
(Decision A) is not bundled, not a prerequisite, and not implied
by approving B.

```sh
# 0. Checkout the exact CI-green Batch-32 commit (coordinator names it;
#    the commit whose CI carries the 314/315/317 synthetic legs).
cd ~/gemfinder-9vw04-puzzle
git checkout <batch32-ci-green-commit>

# 1. Census assertion — counts only, no search. Must print
#    distinct=1586 tier12_F=66 grand_F=169 truncated=0, else stop (exit 3).
./target/release/mitm36 --census-only \
  --scope grand --expect-distinct 1586 \
  --expect-tier12 66 --expect-fragments 169 \
  --report-counts-only

# 2. Synthetic self-test — planted p=2,5,8,9 recovery (tiled build:
#    also minus/plus/top-row/bottom-row/boundary-column/corner),
#    wrong-fragment null, relation classification. Counts only.
./target/release/mitm36 --self-test --report-counts-only

# 3. Benchmark gate — synthetic steps only; prints measured
#    steps_per_sec (giant steps untiled / centres tiled — unit named
#    in output) and peak_rss_mib.
./target/release/mitm36 --bench --bench-log2 20 \
  --baby-log2 24 --threads 6 --max-rss-mib 4096 \
  --report-counts-only

# 4. The real run — grand union, all placements, checkpointed.
#    Start only if steps 1-2 pass and step 3 projects inside the
#    approved window (formula below).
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

Variant deltas (312 decision, exactly one applies): **untiled** —
planned giant steps = solver's exact integer accounting of
2^31.514 class, classification x-match/parity (210 §1);
**tiled** — inclusive baby grid `(U+1)(V+1) ≈ m`, diagonal
centres + top/bottom streams, planned **centre** count as printed
by exact integer accounting (≈2^30.60 class at m = 2^24; the old
2^31.514 figure must not appear in a tiled run record),
classification verified-in-rectangle = `HIT` /
verified-out-of-rectangle = `RELATION_HIT` (296 §2). Everything
else — scope, `--expect-*`, placements, exit codes, counts-only
reporting, controls not searched — is identical either way.
`m = 2^24` (`--baby-log2 24`) is frozen; changing it is a
declared deviation with new sizing, not a tuning detail.

**Benchmark projection (step 3 → go/no-go, seat 316 protocol):**
projected seconds = planned steps (exact integer from the
solver, unit as above) ÷ measured aggregate steps/sec, plus
baby-build time as measured or bounded in the bench output.
Pass = projection inside the owner-approved window **and**
peak RSS ≤ 4096 MiB. Model reference only (210 §5 / 296 §2):
untiled ≈2.8 h / 51 min / 17 min / 5 min and tiled ≈1.5 h /
27 min / 9 min / 3 min at 0.3 / 1 / 3 / 10 M steps/s aggregate.
If the projection exceeds the window: stop, re-plan (more
threads, larger m, headline-only F = 66 scope) as a new declared
decision — do not silently start a multi-day run, and do not
expand scope post hoc if the bench is fast (more placements,
40-char extracts, controls): scope was fixed pre-run so the
null's meaning is exact; expansions are Run B/C or follow-on
declared runs. Thread count 6 matches the owner PC's physical
cores (Ryzen 5 PRO 5650G, 6C/12T, ~6.7 GiB usable RAM, programme
records); the 4096 MiB cap leaves OS/regeneration headroom.

**Resume:** step 4 command with `--resume` appended. Checkpoint
(counts/indices only, atomic writes at least every 60 s of
progress) must make completed + resumed sum exactly to planned,
or the run is reported incomplete, never null.

**Exit codes, frozen:** `0` = completed null (all 8 placements,
all 169 fragments, completed = planned in the declared unit);
`2` = `HIT` or `RELATION_HIT` (bare token, counts only, stop
immediately); `3` = precondition failure (census mismatch,
self-test failure, RSS cap, checkpoint inconsistency, flag
rejected — no search, or aborted before completion); `4` =
interrupted with valid checkpoint (resumable, no verdict). `5` =
internal error; `1` reserved, never emitted deliberately.
Canonical table: seat 435 §2 (2026-12-12 amendment).

**Run record reported back — exactly these fields, nothing else
leaves the owner PC:** commit, variant (tiled/untiled), scope,
placements, F asserted (1586/66/169), baby entries per placement,
planned vs completed steps with unit, collisions by class
(hit/relation/filtered counts), elapsed seconds, peak RSS MiB,
exit code, verdict token. Tier/fragment identity of any hit is
not reported. On exit 2: stop, verify locally against pubkey +
derived address, report token + counts only; the key is never
committed, printed, logged, or pasted into chat.

**Abort rules, fixed in advance:** census mismatch → stop,
reconcile generation in CI, never adjust `--expect-*` to make
the run start; self-test failure → solver bug, session over, no
puzzle inference; bench over window/RSS → re-plan decision, no
partial-scope improvisation; interruption without resume →
counts are lower bounds, no closure claim.

## 6. Reading rules + weight discipline (pre-registered)

- **`HIT` / `RELATION_HIT` (exit 2):** puzzle solved (relation =
  negated key, one negation from the scalar). Decisive regardless
  of controls, tier, or variant. Token + counts only.
- **Completed null (exit 0, completed = planned):** all 169 grand
  (hence all 66 headline) extracts dead as scalar-zone 36-char
  WIF fragments at every placement p = 2..9; mask-frame claim 3
  closes for the admitted middles. Quoted with exactly those
  counts and no wider: it says nothing about the grey-map
  hypothesis itself, preimage forms, 40-char extracts,
  prefix/suffix/tail placements, deferred R3–R6 rows, or
  undeclared configs. Null strength is identical tiled or
  untiled; a tiled null without G7 re-proof is weaker than an
  untiled null with batch-21 evidence — correctness evidence, not
  speed, is the currency (agent-296 §3).
- **Incomplete / aborted / census mismatch:** no verdict; resume
  or reconcile. A partial null closes only the
  placements/fragments the checkpoint proves completed, reported
  with those exact counts.
- **Weights:** no Batch 32 outcome moves K/P/N. Readiness,
  pricing, packs, and synthetic proofs are not evidence about
  the puzzle; K 6.4 / P 5.5 / N 88.1 carry forward **verbatim**,
  no Δ table, no capped null update — a readiness batch is not a
  null enumeration and earns no null update. Only the owner run
  itself (hit, or completed null read through the programme's
  flip discipline in its own batch) or a parameter-bearing author
  answer can move weights, and neither is a Batch 32 event.
- Grey (demoted), generator (CLOSED, provenance-only), zoo
  (ENC-NULL-AS-ENUMERATED), and algebra (ALG-CONDITIONAL-ONLY,
  no interval) states carry forward verbatim; Batch 32 fires no
  trigger for any of them and must not be quoted as reviving one.

## 7. Coordinator close checklist

**Batch README must record, before any verdict sentence:** actual
seats ran `__/10` and cumulative count (planned ≠ ran); CI run
id + verdict verified at job level ("still running" said plainly
while running; no local builds/tests as evidence); candidates
checked 0 / hits 0 for Batch 32 itself (any real checking belongs
to the owner session and is counted there); 312 variant decision
in one line; per-seat sub-verdicts 311–319; the §3 gate table
with PASS/OPEN/FAIL + artefact per gate; the one verdict state
(§4); Run A status one line (§0 form, gate states current);
"weights carry verbatim K 6.4 / P 5.5 / N 88.1"; Run B pack state
and Run C brief state, one line each, counts never merged into
Run A; Decisions A/B/C gate states in one line each, unchanged
by Batch 32 unless the owner changed them. Missing bookkeeping
defaults the verdict to MITM-INCONCLUSIVE, never upgrades it.

Worked examples (hypothetical, to pin §§3–4 mechanics):

| Hypothetical Batch 32 outcome | State | Why |
|---|---|---|
| Tiled solver built, 314/315/317 legs CI-green, packs landed | **MITM-READY-FOR-OWNER-SESSION** | G1–G8 + G10 PASS; only G5-PC/G9 measurement + G11 approval remain, both owner-side |
| Untiled solver built exactly as proven, self-test/negative control re-run CI-green | **MITM-READY-FOR-OWNER-SESSION** (untiled) | 312 declared frozen spec; batch-21 evidence + fresh e2e on the delivered artefact |
| Excellent 311–313/316/318/319 packs, no solver built | **MITM-NOT-READY-SOLVER-UNBUILT** | G7/G8 OPEN; packs do not average into readiness; next step is a build commission |
| Solver built, negative control completes 98% of planned centres | **MITM-NOT-READY-GATE-FAILED** | Completed ≠ planned voids the null path (315); solver bug, no puzzle inference |
| Solver built and green, but 312 never declared tiled vs untiled | **MITM-INCONCLUSIVE** | Planned-count unit and classification rule ambiguous; a null could be quoted at either scope |
| Run B counts contain estimated cells; Run A gates all PASS | **MITM-READY-FOR-OWNER-SESSION** with Run B pack recorded partial | Run B is not a Run A gate (§3); estimated cells are unranked rows (220 §2), named as such |
| Census anchor fails to reproduce in 311's re-evidence | **MITM-NOT-READY-GATE-FAILED**, reported immediately | G5 FAIL; reconcile generation in CI before any build or ask |

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat designed the
gate table, verdict states, and owner session spec; it searched
nothing, ran nothing locally, contacted nobody, edited no shared
file, and committed nothing.

## Next step

Coordinator: launch 311–313 first (re-evidence, variant decision,
checksum/tail spec — the build cannot start honestly before 312
declares tiled vs untiled), then the build seats 314/315/317
against the declared variant with synthetic legs wired into CI
counts-only, 316/318/319 in parallel. At close, apply §4
mechanically: exactly one verdict state, §3 gate table with
artefacts, Run A status one line. Parent: Decision B stays in
front of the owner explicitly and in parallel with A and C — if
the batch closes READY, the §5 ask is put to the owner verbatim
and unbundled; if it closes NOT-READY-SOLVER-UNBUILT, the ask
that goes to the owner is a build commission with the gate table
attached, not a session; either way, readiness prose must never
be presented as the run.
