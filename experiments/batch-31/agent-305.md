# Agent 305 — Breakdown token/WIF/mask: watch/dedupe + contradiction tests

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Breakdown not landed
at writing (parent intake state; my web search 2026-12-12 found no
breakdown post in the public index — top aggregator result still
lags at the 2026-03-01 skip hint). Per seat 300 §4 this seat therefore
runs as watch/dedupe + pre-registered test design, recorded as
"not landed" — a schedule fact, **not evidence, LR = 1, no weight
move, no capped Δ consumed**. Design only: no script, no local run,
no candidate constructed, no author contact, no commit, no shared
file touched. Sources: `PUZZLE.md`, `HINTS.md`, seats 242/248/293/300,
batch-30 README, `agents/ROSTER4.md` seat 305 / Batch 35 entry gates.

## 1. Watch state and dedupe baseline

Promise on record: 2026-12-12, "Sometime next week I'll do a fast
breakdown on the puzzle so far" (`HINTS.md`, 26 posts / 31 records).
Until a post lands and is captured by seat 301's protocol (URL, date,
handle, media inventory), this lane's verdict contribution to seat
310 is exactly `INTAKE-NOT-LANDED` for token/WIF/mask. Absence in
search index does not prove absence on X (replies unindexed, batch
27); the live-browser leg is the parent's, not this seat's. Landing
whenever it occurs re-triggers §§2–4 below verbatim; nothing here
needs re-derivation, which is the point of pre-registering it.

Token/WIF/mask baseline — a breakdown statement is **new** only if it
differs from every row by a named parameter, not by wording:

| Date | Baseline statement | What it already fixes |
|---|---|---|
| 2024-12-21 | Token `9vw04` in post, grid image, "everything … within this message" | Token exists; locus unstated |
| 2025-01-02 | `******9vw04********************9vw04` (36 chars); "All 5 of these numbers and letters appear 2 times in the private key example" | Mask shape; "2 times" ambiguous substring-vs-count |
| 2025-01-05 / 01-13 | "WIF"; "Yes it is a WIF … 100% possible" | Target format claimed WIF |
| 2025-01-13 | "the spelling is incorrect on purpose" | Some spelling is deliberate; which, unstated |
| 2026-11-16 | "Yes it is a 0 (zero) not a 'o' and yes it appears as is in the WIF" | `0` literal, in-WIF literal — jointly impossible (Base58 has no `0`) |
| 2026-11-21 | "not taking things at face value"; "even if technically not 'correct'" | Immuniser; resolves nothing by itself |
| 2026-11-27 | BINGO GIF reply to: how does `9vw04` appear in WIF when grid has no lowercase? | Acknowledgement only; no rule |

Dedupe rule (applies at intake): normalise quote (case/whitespace),
key on status URL/id + date. A repeat or paraphrase of a baseline row
with no new parameter = **duplicate, LR = 1, zero coverage**, however
emphatic. A statement that contradicts a baseline row (e.g. retracts
"0 not o") is new and is classified under §3, with the retraction
quoted — retractions are data, not embarrassments to smooth over.
Any purported key/WIF/solution text: do not copy; record source,
date, claim type only; stop-and-report (seat 300 §4 / 270 §1 law).

## 2. The contradictions this lane owns

From `PUZZLE.md` "Contradictions to resolve, not paper over":

- **C1** — `9vw04` "appears as is in the WIF" vs Base58 excluding `0`
  (also `O`, `I`, `l`). Literal-in-WIF is proof-dead today (seat 293);
  only a locus or spelling change can revive any token claim.
- **C2** — 36-char mask vs 51/52-char WIF (51 uncompressed, 52
  compressed `K`/`L`-prefixed, the form matching the P2WPKH prize).
  Seat 242: mask is schematic under every grind-feasible reading;
  twice-at-mask-slots would have cost 58¹⁰ ≈ 4.3×10¹⁷ author trials,
  and the wallet was funded 2021, years before the post.
- **C4** — Grid has no lowercase vs token `v`,`w` lowercase. Lowercase
  `v`/`w` are legal Base58; the gap is grid→token production, not
  WIF legality. BINGO (2026-11-27) is the only author response and
  carries no rule.
- C3 ("just your Brian" vs BSGS/rainbow) is seat 306's lane; a
  breakdown sentence touching both is split, each half classified
  in its own lane, never double-counted.

Non-resolutions, pre-registered so they cannot be absorbed later:
"not at face value", "spelling incorrect on purpose", "it's there /
look harder", closeness claims, and GIFs resolve **none** of C1/C2/C4
and stay theme, LR = 1 (seat 293 rubric item 3 is the bar: token
locus stated plainly, with how `0`/lowercase are legal there).

## 3. Formal classes a breakdown statement could land in

Exactly one class per statement (seat 300 §4 taxonomy). "Operational"
requires the quoted parameter in the right-hand column; without it
the statement is theme until a seat states the operational reading
with its parameter source quoted.

| Class | Resolves | Statement must name | Bounded test it licenses |
|---|---|---|---|
| **T1 Repaired-spelling in WIF** — token is `9vwo4` (lowercase `o`), substring once/twice or each char twice (count reading, seat 242) | C1 by retracting "0 not o"; C2 only if positions given | Spelling, substring-vs-count, positions if claimed | Positions → prefix/checksum attainability + MITM placement pricing (282/205 gates); no positions → pricing only, **no grind** (twice-anywhere ≈ 4.6×10¹⁴, seat 242). Count-only → rival-killing for mask-position searches |
| **T2 Literal in preimage** — token/mask frame is passphrase or hashed frame, WIF is output | C1, C2, C4 (all legal in a preimage) | Hash/KDF name + exact frame template (head-6 / middle-20 / tail source) | One bounded CI construction set from the stated template, counts only, matched controls (shuffled middle, token variants); dedupe vs brainwallet/puzzle-first spent-as-enumerated (batches 26/28) — new only where template differs |
| **T3 Mask schematic** — 36 chars illustrate counts/idea, not positions or length | C2 by demotion | That the mask is illustrative | None. Rival-killing: closes mask-position pricing permanently; capped Δ at most once for the batch (seat 303 routing) |
| **T4 Mask as WIF interior fragment** — 36 contiguous chars inside the 52-char WIF, token at relative slots 6–10 and 31–35 | C2 arithmetically (52 − 36 = 16 outside chars) | Placement `p` of the fragment, or fragment source (which extraction fills the 20-star middle) | If `p` ∈ 2..9 and source is a grey extract: **already covered** by frozen MITM Run A (F = 169, mask-frame claim 3) — duplicate, zero new coverage. New only if `p` outside frozen range or source outside censused families → dedupe + seat-220 tier pricing before any run talk |
| **T5 Named transform** — mirror/reverse, case-fold, `0`→`o` substitution, Base58-index arithmetic, shift, BINGO-as-grid-rule producing lowercase | C1 and/or C4, per transform | Exact transform + locus (grid, token, or WIF) + direction | Pre-declared transform set with multiplicity priced batch-wide; matched controls (token-like strings under same transform); dedupe vs encoding zoo ENC-NULL-AS-ENUMERATED (batch 28) and Batch 35 seats 342–344 — a renamed dead transform is a duplicate |
| **T6 Token is label only** — `9vw04` identifies the puzzle, appears nowhere in key/preimage | C1/C4 by retraction | That "appears as is" was not literal | None. Rival-killing for all token-embedding lanes; direction/flawed-vs-metering weight is seat 307's, not this lane's |
| **T7 Format variant** — target is a named non-standard encoding (not 51/52 WIF) whose length/alphabet fits mask/token | C1, C2 | Encoding name + length + alphabet | Length/alphabet arithmetic first (does 36 and `0` fit at all?); only then a bounded construction design. Unnamed "another format" = theme |

Classes T1–T7 are exhaustive for this lane by construction: any
token statement either fixes locus (WIF / preimage / nowhere),
spelling/transform, mask semantics (positional / fragment /
schematic), or format — or it fixes none and is theme. A statement
claiming two classes (e.g. T2 frame *and* T4 fragment) is split and
each half tested on its own parameters; joint claims get no joint
credit.

## 4. Contradiction test design (pre-registered)

For each contradiction: resolving evidence, decisive check, kill
condition. All checks design/CI-counts only; oracle candidates stay
0 in this seat and in any intake seat — a licensed test is a
*proposal* to seat 310/coordinator for one bounded follow-up batch
(seat 300 §4), not a run launched from intake.

- **C1 test.** Resolved iff statement lands in T1/T2/T5/T6/T7 with
  its parameter quoted. Decisive check is arithmetic, not search:
  alphabet membership of the claimed string in the claimed locus.
  Kill: statement reasserts literal `0` in a Base58 WIF with no
  transform/locus change → contradiction stands, statement classed
  theme/immuniser, LR = 1, and the reassertion itself is logged as
  flawed-model-consistent for seat 307 (no weight moved here).
- **C2 test.** Resolved iff T2 (frame length is the point), T3
  (schematic), T4 (fragment + placement/source), or T7 (format
  length) with parameters. Decisive checks: length arithmetic;
  for T4, placement vs frozen Run A coverage and checksum-tail
  attainability at that placement (205/282) before any pricing.
  Kill: mask re-shown unchanged, or "36 is part of it" with no
  placement/source → duplicate of 2025-01-02 baseline, zero coverage.
- **C4 test.** Resolved iff T2/T6 (grid never had to produce the
  token), or T5 with a grid→lowercase production rule stated
  exactly enough to apply to a toy row (seat 293 rubric item 1
  standard: worked mini-example). BINGO explained as a named grid
  rule (rows/columns/diagonals/calls) counts only with the mapping;
  BINGO repeated or glossed as "you got it" is theme. Kill: rule
  that also produces lowercase everywhere / nowhere on controls
  (M/G/N/shuffled rows) — separation bar 280 §2.2, multiplicity
  batch-wide.
- **Cross-checks that must accompany any operational claim:**
  (i) chronology — a T1/T4 claim implying author grinding must
  survive seat 242 pricing and the 2021 funding date, or explicitly
  claim pre-2021 construction (routes to seat 307);
  (ii) dedupe vs dead lanes table (seat 300 §1) — grey semantics,
  encoding zoo, algebra, fragment census at censused lengths;
  (iii) LR arithmetic vs seat 300 §0 thresholds (flip N needs
  LR ≥ 20 K-over-N or ≥ 30 P-over-N): a parameter-bearing token
  statement is a named trigger proposing one bounded follow-up
  batch; it does not by itself flip weights, and theme/rival-killing
  outcomes move at most the batch's single capped Δ via seat 303.

Routing to seat 310: this lane contributes one of — not-landed
(today's state), theme-only (all statements duplicate/immuniser),
rival-killing (T3/T6 or count-only T1), or operational (≥1 of
T1/T2/T4/T5/T7 with parameters, follow-up batch sized to the named
mechanism, Batch 35 seats 341–342 entry gates fed with the quoted
parameter instead of a fresh formalisation hunt).

## Verdict

Breakdown not landed; token/WIF/mask lane is watch/dedupe with the
contradiction tests above pre-registered against the 7-row baseline.
C1/C2/C4 remain unresolved and unresolvable by theme material;
literal-in-WIF stays proof-dead, mask stays schematic (242), token
stays literal-in-preimage-only as a strained shape (293). Nothing in
today's search index changes any of that. Candidates checked: **0**.
Hits: **0**. NOT SOLVED.

## Next

1. On landing: seat 301 captures, this lane classifies each
   token/WIF/mask statement into exactly one of T1–T7/theme against
   the §1 baseline, quotes the parameter or records its absence,
   and hands seat 310 the lane state in §4's vocabulary.
2. If not landed by batch close: seat 310 closes the batch
   `INTAKE-NOT-LANDED`; §§2–4 carry forward unchanged as the
   standing test design (Batch 35 may still formalise C1/C2/C4
   without author input, under its own entry gates).
3. No author contact; any clarification question (best single ask
   for this lane: "where exactly does `9vw04` appear — WIF,
   passphrase, or neither — and is the 36-char mask positional?")
   routes to Batch 39's approval-gated pack.
