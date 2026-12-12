# Agent 597 — Gap v6: the unknowns from verdict states

Seat 597, batch 60. Analysis only; counts/hits only; no
candidate constructed, checked, or printed; no author contact;
no commit or shared-file edit from this seat. This file is the
seat's only write.

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
State at entry: HEAD ae6186f, cumulative 510, hits 0.

Sources: batch-50, batch-54, and batch-59 READMEs (the verdict
states this update is derived from), with agent 497 (Gap v5,
batch 50) for the U0–U5 definitions and baseline labels.
Weights K 6.4 / P 5.5 / N 88.1 are judgement, carried verbatim
in all three READMEs; batch 54 and batch 59 both record LR = 1.
Counts below are the READMEs' own, kept in their separate
ledgers and never summed into one coverage number.

Labelling note: seat 429's surface-gap ledger and seat 537's
ledger reuse "U"-style row labels for surface legs (X replies,
video, Reddit, aggregators). Those are local ledger rows, not
successors to the gating unknowns. This file retains 497's
U0–U5 for the gating tree and treats surface/provenance rows
as secondary legs (§3), so the two schemes are never conflated.

## Hypothesis

Sixty seats of roster after Gap v5's baseline — of which
batches 51–54 and 59 actually ran (cumulative 460 at batch 50
→ 500 at batch 54 → 510 at batch 59; batches 55–58
GATE-CLOSED-SKIP, seats 541–580 uncounted, joining batches
46–49 for 80 uncounted seats total, batch 59 seat 585) —
**no unknown U0–U5 has collapsed, and none has been replaced.**
Candidates checked 0 and hits 0 in both the batch-54 and
batch-59 READMEs; every instrument that could move the tree
is recorded in the same state Gap v5 left it:

1. Author channel: breakdown INTAKE-NOT-LANDED (batch 50
   seat 493; batch 54 seat 531; batch 59 seat 586), X replies
   REPLIES-NOT-RUN with the Dec 11/12 posts still unindexed,
   lag ≥ ~1.5 d, delta 0 (batch 54 seat 531), Gate A
   UNAPPROVED with A1–A5 all absent (batch 59 seat 581). No
   parameter arrived; no contact was made or authorised.
2. Run A channel: solver UNBUILT (batch 50 seat 496; batch 59
   seat 582), Gate B1 ABSENT/NO-GO with G8/G9/G11 OPEN, Gate
   B2 ABSENT with G11 not granted and the benchmark unmeasured
   (batch 59 seats 582–583). Run A+R1 Option 2 stands at
   ~+8% over A, priceable only, no hours until G9. Pricing
   is not testing: real candidates checked by that lane
   remain 0.
3. Surface: SURFACE-INCONCLUSIVE (batch 54 seat 540) — delta
   since batch 43 = 0 on every reachable public surface, but
   X replies, video metadata (HTTP 429 again, 6th seat
   blocked, leg UNRUN not null, seat 532), and Reddit-native
   legs remain unrun, so SURFACE-NULL is forbidden. A delta
   of 0 on reachable surfaces is not a negative on the
   unreached ones.
4. Gates: ALL GATES CLOSED **by absence of owner lines, not
   by evidence** (batch 59 verdict). H2 / tail p=10 / p=11 /
   Run C owner lines all ABSENT, batches 55–57
   GATE-CLOSED-SKIP, p≥12 dead, prerequisites (A+R1 verdict
   + measured rate) both absent (batch 59 seat 584). A closed
   gate is a gating fact, not a null result.
5. Bookkeeping carried, not closed: CONTROLS-OPEN-CARRIED
   unchanged, negative controls A/B/C unrun (5 scratch runs,
   B-route ruling owed), mirror PNG / promise screenshot /
   row12 / duplicate Shanks open (batch 59 seat 587); UNSET
   cells CARRY-UNCHANGED from batch 53, nothing upgraded,
   R1b 311-vs-484, R3 composition blocker, truncated-366
   correction restated (batch 59 seat 588).

The two instruments that can move the gating tree are
unchanged from v5 — a parameter-bearing author disclosure
and a Run A (optionally A+R1) verdict — both still
owner-gated, both still absent. Batch 54 seat 536 adds three
new pre-registration candidates (T1 non-HASH160 identity
reuse, T2 replaced/mempool-archived spend versions, T3
signed-message harvest), none run or authorised, and records
that no S-row was executed in batches 44–53; unrun theory
candidates are not new unknowns and do not enter the tree.
Nothing in the three verdict states assigns any gating
unknown to further enumeration.

## Method

Took agent 497's U0–U5 and supplier labels as the baseline,
applied only the verdict states recorded in the batch-50,
batch-54, and batch-59 READMEs, and re-stated each unknown
with: status after the delta, the observation that would
close it, and its supplier label — AUTHOR-ONLY, RUN-A-ONLY,
split, NEITHER, or PARENT-LEG (the parent/coordinator
live-browser and archival legs, a subtype of NEITHER kept
distinct so they are not stranded behind Gate A or Gate B).
Flip thresholds as carried: flipping N needs LR ≥ 20 (K over
N) or ≥ 30 (P over N); theme, closeness, silence, lag, 429,
and gating are LR = 1; statement-type observables cap at
≤ 10, below both flip bars (batch 54 seat 538). **No gap is
closed by absence**: an unrun leg, an unindexed post, an
UNSET cell, an unobserved negative control, a skipped gated
batch, and a gate closed for want of an owner line are all
reported as open, never as null.

## Evidence

### 1. Verdict states (inputs to this update)

| Batch | Verdict state (README) | What it bears on |
|---|---|---|
| 50 Synthesis v5 + Round 6 design (491–500) | 10/10 ran, cumulative 460, candidates 0, hits 0, CI 48936155522 GREEN. SYNTHESIS-V5 / GATE-A-UNAPPROVED / GATE-B-NO-GO. Weights K 6.4 / P 5.5 / N 88.1 verbatim, Δ = 0/0/0 batches 41–45 (494); gross 660,133, no unique total. Ranking v5: breakdown intake > author ask bundle-of-3 > MITM A+R1 > H2 hash lane > mirror residual > skip-N, all conditional/gated (491). Negative ledger v5: lanes never summed, gate negative controls OPEN, H1 closed-null, H2 designed-unrun, tiers priceable-with-unset-cells (492). Hints 29 rows, mirror PNG + promise screenshot + row12 missing as parent legs, breakdown INTAKE-NOT-LANDED, theme LR = 1 (493). GENERATOR-CLOSED provenance-only + DIR-N-SUBDIVIDED (494). GREY-DEMOTED-WEAK/NEAR-DEAD, never control-beating (495). MITM NOT READY, solver UNBUILT, G9/G11 open (496). Gap v5: no U0–U5 collapsed; U0/U1/U3/U4 AUTHOR-ONLY, U2/U5 split RUN-A-ONLY/AUTHOR-ONLY (497) | The baseline. Every label in this file is 497's unless a later verdict state moves it; none does |
| 54 Public-surface delta repeat (531–540) | 10/10 ran, cumulative 500, candidates 0, hits 0, CI 48937017476 GREEN. SURFACE-INCONCLUSIVE: delta since batch 43 = 0 on every reachable public surface; X replies, video metadata, Reddit-native legs unrun; SURFACE-NULL forbidden. Weights verbatim, LR = 1. X replies REPLIES-NOT-RUN + INTAKE-NOT-LANDED, 8 searches, Dec 11/12 posts unindexed, lag ≥ ~1.5 d, delta 0; parent live-browser leg restated, 28 URLs read-only (531). Video delta 0, metadata HTTP 429 again (6th seat blocked), leg UNRUN not null; Alliance 76 members delta 0 (532). Alliance/aggregators NO DELTA, grey-map + promise absent from all aggregators (533). Reddit/Bitcointalk 0/0/0, index blind to Reddit, parent Reddit-native leg unrun (534). privatekeys.pw/agntn NO DELTA (535). No S-row executed batches 44–53; T1/T2/T3 pre-registration candidates none run/authorised (536). Surface-gap ledger: 7 named legs with owner/close trigger, none dropped (537). Flip bars LR ≥ 20/30 above statement cap LR ≤ 10; grey-map grade B no slot value, promise TH/C (538). NO TRIGGER FIRED fail-closed (539). Batches 55–58 GATE-CLOSED-SKIP, seats 541–580 uncounted | U0/U1: no community channel, surface cannot close while legs unrun. Delta 0 on reachable surfaces closes nothing; every unrun leg is carried named. T1–T3 are unlicensed theory candidates (NEITHER), not unknowns |
| 59 Decision-pack + gate-state audit (581–590) | 10/10 ran, cumulative 510, candidates 0, hits 0, CI 48937156791 GREEN. DECISION-PACK-READY / ALL GATES CLOSED by absence of owner lines, not by evidence. Weights verbatim, LR = 1; authorises nothing. Gate A UNAPPROVED, A1–A5 absent (581). Gate B1 ABSENT/NO-GO, solver UNBUILT, G8/G9/G11 OPEN, B1 does not open B2 (582). Gate B2 ABSENT, G11 not granted, benchmark unmeasured, A+R1 ~+8% priceable only, no hours until G9 (583). H2 / tail p=10 / p=11 / Run C owner lines ABSENT, batches 55–57 GATE-CLOSED-SKIP, p≥12 dead, prerequisites A+R1 verdict + measured rate absent (584). Skipped seats 80 uncounted, none eligible now, every flip path sits in a skipped batch (585). Breakdown INTAKE-NOT-LANDED, surface INCONCLUSIVE, prize unmoved on the batch-51 record, trigger-only recheck (586). CONTROLS-OPEN-CARRIED, A/B/C unrun, mirror PNG / promise screenshot / row12 / duplicate Shanks open (587). UNSET CARRY-UNCHANGED, R1b 311-vs-484, R3 composition blocker, truncated-366 correction (588). Owner one-line options drafted, draft only (589) | Both tree-moving instruments still absent for want of an owner line. Gate closure by absence is not evidence against any U; the flip paths being inside skipped batches is a scheduling fact, not a result |

Net effect since v5: the surface watch repeated at delta 0
with its unrun legs intact, the decision pack was made
ready, and every gate stayed closed for want of an owner
line. Real candidates checked by the MITM lane remain 0;
author parameters received remain 0; weights did not move.

### 2. The exact remaining gap v6 — six unknowns, updated

Stated once, precisely:

> **Between the public material and the key stand the same
> six unknowns as Gap v5, in the same gating order, with no
> collapse and no replacement. (U0) Existence is still
> carried by the operational null at operative judgement
> weights K 6.4 / P 5.5 / N 88.1, verbatim across batches
> 50, 54, and 59 at LR = 1; the breakdown is still
> INTAKE-NOT-LANDED, the surface is SURFACE-INCONCLUSIVE
> with delta 0 on reachable surfaces only, and the prize is
> unmoved on the batch-51 record — schedule, coverage, and
> chain facts, not existence evidence. (U1) Construction
> direction is unresolved and subdivided inside N
> (GENERATOR-CLOSED provenance-only + DIR-N-SUBDIVIDED,
> batch 50 seat 494), with statement observables capped at
> LR ≤ 10 against flip bars of 20/30 (batch 54 seat 538)
> and no separation anywhere. (U2) Output type is
> unresolved; its fragment branch is priceable with UNSET
> cells CARRY-UNCHANGED and nothing upgraded (batch 59 seat
> 588), the solver is UNBUILT and Gates B1/B2 are closed by
> absence (batch 59 seats 582–583), while the non-fragment
> branches gained no instance. (U3) Pool and (U4) per-digit
> semantics remain unspecified — grey DEMOTED-WEAK/NEAR-DEAD
> and never control-beating (batch 50 seat 495), grey-map
> grade B with no slot value (batch 54 seat 538) — and the
> prepared asks that would collapse them remain unapproved,
> A1–A5 all absent (batch 59 seat 581). (U5) Completion
> encoding remains unspecified outside the fragment branch;
> inside it, H2 / tail p=10 / p=11 / Run C owner lines are
> all absent and p≥12 is dead (batch 59 seat 584). Two
> owner-gated instruments can move this tree — a
> parameter-bearing author disclosure (Gate A, unapproved)
> and a Run A / A+R1 verdict (Gate B, NO-GO, solver
> unbuilt) — and batch 59 records every flip path as sitting
> inside a skipped gated batch. Enumeration cannot: every
> lane in the three verdict states closed
> inconclusive-by-unrun-leg, priceable-only, carried-open,
> or gate-closed-by-absence.**

Per unknown: status, closing observation, supplier label.

**U0 — Existence: is there a fixed solution at all?**
Status: unchanged. Operative weights K 6.4 / P 5.5 / N 88.1
(judgement) verbatim in batches 50, 54, and 59; N remains
the operational null, not a measurement that no solution
exists. The three verdict states add no existence evidence:
breakdown INTAKE-NOT-LANDED (50/493, 54/531, 59/586),
surface SURFACE-INCONCLUSIVE with delta 0 reachable-only
(54/540), prize unmoved on the batch-51 record (59/586),
all gates closed by absence of owner lines rather than
evidence (59 verdict). Silence, lag, and gating are LR = 1.
*Closes it:* a coherent worked dummy example or other
parameter-bearing author disclosure; the breakdown *if* it
lands with parameters; an oracle hit from any lane
(existence proven retroactively). Computation cannot
collapse U0 downward: a Run A/A+R1 null would close only
the declared fragment extracts searched.
*Supplier: author, or a hit. Label: AUTHOR-ONLY (downward
closure by enumeration or by Run A null is not available).*

**U1 — Construction direction: key-first or puzzle-first?**
Status: unresolved, subdivided, statement-proof at flip
strength — carried from v5 without delta. GENERATOR-CLOSED
provenance-only + DIR-N-SUBDIVIDED (50/494); no new author
statement arrived (0 new indexed posts, replies unrun,
54/531); no extraction beat a control (grey never
control-beating, 50/495); statement cap LR ≤ 10 sits below
flip bars 20/30 (54/538), so no statement-type observable
can flip N even if one lands.
*Closes it:* a parameter-bearing author answer; a named
G-layer generator; the shape of a control-beating extraction
at LR ≥ 20/30; a Run A/A+R1 hit as a by-product of solving.
*Supplier: author (parameter-bearing), or a hit / separation
test. Label: AUTHOR-ONLY in practice; NOT closable by Run A
null, by provenance, or by any statement-type observable.*

**U2 — Output type, length, alphabet.**
Status: unresolved; fragment branch priceable with its
holes carried, other branches without instance. Fragment
branch: MITM NOT READY, solver UNBUILT, G9/G11 open
(50/496); Gate B1 ABSENT/NO-GO with G8/G9/G11 OPEN and B1
not opening B2 (59/582); Gate B2 ABSENT, benchmark
unmeasured, A+R1 Option 2 ~+8% over A priceable only, no
hours until G9 (59/583). UNSET cells CARRY-UNCHANGED from
batch 53, nothing upgraded; R1b 311-vs-484 and the R3
composition blocker restated, truncated-366 correction
carried (59/588) — measurement gaps, not zeros. Real
candidates checked by this lane: still 0. Non-fragment
branches: mirror residual and skip-N sit last in ranking
v5 behind closed gates (50/491), grey-map grade B with no
slot value (54/538) — gating facts, not nulls.
*Closes it:* author statement of output type/length/alphabet
closes U2 whole; a Run A verdict closes the fragment branch
for its declared scope exactly (hit decisive; null silent
on other branches and undeclared extracts), and an approved
A+R1 scope would extend that closure — a scope decision
still absent (59/582–583).
*Supplier: split. Label: fragment branch RUN-A-ONLY (R1
extension RUN-A/R1-ONLY, conditional on owner scope
approval); all other branches AUTHOR-ONLY. The UNSET cells
inside the pricing are NEITHER (§3) — measurement work that
neither the author nor a Run A verdict supplies.*

**U3 — Pool: what set of characters does the grey map
select from?**
Status: unspecified, no separation. Grey
DEMOTED-WEAK/NEAR-DEAD, never control-beating, revival
triggers only (50/495); grey-map absent from all
aggregators, repo ahead (54/533); grey-map grade B, no slot
value (54/538); surface inconclusive with the replies leg
unrun (54/531, 540). The pool-identity ask remains
unapproved — Gate A A1–A5 all absent (59/581) — and a pool
name alone was already caveated in v5 as insufficient and
authorising no run.
*Closes it:* author pool naming sufficient to route to a
tier plus, where required, the semantics of U4 (jointly
testable only); a worked dummy example showing the pool by
construction; a pre-registered control-beating extraction
at LR ≥ 20/30 — unmet at cumulative 510. A Run A hit
bypasses U3 without identifying the pool; a Run A null says
nothing about it.
*Supplier: author, or control separation. Label:
AUTHOR-ONLY in practice, jointly with U4; explicitly not
Run-A-closable and not assigned to enumeration.*

**U4 — Per-digit semantics: what does each grey digit
instruct?**
Status: unspecified, jointly locked with U3. No new grey
statement arrived (intake not landed, replies unrun,
54/531); theme LR = 1 (50/493); the mirror PNG is still
unarchived (50/493, 59/587), so the mirror asymmetry leg
remains unrunnable, not null; the mini-example ask remains
unapproved (59/581).
*Closes it:* worked dummy example; author parameter answer
jointly with U3; control-beating extraction at the U3 bar.
Run A bypasses U4 on a hit and is silent on a null.
*Supplier: author, or control separation. Label:
AUTHOR-ONLY in practice, jointly with U3; not
Run-A-closable. The mirror residue is a PARENT-LEG archival
gap (§3), and even a clean null there would close that lane
only, not U4.*

**U5 — Completion encoding: how does output become the
key?**
Status: unspecified outside the fragment branch; inside it,
settled as far as pricing can settle it, with every
execution gate still closed by absence. H1 closed-null with
counts recovered and H2 designed-unrun (50/492); H2 / tail
p=10 / p=11 / Run C owner lines all ABSENT, batches 55–57
GATE-CLOSED-SKIP, p≥12 dead, prerequisites (A+R1 verdict +
measured rate) both absent (59/584). Hash/KDF/head-rule/
token-repair completion under non-fragment U2 branches
remains exactly as unspecified as at v5.
*Closes it:* author statement (hash, placement, head rule);
Run A for the placement sub-unknown inside the fragment
branch (hit decisive; null closes declared placements only,
R1 only under the unapproved A+R1 scope); oracle hit through
any declared combination. An H2, tail, or Run C execution,
if ever authorised, would close its declared cells only.
*Supplier: split. Label: placement sub-unknown RUN-A-ONLY
(R1 extension conditional as in U2); all other completion
AUTHOR-ONLY. The H2 / tail p=10 / p=11 / Run C execution
gates are NEITHER (§3) — owner decisions neither the author
nor Run A supplies; p≥12 is dead, not deferred.*

**Demoted, not unknowns (triggers still unfired):** generator
/ tool identity (GENERATOR-CLOSED provenance-only, 50/494),
grey extraction (DEMOTED-WEAK/NEAR-DEAD, 50/495), mirror
residual and skip-N (ranked last, gated, 50/491), close
claims (LR = 1, 54/532), S-rows (none executed batches
44–53, 54/536), T1/T2/T3 theory candidates (none
run/authorised, 54/536). NO TRIGGER FIRED (54/539). The
promised breakdown remains the only dated candidate trigger;
through batch 59 it has not landed, and unless it carries
parameters it is LR = 1.

### 3. Open legs — named, not null, with suppliers

These are the residues that must not be read as negative
results. None is author-only and none is Run-A-only;
mislabelling any of them as either would strand it. Closed
since v5 and removed from this list: none — batch 54
seat 537 carries 7 named surface legs with none dropped,
and batch 59 seats 587–588 carry provenance, controls, and
UNSET items unchanged. That is itself the v6 finding: the
open-leg list did not shrink.

| Leg | Status after batches 50/54/59 | What closing it would and would not do | Supplier label |
|---|---|---|---|
| **Live-browser provenance: X top-level + replies** | REPLIES-NOT-RUN + INTAKE-NOT-LANDED; 8 searches, Dec 11/12 posts unindexed, lag ≥ ~1.5 d, delta 0 (54/531); parent live-browser leg restated, 28 URLs read-only; surface INCONCLUSIVE carried (59/586) | Could contain a parameter-bearing author statement, judged then under the pre-registered classification (statement cap 10; flip only via corroborating test LR 20/30); expected content otherwise theme/social at LR = 1. Closing it upgrades surface coverage above SURFACE-INCONCLUSIVE; it does not by itself close any U. Index absence closes nothing | **PARENT-LEG** (live browser) — not a seat search, not author contact, not Run A |
| **Live-browser provenance: mirror PNG, promise screenshot, row12 source** | Mirror PNG + promise screenshot + row12 missing, parent legs (50/493); still open at batch 59 (59/587); grey-map + promise absent from all aggregators (54/533) | Archiving makes the mirror asymmetry leg runnable and the hint rows citable as sourced; neither outcome identifies pool or semantics (U3/U4) without separation at LR ≥ 20/30. Until landed, these rows are not citable as sourced and the legs are unrun, not null | **PARENT-LEG** (live-browser download / archival) |
| **Video metadata (429) + Reddit-native** | Video delta 0, metadata HTTP 429 again, 6th seat blocked, leg UNRUN not null (54/532); Reddit/Bitcointalk 0/0/0 with index blind to Reddit, parent Reddit-native leg unrun (54/534) | Metadata or Reddit-native content, if ever reachable, is expected theme/social at LR = 1 unless it carries a reconstructible method claim with parameters. Neither can close a U by existing; SURFACE-NULL stays forbidden while they are unrun | **PARENT-LEG** (retry / native check) — not null, not author-only, not Run-A-only |
| **Duplicate Shanks** | Open provenance item carried at batch 59 (59/587); one of the 7 named surface legs (54/537) | Closing it settles a provenance duplication; it bears on record hygiene, not on U0–U5 | **NEITHER** — provenance carry; supplier not stated in the three READMEs, so not assigned to author, Run A, or parent here |
| **Gate negative controls A/B/C** | Controls OPEN (50/492); CONTROLS-OPEN-CARRIED unchanged, A/B/C unrun (5 scratch runs, B-route ruling owed) (59/587) | Observed controls would prove the gates fail when they should, closing the gate items; they bear on instrument trust, not on U0–U5. Scratch runs and green CI without observed controls do not close this by absence of failure | **NEITHER** — coordinator/CI maintenance plus an owed B-route ruling; not author, not Run A |
| **UNSET tier cells + deferred rows** | Tiers priceable-with-unset-cells (50/492); UNSET CARRY-UNCHANGED from batch 53, nothing upgraded, R1b 311-vs-484, R3 composition blocker, truncated-366 correction (59/588) | Filling them completes the price list and settles Run C scope inputs; it tests nothing and moves no U. An UNSET cell read as zero would understate a tier's price — the exact error the pricing seats forbid | **NEITHER** — measurement/maintenance seats; neither author-supplied nor Run-A-supplied |
| **Solver build + session gates (G8/G9/G11)** | MITM NOT READY, solver UNBUILT, G9/G11 open (50/496); Gate B1 ABSENT/NO-GO, G8/G9/G11 OPEN (59/582); Gate B2 ABSENT, G11 not granted, benchmark unmeasured, no hours until G9 (59/583) | A build commission plus measured benchmark would make Run A executable and priceable in hours; it would not by itself close any U — only the run's verdict touches U2/U5 | **NEITHER** — owner build/session decisions; not author-only, and prior to (not supplied by) Run A |
| **H2 / tail p=10 / p=11 / Run C execution gates** | H2 designed-unrun (50/492); owner lines all ABSENT, batches 55–57 GATE-CLOSED-SKIP, p≥12 dead, prerequisites A+R1 verdict + measured rate absent (59/584) | Authorised execution would close each lane's declared cells (hit decisive for those cells; null scope-bound, silent on U0–U5 generally). Until a gate opens, each is a design, not a result, and its absence from the ledger is not a null | **NEITHER** — owner execution decisions; not author-only, not Run-A-only |
| **S-row / T1–T3 theory licensing** | No S-row executed batches 44–53; T1 non-HASH160 identity reuse, T2 replaced/mempool-archived spend versions (step-0 paper-kill cheapest), T3 signed-message harvest — none run/authorised (54/536) | Any of these, if ever licensed and run, closes its own declared scope at most; a positive in a key-recovery lane would bypass U0–U5, a null would be silent on them. Unlicensed is not null, and none is a seventh unknown | **NEITHER** — owner/coordinator licensing decision per lane |
| **Skipped gated batches** | Batches 46–49 and 55–58 GATE-CLOSED-SKIP; 80 seats uncounted, all late-run eligible-conditional, none eligible now; every flip path sits in a skipped batch (59/585) | A late run under an opened gate is where a flip could occur; the skip itself is a scheduling fact at LR = 1, not evidence about any U | **NEITHER** — owner gate decisions (one line moves one gate, 59/589) |

Secondary bookkeeping gaps carried by name, none gating and
none to be promoted into the tree: gross 660,133 is workload
only with no unique total (50 verdict); the seat-259 fold
5.6/3.4/91.0 carried unresolved (50/494); Reddit index
blindness (54/534 — repeated censuses are one blind
instrument re-read, not independent negatives); aggregator
lag with the repo ahead of all copies (54/533, 537);
watch recheck is trigger-only with single-seat detectors,
no calendar rounds (59/586). Suppliers are parent, owner,
or maintenance as labelled in their batches; none is
enumeration work toward U0–U5.

### 4. Supplier labels, consolidated

**AUTHOR-ONLY gaps** (closable only by a parameter-bearing
author disclosure, or by a hit/separation test that 510
seats have not produced; prepared asks exist, Gate A
A1–A5 all absent, no contact made): U0 existence
(downward), U1 construction direction, U3 pool, U4
per-digit semantics (jointly with U3), U2 non-fragment
output branches, U5 non-placement completion
(hash/KDF/head rule/token repair), breakdown content,
G-layer generator naming, token fork, pool identity, a
sourced skip-N. Silence, refusal, theme answers, indexing
lag, and a not-yet-landed breakdown are pre-priced LR = 1;
a statement alone caps at 10 and cannot flip N.

**RUN-A-ONLY gaps** (closable only by the frozen
computation's verdict; priceable only, solver UNBUILT, run
NOT STARTED, Gates B1/B2 closed by absence): the U2
fragment branch for its declared scope and the U5 placement
sub-unknown inside it. Hit solves and bypasses U0–U5
without identifying U3/U4; null closes exactly the declared
extracts searched and is silent on U0/U1/U2-non-fragment/
U3/U4. The R1 extension (A+R1 ~+8% over A, batch 59
seat 583) would widen this label to RUN-A/R1-ONLY only if
the owner approves that scope; B1 does not open B2
(59/582), and no hours exist until G9.

**NEITHER — do not strand these behind Gate A or Gate B:**
gate negative controls A/B/C and the owed B-route ruling
(coordinator/CI/owner), UNSET tier cells with the R1b
311-vs-484 and R3 composition items (measurement), solver
build/session gates G8/G9/G11 (owner), H2 / tail p=10 /
p=11 / Run C execution gates (owner), S-row/T1–T3 licensing
(owner/coordinator), duplicate Shanks provenance, and the
skipped-batch late-run eligibility itself. Each closes its
own leg at most.

**PARENT-LEG — live-browser provenance, a NEITHER subtype:**
X top-level + replies (28 URLs, read-only), mirror PNG
download, promise screenshot, row12 source, video-metadata
retry, Reddit-native check. Each closes its own leg at
most; only a parameter found inside replies/video/Reddit
could touch the gating tree, and then only under the
pre-registered classification. None of these legs is closed
by index absence, HTTP 429, or repetition of an index-blind
census; while they stand unrun, SURFACE-NULL is forbidden.

**Minimal sufficient information, v6:** unchanged in form
from v5. Author-supplied (any one): worked dummy example +
endpoint declaration; any true fragment inside Run A's
declared scope (R1 lengths only under approved A+R1 scope);
scalar interval ≤ 2^90 with containment reason (none
derivable as enumerated); full preimage + hash or
passphrase + KDF. Computation-supplied (any one): Run
A/A+R1 hit; control-beating extraction at LR ≥ 20/30 naming
U2/U1. The breakdown counts only to the extent it contains
one of these. There is no further path: intake, surface,
maintenance, pricing, and decision-pack rounds each closed,
capped, deferred, priced, or carried their space without
separation.

## Candidates checked

0. No candidate was constructed, checked, or printed in this
seat. Counts cited are the batch-50/54/59 READMEs' own, in
their separate ledgers.

## Hits

0. Puzzle remains NOT SOLVED at cumulative 510 (batch-59
README: 10/10 ran, cumulative 510, candidates 0, hits 0, CI
48937156791 GREEN). Prize unmoved on the batch-51 record
(batch-59 seat 586).

## Verdict

**NOT SOLVED, and the gap is the same tree with a ready
decision pack attached.** Gap v5's six unknowns all stand
after batches 50, 54, and 59: existence on the operational
null at operative K 6.4 / P 5.5 / N 88.1 (judgement,
verbatim, LR = 1; breakdown not landed, surface
inconclusive), direction unresolved and subdivided inside N
with statement observables capped below flip strength,
output type unresolved with its fragment branch priceable
(UNSET cells carried unchanged, solver unbuilt, Gates B1/B2
closed by absence) and its other branches without instance,
pool and semantics unspecified without separation (grey
demoted, never control-beating), completion unspecified
outside Run A's searchable placement (H2/tail/Run C gates
absent, p≥12 dead). Author-only gaps and Run-A-only gaps
are labelled as such in §4 and must not be assigned to
enumeration; live-browser provenance legs are PARENT-LEG,
and controls, UNSET cells, build/session gates, execution
gates, and theory licensing are NEITHER — all open, none
closed by absence, and the open-leg list did not shrink
since v5. Gate A is prepared and unapproved (A1–A5 absent);
Gate B is priced (A+R1 ~+8% over A) and NO-GO with the
solver unbuilt; every flip path sits in a skipped gated
batch. Nothing in the three verdict states moved a weight,
flipped a direction, or authorised a run or a contact.

## Next step

1. Owner Gate A (author ask): approve or decline the
   prepared bundle as one line moving one gate (batch 59
   seat 589 drafts the wording); judge any reply, breakdown
   landing, or silence by the pre-registered classification,
   theme and silence at LR = 1. No contact is authorised by
   this file.
2. Owner Gate B (MITM): commission the build first (G8/G9/
   G11), then the run, at the A+R1 scope or frozen Run A
   alone, or record doing-neither as the explicit decision
   it is. Batches 46–47 stay late-run eligible-conditional
   until this gate opens; B1 does not open B2.
3. Parent legs, independent of both gates: run or explicitly
   waive the X top-level + replies list, the video-metadata
   retry, and the Reddit-native check, since surface cannot
   close above SURFACE-INCONCLUSIVE without them; land the
   mirror PNG, promise screenshot, and row12 source so
   provenance rows are citable. Report each as
   run-with-counts or still-unrun, never as null by default.
4. Neither/maintenance legs, own lines only: observe gate
   negative controls A/B/C (B-route ruling first) so the
   landed gates are proven to bite; fill or explicitly carry
   the UNSET tier cells, the R1b 311-vs-484 item, and the R3
   composition blocker before any Run C scope; decide the
   H2 / tail / Run C execution gates on their priced designs
   or leave them named unexecuted; license or decline
   T1–T3 on paper (T2 step-0 paper-kill cheapest); carry
   duplicate Shanks and the seat-259 fold by name. Reopen
   triggers stand: parameter-bearing author answer,
   control-beating extraction at LR ≥ 20/30, Run A/A+R1
   verdict, breakdown landing with parameters, or funds
   moving. Watch recheck stays trigger-only (batch 59
   seat 586), no calendar rounds.
