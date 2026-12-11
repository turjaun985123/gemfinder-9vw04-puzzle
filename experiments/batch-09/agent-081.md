# Agent 081/100 — Batch 09: Is the puzzle solvable as stated? Author-error analysis

Target: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`; token `9vw04`;
grey digits `10219675314392290314`. Hits 0 through batch 07; batch 08 CI
candidate sweep pending at time of writing.

## Hypothesis

The author's statements cannot all be literally true. The surface
contradictions (token spelling, case, mask length) are mostly a
deliberate "not at face value" device pointing at a transform, while
the algorithmic hints (rainbow table, BSGS, "no software") show genuine
non-expert looseness about what those techniques require. The puzzle is
therefore **unsolvable as literally stated, and only possibly solvable
as intended** — if a deterministic extraction (grey map / mirror / skip
/ passphrase) supplies the entropy that the token and the named
algorithms cannot.

## Method

Read `PUZZLE.md`, `HINTS.md`, and `experiments/batch-01..08/README.md`
only. Catalogue every contradiction between author statements, between
author statements and Bitcoin facts, and between author statements and
batch 01–07 findings. Classify each as deliberate / genuine confusion /
mixed, with the evidence that discriminates. No candidates generated,
no code run.

## Evidence — contradiction catalogue

### A. Deliberate, with direct author confirmation

1. **`9vw04` vs Base58 `0`.** `PUZZLE.md` ("The token `9vw04`"): "A real
   WIF is 51/52 chars and Base58 has no `0`, so `9vw04` cannot appear
   literally in a WIF." Author (2026-11-16): "Yes it is a 0 (zero) not a
   'o' and yes it appears as is in the WIF", then, on the Base58
   objection: "The main idea of this is not taking things at face
   value." Batch 03: author re-attached a screenshot of his own
   spelling note against the Base58 objection — "strongest evidence
   9vw04's wrongness is the deliberate misspelling device." Batch 02's
   top repair `9vwo4` (0→o, the only one-glyph Base58-valid fix) is
   consistent with a designed wrongness, but it directly contradicts
   the author's explicit "not a 'o'", so the repair is an inference,
   not a fact.
2. **Lowercase token vs uppercase-only grid.** `PUZZLE.md`: "No
   lowercase letters in the grid"; token contains lowercase `v`,`w`.
   Asked directly (2026-11-27), author replied only with a BINGO GIF.
   Batch 02: "reaction affirming the lowercase contradiction is
   deliberate." A case transform (or colour→case, tested dead in batch
   07) must exist if grid letters feed the key at all.
3. **Misspellings.** "the spelling is incorrect on purpose"
   (2025-01-13); "Everything I've said and wrote has a reason even if
   technically not 'correct'" (2026-11-21). Batch 02 found exactly 3
   distinct misspellings (Brian, hit ×2, imagine), all one-edit puns
   flagging brain/rainbow/Shanks; wrong letters encode nothing. This
   is a designed signalling style, and it licenses reading other
   "errors" as pointers — but only where a pointer target exists.
4. **Rainbow negation.** "I don't really like rainbows" (2024-12-22)
   vs rainbow declared a hint (2025-01-13) and "Rainbow table my
   friend" (2026-12-08). Batch 04: ironic-negation pointer *to*
   rainbow tables, not avoidance and not a reversal. Deliberate.

### B. Mixed: deliberate shape, genuinely loose content

5. **36-char mask vs 51/52-char WIF.** Mask
   `******9vw04********************9vw04` (2025-01-02) with "All 5 of
   these numbers and letters appear 2 times in the private key
   example." Batch 02: mask is 6+5+20+5, token starts 25 apart, second
   flush right; right-flush on a 52-char WIF lands in the checksum
   zone; "mask is illustrative, not coordinates." Batch 07: the middle
   run of exactly 20 = grey-pick count, so the strongest surviving
   shape is a 36-char fragment/preimage/passphrase, not a WIF. Also
   ambiguous in itself: "all 5 … appear 2 times" (each character
   twice) vs the mask showing the substring twice — batch 02 maths:
   substring-twice P=2.2e-15 (48.7 bits), each-char-twice P=9.4e-5
   (13.4 bits). Author may not know these differ enormously; either
   way token alone leaves ≥197 bits (batch 02), so it is a
   marker/filter, never a solve.
6. **"No software" vs BSGS + rainbow + "Grind".** "Nope just your
   Brian and everything in the post" (2025-01-09) vs BSGS "very
   important here" (2025-01-13), "Grind" (2026-02-13), and "a little
   bit of understanding with math would be helpful (ai can do it if
   you couldn't)" (2026-11-24). Nobody runs BSGS or a rainbow lookup
   by hand at any useful scale. The "Brian" pun shows the sentence is
   partly a brainwallet pointer (batch 03), but as a literal claim
   about method it is false, and the author likely does not feel the
   contradiction.
7. **"Everything … within this message" vs two years of later hints.**
   Original post: "Everything for the private key can be found within
   this message"; "All the clues are in the post" (2025-01-01). Yet
   the single most operational hint — grey numbers are a map of
   selection+order, not shifts (2026-12-11) — is new information not
   derivable with confidence from the post, and it killed the
   grey-as-Caesar lines (batch 05). Either "everything" was loose
   talk, or the grey-map reading was supposed to be obvious and
   wasn't. Both readings weaken "everything in the post" as a
   completeness guarantee.

### C. Genuine technical confusion (no pointer target found)

8. **Rainbow table with no hash target.** Batch 04, formally: no target
   hash value is published (only pubkey/address); hashes we hold have
   public plaintexts, hashes with secret plaintexts have no exposed
   value; author named no H/charset/length; a table over WIF space
   needs ~2^197 coverage. `assets/chains.jpg` is an unmodified stock
   Wikipedia diagram; `assets/table.jpg` is a pun render. No
   parameters in either. This is name-recognition, not a specified
   algorithm. Live readings are only loose ones: candidate-lookup
   synonym, brainwallet signal, TMTO gesture.
9. **BSGS with no interval.** Batch 05: BSGS feasible only as a last
   step on a residual ≤2^64 (kangaroo ≤2^80); needs ~176–192 bits of
   scalar constraint; token gives 48.7 at best; "No reduced key range
   has been published" (`PUZZLE.md`); privatekeys.pw endorsement is
   explicitly not a range (batch 04). Author disambiguated BSGS
   himself (batch 05), so he knows the name and roughly the idea —
   "baby step giant step" as "small steps then big steps" — without
   the interval prerequisite. Genuine confusion, or flavour.
10. **Grey map does not reach WIF shape.** Latest hint: grey numbers
    "tell you which characters to take, and in what order." Batch 06:
    all nine direct mechanisms dead/weak, none WIF-shaped or
    token-bearing above noise. Batch 07: "52 never emerges naturally
    from 20 grey digits"; grey is *not special* under batch-06
    mechanisms (M/G/N controls score same/better). If the author
    designed a grey-map extraction, it is either an intermediate layer
    (fragment/passphrase, cf. item 5) or a mechanism unlike the nine
    tested — or the author believes the map is more determinative
    than it is.
11. **Pre-existing wallet vs designed puzzle.** `PUZZLE.md`: address
    funded 2021-01-05, spends 2021-10-20 and 2024-11-28 exposed the
    pubkey, balance unmoved since. The key therefore predates the
    puzzle by ~4 years. If it was randomly generated in 2021, the grid
    must *encode* it fully (or encode a passphrase it was derived
    from); a merely thematic hint set cannot determine it. Batch 04's
    survival argument (un-swept since 2021 ⇒ not in published weak
    brainwallet sets) cuts against the simplest brainwallet readings.
    Author may not appreciate how much entropy a retrofitted puzzle
    must carry.
12. **Unverifiable closeness.** "1 person was really close"
    (2026-11-21), "a few people are so so close" (2026-12-09), "He's
    close ngl" re a Portuguese video batch 03 could not find/verify.
    No metric, no artefact. Batch 03: "'Close' discriminates
    nothing." Treat as engagement talk, possibly sincere, evidentially
    empty. Same for the hedged skip cipher: "there could be a fixed
    interval skip cipher" (2026-03-01) — "could" is doing real work;
    N and sequence unspecified.

### What a solver can and cannot rely on

**Can rely on** (ground truth or multiply-confirmed):
- The address/pubkey oracle and balance (`PUZZLE.md`, on-chain section).
- The grid transcription and structure: 21×50, fixed 26-letter cycle
  from `T`, colour a pure function of letter, digit layer structured
  (batch 01). The digit anomalies (no equal digits at lags 1–3,
  ±3/±4 steps, P-arc) are real generated structure, whoever made it.
- Repeated themes as *pointers*: rainbow, Shanks/BSGS, mirror,
  overlooked small thing, grey map (latest, most explicit).
- That misspelling/wrongness is a deliberate signalling device.

**Cannot rely on** (false, illustrative, or unspecified):
- Literal `9vw04` in a WIF; the 0-vs-o question either way; mask
  length/coordinates; each-char-twice vs substring-twice.
- "No software"; literal rainbow-table or BSGS procedure, parameters,
  interval, or hash target — none exist in the record.
- "Everything in the post" as completeness; closeness claims; the
  skip cipher's existence, N, or sequence.
- Colour as an information channel beyond letter identity (batch 01:
  zero extra bits), and grey digits as *proven* special (batch 07
  controls say otherwise under tested mechanisms).

## Candidates checked

0. This seat is analysis only.

## Hits

0. NOT SOLVED.

## Verdict

**As stated: not solvable — the conjunction is impossible.** No WIF
contains `0`, no WIF is 36 chars, an uppercase-only grid does not
directly yield lowercase `v`,`w`, and BSGS/rainbow-table are not
no-software techniques. At least one author statement must be read
non-literally, and the author himself says so ("not taking things at
face value", "even if technically not 'correct'").

**As intended: unproven, with the burden now on extraction.** The
deliberate layer (misspellings, BINGO, ironic rainbow, re-attached
spelling note) shows a designing author, not a confused one, at the
surface. The confusion is one level down: named algorithms without
their prerequisites (interval, hash target), a mask that is not a
WIF, a grey map that does not naturally reach 52 chars or beat
controls, and a 2021 key whose entropy a hint set cannot supply
unless the grid/passphrase truly encodes it. After 80 seats and hits
0, the most defensible model is: a simple intended extraction
(grey-map/mirror/skip → fragment or passphrase → hash/scalar), dressed
in BSGS/rainbow vocabulary the author understands loosely — or a
puzzle whose intended solution the author believes exists but which
does not determine the key. The record cannot yet distinguish those
two, and batch 08's sweep is the next discriminator.

## Next step

1. Read batch 08 CI verdict first; a hit anywhere stops this analysis
   line, hits=0 closes the pre-registered families by exhaustion.
2. If batch 08 is zero: stop treating BSGS/rainbow as procedures.
   Pre-register only author-plausible simple extractions (batch 07's
   ranked grey-map mechanisms and 36-char preimage/passphrase shapes),
   each required to beat M/G/N and shuffled controls (batch 06/07
   scoring) before any candidate is believed.
3. Put binary questions to the author that collapse the contradiction
   space without asking for the key: is the 36-char example a
   passphrase/preimage rather than the WIF? Is the key compressed
   (52) or uncompressed (51)? Does the grey map produce characters,
   or only an ordering of a set defined elsewhere? Any one answer is
   worth more than another blind sweep.
