# Agent 304 — Breakdown grey/map: watch/dedupe + parameter-vs-theme test

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Watch/dedupe and
pre-registration seat only (ROSTER4 seat 304; agent-300 §4): the
breakdown has **not landed** as of this seat, so there is no grey/map
statement to classify. No local run, no script, no author contact, no
shared file touched; this file only. Sources: `HINTS.md`,
`sources/gemfinderofx-2026-12-11.md`, `PUZZLE.md`, seats 230/280/293/
295/300, and the public searches in §1.

## 0. Verdict up front

`GREY-BREAKDOWN-NOT-LANDED` — a schedule fact, **not a null and not
evidence** (agent-300 §4). The promise was made 2026-12-12
("Sometime next week I'll do a fast breakdown on the puzzle so far",
HINTS.md); this seat runs the same day, inside the promised window, so
absence carries LR = 1 in both directions: it neither demotes grey
further nor supports a metering/flawed reading. Grey stays exactly as
seat 295 left it — **very weak / near-dead, demoted, illustrative
posterior ≈0.03–0.07**, enumeration-exhausted (batch 22 census not
control-beating, F = 169 real vs 202/254/267/228 controls; batch 23
all 9 residual cells null as enumerated). Weights carry verbatim:
K 6.4 / P 5.5 / N 88.1. This seat's product is the test in §3,
registered **before** any breakdown content is read, so a future
grey/map statement is scored, not absorbed (seat 293's rubric,
specialised to the grey lane).

## 1. Watch result (public surface, 2026-12-12)

Two public web searches, no author contact, no live-browser leg:

| Query | Result bearing on breakdown |
|---|---|
| `GemfinderOfX breakdown puzzle 9vw04 grey numbers map` | No breakdown post indexed. Top hit is an aggregator page (writteninbitcoin.com) whose "latest hint" is still 2026-03-01 — it lags this repo by the whole December hint run, so its silence is weak evidence about anything after November. Remaining hits unrelated. |
| `"2131453014422716899" OR "fast breakdown" GemfinderOfX` | No indexed copy of the promise post or any successor; all hits unrelated. |

Caveats, stated so the watch is not over-read: X replies are
unindexed (batch 27), aggregators lag (above), and a same-day search
inside a "next week" window is expected to find nothing. The watch
therefore **confirms only "not landed in the public index"**, which is
what the parent brief already stated. It does not close the surface;
seat 327 (new author posts watch) and the parent's live-browser leg
remain the instruments for X itself. If the breakdown lands as an
X reply/thread rather than a top-level post, this seat's dedupe table
(§2) and test (§3) apply unchanged — format is not a classification
input.

## 2. Dedupe ledger: grey/map content already in the record

Any breakdown statement matching a row below is a **duplicate** —
theme class, LR = 1, recorded as a repeat, never as corroboration.
Repetition by the author does not raise grey's prior; the 2026-12-11
sentence was already priced into the demoted state (seats 293/295).

| # | Already-recorded content | Source | Duplicate if breakdown says… |
|---|---|---|---|
| D1 | Grey numbers are **not shift instructions**; they are a **map**: "which characters to take, and in what order" | 2026-12-11 image post | "grey = map / selection + order / not Caesar" in any wording |
| D2 | Mirror framing; grid identical on both faces of the mirror image | 2025-01-04; 2026-12-11 image | mirror imagery, "look in the mirror", doubled grid shown again |
| D3 | Fixed-interval skip: "Every Nth character… fixed interval skip cipher", N unspecified | 2026-03-01 | skip/selection language **without an N** (with an N it is seat 306's parameter, and grey-relevant only if tied to the grey digits) |
| D4 | "Not taking things at face value"; spelling incorrect on purpose; grey `O` reads as `0` | 2026-11-21; 2025-01-13; source note | face-value/spelling immunisers, O/0 wordplay |
| D5 | Closeness: "1 person was really close", "so so close", "making good headway" | 2026-11-21 → 2026-12-09 | closeness about grey solvers without a named method (seat 308; LR = 1) |
| D6 | Breakdown promised, "fast", "sometime next week" | 2026-12-12 | a further promise/schedule statement with no mechanism content |
| D7 | Grid facts: 20 grey `O` pairs, digits known in reading order; 21×50 grid, colour by pair, no lowercase | seat 008; PUZZLE.md | restating grid/grey facts this repo already holds |

Dedupe is by **content, not wording**: paraphrase, new imagery, or a
video restating D1–D7 is still a duplicate. Conversely, a statement
that *looks* like D1 but adds one axis value (§3) is not a duplicate —
the added value is the whole content and is classified on its own.

## 3. Pre-registered parameter-vs-theme test (grey/map lane)

### 3.1 The open axes

The 2026-12-11 sentence fixed the *kind* of operation (selection +
order) and nothing else. Every axis below is open in the record
(seats 293/295); a breakdown statement earns "parameter" only by
fixing at least one of them to a value **not already in §2**:

| Axis | Open values include (non-exhaustive) |
|---|---|
| A1 Pool | whole grid / pairs only / one colour class / post text / alphabet cycle / token frame |
| A2 Unit | single grey digit vs digit pair (chunking, overlap) |
| A3 Indexing base | 0-based vs 1-based; count from where |
| A4 Order rule | reading order of grey digits / sorted / reversed / mirror-doubled / repeated passes |
| A5 Cursor rule | absolute position vs advance-from-last-take; wrap vs stop at pool end; repeats allowed or not |
| A6 Take | letter, digit, pair, or neighbour of the selected cell |
| A7 Output | type (WIF fragment / hash input / passphrase / scalar material), length, alphabet |
| A8 Endpoint | what the extraction feeds (mask middle, hash/KDF name, BSGS interval, nothing further) |

### 3.2 Decision procedure (apply in order, quote verbatim)

1. **New axis value?** Does the statement fix ≥1 of A1–A8 to a
   specific value absent from §2? Negations count ("single digits,
   not pairs" fixes A2; "not shift" does not — D1). Vague intensifiers
   ("the *right* characters", "in the *correct* order") fix nothing.
2. **Quotable source?** Verbatim text/media + date + URL captured by
   seat 301's protocol. A paraphrase by a third party is not a
   parameter until the author wording is captured.
3. **Seat-free instantiation?** Can the bounded test be specified
   without the executing seat choosing any remaining axis value by
   taste? Remaining axes may only take values already frozen in prior
   seats (e.g. batch-22/23 cell specs) — declared in advance, all of
   them, multiplicity counted.
4. **Already-dead cell?** Does the fixed value land exactly on a cell
   batches 22–23 (or earlier) already ran null as enumerated?

### 3.3 Grades and routing

| Grade | Condition | Routing / LR |
|---|---|---|
| **P-full** | Worked dummy example, or values fixing enough axes that step 3 passes with ≤ the pre-declared frozen defaults | Named trigger (295 §4(i)). Pre-empts roster: one bounded pre-registered batch sized to the mechanism (agent-300 §3), controls per §4. Flip thresholds unchanged (LR ≥ 20 K/N, ≥ 30 P/N) — a parameter authorises the test; only a hit or a G2/280-§2.2 separation moves weights |
| **P-partial** | ≥1 new axis value, but step 3 fails (other axes still seat-chosen) | Trigger for a **design seat only**: freeze the remaining axes from prior specs, price multiplicity, state the cap — no enumeration in the same step. LR = 1 until that design is registered; the parameter is recorded in HINTS.md draft (seat 310) so it cannot be re-absorbed later |
| **R (rival-killing)** | Step 4 yes: author names a mechanism already null as enumerated, or negates a live cell | Ledger update, not a grey revival. Also direction evidence (author endorsing a dead mechanism fits flawed/N better than metering) — priced by seats 303/307 with sensitivity, capped Δ at most once per batch; never quoted as grey support |
| **T (theme)** | Matches §2, or fixes no axis | LR = 1. Weights, grey posterior, and fragment tiers carry verbatim. Recorded as duplicate count only |
| **A (ambiguous)** | Plausible parameter reading exists but wording does not fix a value | Theme until a seat states the operational reading with the parameter source quoted (agent-300 §4 taxonomy rule). Ambiguity is never resolved by trying both readings and keeping the better — that is axis-shopping, the failure mode seat 293 flagged |

Illustrations (invented wordings, **not** author quotes): "the grey
numbers point into the grid itself" → P-partial (A1 fixed, A2–A8
open). "take the 1st, then 0th…" with a toy example → P-full. "the
grey numbers are the key to the order" → T (D1 paraphrase). "people
are overcomplicating the grey part" → T/A, LR = 1.

### 3.4 What this test forbids

- No grey sweep on a P-partial: one fixed axis does not license
  enumerating the product of the rest (dead lane, agent-300 §1;
  reopen trigger is a *sourced parameter*, and the sweep it licenses
  is the bounded one in §4, not the residue).
- No retro-fitting: an axis value "implied" by a breakdown image
  (arrow positions, highlighting) counts only if seat 301's capture
  records it as author-shown content, stated before any test is run.
- No double-counting with seat 306: if one statement fixes both a
  grey axis and a skip N, it is one parameter with two routings, not
  two independent LRs.

## 4. Bounded instantiation design (only if P-full lands)

Registered now so it cannot be widened after content is seen:

- **Spec first, in CI, counts only**: exact pool/unit/base/order/
  cursor/take/output from the quoted parameter; remaining axes only
  from frozen prior specs, enumerated in the spec; declared cap and
  multiplicity (product of all free choices) stated before the run.
  No local runs (standing law); GitHub Actions CI is the judge.
- **Controls mandatory**: identical pipeline on M/G/N colour classes
  and shuffled-grey, same cap (batch-22 pattern). Grey must beat
  controls on the pre-stated metric (280 §2.2 / seat-230 G2 bar);
  Base58-clean yield at background rate is non-signal, as F = 169
  already showed.
- **Dedupe before pricing**: any fragment yield is deduped against
  the existing census (grand union F = 169, `F_unique` only) and
  batch-23 cell outputs; duplicates are zero coverage. Yield routes
  through seat-220 tier pricing; it never joins Run A retroactively
  and never delays it.
- **Output-shape branch**: if A7 names hash-input/passphrase rather
  than a WIF fragment, the lane is hit-only (280 §2: hash near-misses
  are non-signal) and the KDF/endpoint (A8) must be author-named, not
  seat-chosen, or the grade drops to P-partial.
- **Stop rules**: hit → sealed-hit protocol, stop-and-report, no key
  material in repo. Completed null → closes exactly the instantiated
  cell(s) as enumerated, quoted no wider; grey posterior updates only
  via seat-230 §4-style arithmetic by the synthesis seat, not here.
- **No contact**: an ambiguous parameter routes to Batch 39's ask
  pack (approval-gated), never to a follow-up question from an
  intake seat.

## 5. Close

Seat 304 closes as **watch/dedupe + pre-registration**: breakdown not
landed in the public index as of 2026-12-12 (inside its promised
window, LR = 1), seven dedupe rows frozen, and the parameter-vs-theme
test (§3) plus bounded-instantiation design (§4) registered before
content exists. On landing, seat 310's synthesis should classify each
grey/map statement P-full / P-partial / R / T / A against §2–§3
verbatim; a T-only breakdown leaves grey very weak/near-dead and all
weights untouched, and that outcome must be recorded as fast as a
parameter would be — before it spawns folklore (agent-300 §2.1).

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
