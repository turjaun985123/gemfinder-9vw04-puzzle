# Agent 348 — Skip-cipher N sourcing: hint-derived candidates, priors, no sweep

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Design/sourcing seat
only: no extraction run, no script, no local grind, no author contact,
no shared-file edit, no commit from this seat. Roster:
`agents/ROSTER4.md` Batch 35, seat 348 ("Skip-cipher N sourcing:
hint-derived N candidates with priors, no N sweep").

## 0. Verdict up front

**No N has ever been sourced from author text, and this seat does not
change that.** The single skip record (2026-03-01, `HINTS.md`:
"Every Nth character has something to say there could be a fixed
interval skip cipher hidden in the sequence") is hedged ("could be")
and fills none of seat 306 §3.3's slots: sequence, traversal, N,
output mapping are all unspecified. What can be done honestly is to
freeze, *before any run*, the small set of N values that an author
could plausibly have taken from a constant already present in the
hint text or artefact, price each with a prior and a multiplicity
charge, and pre-register the only test those candidates would be
allowed to enter. That is this seat's whole product. **No candidate
below is endorsed for a run today**: seat 252 showed skip-native
construction is strained-to-dead in every natural encoding except
digit-pair (which is self-revealing by design), and seat 157 already
swept mirror+skip N = 2..52 at canonical/exhaustive offsets. A run of
§5 is justified only by a named trigger (breakdown statement filling
seat 306 §3.3 slots, or a bar-passing separation elsewhere), never by
this list existing.

## 1. Prior state (dedupe; nothing here is new coverage)

| Seat | What it did | Standing consequence for 348 |
|---|---|---|
| Batch-03 README | Noted N = 20 (1050/20 → 52), 25, 21, 26 as "strongest skip parameters", explicitly post-hoc length arithmetic, "pre-register before use" | These four N were selected *because they fit target lengths*. Any sourcing story found for them now is post-hoc and must be discounted (§3), not treated as independent confirmation |
| 124 (batch-13) | Grey-digit skip-k-then-take scan (variable k, not fixed N) | Different family; no fixed-N coverage claimed or duplicated |
| 157 (batch-16) | Mirror+skip: Tier A N = 2..12 all offsets, Tier B N = 13..52 offsets {0, N−1}, 10 mirrored sequences, 1,570 extracts, identity transform | Forward (unmirrored) skip deliberately excluded there; transformed extracts and char-level variants declared open. A §5 run must dedupe against 157's mirrored cells — re-running them is zero coverage |
| 252 (batch-26) | Skip-native construction simulation: literal extraction cannot yield a WIF (lowercase/`0`/type/cycle constraints, grind cost 10^13–10^92); pair A–F dead by exact letter cycle; digit-pair (every 5th digit, pairs 00–57) the only live encoding, self-revealing via invalid-pair seam (true offset ≈ 0 invalid vs control mean 21.8) | The lane prior is low and the only discriminating statistic known is the digit-pair seam. §5's endpoint is built on it; a Base58-clean passer alone is non-signal (seat 306 §3.3) |
| 306 (batch-31) | Skip operational iff sequence + traversal + N (value or derivation; length-fit ≠ sourcing) + output mapping are stated; sweeping neighbouring variants needs its own pre-registration "(seat 348 entry gate)" | This seat is that gate: §2–§5 are the pre-registration. Neighbour N (±1, multiples, divisors) are **not** admitted by proximity |

## 2. Sourcing rule (frozen)

An N is admitted to §3 iff **all** of:

1. **Constant present verbatim** in `HINTS.md`, `PUZZLE.md`, the
   original post, the mask example, or a grid dimension — quoted in
   the table, not paraphrased into existence.
2. **Zero or one derivation step**: the constant *is* N, or one
   named arithmetic step (e.g. pairs-per-row = 50/2) reaches it.
   Two-step chains (date → digit-sum → N, token letters → alphabet
   positions → sum, etc.) are excluded: each extra step multiplies
   the sourcing pool and destroys the prior.
3. **N ≥ 2.** N = 1 ("1 person was really close", 2026-11-21) is
   degenerate (take everything = no cipher) and N = 0 (token digit)
   is not an interval; both recorded here as excluded, not silently
   dropped.
4. **Temporally possible as construction**: constants from posts
   after 2024-12-21 can only be *hint-encoding* choices (author
   picking a later hint to encode an earlier N), never construction
   inputs. They are admitted only with that flag and a discounted
   prior. The skip hint's own date (2026-03-01) is the extreme case:
   the author could in principle have posted on the 1st/3rd month to
   encode N, but nothing in the record suggests date-encoding, and
   14 months of other hints use no such device.

Explicitly **excluded** as unsourced, however tempting: N chosen
because 1050/N or 525/N lands near 52/51/36/20 (batch-03 arithmetic —
that is fitting, not sourcing; where such an N also has a §2 source
it appears in §3 with the post-hoc discount, §3.1); rainbow colour
count 7 (never stated by the author); alphabet positions of `v`/`w`
(22/23 — two-step, and the grid has no lowercase); `$2,000` / `100%`
/ prize-sats digit fragments (arbitrary substring choice = unbounded
pool); status-ID or timestamp fragments (assigned by the platform,
batch-03); grey-digit values themselves as fixed N (that is seat
124's variable-k family, not fixed interval).

## 3. Candidate table: source, prior, multiplicity charge

Priors are **judgement priors, labelled as such**, conditional on the
fixed-interval skip lane being real at all (itself low after seat 252;
this seat prices no lane-level Δ and moves no direction weights).
They sum to 75%, leaving a **25% residual for "N unsourced / not in
this table"** — the honest mass, since the author never named a
derivation and most puzzle authors who hide an interval hide it in
the artefact's geometry or not at all. Yield = extracts available
from the 1,050-char grid / 525-digit stream at canonical offset,
arithmetic only (no extraction performed): it decides whether N could
even in principle yield WIF-length material (≥52 chars / ≥104 digits
for 52 digit-pairs) or only a fragment/passphrase.

| N | Source constant (verbatim, location) | Steps | Yield chars/digits | Prior % | Charge note |
|---|---|---|---|---|---|
| 5 | "All **5** of these numbers and letters" (2025-01-02); token `9vw04` length 5; five grid colours (`PUZZLE.md`) | 0 | 210 / 105 | 12 | Three independent constants coincide; also seat 252's digit-pair step (525/5 = 105 digits ≈ 52 pairs) — but that fit was known before this sourcing, discount applied in prior, not double-counted as evidence |
| 2 | "appear **2** times in the private key example" (2025-01-02); 0.02 BTC (original post) | 0 | 525 / 263 | 8 | Smallest non-degenerate interval; by-eye plausible ("just your Brian"); yield far exceeds WIF length, so output mapping needs a truncation rule the author never gave |
| 9 | Token first digit `**9**vw04` (original post) | 0 | 117 / 59 | 6 | Token digits are the most author-salient numbers in the artefact; digit-stream yield 59 < 104, fragment-only in digit-pair encoding |
| 4 | Token last digit `9vw0**4**` (original post) | 0 | 263 / 132 | 5 | As N = 9, weaker position (trailing digit less salient than leading) |
| 20 | Mask middle run: `******9vw04` + **20** `*` + `9vw04` (2025-01-02, 36-char example) | 0 (count) | 53 / 27 | 8 | **Post-hoc discount**: batch-03 selected 20 for 1050/20 → 52 before this source was noted; prior already halved for that. Hint-era constant (2025-01-02), construction-possible only if mask predates post — unknown |
| 21 | **21** visible rows (`PUZZLE.md` grid); posted 2024-12-**21** | 0 | 50 / 25 | 7 | **Post-hoc discount** (batch-03). Char yield 50 < 52: cannot yield a full WIF literally; fragment/passphrase only. Row-count sourcing is geometrically natural for a grid author |
| 25 | **25** pairs per row (50 chars ÷ 2, `PUZZLE.md`) | 1 | 42 / 21 | 7 | **Post-hoc discount** (batch-03: 525/25 = 21). Column-stride reading (every 25th pair = same column, next row) is the most "designed" geometry in the table |
| 26 | Letters run through all **26** in fixed order (`PUZZLE.md`) | 0 | 41 / 21 | 6 | **Post-hoc discount** (batch-03). Cycle-length stride keeps extracted letters in fixed cycle positions — seat 252's cycle argument makes literal yield near-impossible; fragment only |
| 50 | **50** characters per row (`PUZZLE.md`) | 0 | 21 / 11 | 4 | Pure column extraction on chars; yield 21 ≈ mask-middle length, fragment only |
| 36 | **36**-char mask example length (2025-01-02) | 0 | 30 / 15 | 4 | Hint-era constant; author using his own mask length as interval is plausible but the mask itself contradicts WIF length (seat 341's lane), so the constant's meaning is contested |
| 6 | Mask leading run `******` = **6** stars before first `9vw04` | 0 (count) | 175 / 88 | 3 | Counting stars is a solver-side act the author may never have intended as a constant; admitted, low prior |
| 12 | Posted 2024-**12**-21 (month) | 0 | 88 / 44 | 2 | Date constants are platform-stamped, not chosen freely; author would have had to time the post to encode N — no evidence of date-encoding anywhere in 31 hint records |
| 3 | Chain diagram **R1–R3** (2026-12-08); skip hint 2026-**03**-01 | 0 | 350 / 175 | 2 | Both sources are late hint-era (2026); hint-encoding only per §2 rule 4, heavily discounted. Admitted so a future breakdown mentioning "three" dedupes against a priced row, not a fresh invention |
| 42 | Address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` length **42** (`PUZZLE.md`) | 0 (count) | 25 / 13 | 1 | Address is author-chosen (old wallet, 2021) but its length is a format constant, not an author choice; near-zero authorial signal. Floor of the table |

Excluded-but-recorded: N = 1, 0 (degenerate, §2 rule 3); N = 7, 22,
23, and all substring/date-sum constructions (§2). If a future author
statement names any excluded value, it enters as *author-sourced*
(seat 306 §3.3(c)) and this table's priors are void for it — author
sourcing outranks this seat entirely.

### 3.1 Multiplicity charge (the price of this table existing)

The sourcing pool is the real denominator. §2's rules were applied to
every numeric constant in `HINTS.md` + `PUZZLE.md` + grid geometry:
roughly **30 salient constants** survive rule 1, of which 14 distinct
N values survive rules 2–4 (several constants collide on 2, 5, 21).
So even before any extraction, "some constant in the artefact equals
the true N" is a ~14-way claim, and four of the 14 (20, 21, 25, 26)
were **pre-selected by length-fit in batch-03** — their presence in
the table is not independent evidence for the lane, and their priors
above already carry that discount. Any test in §5 is therefore
charged for the full family it actually runs (§5.3), and a separation
found at one N must clear a family-wise bar across all 14, not a
per-N bar. Seat 349 (batch-wide multiplicity audit) should carry
**14** as this seat's candidate count and **~30** as the sourcing-pool
size; no smaller number is honest.

## 4. What this seat does not claim

- No N above is more likely than not; the top candidate (5) holds
  12% conditional on a lane seat 252 already strained. Unconditional
  probability that any single row is the mechanism is small, and this
  seat assigns no number to it (lane prior is seat 349/350 business).
- Sourcing ≠ mechanism: even if the author took N from a constant,
  sequence/traversal/output (seat 306 §3.3 a, b, d) remain
  unspecified, and seat 252's encoding constraints still bind.
- Nothing here reopens grey-as-map, rainbow, or BSGS lanes, and no
  direction weight (K/P/N) moves: LR = 1, design only.

## 5. Pre-registered test design (only if a trigger fires; cap frozen)

**Trigger gate (all required):** (i) an author statement filling at
least seat 306 §3.3(c) (N or its derivation) or (a)+(d), **or** a
bar-passing separation from another seat naming fixed-interval
extraction; (ii) dedupe against seat 157's mirrored cells and any
censused extracts/tiers (duplicates = zero coverage, removed before
counting); (iii) coordinator approval recorded. Absent a trigger,
this design sits unused — that is the expected outcome.

### 5.1 Frozen extraction family

- **Sequences (2, no others):** S1 = grid characters row-major
  (1,050); S2 = grid digits row-major (525), read as consecutive
  digit-pairs (seat 252's only live encoding). Letters-only,
  pairs-as-units, column-major, and mirrored variants are **out**:
  mirrored is seat 157's closed territory, the rest would be a new
  enumeration needing its own seat.
- **N values:** exactly the 14 in §3. No neighbours, no ±1, no
  multiples/divisors, no "while we're here" sweep — that is the
  roster's "no N sweep" made operational.
- **Offsets:** canonical two only, {0, N−1} ("take the 1st, then
  every Nth" / "take the Nth, 2Nth, …", seat 157 Tier-B convention).
  Exhaustive offsets would multiply the family by up to 50× and are
  refused at this prior level.
- **Semantics:** take every Nth (stride N). Skip-N-then-take
  (stride N+1) is a different family, not a variant to add post-hoc.
- **Family size (real):** 14 N × 2 offsets × 2 sequences = **56
  extracts**, minus deduped duplicates vs seat 157/census.

### 5.2 Controls (mandatory, matched, run first or blind)

Identical extraction (same N set, offsets, sequences, statistic) on
four control streams, **224 control extracts**:

- **M / G / N controls:** digit stream rebuilt from the blue `M`,
  blue `G`, and lavender `N` pair classes respectively (the
  programme's standard colour-class negative controls), tiled/
  truncated to 525 digits by a rule frozen in the run seat before
  seeing real-stream output; S1 control = same tiling on characters.
  These preserve author-artefact statistics while destroying any
  planted fixed-interval alignment in the full stream.
- **Shuffled control:** digits permuted within the real grid
  (letter cycle held fixed, preserving seat 252's cycle constraint),
  ≥ 20 independent shuffles, seeds recorded; statistic distribution
  from shuffles is the null.

A real-stream result counts only against **both** nulls. If controls
cannot be built matched (e.g. a colour class too small to tile
without repetition artefacts), the run does not proceed with fewer
controls — it returns to design. Controls are not optional garnish;
seat 157's family-1 had none and its null is correspondingly weaker,
which this design exists to not repeat.

### 5.3 Endpoint, bar, and cap

- **Primary endpoint (S2 only):** invalid-pair count (pairs > 57)
  over the first 52 extracted pairs (or all pairs if yield < 52,
  with yield stated). Seat 252: true planted offset ≈ 0 invalid,
  control mean ≈ 21.8. **Bar:** real extract invalid ≤ 2 **and**
  below the minimum of all 224 control extracts **and** below the
  1/280 family-wise quantile of the shuffled null (56 real + 224
  control = 280 charged tests; per-test α ≈ 0.0036 for family-wise
  0.05 Bonferroni — stated so a marginal "best of 56" cannot be
  dressed as signal).
- **Secondary (S1, descriptive only):** Base58-clean length and
  lowercase/`0`/`I`/`O` violation count. By pre-registration
  (seat 306 §3.3) a Base58-clean S1 passer alone is **non-signal**
  and earns no oracle check, no Δ, no follow-up.
- **Oracle checks: cap 0** in this design. Even a bar-passing S2
  seam yields at most a fragment source routed through dedupe +
  seat-220 tier pricing and a separately approved bounded follow-up;
  it does not authorise constructing/checking candidate keys in the
  same run. (LAW: a hitting WIF/privkey is never printed/committed —
  moot here, since nothing is checked.)
- **Hard cap if ever run:** ≤ 56 real + ≤ 224 control extracts,
  ≤ 20 shuffles, one CI run, counts-only reporting (extracts,
  invalid counts, control minima — no extracted strings printed).
  Exceeding any number voids the pre-registration and the result,
  whatever it shows.
- **Null reading, fixed in advance:** no bar-passer ⇒ the §3 table
  as a family is closed at canonical offsets on S1/S2 (residual 25%
  "unsourced N" and non-canonical offsets remain formally open and
  earn no credit); it does not close skip-over-other-sequences,
  passphrase-yield, or author-sourced N arriving later.

## 6. Routing

- Seat 349: carry candidate count **14**, sourcing pool **~30**,
  charged family **280** (§5.3), priors as judgement-labelled.
- Seat 350: lane verdict input = "N unsourced; 14 priced candidates
  frozen behind a trigger gate; no run authorised by this seat".
- If the breakdown (Batch 31 intake) names an N or derivation:
  seat 306 §3.4 routing applies, this table is superseded for that
  value, and §5's cap still binds any follow-up.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. No extraction run; yields in
§3 are arithmetic on published dimensions only.
