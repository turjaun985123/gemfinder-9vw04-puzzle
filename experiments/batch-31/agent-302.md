# Agent 302 — Statement classification taxonomy pre-registration

Status: NOT SOLVED. **Candidates checked by this seat: 0. Hits: 0.**
Desk analysis only; no local run, no script, no author contact, no
shared file touched, no commit from this seat. Sources read:
`HINTS.md` (26 posts, 31 hint records, latest 2026-12-12 breakdown
promise), `agents/ROSTER4.md` (Batch 31, seats 301–310),
`experiments/batch-30/agent-293.md` (hint cross-check v3 +
pre-registered breakdown scoring rubric), and
`experiments/batch-30/agent-300.md` (§4 Batch 31 intake design).

This taxonomy is frozen **before** the breakdown post is read for
content. At writing, the only breakdown-related material in the
record is the 2026-12-12 promise itself ("Sometime next week I'll
do a fast breakdown on the puzzle so far"), which seat 293 classes
promissory pointer-only. If a coder has already seen breakdown
content before applying this file, that fact is disclosed in the
intake table; the rules below still apply verbatim, and any
amendment is versioned, dated, and never applied retroactively to
upgrade a statement's class or actionability.

Seat 302 classifies; it does not price. LR values, trigger
thresholds, follow-up sizing, and weight movement belong to seat
303. The one LR fixed here is the one already fixed by seats
293/300: **theme/closeness material is LR = 1**.

## 1. Unit of classification

The unit is the **statement**: the smallest proposition that can be
true or false, or acted on, independently.

- Split compound sentences at independent claims. "The grey numbers
  pick characters from the grid, and the token was in my old wallet"
  is two statements (grey-semantics; timeline/token), not one.
- Do not split a conditional from its condition, a value from the
  slot it fills, or a negation from its referent. "Skip every 7th
  character" is one statement; "skip characters" with no interval
  is also one statement — a weaker one (see §3).
- Image/GIF/video + caption: one statement if the caption anchors
  the media's meaning; separate statements if the media carries an
  independent claim (e.g. a diagram with labelled parameters plus a
  caption about closeness). Pure stock imagery with no anchored
  claim is one theme statement.
- A quoted/replied-to claim the author endorses ("Yes", "BINGO",
  repost with affirmation) is classified by the endorsed content,
  with the endorsement recorded. A quote without endorsement is
  theme (pointer) unless the author adds a claim of their own,
  which is split out and classified on its own.
- Links are pointers (theme) unless the author states what the
  linked material establishes; that statement is classified, the
  link is its locator.
- Every statement in the breakdown gets a row, including repeats,
  media, and throwaway lines. Completeness is what makes
  "theme-only" a finding rather than an impression. Exact repeats
  of prior hints are listed, flagged `REPEAT`, deduped against the
  26-post / 31-record ledger in `HINTS.md`, and counted once as
  evidence (zero new times).

## 2. The six primary classes (exactly one per statement)

| Code | Class | Definition |
|---|---|---|
| `OP` | Operational | Names an operation, parameter, endpoint, pool, order, or output shape specifically enough to pre-register a bounded test, and is not primarily about grey semantics, tool/generator, or timeline/token (those take precedence, §4). |
| `RK` | Rival-killing | Explicitly excludes a named method, family, or reading, without supplying a new parameter. |
| `TH` | Theme / closeness | Recap, imagery, emphasis, closeness without method, algorithm names without inputs, immunisers, engagement, promises, pointers. **LR = 1.** The default class. |
| `TL` | Timeline / token | Construction chronology, token provenance/locus, wallet age, mask/WIF legality, or explicit flawed-vs-metering admission. |
| `TG` | Tool / generator | Named tool, generator, seed source, software/no-software claim, or hint-production process (including cadence/metering behaviour). |
| `GS` | Grey-semantics | Any statement whose subject is the grey numbers / map / selection semantics, whatever else it also does. |

Primary class is by **subject**; actionability is graded separately
(§5) so that a parameter-bearing grey, tool, or timeline statement
is neither lost nor double-counted. Secondary tags may record other
classes a statement touches; secondary tags never create a second
count, a second LR, or a second trigger.

## 3. Class tests (all must be quoted, not paraphrased)

A statement earns a non-theme class only if the coder can quote the
words (or transcribe the media labels) that pass the test. No quote,
no upgrade. Ambiguous = `TH` until a seat states the stronger
reading with its parameter source quoted (agent-300 §4 rule,
adopted verbatim).

### OP — operational
Passes if it supplies a **value for a named slot** such that a
bounded test can be pre-registered without inventing a second
value. Slots (from seat 293's rubric): operation; pool/source;
indexing base; digit-vs-pair; order rule; output type/length/
alphabet; skip interval N; interval/fragment bounds; hash/KDF name;
derivation path; endpoint. Subclasses:

- `OP-FULL` — enough slots filled to run the bounded test as stated.
- `OP-PARAM` — one sourced slot value (e.g. "N = 7"); testable
  jointly with already-frozen specs, or narrows a named axis.
- `OP-DIR` — a directional constraint with a stated referent
  (e.g. "read bottom-up") that kills half a named space.

Fails OP (→ `TH`): algorithm names without inputs ("rainbow
table", "baby step giant step" with no interval/hash/space);
operation families without the parameter ("every Nth character"
with N unstated); "look closer / not at face value" directives;
worked examples on toy data that do not state which slots they fix
(they are `OP` only for the slots the example actually pins down,
listed one by one).

### RK — rival-killing
Passes if it (a) negates or excludes, (b) a referent identifiable
as a method/family/reading already in the programme's vocabulary
or named in the statement, (c) with scope stated or unambiguous.
Subclasses: `RK-NEW` (excludes something not already closed as
enumerated), `RK-REPEAT` (re-excludes a dead lane — ledger
confirmation, no new information), `RK-SCOPED` (excludes a named
variant only; the unexcluded remainder is recorded verbatim).
Fails RK (→ `TH`): "not that" with no recoverable referent;
dismissive tone toward solvers; closeness denials ("nobody is
close") — that is closeness, `TH`.

### TH — theme / closeness
Everything that fails the other tests, plus by definition: recap
of existing hints; new stock imagery/GIFs; closeness claims
without a reconstructible method ("so so close", "making
headway"); emphasis ("very important", "trust me"); immunisers
("spelling is incorrect on purpose", "not at face value",
"technically not correct") unless positions/corrections are named
(then `OP-PARAM` for exactly those positions); engagement metrics;
promises of future disclosure; venue pointers (aggregator links).
`TH` is not a wastebasket to be argued out of by warmth of wording:
seat 293's non-operational list is adopted as the `TH` checklist.

### TL — timeline / token
Passes if it asserts a fact about **when/how the puzzle was
constructed** or **where the token lives**. Subclasses:

- `TL-CHRON` — chronology: key/passphrase chosen for the puzzle vs
  pre-existing wallet; token predates or was made for the puzzle;
  dates/order of construction steps.
- `TL-LOCUS` — token locus and legality: token in WIF, in
  preimage/passphrase, or neither; how `0`/lowercase are legal
  there; what the 36-char mask example does and does not assert.
- `TL-INTENT` — explicit admission bearing on flawed-vs-metering
  (e.g. a stated mistake, a stated metering plan). Inferred intent
  from tone is `TH`; only stated facts are `TL`.

A `TL` statement may also be actionability grade A (§5) — e.g. a
plain token-locus statement resolves a `PUZZLE.md` contradiction
and routes to seat 303 — but its primary class stays `TL`.

### TG — tool / generator
Passes if it names or excludes a production mechanism: a tool,
generator family, seed source, software requirement, or the
hint-production process itself. Subclasses: `TG-NAMED` (specific
tool/generator), `TG-CLASS` (family only), `TG-NEG` (excludes a
mechanism, e.g. "no software needed"), `TG-CADENCE` (statements
about how/when hints were produced or metered). Seat 240's trigger
check (agent-300 §4, seat 309's lane) is applied to `TG` rows;
compatibility language ("could have used X") is `TH` unless the
author asserts use. Cadence *facts* about construction dates are
`TL-CHRON`; cadence as production behaviour is `TG-CADENCE`; if
inseparable, primary `TG`, secondary `TL`.

### GS — grey-semantics
Passes by subject: the grey numbers, the map, selection/order
semantics. Subclasses by content:

- `GS-PARAM` — supplies an axis value: pool, indexing base,
  digit-vs-pair, pairing, order rule, output shape. (Grade A
  candidate; seat 304's lane.)
- `GS-SEM` — restates or extends the map semantics without an axis
  value ("they tell you which characters to take, and in what
  order" is the historical exemplar: sourced semantics,
  underspecified, literal-weak per seat 293).
- `GS-NEG` — denies a grey reading ("aren't shift instructions");
  secondary tag `RK` permitted, primary stays `GS`.
- `GS-REPEAT` — repeat of a prior grey statement; deduped, no new
  evidence.

Any new grey semantics proposed by a *solver* (not the author) is
not classifiable here at all: batch 23 exhausted the residual
enumeration space, and solver-side axis-shopping is post-hoc by
seat 293's rule. Only author statements enter this taxonomy.

## 4. Precedence (tie-breaking, applied in order)

1. **Claimed solve / key material** — not classified. Do not copy
   it; record source/date/claim type only; stop-and-report
   (seat 301 protocol / agent-300 §4). This rule outranks all
   classes.
2. **`GS`** if the subject is grey semantics.
3. **`TG`** if the subject is tool/generator/production process.
4. **`TL`** if the subject is chronology, token locus, or stated
   construction intent.
5. **`RK`** if it excludes a named family and supplies no new
   parameter.
6. **`OP`** if it passes the slot-value test.
7. **`TH`** otherwise. Always otherwise.

Rationale: subject classes (`GS`/`TG`/`TL`) precede `OP`/`RK` so
that lanes 304/305/307/309 each receive their statements whole,
while §5's grade preserves the operational signal for seat 303
without a second count. Inseparable multi-subject statements take
the earliest applicable class above and carry the rest as secondary
tags; separable ones were already split under §1. A statement that
both kills a rival and supplies a parameter is graded by its
parameter (grade A/B) and tagged `RK` secondarily — the kill is
recorded, the parameter routes.

## 5. Actionability grade (orthogonal to class)

| Grade | Meaning | Routing |
|---|---|---|
| `A` | Trigger candidate: bounded test pre-registrable as stated, or a named trigger in agent-300 §0/§4 is met (sourced parameter, tool/generator naming, token-locus resolution). | Seat 303 prices LR vs thresholds; one bounded follow-up batch sized to the mechanism. |
| `B` | Constraint: narrows a named space or confirms a ledger entry, but no bounded test as stated (`OP-DIR`, `RK-NEW`, `GS-SEM`, `TL-CHRON` without dates, `TG-CLASS`). | Ledger update; capped Δ at most once per batch, per seat 303. |
| `C` | No constraint: `TH`, all `REPEAT` subclasses, `RK-REPEAT`, emphasis, imagery, closeness. | Recorded; weights carry verbatim. |

Grade is assigned from the quoted content alone. Authorial warmth,
repetition count, and solver enthusiasm never raise a grade.
Repetition of a grade-A statement is grade C (`REPEAT`): evidence
is counted once, at first occurrence.

## 6. Calibration against the existing record

Applying §§2–5 to `HINTS.md` as it stands (calibration only; these
rows are already in the ledger and gain nothing by reclassification):

| Existing hint | Class / grade | Why |
|---|---|---|
| 2026-12-11 grey map sentence | `GS-SEM` / B (with `GS-NEG` secondary) | Sourced semantics + shift denial; no pool/base/pairing/order value. Seat 293: literal-weak, enumeration-exhausted. |
| 2025-01-02 mask example `******9vw04…9vw04` | `TL-LOCUS` / B | Asserts token appearance twice in a 36-char frame; locus/legality unresolved (`0` not in Base58). |
| 2026-11-16 "`0` not `o`… appears as is in the WIF" | `TL-LOCUS` / B | Locus asserted, legality contradiction stands; not a bounded test. |
| 2026-03-01 "Every Nth character… fixed interval skip cipher" | `TH` / C | Operation family, N unstated — fails OP slot test. With N stated it would be `OP-PARAM` / A. |
| 2025-01-13 Shanks "very important"; rainbow-table posts 2026-12-08 | `TH` / C | Algorithm names without inputs; batches 28–29 hardened both as non-mechanisms. |
| 2025-01-09 "just your Brian" (no software) | `TG-NEG` / B | Excludes a production mechanism; names no tool. |
| 2025-01-13 "spelling is incorrect on purpose" | `TH` / C | Immuniser; no positions/corrections named. |
| Mirror posts 2025-01-04; BINGO reply 2026-11-27 | `TH` / C | Imagery / endorsement without anchored claim. |
| Closeness posts ("He's close", "so so close", "good headway") | `TH` / C | No reconstructible method; LR = 1 (seat 293, batch 27). |
| privatekeys.pw endorsement 2026-12-09 | `TH` / C | Venue pointer, no stated establishment. |
| 2026-12-12 breakdown promise | `TH` / C | Promissory; the breakdown's *content* is what this taxonomy awaits. |

If the breakdown merely repeats rows of this table, the intake
verdict is theme-only by construction, however it is worded —
seat 293's absorption warning, operationalised.

## 7. Coding protocol for seats 304–310

Per statement, one row: verbatim quote (or media transcription) ·
locator (post/thread position, date) · dedupe result vs `HINTS.md`
(new / `REPEAT` of which record) · primary class + subclass ·
secondary tags · actionability grade · slot/parameter quoted
verbatim if grade A/B · rival family named if `RK` · coder lane
(304–309) · one-line rationale citing the §3 test passed or failed.

- Lane seats classify their lane's statements; seat 310
  adjudicates disagreements and owns the per-statement table.
- Disagreement defaults to the **lower** grade and, between a
  subject class and `TH`, to `TH`, until the stronger reading's
  quote is produced. Upgrades require quotes; downgrades require
  only the absence of one.
- No new classes, subclasses, or grades may be invented during
  intake. A statement fitting nothing is `TH` / C with a note;
  taxonomy gaps are reported in seat 310's close, not patched
  mid-coding.
- Counts reported at close: statements total, per primary class,
  per grade, repeats deduped, grade-A rows listed individually.
  Class counts and grade counts are never summed into a single
  "operationality score"; one grade-A row outweighs any number of
  grade-C rows, and zero grade-A rows is a clean result, not a
  near-miss.
- Intake verdict vocabulary is agent-300 §4's (`INTAKE-OPERATIONAL`
  / `INTAKE-RIVAL-KILLING` / `INTAKE-THEME-ONLY` /
  `INTAKE-NOT-LANDED` / `INTAKE-INCONCLUSIVE`), assigned by seat
  310 from this table: grade A present → operational candidate for
  seat 303's pricing; no A but `RK-NEW` present → rival-killing;
  neither → theme-only. "Not landed" is a schedule fact, never
  coded as theme-only.

## Verdict

Taxonomy pre-registered: six mutually exclusive primary classes
(`OP`/`RK`/`TH`/`TL`/`TG`/`GS`) assigned by subject under a fixed
precedence order, an orthogonal actionability grade (A/B/C) so
parameter-bearing grey/tool/timeline statements route to seat 303
exactly once, quote-or-theme as the upgrade rule, repeats deduped
to zero new evidence, and calibration rows showing the existing
31-record hint ledger contains no grade-A statement — the grey map
sentence (`GS-SEM` / B) remains the strongest author content on
record. The breakdown, when it lands, is scored against this file
as written; a theme-only breakdown is itself data for the
flawed/improvised model (seat 293), and no wording in it can raise
a grade that its quoted parameters do not earn.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. Seat 303: LR + routing rules consume §5 grades as inputs;
   thresholds and capped Δ are yours, not re-derived here.
2. Seats 304–309: classify by lane under §7 on landing; if the
   breakdown has not landed by batch close, run as watch/dedupe
   and close "not landed" — do not code the promise as content.
3. Seat 310: adjudicate to the lower grade on disagreement,
   publish the per-statement table with dedupe counts, and draft
   the `HINTS.md` update for the coordinator. No author contact
   from any intake seat; clarification questions route to
   Batch 39's approval-gated pack.
