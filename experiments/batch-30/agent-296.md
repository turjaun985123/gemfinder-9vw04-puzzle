# Agent 296 — MITM readiness final gate, re-evidenced with negation tiling

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthesis/gate only. No local run, no candidate/fragment/scalar
constructed or oracle-checked, no author contact, no shared-file
edit, no commit. **This seat does not authorise an owner-PC run** —
that remains the owner's separate decision (agent-210 §3).

Sources read: batch-21…29 READMEs, agent-210 (frozen readiness
verdict + owner-PC spec), agent-220 (ranked tiers R0–R6, rules
D1–D8), agent-289 (negation tiling), `agents/ROSTER3.md` batch-30
seat list. Repo state inspected read-only at HEAD `cf6542b`
(batch-29 CI verdict commit).

## Verdict up front

**Design: READY and now cheaper. Real run: still NO-GO.**
Since agent-210 froze the spec, three things changed in evidence
and one did not:

1. The untiled solver design is no longer merely designed — it is
   **CI-proven on synthetic fragments** (batch 21, run
   `48925898510` GREEN).
2. The census anchor **reproduced** in batch-22 CI
   (`48926232343` GREEN): F = 169 real vs controls
   202/254/267/228 — background, not signal, exactly as
   pre-registered.
3. Agent-289's **negation-symmetric diagonal tiling is CI-proven
   at toy scale** (batch 29, run `48931520740` GREEN, 4,518
   synthetic checks) and halves the giant side:
   `2^31.514 → ≈2^30.60` at baby `m = 2^24`, optimum total
   `2^30.257 → 2^29.757`. It is optimal among cover-by-translates
   schemes (289 §2 bound), so no further split-scalar variant
   should be waited for.
4. What did **not** change: **no compiled solver exists in the
   repo.** `mitm36` appears only in agent-210's spec; `tools/ci/`
   holds synthetic proof scripts (`check_201…208`, `check_289`),
   not a deliverable binary/script implementing the §4 flag
   contract, and tiling is not integrated into any end-to-end
   pipeline. Batches 23–28 add no fragment fuel and do not close
   or demote the lane (grey residual null, generator CLOSED,
   key-first K-STRAINED, puzzle-first P-STRAINED, surface-null
   with prize unmoved, encoding ENC-NULL); batch 29 is
   ALG-CONDITIONAL-ONLY with no interval derived. The MITM union
   remains the cheapest decisive test, at unchanged (background)
   prior — its value is closure, not expected hit probability.

Because the solver must be built from scratch either way, build
**one** variant, once: the tiled solver, with its synthetic
end-to-end re-proof. Building the untiled solver first and
patching tiling in afterwards would spend the decisive null's
correctness budget twice. (Running untiled exactly as proven
remains legitimate if the owner prefers zero re-proof — the
runtime was already single-session — but that is an owner/
coordinator choice, not this seat's authorisation.)

## 1. Gate table (agent-210 §3, re-evidenced)

| # | Gate | State | Evidence |
|---|---|---|---|
| G1 | Lane sized, scope frozen | **PASS** | F = 169 grand / 66 headline, p = 2..9, M ≈ 2^45.113 (210 §1); R0 frozen, expansion separate (220 §4) |
| G2 | Synthetic recovery, untiled | **PASS (CI)** | Batch 21 GREEN `48925898510`: 201:10657, 203:16409, 204:1318, 205:14279, 206:15670, 208:11895 synthetic; real candidates 0 |
| G3 | Negative control (wrong fragment → null, counts complete) | **PASS (CI, untiled)** | Seat 208, 11,895 checks in batch-21 CI |
| G4 | `RELATION_HIT` harness fix + self-test | **PASS (harness)** | Seat 202 (3 checks, batch-21 CI); `classify_point` present in `tools/ci/harness.py`. Solver-side wording must change under tiling — see §2 |
| G5 | Census regeneration asserted | **PASS in CI / OPEN on owner PC** | Batch-22 CI reproduced F = 169 anchor vs controls 202/254/267/228; `--census-only` preflight (1586/66/169, truncated 0) cannot run until a solver exists |
| G6 | Tiling coverage + recovery | **PASS at toy scale (CI)** | Seat 289 legs A/B/D/E, 4,518 synthetic checks, batch-29 CI GREEN `48931520740`: 64×36 rectangle, inclusive baby 17×10 = 170, 10 centres, minus/plus/top/bottom/boundary-column/corner recovery, decoy null |
| G7 | Tiling integrated: solver + e2e (206 shape) + negative control (208 shape) + checkpoint totals (209) | **OPEN** | No solver in repo; 206/208/209 evidence is for the untiled rectangle and does not transfer automatically — centre enumeration, planned counts, and classification rule all change (§2) |
| G8 | Compiled giant loop, flag contract, exit codes 0/2/3/4 | **OPEN** | Spec frozen (210 §4); no deliverable implements it. Pure-Python giant loop remains unacceptable (210 §2) |
| G9 | Benchmark + RSS gate on owner PC | **OPEN** | Seat 207 is a model (0 oracle); `--bench` measurement, 4096 MiB cap, `--threads 6` honoured-or-rejected-loudly all await the built solver |
| G10 | Hit-handling protocol | **PASS as design / OPEN as implementation** | Seat 209 design + 210 §3/§6: counts-only, key never printed/committed/logged, private checkpoint dir. Must be embodied in the solver, not just prose |
| G11 | Owner approval for the PC run | **OPEN — not granted here** | Scope, placements, reading rules stated in advance (210 §6, §3 below); author contact is not a prerequisite and none is made |

No gate failed; G7–G9 and G11 are simply unbuilt/undecided.
That is precisely the state in which a null would close nothing
if run anyway (210 verdict), so NO-GO stands until they close.

## 2. Tiling amendment to the frozen spec (deltas only)

Everything not listed here is unchanged from agent-210 §4/§6 and
agent-220 R0: same grand union, same `--expect-*` counts
(1586/66/169), same placements p = 2..9, same exit codes, same
counts-only reporting, controls not searched, R1/R1b/R2
expansion only after R0 completes and never merged into its
counts.

- **Baby set:** inclusive grid `{i0·D + j0 : 0 ≤ i0 ≤ U,
  0 ≤ j0 ≤ V}`, size `(U+1)(V+1) ≈ m` — the boundary row/column
  is load-bearing (289 §1); a half-open baby set silently loses
  the reflected block's edge and voids the null.
- **Giant side:** diagonal centres pairing SW/NE blocks, plus
  top-row (minus-only) and bottom-row (plus-only) streams;
  centre ratio `½(1 + 1/C)`, C = W/V. Per-placement V as priced
  by 289: V = 4 where W allows (p = 8: C = 29, ratio 0.517),
  p = 9 materially off ½ (V = 1, C = 2, ratio 0.75), p = 2
  U-capped (U ≈ 8, baby factor 1.125). Blended giant
  ≈ `2^30.60` at m = 2^24; baby builds ≈ `2^27.3` total.
- **Planned-count accounting:** exit 0 requires completed =
  planned **centre** count as printed by the solver's exact
  integer accounting — the old `2^31.514` figure must not appear
  in the run record for a tiled run. Checkpoint stores centre
  indices/counts only; completed + resumed must sum exactly to
  planned, else incomplete, never null (210 §4, unchanged rule,
  new unit).
- **Classification:** sign no longer decides. Verified +
  in-rectangle ⇒ `HIT`; verified + out-of-rectangle ⇒
  `RELATION_HIT`; both signs range-checked and full-WIF filtered
  (fragment at placement, checksum, compressed pubkey, derived
  address) before either token prints (289 §1, 210 §1).
- **Self-test must re-prove, counts-only:** planted recovery in
  minus-branch, plus-branch, top-row, bottom-row,
  boundary-column, and corner positions (289 leg B cases) at
  p = 2, 5, 8, 9; wrong-fragment null with completed = planned;
  out-of-rectangle relation classified `RELATION_HIT`. This is
  the G7 evidence; toy-scale leg B alone does not discharge it.
- **Runtime model (arithmetic on 210 §5 rates, not a
  measurement):** giant ≈ 1.63×10^9 centres ⇒ ≈1.5 h at
  0.3 M/s, ≈27 min at 1 M/s, ≈9 min at 3 M/s, ≈3 min at
  10 M/s. Still plan a half-day window, checkpoint anyway; the
  `--bench` gate (G9), not this table, decides on the day. Do
  not expand scope post hoc if the bench is fast (210 §5).

## 3. Reading rules (unchanged, restated for the final gate)

- `HIT` / `RELATION_HIT` (exit 2): solved; token + counts only
  leave the machine; tier/fragment identity not reported.
- Completed null (exit 0, completed = planned centres): all 169
  grand (hence 66 headline) extracts dead as scalar-zone 36-char
  WIF fragments at p = 2..9; mask-frame claim 3 closes for the
  admitted middles. Says nothing about the grey-map hypothesis
  itself, preimage forms, 40-char extracts, prefix/suffix
  placements, deferred R3–R6 rows, or undeclared configs.
- Incomplete/aborted/census mismatch: no verdict; never adjust
  `--expect-*` on the owner PC to make the run start.
- A null's strength is identical tiled or untiled — tiling
  changes cost, not scope (289 verdict). Conversely, a tiled
  null without G7 re-proof is weaker than an untiled null with
  batch-21 evidence: correctness evidence, not speed, is the
  currency here.

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. All counts
quoted are CI-recorded synthetic/census counts from the batch
READMEs; nothing was run in this seat.

## Next step (exact, for coordinator/owner — not authorised here)

1. Coordinator: commission the compiled tiled solver to the
   §2-amended spec (or record an explicit decision to build
   untiled as proven); wire its synthetic e2e + negative control
   + classification self-test into CI, counts only, and record
   per-leg counts on green. That closes G7/G8/G10.
2. Owner, only if they choose: run census-only, self-test, and
   bench preflights (210 §4 steps 1–3 as amended); if the bench
   projects inside one approved session under the RSS cap, the
   owner may approve the R0 run (G11) — a decision this seat
   neither makes nor pre-empts.
3. Until then the correct programme state is: **lane sized
   (F = 169/66), untiled design CI-proven, tiling CI-proven at
   toy scale and optimal, solver unbuilt, run NO-GO.**
