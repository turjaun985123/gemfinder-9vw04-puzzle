# Agent 252 — Skip-cipher-native construction simulation (puzzle-first B)

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Synthetic only: each replicate draws a random secret, builds its
compressed WIF in memory, designs a grid around a fixed-interval
skip extraction of it, and scores aggregate fingerprints/seams.
No synthetic WIF, secret, grid or slot set is printed or stored;
the script never decodes a real extraction and never checks a
candidate. Script: `tools/ci/check_252_puz.py`, 9 variants × 1,600
+ 1,600 shuffled-native controls + 500 shuffled-real controls =
**16,500 constructions ≤ 20,000 cap** (asserted in-script).
**Not run locally** (workspace law; syntax-checked only); every
number below is a recorded real anchor, a hand-derived expectation,
or a pre-registered threshold. CI numbers are pending the
coordinator run, and the reading rules in §4 are fixed before
seeing them.

Sources: `PUZZLE.md`, `HINTS.md` (2026-03-01 skip-cipher hint;
36-char mask; `9vw04` twice; no lowercase in grid), batch-25
agent-250 (verdict framework, fit/transfer, symmetric accounting
for Batch 26), agent-241 (fingerprint bands, pair-104 embedding),
agent-244 (seams), agent-248 (fixed letter cycle).

## Verdict up front (analytic; CI seam scan to confirm)

**Skip-cipher-native, in every natural encoding, is strained to
dead — and the one live encoding predicts a seam the solver is
meant to find.** (1) *Literal* every-Nth-character extraction
cannot yield a WIF from this grid: N = 21 does not even fit 52
chars in 1,050; N ≤ 20 fits lengthwise but the extracted string
would need ~22 lowercase chars, no `0`/`I`/`O`, letter/digit types
matching the alternating cells, and (if the cycle is kept) exact
cycle letters — grinding a key whose WIF satisfies all that costs
10^13–10^92 keys depending on how much is enforced (§2), so a
puzzle-first author did not do it by hand or by grind. (2) *Pair
A–F* extraction (every 10th pair, letter = A + index//10) breaks
the fixed letter cycle at ~50 of 52 positions; the real cycle is
exact at all 525 positions, so this encoding is dead for every
step/offset, no scan needed. (3) *Digit-pair* extraction (every
5th digit, pairs 00–57) is the only native encoding compatible
with the cycle and alphabet — and it is *self-revealing by
design*: at the true offset, zero extracted pairs exceed 57,
whereas controls average 21.8 invalid pairs per offset. That is
exactly the seam a skip-cipher puzzle wants findable. If the CI
scan of the real grid (steps 1–5, plain and reversed pairing,
against a shuffled-real null) finds no offset anywhere near
invalid ≈ 0, digit-pair-native is rejected-as-simulated and this
seat's family verdict is **P-STRAINED** in agent-250's vocabulary
(not family-rejected: arbitrary encodings, extraction over a
different sequence, or extraction-yields-passphrase — seat 253's
territory — remain formally open and earn no credit here).
Separately, no variant predicts the digit fingerprint conjunction
(§3): the key digits are 52–104 of 525, spaced 5–10 apart, so the
fingerprint still has to come from the filler, exactly as in
agent-241 — skip-native design buys the extraction, not the
fingerprint, and a fitted filler is equally available to every
construction direction (likelihood contribution on direction ≈ 1
from the fingerprint; the seam scan is the discriminating part).

## 1. What "skip-cipher native" is, operationalised

The author designs the artefact first (puzzle-first) such that a
fixed-interval extraction yields the WIF, then publishes the grid
plus the 2026-03-01 hint. "The sequence" is unspecified in the
hint, so the three sequences the grid actually offers are tested:
characters (1,050), digits (525), pairs (525). Natural encodings
only, fixed in advance — an arbitrary injective map from 58 WIF
indices to 100 digit pairs (or 260 pairs) can hide any seam, is
unfalsifiable, and under agent-250 §1 is a fitted choice earning
no credit; likewise a case-folded literal extraction (lowercase
shown uppercase) destroys the case pattern (~22 bits of ambiguity)
and needs a second channel this seat does not invent.

| Variant | Extraction | Key material in grid |
|---|---|---|
| `literal_N19/N20/N21` | every Nth character = WIF char verbatim | 52 chars |
| `digitpair5_iid`, `digitpair5_laglook` | every 5th digit; consecutive pairs = decimal Base58 index 00–57 | 104 digits, spacing 5 |
| `pairAF10_iid`, `pairAF10_laglook` | every 10th pair; letter A+index//10 ∈ A–F, digit index%10 | 52 digits + 52 letters, spacing 10 |
| `control_iid`, `control_lag` | none (no key) | — |

Filler: iid digits, or lag-1..3 rejection with lookahead to a key
digit within 3 (`laglook`; the lag band is then a *fit* metric for
that variant, labelled as such). Letters stay on the fixed cycle
`TUVWYZROBMJKHLXQNPACDEFGIS` except where pairAF overwrites them.
Colour assignment and the 21-row size are not modelled and not
credited (agent-250 S5/P2: same charge to both directions);
token-twice (`9vw04` ×2, lowercase) is not explained by any
variant here — an unexplained residual charged to this family,
seat 257's problem, not silently dropped.

Controls, as assigned: **shuffled extraction** — (a) simulated
native grids with digits permuted, then the identical step-5 seam
scan, plus a random 104-position extraction paired in sampled
order (the seam must vanish if it is positional, not a marginal
artefact of the low tens digits); (b) the real grid's digits
permuted 500× (marginals preserved), same full steps-1..5 scan,
giving the null distribution of the scan minimum with the scan's
multiplicity (~1,079 step/offset combinations) already inside it.

## 2. Literal extraction: dead by alphabet, parity, and grind price

Hand proofs, CI-priced by the `literal_*` counters:

- **Length.** 52 chars at step N span 51N; the grid offers 1,049.
  N = 21 spans 1,071 > 1,049 (max extraction 50 chars) — dead
  before content. Only N ≤ 20 can yield a 52-char WIF; N = 20 is
  the natural full-grid step (52–53 chars), N = 19 leaves a tail.
- **Alphabet/case.** A WIF char is Base58: 25 lowercase, 24
  uppercase (no `I`/`O`), 9 digits (no `0`). A grid cell is A–Z or
  0–9, and the real grid has 0 lowercase. A random WIF has
  ≈ 52·25/58 ≈ 22 lowercase chars and only ≈ 52·33/58 ≈ 29.6
  chars in the grid alphabet at all. Literal yield therefore
  needs a WIF with no lowercase and no `I`/`O`/`0` — probability
  ≈ (33/58)^52 ≈ 10^−12.7 per key (uniform-char approximation;
  the K/L prefix and checksum do not rescue 13 orders of
  magnitude). That is a ~5×10^12-key grind: not a hand
  construction, and not a plausible author grind for a 0.02 BTC
  puzzle.
- **Parity.** N even ⇒ all extracted cells share one parity: all
  letter cells (WIF all-uppercase, ≈ (24/58)^52 ≈ 10^−19.9) or
  all digit cells (impossible outright — a compressed WIF starts
  `K`/`L`, not a digit). N odd ⇒ 26 letter + 26 digit cells:
  ≈ (24/58)^26·(9/58)^26 ≈ 10^−31. Type matches for a random WIF
  average ≈ 14.8/52 either way (CI counter).
- **Cycle.** Keeping the fixed letter cycle at extracted letter
  cells needs exact letters: ≈ 10^−67 (N odd) to 10^−92 (N even,
  letter parity). Breaking the cycle at extracted cells instead
  predicts ~26–52 cycle breaks; the real grid has 0. Either way
  literal-native contradicts the artefact. ∎ (as simulated)

## 3. Digit-pair and pair-A–F: seams and fingerprint expectations

**Seams (design predictions, not fit metrics).** Digit-pair: tens
digits are 0–5 (mean ≈ 2.41 for uniform indices 0–57), units
0–9, extracted-digit mean ≈ 3.4 vs filler 4.5 — a marginal shift
of ≈ −0.22 in the global digit mean, but the sharp seam is
positional: invalid pairs (> 57) = **0 at the true offset**, vs
Binomial(52, 0.42) ≈ 21.8 ± 3.5 per offset for iid/control/
shuffled extraction, scan minimum over offsets expected in the
mid-teens. Spacing 5 > 3 means no key–key lag-1..3 pair exists,
so a careful author *can* keep the real lag-1..3 = 0 ban with
lookahead filler — digit-pair-native is the one variant not
strained by the lag ban (contrast agent-241's random-layout
retrofit). Pair-A–F: outside-A–F = 0 at the true offset vs
≈ 52·20/26 = 40 for cycle letters (scan min over 15 offsets
still ≈ 36–40), and ≈ 50 cycle breaks vs real 0 — dead on the
real anchor alone, CI counters are the price tag.

**Fingerprint (transfer metrics, seat-241 bands).** Real:
lag 0,0,0; plus1 = 6, minus1 = 28; share34 = 328/524 = 0.626;
P-distinct = 5; balanced rows 15/21. Expectations: iid variants
miss every band (lag_eq ≈ 52/lag, plus1 ≈ minus1 ≈ 52,
share34 ≈ 0.40, P-distinct ≈ 8.8, balanced ≈ 2–3); `laglook`
variants pass lag123_zero by construction (fit, no credit) and
still miss the rest — steps into/out of key digits have near-
uniform mod-10 differences (a uniform neighbour makes the
difference uniform whatever the key digit's distribution), so
plus1/minus1 stay symmetric and ≫ 12, share34 stays ≈ 0.40–0.44
≪ 0.57 band, 5 extracted digits per row with low tens digits do
not balance 25-digit rows to 2–3 each, and P-phase digits are
mostly filler. Joint all-five rate ≈ 0 for every variant,
controls included. Conclusion fixed in advance: **the
fingerprint does not discriminate skip-native from anything** —
it indicts the filler, whoever wrote it (agent-241/244) — and
this seat's evidence is the seam scan plus the §2 proofs.

## 4. Pre-registered reading of the CI output

1. **Anchors first.** Script asserts the real fingerprint and
   exact cycle before simulating; assertion failure voids the
   run, it is not explained away.
2. **Digit-pair seam.** PRESENT only if real
   `scan_min_invalid_steps1_5` (plain pairing) ≤ 2 — native
   predicts exactly 0, shuffled-real null is expected in the
   low-to-mid teens. ABSENT if ≥ 8 and inside the shuffled-real
   range (`count_le_real` not extreme). 3–7, or plain/reversed
   disagreement at ≤ 2, is inconclusive-weak and authorises
   nothing. Reversed pairing is a secondary scan: a reversed-only
   ≤ 2 is an observation for the coordinator, not a seam claim,
   until pre-registered as primary. Step-5-only minimum is
   reported alongside; the steps-1..5 minimum governs, since
   steps 1–4 are the same encoding leaving a tail.
3. **Pair-A–F / literal.** Already dead on real anchors (cycle
   breaks 0, lowercase 0); CI counters (`cycle_breaks_mean`,
   `scan_min_outside_AF_*`, `full_compatible`, type/alphabet/
   cycle-exact means) price the deaths, they cannot revive them.
4. **Shuffled controls must behave.** Shuffled-native scan
   minimum and shuffled-extraction invalid mean must land in
   control territory (≈ mid-teens / ≈ 18–22). If they do not,
   the seam statistic is measuring marginals, not position, and
   the digit-pair reading is downgraded to inconclusive.
5. **Verdict mapping (agent-250 vocabulary, puzzle-first).**
   Seam absent + controls behaving ⇒ digit-pair-native
   rejected-as-simulated; with literal and pair-A–F dead by
   proof, family = **P-STRAINED** (instances dead, family not
   formally rejected — arbitrary encodings / other sequences /
   passphrase extraction untouched). Seam present ⇒ stop and
   hand to coordinator: this script does not decode or check,
   and any extraction check needs its own pre-registration
   (agent-250 S6); a seam is compatibility, not a candidate.
   Fingerprint band rates move no verdict either way (§3).
6. **No reopening.** Nothing here reopens grey (batch-23
   all-null) or the digit generator (batch-24 CLOSED,
   provenance-only), per agent-250 §5; a seam-absent result must
   not be quoted as a further grey/generator kill, and the MITM
   owner-PC lane is untouched by this seat.

## 5. What would change my mind

A real scan minimum ≤ 2 under the plain pairing (then: a
pre-registered, capped extraction check by the coordinator, not
this seat); author evidence naming the sequence/encoding (a
worked example or endpoint declaration — author contact remains
gated on user approval); or a named natural encoding whose seam
is *not* positional-truncation-shaped, pre-registered before
scanning. Absent those, "every Nth character" reads as hint
theatre or as pointing at a sequence other than the grid's
characters/digits/pairs — not as a construction the artefact
was built around.

## Candidates checked

0. No candidate was constructed from the real grid, decoded, or
checked; synthetic WIFs exist only in CI memory and are never
printed. No commit or push from this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: add `tools/ci/check_252_puz.py` to the batch-26 CI
run, read it only through §4, and carry the sub-verdicts
(literal dead-by-proof, pair-A–F dead-by-anchor, digit-pair
seam present/absent/inconclusive) into seats 254/259/260 under
agent-250's P1–P6 symmetric accounting — same bands, same
fit/transfer charges as Batch 25, no direction claim from this
seat alone.
