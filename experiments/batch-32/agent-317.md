# Seat 317 — Checkpoint/resume + sealed-hit protocol re-verification

**Status: NOT SOLVED. Candidates checked: 0. Hits: 0.** Desk +
synthetic-logic seat only: no local run, no oracle, no author
contact, no shared file touched. Script:
`tools/ci/check_317_mitm.py`, pure stdlib, synthetic shard-level
logic only, cap 20,000 checks, counts only, **not run locally — CI
is the judge** (coordinator wires it; counts quoted only after CI).

Sources: seat 209 (protocol spec), seat 210 §3–§4 (frozen command
spec), seat 201/204 (tiling), seat 282/289 (checksum gate, negation
tiling), `tools/ci/harness.py` as it stands, batch-21 README,
`agents/ROSTER4.md` batch-32 line for this seat.

## Verdict up front

Seat 209's protocol **stands** — shard-based at-least-once
checkpointing, atomic double-buffered writes, manifest-bound
fail-closed resume, pre-proven sealed-hit destination, bare-token
reporting. Nothing in batches 22–31 weakens it; one precondition has
since landed (relation reporting in the harness). But re-verification
against the *current* record finds **three inconsistencies that must
be resolved before seat 320 freezes the owner session**, plus two
amendments forced by seats 282/289. None is a protocol flaw; all are
spec-drift between seats written in parallel. Until they are
resolved, the protocol is **verified as design + synthetic logic
(CI-pending), not as a solver**: no `mitm36` solver source exists in
the repo (grep: only agent-210 and agent-296 mention it), so every
clause below is still an acceptance contract on a future binary,
exactly as seat 210 §2 framed it.

## 1. Clause-by-clause re-verification vs current record

| Seat-209 clause | State at seat 317 | Evidence |
|---|---|---|
| Relation hit reported bare, exit 2, never discarded (§1, §4.2) | **Landed in harness**; still owed in PC solver | `harness.py`: `classify_point` hit/relation, `HitFound(kind)`, bare `RELATION_HIT` + exit 2, synthetic self-test (k=1 hit, k=N−1 relation). Batch-21 CI green (run 48925898510) incl. seat 202 |
| Scope chosen pre-run; no silent tier extension (§1) | **Decided**: grand union F=169, tier-1+2 F=66 asserted separately | Seat 210 verdict; census F=169 stands (seat 311 re-evidences) |
| Shard = checkpoint unit; complete only after full scan + filtering; in-flight redone whole (§2, §3.3) | Stands; synthetic leg B | `check_317_mitm.py` leg B: out-of-order completion, crash abandons in-flight, resume scans each incomplete shard once, completed exactly once, totals reconcile exactly, replay does not double-count |
| Atomic double-buffered checkpoint, payload hash, fallback one generation, both-corrupt = restart zero (§3.2) | Stands; synthetic leg C | Leg C: torn newest slot → previous generation; both corrupt → restart; both paths reconcile to exact planned total |
| Manifest-bound resume, fail closed, checkpoint untouched on refusal (§3.3) | Stands; synthetic legs A+D | Leg A: manifest hash binds scope/F/placements/baby-log2/solver/tiling. Leg D: each tamper refused, checkpoint bytes unchanged; valid-hash-but-lying counts refused, not repaired; terminal states not resumable |
| Null only on full bitmap + exact step reconciliation (§3.6) | Stands | Legs B/C assert `steps_done == expected` exactly, never approximately; the 2^31.514 sizing figure remains inadmissible as an audit total (209 §2) |
| Sealed destination proven on synthetic before real run; 0700 dir / 0600 files, outside repo (§1, §4.1) | Stands; synthetic leg E | Leg E: preflight gate, seal round-trip at 0600, checkpoint/report contain no sealed material and no hit shard/fragment field |
| Hit: stop, verify twice (pubkey + derived address), seal, bare token, exit 2; seal failure holds in memory, never prints (§4.2) | Stands; synthetic leg E (logic only) | Leg E: HIT and RELATION_HIT tokens, seal-failure hold with no token emitted. Double derivation itself is solver-side, unproven until the binary exists |
| No key/fragment/index/offset in any log, checkpoint, commit, chat (§4.3); law 4 | Stands, unweakened | README law 4 unchanged; leg E greps checkpoint + report strings for material (synthetic-run audit, per 209 §5.7) |
| Baby table rebuilt/verified per resume, never trusted (§2) | Stands, untested | No solver, no table artefact; remains a §5 gate for the owner-PC self-test (seat 314/316 territory) |

## 2. Three inconsistencies to resolve before seat 320 freezes

1. **Exit-code collision (blocking).** Seat 209 §3.5: `3` = paused/
   interrupted resumable, `4` = resume refused. Seat 210 §4 (declared
   frozen): `3` = precondition failure, `4` = interrupted with valid
   checkpoint. The same events carry opposite codes in the two specs
   the owner would run from. An owner (or coordinator script) reading
   exit 3 cannot tell "resume me" from "never started". **Recommendation:
   adopt one table at seat 320 and amend the other seat's reading
   rules.** The 209 table is finer (refusal ≠ pause ≠ precondition);
   if 210's is kept for command-spec stability, precondition failure
   needs its own code (5 is free in 210, taken by 209-internal).
   `check_317_mitm.py` asserts the 209 table and says so in its
   docstring — if 320 picks 210's, the script's `EXIT` dict is the
   one-line change, made before CI wiring, not after a real run.
2. **Checkpoint location/shape drift.** Seat 209: run directory
   outside repo, 0700, double-buffered A/B slots. Seat 210 §4:
   `--checkpoint ~/mitm36-grand.ckpt` — a single file in the home
   directory, cadence "at least every 60 s". A home-directory file is
   exactly what backup/sync sweeps and `git add -A` accidents reach,
   and a single slot has no fallback generation. **Recommendation:
   210's flag becomes `--run-dir` (0700, outside repo) holding both
   slots + sealed file; cadence is per-shard-completion (209 §3.2),
   with 60 s as an upper bound on uncheckpointed *time*, not the
   mechanism.** Flag-name change is a declared deviation from 210 §4,
   recorded at 320, not improvised on the owner PC.
3. **Pause policy left open.** Seat 209 §3.4 allows either
   abandon-in-flight or finish-in-flight on SIGINT, "either is
   correct if consistent" — but consistency must be a property of
   the binary, not a per-run owner choice, or the run record cannot
   state what a pause cost. **Recommendation: freeze
   abandon-in-flight** (simpler, matches crash semantics exactly, so
   pause and crash share one tested path — leg B). Finish-in-flight
   would need its own synthetic leg for no coverage gain.

## 3. Amendments forced by later seats

- **Negation tiling (seat 289, seat 312 decides).** If adopted, the
  giant side halves and "giant steps" stops being the audit unit:
  the manifest must bind tiling mode (leg A already asserts this),
  the shard plan must count *centres*, and `expected_steps` must be
  the centre total from the solver's own ceilings. Classification is
  unchanged — a minus-branch recovery is still verified by full
  pubkey + address and reported by parity (`HIT`/`RELATION_HIT`) —
  but the run record must not describe minus-branch coverage as
  "relation searching"; it is ordinary coverage of the same union.
  Switching tiling mid-run is a manifest mismatch = new `run_id`
  (209 §3.3), never a resume.
- **Checksum/tail gate (seats 205/282, seat 313 integrates).** Any
  pre-filter that can reject a fragment-placement before search
  changes what a null closes, so the gate version belongs in the
  manifest (solver-version field covers it only if the version
  string actually changes — seat 320 should require that explicitly)
  and the null report (§3.6 counts) gains a `gate_rejected` count.
  A gate rejection is not a scanned shard and must never be marked
  complete in the bitmap; it is a separate, separately reconciled
  total, or the bitmap-full claim becomes false.

## 4. What this seat does not prove

The synthetic script proves the *logic* of checkpoint/resume/sealing
at abstract shard level (48 uneven shards, exact sums). It does not
prove: a real solver implements it; kill/resume under SIGKILL/power
loss on the owner PC (209 §5.4 — filesystem fsync behaviour is
machine-specific); baby-table rebuild verification; seal encryption
to an owner key (leg E seals plaintext 0600 in a temp dir — the
acceptable floor of 209 §4.1, not the preferred encrypted form);
or performance. Those remain owner-PC self-test gates (seats
314–316, 320) before any real fragment is searched. No real
candidate was constructed or checked here.

## Candidates checked / Hits / Verdict

Candidates checked: **0**. Hits: **0**. **NOT SOLVED.**
Seat 209's checkpoint/resume + sealed-hit protocol is re-verified
against the current record and stands: at-least-once shards, atomic
double-buffered counts-only checkpoints, manifest-bound fail-closed
resume, exact-total null, pre-proven seal, bare-token hit handling,
relation hits as solves (harness leg landed, batch-21 CI green).
Synthetic logic proof written (`check_317_mitm.py`, legs A–E,
CI-pending, not run locally). **Not yet freezable as an owner
session** until seat 320 resolves: (1) the 209-vs-210 exit-code
collision, (2) checkpoint path/shape (`--run-dir` A/B vs single
home file), (3) frozen pause policy (recommend abandon-in-flight);
and records the tiling-mode + checksum-gate manifest amendments.
No solver binary exists yet, so all of this remains an acceptance
contract, not a verified implementation.

## Next step

Seat 320: pick the exit-code table, freeze `--run-dir` + pause
policy, bind tiling/gate into the manifest spec, and wire
`check_317_mitm.py` into batch-32 CI (amending its `EXIT` dict first
if 210's table wins). Owner-PC `--self-test` must then re-prove
legs B–E against the real binary (SIGKILL, corrupt slot, tamper,
seal) before the real run — synthetic CI green alone does not open
the gate.
