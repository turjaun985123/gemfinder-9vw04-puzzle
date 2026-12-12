# Agent 251 — Puzzle-first passphrase→grid simulation A (Batch 26, seat 251)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthetic only: each replicate invents a structured passphrase
(4–7 words, 3–8 letters, English-frequency letters; never a real or
hint phrase), expands it to 525 digits, and scores aggregate metrics
only. No passphrase, grid, or derived material is printed, stored, or
oracle-checked. Script: `tools/ci/check_251_puz.py`, 16 variants ×
1,000 replicates = 16,000 sims ≤ 20,000 cap (asserted in-script).
**Not run locally** (CI-only law; syntax-checked only). Every number
below is the recorded real fingerprint, a hand-derived expectation,
or a pre-registered threshold. Verdict rule (§4) is fixed before CI.
Sources: PUZZLE.md, HINTS.md, batch-25 README, agents 241/249/250.

**Verdict up front (analytic, CI to confirm): no natural
passphrase→grid expansion predicts the real fingerprint.** Hash/PRNG
expansions destroy phrase structure and land on the iid control
(lag ≈52/lag, +1≈−1≈52, share34≈0.40, P-distinct≈8.8, balanced
≈2–3 vs real 0/0/0, 6/28, 0.626, 5, 15). Repeat/cycle expansions
preserve structure and get *variance inflation* — effective sample
is the phrase length, not 524 steps — so individual step bands are
more reachable than under iid, but the five-band conjunction still
needs a phrase simultaneously lag-clean, +1-starved, ±3/4-heavy,
P-phase-poor and row-balanced, which no rule here enforces. The
only mechanism that buys a band outright is period alignment
(len-13/26 → P-distinct collapses), and that is declared a fitted
probe, not a prediction. Expected consequence for seat 259: this
seat's likelihood contribution on construction direction ≈1, exactly
symmetric to seat 241's key-first result — the fingerprint prices
the *digit generator*, whichever direction the author worked.

## 1. What is being simulated

Puzzle-first, instance A: author writes a structured passphrase
first (the secret, or its seed), then expands it to fill the 525
pairs. Letters are the fixed cycle `TUVWYZROBMJKHLXQNPACDEFGIS`
(seat 239), so only digits can carry the phrase. Seat 252 owns
passphrase→grid B and 253 brainwallet-native; token-first (257),
address-first (258) and manual construction (255) are siblings, not
modelled here.

Variants (all fresh synthetic phrase per replicate):

| Variant | Expansion |
|---|---|
| `control_iid` | no phrase, iid digits |
| `repeat_sentence` / `repeat_sentence_ord` | phrase repeated, digit = letter value (a=0) mod 10 / ord mod 10 |
| `repeat_len5_token`, `repeat_len36_mask` | repeat at lengths sourced from the token / 36-char mask example |
| `repeat_len13_probe`, `repeat_len26_probe` | **fitted period probes** — excluded from "predicts" |
| `repeat_shift_pass` / `repeat_shift_pos` | repeat with +1 per pass / +position (author avoiding plain repeats) |
| `cycle_add` / `cycle_sub` | phrase value ± fixed cycle-letter value, mod 10 |
| `hash_bytes_mod10`, `hash_decimal`, `hash_hex_mod10` | SHA-256(phrase‖counter) digit streams |
| `prng_seeded`, `lcg_seeded` | PRNG/LCG seeded from phrase hash |

Structural note, stated before any run: under every rule above,
phrase *semantics* reach the digits only through length and
letter-frequency profile. "Structured passphrase" therefore buys
exactly two things — a length, and (for repeat/cycle rules) a
periodic step multiset. Any claim that meaning itself shaped the
fingerprint needs an expansion outside this table, named and
pre-registered as a new seat (agent-250 rule P5).

## 2. Frozen metrics and thresholds (P1/P2 symmetric with seat 241)

Definitions identical to seats 233/241; script asserts the real
values against `data/grid.txt` before simulating — assertion failure
voids the run:

| Band | Definition | Real |
|---|---|---|
| `lag123_zero` | lag_eq_1 = lag_eq_2 = lag_eq_3 = 0 | 0, 0, 0 |
| `asym_band` | plus1 ≤ 12, 18 ≤ minus1 ≤ 38, plus1/(plus1+minus1) ≤ 0.25 | 6, 28 |
| `share34_band` | share34_mod ≥ 0.57 (steps mod 10 ∈ {3,4,6,7}) | 328/524 = 0.626 |
| `p_band` | p_distinct ≤ 5 (P-phase digits, 20 values) | 5 |
| `balanced_band` | balanced_rows ≥ 12 (each digit 2–3× per 25-row) | 15/21 |

**A non-probe variant predicts iff every marginal band rate ≥ 0.05
and joint all-five rate ≥ 0.01** — seat 241's bar unchanged
(agent-250 P2: same fit/transfer accounting both directions).
Len-13/26 probes are fit for `p_band` by construction and can never
count, whatever they score.

## 3. Hand-derived expectations (what CI should show)

- **Hash/PRNG/LCG (5 variants):** statistically the iid control.
  Lag ≈52 per lag, plus1≈minus1≈52, share34≈0.40 (byte-mod-10 bias
  moves this by <0.01), P-distinct≈8.8, balanced≈2–3; every band
  rate ≈0. A passphrase hashed into a grid is indistinguishable
  from no passphrase at all — puzzle-first via hashing predicts an
  iid fingerprint, and the real one is not iid.
- **Repeat, sentence/36:** steps are the phrase's ~L step values
  repeated ~525/L times, so counts are quantised multiples and
  variance is inflated ~524/L-fold vs iid. Step bands become
  *reachable*: e.g. asym needs ≤1 plus-1 step and 1–2 minus-1 steps
  per period; share34 needs ≥57% of phrase steps in {3,4,6,7}.
  Each marginal maybe 0.01–0.15 — the honest difference from
  seat 241, where 52 forced slots could not move filler statistics.
  But lag123_zero needs no equal letter-values at cyclic lags 1–3
  (letter values mod 10 collide often: e≈o≈y), p_band needs the
  26-step sampling of a period-L sequence to hit ≤5 distinct
  values (for L coprime to 26 it samples ~20 positions, distinct
  ≈8–9), and balanced ≥12 needs near-uniform digit counts in most
  row rotations. Conjunction expected ≈0: the bands pull on
  independent features of the phrase and no rule couples them.
- **Repeat len-5:** period 5 divides row length 25, so every row is
  the same multiset ×5 — balanced_rows is 21 or 0, and 21 needs
  five distinct digits each exactly… 5× per row, never 2–3×, so
  balanced = 0 always. P-phase sampling steps 26≡1 mod 5, cycling
  all 5 values: p_distinct ≤5 always (band bought by period, like
  the probes). Lag bands need 5 letter-values pairwise unequal at
  lags 1–3 — possible; joint still dead on balanced.
- **Probes len-13/26:** P-phase step 26 ≡ 0 mod period, so all 20
  P digits are one repeated value: p_distinct = 1, `p_band` rate
  1.0 by construction. Everything else repeat-like. This prices
  the *only* cheap route to P-distinct 5 in this family — a phrase
  length sharing a factor with 26 — and it is charged as fitted
  because 13/26 were chosen from the fingerprint, not sourced from
  the puzzle (contrast len-5/36, sourced from token/mask).
- **Shift variants:** shift-by-position makes step = phrase-step+1,
  so plus1 counts phrase lag-1 equalities and share34 counts phrase
  steps in {2,3,5,6} — same quantised repeat statistics, relabelled;
  P-phase values additionally rotate +6 mod 10 per sample, pushing
  p_distinct toward 10. Shift-by-pass is repeat within passes.
  Neither couples the five bands.
- **Cycle add/sub:** period lcm(L,26); steps = phrase-step ± fixed
  cycle-step. The cycle's own step multiset is fixed across
  replicates, so share34/asym inherit a constant offset but still
  need the phrase part to cooperate; P-phase sees a constant cycle
  letter, reducing to repeat sampling. Joint ≈0 expected.

## 4. Pre-registered verdict rules for the coordinator / seat 259

- **Expected — no non-probe variant predicts:** passphrase→grid A
  (repeat/shift/cycle/hash/PRNG expansions as tabled) is recorded
  *not predicting* the fingerprint, scoped to these instances
  (agent-250 §2 vocabulary, mutatis mutandis: strained-as-simulated
  at most, never "puzzle-first is dead"). Seat 259 scores this
  seat's direction LR ≈1: seat 241 showed key-first embedding A
  fails the same conjunction for the mirror reason (key too sparse
  to shape filler); this seat shows puzzle-first A fails because
  natural expansions either erase structure (hash) or preserve the
  wrong structure (periodicity). Both directions need a
  constrained digit generator or selection on the fingerprint —
  available to either author, evidence for neither. Batch-25
  weights (249: K≈10.2 / P≈6.5 / N≈83.4) are not moved by this
  seat alone.
- **Surprise — a non-probe variant meets §2 in full:** genuine
  prediction; name it in the batch README with band/joint rates and
  hand to 259 as puzzle-first transfer evidence at the same bar
  seat 249 was held to. Still not a key lead, not a candidate lane,
  and it identifies an expansion *family*, not a phrase.
- **Partial passes** (e.g. repeat marginals ≫ iid, probes passing
  `p_band`): record as variance-inflation / period-alignment
  artefacts per §3. A band bought by its own mechanism is not
  direction evidence (P2).
- **Deviation:** any change to variants, bands, or thresholds after
  seeing CI output voids the pre-registration; reruns are new seats.

## 5. Scope limits

Not tested: passphrase→grid B (252), brainwallet-native key
derivation (253), manual/by-eye construction (255), token-first
(257), address-first (258), author selection/re-rolling phrases
until the grid "looks right" (priced by the joint rate, as in
seat 241), constrained-generator fillers in either direction
(generator line CLOSED, provenance-only, seat 240), and any
expansion using phrase semantics beyond length/frequency (§1).
No author contact; no candidate constructed or checked.

## Candidates / hits

Oracle candidates checked: 0. Sims planned: 16,000 under the 20,000
cap, truncated 0. Hits: 0. Puzzle NOT SOLVED. CI verdict pending
coordinator; no commit or push from this seat.
