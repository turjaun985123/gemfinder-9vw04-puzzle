# Agent 345 — Mirror formal classes beyond the dihedral census (Batch 35)

**Status: NOT SOLVED. Candidates checked: 0. Hits: 0.**
Design-only taxonomy: no script, no local run, no candidate
constructed, checked, or printed, no author contact. No new counts
are claimed anywhere below; every count cited is from a prior seat.
A script is omitted deliberately: this seat counts nothing and has
no metric, so per agent-350 §1/§3 it is labelled **taxonomy, not
evidence**, and the controls any future run would require are
specified in §5 instead of being run here.

Sources read: `HINTS.md`, `PUZZLE.md`,
`sources/gemfinderofx-2026-12-11.md`, `agents/ROSTER4.md` Batch 35,
batch-16 README + agents 151–160, agent 214 (dihedral census),
agent 193 (mirror demotion), agent 056 (doubling geometry),
agent 135 (frame spellings), agent 350 (Batch 35 entry gate /
outcome classes, landed sibling).

## 0. Entry gate (agent-350 §1)

- **Contradiction verbatim.** 2025-01-04: "Remember everything and
  I mean everything. Every word is a clue sometimes you just need
  to look in the mirror." 2026-12-11, image-only: wikiHow mirror
  cartoon, identical grid blocks over both faces, frame text
  "Those grey numbers aren't shift instructions — they're a map.
  They tell you which characters to take, and in what order."
  A mirror depiction that is *not* mirror-reversed, attached to an
  instruction that never mentions mirroring.
- **Formal classes:** enumerated in §2, fixed here.
- **Sourced parameter:** §1 defines the test; each class in §2
  states its parameter source or is labelled unsourced/demoted.
- **Cap / controls / metric:** nothing is checked, so cap = 0.
  The one residual class (§5) carries its declared cap, mandatory
  controls, and metric (hit only) for a possible future
  pre-registration. It is **not authorised or run by this seat**.
- **Outcome class claimed:** E2 (closed taxonomy) for the classes
  listed, with E6 (duplicate, zero coverage) and E5 (spec
  non-closure) sub-classes named per row. No E3: no separation,
  and the one sourced parameter found (§5) yields no separation
  by itself (agent-350 §2).

## 1. What a formal mirror class is, and the sourced-parameter test

A mirror reading is a tuple **(object, operation, axis/parameter,
stage, output frame/encoding)** — agent-160 §4's gap stated as
coordinates: object ∈ {grid, pool, grey sequence, extract, token
pair, post, frame, scalar}; operation ∈ {identity, duplication,
reversal, reflection, glyph substitution, palindrome constraint};
stage ∈ {before selection, during, after}. Two readings that
differ only in name but agree on the tuple are the same class;
re-running one is E6, zero coverage, however it is phrased.

**Sourced-parameter test** (agent-350 §2, applied per coordinate):
a coordinate value is sourced only if named by a hint, a
construction fact, or a tool the author demonstrably used — or
frozen as a canonical programme axis before this seat (e.g. the
152 base-extract set, sha256/sha256d lanes, M/G/N/shuffled
controls). A value that is merely *consistent* with a hint, chosen
because it makes a length fit, or picked because output looks
clean, is unsourced: **parameter shopping**, demoted. This is the
whole discipline of the seat: most mirror variants ever proposed
fail it on at least one coordinate, because the two author records
source almost nothing — no object, no axis, no operation
(agents 154, 160 §1; mirror demoted imagery-only, batch-16 CI
48831647112 GREEN, 37,565 checked, hits 0; agent-193).

What the records *do* source, exhaustively:

1. The word "mirror" attached to **words** (2025-01-04) — object
   coordinate weakly sourced to post text, nothing else.
2. **Two identical grid blocks**, face to face (2026-12-11,
   transcription-level; image not archived, seat 159 pixel diff
   NOT_RUN) — count = 2 and identity of the two copies are
   sourced; reversal/reflection are depicted *absent*.
3. Grey numbers = selection + order (2026-12-11 frame text) —
   the extraction the mirror would act on, not a mirror parameter.
4. Artefact geometry: 21×25 pairs / 21×50 chars, one grey `O` per
   occupied row, mask `******9vw04<20>9vw04` with both tokens
   forward (anti-palindromic, agent-154 §2).

Everything else — an axis position, a glyph map, a glide offset, a
length repair — must be invented, and invented coordinates are
labelled as such below rather than laundered through the word
"mirror".

## 2. The classes

Priors are judgement, stated before any check (there is none),
conditional on the two mirror records carrying any content at all;
349's audit, if independent, caps them from above (agent-350 §5:
disagreement resolves to the lower prior). They sum to 1 over
readings of the records, not over constructions of the key.

| Reading | Prior | § |
|---|---|---|
| Identity / imagery-only (null) | 0.70 | A1 |
| Reversed order, some stage | 0.10 | C |
| Duplication of identical copies | 0.08 | A2–A3 |
| Symmetry axis / palindrome constraint | 0.05 | D |
| Mirror writing (glyph substitution) | 0.02 | B |
| Other / unspecified operational reading | 0.05 | E |

Most of this mass sits on classes already enumerated null, so the
residual live mass is far below these numbers; no posterior is
computed from a taxonomy.

### A. Face-to-face identical blocks

- **A1 Identity / no-op.** Object grid, operation identity.
  Best literal fit to the depiction (154 rank 1, 160 rank 1).
  Duplicate of the M0 arm of every canonical pipeline: **E6,
  zero coverage** as a lane; its role is the control arm.
  *Falsifier:* a glyph-level asymmetry between the two blocks
  (seat 159, still NOT_RUN — the image is not in the repo), or an
  author statement naming an operation. Neither has occurred.
- **A2 Duplication, restart: X+X.** Two identical faces ⇒ apply
  the grey map to each copy, restart state, concatenate the two
  20-char extracts. Coordinates: count 2 and copy-identity sourced
  by the depiction; object = extract sourced by the frame text
  (selection + order); stage = after extraction. **This form was
  ranked first among doubling forms by agent-154 (rank 2) but is
  absent from agent-152's enumerated 16 forms**, which are X+R,
  R+X, block interleavings of X/R, interleaving prefixes, and
  half-palindromes — every one mixes X with its reverse, none
  repeats X. Seat 134's middle-tile filler repeats a middle
  inside a token frame, a different tuple (object frame, stage
  inside mask), and seat 214 censused 40-char stream prefixes as
  fragments without oracle contact. So A2 is the one class in
  this taxonomy that is both parameter-sourced and not
  oracle-offered in the cited seats. Prior is still weak:
  length 40 fits neither the mask middle (20 = exactly one face,
  agent-056) nor a 51/52 WIF without an unsourced +11/+12
  (agent-056 length table). Specified, not run, in §5.
  *Falsifier:* null on the §5 lane closes A2 for the 152 base set
  only; a hit would be decisive and would credit duplication
  over reversal.
- **A3 Duplication, continuing state: 40-pick continuation.**
  Apply the map across both faces without restarting: cursor/scan
  state and digit cycling continue into the second copy, yielding
  a 40-pick extract ≠ X+X for stateful semantics, = X+X for
  stateless per-anchor semantics (those bases are duplicates of
  A2 and must be excluded, not double-counted). Also named by
  agent-154 rank 2, also absent from 152; seat 151 hashed scan
  extracts at 20 and 52 picks, not 40. Same sourced coordinates
  and same length objection as A2; the restart/continue choice
  is the one coordinate the depiction does not source, so A2 and
  A3 are priced as one class with two sub-forms, not two
  independent chances. *Falsifier:* as A2.
- **A4 Confrontation pairing: X+R, R+X, interleavings,
  half-palindromes.** The two faces read against each other.
  Enumerated null by agent-152 (16 forms × 18 bases, controls
  identical): **E6**. Note the depiction sources identical
  copies, so every A4 form already spends one invented reversal.
- **A5 Overlay / difference of the two faces.** Identical blocks
  ⇒ overlay = identity (A1), difference/XOR = empty. Degenerate
  by the transcription; the only non-degenerate version is the
  asymmetry channel, which is seat 159's NOT_RUN pixel diff.
  **E5 until the image is archived** — no parameter can be
  sourced from an artefact the repo does not hold.
  *Falsifier:* archiving `sources/gemfinderofx-2026-12-11.png`
  and diffing; compression/antialiasing differences do not count
  (agent-160 §3 rank 9).
- **A6 Frame duplication: frame+frame.** Rejected by the
  object coordinate: the faces depict grid blocks, not the mask
  frame, so object = frame is unsourced here (frame+reverse and
  reverse+frame were enumerated by agent-135 category G in any
  case). Length 72 closes against nothing. **Demoted,
  parameter shopping if run.**

### B. Mirror writing

True mirror writing = reversed order **plus** each glyph replaced
by its mirror image. Formally it needs a glyph involution φ on
the alphabet in use.

- **B1 Reversal only, φ = identity.** That is class C, not
  mirror writing. The depiction itself shows readable,
  unflipped glyphs, so φ = identity is the only φ the author
  record sources — and it collapses B into C. **E6.**
- **B2 Glyph involution φ ≠ identity.** **E5, spec
  non-closure:** most alphanumeric glyphs have no alphanumeric
  mirror counterpart in any font, so φ is undefined until a
  table is invented; the table *is* the parameter, and no hint,
  construction fact, or demonstrated tool sources one. Shopping
  over fonts/φ tables is unbounded multiplicity. The sourced φ
  candidates are all already dead or duplicate: Atbash letters +
  `9−d` digits (agent-155 complement census and frames;
  Atbash-mirroring the letter cycle produces excluded `I`/`O`,
  agent-013 via 160 §1), case swap (canonical shaping T4),
  `O`↔`0` (the grey transcription trap, already in shaping
  axes). Token level is proof-dead: `0` is mirror-invariant, so
  `40wv9` is as Base58-invalid as `9vw04` (agents 154, 160,
  193). *Falsifier:* an author-supplied φ (e.g. a worked
  mirrored example) — that would be a sourced parameter and a
  new pre-registration, not a variant of this seat.
- **B3 Mirror writing of prose** (word order reversed, letters
  reversed within words, segments reversed): enumerated by
  agents 135 (category G) and 156 (reversed pools/passphrases).
  **E6.** The 2025 sentence's object is words, which is the only
  fig-leaf this class ever had, and it is spent.

### C. Reversed order, by stage

Reversal at different stages is non-equivalent under cursor/scan
semantics (agent-154 rank 3), so each stage is its own row —
and each is already enumerated:

- **C1 Extract reversed (M1):** half the batches 11–12 cursor
  cube. **E6.**
- **C2 Grey sequence reversed before selection:** agent-092
  mutation axis; seat 151 traversal map; seat 122 backward scan
  equivalence (151 overlap X1). **E6.** Degeneracy note: flipV
  and rot180 both induce exactly this digit order, flipH leaves
  it unchanged (one `O` per row; agent-056) — three "different"
  mirrors, two digit orders.
- **C3 Pool order reversed:** rot180 / both180 readings,
  agents 151, 153, 214. **E6.**
- **C4 Row order / column order reversed:** flipV / flipH,
  agents 151, 153, 214 (7 non-identity dihedral transforms ×
  pair and char grids × 9 streams × 4 shapings, L = 29–40
  census). **E6.** Only flipH is a standing-mirror operation;
  flipV is a horizontal-axis flip and rot180 a rotation
  (agent-154 rank 4) — labelling them "mirror" never sourced
  them, and the census covers them regardless.
- **C5 Pair-internal reversal** (digit before letter, char-level
  flip): char-grid transforms in agents 153/214. **E6.**
- **C6 Segment / word order reversed:** agents 135, 156. **E6.**
- **C7 Descending sorted order rule:** "in what order" does not
  source a sort direction; sorted-order was already a canonical
  axis in the cursor cube / 152 bases. A descending variant
  chosen now is **unsourced, demoted** — it is a grey-semantics
  residual wearing mirror clothes, and grey residuals need their
  own sourced parameter (agent-300 §1).

*Falsifier for C as a whole:* none available short of a hit in a
semantics never run (the match-count interaction, agent-160 §6,
was seat 157's lane and closed with batch 16) or an author
statement naming object + stage. A null in any C row closes that
row only; the rows collectively are why "try reversing it" is no
longer a proposal.

### D. Symmetry axis

- **D1 Grid rectangle axes:** vertical/horizontal axes are
  flipH/flipV (**E6**, C4). Diagonal axes are not symmetries of
  a 21×25 / 21×50 rectangle; transpose/anti-transpose are
  bijections onto the transposed rectangle and were censused as
  such (agents 153, 214). **E6.**
- **D2 Mask / frame axis:** the 36-char mask axis (between
  positions 17/18) maps neither token slot onto the other; the
  52-char 11+5+20+5+11 axis predicts a reversed second token,
  contradicting the author's both-forward mask. Enumerated by
  agent-155 (palindrome census vs type-preserving shuffle;
  mirror-frame grind, both token modes). **E6**, and
  contra-indicated by the artefact.
- **D3 Extract palindrome axis:** X+R / R+X / half-palindromes,
  agent-152. **E6** (= A4).
- **D4 Colour-class partner axis:** mirror partners of M/G/N/O
  pairs, agent-158 census. Colour is a pure function of letter
  and letter of cycle phase, so partner structure is forced
  arithmetic, not a channel (agents 154, 160 rank 8). **E6.**
- **D5 Off-centre axis / glide reflection / affine reflection
  x → a−x:** the offset `a` (or glide translation) is the
  parameter, and nothing sources it. With wrap-around, every
  such reflection is conjugate to the centred one via a
  translation — i.e. a start offset, already the territory of
  mirror starts / scan starts (agent-129 via 151) — so it is
  **E6 in disguise**. Without wrap it needs a clip/pad rule for
  cells mapped off-grid: invented, **E5**. An axis "along the
  grey diagonal" is not a straight symmetry axis of the
  rectangle (the `O` diagonal is broken by the empty row 19,
  agent-056); reflection across the grid diagonal is transpose,
  D1. *Falsifier:* an author-named axis position; absent that,
  sweeping `a` is exactly the parameter shopping ROSTER4 forbids
  for this seat.
- **D6 Algebraic mirror:** key negation −d flips the compressed
  pubkey prefix 02↔03; target starts `03`, so the mirror key is
  refuted without checking (agent-154). Digit-reversed scalar
  needs a format (decimal/hex, width) that nothing sources:
  **E5/demoted**. Negation as a *search* symmetry belongs to
  the BSGS seats (347), not to this hint; composing mirror +
  Shanks needs a linking parameter no record supplies.

### E. Cross-hint compositions

Mirror+skip (agent-157), mirror+colour (158), mirror+frame
spelling (135), mirror+doubling (152): enumerated, **E6**. Any
further composition (mirror+rainbow, mirror+BSGS) multiplies two
demoted themes and inherits both nulls; the composition itself
is the invented parameter. Demoted unless an author statement
links the themes operationally.

## 3. Coverage statement (what is new here)

- **New coverage: none.** This seat checks 0 candidates and
  claims no count. Every class above is E6 (duplicate of a
  cited enumeration), E5 (does not close without an invented
  rule), demoted (unsourced coordinate), or A1 (the null).
- **One residual identified, not run:** A2/A3 (identical-copy
  duplication, restart and continuing sub-forms) — sourced
  count/object/stage, absent from agent-152's form list and from
  the dihedral census (214 streams are continuing picks censused
  as fragments, not X+X, and were never oracle-offered).
  Accidental string equality with other lanes cannot be excluded
  from the armchair; a dedupe artefact is owed before any run,
  and duplicates found there are E6, not coverage.
- **One archival falsifier outstanding:** A5 / seat 159. The
  identical-blocks premise of the whole taxonomy is
  transcription-level until the 2026-12-11 image is archived
  and diffed. If the blocks differ at glyph level, A1's prior
  collapses and this file must be revisited; if identical, the
  taxonomy stands as written.

## 4. Priors and falsifiers, consolidated

Prior mass (judgement, §2 table): identity/imagery 0.70,
reversal 0.10, duplication 0.08, axis/palindrome 0.05, glyph
0.02, other 0.05. Falsifiers that would move any of it, in
decisiveness order: (i) oracle hit in a pre-registered lane;
(ii) glyph-level face asymmetry in the archived image;
(iii) author statement naming object/operation/axis (a sourced
parameter — routes to one bounded follow-up per agent-350 §2,
not a sweep); (iv) §2-grade control separation on a
direction-sensitive metric (agent-160 §2: mirror-blind metrics
like Base58-clean rate attribute nothing to mirror). Absent
these, mirror stays **imagery-only** (agent-193) and this
taxonomy is LR = 1 for direction: no K/P/N movement, no grey or
generator reopening by resemblance.

## 5. Residual lane specification (pre-registration candidate only)

For seat 350 / the coordinator to admit or decline; **not run,
not authorised here**. If admitted, it must run exactly as
specified or be re-registered:

- **Bases:** agent-152's exact 18 base extracts per family
  (agent-130 §4 numbering as listed there), identity form.
  No new base, semantics, or shaping may be added — that would
  be shopping on the base coordinate.
- **Forms:** X+X (A2) for all 18 bases; 40-pick continuation
  (A3) only for stateful cursor/scan bases, stateless bases
  excluded and counted as excluded-duplicates. No frame
  variants, no interleavings, no length repairs: the 40-char
  length objection (agent-056) is part of the prior, not a
  problem to engineer around.
- **Lanes:** sha256 and sha256d of each form (canonical E1/E3).
  No literal-WIF gate: 40 chars is not 51/52, gate evaluations
  = 0 by construction, asserted and printed.
- **Controls (mandatory):** M, G, N digit/anchor sequences and
  shuffled grey (`random.Random(20261211)`), identical pipeline,
  counts separate, never merged, never searched beyond the
  identical lane, never fragment yield.
- **Cap arithmetic:** ≤ 18 bases × 2 forms × 2 lanes × 5
  families = **360 offers**, hard cap 20,000, truncated = 0 by
  construction; duplicates (incl. A3=A2 collapses and any
  dedupe-artefact collisions) counted, not suppressed.
- **Metric:** hit only. Hash output has no separation metric;
  near-misses and clean-rate differences are noise
  (agent-350 §2(4), agent-160 §2). A 40-char form is a hash
  preimage here, **not** an E7 fragment yield; if anyone wants
  it as a fragment, census + tier admission (agent-350 §4,
  Batch 37) is owed first and this specification does not
  provide it.
- **Reading, fixed in advance:** hit ⇒ solved by that
  base/form/lane, sealed-hit protocol, counts only. Null ⇒
  A2/A3 dead as enumerated for the 152 base set; duplication
  then joins reversal and axis as enumerated-null, and the
  identical faces retain only the A1 reading. No widening of
  bases, forms, or lanes after a null — that is a new demoted
  class (agent-350 §1).

## 6. Verdict

Mirror formalised is mirror exhausted: of the four readings this
seat was assigned — face-to-face identical blocks, mirror
writing, reversed order, symmetry axis — three decompose
entirely into censused dihedral/reversal/palindrome transforms
(E6, zero coverage), proof-dead forms, or spec non-closures
needing an invented glyph map or axis offset (E5). The fourth,
identical blocks, sources exactly one non-duplicate class —
duplication X+X / continuing-40 (A2/A3) — which agent-154
ranked and agent-152's form list omits; it carries a weak prior
against a real length objection and is specified in §5 as a
bounded, controlled, hit-only closure lane for the synthesis to
admit or decline. Nothing here revives mirror as a mechanism,
moves K/P/N, or licenses an axis/glyph/offset sweep. The two
observations that could change this remain what agent-160 §4
said they were: a hit, or the author naming the operation —
plus, still outstanding since batch 16, archiving the
2026-12-11 image so seat 159's diff can run.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
