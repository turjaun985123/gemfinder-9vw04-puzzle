# Seat 384 — Token-fork question draft: did `9vw04` predate the key, or was it constructed for the puzzle? (Batch 39)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Draft only. **No author contact** — nobody was messaged, replied to, or
engaged by this seat, and nothing below authorises contact. The question
is owner-gated (Decision A, seat 298): it may be sent only on the owner's
explicit approval, by the owner or an explicitly delegated sender, with
at most one follow-up, then stop. Counts only; no key material anywhere
below. No shared file edited, no commit from this seat.

Sources: batch-35 README (HINT-NULL-AS-ENUMERATED; theme LR = 1;
seat 342 Base58 contradiction; seat 349 multiplicity/prior audit),
batch-36 README (DIR-N-SUBDIVIDED; weights **K 6.4 / P 5.5 / N 88.1**
carried verbatim; seat-259 discrepancy carried by name), seat 352
(token-predates public-record audit, Δ = 0), seat 358 (direction
sensitivity, LR caps and price list), seat 353 (flawed vs metering
inside N), seat 298 (Decision A, Q3 as previously worded).

Definitions (seat 358 §1): **K** = key-first, recoverable fixed
extraction; **P** = puzzle-first, ditto; **N** = operational null
(flawed, metered, or other — no recoverable fixed extraction as
intended). K:P odds ≈ 1.18 (order flips on LR > 1.18); tying N needs
m_K > 13.8 / m_P > 16.0; pre-registered flip bars LR_KN ≥ 20 /
LR_PN ≥ 30.

## 0. What this question can and cannot buy — read before approving

- The token fork is a **K/P-order instrument only**. Pre-registered
  price (seats 352 §4, 358 §3/§5): a token-predates / from-the-key
  answer, or its mirror, carries **LR ≈ 3–5 on the K:P odds and
  nothing against N**. Booking that LR against N is denominator
  laundering (seat 358 §1). No answer to this question, however
  clean, overturns N (88.1%), reaches the 20/30 flip bars, or
  licenses any enumeration. Its whole value: it settles which of
  K/P leads, cheaply, if answered plainly.
- It is the **weakest of the three Decision-A questions** (seat 298):
  Q1 (dummy worked example) and Q2 (output type/shape) can buy a
  corroborating test, the only route to LR 20/30 (seat 358 §3). If
  only one question is ever sent, seat 298's fallback stands: send
  Q2, not this one. This draft exists so Q3 is ready to ride along
  as the third question, or to be recognised if a breakdown post
  answers it unprompted (breakdown promise itself is LR = 1; only
  content discriminates — seats 353, 358).
- Public record cannot substitute: seat 352 found 0 Class A items
  (pre-2024-12-21 token+author/key link) in an index whose positive
  controls fail (sensitivity ≈ 0.05–0.30), priced Δ = 0. The author
  answer is the booked LR 3–5 instrument; the archive is not.
- **"Predates" ≠ "from the key", and "constructed for the puzzle" ≠
  puzzle-first extraction.** A token coined years earlier for an
  unrelated reason, then wrapped around a fresh key, is chronology
  without K's mechanism; a token invented as a label with no
  extraction behind it is N-flavoured, not P. The wording in §1
  therefore asks two things — order, then relation — and §2 routes
  the combinations separately. A one-part "did it exist before the
  grid?" (seat 298's Q3 shorthand) cannot distinguish these and
  would waste the one follow-up on clarification.

## 1. Wording variants

Design rules applied to all variants: neutral (both directions named,
neither presented as expected or clever); escape hatches explicit
(both/neither/don't remember/prefer not to say) so a non-answer is
classifiable rather than forced; no key material requested; no
hypotheses, weights, or programme vocabulary disclosed; no new
parameters solicited beyond the fork itself; answerable in one line.

### Variant B (recommended) — two-part diagnostic

> One question about the name itself, if you're willing: which came
> first, `9vw04` or the key/wallet behind the prize — and was
> `9vw04` taken or derived from that key, chosen first with the key
> then made or searched to fit it, or is it just a label with no
> direct relation to the key? "Both at once", "don't remember", and
> "prefer not to say" are all fine answers. No key material, please —
> just the order of events.

Why this one: part 1 gets chronology, part 2 gets relation; together
they map 1:1 onto the routing rows in §2 (rows 1–4) without a
follow-up. "Taken **or derived**" deliberately leaves room for a
transformed locus, because verbatim locus is impossible: Base58 has
no `0`, so `9vw04` cannot appear as-is in a WIF (PUZZLE.md
contradiction 1; seat 342: face-value reading proven dead). Asking
"is it in the key?" flatly would invite either a contradiction or a
deflection; "taken or derived" lets a K answer be given truthfully.

### Variant A — minimal single question (seat 298 Q3, repaired)

> Did `9vw04` exist before you made the puzzle — for example taken
> or derived from the key — or did you create it for the puzzle and
> then make or search for a key to fit it? Either way is fine; I'm
> just curious which came first.

Use only if message length is the binding constraint. Known defect:
"existed before" bundles rows 1 and 2 of §2 (from-key vs coined
earlier unrelated), which price differently (LR 3–5 vs ≈1–1.5); an
answer of "it existed before" then needs the single follow-up to
separate them, spending it.

### Variant C — ultra-short (public reply, character-limited)

> Quick one: did `9vw04` come from the key, or did you invent it for
> the puzzle and fit the key to it? (Or neither — just a name?)

Acceptable, but the parenthetical "just a name" is doing real work
(row 4); do not drop it for length. Tone risk: "quick one" can read
as minimising; keep only if the surrounding message is already warm.

### Placement if bundled with Q1/Q2 (Decision A as framed, seat 298)

Send Q3 **last**, after the dummy-example and output-shape
questions. Rationale: Q1/Q2 are the test-buying instruments; leading
with the token invites a short chronology answer and a closed
conversation, spending the engagement on the cheapest information.
If the author answers only one question, it should be Q2.

### Do-not-use wordings (each destroys the instrument)

- *"Is `9vw04` in the private key / WIF?"* — asks toward key
  material, and is literally impossible verbatim (`0` ∉ Base58);
  any "yes" lands as a contradiction (row 9), any "no" is
  uninformative. Seat 342 already killed the face-value reading;
  do not re-ask it.
- *"You took `9vw04` from your old 2021 wallet, right?"* — leading,
  and restates already-booked evidence (old-wallet LR ≈ 10.5, seat
  258, spent; restating it is LR = 1, seat 358 §3). A "yes" to a
  leading question cannot carry LR 3–5.
- *"Prove `9vw04` predates the puzzle"* / any request for dated
  artefacts — converts a one-line question into a burden; refusal
  then prices as deflection (row 7) when it is really about the
  demand. If the author volunteers a dated artefact unprompted,
  row 10 applies; never solicit one here.
- Anything naming K/P/N, odds, "key-first", or what answer would
  help which theory — discloses the scoring rule and invites
  metering-shaped answers (inside N, metering is the live rival;
  seat 353). The author must not be able to aim at the rubric.
- Bundling a reserve question (mirror, rainbow, grid process) into
  the same message — seat 298: one reserve per reply, only if he
  engages. Three questions is already the cap.

## 2. Answer → K/P/N routing (pre-registered, caps from batches 35/36)

Weights entering: **K 6.4 / P 5.5 / N 88.1** (Base B 5.6/3.4/91.0
carried by name; no row below depends on the choice — order flips
either way at LR 3–5, N stays top either way). Classify the verbatim
answer into exactly one row **before** any weight moves; repetition
of the same claim across posts is one evidence event (seat 349);
theme/closeness/GIF content is LR = 1 throughout (batch 35; seat
343). One testimony = one LR: rows never multiply with each other
or with Q1/Q2 statement LRs (seat 358 §6; aggregate statement cap
5 for testimony, 10 for a complete spec — and then only the
strongest single statement counts).

**Booking-convention flag (coordinator must rule before any update
is booked).** Seat 352 §4 renormalises a K-favouring answer as
m_K = 3–5 against both rivals (K → 17.0–25.5%, N → 78.1–70.1%);
seat 358 §1/§3 insists the LR's denominator is K:P only and booking
it against N is laundering. Both cannot be booked. This seat
recommends the conservative **mass-transfer** booking as primary —
LR moves the K:P odds, K+P mass and N share fixed — because it is
the only booking consistent with the stated denominator, and shows
seat 352's m_K arithmetic as an unbooked upper bound. Either way
the qualitative verdict is identical: order settles, N stays top,
flip bars untouched. The discrepancy is the same species as the
carried seat-259 one: resolve it as its own bookkeeping line, never
inside an answer delta (batch-36 README).

| # | Answer landing (verbatim class) | Route | LR cap (source) | Posterior, mass-transfer booking | Notes |
|---|---|---|---|---|---|
| 1 | Token taken/derived from a pre-existing key/wallet; key came first | K over P | LR_KP **3–5** (352 §4, 358 §3) | K **9.3–10.2** / P 2.7–1.8 / N 88.1 (m_K upper bound, unbooked: K 17.0–25.5) | Order settles for K. Does **not** validate any extraction; no enumeration follows from chronology alone (seat 303 via 358). |
| 2 | Token predates puzzle but coined earlier for something else / reused; not from the key | ~neutral, slight K | LR_KP **≈1–1.5** (352 Class B pricing) | K 6.4–7.6 / P 5.5–4.3 / N 88.1 | Chronology without mechanism. Must not be booked at row 1's 3–5; this is the row Variant A cannot separate. |
| 3 | Token constructed for the puzzle; key then made/searched/derived to fit it | P over K | LR_PK **3–5** (mirror of 352/358) | K 3.3–2.3 / P **8.6–9.7** / N 88.1 (m_P upper bound, unbooked: P 14.9–22.5) | Order flips to P (needs only >1.18). Still no extraction validated; N untouched. |
| 4 | Token is just a label/name; no direct relation to key or extraction | N-ward, exits the fork | Testimony cap **5** vs each of K,P (358 §3, flawed/lost-admission row) — **not** 3–5 × 5 | At cap: K ≈1.4 / P ≈1.2 / N ≈97.4 | This is no longer a token-fork answer; it is a bare no-mechanism admission. Book once, at the testimony cap, and retire the fork. Partial versions ("mostly just a name") price below cap, judgement. |
| 5 | Both at once / iterative (key and token shaped each other, repeated regeneration) | ~neutral | LR ≈ **1–1.5** either way, judgement, capped by vague-chronology row (358: ≤1.5) | Within ~1 point of 6.4/5.5/88.1 | Genuinely predicted by sloppy construction under all three hypotheses. Do not force into row 1 or 3; record verbatim and move on. |
| 6 | Vague chronology, no order ("made it long ago", "it's been years") | neutral | LR ≤ **1.5** (358 C1 row) | Order may wobble; nothing settles | Compatibility grade only. Restating the 2021 wallet is LR = 1 exactly (already booked, seat 258). |
| 7 | Deflection / refusal to answer (engaged but declines) | N-ward, once | Fixed Δlog₁₀ (−0.10, −0.10, **+0.15**) (249 via 298/358) | ≈ **3.8 / 3.3 / 92.9** | Applies **once for the whole Decision-A ask**, not per question: if Q1–Q3 were bundled, one deflection = one Δ, never three. Then park the ask; no chasing. |
| 8 | Silence / no reply inside any window | no update | LR = **1** (298; 358 §5) | 6.4 / 5.5 / 88.1 | Silence is the author's default state (bimodal cadence, seat 354). Never convert non-arrival into row 7. |
| 9 | Contradiction of known facts (e.g. "`9vw04` is verbatim in the WIF") | reliability tax, no direction | LR = **1** for K/P/N; testimony caps re-priced **down** (358 C7 row; seat 342) | 6.4 / 5.5 / 88.1, caps lowered | Verbatim-in-WIF is impossible (`0` ∉ Base58). Do not enumerate the impossible literal. The one follow-up may ask what transform was meant; a specified transform exits to Q2/spec routing (statement cap 10, test unbounded — seat 358 §3), it does not revive row 1 at 3–5 on top. |
| 10 | Answer + volunteered checkable artefact (dated pre-post token+author/key item = seat 352 Class A; or detail matching an unused observable) | K (Class A) / favoured direction | Class A: LR_KP **3–5**, same as row 1 — artefact and answer are **one** evidence event, never 3–5 × 3–5 (349). Unused-observable corroboration: LR **5–15** favoured vs N (358 C3 row) | Class A as row 1. C3 at extreme: K plurality only (15 > 13.8 tie, < 20 flip bar); P cannot tie (15 < 16.0) | The only row that touches N at all, and still cannot flip it. ≥20/30 claimable only for an effectively unguessable dated prediction (358). Artefact must be verified as dated and author-linked before booking; a bare-string collision is Class C, LR = 1 (352). |
| 11 | Metering-flavoured answer ("I'll explain when…", staged reveal, closeness without content) | inside N only | Direction LR = **1**; moves flawed:metering inside N, ≤ ~4:1 (353; 358) | 6.4 / 5.5 / 88.1; N-internal split shifts | Entering split: flawed favoured over metering ≈3:1 (seats 267/353). A metering admission does not raise P or K by one point. |
| 12 | Theme / GIF / "you're close" / restated anchor, no chronology content | no update | LR = **1** exactly (batch 35; seats 343, 349, 358) | 6.4 / 5.5 / 88.1 | The modal landing per seat 298's odds (~70% theme/refusal class across the whole ask). Pre-commit to booking nothing, however warm it feels. |
| 13 | Answer volunteers parameters/spec beyond the fork (transform, pool, worked fragment) | exits to Q1/Q2 routing | Statement cap **10** vs N; corroborating test unbounded (358 §3/§5) | At cap: favoured ≈36.8–40.6, N still top | Pre-register the exact instantiation before any test; the test's measured LR **replaces**, not multiplies, the statement LR (358 §6). Token-fork LR is not added on top — one testimony. |

Rows 1 and 3 are the only landings that settle the fork, and both
settle **order only**. Every row leaves N plurality-top except
row 4, which strengthens N. No row reaches LR_KN ≥ 20 or LR_PN ≥ 30;
any claim otherwise has multiplied capped judgement LRs sharing one
testimony, which seats 349/358 exist to prevent. Primary-mechanism
priors across all such routings must still sum ≤ K+P ≈ 11.9%
(seat 349) — this question creates no new mechanism mass.

## 3. Handling protocol (if and only if the owner approves sending)

1. **Pre-register before sending:** this file's §2 table, the exact
   variant sent, and the booking convention (mass-transfer vs m_K)
   ruled by the coordinator in advance. A cap revised after the
   answer lands drops the claim to inconclusive (seat 358 §7).
2. **One message, at most one follow-up** (seat 298). The follow-up
   may only clarify which §2 row a received answer belongs to
   (e.g. separating row 1 from row 2 after a Variant-A answer); it
   may not add reserve questions unless the author is plainly
   engaging, and then one reserve maximum.
3. **Record verbatim, classify blind to preference:** archive the
   exact reply text (and date) in the repo record; two readers
   classify into §2 rows independently; disagreement defaults to
   the weaker-LR row. No paraphrase-then-price.
4. **Sequence against the breakdown:** if a breakdown post is
   credibly imminent, the owner may sequence the ask after it
   (seat 298 §3) — a breakdown answering the fork unprompted routes
   through the identical §2 table at identical caps, and the
   question then must not be re-asked to double-count it. Breakdown
   non-arrival is LR = 1 (row 8 logic), not a trigger to chase.
5. **Stop conditions:** refusal (row 7) or silence (row 8) parks
   Decision A entirely. A row 1/3 answer closes the token fork;
   it does not authorise a new batch, a search, or a follow-up
   campaign — the next decision returns to Q1/Q2-class instruments
   (test-buying) or Decision B, both still owner-gated.
6. **Never** ask for, accept, or record key material; if any is
   volunteered unsolicited, stop-and-report per standing law,
   counts/token only, nothing printed or committed.

## 4. Honest value assessment

Expected information is small and bounded: seat 298's judgement odds
for the whole ask (~70% theme/refusal, ~20% usable partial, ~10% a
parameter) apply a fortiori to Q3 alone, and even the best plain
landing (row 1 or 3) moves only the K:P order inside an 11.9%
combined mass under an 88.1% null. The question earns its place
solely as a cheap third rider on a message whose first two
questions can buy a test — or as a pre-registered reading rule for
a breakdown that answers it for free. Sent alone, it spends the
author's attention, and possibly the one deflection Δ, on the
least valuable observable on the menu (seat 358 §5). Recommendation:
**approve only as Q3-of-3, Variant B, placed last; do not send
standalone.** Until the owner rules: no contact, weights stand at
K 6.4 / P 5.5 / N 88.1, Δ from this seat = 0.

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**. NOT SOLVED.
- No author contact, no local run, no oracle, no commit.

## Next step

Coordinator: carry the §2 routing table and the booking-convention
flag (mass-transfer recommended; seat 352's m_K arithmetic unbooked
pending ruling) into the batch-39 synthesis; if Decision A is ever
approved, Variant B rides last behind Q1/Q2. No seat should re-draft
this question or re-spend the public-record search (seat 352)
without a new trigger: breakdown content naming token origin, an
author answer, or a profile leg returning pre-post material.
