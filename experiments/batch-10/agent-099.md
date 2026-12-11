# Agent 099/100 — Final report draft: solved or not, and the remaining gap

Seat 099, batch 10 (final). Synthesis of `PUZZLE.md` and the batch
01–09 READMEs only. No new candidates generated, no local runs, no keys.

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Programme total to date: **259,274 oracle-checked candidates, hits 0**
(batch 08, CI run 48824235205, commit 3fe98fe, GREEN), plus 5,320
shuffled-control checks and 14,869 HASH160-relation checks, also hits 0.
Batches 01–07 and 09 checked 0 candidates each; they were analysis and
pre-registration.

## Hypothesis

The puzzle is **not solved, and as literally stated it cannot be**:
no WIF contains `0`, no WIF is 36 characters, the all-uppercase grid
does not directly yield the lowercase `v,w` of `9vw04`, and
baby-step giant-step / rainbow tables are not "no software, just your
Brian" (batch 09, agent 081). At least one author statement is
non-literal — the author says so himself ("not taking things at face
value", "the spelling is incorrect on purpose", "even if technically
not 'correct'"). As *intended*, solvability is unproven: every
concrete mechanism the programme could specify exactly enough to test
has been tested and has missed, and the one mechanism the author most
recently pointed at — the grey numbers as a selection-and-order map —
has not yet been specified exactly enough to be either confirmed or
exhausted.

## Method

Read `PUZZLE.md` (post, grid, token, on-chain facts, hint themes,
four stated contradictions) and the coordinator syntheses of batches
01–09, and consolidated them into: (1) the exact remaining gap,
(2) a ranked hypothesis list with the evidence for and against each,
(3) a negative census of everything closed, and (4) the evidence that
would change the verdict. No candidate generation, no oracle checks,
no other files touched.

## Evidence

### The exact remaining gap — the single blocking unknown

**The blocking unknown is the extraction function: the exact,
deterministic rule that turns the published material (grid, post,
token, grey digits) into a specific string or scalar constraint.**
Everything downstream of that rule is already solved engineering, and
everything upstream of it is already transcribed and pinned:

- The grid is exact: 21×50, zero uncertain characters, multi-agent
  agreement, pinned in `data/grid.txt` with CI tests (batch 01).
- The oracle is exact: any candidate scalar can be checked offline
  against the exposed public key / address (`PUZZLE.md`), and batch 08
  proved the checking pipeline end-to-end in CI at 259,274 candidates.
- The finishing tools are ready but starved: BSGS/kangaroo need
  roughly ≥176–192 bits of contiguous scalar constraint (residual
  ≤2^64 classic BSGS, ≤2^80 kangaroo; pre-registered rule: run at
  width ≤2^90, do not run above 2^110 — batch 05). The token, even
  read as appearing twice in the WIF, supplies only 48.7 bits
  (each-character-twice: 13.4 bits — batch 02). No interval has been
  published or derived, and the public key itself is a generic
  full-order point with no subgroup or vanity shortcut (batch 09,
  agent 088).
- The author's latest falsifiable hint (2026-12-11) names the shape
  of the extraction — grey numbers are a map: "which characters to
  take, and in what order" — but not its parameters: **which pool of
  characters the map selects from, what each grey digit means as a
  selection instruction, and what encoding (36-char preimage hashed?
  WIF fragment? scalar?) the selected characters then undergo.**
  Those three sub-choices are one unknown, not three: no tested
  combination of them has produced WIF-shaped output, token fragments
  above 2-character noise, or any separation from M/G/N and shuffled
  controls (batches 06–08). Until that one function is pinned down,
  there is nothing well-defined left to brute-force: the search space
  of *plausible rules* is unbounded, while every *specified* rule so
  far is dead.

That is the whole gap. It is not compute, not transcription, not the
oracle, and not a missing hint theme — it is one unspecified function
between the grey map and a checkable candidate.

### Ranked hypotheses

**1. Grey map selects/orders 20 characters that form the middle of a
36-character preimage or passphrase, hashed to the key.**
For: the mask `******9vw04********************9vw04` has a middle run
of exactly 20, and there are exactly 20 grey digits
(`10219675314392290314`); 52 never emerges naturally from 20 digits,
so a hash step is the only principled 20→key route (batch 07); it
fits the brainwallet/rainbow-table hint cluster (rainbow tables crack
hashed passwords — batch 04) and the "so so close" remark two days
before the grey-map correction, i.e. right ingredients, grey digits
misused as shifts (batch 09, agent 090). Against: the pool, the
selection semantics, and the hash construction are all unspecified;
the preimage-36 shapes actually enumerated in CI (9,216 checked,
batch 08 seat 075) missed; grey is not special versus M/G/N controls
under any batch-06 mechanism (batch 07). Status: **best structural
fit, zero positive evidence.**

**2. Grey map selects/orders characters into a WIF fragment, finished
by BSGS/kangaroo.**
For: placement maths allows a 36-char fragment only as a prefix
(union-BSGS ≈2^27.9) and a 40-char fragment at any scalar-zone
placement; a 20-char fragment is dead everywhere (batch 07). It is
the only reading under which the Shanks/BSGS hints do real work.
Against: all nine direct grey-map mechanisms (batch 06) and the
author-plausibility-ranked mechanisms A–D including next-matching-
digit scan (batches 07–08, 486 checked, `literal_valid 0`) produced
nothing WIF-shaped and no token bigrams; the token's best repair
`9vwo4` (0→lowercase o, the only one-glyph Base58-valid fix — batch
02) has never appeared in any extracted output. Status: **mechanism
space tested so far exhausted; untested variants are unconstrained
invention.**

**3. Brainwallet: a passphrase from post/grid vocabulary, hashed;
`9vw04`/`9vwo4` and each-character-twice as filters.**
For: coherent vocabulary (Brian/rainbow/hit misspellings are
one-edit puns flagging the hint themes — batch 02); "every word is a
clue" reads as passphrase material (batch 03); survival un-swept
since 2021 only rules out *published* weak sets (batch 04). Against:
no hash target is published, so a literal rainbow-table lookup is
formally dead (batch 04); 852 unique brainwallet candidates and 232
hash constructions checked in CI, hits 0 (batch 08); a hash scalar
supplies no interval, so BSGS would be decoration. Status:
**enumerated lists closed; the hypothesis survives only as
hypothesis 1 with the passphrase supplied by the grey map.**

**4. The grid digit stream itself encodes the scalar or a bounded
interval (skip cipher, position/A1Z26 decodings), finished by BSGS.**
For: the digit layer is decisively structured — no equal digits at
lags 1–3 (0 vs ~52 expected each), steps dominated by ±3/±4, +1
nearly absent (6 vs −1:28), letter P restricted to digits {0,1,6,7,8}
— and skip parameters N=20 (1050/20→52) and N=25 are arithmetically
suggestive (batches 01, 03, 05). Against: no deterministic step, LCG,
or recurrence fits (best 15–18% = overfit chance); no simulated
generator reproduces the fingerprint (24–31 metrics in the extreme
tail for every sampler — batch 08 seat 076); 11,848 position-stream
decodings checked, hits 0; grid digits as BSGS endpoints give
intervals tiny-anchored or infeasibly wide (batch 05). Status:
**structure real, generator and encoding unknown; no interval, so
BSGS cannot start.**

**5. Token-in-WIF as the main constraint over some other generation
process.** For: author insists `9vw04` appears "as is", twice, and
answered the lowercase objection with a BINGO GIF (batch 02).
Against: literally impossible in Base58; as a filter it is worth at
most 48.7 bits against a ≥176-bit requirement, leaving ≥197 bits
unconstrained on its own. Status: **a filter at best, never a solve;
only useful bolted onto hypotheses 1–2.**

Dead, not ranked: literal rainbow-table lookup (no target hash);
literal `9vw04` in grid/address/WIF; mirror readings of the token
(`0` is mirror-invariant); colour as an information channel (pure
function of letter, 525/525); prose acrostics/first-last letters/
every-Nth word or letter (permutation null beats the real post);
metadata/EXIF/LSB stego in the re-encoded assets; token as a number;
alternative Shanks (Tonelli/SQUFOF — author disambiguated to BSGS);
{G,M,N,O} in the handle (rename postdates the puzzle — batch 09,
agent 085); status-ID/date seeds (snowflake-assigned at posting).

### Negative census summary

Analysis closures (0 candidates each, batches 01–07, 09): grid
transcription exact; letter layer is one fixed 26-cycle
`TUVWYZROBMJKHLXQNPACDEFGIS` carrying phase only; colour carries zero
extra bits; image is a deliberate 21×50, not a crop; mask is
illustrative, not coordinates (right-flush lands in the checksum
zone); prose channels dead under controls; literal rainbow lookup
formally impossible; BSGS blocked for want of an interval; nine
direct grey-map mechanisms dead; grey not special versus M/G/N
controls; grey map on post/address/token dead; colour→case dead;
token structurally unreachable in grey-20/special-80 pair-collapse
and absent as trigrams in all-525; "close" remarks are unaccompanied
author assertions with no disclosed method (batch 09, agents
083–084, 090); wallet is a lone deliberately-kept single key leaking
nothing usable (agent 087).

Oracle closures (batch 08, CI GREEN, hits 0 throughout):

| Family | Checked |
|---|---:|
| Brainwallet lists (agents 032+049) | 852 unique |
| Hash constructions (agent 033) | 232 |
| Trivial scalars (agent 048) | 2,095 unique |
| Grey-map mechanisms A–D + controls | 486 |
| Grey-map v2 preimage-36 shapes | 9,216 |
| Colour-sequence joint maps | 5,320 |
| Letter-position/A1Z26 decodings | 11,848 |
| Dates/ids/obvious + small scalars [1, 200000] | 229,225 |
| **Total oracle-checked** | **259,274** |

Plus 5,320 shuffled-control and 14,869 HASH160-relation checks
(best prefix 2 bytes = chance), hits 0. Every family above is closed
by exhaustion of its stated enumeration — not by sampling.

### What evidence would change the verdict

In descending order of decisiveness:

1. **A candidate that passes the oracle** (scalar whose public key /
   address matches). This is the only evidence that changes
   NOT SOLVED to SOLVED, and per programme law it stops the line
   immediately; the hitting key itself is never committed.
2. **Author specification of any one parameter of the extraction
   function** — the pool the grey map selects from, the per-digit
   selection semantics, the hash/encoding applied to the output, or a
   scalar interval of width ≤2^90. Any one of these converts an
   unbounded rule-search into a finite, pre-registerable enumeration.
3. **A pre-registered extraction that beats its controls**: grey
   output separating from M/G/N and shuffled-grey through the
   identical pipeline (batch 06 scoring design), producing WIF-shaped
   output or token fragments above the multiplicity-corrected noise
   floor. That would promote hypothesis 1 or 2 from structural fit
   to evidenced mechanism even before a hit.
4. **Disclosure of what a "close" solver actually did** (the gated
   community and X replies have not yielded this — batch 09), or a
   digit-stream generator that reproduces the measured fingerprint
   (lag-equality absence, +1 suppression, P-arc) — either would
   re-aim the search at a specific, testable rule.
5. Funds moving on-chain would prove *someone* solved it, but would
   say nothing about the method and would not change this programme's
   verdict on its own work.

Absent one of 1–4, further candidate lists only enlarge the negative
census; they cannot change the verdict, because the unknown is the
rule, not the enumeration.

## Verdict

**NOT SOLVED.** Hits 0 across 259,274 oracle-checked candidates (plus
20,189 control/HASH160 checks). As literally stated the puzzle is
impossible; as intended it is unproven, with the burden exactly where
batch 09 left it: on extraction. The single blocking unknown is the
grey-map extraction function — pool, per-digit selection semantics,
and output encoding as one unspecified rule. Hypothesis 1 (grey map →
20-char middle of a 36-char preimage, hashed) is the best structural
fit and has zero positive evidence; every fully specified mechanism
tested in 100 seats is dead or closed by exhaustion.

## Next step

Freeze the programme at 100 seats with this census as the record; do
not generate further candidate families speculatively. Any continuation
starts from evidence item 2, 3, or 4 above — an author parameter, a
control-beating extraction, or a disclosed near-miss method — is
pre-registered with its controls and multiplicity correction before
any CI run, and checks candidates only in CI with counts/hits-only
output. The one question worth putting to the author, if a channel
opens, is the blocking unknown itself: *the grey numbers tell us
which characters to take and in what order — from what set of
characters?*
