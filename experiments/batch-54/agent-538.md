# Agent 538 — New-material classification discipline: parameter vs theme

Status: NOT SOLVED. **Candidates checked by this seat: 0. Hits: 0.**
Desk analysis only; no grind, no script, no author contact, no
commit, no shared file edited. Sibling batch-54 files not read.
Sources read: `experiments/batch-31/agent-302.md` (statement
taxonomy), `experiments/batch-39/agent-386.md` (answer/intake
classification, LR caps inherited from seat 303), `HINTS.md`
(29 dated rows, latest 2026-12-12), and
`sources/gemfinderofx-2026-12-11.md` (grey-map capture).
Entering weights, carried verbatim throughout: **K 6.4 / P 5.5 /
N 88.1, Δ = 0.**

Purpose: one reusable intake template that decides, for any new
author material, whether it is a *parameter* (priced, routable) or
*theme* (LR = 1, archived) — then apply it only to the material
named in this seat's brief: the 2026-12-11 grey-map post and the
2026-12-12 breakdown promise. Nothing else is classified here,
and no breakdown content exists in the repo to classify.

## 1. The parameter-vs-theme test (302 §§2–5, 386 §§2, 4–5)

Classify the **statement** (smallest independently true/false or
actionable proposition; split compounds, never split a value from
its slot or a negation from its referent — 302 §1). Exactly one
primary class by subject, precedence: claimed-solve/key material
(stop-and-report, unclassified) > `GS` grey-semantics > `TG`
tool/generator > `TL` timeline/token > `RK` rival-killing > `OP`
operational > `TH` theme (302 §4). Secondary tags never create a
second count, LR, or trigger. Actionability grade A/B/C is
orthogonal to class (302 §5).

A statement is a **parameter** only if all four hold:

1. **Quoted.** The coder quotes the words (or transcribes media
   labels) passing the class test. No quote, no upgrade;
   ambiguous = `TH` until the stronger reading's quote is
   produced. Downgrades need only the absence of a quote;
   coder disagreement defaults to the lower grade / `TH`.
2. **Slot-valued.** It supplies a *value for a named slot* —
   operation, pool/source, indexing base, digit-vs-pair, order
   rule, output type/length/alphabet, skip interval N,
   interval/fragment bounds, hash/KDF name, derivation path,
   endpoint (302 §3 `OP`; grey axes under `GS-PARAM`) — such
   that a bounded test can be pre-registered without inventing
   a second value (`OP-FULL`/`GS-PARAM`, grade A), or one
   sourced axis value jointly testable with frozen specs
   (`OP-PARAM`, grade A/B), or a directional constraint killing
   half a named space (`OP-DIR`, grade B).
3. **New.** Deduped against the `HINTS.md` ledger before
   pricing. Repeats are listed, flagged `REPEAT`, counted once
   as evidence (zero new times); a repeat of a grade-A statement
   is grade C. An item that cannot be shown new is not new
   (386 §5.3).
4. **Authenticated.** Primary capture from the established
   author account with locator and date; otherwise
   `ANS-UNVERIFIED`, LR = 1, however operational it looks
   (386 §5.9).

Everything else is **theme**: recap, imagery, closeness without a
reconstructible method, algorithm names without inputs, operation
families without the parameter ("every Nth" with N unstated),
immunisers without named positions/corrections, emphasis,
engagement, promises of future disclosure, venue pointers,
evasive non-answers, silence. **Theme LR = 1, Δ = 0** — fixed by
seats 293/300, carried by 302 and 386; warmth, length, repetition
count, and solver enthusiasm never raise a grade or an LR
(302 §5, 386 §5.6). Solver-proposed semantics are not
classifiable at all (302 §3 `GS`): only author statements enter.

Non-theme but non-parameter classes still exist and must not be
inflated into parameters: `RK-NEW` (excludes a live rival, grade
B), `GS-SEM`/`GS-NEG` (grey semantics/denial without an axis
value, grade B), `TL` chronology/locus (grade B unless it
resolves a named contradiction), `TG-CLASS`/`TG-NEG` (grade B).
These earn ledger updates and at most the capped Δ — never a
sweep over the axes they leave open. Missing slots stay missing:
no seat fills an open axis from ingenuity or from dead
enumeration's favourite values; a partial specification routes
to formalisation (checking 0), not to search (386 §4).

## 2. Pricing ceilings and flip thresholds (386 §2, inherited)

Every LR states its numerator hypothesis, denominator, and
judgement-vs-measured label; an LR with no named alternatives is
recorded as LR = 1. A p-value is not an LR. Ceilings are caps,
not entitlements:

| Content | LR cap (statement alone) |
|---|---|
| Theme / closeness / recap / imagery / promise / evasive / silence | **LR = 1, Δ = 0** |
| Partial parameter (one sourced axis, others open; grade B) | LR ≤ 2 |
| Complete operational spec or grey worked example (grade A) | judgement LR ≤ 10 |
| Rival-killing, live rival (`RK-NEW`) | LR 2–3 vs named rival; weight move only via shared capped Δ (Δlog₁₀ N ≤ +0.05, once per batch) |
| Rival-killing, dead lane / any repeat | LR = 1 (already priced) |
| Tool/generator named testably | LR ≤ 2 for naming alone |
| Retraction / contradiction | LR ≤ 2 against the supported package, else LR = 1; contradicted slot LR = 1 / grade C |

Flip bars against entering weights K 6.4 / P 5.5 / N 88.1:
**LR ≥ 20 flips K over N; LR ≥ 30 flips P over N** (386, from
303). The decisive consequence: the highest statement-alone cap
(LR ≤ 10, grade A complete parameter) sits *below both bars*, so
**no uncorroborated author statement alone flips N off the top**.
A parameter-bearing item is a flip *instrument* — it authorises
exactly one bounded, pre-registered follow-up batch (cap,
controls, metric, prior, multiplicity count, dedupe vs dead
lanes, stop rule), and only that test's corroboration
(control separation under the 280 §2.2 bar, exact reproduction,
or a hit), priced by its own arithmetic against LR 20/30, can
flip. Aggregate LR for one answer event = strongest single
statement's LR, never the product; ten partial hints do not sum
to one parameter (386 §4). Base58-clean passers and near-misses
in any follow-up are non-signal by pre-registration.

## 3. Breakdown intake taxonomy (302 §7 + 386 §§1, 6)

When/if the promised breakdown lands, it is one answer event,
coded statement-by-statement under §1 above. Event class
(386 §1, precedence for handling only, never raising an LR):
`ANS-CLAIM` > `ANS-UNVERIFIED` > `ANS-PARAM`/`ANS-EXAMPLE` >
`ANS-CONTRA` > `ANS-RIVAL` > `ANS-PARTIAL` > `ANS-REFUSAL` >
`ANS-EVASIVE` > `ANS-ACK` > `ANS-SILENCE`. Exactly one intake
state per event (386 §6):

| State | Entered when | Consequence |
|---|---|---|
| `ANS-CLAIM` handling | Claimed solve / prize moved | Stop-and-report; no LR; never copy key material |
| `INTAKE-OPERATIONAL` | ≥1 grade-A statement passing a §2 trigger complete | Stage-A LR ≤ 10 with sensitivity; one bounded follow-up proposed; flip only via corroboration vs LR 20/30 |
| `INTAKE-RIVAL-KILLING` | No grade A; ≥1 `RK-NEW` vs a live rival | Ledger update; shared capped Δ ≤ +0.05 once, with Δ table; no follow-up |
| `INTAKE-PARTIAL` | Some slots filled, none grade A | LR ≤ 2 at most; formalisation, checking 0; open slots listed by name; Δ = 0 |
| `INTAKE-THEME-ONLY` | Landed and classified; every statement `TH`/C (incl. pure evasion/ack) | LR = 1 throughout; weights and lane states verbatim, Δ = 0 |
| `INTAKE-REFUSED` | Explicit refusal of the dummy-example ask | Single pre-registered deflection Δ once, then park; any other refusal = theme-only handling |
| `INTAKE-NOT-LANDED` | Silence/non-response by deadline, or ask never sent | Schedule fact, LR = 1, Δ = 0; never coded theme-only, never deflection, never a null |
| `INTAKE-INCONCLUSIVE` (default) | Unauthenticated, capture/classification incomplete, readings uncounted, dedupe not shown, self-contradiction on the only grade-A candidate, or any deviation | Authorises nothing; Δ = 0; missing evidence never upgrades a verdict |

Required intake record: per-statement table (verbatim quote +
locator/date · dedupe vs ledger · 302 class/subclass/grade ·
event class · trigger or "none" · LR with alternatives and
judgement/measured label, or LR = 1 · route taken), plus counts
(statements total, per class, per grade, repeats deduped,
grade-A rows individually, open slots by name). Class/grade
counts are never summed into an "operationality score"; zero
grade-A rows is a clean result. No new classes or grades may be
invented mid-intake; amendments are versioned, dated, and never
applied retroactively to upgrade a class, grade, or LR. If the
breakdown merely repeats ledger rows, the verdict is theme-only
by construction, however it is worded (302 §6).

## 4. Application — only the two named items

Both items are already in the repo ledger and were already
calibrated in 302 §6; this seat re-applies the template to show
the discipline, it does not re-price them. Incremental evidence
from reclassification: **LR = 1, Δ = 0** (dedupe rule, §1.3).

### 4.1 Grey-map post, 2026-12-11

Quote (image text, `sources/gemfinderofx-2026-12-11.md`;
`HINTS.md` row 2026-12-11): "Those grey numbers aren't shift
instructions — they're a map. They tell you which characters to
take, and in what order." Image-only post, mirror cartoon with
identical grid both sides.

Split into statements (302 §1): (a) grey numbers are not shift
instructions; (b) grey numbers are a map selecting characters
and their order; (c) the mirror imagery itself.

| Stmt | Class / grade | Parameter? | LR |
|---|---|---|---|
| (a) shift denial | `GS-NEG` (primary `GS` by precedence; `RK` secondary), B | No — denies a reading, supplies no axis value | Already priced; incremental LR = 1 |
| (b) map semantics | `GS-SEM`, B | No — sourced semantics, but no pool, indexing base, digit-vs-pair, pairing, or order-rule *value*; fails the slot-value test (§1.2). Seat 293: literal-weak, enumeration-exhausted | Already priced; incremental LR = 1 |
| (c) mirror image | `TH`, C | No — imagery repeating the 2025-01-04 mirror hint; `REPEAT` | LR = 1 |

Event: `ANS-ACK`-equivalent handling for pricing purposes (no
grade-A statement, no `RK-NEW` against a live rival — the shift
reading it denies is not a live parameterised lane awaiting this
denial); intake state had it landed today: at most
`INTAKE-PARTIAL` by form, but deduped against its own ledger
row it is **no new evidence**. Open slots it leaves, by name:
pool, indexing base, digit-vs-pair, pairing, order rule, output
shape. None may be filled by seat ingenuity; the grey
enumeration space is already exhausted (batch 23), so (b)
authorises no sweep. Weights carried verbatim: K 6.4 / P 5.5 /
N 88.1, Δ = 0. This matches 302 §6 exactly (`GS-SEM`/B with
`GS-NEG` secondary) — the template reproduces the prior coding,
which is the point of the exercise.

### 4.2 Breakdown promise, 2026-12-12

Quote (`HINTS.md` row 2026-12-12): "Sometime next week I'll do
a fast breakdown on the puzzle so far. Happy hunting."

One statement: a promise of future disclosure. Class `TH`,
grade C, by definition (302 §§2–3: promises are theme). Not a
parameter (no slot, no value), not rival-killing, not timeline
or tool content. **LR = 1, Δ = 0.** The promise is not the
breakdown: its content, if it lands, is a new answer event
coded under §3; if it never lands, that is `INTAKE-NOT-LANDED`
— a schedule fact, LR = 1, not deflection and not evidence
about the puzzle (386 §§3, 6). Latency, warmth ("Happy
hunting"), and any subsequent silence all carry LR = 1.

## Verdict

Classification discipline restated as one template: parameter =
quoted + slot-valued + new + authenticated (grade A/B, LR caps
≤2 partial / ≤10 complete); everything else is theme or
ledger-only constraint at LR = 1 (theme) or capped Δ
(rival-killing), and no statement alone clears the flip bars
LR ≥ 20 (K over N) / LR ≥ 30 (P over N) — only a bounded
corroborating test it authorises can. Breakdown intake states
fixed in §3 before any breakdown content exists. Applied to the
only two named items: grey-map 2026-12-11 = `GS-SEM`/`GS-NEG`,
grade B, no axis value, already priced, incremental LR = 1;
promise 2026-12-12 = `TH`/C, LR = 1. Weights K 6.4 / P 5.5 /
N 88.1 carried verbatim, Δ = 0. Candidates checked: **0**.
Hits: **0**. NOT SOLVED.

## Next

1. If breakdown material lands: code it under §3 verbatim,
   per-statement table and counts included; report the intake
   state with its Δ table or "Δ = 0, carried verbatim".
2. If it does not land: record `INTAKE-NOT-LANDED`, LR = 1;
   do not re-code silence as theme, deflection, or a null.
3. No seat fills the grey open slots (§4.1) from ingenuity;
   only an author-supplied axis value reopens them, as a new
   event under this same template.
