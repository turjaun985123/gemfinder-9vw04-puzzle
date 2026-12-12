# Agent 303 — LR + routing rules pre-registration for breakdown intake

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pre-registration
only: no breakdown content read for this seat (none is in the repo),
no search, no script, no local run, no candidate constructed or
checked, no author contact, no shared file edited, no commit from
this seat. This file fixes, **before the breakdown post is read for
content**, what likelihood ratio (LR) each class of statement may
carry, what named trigger it may fire, and where it routes. Rules
invented after reading the post are not these rules.

Assignment: `agents/ROSTER4.md` seat 303, designed in
`experiments/batch-30/agent-300.md` §4 ("303 LR + routing rules
pre-registration (trigger, thresholds, one bounded follow-up,
capped Δ)"). Sources: agent-300 §§0–5; the flip discipline it
inherits (agent-260 §4, via 270/280/290); agent-249 §5 and
agent-259 §§3–5 (weights and thresholds); agent-270 §§2–3
(operational vs theme); agent-280 §2.2 (separation bar) and §4
(fragment-yield routing); agent-290 §§2.2–2.4 (multiplicity,
interval gate); agent-240 §2 (generator triggers); agent-293
(breakdown scoring rubric); `HINTS.md`, `PUZZLE.md`.

**Sibling status at writing:** `experiments/batch-31/` was empty —
seats 301 (intake protocol) and 302 (classification taxonomy) had
not landed. This seat therefore uses agent-300 §4's class list
verbatim. If 301/302 land with classes or capture rules that
contradict §2 below, the coordinator reconciles **before any seat
reads breakdown content** and records the change; a contradiction
discovered after content is read downgrades the affected claims to
`INTAKE-INCONCLUSIVE` (agent-300 §4), it does not license picking
the more favourable taxonomy.

## 0. Entering state (not re-litigable by intake)

- 300 programme seats ran, hits 0, NOT SOLVED; prize unmoved
  2026-12-12 (agent-300 §0).
- Direction D-BOTH-STRAINED / NULL LEADS, judgement weights
  **K ≈ 6.4%, P ≈ 5.5%, N ≈ 88.1%** (seat 259). Odds N:K ≈ 13.7,
  N:P ≈ 16.1, K:P ≈ 1.18 — K-over-P is nominal, N-over-both robust
  (259 §3).
- Grey demoted (never beat controls; nine residual cells null).
  Generator CLOSED, provenance-only (seat 240). Encoding zoo
  ENC-NULL-AS-ENUMERATED (batch 28). Algebra ALG-CONDITIONAL-ONLY,
  no interval derived (batch 29). MITM Run A design ready, real run
  NO-GO / not started, frozen R0 / F = 169 / p = 2..9 (seat 220).
- The 2026-12-12 promise post ("Sometime next week I'll do a fast
  breakdown on the puzzle so far", `HINTS.md`) is LR = 1 until the
  breakdown lands. It authorises no contact.
- Dead lanes (agent-300 §1) stay dead unless their named trigger
  fires. A breakdown statement is a possible trigger source, never
  a general reopening.

## 1. Thresholds (fixed; moving them after landing is void)

These are inherited, not chosen here (249 §5 via 260 §4; 259 §5
repriced their meaning, thresholds unmoved):

| Bar | Value | Meaning |
|---|---|---|
| No evidence | LR = 1 | Theme, closeness, GIF, recap, restated known hint. Δ = 0. |
| Compatibility | LR ≤ 2 | "Could be tool X", pattern resemblance, parses/decodes. Flips nothing (260 §4; 300 Batch 34). |
| Weak / order-only | LR 2–5 | May flip K/P order (needs only LR > 1.18 for P over K, 259 §5); cannot touch N on top. Token-predates alone is priced here, LR ≈ 3–5 (260 §4). |
| Material | log₁₀ LR ≥ 1 (LR ≥ 10) | Inherited materiality bar (250 S3(d) via 260 §3). Material ≠ flip: LR 10 for P leaves N on top (259 §4). |
| Strong | log₁₀ LR ≥ 2 (LR ≥ 100) | Same source. |
| **Flip K over N** | **LR ≥ 20** (K vs N) | Pre-registered flip bar; tie alone would need ≈13.7, tie is not the bar (259 §5). |
| **Flip P over N** | **LR ≥ 30** (P vs N) | Pre-registered flip bar; tie alone would need ≈16.1. |

Flip reachable only by (260 §4): (i) a pre-registered extraction
outside the dead families separating from **each** of
M/G/N/shuffled controls under §5's bar, (ii) a parameter-bearing
author answer, or (iii) a hit (a solve, not a flip). This seat's
job is to price (ii) in advance and to route (i) without letting
(ii) borrow (i)'s strength before any test runs.

Every LR quoted at intake must state: numerator hypothesis,
denominator hypothesis (alternatives named, including N where N is
the claim — a ratio against iid/shuffled controls alone
discriminates nothing, 260 S3(a)), whether it is **judgement** or
**measured**, and a sensitivity range. A p-value is not an LR
(280 §2.2). An LR with no named alternatives is recorded as
LR = 1 until supplied.

## 2. Statement classes, triggers, and LR ceilings

Classes are agent-300 §4's, fixed in advance. Every breakdown
statement lands in exactly one class (302's taxonomy; ambiguous =
theme until a seat quotes the parameter source for the operational
reading). Precedence when a statement fits several, for LR and
routing only (secondary tags may be recorded, they carry no LR):
claimed-solve > operational (complete) > grey-semantics /
tool-generator / timeline-token (specific trigger) >
rival-killing > theme/closeness. One statement, one LR, counted
once.

| Class | Trigger test (all must hold) | LR ceiling for the statement alone | Routes to |
|---|---|---|---|
| **Theme / closeness** | Recap of known hints; algorithm name (rainbow/BSGS/skip/mirror) without input or parameter; closeness without reconstructible method; GIF/imagery; "not at face value" / spelling immunisers; engagement talk (293 rubric, non-operational list) | **LR = 1, Δ = 0** | Archive only (310 class table). No seat, no follow-up, no weight movement, however warmly worded. |
| **Rival-killing** | Names a specific rival family/mechanism and denies it, in terms specific enough that the denial could be wrong (e.g. denies a live construction package, not a lane already dead) | Judgement LR 2–3 against the named rival; **batch-capped Δ** (§4) is the only weight movement. Denying an already-dead lane (grey-as-enumerated, zoo, algebra, generator families) is already priced: **LR = 1** | Ledger update in 310. No follow-up batch. A denial is not a construction. |
| **Timeline / token** | States construction chronology or token locus in checkable form: token predates / came from the key, key or passphrase chosen for the puzzle vs pre-existing 2021 wallet wrapped, token in WIF vs preimage vs neither with `0`/lowercase legality explained (293 items 3–4; `PUZZLE.md` contradictions 1, 2, 4) | Token-predates alone **LR ≈ 3–5, K/P order only** (260 §4). Restating known facts (2021 funding, old-wallet LR ≈ 10.5 already booked, seat 258) is **LR = 1** — no double-count. A chronology claim contradicted by the on-chain record is evidence *against* author-statement reliability (§3), not for either family | Seat 307 pricing with sensitivity; feeds Batch 36. No enumeration follows from chronology alone. |
| **Tool / generator** | Names the generator or tool specifically enough to test (240 trigger (i): e.g. code vs spreadsheet vs AI, and if AI, code or raw text; a named pipeline). "I used a computer / a script / AI" with nothing testable is theme | Compatibility **LR ≤ 2** for naming alone (300 Batch 34). Firing 240 trigger (i) reopens *testing that named thing only*, not a generator programme. Exact reproduction of all 525 digits by a named pipeline + seed in CI is 240 trigger (ii) / IDENTIFIED — provenance, still **not a key lead** without seed↔key link evidence (trigger (iii)) | Seat 309 trigger check; Batch 34 provenance. Capped seed-as-key lane (≤20,000 checks, 240 §2) only after trigger (ii), as its own pre-registration. |
| **Grey-semantics** | Supplies a sourced axis value the enumeration lacked: pool, indexing base, digit-vs-pair, order rule, output type/length/alphabet — ideally a dummy worked example (293 items 1–2). Any axis still missing means the statement is **not** complete (see §3) | Complete worked example: judgement LR up to **10** (material, not a flip) for the package its output type implies, sensitivity range stated. Partial axis (one value, others open): LR ≤ 2, candidate only. Repeating "they're a map" (2026-12-11, already booked) is **LR = 1** | Seat 304: bounded instantiation design + controls for the complete case (§5); partial case routes to Batch 35 formalisation, **no sweep over the missing axes** — that sweep is the dead batch-23 enumeration renamed. |
| **Operational (general)** | Names operation + parameter + endpoint/pool/order + output shape specific enough to pre-register a bounded test with cap, controls, metric, and prior — without the seat inventing any of those (270 §2; 293 items 1, 2, 5). A single numeric parameter (skip N, interval/fragment bounds, hash/KDF name, derivation path) counts only with its input stream and output shape | Judgement LR up to **10** for a complete, checkable specification; LR ≤ 2 if any element must be supplied by the seat. **No uncorroborated statement alone clears LR 20/30** (§3) | Exactly one bounded follow-up batch (§5), pre-empting the roster. Partial specifications route to Batch 35 as formalisation candidates, checking 0. |
| **Close-call with method** | Named attempt with reconstructible method: stated input, operation, output shape, where it stopped (270 §2; 293 item 6) | LR ≤ 2 until tested. Method inside dead families: null for that family, LR = 1 for direction. Method outside them: pre-registration candidate, not evidence | Seat 308 reconstruction; candidate enters §5 only if it independently meets the operational test. |
| **Claimed solve / prize moved** | Any public source purports to print a key/WIF/solution, or prize movement is observed | No LR. Not scored | **Stop-and-report** to parent/owner (300 §4; 270 §3). Record source/date/claim type only; never copy key material; no seat verifies by importing it. |

Rainbow/BSGS/skip statements (seat 306) are judged by the rows
above, not by vocabulary: naming the algorithm is theme; naming
what the table looks up, the reduction source, the interval and
its containment, or N with its sequence and output, is operational
only if complete. An interval implication does not relax the hard
interval gate (290 §2.3: derived interval + containment type +
width pricing + benchmark + checkpoint/sealed-hit + owner
approval; width ≤ 2⁹⁰ run-eligible, > 2¹¹⁰ refuse, between = owner
decision). No breakdown statement authorises a BSGS/kangaroo/
rainbow-table run by itself.

## 3. Aggregation and reliability rules (anti-absorption)

1. **One post, one evidence event.** Statements in a single
   breakdown share one author, one occasion, and one reliability
   factor; they are not independent. Aggregate statement LR =
   the strongest single statement's LR, **not** the product.
   Statements pointing at different families (one pro-K, one
   pro-P) are reported side by side, never netted into a single
   number and never multiplied.
2. **Statement vs test are separate stages.** The statement
   selects a mechanism; only the §5 follow-up test (separation
   under 280 §2.2, exact reproduction, or a hit) corroborates it.
   Stage-A (statement) LR is capped as in §2 and cannot alone
   flip N off the top: the author's record contains unresolved
   contradictions (`PUZZLE.md` 1–4) and immunising moves ("not at
   face value", deliberate spelling), so an uncorroborated
   assertion is priced as material-at-most, never flip-grade.
   This narrows 260 §4(ii) deliberately and in advance: a
   parameter-bearing answer is a flip *instrument* because it
   authorises the test that can flip, and 249 §5's specific
   flip-grade answers (token from the key; output = WIF /
   fragment ≥ 29 chars) still require the corroborating check
   they themselves specify before the flip is declared. A
   statement that is checkable against existing records and
   checks out (chronology vs on-chain dates, worked example
   internally consistent on a toy pool) may be priced at the top
   of its §2 range; one that fails its own check prices
   reliability down and its LR to 1.
3. **Already-priced facts earn nothing twice.** Restatements of
   the 26-post/31-record ledger (`HINTS.md`), the grey-map
   sentence, the old wallet, or any batch 21–30 verdict are
   LR = 1. Dedupe by quote/URL/date (301's protocol) precedes
   classification; an item that cannot be shown new is not new
   (270 §2).
4. **Ambiguity defaults down.** Ambiguous = theme (300 §4). The
   burden is on the operational reading: quote the parameter
   source. Readings considered and discarded at intake are
   counted and reported — selecting the best of many readings
   after seeing the post is multiplicity, and an unpriced
   selection voids the trigger (cf. 290 §2.2(3)).
5. **Silence, delay, and theme-only are not deflection.** No
   post by batch close = `INTAKE-NOT-LANDED`, a schedule fact,
   LR = 1, Δ = 0 — never a null. A theme-only breakdown carries
   weights/grey/generator/direction **verbatim** (300 §4):
   Δ = 0 exactly. Seat 293's observation that theme-only fits
   the flawed/improvised model is recorded qualitatively in 310;
   it moves no weight here, because that update was not
   pre-registered with a Δ and applying one now would double-
   count the hint-behaviour evidence already inside N ≈ 88.1%.
   The 249 deflection Δ = (−0.10, −0.10, +0.15) applies only to
   refusal/deflection of the dummy-example *ask* (Decision A),
   once, then park — a breakdown post is not that ask, and this
   seat does not borrow its Δ.
6. **No narrative-force updates.** Length, confidence, warmth,
   production quality, and "fast breakdown" framing carry LR = 1.
   No statement moves a weight by how it reads (300 §4).

## 4. Capped Δ mechanics

- The only weight movement available to Batch 31 intake itself is
  the capped null/rival-killing update: **Δlog₁₀ N ≤ +0.05, at
  most once for the whole batch** (260 §4; 270 §3; 280 §6;
  290 §5) — not per seat, not per statement, not per class.
  Rival-killing statements, a clean-null §5 follow-up, and any
  other null-flavoured intake outcome **share** this one cap; if
  several apply, the cap is still +0.05 total.
- Theme-only, not-landed, and inconclusive intakes apply **Δ = 0**
  (§3.5). Non-closure, duplication, and exposition contribute
  nothing to the update (280 §6, 290 §5 pattern).
- If applied, 310 shows the Δ table against K 6.4 / P 5.5 /
  N 88.1 with the renormalisation stated (multiply the N weight
  by 10^Δ, renormalise to 100). At the full cap Δ = +0.05 that
  is approximately K 5.8 / P 5.0 / N 89.3 — a bookkeeping nudge,
  labelled judgement, never a direction claim. A smaller Δ, or
  Δ = 0 with reasons, is always permitted; a larger one is not,
  whatever the post says short of a §5 corroboration.
- A §5 separation or exact reproduction is **not** bound by this
  cap; it is priced by its own LR arithmetic against §1's
  thresholds (§5, outcome routing). The cap binds nulls and
  assertions, not measured separations.
- Weights are quoted after intake only with the Δ table shown, or
  carried verbatim with "Δ = 0" stated. No silent drift.

## 5. The one bounded follow-up (routing)

An operational-complete statement (or a complete grey worked
example, or a 240 trigger firing) authorises **exactly one**
bounded, pre-registered follow-up batch sized to the mechanism,
pre-empting the ROSTER4 sequence, after which the roster resumes
(300 §§3–4; 270 §4 pattern). It authorises nothing else.

**Selection if several triggers fire:** rank by completeness and
checkability (worked example > complete specification > named
tool/pipeline > partial parameter), pick **one** primary
mechanism for the follow-up, and record the others as queued
triggers with quotes — not merged into a mega-batch, not run in
parallel, not silently dropped. A queued trigger is taken up
only after the primary follow-up closes, by the same entry gate.

**Entry gate (all stated in the follow-up's pre-registration,
before any check):** the triggering quote/date/class/trigger
name; the exact instantiation with every parameter sourced from
the statement (seat-invented parameters demote it to Batch 35
formalisation, checking 0); frozen variant list; declared
numeric cap (default ceiling 20,000 oracle checks, the standing
capped-lane precedent of 240 §2 / 249 §5 — a larger cap needs its
sizing priced in the pre-registration and parent approval);
matched controls (M/G/N/shuffled or matched null preserving
everything the mechanism does not claim to read, 280 §2.2(2));
declared metric and direction; author-plausibility prior;
batch-wide multiplicity count (every variant × metric examined,
290 §2.2(3)); dedupe statement against the dead lanes
(agent-300 §1) showing how this differs from enumerated space;
stop rule; ledger format (generated/checked/duplicates/
truncated/hits/relation_hits, gross vs unique).

**Separation bar (280 §2.2, unchanged):** separates from *each*
control family, Bonferroni-corrected batch-wide, corrected
p < 0.001 with resolvable p (enough control replicates or an
analytic null stated in advance), excess ≥ 5 over the best
control, rate ratio ≥ 3×, WIF-like case-resolved output where
the class is direct/fragment, and not single-variant-carried.
Base58-clean passers, near-misses, and clean-looking outputs are
non-signal by pre-registration; hash-lane outputs have no
separation metric (290 §2.2).

**Outcome routing:**

| Follow-up outcome | Consequence |
|---|---|
| Hit | Sealed-hit protocol; stop everything; report to owner in chat only; hitting material never printed/committed. Weights collapse — a solve, not a flip debate. |
| Separation (bar passed in full) | Parent report **before any widening**, with LR arithmetic (prior, multiplicity price, effect size) against §1 thresholds and which of K/P the mechanism supports and why (280 §2.2; 290 §2.4). Flip declared only if LR ≥ 20 (K/N) or ≥ 30 (P/N) on that arithmetic. Authorises a *proposal* for a further bounded batch to the parent — not an automatic second batch, and never a sweep of neighbouring parameters. |
| Exact reproduction (generator) | 240 IDENTIFIED; provenance only until seed↔key link evidence; capped seed lane only as its own pre-registration (§2). |
| Fragment yield, no separation | Dedupe against R0's F = 169 and within the yield (counts only), tier by length under seat 220, length ≤ 33 deferred with counts; yields never join frozen R0, never delay Run A, controls never searched (280 §4). Yield is sizing information, not signal; no weight moves. |
| Clean null (spec run in full, truncated = 0) | Closes exactly that instantiation as run — no wider. Shared capped Δ (§4) at most once. Roster resumes. Neighbouring variants are residue, not a continuation; re-running them needs a new trigger. |
| Truncated / capped / inconclusive | Lower bounds only; no closure claim, no Δ. Re-run of the *same* spec split or cap-raised is bookkeeping; expanding the spec while re-running is a new demoted lane needing its own trigger. |
| Interval claimed | Hard gate 290 §2.3 in full before any run plan or owner-PC ask; containment type named (proven / assumed / heuristic — only proven reaches actionable). |

**Hard boundaries for every route:** no author contact from any
intake or follow-up seat (clarification questions route to the
Batch 39 decision pack, approval-gated, Decision A); MITM Run A
spec and counts unchanged by intake (a breakdown-sourced fragment
is a new source to be deduped and tier-priced, 300 §1, never
merged into R0's verdict); no key material, fragment strings, or
scalars in the repo — counts, quotes, dates, parameters only;
CI is the only judge for any executed check, verdicts verified at
job level before any verdict sentence (300 §5).

## 6. Intake verdict mapping (for seat 310)

Exactly one state (agent-300 §4), precedence top-down; per-
statement classes recorded first, batch state is not a vote:

| State | Entered when | LR / Δ / routing consequence |
|---|---|---|
| `INTAKE-OPERATIONAL` | ≥1 statement passes a §2 trigger test complete | Stage-A LR per §2 ceilings (≤10, judgement, sensitivity shown); one bounded follow-up proposed per §5, roster pre-empted; flip only via §5 corroboration clearing §1 |
| `INTAKE-RIVAL-KILLING` | No operational trigger; ≥1 rival-killing statement against a live rival | Ledger update; capped Δ ≤ +0.05 once (§4) with Δ table; no follow-up |
| `INTAKE-THEME-ONLY` | Landed, captured, classified; every statement theme/closeness/recap | LR = 1 throughout; weights and all lane states carry **verbatim**, Δ = 0; HINTS.md draft records it as such |
| `INTAKE-NOT-LANDED` | No breakdown post by batch close (304–309 ran as watch/dedupe) | Schedule fact, LR = 1, Δ = 0; explicitly not a null and not evidence about the puzzle |
| `INTAKE-INCONCLUSIVE` (default) | Capture/classification incomplete, 301/302 contradiction found after reading, readings uncounted, dedupe not shown, or any material deviation from §§2–5 | Authorises nothing; Δ = 0; missing evidence never upgrades a verdict. An evidenced operational item is not diluted by other seats' incompleteness, which is still listed |

Claimed-solve / prize-moved pre-empts all five: stop-and-report
first, classification afterwards if the owner directs it.

**Per-statement table 310 must publish** (one row per statement):
quote (short) + date + source; class; trigger named or "none";
new vs deduped-against-ledger; LR with alternatives, judgement/
measured label, and sensitivity range, or LR = 1; route taken
(archive / ledger / 304–309 seat / §5 follow-up / Batch 35 /
Batch 39 question). Rows without an LR justification default to
LR = 1 in the aggregate.

## 7. What this pre-registration forbids

- Re-pricing thresholds, ceilings, or the cap after reading the
  post; amendments are deviations, recorded as such, and the
  affected claim drops to inconclusive.
- Multiplying statement LRs, netting pro-K against pro-P
  statements, or counting one statement in two classes.
- Treating a partial specification as complete by supplying the
  missing axis from seat ingenuity — that is the dead enumeration
  with a breakdown citation attached.
- Declaring a flip, a direction verdict, or a lane reopening from
  statement strength, narrative force, or compatibility.
- A second follow-up batch, a neighbouring-parameter sweep, an
  interval run, a seed search, or author contact authorised by
  intake alone. Each needs its own named trigger and, where
  gated (Decisions A/B, interval gate), owner approval.
- Quoting updated weights without the Δ table, or a separation
  without batch-wide multiplicity and control counts.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. This seat pre-registered
LR and routing rules; it read no breakdown content, searched
nothing, ran nothing locally, contacted nobody, edited no shared
file, and committed nothing.

## Next step

Seats 304–309 classify against §2 when (and if) the breakdown
lands, quoting parameter sources; seat 310 closes with exactly
one §6 state, the per-statement table, and the Δ table or
"Δ = 0, carried verbatim". If a trigger fires, the parent
receives the §5 follow-up proposal — one bounded batch, sized to
the mechanism — before any widening, and Decisions A (author ask)
and B (MITM Run A session) remain owner-gated in parallel,
unauthorised by anything in this file.
