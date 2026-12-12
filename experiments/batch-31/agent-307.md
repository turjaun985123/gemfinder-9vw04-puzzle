# Seat 307 — Breakdown construction/timeline: watch/dedupe + direction-LR design

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Breakdown **not landed** at this seat's check (2026-12-12). Desk/design
only: no local run, no oracle, no author contact, no shared file touched.
This seat moves no weight; it pre-registers how a construction/timeline
statement in the promised breakdown would be priced, so seat 310/310's
successor and Batch 36 apply arithmetic instead of absorbing narrative.

Sources: `HINTS.md`, `PUZZLE.md`, `agents/ROSTER4.md` (seat 307 line),
seat 258 (wallet biography), seat 259 (weights/flip thresholds),
seat 293 (breakdown rubric, item 4), seat 294 (D-BOTH-STRAINED),
seat 300 §4 (Batch 31 design), batch-30 README.

## 1. Watch / dedupe result: not landed, and not yet due

- Repo record: latest author item is the 2026-12-12 promise itself —
  "Sometime next week I'll do a fast breakdown on the puzzle so far.
  Happy hunting" (`HINTS.md`, status `2131453014422716899`, 00:16; no
  other new top-level posts, replies not visible logged-out). No
  breakdown file exists under `sources/` (latest is
  `gemfinderofx-2026-12-11.md`, the grey-map post), and
  `experiments/batch-31/` was empty at check.
- Public web check this seat (one search, author handle + token +
  "breakdown"): no breakdown post surfaced. The one relevant aggregator
  result is stale — it lists 2026-03-01 as the latest hint and a
  2026-11-25 solve check — so its silence is **not** evidence of
  non-publication, only of non-indexing. Logged-out X replies are a
  known blind spot (seat 300 / Batch 33 seat 321); a reply-thread
  breakdown would be missed by both checks above.
- Timing: promised 2026-12-12 for "sometime next week". Non-arrival on
  2026-12-12 is inside the promised window: **a schedule fact, LR = 1**
  in every direction (seat 300 §4). Silence only becomes (weak) data
  after the window closes; §5 prices that, capped.

Dedupe keys for the landing check (apply before any LR): status URL/id,
exact quoted text, media inventory, top-level vs reply vs repost, and
author-vs-third-party (a recap/aggregator summary is not an author
statement and prices at LR = 1 until the primary text is captured).
Any statement that merely restates a §2 anchor is a duplicate: LR = 1,
however it is phrased.

## 2. Timeline anchors already priced (restatement = duplicate)

These are in the record and already inside the weights; a breakdown
repeating them adds nothing:

| Anchor | Already priced as |
|---|---|
| Address funded 2021-01-05, ~4 years before the 2024-12-21 post | Seat 258: fresh-for-post falsified; reuse-old LR ≈ 10.5 (range 6.4–30.8) vs purpose-built-2021 steelman — segregation intent, **not** secret origin |
| Spends 2021-10-20 and 2024-11-28 (23 d pre-post, round 420,000-sat trim, balance 20,760 sats over advertised 0.02 BTC, 2 UTXOs) | Seat 258 blocks B1–B4; the latent "prize address as savings" trait is the priced quantity |
| Token/mask example 2025-01-02; "spelling incorrect on purpose" 2025-01-13; `0` "appears as is in the WIF" 2026-11-16, then "not taking things at face value" 2026-11-21 | Token locus unresolved; literal-in-WIF proof-dead (Base58 has no `0`); seat 305's lane |
| Grey-map sentence 2026-12-11 | Only operational hint; enumeration-exhausted (batches 22–23) |
| Close-call claims, rainbow/Shanks repetition | LR ≈ 1 (seats 267/293); seats 306/308 lanes |

Current direction weights (seat 259, carried by 294/300, judgement —
not a measured posterior): **K (key-first) 6.4% / P (puzzle-first)
5.5% / N (null: flawed, metered, or other) 88.1%**. Odds N:K ≈ 13.7,
N:P ≈ 16.1, K:P ≈ 1.18 (nominal; effectively tied). Pre-registered
flip thresholds (seat 249 via 259/300, unmoved): **LR ≥ 20 K-over-N**
or **LR ≥ 30 P-over-N** to put a direction on top; declaration grade
(≥2/3) needs LR ≈ 29 (K) / ≈ 35 (P). K/P order flips on any
P-over-K LR ≥ 1.18. Flawed-vs-metering inside N: ~3:1 flawed
(batch 27 judgement, via 293/294).

## 3. Statement classes and pre-registered LRs

One statement, one class, one LR. Multiple construction statements in
one post are **one correlated testimony**, not independent multipliers
(§4 cap). Every LR below is judgement, stated with its sensitivity
driver; the denominator must always be named (LR_KN, LR_PN, LR_KP,
LR_N· are different quantities and must not be substituted).

**C0 — Recap / theme / restated anchor.** Chronology already in §2,
"it's been years", engagement talk. **LR = 1** all directions.
Weights carry verbatim. This is the modal expected landing (seat 293).

**C1 — Vague chronology, no order.** "I made this a long time ago",
"I've had the wallet forever", "took me ages to build". Compatible
with K, P-2021-steelman, and N; the old-wallet part is already priced
by seat 258. **LR ≤ 1.5** for the favoured direction, and only if the
wording excludes a §2 anchor reading; otherwise C0. Never flips
anything; at most nudges K/P order.

**C2 — Explicit order, no mechanism (pure testimony).** "I already had
the key/wallet and built the puzzle around it" (→K) or "I made the
grid/passphrase first and derived the key from it" (→P), with no
checkable detail. Price as testimony, not fact:

  LR = P(says X | X true) / P(says X | rival true)

Sensitivity: a cooperative, accurate author (0.8 / 0.1) gives LR 8;
this author's record — face-value contradictions, deliberate
misspelling, "not at face value" — argues for a fatter false-statement
rate (0.6 / 0.2 → LR 3; 0.7 / 0.15 → LR ≈ 4.7). **Pre-registered cap:
testimony alone LR ≤ 5** toward K or P over each rival, regardless of
confidence of phrasing. Rationale: even LR 8–18 (the optimistic
testimony range) does not reach the 20/30 flip thresholds, and
uncapped testimony is exactly the post-hoc absorption seat 293's
rubric exists to prevent. Worked effect at the cap (LR_KN = 5, P/N
relative odds unchanged): K 6.4 → **≈25.5%**, P ≈ 4.4%, N ≈ 70.1% —
material, N still top. LR_PN = 5: P → **≈22.5%**, K ≈ 6.1%,
N ≈ 71.4%. LR 3 either way lands the favoured direction at ≈15–17%.
Direction order flips; the ranking does not.

**C3 — Order + checkable detail matching an unused observable.**
E.g. a date/tool/order-of-operations claim that predicts something not
used to fit it: the 2024-11-28 trim's purpose, token predating the
key (or coined for the puzzle), grid crop/continuation, a named tool
whose defaults match Batch 34 provenance. The corroboration, not the
testimony, does the work — and only the part **not already priced**:
restating the 2021 funding corroborates nothing (seat 258 spent it).
**LR 5–15** for the favoured direction over N, scaled by how specific
and how unused the matched observable is; **token-predates alone is
capped LR_KP ≈ 3–5** (seat 300) and flips K/P order only — it must
not be booked as LR_KN. LR ≥ 20/30 from C3 requires the detail to be
effectively unguessable under N (e.g. predicts a Batch 34 fingerprint
before that batch runs); claim that only with the prediction quoted
verbatim and dated before the check.

**C4 — Order + operational mechanism.** Named KDF/passphrase shape,
extraction rule, output type/length/alphabet, dummy worked example
(seat 293 items 1–3, 5). This is no longer a direction statement: it
is a trigger item. **Statement alone still caps at C2's LR ≤ 5**;
the large LR is earned only by the bounded follow-up test it
pre-registers (control-beating extraction, reproduced derivation).
A mechanism that tests null is evidence *against* its direction at
the tested scope — price that symmetric outcome in advance, do not
book the announcement and forget the test. Routing: seat 300 §4
pre-emption, one bounded batch sized to the mechanism.

**C5 — Flawed/lost admission.** "I don't remember exactly", "I may
have made a mistake", "the key/hint was wrong", no fixed solution
recoverable as intended. This splits N toward its flawed branch and
taxes both K and P. Sensitivity: P(admission | flawed-N) ≈ 0.3–0.6
vs P(admission | clean K or P) ≈ 0.02–0.05 gives LR_N· ≈ 6–30, but
an admission can also be engagement/metering theatre, so **cap
LR_N-over-K and LR_N-over-P at 5 each** for a bare admission (higher
only if it names the specific flaw and that flaw checks out against
the record — then it is C3-grade corroboration for N). At cap 5:
N 88.1 → **≈97.4%**, K ≈ 1.4%, P ≈ 1.2%. At LR 3: N ≈ 95.7%.
Note the asymmetry: N is already top, so C5 mostly retires the
direction question rather than flipping it; Batch 36 should record
it as flawed-branch mass, not as K-vs-P evidence.

**C6 — Metering admission.** "I'm releasing this in stages", "the
next hint will make it clear", deliberate withholding with a stated
plan. Moves mass *within* N (metering branch up, flawed down from
~3:1) and is **direction LR ≈ 1** for K/P/N unless paired with a
C2/C3 chronology, in which case price the chronology part only.
A metering claim with a dated, parameter-bearing follow-through
promise becomes testable at that date (§5); without one it is theme.

**C7 — Chronology contradicting the chain.** E.g. "I created the
wallet for the puzzle in December 2024" — deterministically false
(funded 2021-01-05). The literal claim prices at LR ≈ 0; the
*utterance* is evidence about author reliability: it widens every
C2 false-statement rate in this table (re-price C2 caps down, e.g.
5 → 3) and adds capped flawed-N mass (**LR_N· ≤ 3**). Do not book
it as K evidence via "he must mean he reused it" — that reading is
the absorber's, not the author's.

**C8 — Token timeline.** Token predates key / derived from key /
coined for puzzle / mask is schematic-vs-literal. Seat 305 owns the
contradiction analysis; this seat prices only direction: predates-or-
derived-from-key → K-over-P **LR_KP 3–5 max**; coined-for-puzzle →
P-over-K same cap; schematic mask → mild N (already strained in
batch 25, seat 242: do not double-book; LR_N· ≤ 2 and only for the
increment over "mask is schematic" as already recorded).

## 4. Dependence and caps (the anti-double-count rules)

1. **Seat 258 is spent.** Any breakdown content whose evidential force
   runs through "old wallet / early spends / trim" is C0. New force
   must come from order, mechanism, or an unused observable.
2. **One post = one testimony.** Sum of C2/C6/C8 testimony LRs from a
   single breakdown caps at **LR 5** in any one direction; C3/C4
   corroboration may exceed it only via the checked observable/test,
   priced separately and labelled.
3. **No denominator laundering.** LR_KP 3–5 (token) plus LR_KN 5
   (testimony) is not LR_KN 15–25. Convert through the full
   K/P/N odds or do not combine.
4. **Null-batch cap unchanged.** A C0/C1 landing is not a null
   enumeration batch; it applies **no** Δlog₁₀N +0.05 (seat 300 §5
   cap is for enumeration nulls, at most once per batch). Weights
   carry verbatim: 6.4 / 5.5 / 88.1.
5. **Sensitivity reporting.** Any applied LR must be reported at
   low/central/high (e.g. C2: 3 / 5-cap / 8-uncapped-shown-but-not-
   booked) with resulting K/P/N at each, and against the seat-259
   base variants (N 85–92%): no class below C3-corroborated or
   C4-tested flips N off the top under any base variant — verify
   before claiming otherwise. Reference points from the central
   base: LR_KN 2/3/5/10/20 → K ≈ 12.0 / 17.0 / 25.5 / 40.6 / 57.8%;
   LR_PN 2/3/5/10/30 → P ≈ 10.4 / 14.9 / 22.5 / 36.8 / ≈63.4%.

## 5. Silence / late arrival pricing

- Inside "next week" (through ~2026-12-20, reading the promise
  generously): **LR = 1**, no seat spent re-checking more than the
  Batch 31/33 watch cadence; each check logs date + surfaces checked
  + dedupe result, so "not landed" is a record, not a vibe.
- Window closes with no breakdown, or a C0-only post: weak evidence
  for flawed/improvised over expert metering (seat 293: metering
  predicts ≥1 checkable parameter after two years). Price **inside N
  only**: flawed:metering 3:1 → at most ~4:1, **direction LR = 1**
  for K/P/N. Do not compound per week of silence; one capped update,
  then it is spent until a new promise resets the clock.
- A late C2–C5 landing prices exactly as §3; lateness itself adds
  nothing beyond the one capped metering update above.

## 6. Routing / feed-forward

- Seat 310: classify each breakdown statement C0–C8 (this seat) in
  the per-statement table alongside 304–309 classes; verdict
  `INTAKE-NOT-LANDED` if still absent at batch close — with this
  design as the standing pricing rule when it does land, so a later
  landing does not need a fresh design seat.
- Batch 36 (seats 351–360): C2/C3/C8 outcomes are its direction
  observables (351 old-wallet re-price must not re-spend 258; 352
  token-predates inherits the LR_KP 3–5 cap; 353 flawed-vs-metering
  inherits §5's capped silence update; 358 flip-LR table inherits
  §4.5 reference points).
- Batch 39: if the breakdown lands C0/C1, the chronology question
  ("chosen for the puzzle, or wrapped around a pre-existing
  wallet?" — seat 293 item 4) remains the highest-value single ask
  on direction, approval-gated as Decision A; this seat does not
  contact the author.

## Verdict

Breakdown **not landed** (repo + public search; aggregator stale,
logged-out replies unobservable — absence is not proof, and arrival
is not yet due). No construction/timeline evidence exists to price
today: **weights unchanged K 6.4 / P 5.5 / N 88.1, LR = 1**.
Pre-registered design: recap/vague chronology LR = 1–1.5 (old-wallet
force already spent by seat 258); explicit order as pure testimony
capped LR ≤ 5 (favoured direction → ~23–26%, N still top);
order + unused-observable corroboration LR 5–15, token-predates
LR_KP 3–5 only; mechanism statements earn large LRs only through
their bounded test, not their announcement; flawed admission capped
LR_N· ≤ 5 (N → ~97%); metering moves mass inside N only;
chain-contradicting chronology taxes author reliability and re-prices
testimony caps down; silence past the window is one capped
inside-N update, never compounded. Nothing a breakdown can *say*
about construction, short of a checkable mechanism that then tests
positive, reaches the LR 20/30 flip thresholds — that is the honest
expectation to carry into intake.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.
