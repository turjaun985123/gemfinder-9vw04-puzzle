# Agent 209 — Checkpoint/resume + hit-handling protocol for the owner-PC union MITM run

> Amendment (2026-12-12, seat 435): exit-code numerals in this file
> are superseded by seat 435 §2 (seat 210 table + 5 internal,
> 1 reserved): 3 = precondition/refused, 4 = paused-resumable.
> Numerals below are corrected in place; protocol substance is
> unchanged.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Analysis only: no script, no local run, no candidate constructed,
checked, or printed. This seat writes only this file. No commit, no
push, nobody contacted.

Sources: README laws; agent-198 (decision pack v2, §2C/§2E/§6);
agent-199 (reproducibility audit, §2 harness parity fix); agent-190
(lane design §2, pricing §1); agent-196 (census design, cost
function §3, prerequisites §4); batch-20 README (census result).

## Verdict up front

The owner-PC run is long enough to be interrupted (batch-20 census:
`F_clean` real = 66 tier-1+2 headline / 169 grand union; baby table
`2^24`; giant steps `2^30.157` tier-1+2 / `2^31.514` grand over
placements `p = 2..9`) and its only valuable output is the one thing
that must never be printed or committed (README law 4). Those two
facts, not raw speed, dictate the design:

1. **Checkpointing is shard-based, at-least-once, fail-closed.**
   Work is partitioned once, at start, into fixed deterministic
   shards. A shard is recorded complete only after it is fully
   scanned and every collision in it filtered. A crash redoes
   in-flight shards whole; it can waste time, it can never skip
   space. Any doubt about a checkpoint — torn write, checksum
   failure, manifest mismatch — means redo or restart, never guess
   progress. A null is claimable only from a full shard bitmap with
   exact count reconciliation.
2. **Hit handling is decided before the run starts, not improvised
   at 3 a.m.** The solver refuses to start the real run until a
   sealed-hit destination outside the repo is configured and proven
   on a synthetic hit. On a verified hit (or relation hit) all
   workers stop, the key material goes only into that sealed file,
   and stdout/chat/repo receive a bare token (`HIT` /
   `RELATION_HIT`) plus counts. No scalar, WIF, fragment string,
   fragment index, shard id, or offset is ever printed, logged,
   checkpointed, or committed.
3. **Resume correctness rests on a frozen manifest.** Scope
   (tier-1+2 `F = 66` vs grand `F = 169`), placements, baby-table
   size, solver version, and the ordered clean-extract list are
   hashed into a manifest at start. Resume regenerates the list and
   must reproduce the identical manifest hash, or it refuses.
   Changing any parameter is a new run with a new `run_id`, never a
   resumed one.

## 1. Scope and preconditions (gates before any real run)

This protocol covers exactly the seat-190/196 lane: all real
Base58-clean 36-char extracts in the chosen census scope × 8
placements `p ∈ {2,…,9}`, shared baby table `m = 2^24`, controls
not searched. It does not cover prefix/suffix placements, 40-char
extracts, or any undeclared config; a null closes exactly the
censused set at `p = 2..9` and nothing wider (190 §2.4, 196 §1).

Preconditions, all mandatory, none satisfied by this seat:

- **Scope chosen and recorded before start.** Tier-1+2 (`F = 66`,
  the 190-literal headline) or grand union (`F = 169`, including
  seat-196's tier-3 extension). Running tier-1+2 to a null and then
  silently continuing into tier 3 under the same `run_id` is
  forbidden; tier 3 is either in the manifest from the start or it
  is a separate, separately reported run. (Controls passed at equal
  or higher rates in the census — a clean passer is not signal,
  198 §2C; the run is justified as bounded closure, not evidence.)
- **Seat-179/199 relation reporting landed** in the PC solver (and
  harness, per 198 §2E): an x-match without parity is a
  `RELATION_HIT` — the negated key, a complete solve after one
  negation — reported bare with exit 2, never silently counted as
  hits 0. In this lane a negated collision is a designed-possible
  outcome, so this is a correctness gate, not hygiene.
- **Synthetic proof at scale** (190 §2.5, 196 §4.1), extended by
  §5 below to cover checkpoint/resume and hit-sealing, all on
  synthetic fragments/unions only.
- **Run directory outside the repo**, owner-only permissions
  (`0700` dir, `0600` files), not in a cloud-synced folder, so no
  `git add -A`, backup sweep, or sync client can carry run artefacts
  anywhere. `.gitignore` is not a control and must not be relied on.
  Core dumps disabled (`ulimit -c 0` or equivalent); no candidate
  material in argv or environment (visible via `ps`); the extract
  list is regenerated in-process from the census configs or read
  from a `0600` file in the run directory, never passed on a
  command line. The run needs no network; offline is preferred.
- **Sealed-hit destination configured and tested** (§4.1). If it
  cannot be configured, the real run does not start.

## 2. Work decomposition: shards

- The unit of checkpointing is a **shard**: a fixed, deterministic
  slice of the giant-step space, e.g. `(placement p, fragment
  index i, giant-step block [g0, g1))` in canonical order, or the
  equivalent slice of whatever outermost loop the solver actually
  iterates. The partition is computed once at initialisation from
  the manifest (scope, `F`, placements, `m`) and frozen in the
  checkpoint header: total shard count, shard size in giant steps,
  and the exact expected giant-step total (an integer from the
  solver's own ceilings/boundary handling — not the `2^30.157` /
  `2^31.514` approximations, which size the job but cannot audit
  it).
- Shard size is a tuning choice with one constraint: small enough
  that redoing one shard after a crash is minutes, not hours;
  large enough that checkpoint writes are negligible. It is fixed
  for the life of the run; resuming with a different shard size is
  a manifest mismatch (§3.3).
- Parallelism does not change the partition. Workers claim shards
  from the frozen plan; a shard is complete only when its worker
  acknowledges full scan + collision filtering. Resuming with a
  different thread count is therefore safe and explicitly allowed.
- The baby table (`2^24` entries, ~0.5 GB at 32 B/entry, 196 §3)
  is **not** checkpointed as progress. It is either rebuilt
  deterministically on each start/resume and verified (entry count
  exact, known-answer spot checks, rolling hash over entries in
  build order recorded in the checkpoint header), or persisted as
  a separate run-directory file verified by count + hash +
  parameters before reuse. A table that fails verification is
  rebuilt, never trusted. Baby-table contents are points, not key
  material, but the file still lives only in the run directory and
  is deleted at run end (§4.4).

## 3. Checkpoint format and resume correctness

### 3.1 Format

One small JSON (or equivalent) file, counts and hashes only. It
contains no extract strings, no scalars, no offsets of any
collision, and — on a hit — no shard or fragment identifier (§4.2).
Illustrative shape; `<exact>` values come from the solver plan, not
from this seat:

```json
{
  "schema_version": 1,
  "run_id": "<random uuid, not secret>",
  "generation": 417,
  "state": "RUNNING",
  "scope": "tier12",
  "f_clean": 66,
  "placements": [2,3,4,5,6,7,8,9],
  "baby_table_log2": 24,
  "solver_version": "<name+version+source hash>",
  "manifest_sha256": "<hash of ordered clean list + scope + placements + m + target-pubkey hash>",
  "baby_table_sha256": "<rolling hash, build order>",
  "shard_plan": {"total_shards": "<exact>", "shard_giant_steps": "<exact>",
                 "expected_giant_steps_total": "<exact>"},
  "completed_shards": "<bitmap or merged ranges>",
  "counts": {"giant_steps_done": "<exact>", "raw_collisions": 0,
             "spurious_filtered": 0, "hits": 0, "relation_hits": 0},
  "updated_utc": "<timestamp, informational only>",
  "payload_sha256": "<checksum over all fields above>"
}
```

Field rules:

- `manifest_sha256` binds the run to its exact inputs. The clean
  list itself is never stored in the checkpoint; it is regenerated
  from the census configs (196 §4.3) and re-hashed on resume. The
  extracts are regenerable from public configs, so the hash is a
  fingerprint for correctness, not a secret — but it stays in the
  run directory anyway; reports state only "manifest match: yes".
- `completed_shards` is a bitmap or merged range set, **not** a
  single "next index", unless the run is strictly single-threaded
  sequential — parallel completion is out of order by design.
- `counts` are advanced only on the atomic transition of a shard
  from incomplete to complete, using that shard's own tallies.
  Replaying a shard (after crash or checkpoint fallback) must not
  double-count: a shard already marked complete is never re-added,
  and an incomplete shard's partial tallies are discarded, never
  merged.
- `generation` increases monotonically with every checkpoint write.
  Wall-clock time is informational; correctness never depends on it.
- No hostname, username, or absolute path in the checkpoint; none
  of it is needed to resume and none of it belongs in a report.

### 3.2 Writing: atomic, double-buffered

- Write to a temp file in the run directory, `fsync`, then rename
  over the target, then `fsync` the directory. A crash at any
  point leaves either the old or the new checkpoint whole, never a
  torn one that parses.
- Keep two alternating slots (A/B) with generations. On resume,
  take the highest-generation slot whose `payload_sha256`
  verifies. If the newest is corrupt, fall back to the previous
  valid generation — safe because the only consequence is redoing
  the shards completed since, which at-least-once semantics
  already permit. If both are corrupt, restart from shard zero
  under the same manifest (or a fresh `run_id`); never reconstruct
  progress from logs, timestamps, or memory.
- Checkpoint cadence: on every shard completion (or every few
  shards if shards are small), and on clean pause (§3.4). If a
  checkpoint write fails (disk full, permission), the solver
  **pauses search** and alerts rather than accumulating
  uncheckpointed progress beyond the shards already in flight —
  unbounded uncheckpointed work is how a later crash turns into an
  unverifiable "I think it got most of the way" null.

### 3.3 Resume: verify, then continue — fail closed

On every start that finds an existing checkpoint, before scanning
anything:

1. Parse and verify `payload_sha256`; select slot per §3.2.
2. Regenerate the clean-extract list for the recorded scope;
   recompute `manifest_sha256`; require exact equality, plus
   `f_clean`, placements, `baby_table_log2`, shard plan, and
   solver version all matching the current invocation. Any
   mismatch → refuse to resume (exit 3, §3.5), state the reason
   class only ("manifest mismatch", "solver version mismatch"),
   and leave the checkpoint untouched for owner inspection.
   Silently "fixing" a mismatch converts a bounded closure into an
   unknown set.
3. Sanity-check internal consistency: completed shards ⊆ plan,
   `giant_steps_done` equals the sum of completed shard sizes,
   counts non-negative, `state` non-terminal. Inconsistency →
   treat as corrupt (§3.2 fallback / restart), never repair by
   editing numbers.
4. Rebuild or verify the baby table (§2).
5. Resume claiming only incomplete shards. In-flight shards from
   the previous process are simply incomplete; they are redone
   whole. This is the core invariant: **a shard's space is either
   proven scanned (marked complete after full filtering) or it
   will be scanned again. There is no third state.**

Terminal states (`COMPLETE_NULL`, `HIT_STOPPED`,
`RELATION_STOPPED`, `ABORTED_INVALID`) are never resumable. A
solver invoked on a terminal checkpoint reports the recorded
outcome (counts only) and exits; it does not scan.

### 3.4 Interruption semantics

| Event | Behaviour | Space lost |
|---|---|---|
| Owner pause (SIGINT / pause command) | Workers stop claiming; in-flight shards are abandoned incomplete (or finished, owner's pre-chosen policy — either is correct if consistent); write `PAUSED` checkpoint; exit 4 | At most in-flight shards |
| Crash / SIGKILL / power loss | Last durable checkpoint stands; in-flight shards incomplete | At most in-flight shards + shards since last cadence write |
| Torn/corrupt newest checkpoint | Fall back one generation (§3.2) | Shards since that generation |
| Both checkpoints corrupt | Restart from zero, same manifest | All progress; correctness intact |
| Manifest/solver mismatch on resume | Refuse, exit 3, checkpoint preserved | None; owner decides new run |
| Checkpoint write failure mid-run | Pause search, alert; exit 4 once durable state is confirmed, exit 3 if durability is unconfirmable (seat 435 §3) | None beyond in-flight |
| Baby table corrupt/missing | Rebuild + verify (§2) | Rebuild time only |

The pattern to notice: every failure mode costs time, none costs
coverage. That asymmetry is the protocol's whole point — the run's
null is only worth reporting if no interruption could have eaten a
shard.

### 3.5 Exit codes and states

`0` complete null · `2` hit or relation hit (bare token
distinguishes them, per 179/199) · `3` precondition failure /
resume refused / invalid state · `4` paused/interrupted with a
valid durable checkpoint, resumable · `5` internal error ·
`1` reserved, never emitted deliberately (seat 435 §2). States: `INIT → RUNNING ⇄ PAUSED → COMPLETE_NULL |
HIT_STOPPED | RELATION_STOPPED | ABORTED_INVALID`.

### 3.6 Claiming the null

A null may be reported only when **all** hold: shard bitmap full;
`giant_steps_done == expected_giant_steps_total` exactly;
`hits == 0` and `relation_hits == 0`; scope/`F`/placements as
recorded in the manifest; `truncated = 0` inherited from the census
(batch-20 README: admitted 7,934 objects, truncated 0). The report
is counts-only: scope, `F`, placements, shards total/done, exact
giant steps, raw collisions, spurious filtered, solver version,
manifest match yes/no. Reading, pre-registered (190 §2.4): every
censused extract in scope is dead as a scalar-zone 36-char WIF
fragment at every placement `p = 2..9`; mask-frame claim 3 closes
for the admitted middles in scope. Nothing wider is claimed.

## 4. Hit handling

### 4.1 Before the run: seal destination proven

- The owner pre-configures where a hit goes: a file in the run
  directory (or another owner-only location outside the repo),
  `0600`, written only by the solver. Strongly preferred:
  encrypted to an owner-held key/passphrase provisioned before the
  run (passphrase entered interactively, never in argv, env, shell
  history, or a config file in the repo), so a stolen disk image
  does not carry a plaintext key. Plaintext `0600` on an
  encrypted disk is the acceptable floor; plaintext in the repo,
  a synced folder, or chat is never acceptable.
- The solver refuses to start the real run until a synthetic hit
  has been sealed through this exact path and the owner has
  confirmed they can open the synthetic seal. Discovering at hit
  time that the seal cannot be written or read is the one failure
  this protocol exists to prevent.
- Accepted trade-off, stated plainly: if the seal passphrase is
  lost, the sealed key is lost with it — but the search is
  deterministic, so a full re-run under the same manifest
  rediscovers the hit. That is hours, not catastrophe, and it is
  why the checkpoint deliberately records no shard/fragment
  pointer to the hit: the re-run is the recovery path, and no
  partial pointer exists to leak.

### 4.2 At the hit: stop, verify, seal, bare token

Definitions first. A **raw collision** is expected noise: the
searched set is the free-checksum superset, so spurious
free-`chk`/wrap-mod-`n` matches occur and are filtered silently,
counted only (190 §1, 196 §4.1). A **candidate** is a collision
surviving the full-WIF filter (fragment at the claimed placement,
valid checksum, scalar in `[1, n)`). A **hit** is a candidate
whose compressed pubkey equals the target pubkey **and** whose
derived P2WPKH address equals the prize address — both derived
independently in the solver, per README law 2. (Agent-199 §1.5
notes the repo oracle's `check()` returns the constant target
address without deriving it; the PC solver must not inherit that
shortcut — derivation is part of hit verification.) A **relation
hit** is an x-match with wrong parity: candidate scalar `k` gives
the solve as `n − k`, verified the same way before sealing.

On a candidate passing full verification, in this order:

1. **Stop everything.** All workers halt; no further shards are
   claimed or scanned. First verified hit wins; a racing second
   candidate is not recorded. (A hit and its negation are the same
   solve; whichever verifies first is sealed.)
2. **Verify twice, independently.** Re-derive pubkey and address
   from the scalar through a second code path (or the repo oracle
   logic reimplemented in the solver) before sealing. A candidate
   failing verification is spurious: count it, resume scanning —
   this is the only path back to scanning, and it happens entirely
   inside the process with no external report per collision.
3. **Seal.** Write the key material (scalar/WIF, and nothing else
   needed to reconstruct the search) to the pre-configured sealed
   file, `fsync`, confirm write success. Key material exists in
   exactly two places: solver memory and the sealed file.
4. **Checkpoint terminal, counts only.** State `HIT_STOPPED` (or
   `RELATION_STOPPED`), counts as of the stop, **no** shard id,
   fragment index, placement, or offset — the checkpoint must not
   become a map to the hit.
5. **Report bare.** Stdout and the owner's chat get exactly:
   `HIT` (or `RELATION_HIT`), scope, `F`, placements, counts to
   stop, "sealed file written: yes", exit 2. Per README law 4:
   stop, report to the owner in chat only, and wait. The key
   itself is never printed, pasted, committed, pushed, or sent to
   the author or anyone else by this protocol; what the owner does
   next (backup, claim, disclosure) is the owner's decision,
   outside this seat and outside the solver.
6. **If sealing fails** (disk full, permission, encryption error):
   the process does **not** exit and does **not** print the key as
   a fallback. It holds the candidate in memory, halts scanning,
   alerts the owner, and retries sealing to an owner-supplied
   alternate path. Exiting would destroy the only copy; printing
   would violate law 4. Holding and alerting is the only correct
   failure mode, which is why §4.1 proves the path beforehand.

### 4.3 What never happens

- No key material, candidate, fragment string, fragment index,
  shard id, or collision offset in stdout, stderr, logs,
  checkpoint, commit, chat, or author contact — at hit time or
  ever. Verbose/debug logging is disabled for the real run; if the
  solver has a debug mode, it is synthetic-only.
- No continuing the scan "to see if there are more" after a
  verified hit. The lane's question is answered; extra scanning
  only widens the exposure window.
- No on-chain action, no author contact, no public claim by the
  solver or coordinator. Stop and wait (law 4; 198 §2C: a hit
  solves outright, chance hit negligible at union measure
  `8·F·2^45.113 ≪ 2^256` — which is also why a verified hit needs
  no control comparison before it is believed, only the §4.2
  double derivation).
- No committing the checkpoint, baby table, run log, or sealed
  file, even after a null. The repo records the counts-only
  summary the owner/coordinator writes from the report; run
  artefacts stay in the run directory. (199 §1.3's census-grep
  weakness is a further reason the repo must never be the place
  run artefacts are "checked" by string matching.)

### 4.4 After the run

- **Null:** owner/coordinator records the §3.6 counts-only summary;
  run directory (baby table, checkpoints, logs) may be deleted.
  Deletion is housekeeping, not security — nothing in it is key
  material — but it prevents a stale checkpoint being mistaken for
  a resumable run later.
- **Hit:** sealed file is backed up by the owner, offline, under
  owner control, before anything else happens. Only after the
  owner confirms a readable backup are run artefacts deleted.
  The programme record states bare outcome + counts; the key's
  existence in the repo's history must remain exactly zero.

## 5. Synthetic gates for this protocol (before the real run)

Extending 190 §2.5 / 196 §4.1; all synthetic, counts-only output,
algebra/logic legs in CI where they fit, solver-scale legs on the
owner PC. The real run starts only when every leg passes:

1. Planted synthetic fragment at `p = 8` recovered by the rectangle
   MITM; synthetic union at the chosen scope's `F` scale searched
   end-to-end.
2. Planted **relation** case (negated synthetic key) reported as
   bare `RELATION_HIT`, exit 2, sealed — proving the 179 hole is
   closed in the solver, not just the harness.
3. Planted spurious free-checksum collision filtered, counted,
   scanning continues, no token printed.
4. **Kill/resume:** synthetic run interrupted mid-shard (SIGKILL,
   not just SIGINT), resumed; planted hit still found; final counts
   reconcile exactly; no shard double-counted.
5. **Corrupt checkpoint:** newest slot truncated/bit-flipped;
   resume falls back a generation and still completes correctly.
   Both slots corrupt → restart from zero, still correct.
6. **Manifest tamper:** resume attempted with altered scope/`F`/
   placements/solver version → refused, exit 3, checkpoint intact.
7. **Seal path:** synthetic hit sealed via §4.1 path; owner opens
   it; stdout/log/checkpoint of the synthetic run grepped to
   confirm no synthetic key material, fragment, index, or offset
   appears anywhere. (This grep is a synthetic-run audit tool, not
   a repo census — cf. 199 §1.3.)
8. **Pause/resume:** clean pause writes `PAUSED`, exit 4; resume
   completes; thread count changed between pause and resume with
   identical final counts.

## 6. Reading of outcomes (pre-committed)

| Outcome | Reading | Next |
|---|---|---|
| `COMPLETE_NULL`, counts reconciled | Scope's extracts dead as interior 36-char fragments at `p = 2..9`; mask-frame claim 3 closed for admitted middles in scope (190 §2.4) | Record counts-only summary; lane closed for that scope; no wider claim |
| `HIT` / `RELATION_HIT`, sealed | Solved (law 2 double derivation; chance hit negligible, 198 §2C) | Stop; owner-only report; wait for owner. No commit/push/contact |
| Paused/interrupted, checkpoint valid | No reading yet; partial counts are progress, not evidence | Resume under same manifest |
| Resume refused (mismatch/corrupt-both) | No reading; prior progress unusable or inputs changed | Owner decides: restart same manifest, or new run/`run_id` with new scope stated |
| Seal failure at hit | Solve held in memory only | Owner supplies alternate seal path; process must not exit or print (§4.2.6) |

## Candidates checked / Hits / Verdict

Candidates checked: **0**. Hits: **0**. **NOT SOLVED.**
Protocol specified, not executed: shard-based at-least-once
checkpointing with atomic double-buffered writes and fail-closed
manifest-bound resume (every failure costs time, none costs
coverage); hit handling decided pre-run (sealed destination proven
on synthetic, stop/verify-twice/seal/bare-token, key never printed
or committed per README law 4, relation hits treated as solves per
179/199). Gates: scope chosen (`F = 66` tier-1+2 or `F = 169`
grand), relation reporting landed, §5 synthetic legs green —
including kill/resume, corrupt-checkpoint, manifest-tamper, and
seal-path proofs — before any real owner-PC run.

## Next step

Coordinator/owner: pick the scope, land the 179/199 relation fix,
build the PC solver to this protocol (shard plan, checkpoint
schema, seal path), pass the §5 synthetic gates, then run. This
seat's file is the spec; it authorises no run by itself and
contacts nobody.
