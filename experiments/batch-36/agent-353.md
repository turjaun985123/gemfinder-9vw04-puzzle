# Agent 353 — Flawed-vs-metering formal model (Batch 36)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.** No local runs,
no author contact, no shared edits, no commit from this seat. Counts
and stated judgement only. Sources: seat 256 (hint profile), seat 259
(K 6.4 / P 5.5 / N 88.1), seat 267 (flawed favoured ≈3:1 over
metering, judgement), seats 263/264 (close claims), `HINTS.md`
(breakdown promise, 2026-12-12), ROSTER4 batch 36. Every probability
and LR below is **judgement**, anchored as stated; none is a
measurement. This seat formalises 267's judgement into a stated
model; it adds no new evidence and must not be multiplied into
256/259/267.

## Verdict up front

The flawed-vs-metering contrast is a **repartition, not a rival
ranking**: metering-solvable (M) is a sub-model of the
fixed-construction mass (K ∪ P = 11.9% in 259), flawed (F) is a
sub-model of the null (N = 88.1%). Seat 267's LR(M/F) ≈ 0.31
(log₁₀ −0.50, judgement) says that *within* the M-or-F contrast the
observed hint record looks roughly 3:1 flawed-shaped; it does not
move K/P/N by itself, because the prior split of K∪P into
metering-vs-open and of N into flawed-vs-improvising is unidentified
(§4). Formalised, the entire 3:1 rests on two load-bearing
assumptions — metering is usually **bounded**, and contradictions
are usually not deliberate misdirection — and collapses toward
≈2:1 or weaker if either is relaxed (§4). The breakdown post's
*promise* is LR ≈ 1; only its *content* can discriminate, and only
some content can (§5).

## 1. The two sub-models, stated

Latent variables: **E** = a recoverable fixed extraction exists as
intended; **B** = author believes E and holds a stable intended map;
**S** = hint strategy (bounded rationing of a finite inventory vs
unbounded theme emission). The models differ in E and S, not merely
in hint flavour.

| | M — metering-solvable | F — flawed (two sub-variants) |
|---|---|---|
| E | 1: fixed path exists, author knows its parameters | 0 as intended: no recoverable fixed extraction |
| B | Knows E; could verify a solver's progress step-by-step | F-sincere: believes E, holds a stable but broken map (format flaw, wrong semantics). F-improv/no-fixed: no stable map; themes invented or post-hoc, general belief in solvability only |
| S | Withholds parameters deliberately; hints are true pointers (bounded misdirection allowed) | Emits pointers to the believed map (F-sincere) or engagement themes (F-improv); nothing finite to ration |
| Where it sits | M ⊂ K ∪ P (either construction direction can be metered; 256 priced metering-P, but nothing in the hint record ties metering to P over K) | F ⊂ N (259's composite null: flawed-fixed + improvising/no-fixed, unseparated) |
| Aware variant | — | F-aware: knows E = 0, persists anyway. Persistence/"100% possible" argues against this variant specifically (267 §2 lesson 3), not against F-sincere; F below is mostly F-sincere |

Two strawmen explicitly excluded: M need not be *open* (256 showed
open-solvable authors essentially never produce this profile; the
only survivable M is metering), and M need not be *bounded* — an
unbounded-metering variant (M-unbounded: knows E, rations themes
indefinitely with no announced inventory) is coherent and is priced
as a sensitivity in §4, because 267's comparator set (four
hand-picked legible cases) defines bounded metering but cannot
estimate its frequency.

## 2. Predictions for the hint record

Observed record: 26 posts / 31 hint records over ~2 years, 0
parameters ever, ≥2 standing contradictions (256 §1), close claims
2025-01-13 / 2026-11-21 / 2026-12-09 (263/264), breakdown promised
2026-12-12 (`HINTS.md`). Predictions are judgement; feature numbers
cross-reference 267 §3, whose probabilities this seat adopts rather
than re-scores.

### 2.1 Contradictions (267 feature 4; also feature 3, zero parameters)

- **M predicts:** internal consistency on literal claims, or
  misdirection that is *bounded* — the author knows which claims are
  literal, can stay silent instead of asserting mutually exclusive
  solve modes, and format claims (mask length, alphabet) match the
  real target format, since he holds it.
- **F-sincere predicts:** exactly the observed shape — format flaws
  asserted sincerely (36-char mask vs 51/52-char WIF; `0` "as is in
  the WIF" vs Base58; no lowercase in grid vs `9vw04`), mutually
  exclusive modes both asserted (Brian/no-software alongside
  BSGS/rainbow/grind), and retro-licensing hedges when pressed ("not
  taking things at face value", "even if technically not 'correct'",
  spelling "incorrect on purpose") rather than correction.
- **F-improv predicts:** contradictions too, but drifting — themes
  replaced rather than defended. The volunteered grey-map correction
  ("not shift instructions — a map… which characters to take, and in
  what order") is F-sincere-shaped (defending a believed map), which
  is why 267 feature 5 pulls slightly toward fixed intent under both
  M and F-sincere and barely separates them.
- **Pricing (judgement, 267):** p(hedged contradictions | M) = 0.30,
  p(· | F) = 0.60, log₁₀LR = −0.30. Zero parameters for named
  mechanisms (feature 3) is deliberately weak (−0.13): withholding
  parameters is what metering *is*, so it separates open-solvable
  from everything else, not M from F.

### 2.2 Cadence (267 feature 2)

- **M-bounded predicts:** a finite clue inventory or schedule
  announced in advance, instalments that measurably reduce entropy,
  a labelled endpoint/final clue, acceleration near the end — the
  Hunting Time / Genesis comparator shape (267 §2).
- **M-unbounded predicts:** bursts, long silences, theme repetition
  — indistinguishable from F on cadence alone. This variant is the
  model's soft underbelly (§4).
- **F predicts:** unbounded emission with no inventory to announce:
  bursts around engagement, long silence (observed 13 months), theme
  repetition at zero marginal cost, no endpoint because none exists.
- **Observed:** no schedule, inventory, or endpoint in ~2 years.
  **Pricing (judgement, 267):** p(· | M) = 0.25, p(· | F) = 0.65,
  log₁₀LR = −0.42 — the single largest term, and the one most
  dependent on the bounded-metering assumption. Seat 354 owns
  cadence statistics; this seat prices only the model contrast.

### 2.3 Close claims (267 feature 7)

- **M predicts:** closeness anchored to a verifiable step — the
  author can check progress against the known path, so claims can
  name the step reached (without naming the person), are sparing,
  and correlate with actual solver progress.
- **F predicts:** unnamed closeness as engagement/reassurance
  language, cheaper to produce, unanchored because there is no path
  to anchor to; under F-sincere the author may genuinely believe a
  questioner is near his believed map.
- **Observed:** three claims, none naming person, method, or step;
  the two datable ones sit in threads where the questioner raised a
  flaw-shaped question (Base58 alphabet vs `9vw04`; what the rainbow
  table should look up) without the author confirming that method as
  the close one (264). **Pricing (judgement, 267):** p(· | M) = 0.40,
  p(· | F) = 0.55, log₁₀LR = −0.14 — weak. Note the two distinct
  LRs: close claims are LR = 1 for *extraction proximity*
  (unreconstructible, 263/264) while carrying this small
  author-behaviour LR for M-vs-F. Conflating them double-counts.
  Seat 357 owns response-pattern pricing.

### 2.4 Breakdown promise (new observable, post-267)

Observed: 2026-12-12, "Sometime next week I'll do a fast breakdown
on the puzzle so far. Happy hunting" (`HINTS.md`).

- **M predicts:** a breakdown is a natural metering instrument —
  stage map, what is settled vs remaining, possibly a finite
  remaining-clue inventory; the promise is cheap and the content is
  where the value sits.
- **F-sincere predicts:** the same promise, sincerely — a recap of
  the believed map is exactly what a flawed author who believes his
  map would offer.
- **F-improv predicts:** the same promise as engagement maintenance.
- **Pricing (judgement):** the promise itself is **LR ≈ 1**
  (plausible range 0.9–1.1); all three sub-models produce it freely.
  Vague timing ("sometime next week", "fast") is likewise produced
  by all three. Non-delivery or repeated deferral would be weak
  F evidence only (bounded M keeps announced schedules; but this
  announcement is deliberately unbound, capping the weight) and must
  be scored once, not per week of silence. Batch 31 pre-registered
  intake; §5 states what content discriminates.

## 3. LR pricing with dependence

267's seven features are **not independent evidence**; they share
latent causes, and multiplying them raw (−0.84) overstates the
contrast. Dependence structure (judgement):

- **Competence cluster** (features 1 first-puzzle, 3 zero parameters,
  4 contradictions): one latent — author inexperience/error —
  generates all three. Observing contradictions already tells you
  most of what zero-parameters would.
- **Structure term** (feature 2 cadence): driven by S (bounded vs
  unbounded), partly independent of competence, but correlated with
  it (inexperienced authors don't announce inventories either).
- **Engagement cluster** (features 6 persistence, 7 close claims,
  and the breakdown promise): one latent — audience maintenance —
  generates all three under both models.
- **Fixed-intent term** (feature 5 mechanism corrections): the only
  pro-M/F-sincere-vs-improv term; near-orthogonal to the rest.

267's headline applies a flat 0.6 correlation discount to the raw
sum: log₁₀LR = −0.50, LR ≈ 0.31. Sensitivity to that discount
(hand arithmetic from 267's frozen raw −0.84):

| Discount | log₁₀LR(M/F) | LR | Flawed favoured |
|---:|---:|---:|---:|
| 0.50 | −0.42 | 0.38 | 2.6 : 1 |
| 0.60 (headline) | −0.50 | 0.31 | 3.2 : 1 |
| 0.75 | −0.63 | 0.23 | 4.3 : 1 |
| 1.00 (independence, rejected) | −0.84 | 0.15 | 6.8 : 1 |

The flat discount is a judgement device, not a derived dependence
model; a cluster-capped pricing (strongest term per cluster at full
weight, siblings discounted harder) would land in the same
−0.4…−0.6 band, so the headline is not an artefact of the flat
form — but nobody should quote 0.31 beyond "roughly 3:1, judgement".
267's propagated judgement error (median −0.50, p10 −0.88, p90
−0.13, P(LR favours M) ≈ 4%) already reflects this; sign robust,
magnitude soft.

## 4. What the LR does and does not imply; load-bearing assumptions

**Embedding.** LR(M/F) updates only the M:F odds. Absolute masses
need the unidentified splits: M ≤ K∪P = 11.9%, F ≤ N = 88.1%
(259). 267's illustrative embedding (half of P metering, half of N
flawed-fixed → metering ≈2% absolute) used invented halves for
scale and additionally confined M to P; under M ⊂ K∪P the same
halves give a larger M prior and a correspondingly larger posterior.
Either way the halves are invented: **the LR is the finding, any
absolute metering percentage is not.** Seat 359/360 own the combined
synthesis; this seat supplies the model and its sensitivities only.

**Sensitivity 1 — unbounded metering.** If a share q of metering
authors meter unboundedly, p(no schedule | M) rises from 0.25
toward F's 0.65. At q = 0.5 (judgement illustration):
p = 0.45, feature-2 log₁₀LR = log₁₀(0.45/0.65) ≈ −0.16 instead of
−0.42; raw total −0.58, discounted −0.35, LR ≈ 0.45 — flawed
favoured ≈2.2:1. At q = 1 cadence carries no weight at all and the
contrast rests on contradictions alone (≈1.7:1). The comparator
set cannot estimate q (legibility bias: bounded metering is what
gets catalogued).

**Sensitivity 2 — deliberate misdirection.** If contradictions are
read as designed misdirection, p(feature 4 | M) rises from 0.30
toward 0.60 and that term vanishes; combined with q = 0.5 the
contrast approaches LR ≈ 0.6–0.7, i.e. barely informative. Nothing
in the record excludes misdirection; the pricing assumes a metering
author prefers silence to asserting format impossibilities, which
is judgement about author craft, not observation.

**Non-double-count, restated:** 256 priced these same hints for
P-vs-N (−0.64 discounted) and found metering-P profile-indistinguishable
from N (≈1.2% vs ≈1.4% profile-close). 267/this seat repartition
that same record M-vs-F using the external bounded-metering shape.
256's LR, 267's LR, and this model are three readings of one hint
record; at most one may enter any combined update (seat 359).

## 5. Breakdown content that would discriminate

Pre-registered here so the content is scored against stated
predictions, not fitted afterwards. Magnitudes are judgement bands;
routing follows batch-31 intake classes.

| Breakdown content | Discriminates | Direction / band (judgement) |
|---|---|---|
| Worked dummy example of the grey map (start, order, output shape) that is **format-coherent** (respects WIF length/alphabet), or rainbow hash/charset, BSGS interval, skip N, grind bound — any parameter that makes a named mechanism runnable | M (and fixed generally) vs F: F-sincere's parameters, if given, should betray the flaw; a coherent runnable parameter is what only a holder of a working path reliably produces | Strong pro-M, LR ≫ 1 (order 5–30 depending on coherence/checkability); also the 249/259 parameter-bearing flip-class event for K/P vs N — score once, in that ledger first |
| Parameter given but **format-incoherent** (e.g. worked example producing `0`/lowercase in a "WIF", 36-char output presented as the WIF) | F-sincere specifically vs both M and F-improv: only a believer in a broken map exhibits the breakage | Strong pro-F, LR ≪ 0.1 for M/F; near-decisive for the F-sincere sub-variant |
| Finite remaining-clue inventory / schedule / entropy accounting ("n clues left", "after this, x bits remain") | M-bounded vs F: F has no inventory to count | Moderate–strong pro-M, LR ≈ 3–10, discounted if the inventory is then not honoured |
| Explicit literal-vs-flavour designation resolving Brian-vs-compute and the mask/alphabet contradictions coherently | M vs F: requires knowing which claims were literal | Moderate pro-M, LR ≈ 2–5; incoherent or hedge-only resolution scores as theme, LR ≈ 1 |
| Close claim anchored to a named step/method ("someone reached step n") | M vs F (weakly): anchoring is cheap for M, costly/fabricated under F | Weak–moderate pro-M, LR ≈ 1.5–3 |
| Theme recap: rainbow/mirror/grind/Brian restated, memes, "100% possible", fresh closeness claims, no parameters, no inventory | Nothing: predicted by all sub-models; already priced in 256/267 | LR ≈ 1. Do not re-score as new F evidence — it is the same record continuing |
| New contradiction, correction contradicting an earlier "100%", easing, prize move, admission of design error, closure without solution | F (aware-flawed comparator shape, 267 §2) vs M | Strong pro-F, LR ≪ 0.1 if admission/closure; a lone new contradiction is weaker, LR ≈ 0.3–0.5, dependence-capped with feature 4 |
| No breakdown / indefinite deferral | Weak F only; the promise was unbound | LR ≈ 0.8–1.0, scored once total, never per week |

The asymmetry to hold: **a parameter alone discriminates
fixed-intent from improvising, not M from F-sincere** — F-sincere
also has parameters, they are just wrong. Only parameter
*coherence* (runnable, format-respecting, checkable on a dummy)
separates M from F-sincere. Conversely, theme repetition in the
breakdown must not be booked as fresh flawed evidence; under the
model it is the null continuation both sides predict.

## 6. Limits

No within-author calibration exists (first-puzzle author, 267 §1);
comparators define bounded metering, never its frequency; q
(unbounded-metering share) and the misdirection rate are
unidentifiable from this record and carry the headline. Feature
probabilities are one seat's judgement adopted from 267, not
re-derived; a blind re-scoring would be a real check. This model
prices author behaviour only — it authorises no candidate lane and
says nothing about any single hint's literal truth.

## Candidates / hits

Oracle candidates checked: **0**. Hits: **0**. Puzzle NOT SOLVED.
No script; hand arithmetic from 267's frozen inputs only. No commit
or push from this seat.

## Next step

Seat 359: fold M-vs-F as a repartition with the §4 sensitivities
(q, misdirection) stated, never multiplied into 256/259. Seat 360:
quote "flawed favoured ≈3:1 over metering (judgement, bounded-
metering assumption load-bearing)" in the Δ table. Breakdown intake
(batch 31): score content against §5's pre-registered bands,
parameter coherence first.
