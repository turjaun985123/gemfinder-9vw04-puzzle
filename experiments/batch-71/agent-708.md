# Agent 708 — Coordinator run-book for Batch 76 (Batch 71, ROSTER8)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Design/paper only: no control, lookup, oracle, or gated execution
run; no local build/linter/test/grind; no shared-file edit; no
commit. This file is the seat's only write. Counts/hits only; no
candidate, fragment, scalar, or key material, and no plant literal
is reproduced here — plant forms are copied verbatim from their
protocol seats at execution time, by the coordinator only.
State carried: HEAD `f93cdb4`, cumulative 590 agents, CI
48938548042 GREEN (brief-supplied), weights K 6.4 / P 5.5 /
N 88.1 verbatim, LR = 1. Batch 76 remains coordinator/ruling-
gated; **nothing in this run-book authorises execution.** It is
the exact order to follow *if and when* the gate line(s) in §1
exist on record.

## 0. What is being run, and the naming trap

Named controls (seats 511/512/513, re-asserted Batch 64 seats
632/633/634): **A** = static relation gate, 2 sub-runs (A1
bare-compare form, A2 deprecated-helper form); **B** = census
gate, 2 sub-runs (B1 bare-marker form, B2 non-zero count-
declaration form); **C** = behavioural relation gate, 1 run
(one-token harness break, seat 634). Core total: **5 scratch
runs**, all expected RED at one named step, plus 1 paired green
baseline on the identical base tree (seat 514/587 closure bar).

Seat 514 additionally uses A/B/C generically (sensitivity /
baseline / specificity) per gate. That bar, if adopted, adds:
static-gate third plant, census floor-breach plant, and one
benign near-miss specificity run per gate (static, census,
behavioural). Tiering is fixed in §3 so a Tier-1 result is never
over-read as gate closure. Inventory-gate controls (seat 514)
are **out of Batch 76 scope** (ROSTER8 seats 752-754 name A/B/C
only) and stay carried-named, not silently dropped.

Step order in `.github/workflows/verify.yml` (read at HEAD;
trigger `on: [push, pull_request]`, no workflow edit needed):
unit tests → behavioural relation → static relation → census →
inventory → MITM proof. Consequence: a red masks every later
step, so exactly **one plant per branch, runs strictly
sequential**, attribution = first failing step. Parallel scratch
branches are forbidden in this run-book (attribution + B-branch
lifetime, §4).

## 1. Prerequisites per control (all must be on record before §2)

| Control | Gate line required | Other prerequisites |
|---|---|---|
| All | Batch 71 run-book unchanged since design (seat 751 re-assertion); Batch 76 launched at a batch boundary, no batch in flight, late-run queue empty or pre-empting per ROSTER8 | Coordinator with push rights present for the whole session; `main` green baseline identified (§2 step 1); recording template (§5) open before first push |
| C (752) | Coordinator line naming control C execution. **No route ruling needed** (seat 634: no fake-marker public risk) | Seat 513 §3 protocol to hand; expected step/assertion names copied from seat 634 |
| A (753) | B-route ruling on record, **or** an explicit line exempting A from seat-587 sequencing (seat 632 route 1: A carries no fake-marker risk, but is queued behind the B ruling as currently ordered) | Seat 511 §1 forms to hand; ruling on seat-514 third plant (run it in Tier 2, or record static gate stays open-with-controls-partial) |
| B (754) | Exactly one of seat 633's four verbatim ruling options recorded: (i) public scratch, shortest lifetime; (ii) private mirror accepted as closure evidence (explicit acceptance, weaker evidence); (iii) private mirror first + one public confirmation per form; (iv) defer until named trigger (then B does not run; CONTROLS-OPEN-CARRIED stands) | Seat 512 §3-4 protocol binding; disclaimer lines above the tripping line (seat 633 step 2); coordinator watching live so branch lifetime is minutes |

Partial launch is legitimate and priced in §6: C-only needs
only the C line; A/B seats then record still-open with blocker
named (ROSTER8 753/754 wording), never UNRUN-by-silence.
Silence selects no route and authorises nothing.

## 2. Exact command order (coordinator only; placeholders in <>)

Run from a clean clone; never plant on `main`; never merge a
scratch branch. `<BASE>` = baseline sha recorded in step 1 and
used unchanged for every branch in the session — if `main`
moves mid-session, stop, re-baseline, restart numbering.

```
# 1. Baseline (paired green, identical base for all runs)
git fetch origin && git checkout main && git pull --ff-only
git rev-parse HEAD                      # record as <BASE>
gh run list --branch main --limit 5     # identify GREEN run on <BASE>;
                                        # if none, push nothing: wait for /
                                        # trigger main CI first, record run ID

# 2. Per control run X in the §3 order (repeat verbatim per run):
git checkout -b neg-control-<x> <BASE>
#    apply the single plant for X, copied verbatim from its
#    protocol seat (511 A / 512 B / 513+634 C / 514 Tier-2);
#    commit message: "negative control <X>, scratch only, do not merge"
git diff --stat <BASE>..HEAD            # MUST show exactly 1 file changed
                                        # (Tier-2 static near-miss: exactly
                                        # the 3 exempt files seat 514 names);
                                        # anything else: abort before push
git push -u origin neg-control-<x>
gh run list --branch neg-control-<x> --limit 1   # record run ID
gh run watch <RUN_ID>                   # watch to completion; expected
                                        # RED at the named step only.
                                        # (watch exit non-zero is the
                                        # expected outcome, not an error
                                        # in the run-book)
gh run view <RUN_ID> --log-failed       # confirm first failing step =
                                        # expected step, log names only
                                        # the planted file (counts/
                                        # filenames only in the record)
git checkout main
git push origin --delete neg-control-<x>   # immediately after recording;
git branch -D neg-control-<x>              # B branches: minutes, §4

# 3. Session close-out verification
git branch -a                           # no neg-control-* branch remains
git merge-base --is-ancestor <BASE> origin/main && echo base-ok
#    main untouched: no plant is an ancestor of main; harness line
#    and census tree on main re-read unchanged (seat 634 step 5)
```

Private-mirror variant (ruling ii/iii only): identical commands
against the mirror remote, identical `verify.yml`; record mirror
run IDs labelled as mirror evidence, never quoted as this repo's
CI. Ruling (iii) then repeats B1/B2 once publicly per above.

## 3. Run order and tiers (risk-ascending; B last)

1. Baseline green on `<BASE>` (reused, not a scratch run).
2. **C** — behavioural red. (Tier 2 add: behavioural near-miss
   green, immediately after, same base.)
3. **A1, then A2** — static reds. (Tier 2 add: static third
   plant red, then static near-miss green.)
4. **B1, then B2** — census reds, shortest branch lifetime,
   coordinator watching. (Tier 2 add: census floor-breach red,
   then census near-miss green — zero-count form only, safe to
   leave up longest, still deleted same session.)

Tier 1 (named controls only): 5 scratch runs + baseline.
Tier 2 (seat-514 closure-complete for the three gates):
5 + 2 extra reds + 3 specificity greens = **10 scratch runs**
+ baseline. The tier executed must be named in seat 751's
record before step 2 of §2; upgrading tier mid-session after
seeing reds is forbidden (pre-registration discipline) —
finish Tier 1, record, re-gate Tier 2 as its own line.

## 4. Reading rules and abort/stop rules (frozen)

- Expected step RED naming only the planted file = that form
  proven. Nothing more: B1+B2 red ≠ census gate closed
  (seat 633 scope note); A1+A2 red ≠ static gate closed
  without the third-plant ruling (seat 632).
- Planted run GREEN = gate defect. **Stop the session**, record,
  item stays OPEN, investigate before any retry; never plant a
  stronger variant to force red (seats 632/633/634).
- RED in an earlier step than expected = invalid control,
  proves nothing; stop that control, fix cause, re-baseline.
- Cancelled/infra-failed before the expected step = UNRUN, not
  an observation; one re-push of the identical plant permitted,
  second infra failure ends the session as UNRUN-named.
- Deleted branch without recorded run ID = unobserved,
  still-open (seat 633). Record before delete, always (§5).
- Any plant found on `main`, or scratch branch merged/PR'd by
  anyone: stop, revert first, record contamination, controls
  verdict void for that session (seat 707 design governs).
- Scratch/static/local results are never read as passes; only
  observed CI red/green with run ID + step name counts.

## 5. Recording template (per run, counts/filenames only)

`control | tier | base sha | scratch sha | branch | CI run ID |
first failing step (or GREEN) | file named in log | branch
deleted (time) | verdict: proven / gate-defect / invalid /
UNRUN`. Session record adds: gate line(s) quoted, tier named,
baseline run ID, close-out verification output, per-control
state for seat 758 (CLOSED-WITH-CONTROLS only if Tier 2 complete
for that gate; otherwise proven-forms listed + still-open
remainder named). SURFACE-NULL stays forbidden regardless
(seat-537 legs unrun; ROSTER8 Batch 76 seat 758).

## 6. Estimated seat cost

- **Batch 76 as rostered: 10 seats (751-760), fixed** if it
  launches — partial execution (C-only, or B deferred by ruling
  iv) saves CI runs, not seats, because 753/754/758 still record
  still-open states. Coordinator session: 1 sitting, sequential
  CI watches: 6 runs Tier 1 (incl. baseline identification) or
  11 Tier 2; no parallelism, so wall-clock is sum of CI runs —
  not estimated in hours (no measured rate on record).
- **Gate closed at 751: 0 seats counted**, recorded
  GATE-CLOSED-SKIP, programme advances (ROSTER8 header rule);
  this run-book carries unchanged to the late run.
- No other batch's seats are consumed; provenance legs (757)
  ride along as record-only unless a named trigger closes one.

## Verdict

**RUN-BOOK-READY, execution NOT authorised.** Order, commands,
prerequisites, tiers, abort rules, recording, and seat cost are
frozen above; the only missing inputs are the §1 gate lines
(coordinator line for C; B-route ruling or A-exemption for A/B)
and the Tier-1/Tier-2 naming. Until those exist Batch 76 does
not launch and CONTROLS-OPEN-CARRIED stands. Candidates
checked: **0**. Hits: **0**. NOT SOLVED.
