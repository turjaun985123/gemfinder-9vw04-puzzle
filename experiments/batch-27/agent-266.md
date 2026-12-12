# Agent 266 — Close-call reconstruction: what method family fits the author's "close" claims?

Seat 266, batch 27 (parent brief: close-call reconstruction; ROSTER3
lists this topic at 267 — numbering follows the brief, topic is the
same). Public record only, **no author contact**. Sources: `HINTS.md`,
`PUZZLE.md`, batch-26 agent-260 (§5 Batch-27 gate) + README, and the
prior close-call seats 083/090/185/186/193 by reference.

**Candidates checked: 0. Hits: 0. NOT SOLVED.** One CI script,
`tools/ci/check_266_pub.py`, written not run locally (CI is the judge);
its result is pending CI and nothing below depends on it beyond the
pre-registered reading rules in §4.

## 1. The claims, exactly

Five closeness rows in the hint ledger, in order:

| Date | Claim | Context in ledger | Method named? |
|---|---|---|---|
| 2025-01-13 | "He's close ngl 😂" | re: Portuguese YouTube overview; **no source file** in `sources/`, video never verified (batch-03/030, 083) | No |
| 2026-11-21 | "1 person was really close" | paired with "Everything I've said and wrote has a reason even if technically not 'correct'" | No |
| 2026-11-24 | "a handful of you guys making some leeway" | same post carries rainbow-table / `#` plate image | No (image is a theme repeat) |
| 2026-12-08 | "A few of you guys are making good headway" | bare encouragement post | No |
| 2026-12-09 | "a few people are so so close" | reply refusing to say what the rainbow table should look up | No |

Pattern: singular→plural, superlatives rising ("close" → "really
close" → "so so close"), specification flat at zero throughout.
Four of five land in the final ~18 days of the 2026-11/12 burst,
each in reply to solver attention or a direct question. No person,
artefact, fragment, step, or parameter is ever named, and the one
checkable substrate — a public solver method — has been searched
twice (083 round 1, 185 round 2) and does not exist in the public
record. The 2025-01-13 claim is the weakest attested: HINTS.md only.

What "close" cannot mean: scalar-space distance (a wrong WIF is as
far as any other), or private search progress (invisible to the
author). It can only mean pipeline/ingredient resemblance in
something shown to him — or nothing specific at all (090).

## 2. Method families that could fit, ranked by fit to the record

**A. Rhetorical closeness / retention (best fit).** Encouragement
issued when solvers ask, escalating as the puzzle ages unsolved,
never accompanied by a correctable detail. Predicts exactly what we
see: rising superlatives, zero specification, no public method,
prize unmoved. Unfalsifiable per remark — which is precisely why it
carries no information (186 F0, 193: zero progress weight).

**B. Ingredient recognition, grey-role locus (090's best substantive
fit, since demoted).** Solvers had the ingredients but used grey
digits as shifts where the author meant a selection/order map; the
2026-12-11 grey-map correction two days after "so so close" reads
as targeting that error. This was the strongest reconstruction in
round 1. Since then grey has never beaten M/G/N/shuffled controls
(batch-22 anchors F=169 real vs 202/254/267/228 controls), all nine
residual grey cells closed null (batch-23, 35,239 checked), and
agent-260 §5 fixes closeness claims at LR=1 without a reconstructible
method. B remains *compatible* with the wording and *unsupported*
by every controlled test of its mechanism.

**C. Rainbow-table locus.** The 2026-12-09 claim answers "what
should the table look up?" with refusal + closeness, and 2026-11-24
pairs "leeway" with the table image. Fits a solver who had the
table idea but the wrong lookup target (hash of post text vs
address/pubkey hash). But no target, hash, or chain parameter has
ever been stated by author or solver, so there is nothing to
reconstruct — C is a locus guess, not a method.

**D. Fragment + BSGS narrowing (Shanks family).** A solver holding
a genuine fragment and the BSGS idea is "close" in interval width.
Fits the Shanks emphasis, but a correct fragment correctly placed
resolves to a solve; "close" then requires an unstated placement/
bound error. No fragment has ever been disclosed publicly, and the
programme's own fragment census (batch-22) found no control-beating
extract to be close *with*.

**E. Token/mask frame.** `9vw04` twice in the 36-char mask is
publicly satisfiable by anyone; presenting it proves no closeness
without partial body matches, which were never shown. Weakest fit.

No family is reconstructible to a testable method from the claims
themselves. A explains the record with no extra entities; B–E each
require an undisclosed artefact. Under agent-260 §5, that settles
the evidential question: **closeness without method = LR 1.**

## 3. Why no oracle slice is tested from this seat

The parent brief allows a small pre-registered slice *if any*
qualifies. None does:

- Single-mutation neighbourhoods of plausible public methods (090's
  proposed next step) already ran in batch 10 (≤4,041 generated,
  cap 20,000, hits 0).
- Grey shift↔map / order / parsing variants are closed space:
  batch-23 residual all-null; re-running them under a "close-call"
  label would be re-spending, barred by agent-260 §5.
- Families C/D/E name no parameter to enumerate; inventing one
  (a hash target, a fragment, a placement) would test my invention,
  not the author's claim, with no author-plausibility prior to
  price it.

Inventing a slice anyway would manufacture a capped null and call
it close-call evidence. Declined.

## 4. Pre-registered slice actually tested (claims audit, with controls)

`tools/ci/check_266_pub.py` — declared here before any CI run:

- **Slice:** the 5 closeness rows of `HINTS.md` (frozen phrases:
  "he's close", "really close", "leeway", "headway", "so so close";
  script asserts each matches exactly one row) vs all other rows.
- **Metric:** row contains ≥1 term from a frozen operational lexicon
  (rainbow, table, shanks, baby step, giant step, mirror, skip,
  interval, grey, gray, map, shift, wif, spelling, private key,
  9vw04, zero, bingo) — agent-260 §5's signal definition
  (operation/parameter/pool/order) operationalised. Lexicon is fixed
  in the script; changing it after seeing output voids the audit.
- **Control:** exact label-permutation tail (hypergeometric): if the
  closeness label were exchangeable with other rows, P(≤ observed
  operational closeness rows). No sampling, no seed, no cap issue.
- **Also printed:** closeness span in days and count in the final
  31 days (burst concentration), counts only.
- **Oracle candidates: 0** (cap 20,000 untouched); no candidate
  constructed, checked, or printed.

Reading rules, fixed in advance: a small permutation tail would
show closeness rows are *less* operational than typical hints —
consistent with family A, still LR≈1 for any method. A large tail
(closeness rows as operational as others) would weaken A slightly
but still name no method, so the verdict in §5 stands either way.
The audit can only price the claims' content, never resurrect a
method family. Expected outcome by inspection: 1/5 closeness rows
operational (2026-11-24, via its table image caption) vs a majority
of other rows — stated now so CI confirms or refutes it, not fitted
after.

## 5. Verdict

**CLOSE-UNRECONSTRUCTIBLE.** The author's five closeness claims fit
rhetorical encouragement (A) best, are compatible with but give no
support to the grey-role (B), rainbow-locus (C), fragment/BSGS (D),
or token-frame (E) families, and disclose no method any seat can
reconstruct or test. Carry forward agent-260 §5 unchanged:
closeness = LR 1, no candidate lane, grey/generator/direction
states untouched (batch-26: P-STRAINED as simulated, null leads
K6.4/P5.5/N88.1 judgement weights). The only events that reopen
this seat's question are a disclosed close-call method (public
artefact naming steps) or a parameter-bearing author answer —
neither exists today, and obtaining the second is the owner's
Decision A (agent-260 §6), not this seat's to initiate.

## Candidates checked

0 oracle candidates; 5 closeness rows audited against the remaining
hint rows by the CI script (result pending CI). Author not contacted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: record `check_266_pub.py` CI counts in the batch-27
README; if the audit output contradicts §4's stated expectation,
report that plainly — verdict §5 is unchanged either way per the
pre-registered reading rules. No follow-up seat on closeness unless
a method artefact surfaces (261/265 public-surface seats are the
watchers). No commit or push from this seat.
