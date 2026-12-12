# Seat 388 — Decision B brief: MITM session approval (exact wording, scope options, caps, sealed hit)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Brief only: no run
authorised by this seat, nothing searched, no candidate/fragment/scalar
constructed or oracle-checked, no author contact, counts only, no commit.
Sources: batch-32 README (verdict `MITM-NOT-READY-SOLVER-UNBUILT`,
seats 311–320, CI `48932294101` GREEN, synthetic checks 35,009, real
candidates 0) and batch-37 README (verdict `TIER-TABLE-FINALISED`,
seats 361–370, CI `48933814407` GREEN, candidates 0, hits 0), with the
gate/session detail those READMEs summarise (seats 316/317/320).

## 1. Bottom line for the owner

**Do not approve a run today, because there is nothing to run yet.**
The design is ready and (since batch 37) every tier below is measured
and priceable, but the solver is unbuilt, so the benchmark cannot be
measured and an approval given now would be approval of a
non-delivery. The correct order is:

1. **Build commission first** (closes G7/G8/G10-as-implementation,
   §2): one compiled solver, one declared variant (tiled or untiled),
   synthetic recovery + negative control + checkpoint/sealed-hit legs
   CI-green on the exact commit the owner would check out.
2. **Then** the owner approves scope + session window + caps using the
   exact wording in §4 (that approval is G11; the window `W` must be
   declared *before* the benchmark, seat 316 §5).
3. **Then, on the owner PC, in order:** census assertion → synthetic
   self-test → benchmark gate (G9). The real run starts in that same
   session **only if** all three pass. A benchmark FAIL/CONDITIONAL
   stops the session for a new declared decision; it never silently
   downgrades scope, extends the window, or starts a multi-day run.

**Recommended scope when the ask is put: Option 2, Run A + R1.**
R1 is measured cheap (§3) and closes the whole L37–40 tier for roughly
an 8% increment on Run A (untiled unit). R1b (Option 3) is a second
Run-A-class job (~65% of Run A again) and is better taken as its own
decision after the A+R1 verdict, unless the benchmark projection
shows the whole A+R1+R1b session fits the declared window with the
§5 margin to spare. This recommendation authorises nothing; the
choice, window, and caps are the owner's, stated in advance.

## 2. Gate table status (batch-32 gates, batch-37 update)

States are PASS (artefact named) / OPEN (artefact missing, named) /
FAIL. Batch 37 moved no gate: it made Run B/C priceable, and re-asserted
Run A unchanged — NOT STARTED, solver UNBUILT, NO-GO, L=36, F=169,
tier12=66, distinct=1586, truncated=0, p=2..9, ungated.

| Gate | What it is | Status | What closes it / consequence while open |
|---|---|---|---|
| G1 | Lane sized, scope frozen (R0: L=36, F=169/66, p=2..9) | PASS | — |
| G2 | Synthetic recovery, untiled | PASS (batch-21 CI) | A tiled build needs its own re-proof (G7); untiled pass does not transfer |
| G3 | Negative control (wrong fragment → null, completed = planned) | PASS untiled; tiled re-proof CI-green in batch 32 (seat 315: 97 searches / 970 planned centre lookups, triple-zero) | Null path must stay proven at the built variant's geometry |
| G4 | `RELATION_HIT` classification + self-test | PASS as harness; solver-side OPEN | Solver must embody the classification rule for the declared variant |
| G5 | Census regeneration asserted (1586/66/169, truncated=0) | PASS in CI / OPEN on owner PC | Owner-PC `--census-only` preflight must print the same counts or abort (exit 3) before any search; never adjust `--expect-*` on the PC to make it start |
| G6 | Tiling coverage + recovery at toy scale | PASS at toy scale | Only relevant if tiling is adopted; adoption without it is void |
| G7 | Chosen variant integrated end-to-end, CI-green | **OPEN — no solver in repo** | Build commission; synthetic e2e + negative control + checkpoint totals green on the exact checkout commit |
| **G8** | **Compiled loop, flag contract, exit codes 0/2/3/4** | **OPEN — spec frozen, solver UNBUILT** | Solver honours/rejects every flag loudly; a pure-Python giant loop is FAIL by construction. While open: do not ask the owner to benchmark or approve a non-delivery |
| **G9** | **Benchmark + RSS gate on owner PC** | **OPEN — unpassable today (no solver)** | `--bench` measured rate (same unit as the planned total: giant steps untiled, centres tiled) projects `T_upper ≤ W` under 4096 MiB, no swap, rate ≥ 100k units/s (seat 316 §5). Projection over window = stop and re-plan as a new declared decision |
| G10 | Sealed-hit protocol embodied | PASS as design / OPEN as implementation | Solver never prints key material; private run dir outside repo; token + counts only leave the machine (§6). NO-GO regardless of other gates until embodied |
| **G11** | **Owner approval for the PC session (Decision B)** | **OPEN — not granted** | Explicit owner approval of scope option, placements, session window `W`, caps, and reading rules, stated in advance (§4). A green G1–G10 table makes the ask exact; it does not grant it |

Two batch-32 spec-drift items must be frozen in the build, not
improvised on the day (seat 317): one exit-code table (0 completed
null / 2 HIT or RELATION_HIT / 3 precondition failure / 4 interrupted
with valid checkpoint), checkpoint shape (private run directory
outside the repo, atomic writes, counts/indices only), and pause
policy (abandon-in-flight recommended). The tiled variant (seat 312)
is likewise conditional, not adopted by default: it takes effect only
if declared before the build, with its synthetic re-proof and exact
planned centre total ≤ 2^30.75; until then the frozen untiled spec
stands and no hybrid is permitted. Tiling changes cost
(≈2^31.514 giant steps → ≈2^30.60 centres at baby m=2^24 for Run A),
never scope or null meaning.

## 3. Session scope options (measured counts, batch 37)

All totals below are in the **untiled giant-step unit** so the options
are comparable. If the tiled variant is declared, every row is
repriced in centres by the solver's exact integer accounting — a
tiled Run A figure must never be added to untiled R1/R1b figures
(seat 316 §1 unit discipline), and the approval wording (§4) names
the variant so the unit is unambiguous.

Measured inputs (batch-37 README, truncated=0 everywhere):

- **Run A (R0):** L=36, F=169 (tier12=66, distinct=1586), p=2..9
  ungated, planned ≈2^31.514 giant steps untiled (≈2^30.60 centres
  tiled, conditional per §2). Checksum/tail gate is a no-op inside
  Run A; applying any gate there would void the null (seat 313).
- **R1:** L40 F_unique=336 (total 2^18.0), L39 338 (2^21.3),
  L38 346 (2^24.5), L37 348 (2^27.7); ungated placements
  P=4/5/6/7 respectively. The dominant row is L37 at 2^27.7; the
  arithmetic sum of the four row totals is ≈2^27.9 — either way the
  whole R1 tier is far cheaper than Run A (≈8% of Run A's untiled
  total). Quote the summed figure in any session record; 2^27.7 is
  the largest row, not the tier sum.
- **R1b:** novel L36 families, F_unique=311 (union 471 minus R0
  overlap 160), total 2^30.9, p=2..9. R1b never joins or re-freezes
  R0; it has its own `--expect-*` counts and verdict.
- **R2:** L41–44 = 0, empty-by-supply (measured zero, not UNSET), so
  A+R1+R1b is the whole of Run A + Run B; there is no R2 session to
  approve. Run C (R3 L35 / R4 L34) is **not** in any option below and
  remains a separate later decision (batch-32 seat 319: do not
  approve Run C today).

| Option | Scope (in sequence) | Planned total (untiled unit) | Increment vs previous | What a completed null closes — exactly |
|---|---|---|---|---|
| **1. Run A alone** | R0 only | ≈2^31.514 | — | All 169 grand (hence 66 headline) extracts dead as scalar-zone 36-char fragments at every p=2..9. Nothing about L37–40, new L36 families, tail placements, or the grey hypothesis itself |
| **2. A + R1 (recommended)** | R0, then R1 L37–40 only after A completes null | ≈2^31.63 (A + ≈2^27.9) | ≈+8% session length | Option 1 closure, plus the L37–40 tier at its ungated placements (F_unique 348/346/338/336). A longer-fragment null closes nothing shorter; counts/verdicts reported per tier, never merged |
| **3. A + R1 + R1b** | R0 → R1 → R1b, each only after the previous completes null | ≈2^32.31 (A + R1 + 2^30.9) | R1b alone ≈+65% of Run A; session ≈1.6× Option 2 | Option 2 closure, plus the 311 novel L36 fragments at p=2..9. Still nothing about R3/R4 (L35/L34), tail placements p≥10, or undeclared configs |

Sequencing rules, all options (batch-32 seat 318 / batch-37):
a HIT or RELATION_HIT at any stage **cancels everything after it**
(sealed-hit protocol, §6); an incomplete, aborted, or
census-mismatched stage **blocks** the next stage (resume or
reconcile first — a partial null closes only the
placements/fragments the checkpoint proves completed, quoted with
those exact counts); each tier keeps its own census assertion,
planned/completed counts, and verdict token. Approving Option 2 or 3
approves the *sequence under those rules*, not a merged search.

## 4. Exact owner approval wording

The ask is put only when G7/G8/G10-as-implementation are PASS with
artefacts named (§1 step 1). Nothing is bundled: author contact
(Decision A) is not part of it, not a prerequisite, and not implied;
Run C is not in it. Bracketed fields are filled from the build record
and the owner's declared window before the owner replies — an
approval with a bracket left blank is not an approval.

**The ask (verbatim form, seat 320 §5 extended to the §3 options):**

> "Approve one session on your PC for the MITM search — solver commit
> [commit], variant [tiled/untiled], scope Option [1: Run A alone /
> 2: Run A + R1 / 3: Run A + R1 + R1b] as priced in seat 388 §3,
> exact commands and counts-only reporting as specified, checkpoint/
> resume and sealed-hit protocol ready before starting. Declare the
> session window W = [ ] hours now, before the benchmark. On the day:
> census assertion, synthetic self-test, then benchmark gate; the
> real run starts only if all three pass inside W and the caps in
> seat 388 §5, otherwise the session stops for a new decision. A
> clean null is the modal outcome and closes exactly the tiers
> named for the option. Approve the session / decline / defer?"

**The owner's approving reply (exact form, one option named):**

> "Approved: one session on my PC, solver commit [commit], variant
> [tiled/untiled], Option [1/2/3], window W = [ ] hours declared
> before the benchmark, caps and abort rules as in seat 388 §5,
> sealed-hit protocol as in seat 388 §6, counts-only reporting.
> Start the real run only if census, self-test, and benchmark all
> pass; if any fails, stop and report — do not change scope, window,
> threads, or expected counts without asking me again. This approval
> covers this session and scope only: no Run C, no author contact,
> no extension if the bench is fast."

Decline/defer need no form; silence is not approval, and approval of
one option is not approval of a wider one. If the benchmark lands
CONDITIONAL (fits only at headline F=66, only at 12 threads, or only
under a longer window — seat 316 §5), that is a **new** ask in the
same form with the changed field named, never a silent adjustment
under the original approval.

## 5. Resource caps (frozen before the session, judged by G9)

| Cap | Value | Source / failure consequence |
|---|---|---|
| Session window `W` | Owner-declared hours, stated **before** the benchmark (planning default: half a day) | Choosing `W` after seeing the projection voids the gate. `T_upper = T_fixed + 1.25 × (T_baby + T_giant)` must be ≤ `W` |
| Peak RSS | ≤ 4096 MiB (`--max-rss-mib 4096`), measured as peak, not final | Over cap = FAIL-resources: declared deviation (smaller baby table, new sizing, re-proof) + full re-bench; never start hoping memory behaves |
| Swap | Zero swap activity during bench and run | Any swapping invalidates the rate and the session on a ~6.7 GiB machine |
| Threads | 6 (physical cores) frozen default; 12 only as a declared deviation if >15% faster sustained | `--threads` silently ignored = FAIL; solver must honour it or reject loudly (exit 3) |
| Baby table | m = 2^24 (`--baby-log2 24`) frozen | Changing m is a declared deviation with new sizing, not a tuning detail |
| Benchmark | Synthetic steps only, same unit as planned total, ≤30 min wall; rate from minimum sustained rep; floor rate_proj ≥ 100k units/s | Below floor = FAIL-implementation (fix delivery, re-bench); a HIT token from `--bench` is a solver bug, exit 3 |
| Machine state | AC power, 1-min load average < 1.0 before the rate legs, heavy co-tenants closed | Otherwise bench INVALID — no projection quoted, re-run whole bench |
| Checkpoint | Private run dir outside the repo (0700; files 0600), counts/indices only, atomic writes, ≤60 s uncheckpointed progress | Completed + resumed must sum **exactly** to planned, or the run is incomplete, never null |
| Scope | Exactly the approved option's tiers/placements/`--expect-*` counts; controls never searched | A fast bench never expands scope post hoc; expansions are a new declared run |

Model runtimes (labelled model, not measurement — seat 320 §5):
Run A untiled ≈2.8 h / 51 min / 17 min / 5 min and tiled ≈1.5 h /
27 min / 9 min / 3 min at 0.3 / 1 / 3 / 10 M units/s aggregate.
Option 2 adds ≈8% to those figures; Option 3 makes the session
≈1.6× Option 2. The benchmark measurement, not this table, decides.

## 6. Sealed-hit protocol (fixed before starting, G10)

1. **Pre-proven destination.** Before any real fragment is searched,
   the synthetic self-test proves the seal path end-to-end on a
   planted hit: private run directory outside the repo (0700),
   sealed file 0600, checkpoint/report containing no sealed material
   and no hit shard/fragment field. If the seal cannot be proven
   synthetic, the session does not start.
2. **On HIT or RELATION_HIT (exit 2): stop immediately.** No further
   tiers, placements, or "one more check" searches. A relation hit
   (negated key) is a solve, reported with the same discipline.
3. **Verify locally, twice:** derived pubkey and derived address
   against the target, on the owner PC only. Verification material
   never leaves the machine.
4. **Seal, then report bare token + counts only.** The key is sealed
   to the pre-proven destination; what leaves the PC is exactly:
   verdict token (`HIT`/`RELATION_HIT`), commit, variant, scope
   option and tier, placements, F asserted, planned vs completed
   counts with unit, collisions by class, elapsed seconds, peak RSS,
   exit code. Tier/fragment identity of the hit is not reported.
5. **Never** print, log, commit, paste into chat, or put on a command
   line: the key/WIF, any fragment string, scalar, index, or offset —
   in code, logs, checkpoints, reports, or this programme's records.
   If sealing fails, hold in memory and emit no token until the seal
   succeeds; never print as a fallback.
6. **After a hit:** the session is over, remaining approved tiers are
   cancelled (not deferred), and what happens next — including any
   movement of funds or contact with anyone — is a fresh owner
   decision, not covered by the §4 approval.

The same counts-only discipline covers the null path: the run record
reported back is exactly the §6.4 field list with verdict token for a
completed null (exit 0, completed = planned) or an incomplete run
(exit 4 / aborted, counts as lower bounds, no closure claim).

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat wrote a decision
brief from the batch-32 and batch-37 records; it authorised no run,
searched nothing, contacted nobody, edited no shared file, and
committed nothing.

## Next step

Coordinator/parent: Decision B stays in front of the owner in this
exact form, but the immediate commission is the solver build
(G7/G8/G10-as-implementation) with the variant declared first —
until it lands CI-green, the §4 ask is not put and G11 stays OPEN.
When it lands, put the §4 ask verbatim with brackets filled,
recommending Option 2 (A+R1), and let the owner's declared `W` plus
the G9 benchmark decide whether the session starts.
