# Agent 242 — Retrofit embedding B: token `9vw04` forced twice

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
No key candidate is constructed or checked; synthetic WIFs are
generated from a seeded PRNG, counted, and discarded, with no
pubkey/address derivation and no comparison to the target. Script:
`tools/ci/check_242_retro.py`, counts only, 12,000 generated objects
under the 20,000 cap (6,000 synthetic WIFs; 2,000 ban-stream edits;
1,000 iid-stream edits; 1,000 constructive streams; 2,000
letter-slot edits). **Not run locally** (workspace law); analytic
prices below are hand-derived and re-printed exactly by the script,
simulation counts are pending CI and judged by the decision rules
in §5. Sources: PUZZLE.md, HINTS.md, agents 239/240.

## Verdict up front

1. **The author did not grind a WIF containing the token twice as a
   substring.** Literal `9vw04` is impossible in any WIF (`0` is not
   Base58, probability exactly 0). The unique case-preserving repair
   `9vwo4` twice anywhere in a 52-char WIF costs an expected
   ~4.6×10¹⁴ trials (48.7 bits); twice at the mask slots costs
   58¹⁰ ≈ 4.3×10¹⁷ (58.6 bits). That is not a casual author grind —
   and the prize address was funded 2021-01-05, almost four years
   before the puzzle post, so a twice-ground key would have had to
   be ground before funding for a puzzle not yet announced.
2. **The only grind-feasible "twice" reading is the count reading:**
   each of the five repaired chars appearing exactly twice in the
   WIF costs an expected ~10⁴ trials (13–14 bits; ~1.6×10⁵ in a
   36-char string). If the author ground anything, it was a property
   like this, and the 36-char mask — wrong length for a WIF, token
   shown contiguous — is a schematic of the counts, not a positional
   map. A single substring occurrence is also grindable
   (~1.4×10⁷ trials, 23.7 bits), so "ground once, mask exaggerates"
   cannot be excluded on cost, only on the author's own "2 times".
3. **The token was not edited into the grid literally, and probably
   not post-hoc at all.** Literal overwrite breaks alternation
   (2–4 parity mismatches per token), adds lowercase (grid has
   none), and breaks the letter cycle. Forcing the letter slots
   `V,W` at random positions breaks ~7.7 cycle transitions on
   average (real: 0); forcing ten digit values into a ban-obeying
   digit stream needs ~9 edits and almost always creates lag-1–3
   repeats (real: 0). But a grid *constructed* around the embedding
   (lookahead generator) leaves lag repeats at 0 and only a
   +2-per-digit tilt inside binomial noise — fingerprint-silent at
   trivial compute cost.
4. **Retrofit direction that fits all costs: key first, puzzle
   second.** Existing 2021 key → author notices/chooses a token from
   the key or grid in 2024 → builds the grid around the known key
   (constructive embedding, cheap, silent) → describes the token
   with a schematic mask, `0` written for `o` ("spelling is
   incorrect on purpose", "not taking things at face value"). The
   mask is evidence about counts/spelling, not about substring
   positions, and no seat should price a search on mask positions
   as if the author had paid 58.6 bits to put them there.

## 1. The three forcing routes

The mask hint (2025-01-02): `******9vw04********************9vw04`,
36 chars, token at slots 6–10 and 31–35, "All 5 of these numbers
and letters appear 2 times in the private key example." Three ways
an author could make that true, in decreasing order of author cost:

- **(a) Grind the WIF** — generate keys until the WIF itself
  contains the token twice. Priced in §2.
- **(b) Edit the grid** — take a generated grid and overwrite cells
  so an extraction reads the token twice. Fingerprint in §3.
- **(c) Construct the grid around a known key/token** — the
  generator knows the embedding positions in advance and satisfies
  its own constraints around them. Fingerprint in §3.

Plus the spelling question cutting across all three: `0` vs `o`.
Base58 excludes `0` and `O`; lowercase `o` is in the alphabet.
`9vwo4` is the unique repair preserving case. Case variants that
stay in Base58 are exactly four (`v/V` × `w/W`, `o` fixed), which
buys a factor 4 per occurrence — priced below, changes nothing.

## 2. Grind prices (analytic; script prints exact values)

Uniform-Base58 model: interior WIF positions are near-uniform over
58 symbols (prefix `K/L` and checksum perturb only the ends; mask
slots 6 and 31 are interior under any placement). One specified
5-char substring in one slot: 58⁻⁵, expected 6.56×10⁸ trials,
29.3 bits. The CI sample validates the 58⁻ᵏ scaling empirically at
observable k (substring lengths 1, 2, 3 in 6,000 synthetic WIFs;
expected counts ≈ 5,379 / 91 / 1.5) and the k = 5, 10 prices are
the analytic extrapolation — a 20,000 cap cannot observe a 10⁻⁷
event, and pretending otherwise would be theatre.

| Forced property | Expected trials | Bits |
|---|---:|---:|
| literal `9vw04`, once or twice, anywhere | ∞ (p = 0) | — |
| `9vwo4` once, specified slot | 6.6×10⁸ | 29.3 |
| `9vwo4` once, anywhere in 52 (48 windows) | 1.4×10⁷ | 23.7 |
| `9vwo4` once, anywhere in 36 (32 windows) | 2.1×10⁷ | 24.3 |
| any of 4 case variants once, anywhere in 52 | 3.4×10⁶ | 21.7 |
| `9vwo4` twice, mask slots (6 and 31) | 4.3×10¹⁷ | 58.6 |
| `9vwo4` twice, mask spacing 25, anywhere in 52 | 1.9×10¹⁶ | 54.1 |
| `9vwo4` twice, anywhere in 52 (946 window pairs) | 4.6×10¹⁴ | 48.7 |
| case variants twice, anywhere in 52 | 2.8×10¹³ | 44.7 |
| each of 5 repaired chars exactly twice, len 52 | ~1.1×10⁴ | ~13.4 |
| each of 5 repaired chars exactly twice, len 36 | ~1.6×10⁵ | ~17.3 |
| each of 5 repaired chars at least twice, len 52 | ~2×10³ | ~11 |

(Count-reading rows: closed form / DP in the script; hand values
are Poisson-approximation cross-checks, script values govern.)

Time translation, at illustrative rates (a grind trial is just
scalar increment + Base58Check encode; no EC work is needed until a
hit, so this is cheaper per trial than vanity-address grinding):
once-anywhere is seconds-to-minutes on one CPU at 10⁶ trials/s.
Twice-anywhere is ~14 years at 10⁶/s, ~53 days at 10⁸/s, ~5 days
at 10⁹/s — a determined GPU effort, not a puzzle author's
afternoon, and it would have had to happen before the 2021 funding.
Mask-slot twice is ~14 years even at 10⁹/s. The count reading is
milliseconds at any rate. **Cost alone therefore splits the
readings cleanly: substring-twice was not ground; count-twice or
substring-once could have been.**

One more asymmetry: grinding is the only route where the author
pays before knowing the token. Every other route lets the author
read the token off an existing key/grid. Given the 2021 funding
date, the prior should already favour reading-off over grinding;
the prices make substring-twice grinding untenable and leave
count-twice grinding as a live but unnecessary hypothesis (an
existing key satisfies the count property with probability
~10⁻⁴, so noticing it needs no grind either — it needs the author
to have looked).

## 3. Edit vs construct: fingerprint cost against the real grid

Real-grid fingerprints used as the baseline (PUZZLE.md; agent 239
letter cycle; agent 240 digit conjunction; script re-measures all
of them from `data/grid.txt`): alternation breaks 0, lowercase 0,
letter-cycle breaks 0, lag-1–3 digit repeats 0, step counts
+1:6 vs −1:28.

**Literal overwrite** (write `9vw04` into the grid text twice):
deterministic damage — token pattern D-L-L-D-D against grid parity
gives 4 mismatches per token starting on a letter slot, 2 starting
on a digit slot; 2 lowercase letters per token; cycle transitions
broken at both letters. Real grid has none of these. **Excluded by
inspection, no statistics needed.** The token is not sitting in
the grid as text (script also counts `9VW04`/`9VWO4` substrings in
the real text: alternation alone forces 0).

**Letter-slot forcing** (parity-respecting: force `V,W,V,W` into
letter slots at extraction-chosen positions): the cycle is
deterministic, so a forced letter either equals the slot's cycle
letter (probability 1/26) or breaks both adjacent transitions.
Random slots: expected mismatches 4·25/26 ≈ 3.85, expected cycle
breaks ≈ 7.7, P(zero breaks) = 26⁻⁴ ≈ 2×10⁻⁶. Real breaks: 0.
But the author controls extraction positions, and `V`/`W` slots
occur ~20 times each in 525 letters (adjacent in the cycle,
`…T U V W Y…`), so letter components can be matched for free by
position choice. Letter forcing is only damning if positions were
fixed before the token was chosen — i.e. it discriminates
edit-after-design from design-around-token, which is exactly the
retrofit question.

**Digit-slot forcing** (force ten specified digit values — token
twice with letters mapped to digits, equality pattern
`9,1,2,0,4` twice — at spaced extraction positions in a synthetic
525-digit stream): expected edits ≈ 9 of 10 (match probability
1/10 each). In an iid stream this is invisible against the stream's
own ~157 lag-1–3 repeats, but the real stream is not iid: it has
zero lag-1–3 repeats. In a ban-obeying stream (rejection sampler,
lag-1–3 ban), each forced digit must avoid up to 6 neighbours'
values; naive post-hoc forcing creates lag repeats with
probability near 1 (order-of-magnitude survival ~10⁻³; CI measures
it over 2,000 trials). Real repeats: 0. So **naive post-hoc digit
editing of a finished ban-obeying grid is fingerprint-expensive
and effectively excluded** — unless the author also repaired
neighbours, at which point it stops being an edit and becomes
construction.

**Constructive embedding** (lookahead generator: forced positions
known in advance, the three preceding positions exclude the forced
value, ban holds everywhere): lag repeats 0 by construction, edits
0, digit-count tilt +2 on each of `9,0,4` against a mean of 52.5
and binomial sd ≈ 6.9 — undetectable in a single grid. The only
residue is a subtle conditional bias (digits just before an
extraction position avoid the forced value), which is unmeasurable
without knowing the extraction positions. **Construction is
fingerprint-silent at trivial cost**, which is why fingerprint
absence can never exclude author-built embedding — it only
excludes author-edited embedding. This matches agent 188/240's
process shape (script generates the pair stream, renderer colours
by letter class): a generator that knows the key can embed it
without leaving edit scars.

Grid-side grind equivalents for completeness: a grid seed whose
extraction naturally yields ten specified digits costs 10¹⁰
generations (33.2 bits) and six specified digits (the token's
`9,0,4` twice, letters matched by position choice) costs 10⁶ —
both dominated by just constructing the grid, so no author would
grind the grid either.

## 4. The `o`/`0` substitution

Three readings, priced differently:

- **`0` is a deliberate misspelling of `o`** ("spelling is incorrect
  on purpose", "not taking things at face value", BINGO reply to
  the lowercase question): token is `9vwo4` in the WIF, once
  (grindable or noticed) or as a count property. Consistent with
  all costs above.
- **`0` is literal and the "private key example" is not a WIF**
  (36 chars ≠ 51/52): the mask describes some other string — a
  fragment, a hex/decimal form, an illustrative example — where
  `0` is legal. Then grind prices in §2 do not apply to the mask
  at all, and mask positions carry no positional information.
- **`0` is literal in a WIF**: impossible, p = 0, author statement
  false at face value — which the author has effectively conceded.

Either surviving reading strips the mask of positional authority.
That is the downstream consequence other seats must respect:
mask-slot placements (head 6, middle 20, token at 31) are a
schematic the author drew, not a constraint the author paid to
satisfy, so searches may use them as a declared hypothesis family
but must not treat their null as surprising or their structure as
evidence.

## 5. Decision rules for the CI counts

- **WIF sample:** substring counts at lengths 1–3 and each-char
  frequencies should sit within Poisson noise of the printed
  expectations (length-3 expected ≈ 1.5, so 0–4 is unremarkable).
  A gross deviation would indict the uniform-interior model and
  force repricing §2 with position-dependent symbol probabilities;
  it would not rescue substring-twice (the gap is 10⁷×, not a
  modelling error). `mask_slot_double_hits` is expected 0.
- **Ban-stream edits:** if `lag_after_zero` is 0 or near 0 of
  2,000, naive post-hoc digit editing is excluded at that rate
  against the real zero. If it were instead large (>5%), the
  edit route reopens and §3's exclusion must be withdrawn.
- **Constructive streams:** `lag_after_zero` must equal n (by
  construction; a miss is a script bug, not a finding) and
  `edits_mean` must be 0. Digit-count means for `9,0,4` should sit
  ~2 above the ban-edit baseline means — the predicted silent tilt.
- **Letter edits:** `zero_break_trials` expected ≈ 0 of 2,000
  (26⁻⁴); `cycle_breaks_mean` ≈ 7.7. Available `V`/`W` slot counts
  (~20 each) are the position-choice escape hatch, printed so the
  exclusion is quoted with its scope.
- No CI outcome here moves the grind verdict: those prices are
  analytic, and the sample only validates the model they rest on.

## 6. What remains open

- Whether the real WIF contains `9vwo4` once, or the five chars
  twice each, is unknowable without the key; both are consistent
  with author cost. The count reading is the only "twice" that is.
- Constructive embedding is fingerprint-silent, so this seat
  cannot distinguish "grid built around the key" from "grid built
  around nothing" — it only removes the edited-grid and
  ground-key-twice branches. Extraction semantics (grey map) remain
  the blocking unknown, as in agent 240.
- If the author ever answers one question, "is the mask an example
  or the actual positions?" is worth more than any further
  simulation on this line.

## Candidates / hits

Oracle candidates checked: 0. Generated in CI: 12,000 synthetic
objects under the 20,000 cap (actual count printed by CI).
Hits: 0. Puzzle NOT SOLVED. CI verdict pending coordinator.
No commit or push from this seat.
