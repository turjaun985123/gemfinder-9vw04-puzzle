# Agent 267 — Author pattern: other puzzles, solved ones, metering calibration

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.** Public sources
only; no author contact; no commit from this seat. Script:
`tools/ci/check_267_pub.py` (8,000 judgement-error draws ≤ 20,000 cap,
asserted in-script; **not run locally**, workspace law — numbers below
are hand-derived from the frozen inputs, CI to confirm).

## Verdict up front

**LR(metering-solvable / flawed) ≈ 0.31, i.e. flawed favoured ≈ 3:1**
(headline log₁₀ LR = **−0.50** at correlation discount 0.6; raw −0.84;
discount 0.5–1.0 gives LR 0.38–0.15, flawed favoured 2.6:1 to 6.8:1).
Equal-prior posterior P(metering | metering-or-flawed) ≈ **24%**.
Metering is not excluded — seat 256 already showed a metering author
is hint-indistinguishable from flawed on profile alone — but external
calibration moves it from "indistinguishable" to "the less likely of
the two": in the solved comparators, metering is **bounded** (finite
clue inventory, schedule, labelled final clue, entropy accounting),
while this author meters **unboundedly** (26 posts / ~2 years, no
schedule, no inventory, no endpoint, zero parameters, contradictions
hedged rather than corrected). That shape matches flawed-fixed /
improvising better than a solvable author rationing a known path.
This decomposes seat 249/259's N-vs-fixed contrast; it is the same
hints re-partitioned and must **not** be multiplied into 259 as new
evidence.

## 1. Other GemfinderOfX puzzles: none catalogued, none solved

- The agntn authors index lists GemfinderOfX with exactly one
  collection: "Published the 9vw04 Bitcoin puzzle on X in December
  2024 and added hints through December 2026. | 9vw04 · 1"
  (https://puzzles.agntn.dev/authors, read 2026-12-12).
- Web searches (2026-12-12) for `"GemfinderOfX" puzzle`,
  `GemfinderOfX bitcoin puzzle other puzzles solved`, and
  `"IrrationalLibs" bitcoin puzzle` (the handle in use through the
  Jan-2025 hint window, seat 085) returned no other puzzle by this
  author under either handle — only 9vw04 records
  (https://writteninbitcoin.com/en/puzzles/gem-finder) and unrelated
  puzzles. Seat 085's earlier search reached the same null.
- Repo `sources/` is likewise 9vw04-only (script counts the
  `gemfinderofx-*.md` files in CI; seat 256 counted 27/27).
- **Consequence:** there is no within-author calibration set — no
  solved GemfinderOfX puzzle whose hint style can be read against a
  known solution, and no second puzzle to estimate this author's
  metering share. Absence from catalogues is not proof of no puzzle
  under another identity; it only means the public record offers a
  first-puzzle author. First-puzzle status itself weakly favours
  flawed (feature 1 below): the one flawed comparator author
  explicitly admitted first-time design error (§2). It also means
  every probability in §3 is judgement anchored on other authors,
  not measured on this one.

## 2. Comparator calibration (hand-picked; defines terms, not rates)

Selection-biased by construction — four legible cases, **not** a base
rate. Their job is to say what metering and flawed actually look like
when the outcome is known.

| Case | Outcome | Hint style |
|---|---|---|
| Hunting Time (VeteranHODL) | Solved in 7 weeks | **Bounded metering:** finite 12 photo clues announced in advance ("Clues would follow, one photo at a time"), weekly then accelerated, labelled "FINAL CLUE", mid-hunt entropy accounting ("After revealing seven seed phrase words, the entropy … is 51 bits", edited to 40), each clue parameter-bearing (page/photo → word), full solution published 2 days after claim. https://puzzles.agntn.dev/collections/hunting-time |
| Genesis Block Wallet (CaesarCoder) | Solved | **Explicit metering:** "sold hints in OP_RETURN for eight weeks" — a priced, time-bounded hint schedule, after which the prize was claimed. https://puzzles.agntn.dev/authors ; https://puzzles.agntn.dev/collections/genesis |
| Bitcoin Movie Enigma (klems) | Solved 2026, ~4.4 yr | **Rules up front, flaw tolerated:** extraction parameterised from the start (34 film stills → BIP39 words, remove 10 intruders → 24 words, IMDb rules, own site after compression problems). The solved phrase fails the BIP39 checksum — a real format flaw — yet the puzzle was solvable because the mechanism parameters were public. Long duration + author quiet ≠ flawed. https://writteninbitcoin.com/en/puzzles/bitcoin-movie-enigma ; https://puzzles.agntn.dev/collections/movie-enigma |
| Hidden in Plain Sight (cryptogreetings) | **Flawed, closed unsolved ~3 months** | Parameter-ish hints ("think in pairs", "Try +1", "almost open"), then correction (+1 → −1), author made it easier, moved the prize, admitted as a first-time puzzle maker he should have left out brute-force parts, offered 0.02 BTC to the closest player, closed with no published solution. https://writteninbitcoin.com/en/puzzles/cryptogreetings-whitepaper-1btc |

Calibration lessons, applied in §3:

1. **Solved metering rations a finite inventory on a schedule** and
   each instalment measurably reduces entropy; the author can say
   how much is left. Nobody in the solved set meters by repeating
   theme names for two years with no count of what remains.
2. **Solved-but-flawed is possible** (Movie Enigma checksum), but the
   rescue was public mechanism parameters. 9vw04 has the flaw-shaped
   features (36-char mask vs 51/52-char WIF; `0` "as is in the WIF"
   vs Base58; no lowercase in grid vs `9vw04`) without the public
   parameters.
3. **A flawed author who discovers the flaw tends to correct, ease,
   or close** (Hidden in Plain Sight). GemfinderOfX instead persists
   ~2 years, rebrands around the puzzle (seat 085), endorses a
   directory entry, and asserts "100% possible" — that cuts *against*
   aware-flawed and is the strongest pro-metering feature here; it
   does not cut against sincere flawed-fixed, who believes his map.
   Hence F below is mostly sincere-flawed, and persistence only earns
   a small pro-M LR.

## 3. LR(metering / flawed), feature by feature

M = metering-solvable (knows fixed recoverable path, withholds
parameters deliberately, hints are true pointers). F = flawed-fixed /
improvising (no recoverable fixed extraction as intended). Observed
features from `HINTS.md` / `PUZZLE.md` (26 posts, 31 hint records).
Probabilities frozen in-script before CI; judgement, propagated.

| # | Observed feature | p(·\|M) | p(·\|F) | log₁₀LR | Why |
|---|---|---:|---:|---:|---|
| 1 | No other catalogued/solved author puzzle (first-puzzle author) | 0.70 | 0.85 | −0.08 | Metering a 2-year hunt is a practiced skill; first-timers flaw more (Hidden comparator). Weak: catalogue absence is soft |
| 2 | No finite schedule, clue inventory, or endpoint in ~2 yr / 26 posts (bursts + 13-month silence) | 0.25 | 0.65 | −0.42 | The discriminating feature vs §2: bounded metering announces its bounds; unbounded theme repetition is what improvisation produces for free |
| 3 | Zero parameters for named compute mechanisms (rainbow: no hash/charset; BSGS: no interval; grind: no bound; skip: no N) | 0.55 | 0.75 | −0.13 | Deliberately weak vs seat 256's open-P scoring: a metering author *does* withhold parameters, so this barely separates M from F |
| 4 | Contradictions hedged, not corrected ("not taking things at face value", "even if technically not 'correct'", spelling "incorrect on purpose") vs Brian/no-software alongside BSGS/rainbow/grind | 0.30 | 0.60 | −0.30 | A metering author knows which claims are literal and can stay silent; asserting mutually exclusive solve modes, then retro-licensing inaccuracy, is flawed/improvising behaviour. Capped: deliberate misdirection exists |
| 5 | Mechanism-bearing corrections volunteered (grey numbers "aren't shift instructions — they're a map… which characters to take, and in what order"; mirror; spelling flag) | 0.45 | 0.35 | +0.11 | Most fixed-intent-looking hints; but sincere flawed-fixed also believes and corrects toward his map, so only a small pull |
| 6 | Persistence: "100% possible", rebrand to GemfinderOfX, endorsed privatekeys.pw entry, still hinting Dec 2026 | 0.60 | 0.45 | +0.12 | Against aware-flawed (§2 lesson 3); sunk identity makes sincere-flawed persist too |
| 7 | Closeness claims without method/step ("1 person was really close", "a few people are so so close", "He's close ngl") | 0.40 | 0.55 | −0.14 | A metering author can verify progress and could name the step reached; unnamed closeness is engagement language under both, cheaper under F |
| | **Total raw** | | | **−0.84** | headline ×0.6 correlation discount → **−0.50, LR ≈ 0.31** |

Judgement-error propagation in-script (per-feature sd 0.18 log₁₀ +
shared bias sd 0.10, 8,000 draws) is expected to give median ≈ −0.50,
p10 ≈ −0.88, p90 ≈ −0.13, P(LR favours M) ≈ 4%, P(log₁₀LR ≤ −1) ≈
5% — sign robust, magnitude judgement-grade. Quote "flawed favoured
roughly 3:1", not 0.31 as a measurement.

**Relation to seats 256/259 (no double-count):** seat 256 found
metering-P and N produce the observed profile at similar rates
(≈1.2% vs ≈1.4%) under synthetic archetypes with no empirical
control; this seat supplies the missing external control shape
(bounded vs unbounded metering) and re-partitions M against F only.
Illustrative embedding, assumptions explicit: if half of 259's
P = 5.5% were metering (2.75%) and half of N = 88.1% flawed-fixed
(44.1%), prior odds M:F = 0.062, × LR 0.31 → posterior odds ≈ 0.019
(metering ≈ 2% absolute on those halves). The halves are invented for
scale; the LR is the finding, the embedding is not. Coordinator must
not fold this LR into 259 on top of 256's hint pricing.

## 4. What would change this verdict

- **For metering (LR ≫ 1):** a single parameter-bearing hint (hash/
  charset for the rainbow table, BSGS interval, worked grey-map
  example with start/order, grind bound, skip N), or announcement of
  a finite remaining-clue inventory/schedule. Bounded-metering
  behaviour appearing late would still count, at reduced weight.
- **For flawed (LR ≪ 0.1):** another year of theme repetition /
  closeness claims with zero parameters; a correction that contradicts
  an earlier "100%" claim; author easing/closing as in the Hidden
  comparator.
- **No change:** more rainbow memes, GIFs, "grind", or closeness
  claims — already priced; do not re-score (seat 256 rule).

## 5. Limits

No within-author solved puzzle exists in the public record, so the
metering prior for *this* author is unidentifiable from his own
history; comparators are four hand-picked, legible cases (survivor/
legibility bias — quiet solved puzzles and unrecorded flawed ones are
missing), used to define bounded metering, never to estimate
frequencies. Feature probabilities are one seat's judgement; a blind
re-scoring of §3 would be a real check, re-running the script is not.
Author identity beyond the two handles was not investigated and no
contact was made, per seat law.

## Candidates / hits

Oracle candidates checked: **0**. Hits: **0**. Puzzle NOT SOLVED.
CI verdict pending coordinator; no commit or push from this seat.

## Next step

Coordinator: run `tools/ci/check_267_pub.py` in the batch-27 CI share
(headline must match §3 within Monte-Carlo error; report median/
p10/p90 and P(LR>1)). Seat 270: record metering-vs-flawed as
≈3:1 flawed-favoured decomposition of 259's null, not as an
independent factor; the actionable trigger remains a
parameter-bearing author hint.
