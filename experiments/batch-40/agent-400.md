# Agent 400 — Round 5 roster design (seats 401–500, batches 41–50)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design only: no search,
no script, no local run, no candidate constructed or checked, no author
contact, no commit from this seat. Deliverable roster: `agents/ROSTER5.md`
(the one shared-file exception for this seat).

Sources read, by assignment: `agents/ROSTER4.md` and the batch-37, 38
and 39 READMEs. Nothing else was needed: those three verdicts plus the
Round 4 roster carry every open item this design ranks.

**Sibling status at writing:** `experiments/batch-40/` was empty — seats
391–399 (ranking v4, gap v4, decision pack v4, …) had not landed. This
design therefore ranks gaps from the landed batch 37–39 verdicts, not
from 391/397 outputs, which are unknown here and not interpolated. If
391/397 land with a ranking that contradicts §2, the coordinator
reconciles before Batch 41 launches and records the change; a
contradiction is a reason to re-rank, never to silently run both.

## 0. State entering Round 5 (not re-litigable by roster design)

- Cumulative: **390 seats ran** at batch-39 close (batch-39 README;
  batch 40 in flight). **Candidates 0, hits 0, NOT SOLVED** in each of
  batches 37–39.
- Standing order (owner, 2026-12-12): "Don't stop untill you solve it" —
  continuous batches of 10. This seat designs Round 5; the order, not
  this file, is what launches it. **No contact and no run is authorised
  by this roster.**
- Weights verbatim, no movement: **K 6.4 / P 5.5 / N 88.1** (batches
  38–39). No batch below moves them without a named trigger.
- Fragment tiers: **TIER-TABLE-FINALISED**, measured, truncated=0
  (batch 37, CI 48933814407 GREEN). Run A unchanged: NOT STARTED,
  solver UNBUILT, NO-GO, L=36, F=169, tier12=66, distinct=1586,
  p=2..9 ungated. R1 (L37–40) whole tier cheaper than Run A; R1b novel
  L36=311; R2 L41–44 empty-by-supply (measured zero); R3 L35=479 with
  14 admitted / 465 deferred frozen (218/261 tiled), real not
  control-beating; R4 L34=490, 143 qualifiers via D4-flagged family,
  QUALIFIERS_LOWER_BOUND; R5 L33–29=499..558. Priceable only — no run
  authorised by finalising prices.
- Maintenance: **MAINT-OPEN-ITEMS** (batch 38, CI 48934367398 GREEN).
  Pixel leg NULL in CI, batch-28 PIL caveat closed. Open items carried:
  S1 fixtures (`data/tx_spend_fixtures.json` owed, fetch outside CI;
  same-k/k2=-k1 already closed by differing r prefixes), mirror PNG,
  promise source, HINTS row12 source, census-gate fix, exit-code
  209-vs-210 ruling, batch-29 count correction. Breakdown post:
  **INTAKE-NOT-LANDED** (seat 377).
- Decisions: **DECISION-PACK-READY** (batch 39). Gate A author ask =
  GATE-A-UNAPPROVED, no contact made or authorised. Gate B MITM =
  GATE-B-NO-GO. Recommended scope if Gate B opens: build commission
  first, Option 2 A+R1 (~+8% over A alone, R1 cheap), gates G8/G9/G11
  open (seat 388). Sequencing S1 recommended: A behind a bounded
  breakdown gate, B1 build parallel, B2 after the A window; doing
  neither is an explicit decision with costs (seat 389).

## 1. Flip-path taxonomy (the honesty rule for this roster)

Every batch is labelled with exactly one of:

- **DIRECT flip path** — running it can itself solve or close the
  searched space. Only Batch 47 (MITM run support), and it is
  decision-gated.
- **Flip-enabling** — running it creates the precondition for a flip
  but checks 0 real candidates itself. Only Batch 46 (solver build),
  decision-gated.
- **Flip only via external event** — the batch flips state only if the
  world supplies something (a landed breakdown with a parameter, a
  parameter-bearing author answer). Batches 41, 48, 49. Without the
  event they produce a watch/skip record, and the roster says so.
- **LEDGER / TRIGGER-WATCH — no flip path** — Batches 42, 43, 44, 45,
  50. These close open items, keep counts honest, and watch for
  triggers. They are worth their seats under the standing order; they
  are not dressed up as progress toward a solve. Batch 42's only
  theoretical flip (a nonce relation hit) is named and rated
  not-expected, because same-k/k2=-k1 is already closed.

Seven of ten batches therefore have no flip path of their own. That is
the true shape of the programme at seat 400: both real flip paths
(author parameter, MITM run) sit behind owner decisions, and a roster
that pretended otherwise would be re-spending dead lanes to look busy.

## 2. Ranked gaps (from batch 37–39 verdicts only)

| Rank | Gap | Source | What closes it | Roster slot |
|---|---|---|---|---|
| 1 | Solver UNBUILT; Run A NOT STARTED / NO-GO despite finalised prices | 37, 39 (388) | Owner Gate B1 line → build; Gate B2 line → run | Batches 46, 47 (decision-gated) |
| 2 | Author ask unapproved; bundle-of-3 ready, silence pre-priced LR=1 | 39 (381–390) | Owner Gate A line | Batch 49 (decision-gated) |
| 3 | Breakdown INTAKE-NOT-LANDED; 0 clarification templates live | 38 (377), 39 (383) | Post lands, or watch record stands | Batch 41 (trigger-watch) |
| 4 | S1 fixtures missing; full (r,s,z) not in repo, FIXTURES_MISSING path | 38 (371) | Fixture fetch outside CI + CI wiring | Batch 42 (ledger) |
| 5 | Deferred tiers unpriced as a decision: R3 465 deferred, R4 lower-bound qualifiers, H2 unrun, p=10/11 | 37 (365–368) | Pricing/ledger closure; run stays gated | Batch 45 (ledger) |
| 6 | Mirror residual + skip-N: no sourced parameter exists | ROSTER4 B35 (345, 348) | Sourced parameter trigger only | Batch 48 (trigger-gated) |
| 7 | Surface watch stale after batch 33; prize state ages | ROSTER4 B33 | Repeat census + prize re-verify | Batch 43 (trigger-watch) |
| 8 | Maint open items: mirror PNG, promise, row12, census gate, exit code, batch-29 count | 38 (373–379) | Closure or explicit carry | Batch 44 (ledger) |

Ranks 1–2 outrank everything and are exactly the two the roster cannot
launch. The roster's job is to keep ranks 3–8 closing honestly while
46/47/49 sit ready to launch the moment an owner line exists — and to
make the cost of doing neither visible in every synthesis (seat 389).

## 3. Batch-by-batch rationale

- **41 Breakdown intake repeat — TRIGGER-WATCH.** Intake protocol,
  taxonomy and routing were pre-registered in batch 31 (seats 301–310)
  and the post still had not landed at seat 377; seat 383 has 0 live
  templates for the same reason. Repeat is justified because landing
  is an external event with a real flip path (parameter → bounded
  follow-up) and because seat 389 puts Gate A behind a bounded
  breakdown gate. If it still has not landed, seats produce the
  absence/watch record — labelled as such, not as intake results.
- **42 S1 fixtures — LEDGER.** The one concrete artefact debt with a
  named file owed. Same-k/k2=-k1 is already closed, so this closes a
  reproducibility leg, not a solve path; the roster says so. Fixture
  acquisition is public chain data fetched outside CI; no key material
  enters the repo (seat-378 discipline re-asserted in Batch 44).
- **43 Surface + prize watch repeat — TRIGGER-WATCH.** Batch 33's
  surface census ages; prize-moved is a stop-and-report event that
  must be re-checked on a cadence. No new material = LR 1, recorded.
- **44 Maintenance closure round 2 — LEDGER.** Every seat maps to a
  named batch-38 open item. The census-gate seat (434) matters most:
  a gate that cannot fail (seat 375) is decoration, and counts-only
  discipline depends on gates that bite.
- **45 Deferred tiers + hash/tail — LEDGER, priceable only.** Converts
  batch-37 measurements into a Run C decision brief (seat 447) and
  keeps deferred ≠ closed explicit (seat-369 format). H2 is designed
  and priced, **not run** — running it would be a search this roster
  does not authorise. Tail p≥12 stays dead, not re-spent.
- **46 Solver-build commission — DECISION-GATED (Gate B1),
  flip-enabling.** Scope frozen to seat 388's Option 2 (A+R1);
  synthetic planted-fragment and negative-control proofs in CI;
  benchmark on the owner PC per seat 316. Checks 0 real candidates.
  Does not launch without the owner line naming Gate B1.
- **47 MITM Run A+R1 execution support — DECISION-GATED (Gate B2),
  DIRECT flip path.** The only batch that can solve. Support seats
  only: gate re-assertion, counts-only ledgers, checkpoint/sealed-hit
  discipline, null accounting with deferred counts in the first
  sentence of any subset null. The run itself happens on the owner PC
  under the owner's session approval, never by roster authority.
- **48 Mirror residual + skip-N — TRIGGER-GATED.** Included only
  because a sourced parameter would make it a real lane; without one
  it is exactly the dead-lane re-spend this programme forbids. Seat
  471 is the trigger audit: no sourced mirror/skip parameter from
  breakdown, author answer, or provenance → batch does not launch,
  recorded GATE-CLOSED-SKIP. No N sweep (seat 348), no dihedral
  census re-run (seat 345).
- **49 Author-ask execution support — DECISION-GATED (Gate A), flip
  only via parameter-bearing answer.** Wording, channel, classification
  and silence handling are all pre-registered (seats 381–390); these
  seats execute that registration and nothing else. No seat improvises
  contact. Silence = LR 1, 4-week window, then park.
- **50 Synthesis v5 + Round 6 design — LEDGER.** Mirrors batch 40's
  shape; seat 499 must list any gated batches skipped, so a round that
  never opened a gate cannot read as a round that tried everything.

## 4. Gating and sequencing rules

1. **Decision-gated batches (46, 47, 49)** launch only on an owner
   one-line approval naming that gate (A, B1, B2 separately — one line
   moves one gate, seat 390). Pricing, readiness, or this roster
   existing is not approval.
2. **Trigger-gated Batch 48** launches only on the seat-471 trigger
   audit passing with a quoted sourced parameter.
3. A gated slot reached with its gate closed is **skipped, recorded
   GATE-CLOSED-SKIP in ROSTER5.md, seats not counted**, and the
   programme advances to the next batch keeping original seat numbers.
   No filler seats are burned to preserve the count. A skipped batch
   may run late if its gate opens; cumulative counts only seats that
   actually ran, whenever they ran.
4. **Pre-emption:** a hit, a parameter-bearing author/breakdown
   statement, or a bar-passing separation pre-empts the roster — one
   bounded pre-registered batch sized to the mechanism first, then
   resume. Batch 50 runs last regardless, recording pending gates.
5. Sequencing follows seat 389's S1 where gates allow: breakdown gate
   (41) before Gate A execution (49); B1 build (46) may run parallel
   to the A window; B2 run (47) after build + benchmark gates pass.

## 5. What this roster deliberately does not do

- No grey-residual, generator-family, zoo, algebra, or simulation
  re-spend: all closed as enumerated, triggers unchanged.
- No hash-lane H2 execution, no tail p≥12, no skip-N sweep, no mirror
  classes without a sourced parameter.
- No author contact, no MITM run, no solver build — each waits for its
  named owner line. This roster authorises none of them.
- No weight movement: K 6.4 / P 5.5 / N 88.1 stands until a trigger
  with a capped, pre-registered LR fires.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
