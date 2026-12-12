# Agent 356 — First-puzzle prior calibration

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Public record only
(repo ledger and prior seats' public searches; no new search, no
author contact, no local run, no commit from this seat). Every
probability and multiplier below is **judgement, labelled as such** —
none is a measured cohort rate.

## Verdict up front

- **The experienced-setter base rate for flawed construction is
  unsourced.** No cohort in the public record consulted (seats
  085/267 searches, `PUZZLE.md`, `HINTS.md`) gives a denominator of
  first-time vs experienced Bitcoin-puzzle setters with adjudicated
  flawed/solvable outcomes. Seat 267's four comparators were
  hand-picked to define bounded metering vs flawed; they are not a
  sample and no rate (e.g. "1 of 4") may be read off them. This seat
  therefore prices an **odds multiplier**, never an absolute flawed
  percentage for either group.
- **P(author was a first-time public puzzle setter at the
  2024-12-21 post | public record) ≈ 0.75, judgement range
  0.60–0.85** (§2).
- **Ex-ante prior adjustment** (setter type known, puzzle artefacts
  and hints not yet seen): flawed-construction odds for a certain
  first-timer vs a certain experienced setter **R ≈ 2.0×, judgement
  range 1.3–3.5×** (log₁₀ +0.30, range +0.11 to +0.54). Diluted by
  the 0.75 first-timer probability, the effective multiplier vs a
  certain-experienced prior is **≈1.6× (range ≈1.2–2.8×)** (§3).
- **Incremental adjustment to today's weights is much smaller:
  residual flawed-vs-solvable odds ×1.10 central, range
  ×1.00–1.25 (Δlog₁₀ +0.04, range 0.00 to +0.10), and ×1.00
  additional if seat 267's feature 1 is already counted** in the
  flawed-vs-metering ledger. The full ex-ante 1.6× must **not** be
  applied on top of K 6.4 / P 5.5 / N 88.1: the contradictions and
  hint behaviour through which inexperience would act are already
  priced there (§4). This prior alone flips nothing — it is two
  orders of magnitude below the LR ≥20 (K) / ≥30 (P) flip thresholds
  and does not move K:P order at all.

## 1. Definitions (fixed before pricing)

- **First-time setter (T):** no prior *public* puzzle before
  2024-12-21. **Experienced setter (X):** at least one prior public
  puzzle with solver feedback (ideally solved/adjudicated). Private,
  unpublished, deleted, or non-Bitcoin puzzle experience sits in the
  uncertainty mass between them — the binary is a simplification,
  priced via P(T) < 1 rather than denied.
- **Domain experience ≠ setter experience.** "I've been in Bitcoin
  for many years" (`PUZZLE.md`) speaks to the former only. It is an
  offset inside R (§3), not evidence against T.
- **Flawed construction:** no recoverable fixed extraction as
  intended — seat 267's F (flawed-fixed/improvising), seat 186's
  model B, a subset of seat 249/259's N. A blemish is not enough:
  seat 267's Bitcoin Movie Enigma comparator had a real checksum
  flaw yet was solvable because mechanism parameters were public;
  that counts as solvable here. "Unsolved so far" is also not
  flawed — censoring is exactly why no cohort rate can be read off
  catalogues of still-open puzzles.

## 2. Is the author first-time? Public record only

Evidence for T:

- The agntn authors index lists GemfinderOfX with exactly one
  collection, 9vw04 (seat 267 §1, read 2026-12-12).
- Web searches under both handles — `GemfinderOfX` and the
  Jan-2025 handle `IrrationalLibs` — returned no other puzzle by
  this author (seats 267, 085). Repo `sources/` is likewise
  9vw04-only.
- Bio "I love Bitcoin. I hope you enjoy my puzzle :)" is singular
  and puzzle-specific (`PUZZLE.md`); the rename to `GemfinderOfX`
  postdates the post and reads as rebranding around this one puzzle
  (seat 085). Weak, but T-shaped: an experienced setter usually has
  a track record to invoke, and none is invoked anywhere in the
  26-post ledger.

Evidence against certainty (why P(T) is capped well below 0.9):

- Catalogue absence is not proof of absence: a prior puzzle under
  another identity, uncatalogued, private, or deleted would leave
  exactly this record (seat 267 §1 states this limit; seat 085's
  author-ID search also returned nothing, which cuts both ways).
- Non-Bitcoin puzzle-setting, private playtesting, or professional
  cryptographic experience would not appear in a Bitcoin-puzzle
  catalogue at all.
- Batch 33 closed SURFACE-INCONCLUSIVE with unrun legs (X replies
  unindexed, gated alliance chat), so "no other puzzle found" is
  bounded by stated surfaces, not exhaustive.

Deliberately **not** used to identify T: hint cadence, closeness
claims, contradictions, unbounded metering. Those are downstream
manifestations that seats 249 (E3/E6), 267 (features 2–7), 354 and
357 price separately; using them to prove first-timer status and
then applying a first-timer prior would be circular.

**Judgement: P(T) ≈ 0.75 (0.60–0.85).** Above 0.5 because two
handles, one catalogue, and two years of solver attention produced
no second puzzle; below 0.9 because identity/catalogue gaps are
real and unclosed.

## 3. Ex-ante multiplier R: flawed odds, first-timer vs experienced

No base rate exists to anchor this (§0/§5), so R is elicited by
mechanism, as a log₁₀ scaffold. Each line is judgement; lines are
correlated (one latent trait — no feedback loop — drives several),
so the range, not the sum, is the deliverable.

| Mechanism | Δlog₁₀ odds (judgement) | Direction logic |
|---|---:|---|
| No playtest / solver-feedback loop ever completed | +0.12 | The single largest term: a setter who has watched solvers fail learns to verify the endpoint and pre-empt misreadings |
| Format/endpoint unfamiliarity (WIF/Base58 alphabets, lengths, checksum) | +0.10 | First-timers design the clever middle and assume the encoding edge; experienced setters have been bitten by exactly this |
| Hint/entropy calibration never practised | +0.08 | No learned sense of how much a hint must specify; theme-naming feels like hinting |
| Scope overreach on first attempt | +0.05 | First puzzles are often the ambitious one; metering a finite inventory is a learned restraint |
| Offsets: Bitcoin domain experience, template/copying of known puzzle shapes, possible private playtest, simplicity of a first design | −0.05 | First-time ≠ incompetent; a careful first-timer copying a proven shape can be safer than an experienced setter attempting something novel |
| **Total** | **+0.30 → R ≈ 2.0×** | **Range 1.3–3.5×** (log₁₀ +0.11 to +0.54), judgement |

Counterweights keeping R near 2 rather than 5–10: experienced
setters also flaw (overcomplexity, deliberate hardness, tolerated
blemishes — Movie Enigma), and the experienced pool visible in
catalogues is survivorship-filtered toward solved puzzles, which
flatters X in any informal comparison. Conversely R = 1 (no effect)
would require believing completed feedback loops teach nothing about
endpoint verification, which seat 267's bounded-vs-unbounded
metering contrast contradicts qualitatively.

**Dilution by P(T).** With q = P(flawed | X) *unknown and
unsourced*, P(flawed | record) = (1−p_T)·q + p_T·Rq/(1−q+Rq).
Sensitivity over purely hypothetical q values — **illustrations of
the arithmetic, not base-rate claims**:

| Hypothetical q (not sourced) | P(flawed\|T), R=2 | Mixture, p_T=0.75 | Effective odds vs certain-X |
|---:|---:|---:|---:|
| 0.20 | 0.33 | 0.28 | ×1.58 |
| 0.50 | 0.67 | 0.63 | ×1.67 |
| 0.80 | 0.89 | 0.87 | ×1.63 |

So the diluted ex-ante adjustment is **≈×1.6 on flawed odds**
(range ×1.2 at p_T=0.60/R=1.3 to ×2.8 at p_T=0.85/R=3.5, at
q=0.50). Note what this is not: not "+60 percentage points", not a
flawed probability, and not evidence about this puzzle's artefacts —
it is the prior one should have held on 2024-12-21 knowing only the
setter's apparent track record.

## 4. Incremental price today: screening and double-count guards

Applying ×1.6 to current weights would double-count. Causal chain:
first-timer status → construction/hint choices → observed endpoint
contradictions (`0` "as is" in a WIF, 36-char mask vs 51/52-char
WIF, lowercase token from an uppercase grid; `PUZZLE.md`) and
unbounded, parameter-free hinting (`HINTS.md`) → already priced by
seat 249 E3/E6, carried through seat 259 to K 6.4 / P 5.5 / N 88.1,
and re-partitioned by seat 267 features 2–7. Conditioning on those
descendants screens off most of what setter type would have told us.

What remains genuinely incremental is only the catalogue-absence
fact itself — which seat 267 already spent as feature 1:
p(no other puzzle | metering)=0.70 vs p(· | flawed)=0.85, i.e.
flawed odds ×1.21 raw, ×1.12 after 267's 0.6 correlation discount.
This seat's recalibration agrees with that magnitude and explains
why it is far below the ex-ante ×1.6: 267's feature 1 was already a
posterior-screened price, whether or not it was labelled that way.

**Residual for seat 360's Δ table (count once):**

| Ledger | Δ (judgement) |
|---|---|
| Flawed-vs-solvable odds, vs K/P/N base (267 not folded there) | **×1.10 central, ×1.00–1.25 range; Δlog₁₀ +0.04 (0.00 to +0.10)** |
| Flawed-vs-metering odds, if 267 feature 1 already counted (e.g. via seat 353's formalisation) | **×1.00 additional** — this seat recalibrates 267, it does not stack on it |
| K:P order | unchanged (setter type does not discriminate key-first from puzzle-first) |
| N as a whole | smaller than the flawed Δ: flawed is only part of N (186 judgement B≈50/C≈30, i.e. B-share ≈0.63 of N). At that share, ×1.10 on flawed ⇒ N ×1.06, Δlog₁₀ N ≈ +0.03, illustratively K 6.4/P 5.5/N 88.1 → ≈6.1/5.2/88.7. B-share is itself judgement; keep the Δ on the flawed sub-ledger if synthesis prefers |

Dependence for synthesis: this seat shares its identifying evidence
(catalogue absence) with 267 feature 1, and its causal pathway with
354 (cadence) and 357 (close-call pattern). Multiplying full prices
from 353/354/356/357 would count one author trait several times;
the capped, count-once residual above is the whole contribution.

## 5. Why no cohort statistic is quoted

A sourced base rate would need: a defined cohort of public
Bitcoin-puzzle setters; experience measured *before* each puzzle;
flawed-vs-solvable adjudicated independently of solved/unsolved
status (else censoring masquerades as flaw); and matching on prize,
complexity, and era. None of that exists in the record consulted.
Catalogues over-represent legible/solved puzzles; flawed puzzles
whose authors quietly close them (seat 267's Hidden in Plain Sight
comparator) are systematically under-recorded, and first-timers who
flaw are the most likely to disappear — so any catalogue-derived
rate would be biased in an unknown direction, not merely noisy.
Inventing one ("first-timers flaw X% of the time") would dress
judgement as measurement. The multiplier-plus-sensitivity form in
§3 is the honest substitute: it states exactly which judgement a
critic must attack (P(T), R, or the screening discount) to move the
conclusion.

## 6. What would change this price

- **Discovery of a prior public puzzle** by this author (either
  handle or a linked identity): P(T) collapses; if that puzzle was
  solved with bounded metering, R's application reverses sign
  (experienced-setter prior, flawed odds down); if it was flawed/
  closed, flawed odds rise by more than this seat's residual —
  within-author track record beats type-level priors.
- **Author statement on construction history** (e.g. in the promised
  breakdown post): "my first puzzle" confirms T but, post-screening,
  moves weights only by the §4 residual; "I tested it on solvers /
  verified the WIF end-to-end" would cut flawed odds directly and
  is worth far more than setter-type information.
- **Parameter-bearing hint** (worked example, pool/order/output
  shape): overwhelms this prior entirely; judged under the standing
  LR ≥20/≥30 flip rules, not here.
- **More theme hints / closeness claims / silence:** no change.
  Already priced downstream; re-scoring them as first-timer evidence
  is the circularity §2 excludes.

## Candidates / hits

Checked: **0**. Hits: **0**. NOT SOLVED. No candidate constructed,
no script written or run, no author contacted, no shared file edited.

## Next step

Seat 360: enter Δlog₁₀(flawed vs solvable) = **+0.04 judgement
(range 0.00 to +0.10), count-once against 267 feature 1 / seat 353**;
Δlog₁₀ N ≈ +0.03 only under the stated B-share assumption; K:P
unchanged; nothing here approaches a flip. Coordinator: the
ex-ante ×1.6 figure is for prior calibration in synthesis prose —
it must never be multiplied into post-artefact weights.
