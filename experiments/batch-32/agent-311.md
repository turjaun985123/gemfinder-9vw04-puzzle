# Agent 311 — Seat-210 §3 gate re-evidence vs artefacts

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Artefact audit only: no local run, no script executed, no
candidate/fragment/scalar constructed or oracle-checked, no author
contact, no shared-file edit, no commit. **This seat does not
authorise an owner-PC run** — that remains the owner's separate
decision (agent-210 §3, agent-296 G11).

Assignment: ROSTER4 batch 32, seat 311 — "Seat-210 §3 gate
re-evidence vs artefacts (CI commit, RELATION_HIT fix, census
assertion F = 169)". Sources read: `agents/ROSTER4.md` (batch-32
seats 311–320; seat 320 is the synthesis this feeds),
`experiments/batch-21/agent-210.md` (§§2–6 frozen spec),
`experiments/batch-30/agent-296.md` (gate table G1–G11 + tiling
amendment), batch READMEs 20, 21, 22, 29, 30, 31, agents 199, 201,
202, 204, 205, 206, 208, 209, 219, and the artefacts themselves:
`tools/ci/harness.py`, `tools/ci/check_202_relation.py`,
`tools/ci/check_196_synth.py`, `tools/ci/check_219_dedupe.py`,
`.github/workflows/verify.yml`, and the `tools/` listing.
Programme state entering: 310 seats ran, hits 0 (batch-31 README,
CI `48931955339` GREEN, INTAKE-NOT-LANDED); nothing in batch 31
moves any MITM gate.

## Verdict up front

**Design: READY. Real run: still NO-GO — and two of agent-296's
"PASS" grades are weaker against the artefacts than its table
states.** Re-evidencing each agent-210 §3 prerequisite against
files that exist today (not against prose about them):

1. The census anchor F = 169 is real and was asserted in CI — but
   the assertion lives in `check_219_dedupe.py` (batch 22), not in
   `check_196_synth.py`, which only prints counts; and neither
   script is wired into the current workflow, so a push of HEAD
   today re-asserts nothing.
2. The `RELATION_HIT` fix is present in `harness.py` exactly as
   agent-199 §2 specified, with its self-test script present —
   harness-side PASS; solver-side there is no solver to contain it.
3. Batch-21 CI green is transcribed in the README with per-seat
   counts, but **no commit hash is recorded there**, so agent-210
   §3's "exact commit the owner PC checks out" is still unpinned
   in the artefacts read; and the synthetic proofs, while green,
   do not cover everything agent-210 §2 demanded (edge placements
   p = 2 and p = 9 planted recovery were never evidenced).
4. Everything agent-296 marked OPEN is still open: no compiled
   `mitm36` artefact exists in `tools/` (only `verify.py` and
   `tools/ci/check_*.py` synthetic scripts), so census-only
   preflight, solver self-test, benchmark/RSS gate, checkpoint
   implementation, and owner approval are all unevidenced.

No gate has regressed; none of the open gates has closed since
agent-296. Batch 32's job (seats 312–320) is unchanged.

## 1. Gate-by-gate re-evidence (agent-210 §3 order)

| # | 210 §3 prerequisite | Artefact evidence today | Grade |
|---|---|---|---|
| 1 | Batch-21 CI green on exact commit, per-seat counts, incl. 201/206 synthetic recovery + 208 negative control | Batch-21 README: first run `48925855755` RED (seat-204 assert), fix, run `48925898510` GREEN; counts 201:10657, 202:3, 203:16409, 204:1318, 205:14279, 206:15670, 207:0, 208:11895; real candidates 0. Scripts `check_201…208` all present in `tools/ci/`. **But:** README names no commit; current `verify.yml` runs only oracle/data tests + a file census (steps removed after green, per README), so HEAD does not re-run any of it | **PASS as transcribed record / OPEN as pinned commit** |
| 2 | `RELATION_HIT` fix landed + self-test green, harness and solver | `harness.py` contains all of agent-199 §2 items 1–8: `relation_hits` counter, `classify_point`/`classify_scalar`, deprecated `is_hit_scalar`, `HitFound(kind)`, `_record_hit`, both call sites (`check_scalar`, `scan_range`) classifying, `run()` bare `RELATION_HIT` + exit 2, synthetic self-test (1→hit, N−1→relation, 2→none). `check_202_relation.py` present: 6 synthetic cases (2/2/2) over two targets + plumbing + small-cap run. No solver exists to carry the solver-side half. Agent-199 item 9 (pre-harness direct-compare scripts) still unevidenced — agent-202 left it open | **PASS (harness) / OPEN (solver)** |
| 3 | Census regeneration asserted: distinct 1586, tier-1+2 F = 66, grand F = 169, truncated 0 | Origin: batch-20 README, commit `7938071`, run `48837408523` GREEN, admitted 7,934, truncated 0, tier12 66/746, grand 169/1586, controls 202/254/267/228. `check_196_synth.py` reconstructs tiers 1–3 from seat scripts and **prints** these counts but asserts none of them. The assertion artefact is `check_219_dedupe.py`: `ANCHORS` tier1 (624,50), tier2 (122,16), tier12 (746,66), grand (1586,169) + `truncated_total == 0`, asserted after printing; batch-22 CI `48926232343` GREEN reproduced the anchor (README). Owner-PC `--census-only` preflight: cannot run, no solver | **PASS in CI (batch 22) / OPEN on owner PC** |
| 4 | Solver self-test green on owner PC (planted p = 2,5,8,9; wrong-fragment null; relation classified) | No solver artefact. CI synthetic legs are narrower than 210 §2's acceptance table: 201 proved L=40 p=5, L=36 p=8 windowed, L=41 p=4 union (+ pricing asserts p=2..9) — **not** planted recovery at edge placements p=2/p=9; 206 proved reduced p=3/p=4 + relation + negative + real-geometry p=8 assertions; 208 proved scaled-rectangle nulls, not a full-F union. Green, but reduced/toy scale and missing the edge placements 210 named | **OPEN** (partial CI evidence only) |
| 5 | Benchmark gate: measured rate + RSS project inside session, ≤4096 MiB, m = 2^24 | Seat 207 is a model (0 oracle, batch-21 README). No `--bench` artefact exists to measure | **OPEN** |
| 6 | Owner approval for the PC run, scope/placements/reading rules stated in advance | Scope (grand F=169, p=2..9) and reading rules frozen in 210 §§1/6, tiling deltas in 296 §2. No approval recorded in any artefact read; batch-31 intake (not landed) does not supply it | **OPEN — not granted here** |
| 7 | Hit-handling ready: private dir, counts-only logs, stop/verify/report token+counts | Design present (agent-209 protocol + 210 §§3/6). Implementation absent (no solver). One unreconciled conflict: exit codes — 209 §3.5 uses 3=paused/resumable, 4=resume-refused; 210 §4 froze 3=precondition failure, 4=interrupted/resumable. Seat 317 must pick one table before any solver is built to either | **PASS as design / OPEN as implementation** |

## 2. Discrepancies the re-evidence surfaced

- **Counting convention, seat 202.** Batch-21 README records
  `202:3`; agent-202 records 9 synthetic scalars (6 classification
  cases + 3 small-cap run), and `check_202_relation.py` as read
  performs both. The README figure matches neither the case count
  (6) nor the scalar count (9) as stated. Immaterial to the gate
  (the script's assertions are the evidence), but seat 320's gate
  table should quote the script, not the README count, for 202.
- **Census assertion location.** Anyone re-running
  `check_196_synth.py` alone gets printed counts and a green exit
  even if F drifted — the regression assertion is only in
  `check_219_dedupe.py`. The batch-32 solver spec (seats 313/314)
  and any CI re-wiring must include 219's anchors (or embed them),
  not 196 alone. Note also `--expect-distinct 1586` in 210 §4 is
  the **real grand-union distinct** count, not total admitted
  objects (7,934 across real + controls); the solver's census-only
  output must say which it prints, or a correct regeneration will
  look like a mismatch.
- **Workflow evidence decay.** Current `verify.yml` (oracle/data
  tests + file census + `grep -R "HIT"`) re-runs none of the
  batch-21/22/29 legs; their verdicts rest on transcribed run IDs
  in READMEs, exactly the limitation agent-199 §1.3 recorded.
  This is not a regression — steps-removed-after-green is the
  programme pattern — but it means "CI-proven" for gates 1–3 is a
  historical record, and batch 32's re-proofs (seats 313–315)
  must be wired into CI afresh to count as current evidence.
- **Tiling does not inherit untiled evidence.** Agent-296 §2
  already states this; re-confirmed against artefacts:
  `check_289_alg.py` exists and batch-29 CI `48931520740` GREEN
  records 4,518 synthetic checks, but no artefact integrates
  tiling into an end-to-end pipeline, and the harness parity rule
  (gate 2) is not the tiled classification rule (in-rectangle ⇒
  HIT, out-of-rectangle ⇒ RELATION_HIT, both signs verified).
  Seats 312/314/315 own that re-proof; until then the tiled
  variant's gate state is strictly weaker than the untiled one's.
- **204/205 corrections stand and do not disturb 210's sizing.**
  Agent-204 (R is stream count, not op factor; p ≤ 12 unchanged)
  and agent-205 (p=2..9 attainability proven, tail gate p=10..16)
  are consistent with the frozen scope; planned-count accounting
  for the solver must still use exact integer ceilings, not the
  `2^31.514` approximation (209 §2, 296 §2).

## 3. What batch 32 must close (for seat 320's gate table)

1. Seat 312: tiling re-freeze decision recorded (build tiled once,
   per 296, or untiled as proven) — gates 4/5 evidence differs by
   variant.
2. Seats 313–315: checksum/tail gate, planted recovery (including
   the missing p=2/p=9 edge placements and, if tiled, 289's
   branch/boundary/corner cases), and wrong-fragment null,
   re-proven in CI at the re-frozen spec, counts only, with
   `check_219` census anchors wired in the same round.
3. Seat 316: benchmark protocol that produces a measured rate and
   peak RSS on the owner PC; model numbers (210 §5, 296 §2) do
   not discharge gate 5.
4. Seat 317: checkpoint/sealed-hit protocol re-verified with the
   209-vs-210 exit-code conflict resolved to one frozen table.
5. Seat 320: gate table quoting artefacts (script + run ID), the
   exact commit to check out named explicitly (closing gate 1's
   open half), and Run A status in one line. Owner approval
   (gate 6) remains the owner's; no batch-32 seat grants it.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. All counts
quoted are transcribed CI records from batch READMEs; nothing was
run in this seat.

## Next step

Coordinator: proceed with seats 312–319 against §3 above; seat 320
synthesises the gate table from artefacts, not summaries. Until
gates 4–6 close with a built solver, a measured benchmark, and
explicit owner approval, the correct programme state remains:
**lane sized (F = 169 grand / 66 headline, census anchor asserted
in batch-22 CI), harness RELATION_HIT fix landed, untiled design
CI-proven at reduced scale, tiling CI-proven at toy scale, solver
unbuilt, run NO-GO.**
