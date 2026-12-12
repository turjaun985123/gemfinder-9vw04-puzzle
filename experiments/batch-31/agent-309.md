# Agent 309 — Tool/generator/hint-cadence: watch, dedupe, seat-240 trigger check (Batch 31, seat 309)

Status: NOT SOLVED. **Candidates checked: 0. Hits: 0.**
Breakdown post: **not landed** as of this seat (2026-12-12, parent
brief; repo record ends at the 2026-12-12 promise). Per agent-300 §4 /
ROSTER4 Batch 31, seats 304–309 therefore run as watch/dedupe design,
recorded as "not landed", never as a null. No author contact, no local
run, no script, no shared file touched, no commit from this seat.
Sources: `HINTS.md`, agent-240 (generator verdict design), agent-293
(hint cross-check v3 + breakdown rubric), agent-294 (generator verdict
v3), agent-300 §§0–4, ROSTER4. One public web search (below).

**Verdict in one line: nothing in the current record fires any of
seat-240's three reopen triggers; the generator stays CLOSED
(provenance-only, agent-240 §2 / agent-294), and the breakdown's
tool/generator/cadence content — when it lands — is judged by the
pre-registered map in §3 below, not by how it feels on arrival.**

## 1. Watch design (until the breakdown lands or its window lapses)

The promise (HINTS.md, 2026-12-12): "Sometime next week I'll do a fast
breakdown on the puzzle so far. Happy hunting"
(https://x.com/GemfinderOfX/status/2131453014422716899, 00:16; no other
new top-level posts at recording; replies not visible logged-out).

- **Window, pre-registered:** "next week" from Sat 2026-12-12 is read
  as **2026-12-14 to 2026-12-20 inclusive** (Mon–Sun), with a grace
  tail to **2026-12-27**. A post inside the window is on-schedule; in
  the grace tail, late; after 2026-12-27, the promise is scored as
  missed under §4. These dates are fixed now so lateness cannot be
  redefined after the fact in either direction.
- **Cadence of checking:** one public check per day inside the window,
  one per week in the grace tail, then stop and score. Checking more
  often buys nothing: the post either exists or it does not, and
  intra-day absence is not evidence about anything.
- **Surfaces, in order:** (1) author's top-level posts (live-browser
  leg belongs to the parent — this seat cannot operate it and does not
  claim to have); (2) author's replies, if visible, since several
  prior hints were replies and the logged-out blind spot is already on
  record in HINTS.md; (3) public index/aggregators as a lagging
  cross-check only (see §2 — the index is demonstrably stale, so
  index-absence proves nothing).
- **Capture on landing:** status ID, URL, date/time as shown, full
  text verbatim, media description, reply/quote/top-level status, and
  whether it links or threads from the promise post. Counts/quotes/
  dates only; no key material copied if any appears — a claimed solve
  or prize movement stops this lane and routes to seat 301's stop rule
  / parent immediately, it is not processed here.
- **No contact:** no reply, DM, follow-for-access, or prompt to the
  author from the watch. The watch observes a public record; the
  author-ask decision (agent-300 Decision A) is owner-gated and
  separate.

## 2. Dedupe design (what counts as new)

A breakdown that recaps is the expected failure mode (agent-293
rubric: recap = non-operational). Dedupe keys, strongest first:

1. **Status ID** — exact match against `sources/` IDs and HINTS.md
   URLs. Known tail: …2130391382930112544 / …2130427801325154716 /
   …2130433759522791891 (2026-12-08), …2130463673206616566 /
   …2130716105316642937 (2026-12-09), 2131392651085906022
   (2026-12-11 grey-map), 2131453014422716899 (2026-12-12 promise).
   Any ID ≤ the promise ID is already-recorded material, however it
   is re-surfaced.
2. **Normalised text** — case/punctuation/whitespace-insensitive match
   against HINTS.md rows. A re-posted hint with new wording but the
   same content (e.g. another rainbow GIF, another "so close") is a
   **theme repeat, LR = 1**, not a new hint record.
3. **Media identity** — same image/GIF/diagram as an existing
   `sources/` artefact (rainbow chain diagram, BINGO GIF, mirror
   cartoon) = duplicate even under a new status ID; a *modified*
   diagram (new labels, new numbers) is new only in the modified
   element, and only that element is scored.
4. **Claim identity** — the unit of scoring is the individual claim,
   not the post. A long breakdown may contain nine duplicates and one
   new parameter; the nine earn nothing and must not dilute or
   inflate the one.

**Index-lag evidence (this seat's web check):** a public search for
the breakdown on 2026-12-12 returned an aggregator page
(writteninbitcoin.com) still presenting the 2026-03-01 skip-cipher
post as the author's most recent hint — nine months and ~14 hint rows
behind HINTS.md. Conclusion: public index absence is **not** evidence
the breakdown has not landed, and index presence of old material is
not new material. Dedupe is against the repo record (HINTS.md +
`sources/`), never against the index. Conversely, "not landed" in
this seat means exactly: not in the repo record and not surfaced by
the parent's brief — the replies blind spot means absolute absence
on X is **not** claimed.

**Solver-tool vs construction-tool dedupe (the trap this seat exists
to close):** the existing record already contains tool-flavoured
statements, all solver-side: "Nope just your Brian and everything in
the post" (2025-01-09, no software needed), rainbow-table/BSGS
vocabulary (2025-01-13 onward), "a little bit of understanding with
math would be helpful (ai can do it if you couldn't)" (2026-11-24).
These describe how the author imagines *solving*, and none of them
names how the grid/digits/key were *generated*. A breakdown repeating
any of them is a duplicate under keys 2/4 and fires nothing. Only
construction-side tool statements enter §3.

## 3. Seat-240 trigger check: pre-registered map for breakdown content

Seat-240 §2: generator verdict states CLOSED (default) / CLOSED+F9 /
INCONCLUSIVE / REOPENED / IDENTIFIED, movable only via three
exhaustive triggers — (i) author/tool evidence naming the generator
or tool; (ii) named pipeline + seed reproducing all 525 digits in CI;
(iii) independent evidence linking seed/parameters to key material.
Batch 31 may not add a fourth. Agent-294 restates the same gate:
breakdown naming tool, seed, generation order, or format.

| Breakdown statement (hypothetical forms) | 240 trigger? | Resulting state / authorised step |
|---|---|---|
| Names construction tool class: "I made the grid in a spreadsheet / with code / asked an AI for the numbers" (incl. seat-188 P5 form: code vs spreadsheet vs AI; if AI, code or raw text) | **(i) fires** | REOPENED, scoped to testing *that named class only*. Pre-register the test before running it. No general generator programme, no variant sweep. |
| Names tool + operation/parameters: function/formula, RNG, seed format, generation order, rejection rule, postprocess | **(i) fires, stronger** | REOPENED with a testable pipeline shape. Still not IDENTIFIED: identification needs §5's bar (named pipeline stated in advance, all 525 digits exact in CI, no silent degrees of freedom). |
| States seed/parameters *are* key-derived, or gives seed value/format tied to the wallet/passphrase | **(iii) fires** (and (i)) | REOPENED; key-relevance axis (240 §2) now has its own evidence. Any seed-as-key lane still needs separate pre-registration and the ≤20,000-check cap from trigger (ii)'s rule — a statement is not a licence to search. |
| Vague provenance: "I used a computer", "it took me a while", "I generated it randomly" with no class named | No | CLOSED stands. Record as provenance colour. "Randomly" without a mechanism is exactly the underdetermined composite batch 24 already priced. |
| Solver-tool statements (Brian/no-software, rainbow table, BSGS, "AI can do the math") — new or repeated | No | Duplicates/theme per §2. These were never generator evidence; 240's explicit non-triggers cover renderer/provenance detail and intuition without a named pipeline. |
| Render/layout tool only: font, image editor, how the picture was assembled | No (240 non-trigger: renderer/provenance detail) | CLOSED stands; routes to Batch 34 provenance seats (331–340) as prior evidence, where a named tool re-prices priors but does not reopen the generator lane by itself. **Boundary rule:** if the named render tool is also claimed to have produced the digits, that claim — not the rendering — is scored under row 1. |
| Hint-cadence/metering statements: "I hint when people get stuck", "I planned the hints", "I forgot about it for a year" | No | Not a 240 trigger in either direction. Routes to Batch 36 seat 354 (cadence/metering) and the flawed-vs-metering judgement (~3:1, batch 27). Scored once, there — not here, and not again in synthesis. |
| Construction chronology: key/passphrase chosen for puzzle vs pre-existing wallet wrapped | No (not a generator trigger) | Construction-axis evidence (agent-293 rubric item 4; K/P/N weights). Valuable, but it must not be cross-credited to the generator verdict (240 §4, grey-row analogue). |
| Nothing tool/generator/cadence at all (pure recap) | No | CLOSED stands verbatim; breakdown scored theme-only, LR = 1 (agent-293 rubric; agent-300 §0). |

**Reconciliation with batch 24's dead families:** if trigger (i) fires
naming a class batch 24 already rejected as sole mechanism (simple
spreadsheet, plain PRNG extraction, constrained models — batch-24
README: all simple RNG/spreadsheet/constrained models rejected, 19,022
oracle-checked, hits 0), REOPENED does **not** resurrect the rejected
enumeration. The pre-registered test must state what is new relative
to batch 24 — the specific function, order of operations, or
postprocess the author named — or it is confirmatory bookkeeping
(240 §1) and the verdict returns to CLOSED at batch close. An author
statement naming a class is evidence about provenance; it does not
retroactively make a rejected sole-mechanism fit correct, and a
misfit between the author's account and the digit fingerprint is
itself a finding (flawed/improvised model), to be reported as such
rather than fitted away.

**What this seat does not do:** no F9 pricing-test judgement (240 §3
is judged where it runs, if it runs), no seed search, no candidate
construction. Trigger (ii) cannot fire from a statement alone — only
from a CI-verified exact reproduction, which no breakdown text is.

## 4. Hint cadence: the record, and what the breakdown's timing can prove

From HINTS.md rows (dates as recorded; desk arithmetic only):

- **Burst 1:** 2024-12-21 → 2025-01-13 (23 days), 13 rows — dense,
  reactive, reply-driven.
- **Dormancy:** 2025-01-13 → 2026-02-13 (**396 days**, no rows), then
  two isolated rows 16 days apart (2026-02-13 "Grind", 2026-03-01
  skip cipher).
- **Second dormancy:** 2026-03-01 → 2026-11-16 (**260 days**).
- **Burst 2:** 2026-11-16 → 2026-12-12 (26 days), 14 rows — including
  the only operational hint (grey-map, 2026-12-11) and the breakdown
  promise one day later.

The cadence is bimodal: bursts separated by ~9–13-month silences.
That shape is consistent with both rival readings — an author
returning when attention returns (flawed/improvised, batch 27's
~3:1) and an author metering disclosure (expert metering) — because
burst timing correlates with solver attention under either model.
**Cadence alone therefore carries LR ≈ 1 today** and this seat
assigns it no weight; seat 354 owns any priced version, with base
rates, in Batch 36. Two timing observations are pre-registered here
only to prevent double-counting later:

1. **On-schedule landing (≤2026-12-20)** is weak evidence of an author
   currently engaged; it is *not* evidence the content is operational
   (content is scored by §3 / agent-293 rubric, timing adds nothing).
2. **Missed promise (>2026-12-27, no breakdown, no explanation)** is
   one weak datum for flawed/improvised over metering — the same
   datum agent-293's rubric already anticipates ("a breakdown of
   non-operational content fits the flawed model"). It may be counted
   **once**, in Batch 36's Δ table, capped like other null-batch
   movement (agent-300 §0: Δlog₁₀ N ≤ +0.05 once per batch). It must
   not be counted here, again at Batch 31 close, and again at 354.

Note the promise's placement: it follows the grey-map hint by one
day, inside burst 2. If burst-2 pattern holds, the breakdown — if it
comes — comes while attention is live; a slide into a third dormancy
without it would itself be the cadence datum in (2).

## 5. Hand-off to seat 310 / coordinator

- Batch-31 close records this lane as: **breakdown not landed at seat
  309; watch window 2026-12-14–20 (+grace to 12-27); dedupe keys and
  240-trigger map pre-registered above; generator verdict unchanged
  CLOSED (provenance-only); cadence LR ≈ 1, missed-promise datum
  reserved single-count for Batch 36.**
- If the breakdown lands before batch close, seats 304–309 execute
  against §3's map and agent-293's rubric verbatim; any REOPENED
  verdict names the single scoped test it authorises (240 §6).
- If it has not landed by batch close, that is recorded as "not
  landed", weights carry verbatim, and the watch continues under §1
  without consuming further seats until it lands or 2026-12-27 passes.

## Candidates checked

0. No candidate constructed, checked, or printed; no simulation or
local run; siblings 301–308/310 not read, predicted, or counted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Parent/coordinator: run the §1 watch (live-browser leg is the
parent's); on landing, dedupe by §2 and judge tool/generator/cadence
claims by §3 before any other lane touches them. No commit or push
from this seat.
