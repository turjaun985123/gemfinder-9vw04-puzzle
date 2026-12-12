# Agent 297 — Gap v3: the unknowns after 290 seats

Seat 297, batch 30 (synthesis v3). Analysis only; no script, no
local run, no candidate constructed or printed, no shared file
edited, no author contact, no commit from this seat.

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**

Sources: batch READMEs 21–29 (the verdict states, per agent-290
§6 entry gate for this seat), agent 197 (Gap v2, the baseline
being updated), and agent 290 §§0, 5–6 (flip thresholds, weight
discipline, this seat's close rule). Sibling batch-30 files were
not read or used; nothing here is derived from sibling wish-lists.

## Hypothesis

Gap v2 (agent 197) stated six unknowns in gating order: (U0)
existence of a fixed solution, (U1) construction direction, (U2)
extraction output type/length/alphabet, (U3) pool, (U4) per-digit
semantics, (U5) completion encoding. Ninety seats later (batches
21–29, each 10/10 ran, cumulative 290, hits 0 throughout), **no
unknown has collapsed, and none has been replaced by a new one.**
What changed is the *price and testability* of the branches under
them: the fragment branch of U2/U5 is now a frozen, priced,
synthetic-proven computation (Run A) that has still never run on
real candidates; both options under U1 are now strained as
simulated, leaving an operational null in the lead; U3/U4's last
declared residual cells are enumerated null; and every side door
reopened since v2 — generator, encoding zoo, algebra — has closed
again as enumerated or conditional-only. The gap is therefore the
same tree with harder edges and exactly two live instruments that
can move it: **the author** (parameter-bearing answer / worked
example / the promised breakdown, if it carries parameters) and
**Run A** (hit solves; null closes the frozen fragment set). Both
are owner-gated. Nothing assignable to Round 4 enumeration closes
a gating unknown; §4 labels each gap with its only supplier.

## Method

Took agent 197's U0–U5 as the baseline, applied only the verdict
states recorded in the batch 21–29 READMEs (not sibling prose),
and re-stated each unknown with: current status, the observation
that would close it, the LR/separation that observation must
carry to count, and who can supply it. Counts are the READMEs'
own, kept in separate ledgers (oracle / census / simulation /
surface / algebra / synthetic) and never summed into one coverage
number (agent-290 §4). Weights are judgement, labelled as such.

## Evidence

### 1. Verdict states, batches 21–29 (inputs to this update)

| Batch | Verdict state (README) | What it bears on |
|---|---|---|
| 21 MITM fragment solver (201–210) | Design READY, real run NO-GO until CI gates; synthetic proofs only, real candidates checked 0, hits 0. CI 48925898510 GREEN after one RED. Owner-PC command spec frozen (210) | U2(c)/U5: fragment branch priced and proven on synthetic material; untested on the real set |
| 22 Fragment census expansion (211–220) | Census/pricing only, oracle 0, hits 0. F = 169 real vs controls 202/254/267/228; p ≥ 12 dead at family scale; L24–28 MITM infeasible (memory-bound); tiers R0 frozen F169, R1 L37–40; decision rules D1–D8. CI 48926232343 GREEN | U2: length/placement space priced; real yield below every control — no separation. U3/U4: census-level null |
| 23 Grey residual 9 cells (221–230) | All 9 residual cells null as enumerated; generated 71,777, checked 35,239, duplicates 36,538, truncated 0, hits 0, relation_hits 0. CI 48926512066 GREEN first push | U3/U4: last declared residual semantics closed as enumerated; grey demoted further |
| 24 Digit generator round 2 (231–240) | All simple RNG/spreadsheet/constrained models rejected as sole mechanism; generator CLOSED, provenance-only (240). Oracle checked 19,022, hits 0; ~99k simulated streams, no full match. CI 48927716865 GREEN after five REDs | Demoted label stays demoted; no U reopens via generator identity (197: I(key; generator \| digits) = 0) |
| 25 Key-first retrofit simulation (241–250) | Key-first K-STRAINED as simulated; weights K 10.2 / P 6.5 / N 83.4 (judgement, 249). Sims ~140k, oracle 0, hits 0. CI 48929721987 GREEN | U1: key-first option strained (embedding fingerprint from filler, token-twice grind infeasible, tweak families fail) |
| 26 Puzzle-first construction (251–260) | P-STRAINED as simulated; D-BOTH-STRAINED, null leads, K 6.4 / P 5.5 / N 88.1 (judgement, 259). Oracle checked 324, hits 0. CI 48930083342 GREEN first push | U1: puzzle-first option also strained; U0 repriced operationally (see §2, U0) |
| 27 Public surface (261–270) | SURFACE-NULL (index); prize UNMOVED 2026-12-12 (268, two explorers); no new operational item in public index; X replies unindexed (live-browser flag for parent); one video metadata unreachable (429); close claims LR 1, unreconstructible. Oracle 0, hits 0. CI 48930438893 GREEN | U0/U1: no community channel; two named surface gaps remain unrun, not null (§3) |
| 28 Encoding zoo round 2 (271–280) | ENC-NULL-AS-ENUMERATED; checked 83,432, truncated 0, hits 0, relation 0; seat 274 pixel leg PIL_MISSING (unrun, not null). New author post 2026-12-12: breakdown promised "next week". CI 48930753420 GREEN first push | U2/U5: encoding options null as enumerated; one leg unrun. Author channel: a dated promise, LR = 1 until it lands with parameters (290 §0) |
| 29 Algebraic lanes (281–290) | ALG-CONDITIONAL-ONLY; **no interval derived**; oracle checked ~39,930 + 808 point checks, hits 0; negation tiling reprices MITM giant 2^31.514 → ~2^30.6 (conditional pricing, T2); GLV/kangaroo/rainbow closed for this shape. CI 48931520740 GREEN after two REDs | U2(e)/U5: interval/BSGS branch still has no instance; algebra supplied pricing, not an actionable object |

Net effect since v2: Round 3 (batches 21–29) did to the
*branches* what Round 2 did to the *themes* — it priced, froze,
or closed them as enumerated — while the six unknowns themselves
stand exactly where agent 197 left them. The one structural
advance is that U2(c) graduated from "decidable in principle"
(190/197) to "decidable by one frozen run" (210/220) — and that
run has not happened: real candidates checked by the MITM lane
remain 0.

### 2. The exact remaining gap v3 — six unknowns, updated

Stated once, precisely:

> **Between the public material and the key stand the same six
> unknowns as Gap v2, in the same gating order, with three
> status changes. (U0) Existence is now carried by an operational
> null at judgement weight N ≈ 88.1% against K ≈ 6.4% / P ≈ 5.5%
> (259) — a statement about the two simulated construction
> families, not a measurement that no solution exists. (U1)
> Construction direction is unresolved with both options strained
> as simulated (K-STRAINED batch 25, P-STRAINED batch 26):
> D-BOTH-STRAINED. (U2) Output type is unresolved, but its
> fragment branch is now a frozen computation — Run A, R0,
> L = 36, grand-union F = 169, placements p = 2..9 (210/220) —
> while shorter fragments are priced infeasible or dead
> (L24–28 memory-bound, p ≥ 12 dead at family scale, 216/217),
> the encoding-zoo options are null as enumerated (batch 28),
> and the interval option still has no derived instance
> (batch 29). (U3) Pool and (U4) per-digit semantics remain
> unspecified, with the last nine declared residual cells null
> (batch 23) and real census yield below every control
> (F = 169 vs 202/254/267/228, batch 22). (U5) Completion
> encoding remains unspecified except inside Run A, where
> placement is searchable by construction; checksum algebra
> owns no digit (282), prefix/suffix constraints leave the
> interior dominant (287), and hash160 is inert beyond the
> pubkey (288). Two instruments can move this tree — a
> parameter-bearing author disclosure and Run A's verdict — and
> both await owner approval. Enumeration cannot: every
> enumerated family since v2 has closed null, strained, or
> conditional-only.**

Per unknown: status, closing observation, required
LR/separation, supplier. Flip thresholds throughout are
agent-260 §4 via agent-290 §0, pre-registered: flipping N off
the top needs **LR ≥ 20 (K over N) or ≥ 30 (P over N)**,
reachable only by (i) a pre-registered control-beating
extraction, (ii) a parameter-bearing author answer, or (iii) a
hit. Theme hints, closeness claims, and GIFs are LR = 1. A
further null batch moves weights by at most the capped update
Δlog₁₀ N ≤ +0.05 once per batch (290 §5) — nulls cannot compound
into confidence.

**U0 — Existence: is there a fixed solution at all?**
Status: repriced, not resolved. Agent 186's v2 models
(verified-solvable ~20% / fixed-but-flawed ~50% / no fixed
solution ~30%, judgement) are superseded operationally by seat
259's K 6.4 / P 5.5 / N 88.1, where N is the *operational* null
— neither simulated construction family fits well — and must not
be read as "88% no solution exists": an unsimulated construction
or a flawed-but-fixed one (186's model B) sits inside N as
defined. Batches 27–29 added no existence evidence either way:
prize unmoved (268), surface null, algebra conditional-only.
*Closes it:* a worked grey-map mini-example on dummy material
(coherent example collapses the no-solution and most of the
underspecified mass; refusal or theme-answer reprices them up —
still the single highest-value ask, 186 §6 via 197); a
parameter-bearing author answer (flip instrument (ii); to flip
N it must carry LR ≥ 20/30 against the family it supports, which
a stated pool/semantics/output-type does by construction and a
theme statement, LR = 1, does not); the promised breakdown
*if* it lands with parameters (same test; theme/closeness
content changes nothing, 290 §0); an oracle hit (existence
proven retroactively). Computation cannot collapse U0 downward:
batches 23/24/28/29 exhaust enumerated families, not the
unenumerated rule space.
*Supplier: author, effectively only. Label: AUTHOR-ONLY.*

**U1 — Construction direction: key-first or puzzle-first?**
Status: both options strained as simulated — the v2 "key-first
best fit, puzzle-first live second" ordering no longer holds at
useful strength. Key-first (batch 25): embedding fingerprint
comes from filler not key (241), token-twice grind infeasible
(242), tweak families fail (247); manual A-skip survives (248).
Puzzle-first (batch 26): passphrase expansion does not predict
(251), skip-native strained (252), manual rejected as sole
mechanism (255), token construction beats grind but timeline
strained (257); old-wallet LR ~10.5 (258) is the strongest
single directional number and still below the LR ≥ 20 flip
threshold. Result D-BOTH-STRAINED, K 6.4 / P 5.5 / N 88.1 (259,
judgement), carried verbatim through batches 27–29; batch 27's
"flawed favoured ~3:1 over metering" is judgement at LR far
below flip strength and moves nothing.
*Closes it:* one author answer — did `9vw04` exist before the
grid, or was it taken from the key (189 §5.1 via 197) — at flip
strength if parameter-bearing; the *shape* of a control-beating
extraction (WIF-shaped ⇒ K, frame-shaped ⇒ P, 189 §5.3), which
requires separation beating M/G/N/shuffled controls under a
pre-registered pipeline at the syntheses' corrected threshold
and LR ≥ 20 (K) / ≥ 30 (P) against N; a Run A hit (fragment
truth is consistent with a WIF-shaped output and reprices K up
decisively as a by-product of solving). Simulation rounds
beyond 25/26 cannot close U1: both families are strained *as
simulated*, and re-simulating variants only re-prices the same
judgement weights.
*Supplier: author (one question), or a hit. Label: AUTHOR-ONLY
for practical purposes; computation only via Run A hit or a
control-beating extraction that 290 seats have not produced.*

**U2 — Output type, length, alphabet.**
Status: unresolved; branches priced. (a) Full 52-char WIF: no
new evidence. (b) 36-char preimage frame hashed to the key:
still weak (140 via 197); batch 28's zoo (base conversions,
pair→byte, colour stream, phonetic, coordinate, musical/
keyboard, QR/barcode, stego residuals) is ENC-NULL-AS-ENUMERATED
at 83,432 checked — no encoding option separated, and the one
unrun leg (274 pixel, PIL_MISSING) is a gap in the census, not
a live branch (§3). (c) ≥29-char WIF fragment: now the frozen
Run A — R0, L = 36, F = 169 grand union, p = 2..9, synthetic
e2e proven (206), negative controls deterministic (208),
checkpoint/sealed-hit protocol specified (209), owner-PC spec
frozen (210); census tiers and pricing corrected (216–220),
with L24–28 infeasible at any F ≥ 1 (217), p ≥ 12 dead at
family scale (216), and L37–40 held as R1 behind gates
(218/220). Real candidates checked by this lane: **0**. (d)
20-char middle/passphrase material: unchanged, dead as a
fragment, live only inside (b). (e) Scalar interval for
BSGS/kangaroo: batch 29 derived **no interval** — containment
fails (283), metadata shortfall > 86 bits (284), kangaroo
conditional-only (285), small-factor unobservable (286),
GLV/kangaroo/rainbow closed for this shape (289). The interval
branch has no instance and no priced path to one.
*Closes it:* author statement of type/length/alphabet (186 §6.2
via 197 — flip instrument (ii) at LR ≥ 20/30 if it names a
family); **Run A's verdict** for branch (c) as frozen — a hit
is decisive (solves, and retroactively names the output type);
a null closes exactly the R0 fragment set at p = 2..9, is
silent on (a)/(b)/(d) and on undeclared extracts, and moves
weights by at most the capped null Δ. No other computation
closes any part of U2: zoo/algebra rounds have enumerated their
spaces null or conditional.
*Supplier: author fully; computation for branch (c) only, via
Run A. Label: AUTHOR or RUN A — not Round 4 enumeration.*

**U3 — Pool: what set of characters does the grey map select
from?**
Status: unspecified, census-negative. Batch 22's expansion
(grey extracts L29–40, scan extracts, mirror/dihedral,
post-text/token-frame) reproduced the anchor F = 169 real
against controls 202/254/267/228 — real yield *below* every
control, i.e. separation in the wrong direction; dedupe excess
is also real-side (161). No pool declared since v2 has beaten,
or matched, its controls.
*Closes it:* author answer or dummy worked example (shows the
pool by construction); a pre-registered extraction beating all
controls (M/G/N/shuffled) at the corrected threshold with
LR ≥ 20/30 against N — the flip instrument (i) bar, unmet in
290 seats. Further pool variants without a new pool *idea*
only enlarge a census whose real side already trails controls.
*Supplier: author, or control separation. Label: AUTHOR-ONLY
in practice; enumeration explicitly not assigned.*

**U4 — Per-digit semantics: what does each grey digit instruct?**
Status: unspecified, residual cells exhausted. Batch 23 closed
the nine declared residual cells (pool-restricted next-matching,
seek-order, source-sequence, traversal match scans, before-match
take, word-level pool, chunk coordinate/count, hybrid
state/boundary) — all null as enumerated, 35,239 checked,
truncated 0, relation_hits 0. Grey digits as shifts remain
author-retracted; as a selection-and-order map they remain
author-asserted and parameter-free (197, unchanged).
*Closes it:* dummy worked example (the only ask specifying
semantics without touching real material); author parameter
answer; control-beating extraction at the U3 bar. U3/U4 remain
jointly testable only: a null kills a (pool, semantics) pair,
which is why nine more cells bought closure of those cells and
nothing about the unenumerated pairs.
*Supplier: author, or control separation. Label: AUTHOR-ONLY
in practice; enumeration explicitly not assigned.*

**U5 — Completion encoding: how does output become the key?**
Status: unspecified except where Run A makes it searchable.
Inside branch U2(c), placement p = 2..9 is union-searched by
construction (210/220), tail attainability p = 10..16 is gated
by an O(R) pre-check (205), and negation tiling reprices the
giant side ~2^31.514 → ~2^30.6 (289) — conditional pricing
(T2), routed to seat 296, changing no verdict. Outside Run A:
checksum algebra owns no digit and CRT adds no constraint
(282); prefix/suffix taxes leave the interior dominant (287);
hash160 is inert beyond the pubkey (288); pubkey relations
round 2 found nothing actionable (281). Hash/KDF completion
under U2(b) remains exactly as unspecified as at v2, and hash
lanes still admit no separation metric — a null there is weak,
a hit needs every parameter simultaneously.
*Closes it:* author statement (hash named, placement named,
head rule sourced); Run A for the placement sub-unknown under
U2(c) (hit decisive; null closes R0 placements only); oracle
hit through any declared combination. Algebra rounds cannot
close U5: batch 29's outputs are conditional on the very
assumptions U5 names.
*Supplier: author generally; Run A for fragment placement.
Label: AUTHOR or RUN A.*

**Demoted, not unknowns (carried verbatim, triggers unfired):**
mirror (imagery-only, 160), rainbow (vocabulary-only, 170;
re-closed for this shape by 289), Shanks/BSGS (pointer-only,
180; no interval derived, batch 29), digit generator (CLOSED,
provenance-only, 240; batch 24), mask-middle head/hash axes
(weak, 140), encoding zoo as enumerated (batch 28), algebra as
enumerated (batch 29). Each revives only on its named trigger —
an author disclosure naming the operation/parameter, a
published target hash or interval with containment, an
evidenced seed=key link — none of which fired in batches
21–29. The promised breakdown (batch 28 README) is the only
dated candidate trigger on the calendar; until it lands, and
unless it carries parameters, it is LR = 1.

### 3. Secondary gaps — real, named, and not gating

These are unknowns in the bookkeeping sense. None blocks
solving, none may be promoted into the tree, and each is
labelled with its supplier so Round 4 does not inherit them as
enumeration work:

- **Run A gate state.** Whether seat 210's gates (CI-green
  commit, RELATION_HIT fix, census assertion, self-test,
  benchmark, checkpoint/sealed-hit, owner approval) are each
  evidenced or open is seat 296's question, not this seat's;
  from the READMEs alone: design READY (21), spec frozen
  (210/220), real run NO-GO then and unrun since, real
  candidates 0. *Closes by:* 296's re-evidence + owner
  decision B. *Supplier: owner/coordinator. Not enumeration.*
- **Author breakdown content and date.** Promised 2026-12-12
  for "next week" (batch 28 README); no landing is recorded in
  the batch 21–29 READMEs. *Closes by:* it landing; parameter-
  bearing content is a named trigger authorising one bounded
  pre-registered follow-up, theme content is LR = 1 (290 §0).
  *Supplier: author. Label: AUTHOR-ONLY; watch as surface item,
  no contact authorised by this file.*
- **Seat 274 pixel leg (PIL_MISSING).** Stego pixel leg unrun,
  not null (batch 28 README). *Closes by:* one bounded re-run
  with the dependency present, truncated = 0, counts only.
  Even a clean null there closes one zoo leg; it cannot move
  U2/U5. *Supplier: computation, maintenance-class.*
- **X replies unindexed; one video metadata unreachable (429)**
  (batch 27 README). Surface coverage gaps, flagged for the
  parent's live-browser route. *Closes by:* a live-browser
  check or the metadata becoming reachable; expected content
  class is theme/social-proof at LR = 1 unless parameters
  appear. *Supplier: parent/owner channel. Not a seat search,
  no author contact implied.*
- **R1 tier (L37–40) and L41–44 attainability** (218/220):
  priced and gated behind R0's verdict by decision rules
  D1–D8. *Closes by:* Run A null plus a seat-296 re-freeze with
  reasons — silence means the frozen spec stands (290 §6).
  *Supplier: Run A verdict first, then owner. Not Round 4
  pre-work.*

### 4. Minimal sufficient information, v3

Unchanged in form from v2 (197 §4); updated in status. Anything
less leaves a gating unknown open.

**Author-supplied (any one):** (1) one worked dummy example +
endpoint declaration (collapses U0's no-solution mass, U3, U4,
U2, U5; U1 falls out of output shape) — still the highest-value
ask; (2) any ≥29-char true WIF fragment, placement unknown in
p = 2..9 acceptable (Run A union MITM) — bypasses U0–U5; a
20-char fragment still does not suffice; (3) a scalar interval
of width ≤ 2^90 with a containment reason — batch 29 confirms
none is derivable from public material as enumerated, so this
can now only arrive by disclosure; (4) the full 36-char
preimage + hash construction, or passphrase + KDF. The
promised breakdown counts toward this list **only** to the
extent it contains one of these; a breakdown of theme,
history, or closeness is LR = 1 and leaves every unknown
standing.

**Computation-supplied (any one):** (1) **a Run A hit** — the
only computation-only path that solves rather than closes; its
null is the strongest unaided closure available and is silent
on U0/U1/U2(a,b,d)/U3/U4. (2) A control-beating extraction at
LR ≥ 20/30 against N with output shape naming U2/U1 — unmet in
290 seats, real yield currently below controls. There is no
third computation path: generator, zoo, and algebra rounds have
each closed their enumerated spaces, and re-running them wider
without a named trigger is census enlargement, not gap closure.

**Community-supplied:** a disclosed checkable near-miss method,
or archival material firing a demoted label's trigger. Batch 27
found the public index empty of operational items and close
claims unreconstructible at LR 1; this channel remains empty,
with two named coverage gaps (§3) that are the parent's to
close, not a seat's.

## Candidates checked

0. No candidate was constructed, checked, or printed in this
seat. Counts cited are the batch 21–29 READMEs' own, in their
separate ledgers.

## Hits

0. Puzzle remains NOT SOLVED after 290 seats. Prize unmoved as
of 2026-12-12 (batch-27 README).

## Verdict

**NOT SOLVED, and the gap is the same tree with harder edges.**
Gap v2's six unknowns all stand: existence carried by an
operational null (N ≈ 88.1% vs K 6.4 / P 5.5, judgement, 259 —
not a no-solution measurement), construction direction
D-BOTH-STRAINED (batches 25–26), output type unresolved with
its fragment branch frozen as unrun Run A (R0, F = 169,
p = 2..9; real candidates checked 0) and its interval branch
instanceless (batch 29, no interval derived), pool and
semantics unspecified with residual cells null and real yield
below controls (batches 22–23), completion unspecified outside
Run A's searchable placement. Generator CLOSED (24), surface
NULL (27), zoo ENC-NULL-AS-ENUMERATED (28), algebra
ALG-CONDITIONAL-ONLY (29): no side door reopened. Exactly two
instruments can move the tree — a parameter-bearing author
disclosure (worked example, endpoint declaration, fragment,
interval, or preimage+hash; the promised breakdown only if it
carries parameters, else LR = 1) and Run A's verdict (hit
decisive; null closes R0 only, capped Δ) — and both are
owner-gated. Every gating gap above is labelled AUTHOR-ONLY or
AUTHOR-or-RUN-A; none is assigned to Round 4 enumeration,
which cannot close any of them.

## Next step

1. Owner decision A (author ask): unchanged from 197/270 —
   dummy worked example, else output type/length/alphabet.
   Watch for the promised breakdown as a surface item; judge it
   by content class on landing (parameters = trigger, theme =
   LR = 1). No contact is authorised by this file.
2. Owner decision B (Run A session): seat 296 re-evidences
   210's gates; a still-unrun Run A remains the programme's
   largest open unilateral item and the only computation that
   can solve. Batches 30+ must not delay, re-rank, or
   substitute for either decision (290 §0).
3. Round 4 design (seat 300) inherits §3's secondary gaps only
   at their labelled classes (maintenance / parent channel /
   post-Run-A), and no batch whose stated purpose is closing
   U0–U5 by enumeration — each such batch would need a named
   trigger and a flip path at LR ≥ 20/30 to be more than
   census. Reopen triggers stand: parameter-bearing author
   answer, control-beating extraction, disclosed checkable
   method, Run A verdict, or funds moving.
