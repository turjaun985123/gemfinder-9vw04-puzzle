# Agent 082 — Catalogue of the author's "technically not correct" statements

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Catalogue/theory seat
only; no candidates generated, no local runs, no keys.

## Hypothesis

The author's own licence — 2026-11-21, "Everything I've said and
wrote has a reason even if technically not 'correct'" and "The main
idea of this is not taking things at face value" — is systematic, not
an excuse for one typo. If every literally-wrong statement is
catalogued with its corrected reading, the corrections should converge
on a small set of devices (glyph substitution, ironic negation,
loose technical vocabulary) rather than each hint being independently
unreliable. The alternative — author is simply non-expert and wrong at
random — must be kept live for each entry.

## Method

Read `HINTS.md`, every transcript in `sources/` (26 posts), and the
batch-03 / batch-04 coordinator syntheses. Extracted every author
statement that is (A) provably impossible/false, (B) a deliberate
misspelling or pun, (C) internally contradicted by another author
statement, or (D) unfalsifiable as stated. For each: exact quote,
date, what is wrong, corrected reading, and which other hints the
error contaminates if taken at face value. Statements that are merely
vague encouragement are listed once (entry 14) rather than per post.

## Evidence

### A. Provably impossible / false

**1. The `0` in the WIF (the central impossibility).**
- Quote, 2026-11-16: "Yes it is a 0 ( zero ) not a 'o' and yes it
  appears as is in the WIF"
- Wrong: WIF is Base58Check. The Base58 alphabet excludes `0`, `O`,
  `I`, and `l` precisely to avoid glyph confusion. A `0` cannot appear
  in a WIF "as is", ever. The author was told this (the 2026-11-21
  reply answers a question spelling out the Base58 alphabet) and
  responded with the "technically not 'correct'" licence plus a
  re-attached screenshot of the 2025-01-13 spelling note (batch-03).
- Corrected reading: `9vw04` lives in an intermediate/pre-encoding
  string, or one glyph is substituted before encoding (`0`→some
  Base58 character), or "WIF" is used loosely for "private-key
  string". The 2026-12-08 exchange supports this: asked whether the
  `0` sits in the final WIF or an intermediate form, the author
  answered only "Rainbow table my friend 😊" — i.e. declined to
  re-assert "final WIF".
- Contaminates: the 2025-01-02 masked example (entry 2), every
  WIF-template/positional search that hard-codes `9vw04`, the token's
  role in the original post, and any exact-string passphrase hash
  containing `9vw04`.

**2. The masked "private key example" is not WIF-shaped.**
- Quote, 2025-01-02: "All 5 of these numbers and letters appear 2
  times in the private key example" +
  `******9vw04********************9vw04`
- Wrong: (i) the string is 36 characters; a WIF is 51 (uncompressed)
  or 52 (compressed) characters, a hex key 64. It matches no private
  key encoding. (ii) It contains `0` twice (entry 1). (iii) It ends
  in `9vw04`, but a WIF's final characters are checksum-derived, not
  freely choosable plaintext. (iv) "All 5 … appear 2 times" is itself
  ambiguous between each character occurring twice and the substring
  occurring twice; the example shows the substring reading.
- Corrected reading: a pattern/position sketch of an intermediate
  string (two occurrences, offset 25 apart, second terminal in that
  string), not a positional template for the final WIF. Batch-04
  notes the author was asked in 2026-12-08 whether it is a positional
  template and did not confirm.
- Contaminates: positional WIF searches, BSGS interval constructions
  built from the mask (known characters at scattered positions do not
  yield a contiguous scalar interval anyway), and "second occurrence
  at the end" constraints.

**3. Lowercase `v`/`w` versus the grid.**
- Implied claim, 2025-01-02 / 2026-11-16: `9vw04` as written is in
  the key; the grid is where the key material is.
- Wrong: the grid contains no lowercase letters (the premise of the
  2026-11-27 question, answered with a BINGO GIF — the author
  endorsing the observation, not resolving it). `v` and `w` are valid
  Base58, so this is not an alphabet impossibility like entry 1; it
  is a source impossibility: the token cannot be read off the grid
  character-for-character.
- Corrected reading: a case transformation (grid `V`/`W` → `v`/`w`)
  or an alphabet-cycle/shift step intervenes between grid and key
  string — consistent with "not taking things at face value" and with
  the grey-map hint's selection-plus-order framing (entry 15).
- Contaminates: direct grid-extraction readings, case-sensitive
  passphrase material, and any search assuming grid glyphs enter the
  key unchanged.

**4. Literal rainbow-table lookup.**
- Quotes: 2026-11-24 "the main thing is utility of the repeated
  hints '🌈'"; 2026-12-08 "Rainbow table my friend 😊" plus the
  textbook H/R1–R3 chain diagram.
- Wrong: as batch-04 established formally, a rainbow table needs a
  known hash function, a defined plaintext space, and the target hash
  value in hand. The puzzle publishes a pubkey/address, no hash of a
  secret plaintext, and no H/charset/length. A table over WIF space
  needs ~2^197 coverage; an author-built table is ruled out.
- Corrected reading: loose vocabulary for candidate lookup/grind,
  a brainwallet signal (rainbow tables crack hashed passwords), or a
  gesture at the reduction-function idea — a *map* from hash-space
  back to candidate-space — which rhymes with entry 15's "they're a
  map". Batch-04's live readings stand.
- Contaminates: hash-lookup constructions, the `#`-plate image
  (2026-11-24), and the answer given to the final-vs-intermediate
  `0` question (entry 1), which inherits this looseness.

**5. Literal BSGS importance.**
- Quote, 2025-01-13: "another hit was a imagine of Daniel shanks the
  creator of 'baby step giant step' and trust me that's very
  important here" (meme first posted 2025-01-06).
- Wrong: the attribution is broadly right (Shanks, 1971), but BSGS
  solves a discrete log only inside a known bounded interval. No
  interval is published; the endorsed privatekeys.pw page is
  explicitly not a range (batch-04); a hash-derived scalar supplies
  no interval (batch-03). "Very important" cannot mean literal BSGS
  on the full 256-bit space.
- Corrected reading: BSGS as metaphor for time–memory trade-off /
  meet-in-the-middle, or the grid secretly supplies the bound.
  Either way the operative content is "structured search", pairing
  with entry 4 as the two halves of one TMTO gesture.
- Contaminates: interval-BSGS/kangaroo setups, the Shanks meme's
  "OVERLOOK THE OBVIOUS" caption, and the 2026-02-13 "Grind".

**6. "the last hint" that wasn't.**
- Quote, 2025-01-13: "Also the last hint. the spelling is incorrect
  on purpose 😉"
- Wrong: at least fifteen further hint posts followed (2026-02-13
  through 2026-12-11). Likewise 2026-02-13 "All the clues are too
  [still there]" preceded the skip-cipher, rainbow-table, and
  grey-map hints, so the clue set was not closed then either.
- Corrected reading: "last" = last of that batch. The hint stream is
  open-ended and reactive (several 2026 posts answer solver
  questions), so no hint's absence from the original post is evidence
  against it.
- Contaminates: entry 7's closed-world readings and any argument
  that later hints merely restate the original post.

### B. Deliberate misspellings / puns (the declared device)

**7. "Everything … within this message" / closed world.**
- Quotes: 2024-12-21 "Everything for the private key can be found
  within this message"; 2025-01-01 "All the clues are in the post…";
  2025-01-04 "Everything else is in the post".
- Wrong: taken literally, the rainbow, Shanks, skip-cipher, and
  grey-map hints are all outside the post, and "everything else"
  (2025-01-04) awkwardly excludes the rainbow sentence it follows.
- Corrected reading: the original post is sufficient *in principle*;
  later hints are pointers to structure already present, not new
  data. Batch-03's dead prose-encoding channels further narrow
  "everything" to word choice / material, not a letter code.
- Contaminates: text-only brainwallet scope, and dismissals of
  later hints as non-canonical.

**8. "I don't like rainbows" (ironic negation).**
- Quotes: 2024-12-22 "I don't really like rainbows."; 2025-01-04
  "I don't like rainbows. Everything else is in the post";
  2025-01-13 "I don't like rainbows is a hit".
- Wrong: as a preference/avoidance statement it is reversed by the
  2026 rainbow GIF (confirmed a hint 2026-11-16), the rainbow-table
  image, and "utility of the repeated hints '🌈'". Batch-04: it is a
  pointer *to* rainbow tables, declared a hint in parallel with
  Shanks, not avoidance and not a 2026 reversal.
- Corrected reading: negation as emphasis — the named thing is the
  mechanism. This is the template for reading other negations,
  including entry 15's "aren't shift instructions" (which, notably,
  the author there uses as a genuine exclusion — the two negation
  styles must be distinguished case by case).
- Contaminates: colour/spectrum-order readings of the grid (dead,
  batch-04) and any "avoid rainbow material" filter.

**9. "Brian", "hit", "imagine" — and the spelling licence.**
- Quotes: 2025-01-09 "Nope just your Brian and everything in the
  post"; 2025-01-13 "is a hit", "a imagine of Daniel shanks",
  "the spelling is incorrect on purpose 😉".
- Wrong: `Brian`≠brain, `hit`≠hint, `imagine`≠image. The author
  declares the device but never says *which* spellings are the
  deliberate ones — the licence is unbounded, and was re-attached in
  2026-11-21 specifically against the Base58 `0` objection
  (batch-03), extending "spelling" from words to glyphs (`0`/`O`,
  case).
- Corrected reading: each misspelling is a signpost to its correct
  form (brain → brainwallet signal, batch-03; hint; image), and by
  extension `9vw04` contains at least one signpost glyph that must be
  corrected before encoding. Exact-string searches must include
  corrected variants.
- Contaminates: every exact-spelling passphrase hash, the token,
  and the "no software" claim in the same post as "Brian"
  (entry 10).

**10. "Just your brain" versus grind/math/AI.**
- Quotes: 2025-01-09 "Nope just your Brian and everything in the
  post" (in answer to whether software is needed); contradicted by
  2026-02-13 "Grind" and 2026-11-24 "a little bit of understanding
  with math would be helpful (ai can do it if you couldn't)".
- Wrong: BSGS, rainbow tables, and grinding are computation; a
  purely mental solve is incompatible with the author's own named
  mechanisms.
- Corrected reading: no *external data/software-supplied secret* is
  needed; computation over post-derived material is expected.
- Contaminates: manual-only solution shapes and the brainwallet
  reading of "Brian" (which needs hashing, i.e. software).

**11. Mirror that does not mirror.**
- Quotes: 2025-01-04 "sometimes you just need to look in the
  mirror"; image, 2026-12-11: man and mirror reflection, both faces
  covered by the grid, line-for-line *identical* on both sides.
- Wrong: a real mirror image is left–right reversed. The author
  pasted the same grid twice. If "mirror" meant reversal, the image
  is technically incorrect; if the image is correct, "mirror" does
  not mean reversal.
- Corrected reading: mirror = duplication / counterpart / second
  occurrence (cf. `9vw04` twice, entry 2), not string reversal.
  Batch-03 already found reversed/mirrored prose dead; this entry
  extends the doubt to reversed-grid readings.
- Contaminates: mirror-alphabet and reversed-sequence constructions,
  and the doubling arithmetic in entry 15 (20 grey digits mirrored
  to 40 still ≠ 52).

### C. Hedged, vague, or unfalsifiable

**12. Skip cipher.**
- Quote, 2026-03-01: "Every Nth character has something to say
  there could be a fixed interval skip cipher hidden in the
  sequence"
- Wrong: not false, but content-free as stated — no N, no named
  sequence, hedged with "could be". Batch-03: every-Nth prose
  channels are dead under a permutation null; surviving parameters
  (N=20, 25, 21, 26) are grid-arithmetic, not author-supplied.
- Corrected reading: if real, it applies to the grid sequence and
  must be pre-registered before use (batch-03).
- Contaminates: unconstrained skip searches (any N, any sequence,
  any offset = a multiple-comparisons machine).

**13. "100% possible" / "Everything … has a reason".**
- Quotes: 2025-01-13 "it may not seem possible but I can assure you
  that it is 100% possible"; 2026-11-21 "Everything I've said and
  wrote has a reason even if technically not 'correct'".
- Wrong: the first is false under the literal reading it answers
  (entry 1); the second is unfalsifiable and would retroactively
  dignify any typo, including ones in posts the author may not have
  designed (handle rename IrrationalLibs→GemfinderOfX is undated,
  batch-03, and not established as a clue).
- Corrected reading: assurance that a consistent corrected reading
  exists — which is exactly the hypothesis of this seat, not
  evidence for it.
- Contaminates: arguments from authorial intent for any single
  glyph/word; it licenses everything and therefore discriminates
  nothing until a correction scheme is fixed in advance.

**14. Solver-proximity claims.**
- Quotes: 2025-01-13 "He's close ngl 😂" (Portuguese video,
  unverified, batch-03); 2026-11-21 "1 person was really close";
  2026-11-24 "a handful of you guys making some leeway";
  2026-12-08 "making good headway"; 2026-12-09 "a few people are
  so so close".
- Wrong: counts drift (1 → handful → few) with no metric; in a
  hash/checksum system "close" has no cryptographic meaning (one
  character off = a different key). Unverifiable from sources.
- Corrected reading: encouragement, or "close" in method-space
  only. Carries no information about which method.
- Contaminates: any attempt to weight hypotheses by reported solver
  proximity, and the privatekeys.pw endorsement (2026-12-09, "a good
  starting place"), which batch-04 reads as orientation, not a range
  or a proximity signal.

### D. The grey-map hint (2026-12-11) under the same lens

**15. "Those grey numbers aren't shift instructions — they're a map.
They tell you which characters to take, and in what order."**
- Date: 2026-12-11, image-only post; text on the mirror frame;
  grid identical over both faces.
- What is technically not correct:
  (i) The grey items are not numbers: grey in the grid is the `O`
  pairs (agent 008: 20 pairs, associated digits in reading order
  `10219675314392290314`). Calling them "grey numbers" repeats the
  `O`/`0` glyph conflation of entry 1 — now apparently as the
  intended reading rather than an error: the letter `O` is to be
  read as the digit `0`-class marker. The transcription trap noted
  in the source file (`R4O1` looks like `R401`) is the same device.
  (ii) As a literal "which characters, in what order" instruction
  for a 52-char WIF, 20 digits with heavy repetition (1,2,3,9 recur;
  values only 0–9) cannot be a permutation or a unique selector
  without an unstated cycling/modulus/per-class rule; mirrored
  doubling gives 40, still not 52 (entry 11). (iii) The mirror in
  the image does not mirror (entry 11).
- Corrected reading: the digits are indices into something small
  (rows, columns, colour classes, pair positions, an alphabet cycle)
  applied repeatedly, or an ordering key for a 20-item set (the `O`
  pairs themselves, or 20 of 21 grid lines), with the character
  taken from elsewhere. The explicit exclusion of shift/Caesar
  readings is the hint's hardest content and should be honoured —
  it kills a family the author had previously left open (cf. the
  alphabet-cycle possibility in entry 3, which now needs a non-shift
  mechanism, e.g. case mapping only).
- Contaminates: Caesar/shift constructions using the grey digits
  (now author-excluded), selection schemes that ignore the `O`/`0`
  conflation, and any scheme needing 52 unique indices from 20
  digits without stating the repetition rule.

## Synthesis

The corrections converge, as hypothesised, on three devices:
(1) **glyph correction before encoding** — `0`/`O`, case, and the
declared misspellings (entries 1, 2, 3, 9, 15); (2) **ironic
negation / loose technical vocabulary** — rainbows, rainbow table,
BSGS, grind (entries 4, 5, 8, 10); (3) **duplication instead of
reversal** — mirror, twice-occurring token (entries 2, 11). The
remaining entries (6, 7, 12, 13, 14) are scope/assurance statements
that are literally false or unfalsifiable and should carry zero
evidential weight. The live alternative — a non-expert author wrong
at random — is weakened but not eliminated: entries 1+9+15 form a
coherent, repeatedly-signposted `O`/`0` device across eleven months,
which random error does not explain; entries 4+5, however, remain
fully compatible with loose non-expert usage.

## Verdict

Catalogue complete against `HINTS.md` + `sources/` as of 2026-12-11:
15 entries, of which 6 are provably false/impossible, 5 are the
declared misspelling/negation device, 4 are hedged/unfalsifiable,
and the grey-map hint itself contains the same `O`/`0` conflation it
is meant to exploit. No statement survives a fully literal reading
except the meta-statements ("spelling is incorrect on purpose",
"not taking things at face value", "technically not 'correct'") —
which is itself the strongest evidence the device is deliberate.
Candidates checked: 0. Hits: 0. NOT SOLVED.

## Next step

Fix one correction scheme in advance and pre-register it before any
CI seat spends candidates: e.g. "`9vw04` is an intermediate-string
pattern; `0` is corrected to a single named Base58 glyph, `v`/`w`
come from grid `V`/`W` by case mapping, grey digits index [named
small set] with [named repetition rule], mirror = second occurrence"
— then let a later batch test exactly that scheme and no other.
Any scheme that re-opens shift/Caesar use of the grey digits, literal
rainbow-table lookup, or literal interval BSGS contradicts entries
15, 4, and 5 respectively and should be rejected at review.
