# Seat 435 — Exit-code 209-vs-210 ruling: implementation spec (210 + 209's 5)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Counts only; no key material, fragments, or scalars. This seat
writes only this file and commits nothing. It is a specification
for coordinator shared edits, not the edits themselves: until the
coordinator applies §5, the conflict is **specified-closed,
not yet applied**, and batch 44 must not record it as closed on
the strength of this file alone.

## 1. Ruling

Adopt seat 376 §4's recommendation verbatim in substance:
**seat 210 §4's table for 0/2/3/4, plus seat 209 §3.5's
`5` = internal error.** Seat 209's 3/4 meanings are retired.

Why this direction, on the record as it stands:

- 210 §4 declared its table "frozen" as part of the owner-PC
  command spec, and every downstream normative restatement
  already follows 210, not 209: seat 296 G8 ("spec frozen
  (210 §4)"), seat 312 (interrupted = exit 4), seats 313/316/
  318/320 (precondition/census/flag rejection = exit 3), seat
  320 §5 re-froze 210's table, seat 388 restated it as the
  table to freeze in the build. Adopting 209 now would invert
  ~8 downstream documents; adopting 210 inverts one protocol
  document (209) and one synthetic script (`check_317_mitm.py`).
- Seat 320 was charged (311 gate 7, 317 §2.1) with picking the
  table and did pick 210 in its §5 frozen block — but never
  amended 209 or `check_317_mitm.py`, and never added 5. That
  unfinished half is the whole of the remaining item. This
  seat finishes the specification; it does not re-decide.
- No solver binary exists in the repo (no `mitm36`, no Rust
  tree; `tools/` is `verify.py` + `tools/ci/`), so no run has
  ever emitted either table and nothing needs reinterpretation.
  The conflict is purely documentary (376 §4), which is why it
  can be closed by specification + amendment now, cheaply,
  and must be closed before a solver is built to either table.

**No owner ruling is owed for the table itself.** It changes no
scope, no reading rule, and no owner-PC session term; it picks
between two programme-internal specs, which seats 311/317
assigned to seat 320 and 376 recommended on. Owner approval
for the PC session (gate G11) is a separate, still-open item
and is neither granted nor needed here. If the coordinator
prefers an owner-owed record anyway, §7 is that record, ready
to file instead — but filing it would leave a known-ambiguous
contract in place for no benefit.

## 2. The frozen table (canonical; this section is the one copy)

Applies to: the future owner-PC solver (`mitm36` per 210 §4 /
320 §5) and to synthetic protocol proofs of it
(`check_317_mitm.py`). It does **not** apply to the CI harness
or `verify.py` (§6).

| Code | Meaning | Verdict token (mandatory) | Resume rule |
|---|---|---|---|
| 0 | Requested operation completed. For a search run: completed null, completed = planned exactly, `truncated = 0` (209 §3.6, 210 §6). For `--census-only` / `--self-test` / `--bench`: that operation passed — **not** a null | `COMPLETE_NULL` (search) / operation token (preflight) | Terminal; nothing to resume |
| 2 | Hit or relation hit, sealed per 209 §4, stop immediately | bare `HIT` / `RELATION_HIT` (token, not code, distinguishes) | Terminal; never resumable |
| 3 | Precondition failure / resume refused / invalid state: no search performed, or search aborted before completion for a cause that must be fixed or decided first | `PRECONDITION_FAILED` + reason class only | Do **not** resume until the named cause is fixed or the owner decides; checkpoint preserved untouched |
| 4 | Interrupted/paused with a valid durable checkpoint, no verdict | `PAUSED_RESUMABLE` + counts | Resume with the same command + `--resume` |
| 5 | Internal error: invariant violation or unexpected fault in the solver itself | `INTERNAL_ERROR` + reason class only | Do **not** resume; preserve checkpoint and run record for diagnosis; a fix bumps solver version, which then refuses the old checkpoint under code 3 unless the owner explicitly orders a new run |
| 1 | **Reserved — solver must never emit it deliberately** | — | If observed, it came from a wrapper/OS/unhandled crash, not the contract: treat as 5-class (no verdict, checkpoint state unknown, verify before any resume) |

The load-bearing invariant for whoever reads a run record:
**4 = resume me as-is; 3 = fix/decide something first;
5 = solver bug, hands off; 0/2 = terminal verdict.** That is
exactly the distinction seat 317 §2.1 found unreadable under
the collision ("exit 3 cannot tell 'resume me' from 'never
started'").

Rules that bind every code:

- Exit code is never read alone. The run record (210 §4 /
  320 §5 fields) carries code **and** verdict token **and**
  planned-vs-completed counts. A code without its token, or
  0 with completed ≠ planned, is an invalid record: no
  verdict, treat as 5-class.
- Reason classes are counts-only labels ("manifest mismatch",
  "census mismatch", "rss cap", "flag rejected",
  "checkpoint write failed"). No fragment, index, offset, or
  scalar ever appears in a reason, log, or token (209 §4.3).
- First terminal event wins. A hit sealed before a later
  fault is exit 2. A fault before sealing follows 209 §4.2.6:
  the process holds the solve in memory and does not exit or
  print — there is no exit code for that state until sealing
  succeeds (then 2) or the owner intervenes.

## 3. Event → code mapping (exhaustive over 209 §3.4 + 210 §4)

Every event named in either source spec, mapped once:

| Event | Source | Code | Notes |
|---|---|---|---|
| Search completes, bitmap full, steps reconcile exactly, hits 0, truncated 0 | 209 §3.6, 210 §6 | 0 | Only path to a null claim |
| Census-only / self-test / bench passes | 210 §4 steps 1–3 | 0 | Operation token required; never quoted as a null |
| Hit / relation hit, verified twice, sealed | 209 §4, 210 §6 | 2 | Bare token distinguishes |
| Census mismatch at preflight (≠ 1586/66/169, truncated ≠ 0) | 210 §§4/6 | 3 | Stop; reconcile in CI; never adjust `--expect-*` on the PC |
| Self-test failure | 210 §4 | 3 | Solver bug class, but pre-search: session over, no puzzle inference. (Mid-search self-check failure is 5, below) |
| Unknown/rejected flag, incl. `--threads` not honoured | 210 §4, 320 G8 | 3 | Rejected loudly, never silently ignored |
| RSS cap would be / is exceeded | 210 §4 | 3 | Even with a valid checkpoint: resuming as-is would re-fail, so this is fix-first (3), not resume-as-is (4). Checkpoint preserved; resume only under a declared config change recorded in the run record |
| Manifest / solver-version / scope / `F` / placements mismatch on resume | 209 §3.3 | 3 | Was 209's 4. Checkpoint untouched, reason class only |
| Checkpoint internally inconsistent (counts lie, valid hash) | 209 §3.3, 317 leg D | 3 | Refused, never repaired by editing numbers |
| Terminal checkpoint re-invoked | 209 §3.3 | recorded outcome's code (0 / 2 / 3 for `ABORTED_INVALID`) | Reports counts only, scans nothing |
| Owner pause (SIGINT / pause command), `PAUSED` checkpoint durable | 209 §3.4 | 4 | Was 209's 3. Abandon-in-flight per 317 §2.3 recommendation, if 320's freeze adopts it |
| SIGTERM handled with durable checkpoint | — (new) | 4 | Same path as pause; if the handler cannot confirm durability, 3 |
| Checkpoint write failure mid-run, last durable checkpoint intact and verified | 209 §3.4 | 4 | Was 209's 3. Alert token `CHECKPOINT_WRITE_FAILED`; resumable once the cause (disk/permissions) is cleared — if it cannot be cleared, the owner converts it to a 3-class decision, the solver does not silently retry forever |
| Checkpoint write failure, durability of any checkpoint unconfirmable | 209 §3.4 | 3 | No verdict, do not resume blind; owner inspects the run dir first |
| Torn/corrupt newest checkpoint slot | 209 §3.4 | — (no exit) | Fall back one generation and continue/resume; counts reported |
| Both checkpoint slots corrupt | 209 §3.4, 317 leg C | — (no exit) | Restart from zero under the same manifest, loudly tokened (`RESTART_FROM_ZERO` + counts), correctness intact. Kept from 209/317 unchanged: changing it would invalidate leg C's tested logic for no coverage gain. If the invocation manifest itself mismatches the run's declared scope, that is the mismatch row above (3), not this row |
| Baby table corrupt/missing | 209 §3.4 | — (no exit) | Rebuild + verify, then proceed |
| Crash / SIGKILL / power loss | 209 §3.4 | **no code exists** | Shell-reported statuses (e.g. 137) are not solver codes and must never be recorded as one. Run record states interrupted-no-code + last durable checkpoint counts; resume per 4's rule |
| Invariant violation mid-search (step accounting, bitmap, classification self-check) | 209 §3.5's 5 | 5 | Preserve last durable checkpoint untouched; do not write a fresh checkpoint from suspect state |
| Unexpected exception / fault caught at top level | 209 §3.5's 5 | 5 | Reason class only; stack traces stay on the owner PC, counts-only record leaves it |
| Seal failure at a hit | 209 §4.2.6 | **no exit** | Hold in memory, never print, owner supplies alternate seal path; exit 2 only after sealing |

Two deliberate reconciliations in this table, flagged so the
coordinator adopts them knowingly rather than by drift:
(a) RSS-cap and checkpoint-write-failure split by the
resume-as-is test (§2 invariant) rather than by which spec
named them; (b) both-slots-corrupt keeps 209's restart-from-
zero instead of becoming a 3-refusal. Either can be flipped
by coordinator ruling without touching the 0/2/3/4/5 table
itself — but flip it here, in the canonical copy, not in a
downstream restatement.

## 4. What does not change

- Scope, placements, census anchors (1586/66/169, truncated
  0), planned totals, checkpoint format, manifest binding,
  sealed-hit protocol, reading rules (210 §6), weights. This
  is a labelling fix only; no null gets stronger or weaker.
- 209's protocol substance stands entire — at-least-once
  shards, atomic double-buffered checkpoints, fail-closed
  manifest resume, exact-total null, bare-token hit handling.
  Only its numerals 3/4 swap.
- Historical seat files that quoted either table (296, 311,
  312, 313, 316, 317, 318, 320, 376, 388, 391, 397, …) are
  **not** rewritten. They are the record of the conflict and
  its resolution path. The amendments in §5 touch only
  normative sources a builder would implement from, plus
  pointer banners so no future reader implements from a
  superseded table unknowingly.

## 5. Implementation: exact coordinator shared edits

In one commit, in this order. Nothing here is done by this
seat (write-only-one-file law); each item is checkable by
grep/diff.

1. **`experiments/batch-21/agent-209.md`** — add a dated
   amendment banner under the title: exit-code numerals
   superseded by seat 435 §2 (210 table + 5); protocol
   substance unchanged. Then correct the numerals in place:
   §3.3 step 2 "refuse to resume (exit 4" → exit 3; §3.4
   table: owner pause "exit 3" → exit 4, manifest mismatch
   "exit 4" → exit 3, checkpoint-write-failure "exit 3" →
   exit 4/3 per §3 above; §3.5 rewrite to the §2 table
   (0 / 2 / 3 precondition-or-refused / 4 paused-resumable /
   5 internal, 1 reserved); §5.6 "refused, exit 4" → exit 3;
   §5.8 "exit 3" (pause) → exit 4.
2. **`experiments/batch-21/agent-210.md`** — amendment banner
   only: §4 table stands, extended by `5` = internal error
   and `1` reserved per seat 435 §2; event mapping in 435 §3.
   No other change; 210 remains the command spec.
3. **`experiments/batch-32/agent-320.md`** §5 frozen block —
   append `5` = internal error (+ 1 reserved) to the
   "Exit codes, frozen" paragraph, with a pointer to 435 §2
   as canonical. §3 G8 row "exit codes 0/2/3/4" →
   "0/2/3/4/5". (320 is the latest frozen restatement a
   builder would read; 296/388/396 G8 rows stay historical,
   covered by item 5.)
4. **`tools/ci/check_317_mitm.py`** — docstring exit-code
   note rewritten to the adopted table (delete "seat 320
   must pick one"); line 46
   `EXIT = {"null": 0, "hit": 2, "paused": 3, "refused": 4, "internal": 5}`
   → `{"null": 0, "hit": 2, "refused": 3, "paused": 4, "internal": 5}`.
   Do **not** add a separate `"precondition": 3` key without
   also fixing the distinctness assert (line 180,
   `len(set(EXIT.values())) == len(EXIT)`), which would then
   fail by construction; `refused` and precondition are the
   same code 3 by design (§2), so one key is the honest
   encoding. All other legs unchanged — they reference
   `EXIT[...]` symbolically, which is why this is a one-line
   change, as 317 predicted.
5. **Batch-44 README** (coordinator, seat 440 synthesis):
   one line closing the item — exit-code conflict resolved
   210+5 per seat 435, amendments applied in commit <hash>,
   G8 henceforth reads 0/2/3/4/5 — so the batch-38/40
   open-item carry ("exit-code ruling") has a named closure
   instead of silently dropping off the ledger.

Acceptance checks for that commit (CI is the judge; nothing
run locally by this seat):

- `grep -rn "exit 3" experiments/batch-21/agent-209.md`
  returns no pause-as-3; `grep -n "EXIT =" tools/ci/check_317_mitm.py`
  shows paused 4 / refused 3.
- `check_317_mitm.py` legs A–E green in CI under the new
  dict. Note it is **not currently wired** into
  `.github/workflows/verify.yml` (unittest + census only,
  read this seat), so the coordinator must add a step for it
  in the same commit or the change is unverified — the same
  wiring gap 376 flagged for `check_376_oracle.py`. Until
  that CI run is green on the exact commit, the item's state
  is "amended, unverified", not closed.
- No other file's exit-code prose changes in that commit;
  if the diff touches a historical seat file beyond items
  1–3, it has overreached.

## 6. Explicitly out of scope (do not fold in)

- **CI harness codes** (`tools/ci/harness.py`): 0 =
  exhausted **or truncated or empty**, 2 = hit/relation,
  exceptions exit 1. Unchanged by this ruling. In particular
  376's suggestion of a distinct truncation code is **not**
  adopted here: 3 is now precondition failure in the solver
  contract, and reusing it in the harness would recreate
  exactly the cross-spec collision this seat closes. The
  truncated-run mitigation stays as 376 stated it: seat
  reports claiming exhaustion must quote `truncated=0`.
- **`tools/verify.py` CLI**: exits 0 on hit and non-hit
  alike, prints the pubkey. A manual tool, never wired into
  a grind (376 §2.4); unchanged.
- Checkpoint shape (`--run-dir` vs single file) and pause
  policy (abandon- vs finish-in-flight): 317 §2.2/2.3 items,
  still coordinator/320-freeze business, not decided here
  beyond the code a pause emits.
- Building the solver, wiring any checker beyond item 5's
  acceptance step, owner-PC session approval (G11). None
  authorised by this file.

## 7. Owner-owed fallback record (only if coordinator declines §1)

> Exit-code table for the future owner-PC solver is
> unresolved between seat 209 §3.5 (3 paused / 4 refused /
> 5 internal) and seat 210 §4 (3 precondition / 4
> interrupted, no 5). Recommendation on record: 210 + 209's
> 5 (seats 376 §4, 435 §§2–3). No solver exists, so no run
> is affected; the ruling is owed **before** any solver
> build is commissioned, and gate G8 stays open until then.
> Owner action needed: pick 210+5, pick 209, or delegate
> the pick to the coordinator.

Filing §7 instead of applying §5 keeps G8 open and the
batch-38 carry item alive into batch 45; it should be a
deliberate choice, not the default outcome of this seat
landing unread.

## 8. This seat

- Candidates checked: **0**. Hits: **0**. **NOT SOLVED.**
- Sources read: 209 §§3.3–3.6/§5, 210 §4/§6, 311 gate 7,
  317 §§2–4 + `check_317_mitm.py` docstring/`EXIT`,
  320 §§3/5, 376 §4, 388 G8, 430 §4 (batch-44 dependency),
  `.github/workflows/verify.yml`. No sibling batch-44 file
  read.
- Wrote only this file; no commit; no shared file edited.
  The ruling is specified, not applied: closure requires
  the §5 commit plus its CI acceptance, both coordinator
  actions.
