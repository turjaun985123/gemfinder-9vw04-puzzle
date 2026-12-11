# Agent 137 — Token-twice in output vs preimage: designability + filter maths update

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Analysis only: no script, no candidate constructed or printed, no
local run, no shared-file edit. Sources: `agents/ROSTER2.md`
(batch 14, seats 131–140), `experiments/batch-13/agent-130.md`
(batch-14 middle admission, caps, controls), batch 02 agent 017
(token-twice combinatorics), batch 07 agents 069–070 (mask-middle
shape; extraction-family token filter), batch 09 agents 081–082
(author-error catalogue), `PUZZLE.md` / `HINTS.md` (mask, token,
wallet chronology). All probabilities below are agent 017/070's
exact figures or arithmetic on them; nothing was recomputed by
running code.

## Question

Batch 14 tests the 36-char mask frame
`[6][9vw04][20-char middle][9vw04]` (agent 069 segmentation
6+5+20+5, token starts 6 and 31) as a preimage/passphrase and in
related lanes. This seat asks where "token twice" can coherently
live — in that preimage, in an extraction output, or in the final
52-char WIF — what it would have cost the author to put it there
(designability), and how the filter maths from agents 017/070 must
be updated so batch 14 does not score a constructed occurrence as
evidence or filter out the true candidate.

## 1. Three loci, three different events

"Token twice" is not one event. Conflating these loci is the main
error this seat exists to prevent:

| Locus | String | Token form possible | Who puts it there |
|---|---|---|---|
| (i) Preimage / frame | 36-char `[6][T][20][T]`, hashed to scalar | Literal `9vw04`, twice, at fixed positions 6 and 31; `0` and lowercase legal (not Base58) | Author, by construction, at key-generation time |
| (ii) Extraction output | 20-char middle (agent 130 Tier 1/2 middles), or longer extract | Only if the family can emit the type signature (agent 070: raw alternating, pair-take, fixed-skip, single-boundary block, sorted, letters-only-contiguous families cannot emit `9vwo4` even once; literal `9VW04` needs `DLLDD`) | Author, by designing the grid — but only within the family's type constraints |
| (iii) Final WIF (output) | 52-char Base58Check | Literal `9vw04` **impossible** (`0` ∉ Base58, P = 0 exactly, agent 017). Only a repaired form such as `9vwo4` (`0→o`), which contradicts the author's "not a 'o'" (batch 09 agent 081) | Nobody directly: either vanity search over keys, or chance |

Two consequences follow immediately:

- **(i) does not imply (iii), and (iii) does not imply (i).** A hash
  does not preserve substrings. If the frame is hashed, the WIF
  contains repaired-token-twice with the random probability
  P = 2.196e-15 (agent 017), independent of the two copies in the
  preimage. Demanding token-twice in *both* places is demanding
  two independent miracles; no author design satisfies both
  except by grinding preimages until the output also matches
  (~2^48.7 hashes, §2).
- **In batch 14, locus (i) is true by construction.** Seats
  131–136 insert the token into the frame; seat 139's M/G/N and
  shuffled controls get the same inserted tokens. Token presence
  in the frame therefore has pass rate 1, discrimination 0, and
  evidential weight exactly 0 (agent 070's `token_inserted` /
  provenance rule). It must never be reported as a filter pass,
  a control separation, or a lead. Only the oracle separates
  real middles from controls in this batch.

## 2. Designability: what each locus costs the author

Designability is a likelihood argument: a reading the author
could not plausibly have built is a reading to demote, however
well it fits the wording. Costs are expected trials to obtain the
property, from agent 017's exact probabilities
(trials = 1/P; bits = −log2 P). Wallet chronology matters:
the address was funded 2021-01-05 and spent from 2024-11-28,
23 days before the puzzle post (`PUZZLE.md`). So there are two
design moments — key generation (≤2021) and puzzle construction
(2024, author knows the key) — and they allow different things.

### 2.1 Forward design at key generation

| Design | Expected trials | Bits | Verdict |
|---|---|---|---|
| Preimage frame with literal token twice → hash → fund | 1 hash | 0 search | Trivially designable. Positions, `0`, lowercase, exact-twice all free. This is the only locus where every author statement ("appears as is", twice, flush-right second copy) is literally true at zero cost. |
| WIF substring `9vwo4` twice, anywhere | 4.554e14 key generations | 48.69 | Vanity grind. At a hypothetical 1e7 full key generations/sec (EC multiply + encode + check, far beyond a casual setup) that is ~1.4 years of continuous grinding; at 1e6/sec, ~14 years. Not credible for this author (batch 09: non-expert algorithm vocabulary) and pointless: the pattern is invisible until someone is told to look for a repaired token. |
| WIF substring twice at mask positions (starts 6 and 31) | 58^10 ≈ 4.31e17 | 58.58 | Dead. ~1,400 years at the same hypothetical rate. Also the second copy would sit partly in the checksum zone under right-flush alignments (agents 012/069), where characters are derived, not chosen. |
| WIF substring twice **and** each token char exactly twice (rest of WIF avoids all 5 chars) | ≈2^64 (58.58 + 42·log2(58/53) ≈ 64.0 bits, fixed positions) | ~64 | Dead, strictly worse than the row above. Note the author's two phrasings (substring in the mask, "all 5 appear 2 times" in words) jointly imply this strongest event if both are read on the WIF. |
| WIF each of 5 given chars exactly twice, anywhere, no contiguity | 10,589 | 13.37 | Easily designable by vanity search, and also the only WIF reading that is not absurd. But then the mask's contiguous blocks are pure illustration, the token order is arbitrary, and the `0` still needs repair to a char actually in the WIF. |
| WIF each char at least twice | 2,657 | 11.38 | Same, weaker. |
| Literal `9vw04` in WIF | ∞ | — | Impossible, P = 0. Any output reading needs a repair the author explicitly denied. |

### 2.2 Retrofit design at puzzle construction (2024, key already exists)

The author cannot change the 2021 key. What he can do in 2024 is
build artefacts (grid, token, mask) around a known secret:

- **Hash-preimage frame: not retro-designable.** Finding a
  36-char frame of the mask shape whose hash equals the existing
  scalar is a preimage search over the unknown head+middle; if
  head and middle are both free alphanumerics that is the
  26-char space agent 017 priced at ~152–155 bits. So the
  preimage reading (i) is coherent **only if the frame (or
  something equivalent) was the original key-generation input**
  — i.e. the 2021 wallet was a brainwallet-style derivation and
  the 2024 puzzle encodes its passphrase. That is a strong,
  falsifiable commitment of the batch-14 hypothesis, and it
  should be stated as such, not softened. (Batch 09 agent 081's
  survival argument — unswept since 2021, so not in published
  weak-brainwallet sets — cuts against a *guessable* passphrase,
  not against a structured frame whose middle must be extracted
  from the grid.)
- **Encoding frame / extraction output: retro-designable, with
  capacity and type limits.** If the 36-char string (or the
  20-char middle) *encodes* the known scalar/WIF by a reversible
  transform rather than hashing to it, the author can design the
  grid in 2024 to emit it, token copies included — subject to
  agent 070's family constraints (most raw families cannot emit
  the token signature at all) and agent 069's capacity bound
  (36 chars carry at most ~211 bits in Base58, ~186 in base36;
  the 26 non-token chars alone cannot carry a 256-bit scalar
  without the grid supplying the rest through the extraction
  rule itself). Token-twice in locus (ii) is therefore possible
  only for qualifying families (variable interleave/selector/
  walk, qualifying templates, pair-collapse arithmetic), and a
  claimed occurrence in a "cannot" family indicates a bug or an
  undeclared transform (agent 070 §3.1), in batch 14 as before.
- **Noticing post hoc:** substring-twice in the existing WIF
  (repaired) has probability 2.2e-15 — it did not happen by
  chance and was not noticed. Each-char-twice is different: a
  random 52-char WIF has many characters appearing ≥2 times, so
  an author *could* pick five such characters after the fact and
  call them the token — but the picked set could not contain
  `0`, and the mask's contiguous placement would be invented.
  Post-hoc selection also destroys the filter value: a token
  chosen because its chars repeat in this WIF will "pass" on
  this WIF by selection, with multiplicity equal to the number
  of 5-char subsets the author could have picked.

### 2.3 Ranking by designability

Assuming the author's token statements have a truth kernel
(batch 09: deliberate wrongness as signpost, loose algorithm
vocabulary), design cost ranks the loci:

1. **Preimage frame (i)** — zero search cost, all statements
   literal. Commitment: original derivation was passphrase-like.
2. **Each-char-twice in WIF (iii-weak)** — ~2^13.4 vanity trials
   or post-hoc selection; mask contiguity and `0` unexplained.
3. **Extraction-output token (ii)** — designable only in
   qualifying families; the frame's token copies are outside the
   middle, so this locus is not what the mask depicts.
4. **Substring-twice in WIF (iii-strong)** — 2^48.7 to 2^58.6
   trials plus a denied repair. Effectively excluded as design;
   as chance, P = 2.2e-15 excludes it as accident. Dead both ways.
5. **Illustrative mask, no locus** — remains viable throughout
   (agents 012/069/081): token twice is presentational, and
   batch 14 is then testing a shape the author never built.
   Designability cannot exclude this; only an oracle hit or
   exhaustive null within the frozen middle list (agent 130 §4)
   moves it.

Note what the token contributes in locus (i): **zero secret
bits.** It is public. The frame's entire unknown content is the
6-char head plus the 20-char middle, and if the middle is
grid-derived its secrecy is the extraction rule, not entropy.
Conversely, if the head were the only unknown (middle known via
grid), the residual search is at most 62^6 ≈ 5.7e10 for an
alphanumeric head — grind/rainbow-plausible, which is the only
reading under which the author's rainbow vocabulary has a
defined target space at all (cf. batch 09 agent 082 entry 4:
no hash target is published, so a table helps only against a
candidate space the solver enumerates, here head variants).

## 3. Filter maths update for batch 14

Agent 070's filter was written for extraction sweeps (core
N = 155,520). Batch 14 changes N, the locus, and the direction
of the risk: the danger is no longer only false promotion, it is
**false rejection of the true candidate by applying an output
filter to a preimage lane.** Updated numbers use agent 130's
per-seat cap N = 20,000 (controls counted separately, never
merged) and agent 017's uniform-Base58 probabilities for hashed
outputs.

### 3.1 Expected counts at batch-14 scale (hashed-output lane)

| Event in final WIF | P per candidate | E at N = 20,000 | Reading |
|---|---|---|---|
| Repaired substring ≥1 (T1) | 7.313e-8 | 0.00146 | Absence is expected; presence would be notable but is not predicted by the preimage hypothesis |
| Repaired substring ≥2 (T2) | 2.196e-15 | 4.4e-11 | Will not occur in batch 14; if it does, it is either the hit or a bug |
| Each token char exactly twice | 9.444e-5 | 1.89 | ~2 candidates per seat pass by chance; pass is chance-level, not a lead |
| Each token char at least twice | 3.764e-4 | 7.53 | Chance-level |
| Literal `9vw04` anywhere | 0 | 0 | A claimed occurrence is a bug, full stop |

Type-constrained extraction outputs keep agent 070's numbers
(e.g. T1 chance-level at core sweep, T2-ind decisive); batch 14
middles are mostly letter-takes (agent 130 Tier 1), for which
the full token cannot occur in the middle at all (no digits),
and `vwo`-trigram-twice remains non-decisive (E = 0.57 at core
N, agent 070) and must not be reported as token-twice.

### 3.2 False-rejection rates (the update that matters)

If a seat filters hashed-frame candidates by a WIF-output token
event before oracle-checking, and the preimage hypothesis is
true, the true candidate is discarded with probability:

- substring-twice filter: 1 − 2.2e-15 ≈ **1** (certain loss);
- substring-once filter: 1 − 7.3e-8 ≈ **1**;
- each-char-exactly-twice filter: 1 − 9.44e-5 ≈ **0.99991**;
- each-char-at-least-twice filter: ≈ 0.99962.

So **no token event on the output may gate, rank-down, or
truncate batch-14 oracle checks.** Agent 070's rule that the
filter "ranks/prioritises; it does not veto oracle checks within
budget" is strengthened here to: in the preimage lane the output
token filter carries no information about correctness at all,
because the hypothesis itself predicts its absence. The same
applies in reverse to seat 134/138-style literal-WIF lanes: a
frame candidate that fails to contain the token in the WIF has
not failed the preimage hypothesis, and one that contains it has
not passed anything.

### 3.3 Where a token filter is still meaningful in batch 14

Exactly one place: the **exact-twice reading applied to the
frame itself.** The inserted tokens already give each of
`9,v,w,0,4` exactly two occurrences in the 36-char frame. So
"all 5 appear 2 times" read exactly on locus (i) is equivalent
to: **head (6) + middle (20) contain none of `9,v,w,0,4`**
(case convention to be declared: grid middles are uppercase, so
`V`/`W` count only under case-folding; digits `9,0,4` count
as-is). This is a real, falsifiable prediction of the
exact-reading preimage hypothesis, and it is the correct form
for seat 133's each-char-twice filter — applied to head+middle
as an *avoidance* test, not as a search for token copies inside
the middle (letter middles cannot contain the token; digit
middles cannot contain `v,w`).

Chance pass rates for the avoidance test, for calibration
(approximate, uniform models): 26 alphanumeric chars avoiding 5
specified chars: (57/62)^26 ≈ 0.11. A 20-letter uppercase middle
avoiding `V,W` under case-folding: (24/26)^20 ≈ 0.20. So the
avoidance filter thins a candidate stream by only ~2.2–3.2 bits:
useful for ordering within budget, decisive for nothing, and —
critically — it must be reported as a *prediction test*, not
applied as a hard gate, because the at-least-twice / substring
reading of the author's words predicts no avoidance at all.
If real middles (agent 130 Tier 1) systematically violate
avoidance while controls do not, that kills the exact reading,
not the preimage lane; if they satisfy it at rates far above
0.11–0.20 while controls sit at chance, that is genuine
(≈2–3 bit) support for the exact reading. Either way the
comparison is real-vs-control rates (seat 139), never the raw
pass count, since inserted tokens make every frame "pass"
token-twice itself.

A third token copy inside head+middle, or any extra token char
beyond the avoidance question, is under the exact reading a
violation and under the substring reading an unremarkable extra;
its chance rate in a 20-char middle is negligible for the full
substring (16 windows; even type-constrained
p_w = 5.69e-7 gives E ≈ 9e-6 per candidate, agent 070), so a
genuine in-middle copy in a qualifying family would be a lead
under locus (ii) — scored by agent 070's provenance rules,
with tiling/mirror-linked copies downgraded to T1.

### 3.4 Multiplicity accounting, updated

- N for batch 14 is per-seat generated candidates after agent
  130's dedupe (against each other and seat 092's spent frames),
  capped at 20,000; head-rule variants (seat 132), hash variants
  (131), placements (134), passphrase forms (135), and decoding
  lanes (136) each multiply N and must be summed into E for any
  chance claim, per agent 070's union rule. Ten seats at cap is
  N ≤ 200,000 generated before dedupe — still far below the
  T2 break-even (E = 0.01 at N ≈ 3.3e7 type-constrained,
  agent 070; far higher uniform-Base58), so a genuine
  provenance-independent T2 anywhere in batch 14 remains
  decisive, and each-char-twice passes (E ≈ 19 across ten seats
  at cap) remain chance.
- Controls (seat 139) are expected to pass frame token-twice at
  rate 1 and avoidance at the chance rates above. A control
  "passing token-twice" is the design working, not a null-model
  failure; a control passing *avoidance* far above chance, or
  real middles separating from controls on avoidance, is the
  only token-related separation signal available in this batch.

## Candidates checked

0. No candidate was constructed, scored, or oracle-checked in
this seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Token-twice is designable at zero cost in exactly one locus —
the preimage frame, where `9vw04` can appear literally, twice,
at the mask positions — and that locus commits the puzzle to an
original passphrase-style derivation, because a hash preimage of
the 2021 key cannot be retro-designed in 2024. In the final WIF
the literal token is impossible and the repaired substring-twice
would cost ~2^48.7 vanity trials (2^58.6 at mask positions),
excluding it as both design and accident; only each-char-twice
(~2^13.4 trials, or post-hoc selection) survives as an output
reading, at the price of the mask's contiguity and the `0`.
Extraction-output token copies are possible only in agent 070's
qualifying families and are not what the mask depicts. For
batch 14 the filter maths therefore invert: inserted frame
tokens score 0 and separate nothing (controls pass too);
output token events must not gate or rank preimage-lane
candidates, since the hypothesis predicts their absence and
filtering on them discards the true candidate with probability
≈1; expected chance passes at the 20,000 cap are T2 ≈ 4.4e-11,
T1 ≈ 0.0015, each-char-exactly-twice ≈ 1.9. The one live token
test in this batch is exact-twice-as-avoidance: head+middle
containing none of `9,v,w,0,4`, chance pass ≈0.11–0.20
depending on charset/case convention, judged real-vs-control
and never as a hard gate.

## Next

1. Seats 131–136: declare locus per lane in the seat file;
   never score inserted frame tokens; never filter or truncate
   by any token event in the hashed WIF output (§3.2).
2. Seat 133: implement each-char-twice as the head+middle
   avoidance test (§3.3) with declared case convention; report
   real and control pass rates against the 0.11/0.20 chance
   baselines; do not gate oracle checks on it.
3. Seat 139: expect controls to pass frame token-twice at
   rate 1; separation, if any, is on avoidance rate and oracle
   only. A control T2-ind in an extraction lane still indicts
   that lane's null (agent 070), unchanged.
4. Seat 140 synthesis: carry the designability commitment
   explicitly — a batch-14 null within agent 130's frozen
   middles kills "frame-as-original-preimage with these
   middles/heads/hashes", not every preimage reading; a hit
   would retroactively prove the 2021 derivation was
   passphrase-structured. The illustrative-mask reading (agent
   081) remains the standing alternative either way.
