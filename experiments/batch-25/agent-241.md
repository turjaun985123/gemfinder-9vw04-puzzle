# Agent 241 — Key-first retrofit embedding A: fingerprint simulation

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthetic only: each replicate draws a random secret, builds its
compressed WIF in memory, embeds it, and scores aggregate metrics.
No synthetic WIF, secret, grid or slot set is printed or stored; CI
output is variant names and counts/rates only. Script:
`tools/ci/check_241_retro.py`, 15 variants × 1,100 replicates =
16,500 sims ≤ 20,000 cap (asserted in-script). **Not run locally**
(workspace law); every number below is either the recorded real
fingerprint, a hand-derived expectation, or a pre-registered
threshold. CI numbers are pending the coordinator run, and the
verdict rule in §4 is fixed before seeing them.

## Verdict up front (analytic, CI to confirm)

**Embedding A does not predict the real fingerprint.** A WIF-first
author using a simple embedding puts key information into at most
52 (mod-10) or 104 (decimal-pair) of 525 digit slots — 10–20% of
the grid. The fingerprint (lag-1–3 bans, +1/−1 = 6/28, share34 =
328/524, P-distinct 5, balanced rows 15/21) is a property of
essentially *every* step and row, so it can only come from the
filler rule, not from the key. With iid or merely lag-constrained
filler, every variant is expected to miss most bands by a wide
margin (§3). The one variant built to pass the step bands is
explicitly fitted (lag ban + +1 ban + |step| 3/4 preference) and
still has no mechanism for P-distinct 5 or 15/21 balanced rows.
Compatibility after adding fitted filler rules is not prediction:
the same filler rules are equally available to a puzzle-first
author, so this seat's expected likelihood contribution on
construction direction is ≈1. Per agent-240, nothing here reopens
the generator line or counts as a key lead.

## 1. What embedding A is, operationalised

Seat 241 of Batch 25 (key-first retrofit); token-twice forcing is
seat 242 (embedding B) and grey-map retrofit is seat 243
(embedding C), so neither is modelled here beyond one
coloured-phase slot layout. "Embedding A" = author holds a real
WIF first, then builds the 525-pair grid around it by a plausible
simple method. Two facts constrain any such method:

- The letter cycle is fixed (`TUVWYZROBMJKHLXQNPACDEFGIS`, seat
  239), so letters carry no key information. Key information can
  enter only through (a) digit values at key slots, or (b) the
  choice of key slots. Channel (b) with iid filler digits is
  distributionally identical to a no-key iid grid, so the iid
  control covers it exactly — slot choice alone predicts an iid
  fingerprint.
- A digit slot holds 10 values, a WIF character 58. The simple
  invertible digit encoding is the decimal pair of the Base58
  index (00–57): 104 key slots. Index mod 10 (52 slots) is lossy
  and cannot alone be decoded; it is included as a lower bound on
  key-slot influence and because "take a digit of each character"
  is a thing a non-technical author might do. If even the
  104-slot invertible scheme cannot move the fingerprint, no
  sparser scheme can.

Variants (all with a fresh synthetic compressed WIF per replicate,
so prefix/checksum structure is realistic):

| Variant | Key slots | Filler |
|---|---|---|
| `control_iid_nokey`, `control_lag123_nokey` | none | iid / lag-1–3 rejection |
| `A_mod10_random_iid` | 52 random | iid |
| `A_mod10_step10_iid` | 52, step-10 progression | iid |
| `A_mod10_contiguous_iid` | 52 contiguous | iid |
| `A_mod10_coloured_iid` | 52 at M/G/N/O phases only | iid |
| `A_pair104_random_iid` | 104 random | iid |
| `A_pair104_contiguous_iid` | 104 contiguous | iid |
| `A_mod10_random_lag123` | 52 random | lag-1–3 rejection, key forced |
| `A_pair104_random_lag123` | 104 random | lag-1–3 rejection, key forced |
| `A_mod10_random_lag123_lookahead` | 52 random | lag ban + lookahead to key ≤3 ahead |
| `A_mod10_random_lag123_plus1ban` | 52 random | lookahead + +1 ban |
| `A_mod10_random_balancedrows` | 52 random | per-row digit quotas 2–3 |
| `A_mod10_random_shufflebag` | 52 random | shuffle-bag of 10 |
| `A_mod10_random_fitted_distance` | 52 random | **fitted**: lookahead + +1 ban + \|step\|∈{3,4} weight ×4 |

Filler is generated around forced key digits, never overwriting
them: that is the retrofit friction this seat prices. An author
who instead re-rolled the whole grid until it looked right would
be doing selection on the fingerprint; the joint pass rate is
exactly the price of that selection.

## 2. Metrics and pre-registered thresholds

Definitions identical to seat 233 (script asserts the real values
against `data/grid.txt` before simulating; an assertion failure
voids the run, it does not get explained away):

| Band | Definition | Real |
|---|---|---|
| `lag123_zero` | lag_eq_1 = lag_eq_2 = lag_eq_3 = 0 | 0, 0, 0 |
| `asym_band` | plus1_mod ≤ 12, 18 ≤ minus1_mod ≤ 38, plus1/(plus1+minus1) ≤ 0.25 | 6, 28, 0.176 |
| `share34_band` | share34_mod ≥ 0.57 (steps mod 10 ∈ {3,4,6,7}) | 328/524 = 0.626 |
| `p_band` | p_distinct ≤ 5 (digits at P phase, 20 values) | 5 |
| `balanced_band` | balanced_rows ≥ 12 (each digit 2–3× per 25-row) | 15/21 |

Bands are deliberately generous (e.g. balanced ≥12 vs real 15,
share34 ≥0.57 vs 0.626) so a pass cannot be dismissed as
threshold-tuning. **A variant predicts the fingerprint iff every
marginal band rate ≥ 0.05 and the joint all-five rate ≥ 0.01**
(≥11 of 1,100 replicates). The fitted variant is excluded from
"predicts" by construction, whatever it scores.

## 3. Hand-derived expectations (what CI should show)

- **iid filler (all layouts, both encodings):** lag_eq ≈ 52 per
  lag, plus1 ≈ minus1 ≈ 52, share34 ≈ 0.40, P-distinct ≈ 8.8,
  balanced rows ≈ 2–3. Key slots perturb these by a few counts at
  most: e.g. share34 needs 328; with 52 random key slots only
  ~100 of 524 steps touch a key digit, so even if *every*
  key-touching step were ±3/±4 mod 10 and the rest ran at the iid
  rate, the expectation caps near 0.4·424 + 100 ≈ 270 < 328. The
  104-slot pair scheme loosens the bound (cap ≈ 334) only under
  the absurd assumption that WIF-index digit steps are almost
  all ±3/±4; real index steps are near-uniform, so the simulated
  mean should sit near 0.40–0.44. Likewise +1 suppression from
  ≈52 to 6 cannot be done by 52 forced digits while ~424
  filler steps stay symmetric, and 2–3 key digits per row cannot
  balance 25-digit rows. P-distinct: ~2 of the 20 P-phase digits
  are key slots under random layout, none under coloured layout;
  the rest are filler, so distinct ≈ 8.8 regardless. (Even
  concentrating all P-phase digits on key material would give
  ≈8.5 distinct mod-10 values in 20 draws — P-distinct 5 needs a
  phase-specific rule embedding A does not supply.)
- **Lag-constrained filler, key forced, no lookahead:** filler–
  filler bans hold, but each key digit equals one of the previous
  three digits with probability ≈0.27, so total lag-1–3
  equalities ≈ 52·3·0.1 ≈ 16 (mod10) or ≈31 (pair104):
  `lag123_zero` rate ≈ 0. This is the retrofit signature: a
  hard ban in the real grid means whoever made it either
  constrained the *whole* stream (puzzle-first, or key digits
  chosen/repaired to fit) or checked both sides of every key
  slot. Lookahead filler removes filler-caused violations but
  random key slots still land within 3 of each other ~15 pairs
  per grid, ~1.5 expected equalities, so `lag123_zero` ≈ 0.2 at
  best — and plus1/minus1 stay symmetric ≈58/58 (seat 232),
  share34 ≈ 0.44, P-distinct ≈ 8.8, balanced ≈ 2–3. Adding the
  +1 ban fixes plus1 by construction but leaves minus1 ≈ 40–70,
  share34, P and balanced unmoved: two bans do not conjure the
  rest of the conjunction (agent-240 §1).
- **Balanced-row / shuffle-bag filler:** balanced band passes
  (quotas) or rises (bag), everything else stays iid-like. Each
  single filler rule buys exactly the band it was designed for
  and no other — the fingerprint is a conjunction of ≥4
  independent-looking constraints, and embedding A supplies none
  of them.
- **Fitted distance control:** plus1 and share34 should approach
  or enter their bands, minus1 land near the band edge, lag
  violations only from key–key proximity — but P-distinct ≈ 8.8
  and balanced ≈ 2–3 still fail, so even the fitted variant is
  expected to miss the joint. That is the point of including it:
  fitting the step statistics does not fit the phase/row
  statistics, in either construction direction.

## 4. Decision rules for the coordinator

- **Expected outcome — no non-fitted variant predicts, joint
  rates ≈ 0 outside possibly the fitted control:** embedding A
  (simple WIF-first embedding, any of the layouts/encodings/
  unfitted fillers above) is recorded as *not predicting* the
  fingerprint. It remains *compatible* only in the trivial sense
  that a key-first author could also have used a heavily
  constrained filler — a filler that a puzzle-first author could
  equally have used, so seats 249/250 should score this seat's
  likelihood ratio ≈ 1, not as retrofit evidence.
- **Surprise — a non-fitted variant meets §2 in full:** that
  variant is a genuine prediction and must be named in the batch
  README with its band/joint rates, then handed to 249/250 as
  construction-direction evidence. It still is not a key lead,
  not a generator identification, and does not reopen anything
  under agent-240 §2 (no named pipeline+seed, no seed–key link).
- **Partial passes** (one or two bands at high rate, e.g.
  balanced-rows filler passing `balanced_band`): record as
  designed-for, per §3; a band bought by its own filler rule is
  not evidence about construction direction.
- **Deviation:** any change to variants, bands or thresholds
  after seeing CI output voids the pre-registration; reruns must
  be labelled as new seats, not edits of this one.

## 5. Scope limits

Not tested here: token-twice forcing (242), grey-map semantics
(243 — the coloured-layout variant only borrows its slot set),
colour assignment (245), grid size/crop (246), digit marginals
in isolation (247), letter-cycle provenance under retrofit (248;
seat 239 already excludes the literal WIF-uppercase set via the
O/I split), seed-as-key or payload-decoder hypotheses
(agent-240 §5 — separate evidence required), and any author
repair pass that edits key digits themselves (that would break
the embedding it was meant to preserve). A key-first author with
a *named, sourced* embedding method different from §1 would be a
new pre-registration, not a reinterpretation of this null.

## Candidates / hits

Oracle candidates checked: 0. Sims planned: 16,500 under the
20,000 cap, truncated 0. Hits: 0. Puzzle NOT SOLVED. CI verdict
pending coordinator; no commit or push from this seat.
