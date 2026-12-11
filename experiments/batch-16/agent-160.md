# Agent 160 — Mirror synthesis: hint support, controls, pre-registered batch-16 reading

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no candidate constructed or printed, no
local run. Sources: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER2.md` (batch 16 = seats 151–160),
`sources/gemfinderofx-2026-12-11.md`, agent-130 (scan coverage),
agent-140 (mask-middle), agent-150 (generator), and the recorded
mirror closures of agents 013/056/091/093/097/098.

**Batch-16 status at write time, stated plainly:** seats 151–159 run
in parallel with this seat. Checked before finalizing:
`experiments/batch-16/` contained agent-152 (doubling), agent-153
(dihedral D4 pools), and agent-154 (identity-map analysis) — all
checked 0, hits 0, CI pending, and all three consistent with §3's
ranking (154: identity/duplication first; 152/153: weak priors
stated pre-run). **Seats 151 and 155–159 pending** at that check.
No batch-16 CI verdict is claimed here. §5 pre-registers how
batch-16 CI must be read, fixed before any of it exists.
Programme state: 150/200 seats done, hits 0. Grey-map/scan/
mask-middle enumerations null throughout (batches 11–14 real
334 + 270 + 6,035 + 9,304, controls 1,208 + 990 + 23,464 + 36,848,
hits 0/0; mask-middle demoted to weak per agent-140). Generator
unidentified and provenance-only (agent-150).

**Headline verdict:** no mirror operation has both hint support and
control-beating evidence; none has beaten controls at all, and grey
itself has never beaten M/G/N/shuffled controls in any pipeline, so
there is no grey signal for a mirror to amplify. The reading with
the best literal hint support is the one with no mechanism at all:
**identity** — the 2026-12-11 image shows the grid *identical* on
both faces, not mirror-reversed. Every operational mirror reading
(reversal, doubling, dihedral pool, layout symmetry) is either
already enumerated null, geometrically degenerate, or post hoc.
Batch 16 is therefore a closure batch for mirror-as-mechanism, and
§5 fixes in advance what would have to happen for it to be anything
else.

## 1. What the hints actually support

Two mirror data points exist, and they pull in opposite directions:

- **2025-01-04:** "Remember everything and I mean everything. Every
  word is a clue sometimes you just need to look in the mirror."
  Scoped wide by its own wording ("every word", same-day companion
  "Everything else is in the post" — agent-013 §5). It names no
  object (token? grid? post? extract?), no axis, and no operation
  (reverse? double? reflect glyphs?). It is a pillar in agent-098's
  cross-check (fit +1) precisely because it is unfalsifiable as
  stated: almost any reversal anywhere can claim it afterwards.
- **2026-12-11:** wikiHow mirror cartoon, grid over both faces,
  **line-for-line identical on both sides**, caption text about grey
  numbers as a map ("which characters to take, and in what order").
  A literal mirror would flip glyph order and render digit glyphs
  unreadable (only `O` survives — agent-056); the author instead
  pasted the same grid twice. Taken at face value this image says
  *same grid, same order, twice* — identity/duplication — and its
  operative content is the grey-map sentence, not the mirror
  framing. Agent-098 already flagged this hint as definitional for
  grey-map, not independent evidence; the same applies to its
  mirror framing re-asserting the 2025 hint.

So hint support is: mirror is *mentioned twice, specified never*.
Any specific operation (reverse the extract, double forward+reverse,
read the grid dihedrally, centre the token pair) is supplied by us,
not the author, and must earn its keep against controls — it cannot
borrow authority from the word "mirror".

Two mirror readings are already proof-dead and batch 16 must not
revive them: token/glyph mirroring (`0` is mirror-invariant, so
`40wv9` is as Base58-invalid as `9vw04` — agents 013/097), and
Atbash-mirroring the letter cycle (produces excluded `I`/`O` —
agent-013 §4). Mirror, if it is anything, acts on order/positions
of the whole grid, pool, or extract.

## 2. Why mirror cannot rescue grey: the permutation argument

Every operational mirror reading is a **permutation** — of pool
order (dihedral/traversal), of pick order (reversed grey sequence
`41309229341357691201`), of extract order (M1 reversal), or a
duplication-with-reversal (doubling). Three consequences bind how
batch-16 results may be read:

1. **No entropy, no separation for free.** A permutation of an
   extract hashed under E1/E3 is just another enumerated point. If
   grey extracts do not beat controls unmirrored — and in batches
   11–14 they never have, at ~16k real vs ~63k control checks —
   mirroring them has no prior reason to beat mirrored controls,
   unless the author's actual construction includes the mirror
   step. That is exactly what a hit would prove and what nothing
   short of a hit (or §5 separation) can suggest.
2. **Most filter metrics are mirror-blind.** Base58-clean rate,
   each-char-twice, character multiset, length, and literal-WIF
   gate *charset* component are invariant under reversal. A pass on
   such a metric in a mirrored lane is evidence about the extract,
   not about mirroring, and must not be reported as mirror signal.
   Only direction-sensitive metrics can attribute anything to
   mirror: token/bigram occurrence in forward vs reversed
   orientation, gate passes where checksum position matters,
   readable-text scores, and above all the oracle.
3. **Attribution needs the interaction contrast.** "Mirrored grey
   beats mirrored controls" alone does not isolate mirror — it may
   be a grey effect that plain lanes also show. Mirror-specific
   signal requires (mirrored grey − mirrored controls) to exceed
   (plain grey − plain controls) in the same pipeline. Seats that
   run only mirrored lanes can produce a hit (decisive) but cannot
   produce interpretable near-signal; §5 reads them accordingly.

## 3. Mirror readings ranked

Ranking = hint support × distinctness from already-null enumerations
× author-plausibility (one sentence, by eye — agent-066 via 130).
"Dead as enumerated" always means the stated enumeration, not the
idea in all forms.

1. **Identity / imagery-only.** Best literal fit to the 2026 image
   (identical faces); explains mirror's recurrence as framing for
   the grey-map sentence. Mechanism: none. This is the null
   hypothesis batch 16 must beat, and the demotion target in §5 if
   it doesn't. Seat 154 (identity-map analysis) and seat 159
   (pixel-diff) are its direct tests: seat 159 finding the two grid
   blocks truly identical *confirms* this reading's premise.
2. **Extract / pick-order reversal (M1).** "Look in the mirror" +
   "in what order" makes reversal the most natural operational
   reading. But it is the most spent: M1 was half of the batches
   11–12 cursor cube (480 of 960 combos, null), cont-backward
   next-matching was in seat 074 and batch 13, and reversed-grey
   order was a 092 mutation axis. Remaining live cell: reversal as
   post-processing on a semantics never yet run — which is the
   match-count interaction, §6. As a standalone batch-16 lane on
   already-tested semantics it is re-enumeration.
3. **Mirror doubling, forward+reverse 20→40 (seat 152).** Two faces
   → two copies is the image's surface suggestion, and 40 is nearer
   WIF length. Against: agent-056's degeneracy result — left-right
   mirror preserves O row order (same digits, same order),
   top-bottom/180° collapse to plain reversal, identical faces give
   plain duplication; so "doubling" is only ever concat-identical
   or concat-reversed, and interleavings are invented apparatus.
   Length arithmetic does not close (40 + token-twice = 50, +11/+12
   remainder unsourced; mask middle = exactly 20 = one face argues
   the author counts one copy). 152's mask-frame lane is the only
   form not already null, and mask-middle is weak (agent-140).
4. **Mirrored/dihedral grid as pool (seats 151, 153).** Whole-grid
   reading direction was agent-013's surviving live reading, and
   batch 16's genuinely new cell is dihedral order as *pool under
   the grey-map predicate* — seat 093 already hashed dihedral/
   boustrophedon readings as passphrases (56 mirror bases inside
   12,371 checked, hits 0) and 092 ran per-row-mirror traversal
   picks, so dihedral-as-passphrase is dead as enumerated.
   Note the degeneracy: left-right mirroring leaves the grey digit
   sequence unchanged (one O per row, row order preserved), so
   seat 151's row-reversed lane changes only pool order, and
   column-reversed/both collapse toward reversed-sequence lanes
   already covered. Distinctness is real but narrow.
5. **Mirror + skip cipher / mirror starts.** Compound of two
   separately-hinted mechanisms; skip-on-mirrored-sources was
   already distinct-from and included in seat 093's enumeration,
   and mirror starts were seat 129's Tier-2 family. A hit here
   would be decisive but unattributable between its two parents
   without plain-skip and plain-mirror comparators. (Roster line
   for seat 157 reads mirror+skip; this seat's brief assigns
   seat 157 the match-count scan — coordinator to reconcile which
   seat carries which; §6 covers match-count wherever it sits.)
6. **Palindromic / token-pair layout symmetry (seat 155)** —
   including 11+5+20+5+11, §7. Arithmetic is exact and unique;
   evidence is post hoc (agents 013/091/097 all flag it), the
   second token is shown in the *same* orientation (a true mirror
   pair would read `40wv9`), and literal token placement is
   Base58-dead regardless. Live only as a layout/filter constraint
   on a repaired-token (`9vwo4`) or preimage construction.
7. **Reversed post text / token / address (seat 156).** Reversed
   prose channels are dead with controls (agent-097: permutation
   null beats the real post); token reversal is proof-dead (§1);
   address reversal has no hint support at all. Included for
   completeness; a near-signal here should be read as multiplicity
   noise unless it clears §5 by a wide margin.
8. **Colour-class mirrored positions (seat 158).** Colour is a pure
   function of letter (525/525, zero extra bits — agent-097), and
   special-pair positions are forced by the 26-cycle against
   25-pair rows (the O diagonal, agent-056). A census can only
   rediscover that geometry; it cannot produce signal, only
   confirm degeneracy. Valuable as a kill, worthless as a lead.
9. **Face asymmetry as hidden channel (seat 159).** Lowest prior —
   the blocks are recorded line-for-line identical — but the most
   decisive analysis seat in the batch: a genuine glyph-level
   difference would kill the identity reading and reopen the image
   as data; confirmed identity closes the last place a mirror
   operation could be *shown* rather than asserted. Compression/
   antialiasing/border differences do not count (§5).

No reading above rank 2 has both a hint hook and an untested cell;
ranks 3–9 are closure work. That is a legitimate use of a batch —
provided the closure is actually recorded as closure (§5), not
relabelled as "still live, more variants needed".

## 4. The exact remaining mirror gap

Stated as one unknown, parallel to agent-099's grey-map gap and
agent-150's fingerprint gap:

> **Mirror gap:** the author has twice invoked a mirror and never
> specified (a) the object mirrored — grid, pool, grey sequence,
> extract, token pair, or post; (b) the operation — identity,
> reversal, doubling, dihedral re-traversal, or layout symmetry;
> or (c) the stage — before selection (pool/order), during
> (paired/double picks), or after (extract/frame). The one
> concrete depiction (2026-12-11) shows identity, which contradicts
> every operational reading taken literally. Meanwhile the
> substrate mirror would act on — grey-map extraction — is itself
> unspecified (pool, per-digit semantics, encoding; agent-099) and
> has never beaten controls, so mirror variants multiply an
> unidentified function by a permutation and inherit its null.

Concretely, the gap is *not* "we haven't tried the right mirror
variant" — reversal, doubling forms, dihedral readings, mirror
traversal, mirror starts, and reversed prose have all been
enumerated null in seats 074/092/093 and batches 11–13. The gap is
that **no evidence distinguishes identity from any operation**, and
the only observations that could — a hit, §5-grade separation, a
glyph-level face asymmetry, or an author statement naming the
operation — have not occurred. Batch 16 can shrink the enumerated
space further; it cannot, by adding variants, manufacture the
distinguishing observation. If it closes all-zero, the gap
resolves by demotion (§5), not by another variant sweep.

## 5. Pre-registered reading rules for batch-16 CI

Fixed now, before batch-16 CI exists. Controls = the four standard
ones through the identical pipeline: **M, G, N digit sequences and
fixed-seed shuffled grey (seed 20261211)**, counts reported
separately, never merged into real totals (ROSTER2 law).

1. **Hit is the only decisive outcome.** A real-lane candidate
   whose compressed pubkey and P2WPKH address match the target,
   oracle-verified in CI, solves the puzzle by that seat's exact
   construction — mirror reading, semantics, and encoding together.
   Report counts only, never the candidate/key. A hit in a
   *control* lane is a pipeline bug or a different puzzle; stop and
   report, do not celebrate. No gate pass, filter pass, census
   pattern, or readable extract is a solve or "close".
2. **Near-signal (gate/filter separation) threshold.** A
   non-hit result counts as signal worth exactly one pre-registered
   follow-up seat — not a revival, not a grind — only if **all**
   hold: (a) the metric and lane were declared in the seat file
   before CI (no metric shopping across seats 151–159);
   (b) the metric is direction-sensitive (§2.2) if the claim is
   about mirror specifically; (c) real rate exceeds **each** of the
   four controls individually, not just their pool; (d) exact
   one-sided binomial/Poisson tail against the pooled control rate
   (or the seat's stated type-constrained chance model, per
   agent-140's seat-133 rule) gives p < 0.001 after Bonferroni
   correction over all declared metric×lane cells in the batch;
   (e) absolute excess ≥ 5 events and rate ratio ≥ 3× pooled
   control (if pooled control is 0: real ≥ 10 events with expected
   < 1 under the chance model); (f) the excess survives dedupe to
   unique extracts and is not one duplicated family counted many
   times; (g) for a *mirror* claim, the interaction contrast of
   §2.3 is positive — mirrored grey separates from mirrored
   controls by more than plain grey separates from plain controls
   in the same pipeline. Anything failing any clause is chance:
   recorded as null, no follow-up, no threshold renegotiation
   after seeing counts.
3. **Analysis-seat readings.** Seat 154/155/158 census patterns
   (palindromes, mirrored-position coincidences) count only against
   a stated null (permutation/shuffle of the same grid), corrected
   for the number of patterns examined; an uncorrected "look at
   this symmetry" is the post-hoc trap agents 013/097 flagged.
   Seat 159: identity is confirmed if the two grid blocks match at
   glyph level; asymmetry counts only if differing cells are
   glyph-identity differences (not JPEG/antialias/border pixels),
   enumerated cell by cell. Either outcome is a finding about the
   image, not about the key, unless it feeds a lane that then
   clears rule 1 or 2.
4. **All-zero outcome → demotion.** If batch-16 CI closes with
   hits 0 in every real and control lane and no metric clears
   rule 2, then **mirror demotes to imagery-only**: the mirror is
   the framing device of the grey-map hint (identical faces = the
   same grid, read the same way), not an operation in the
   construction. Consequences, binding on batches 17–20 unless
   rule 5 fires: no further mirror-variant seats; mirror is removed
   from the live-hypothesis ranking (agent-091 row 8, currently
   weak, goes dead-as-mechanism); M1/reversal may still appear as
   a declared axis inside a *new-semantics* seat (e.g. §6) because
   there it is one bit of that semantics' spec, not a mirror claim;
   and synthesis seats 191/195 record mirror as closed by
   enumeration + degeneracy + identity depiction, with the §4 gap
   stated as resolved-by-demotion.
5. **Revival conditions (exhaustive).** Mirror-as-mechanism revives
   only on: a rule-1 hit in any later pre-registered lane that
   includes a mirror step; a rule-2 separation in a lane declared
   before its CI; a glyph-level face asymmetry (rule 3) that
   yields a specifiable operation; or a new author statement
   naming object+operation. "We haven't tried variant X" is
   explicitly not a revival condition — that sentence has been
   true at every batch boundary and is how variant sweeps become
   unbounded (agents 060/140 multiplicity warning).
6. **What remains if all-zero.** Demoting mirror changes nothing
   else's standing, and the programme's open items are exactly:
   (i) the grey-map extraction function (agent-099) — still the
   single blocking unknown, still never control-beating;
   (ii) match-count scan (§6), the top untested semantics from
   agent-130, if batch 16 does not in fact carry it;
   (iii) mask-middle in its weak form (agent-140): revival only via
   a match-count-supplied middle framed once, or a sourced head-6;
   (iv) generator identity as provenance only (agent-150) — no
   key-recovery consequence absent an evidenced seed/payload link;
   (v) rainbow (batch 17) and Shanks/BSGS (batch 18) reinterpretations,
   which inherit the same burden: beat controls or demote;
   (vi) the author-question pack (agent-100) — now including the
   one mirror question that matters: *what, exactly, is mirrored,
   and how?* Absent (vi) or a hit, the honest end-state is
   agent-100's: ask, park, grind only after narrowing.

## 6. Interaction: match-count scan (seat 157)

Agent-130 ranked **match-count scan** — for each grey digit `d`,
take the letter of the `d`-th pair whose digit equals `d`, `d=0`
needing one declared reading (first/tenth/no-pick) — as the
strongest untested scan semantics: one by-eye sentence, natural
length 20, repeats and missing `8` ordinary. It is also the one
place mirror still has a genuinely untested cell, because mirror
variants of match-count are **not** covered by prior nulls:
cont-backward first-match (074/122) is not backward match-count,
and M1 on cursor extracts (batches 11–12) says nothing about
match-count extracts. The distinct mirror cells, in order:

- **Reversed seek order:** consume grey digits in reverse
  (`41309229341357691201`) under match-count. Distinct because
  match-count state (continuous pointer) makes order matter
  non-trivially; not equivalent to reversing the extract.
- **Backward match-count:** scan from grid end, `d`-th match
  counting backward. Distinct from both cont-back first-match and
  reversed seek order.
- **Extract reversal (M1) on match-count picks:** the cheap
  post-processing bit; include as a declared axis, not a headline.
- **`d`-th from the end / wrap-direction variants:** only if
  declared in advance; each added variant multiplies the
  Bonferroni denominator in rule 2(d) and must be counted there.

Binding conditions for whoever runs it: the **plain match-count
lane must run in the same pipeline** as comparator, with all four
controls under every mirror variant — otherwise a hit proves only
the conjunction (still decisive, rule 1) and a near-signal is
unattributable (fails rule 2(g) by construction). The `d=0` reading
must be fixed before CI and held constant across plain/mirrored/
control lanes; shopping `d=0` per lane after seeing gate counts is
exactly the multiplicity failure rule 2 exists to block. And per
agent-140 §3, a match-count extract is also the one pre-registered
revival middle for mask-middle: if match-count (any mirror variant)
produces the natural 20, framing it once under E2 is already
authorised by agent-140's demotion terms — that is a mask-middle
test, and its result must not be double-counted as mirror evidence.

## 7. Interaction: mask layout 11+5+20+5+11

The layout (agent-013 §2): in a 52-char frame there is a unique
placement making the two token occurrences exact mirror images —
11 unknown, token, 20 unknown, token, 11 unknown, tokens at
positions 12–16 and 37–41 under i → 53−i. Interactions with this
batch, stated without upgrading its standing:

- **It is the only mirror reading that constrains the output
  rather than the extraction.** Every other reading permutes how
  picks are taken; this one asserts where token copies sit in a
  52-char string. That makes it testable as a *filter/layout* on
  constructions from other seats (152 doubling, 155 palindrome
  work) rather than as a generator — and as a filter it inherits
  agent-137/140's discipline: preimage token-twice is true by
  construction inside a frame and is no evidence; only
  output-side satisfaction above type-constrained chance counts,
  under rule 2.
- **Its mirror is already broken twice.** The author's example
  shows both tokens in the same orientation (true mirror pair:
  second reads `40wv9`), and literal `9vw04` cannot occur in Base58
  at any position. The layout therefore survives only bolted to
  the `9vwo4` repair or to a preimage frame — two added assumptions
  deep before mirror enters. Seat 155 must state which bolted form
  it tests; testing the literal form is testing a proof-dead claim.
- **Flank symmetry is the only new constraint it could add.** If
  the trailing 11 were the reverse of the leading 11, unknowns drop
  from 42 to 31 chars — still ~10^55 space, no BSGS consequence
  (agent-097: token/filter constraints are tens of bits against a
  ≥176-bit requirement), and the flanks have no sourced rule (the
  head-6 problem of agent-140, doubled). As a hash-preimage frame
  `[11][token][20][token][reverse-11]` it is one more enumerated
  shape; a null there joins 075/092/batch-14 frame nulls and, per
  rule 4, closes the layout as post-hoc arithmetic — which is
  where agents 091/097 already rank it (weak). A hit would be
  decisive and would retroactively promote the layout from
  arithmetic coincidence to construction; nothing short of that
  may.
- **Length bookkeeping vs doubling:** 20 (middle) + 11 + 11 = 42
  unknown chars; mirror doubling supplies 40 picks. The near-match
  (40 ≈ 42) is the kind of small-number coincidence agent-056
  warned cannot discriminate — with constants 5, 6, 11, 12, 15, 16
  in play, several combinations hit 51/52 by construction. Seat
  152/155 lanes that combine doubling with this layout must declare
  the exact slot assignment before CI; fitting slots afterwards to
  whichever length emerged is prohibited by rule 2(a).

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat.

## Hits

0. Puzzle remains NOT SOLVED; seats 151 and 155–159 pending at
write time (152–154 landed, checked 0, hits 0), batch-16 CI not
yet in existence.

## Verdict

Mirror has the programme's best imagery and its weakest mechanism
case. The 2025 hint names no operation; the 2026 image depicts
identity; token/glyph mirroring is proof-dead; reversal, doubling,
dihedral, traversal, and prose forms are enumerated null across
seats 074/092/093 and batches 11–13; and the grey substrate mirror
would permute has never beaten M/G/N/shuffled controls, so by the
permutation argument there is no signal for mirror to amplify and
most filter metrics could not attribute signal to it anyway. Ranked
live-to-dead: identity/imagery (null hypothesis, best hint fit) >
extract reversal on untested semantics (the match-count cell, §6) >
doubling > dihedral pool > mirror+skip > 11+5+20+5+11 layout >
reversed text > colour census > face asymmetry (low prior, high
decisiveness). The exact gap is unspecified object/operation/stage
against an identity depiction (§4). Batch-16 CI is to be read only
through §5: hit decisive; separation only at the stated
four-control, Bonferroni-corrected, interaction-contrast threshold;
all-zero demotes mirror to imagery-only and leaves grey-map
extraction, match-count, weak mask-middle, provenance-only
generator, batches 17–18, and the author questions as the whole
remaining programme.

## Next

1. Coordinator: reconcile seat 157's assignment (ROSTER2:
   mirror+skip; this brief: match-count) before CI, and confirm
   the plain-lane comparator + four controls run under every
   mirror variant (§6), or record near-signal as unattributable
   by construction.
2. Integrate seats 151 and 155–159 when they land (152–154 already
   in), run batch-16 CI once,
   and publish per-seat real/control counts, hits, and the §5
   outcome (hit / rule-2 separation / all-zero demotion) in the
   batch-16 README — applying §5 verbatim, not renegotiated.
3. If all-zero: carry mirror = imagery-only into batches 17–20
   and synthesis seats 191/195; add "what exactly is mirrored,
   and how?" to the author-question pack; spend no further seat
   on mirror variants absent a §5.5 revival condition.
