# Agent 715 — Intake readiness: reply classification pipeline for a breakdown post

Status: NOT SOLVED. **Candidates checked by this seat: 0. Hits: 0.**
Design/paper only: nothing published, no author contact, no lookup,
no oracle, no gated execution, no shared file edited, no commit from
this seat. Sources read: `agents/ROSTER8.md` (header + Batch 72),
`experiments/batch-31/agent-302.md` (statement taxonomy),
`experiments/batch-54/agent-538.md` (parameter vs theme),
`experiments/batch-31/agent-301.md` §6 (claimed-solve stop rule),
`HINTS.md` (29 dated rows, latest 2026-12-12), and
`experiments/batch-71/README.md` (CONTROLS-DESIGN-READY,
CONTROLS-OPEN-CARRIED, cumulative 600 agents).
Weights carried verbatim throughout: **K 6.4 / P 5.5 / N 88.1,
Δ = 0.**

Purpose: point the seat-302/538 classification pipeline at replies
to a hypothetical programme breakdown post (Batch 72, seats
711–714 draft it; seat 718 holds the owner one-lines; publication
is a Gate A owner line). The pipeline below is frozen **before**
any post exists, so no reply content can have shaped it. It is
dormant until publication; designing it authorises neither posting
nor replying to anyone.

## 1. The one structural difference from breakdown intake

Seats 302/538 classify **author** statements. A breakdown post's
replies are mixed-source: mostly solvers and bystanders, possibly
the author, possibly impersonators and scams. Pointing 302/538 at
that stream unchanged would launder solver opinion into author
evidence. Therefore a **source gate runs before classification**,
and only one lane ever reaches the taxonomy:

| Lane | Source | Treatment |
|---|---|---|
| `SRC-AUTHOR` | Established author account, primary capture with locator + date (538 §1.4) | Enters 302/538 classification (§4 below) |
| `SRC-SOLVER` | Any other identifiable account | Non-evidentiary triage bins only (§5); never classed `OP`/`GS`/etc., never graded, LR = 1 |
| `SRC-UNVERIFIED` | Second-hand quote, screenshot without primary capture, author-like handle not established as the author's, deleted/edited original | `ANS-UNVERIFIED` (538 §3): LR = 1, however operational it looks; inconclusive until primary capture |
| `SRC-CLAIM` | Claimed solve / key-shaped material / prize-moved claim, any source | Sealed-hit rule (§2), outranks every other lane |

Two corollaries, both already law on record:

- Solver-proposed semantics are not classifiable at all (302 §3
  `GS`; 538 §1: only author statements enter). A solver reply
  supplying a slot value — an N, a mirror rule, a grey axis — is a
  *hypothesis*, not a construction fact. It earns no grade, no LR,
  no follow-up batch, and no lookup; running it would be gated
  execution this pipeline does not authorise.
- Author endorsement is the one bridge: a solver claim the author
  explicitly endorses ("Yes", "BINGO", repost with affirmation,
  from the authenticated account) is classified by the endorsed
  content with the endorsement recorded (302 §1). A quote, like,
  or follow without endorsement is theme (pointer). Ambiguous
  endorsement (bare emoji, no anchored claim) = `TH` / C.

Reply volume, consensus, repetition by many solvers, and warmth
never raise a grade or an LR (302 §5, 538 §1). Ten solver replies
agreeing on a parameter are ten counts in a triage bin, not one
parameter.

## 2. Stage 0 — sealed-hit screen (before capture is committed)

First pass over every reply, before classification and before any
capture artefact is committed (302 §4 precedence 1; 538
`ANS-CLAIM`; seat-301 §6, adopted verbatim in substance):

1. **Trigger:** a reply purports to print a private key, WIF,
   scalar, seed, or complete solution, or claims the puzzle is
   solved — by anyone, including an apparent author account.
   Candidate/fragment-shaped material that is not a complete claim
   is treated the same way for handling: not transcribed, not
   counted as a candidate checked.
2. **Do not copy it.** No transcription, screenshot, quote, or
   reconstructing paraphrase in any seat file, source file,
   commit, or chat report. A capture saved before recognition is
   quarantined: not committed, not shared, flagged to the
   coordinator/parent for deletion, quarantine recorded by file
   name/date/reason only.
3. **Do not test it.** No seat imports, derives, or checks it
   against any oracle, locally or in CI. Verification, if the
   owner wants it, is the owner's sealed-hit protocol, owner-run,
   reported in chat only. A claimed key is untrusted input; fake
   solve claims are a known feature of public puzzles, and a
   claim engineered to make a seat run the oracle is exactly the
   bait this rule exists to refuse.
4. **Record metadata only:** source lane, locator/status id, date,
   claim type (author reveal / third-party / anonymous), and
   whether the prize check shows movement (parent two-source
   explorer leg; seats do not fetch it — ROSTER8 header).
5. **Stop and report.** Freeze reply classification and any
   routing, notify parent/owner immediately, owner directs next
   steps. The standing "don't stop" order does not override this.
   Report distinctly, never merged: claim + prize unmoved; claim
   + prize moved; prize moved + no claim. **Solved** is recorded
   only on owner-confirmed oracle verification under the
   sealed-hit protocol, and hitting material is never printed or
   committed even then.

## 3. Capture and dedupe (all lanes, after Stage 0)

Capture is a parent/owner leg: seats do not operate a browser,
follow reply links, or engage accounts (ROSTER8 header). Seats
classify archived captures only. Each capture records: reply
locator/status id, account handle as displayed, date/time (+06),
parent post locator, verbatim text or media transcription,
capture method, and visibility caveats (logged-out reads may not
show replies — 2026-12-12 precedent; index lag ≥ ~1.5 days means
early silence is unmonitored silence, never absence).

Dedupe runs before pricing, against four ledgers, by **statement**
(302 §1 smallest proposition), not by string match:

1. **`HINTS.md`** — frozen at posting date (29 dated rows at this
   writing; the snapshot row-count/date is recorded with the
   post so later hints cannot retroactively make a reply a
   repeat, or vice versa). Exact or paraphrased repeat of a hint
   row: flagged `REPEAT` with the row date, counted once as
   evidence (zero new times); a repeat of a grade-A statement is
   grade C (302 §5).
2. **The post itself** — replies quoting or restating the post's
   own facts/questions are `REPEAT`-of-post, zero new evidence.
   Our own wording coming back is not corroboration.
3. **The thread** — first occurrence counts; later repeats of the
   same statement (any lane) are deduped counts, not new rows of
   evidence.
4. **Prior intake** — Batch 61 / Batch 77 intake records if either
   has run by then; first-wave author material belongs to
   late-run 61, not to this pipeline (ROSTER8 Batch 77 header).

An item that cannot be shown new is not new (538 §1.3). Dedupe
not shown ⇒ the event defaults to inconclusive (§6), never
upgraded.

## 4. Author lane — 302/538 applied unchanged

`SRC-AUTHOR` statements, split per 302 §1, exactly one primary
class by subject under 302 §4 precedence (`GS` > `TG` > `TL` >
`RK` > `OP` > `TH`), secondary tags never creating a second
count/LR/trigger, orthogonal grade A/B/C (302 §5).
Quote-or-theme: no quoted words passing the class test, no
upgrade; ambiguous = `TH`; coder disagreement defaults to the
lower grade / `TH` (302 §7).

A statement is a **parameter** only if all four 538 §1 tests hold:
quoted, slot-valued (mirror / skip-N / rainbow-table target /
BSGS bound / token-mask reading — the seat-713 slots — or any
302 §3 slot), new after §3 dedupe, authenticated. Everything
else is theme or ledger-only constraint: recap, imagery,
closeness without method, algorithm names without inputs,
operation families without the parameter, immunisers, emphasis,
promises, pointers, evasion, silence. **Theme LR = 1, Δ = 0.**

Pricing ceilings unchanged (538 §2, from seat 386): partial
parameter LR ≤ 2; complete operational spec judgement LR ≤ 10;
`RK-NEW` LR 2–3 vs a named live rival with the shared capped Δ
once per batch; repeats/dead-lane kills LR = 1. Flip bars stand
at LR ≥ 20 (K over N) / LR ≥ 30 (P over N), above every
statement-alone cap: **no author reply alone flips the weights.**
A grade-A reply is a flip *instrument* — it routes to exactly one
bounded, pre-registered follow-up sized to the mechanism (Batch
73 skeleton instantiation, or late-run 48 precedence for
mirror/skip-N per ROSTER8), coordinator/owner-gated; no seat
runs a lookup on the strength of a reply. Aggregate LR for the
reply event = strongest single statement, never a product or
sum. Missing slots stay missing; no seat fills an open axis from
a solver reply, from ingenuity, or from dead enumeration's
favourite values.

## 5. Solver / unverified lanes — triage bins, counts only

Non-author replies get exactly one triage bin; bins are handling
labels, not classes, and carry no grade or LR:

| Bin | Contents | Route |
|---|---|---|
| `TRI-PROPOSAL` | Solver mechanism/parameter hypothesis | Archive count; dedupe note vs dead lanes if it renames one (seat-536 §2 screen); no test, no reply |
| `TRI-QUESTION` | Question to the programme/author | Queue for owner moderation (seat 717); no seat answers or DMs |
| `TRI-CLOSENESS` | "I'm close" / method-free progress claim | Count only; LR = 1 (302 §6 calibration) |
| `TRI-REPEAT` | Restatement of a `HINTS.md` row or of the post | Deduped per §3; count only |
| `TRI-SPAM-SCAM` | Copycat puzzle, solicitation, suspicious link (seat 716 risk lane) | Flag to owner; no engagement, no link followed by a seat |
| `TRI-UNVERIFIED` | `SRC-UNVERIFIED` material incl. apparent-author screenshots | `ANS-UNVERIFIED`, LR = 1, until primary capture re-lanes it |

A solver proposal that later matches an author parameter gains
nothing retroactively; the author statement is priced on its own
quote. A solver proposal matching nothing stays archived — the
pipeline has no mechanism to promote it, by design.

## 6. Event states and routing

One state per reply-check event (538 §3 vocabulary, adapted;
handling precedence `ANS-CLAIM` > `ANS-UNVERIFIED` > parameter
states):

| State | Entered when | Consequence |
|---|---|---|
| `NOT-POSTED` (current) | No Gate A publication line | Pipeline dormant; LR = 1; schedule fact, not evidence |
| `POSTED-NO-AUTHOR-REPLY` | Posted; capture complete; zero `SRC-AUTHOR` replies | Silence LR = 1, Δ = 0; never coded theme-only about the puzzle, never deflection, never a null |
| `AUTHOR-THEME-ONLY` | Author replies landed, every statement `TH`/C or `REPEAT` | LR = 1 throughout; weights/lanes verbatim; draft `HINTS.md` update for coordinator |
| `AUTHOR-PARTIAL` | Author slots filled, none grade A | LR ≤ 2 at most; open slots listed by name; formalisation only, checking 0 |
| `AUTHOR-PARAMETER` | ≥1 grade-A author statement, §4 tests complete | `INTAKE-OPERATIONAL` candidate: Stage-A LR ≤ 10; one bounded follow-up proposed via Batch 73 / late-run 48; flip only via corroboration vs LR 20/30 |
| `AUTHOR-RIVAL-KILLING` | No grade A; ≥1 `RK-NEW` vs live rival | Ledger update; shared capped Δ once, with Δ table; no follow-up |
| `CLAIM-STOP` | Stage 0 trigger, any lane | §2 sealed-hit rule; freeze; owner directs |
| `INCONCLUSIVE` (default) | Capture incomplete, authentication unresolved, dedupe not shown, edited/deleted original, self-contradiction on the only grade-A candidate | Authorises nothing; Δ = 0; missing evidence never upgrades |

Detector cadence if posted is seat 717's estimate and Batch 74's
protocol; this pipeline sets no calendar sweep. A parameter-
bearing author reply pre-empts per ROSTER8 (sealed-hit/
stop-and-report first if applicable, then one bounded batch,
then resume) — it does not silently merge into the running
batch.

## 7. Intake record (what a future seat must produce)

Per author statement: verbatim quote · locator/date · dedupe
result vs §3 ledgers · 302 class/subclass/grade · parameter slot
quoted verbatim if grade A/B · LR with named alternatives and
judgement/measured label, or LR = 1 · route taken. Per event,
counts only: replies captured, per source lane, per triage bin,
author statements total / per class / per grade, repeats
deduped, grade-A rows listed individually, sealed-claim count
(metadata only), open slots by name. Class/grade/bin counts are
never summed into an operationality score; zero grade-A rows is
a clean result. No new classes, grades, or bins mid-intake;
amendments versioned, dated, never retroactive upgrades. If a
coder saw reply content before applying this file, that is
disclosed in the record; rules still apply verbatim (302 head).

## 8. Readiness checklist

Ready on paper: source gate (§1), sealed-hit screen (§2),
capture/dedupe ledgers (§3), author classification + caps (§4),
solver triage (§5), event states (§6), record format (§7) — all
inherited from 302/538/301 without new taxonomy. Blockers, none
of them this seat's to clear: Gate A publication line (seat
718); parent/owner capture leg and venue reply-visibility
(seats 714/717); `HINTS.md` snapshot frozen at posting date;
prize two-source recheck still owed via parent since seat 686
(batch-71 README). Until the first blocker clears, the correct
intake verdict is `NOT-POSTED`, and reply silence — there being
no post — is not data.

## Verdict

**REPLY-INTAKE-READY-DESIGN / NOT-POSTED — NOT SOLVED.** The
302/538 pipeline points at post replies only behind a source
gate: authenticated author statements classify and price exactly
as in breakdown intake (theme LR = 1, caps ≤2/≤10, flip bars
20/30 unreachable by statement alone); solver replies are
counts-only triage and can never become parameters, however
specific or numerous; unverified material is LR = 1 until
primary capture; claimed solves hit the sealed-hit rule before
anything is copied, tested, or classified. Dedupe is by
statement against `HINTS.md` (29 rows, snapshotted at posting),
the post itself, the thread, and prior intake. Weights K 6.4 /
P 5.5 / N 88.1 carried verbatim, Δ = 0. Candidates checked:
**0**. Hits: **0**. NOT SOLVED.

## Next

1. Seats 716–720: risk, moderation cost, owner one-lines,
   fallback, synthesis consume §§1–6 as the intake half of the
   draft pack; publication remains a Gate A owner line.
2. If posted: parent/owner capture per §3, Stage 0 screen first,
   one event state per check (§6); author parameter routes to
   Batch 73 skeleton / late-run 48 precedence, never to a seat
   lookup.
3. If never posted: this file archives with the draft (seat
   719); no weight movement, no re-draft on a calendar.
