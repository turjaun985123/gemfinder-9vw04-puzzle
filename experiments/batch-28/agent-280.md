# Agent 280 — Batch 28 synthesis design: encoding-zoo close rules, verdict procedure, Batch 29 entry gates

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Synthesis/design
only: no search, no script, no local run, no candidate constructed,
checked, or printed. No commit from this seat. **No author contact
from this seat, and none authorised by this file.**

Sources read for this seat, by assignment: `README.md`, `PUZZLE.md`,
`HINTS.md`, `agents/ROSTER3.md`, and the batch READMEs for batches
21–27; plus `experiments/batch-27/agent-270.md` (the gates this
batch runs under) and `experiments/batch-23/agent-230.md` (the
conditional-verdict template) in full.

**Sibling status at writing:** seats 271–279 have not landed in
`experiments/batch-28/` (directory empty at writing); their results
are unknown here and nothing below asserts, predicts, or pre-counts
them. Per ROSTER3: 271 base conversions of the digit stream, 272
pair→byte encodings, 273 colour-as-data retest, 274 stego round 2
(image LSB/palette/metadata), 275 grid as QR/barcode-like matrix,
276 phonetic/word encodings of pairs, 277 coordinate (row,col)
streams, 278 musical/keyboard encodings, 279 encoding likelihood
ranking (author-plausibility prior). This file fixes, in advance,
how whatever they produce must be judged. A seat with no landed
result stays **undecided**, never interpolated as a null.

## 0. State entering Batch 28 (not re-litigable by encoding work)

- Cumulative programme: **270 seats** (batches 21–27 each 10/10
  ran). **Hits 0, NOT SOLVED.** Prize unmoved as of 2026-12-12
  (batch-27 README, seat 269, two explorers).
- Batch 27 close: **SURFACE-NULL** (public index; CI 48930438893
  GREEN after red 48930400844; oracle 0). No new operational item;
  aggregators lag the repo; X replies unindexed (live-browser check
  flagged to parent, still open as a surface caveat, not an
  encoding input).
- Direction: **D-BOTH-STRAINED / NULL LEADS**, judgement weights
  **K ≈ 6.4%, P ≈ 5.5%, N (operational null) ≈ 88.1%** (seat 259,
  carried through batches 26–27). Key-first K-STRAINED (batch 25),
  puzzle-first P-STRAINED (batch 26); neither is rescued by the
  other's strain, and neither is rescued by an encoding that merely
  *can* be applied to the artefact.
- Grey: demoted. Batch-23 nine residual cells all null; grey never
  beat its controls (batch-22 F = 169 real vs 202/254/267/228
  controls). The 2026-12-11 grey sentence ("they're a map… which
  characters to take, and in what order", HINTS.md) has no stated
  mechanism left with meaningful prior. Colour work in this batch
  (273) does not reopen grey unless it meets grey's own trigger
  (§3).
- Generator: **CLOSED, provenance-only** (seat 240; batches 24's
  simple RNG/spreadsheet/constrained models rejected as sole
  mechanism). An encoding that fits the digit stream is not a
  generator identification and does not reopen it.
- MITM/fragment lane: design READY, real run NO-GO until seat 210's
  gates are evidenced and the owner approves a session; Run A
  frozen R0, L = 36, grand-union F = 169, placements p = 2..9
  (seat 220). Encoding yields from this batch never join R0
  retroactively and never delay Run A (§4).
- Flip discipline (agent-260 §4 via agent-270 §0, pre-registered):
  flipping N off the top needs LR ≥ 20 (K over N) or ≥ 30 (P over
  N), reachable only by (i) a pre-registered control-beating
  extraction, (ii) a parameter-bearing author answer, or (iii) a
  hit. Theme hints, closeness claims, and GIFs are LR = 1. This
  batch is a possible instance of (i) and of nothing else: its only
  verdict-moving outputs are a hit, or a separation that passes §2
  in full. Everything else is bookkeeping, pricing, or null.
- Owner decisions A (author ask) and B (MITM Run A session),
  agent-270 §5, remain open, parallel, and ungated on this batch.
  Batches 28–30 must not delay, re-rank, or substitute for them.
  Until approval: no author contact, no MITM run — including via
  Batch 28 seats.

**The question Batch 28 can answer is narrow:** does any
pre-registered encoding of a stated input stream produce output
that separates from matched controls on a pre-registered metric,
at a multiplicity price the whole zoo has paid? The zoo's structural
hazard is the opposite of the grey lane's: encodings are unbounded,
so *some* encoding of *some* stream will always produce
clean-looking output. Compatibility is free and earns nothing. A
batch of clean nulls is a clean, expected-possible result and must
be stated plainly, not padded with "interesting" near-misses.

## 1. Hard boundaries (all seats 271–279)

- **Entry gate (agent-270 §4, per seat, before any check):** named
  encoding, author-plausibility prior (279's ranking applied
  *before* results, §5), declared cap, declared controls
  (M/G/N/shuffled or matched null streams), declared separation
  metric. A seat missing any of the five is design-only and checks
  0 candidates; its file must say so. A cap or control invented
  after seeing output demotes the seat to inconclusive (§3), it
  does not repair it.
- **No post-hoc rescue.** Offsets, endianness flips, wrap/modulus
  rules, tokenisations, alphabets, lexica, or variant choices
  selected after a null or a near-miss define a *new, demoted*
  encoding (agent-230 O5/G3 generalised). It enters the ledger as
  residue and needs its own pre-registration and prior; it is not
  the same seat's result and does not inherit the seat's cap.
- **No author contact, no surface mining.** This batch reads the
  artefact and the repo record only. A "new hint" noticed en route
  is reported to the parent as a surface item, not folded into an
  encoding prior.
- **Counts, not keys.** No candidate string, fragment, scalar, or
  derived byte sequence is printed in any seat file or README —
  counts, lengths, alphabets, and dedupe hashes only. If a
  candidate verifies, the sealed-hit protocol applies (§3,
  ENC-SOLVED): token + counts only leave the machine; key/WIF
  never printed, committed, or logged. Standing law, no exception
  for "the encoding produced it".
- **Controls are never searched and never yield.** Control streams
  exist for attribution and separation only (seat 220 D4). A clean
  control output is the null distribution doing its job; it never
  enters a fragment tier, an oracle queue, or a follow-up seat.

## 2. What counts as signal (definitions, fixed in advance)

### 2.1 Output classes — declare before checking

Every seat declares exactly one primary output class; the class
decides what evidence is even possible:

| Class | Output | What can count |
|---|---|---|
| **Direct** | WIF-shaped / scalar-shaped candidate | Hit, or §2.2 separation on a stated gate metric |
| **Fragment** | Base58-clean extract at a stated length | §2.2 separation on yield rate; otherwise yield-only pricing (§4) |
| **Hash-input** | String/bytes fed to a hash lane | Hit only. Hash outputs are avalanche noise: near-misses, clean-looking digests, and partial matches are non-signal by pre-registration |
| **Structural** | Payload with internal redundancy (QR error correction, stego container header/checksum, barcode check digit) | §2.3 structural decode; a parse without redundancy is compatibility |
| **Readable** | Text/words/notes/keystrokes claimed meaningful | §2.2 separation against a frozen lexicon/scoring rule; eyeball readability is LR = 1 |

A seat that drifts between classes after seeing output (fragment
yield re-narrated as readability, hash near-miss re-narrated as
structure) is inconclusive for every class it touched.

### 2.2 Separation bar (agent-270 §4, made mechanical)

A separation exists only if **all** of the following hold:

1. **Pre-registration:** encoding, input stream, variant list,
   metric, and direction were frozen in the seat file before the
   run, with the author-plausibility prior stated (§5). Variants
   discovered mid-run are counted in the multiplicity price or the
   seat is inconclusive — there is no third option.
2. **Matched controls:** the identical pipeline run on controls
   that preserve everything the encoding does not claim to read
   (e.g. shuffled digits preserving digit distribution; colour-label
   permutation preserving colour counts; shuffled pairs preserving
   the letter cycle). A control that destroys structure the real
   stream has for unrelated reasons manufactures separation and
   voids the claim.
3. **Beats each control, priced for the zoo:** separates from
   *each* control family, Bonferroni-corrected for every
   (encoding × variant × metric) triple examined **in the whole
   batch**, not per seat. The coordinator sums the declared triple
   counts from 271–278 before any p-value is quoted; a seat quoting
   an uncorrected or per-seat-corrected p has quoted nothing.
4. **Thresholds (agent-270 §4, unchanged):** corrected p < 0.001,
   excess ≥ 5 over the best control, rate ratio ≥ 3×, and — for
   direct/fragment classes — WIF-like, case-resolved output.
   Base58-clean passers alone, near-misses, and "clean-looking"
   outputs are non-signal.
5. **Resolvable p:** p < 0.001 must be attainable by the declared
   null method. Four control streams cannot yield an empirical
   p < 0.001 (grey outside a 4-control range is p = 2/5 per metric,
   seat 139 via agent-230 G2); a seat relying on empirical tails
   needs enough control replicates to resolve the threshold, or an
   analytic null distribution stated in advance. "Beat all four
   controls" is a description, not a separation.
6. **Not single-variant-carried:** the effect is not carried by one
   sub-variant that was itself selected post-hoc (agent-230 G2(c)).
   If removing the best variant kills the effect and that variant
   had no prior reason to be privileged, the result is multiplicity,
   not mechanism.

Passing 1–6 promotes exactly that encoding to a flip candidate
under agent-260 §4(i), reported to the parent **before** any
widening. It authorises one bounded, pre-registered follow-up sized
to the mechanism — fragment census of its extracts and/or author-ask
wording — and explicitly does **not** authorise sweeping neighbouring
parameters, which would manufacture the multiplicity the bar just
excluded. A p-value is not an LR: the follow-up proposal must state
the LR arithmetic (prior from 279, multiplicity price, effect size)
against the §0 flip thresholds, and must say which of K or P the
mechanism would support and why; an encoding separation that cannot
be assigned a construction direction challenges N only through that
arithmetic, never by assertion.

### 2.3 Structural decode (275, 274, and any checksum-bearing form)

A structural claim counts only at the top of this ladder:

- **Parses** (grid can be read as modules, bytes can be read as a
  container): compatibility, LR = 1. Any sufficiently large grid
  parses as something.
- **Decodes** (a standard decoder returns a payload): still
  compatibility unless the payload carries redundancy the decoder
  actually verified.
- **Verifies** (error correction / checksum / check digit passes on
  the real artefact and fails on matched controls at the priced
  rate): structural signal, judged under §2.2 with the verification
  pass as the metric. The control failure rate must be measured,
  not assumed — a checksum that controls also pass at similar rates
  is a property of the format, not of this puzzle.

### 2.4 Author plausibility (the prior is part of the evidence)

"Why this author, this artefact" (agent-270 §4) is a stated prior,
not a rhetorical flourish. Sources that can carry weight: a hint
naming the operation family (rainbow table, BSGS, skip cipher,
mirror — HINTS.md), a construction step the author demonstrably
performed (coloured pairs, letter cycle, token placement), or a
tool the author plausibly used. Ingenuity, elegance, and "a puzzle
author might…" carry none. An encoding with no plausibility source
starts demoted: its null closes little, and its separation, if any,
pays the demoted prior in the LR arithmetic of §2.2. Seat 278
(musical/keyboard) is the expected case: without an author source
it is a census of ingenuity and must be labelled so.

## 3. Per-seat outcome classes and decision rules

Every seat 271–278 lands in exactly one primary class (agent-230
O1–O7 adapted to the zoo); 279 is judged under §5.

- **E1 — Oracle hit.** Solved; sealed-hit protocol; stops
  everything, including Batch 29 planning. Which seat/encoding hit
  is reported; the hitting output is not.
- **E2 — Clean null.** Pre-registered spec run to completion,
  `truncated = 0`, matched controls through the identical pipeline,
  hits 0, no §2.2 separation. Closes exactly that
  (input × encoding × variant list × output class) **as run** — no
  wider. "Base conversion is dead" is shorthand only if the seat's
  frozen variant list was run in full.
- **E3 — Separation, no hit.** §2.2 passed in full (or §2.3
  verifies-tier). Consequence per §2.2: parent report, LR
  arithmetic, one bounded follow-up proposal. Below the bar it is
  recorded as noise with the numbers shown, not as a lead, and the
  seat's primary class is E2 or E6 as applicable.
- **E4 — Truncated / capped / infeasible.** Counts are lower
  bounds; no closure claim may cite the seat until re-run split or
  cap-raised with `truncated = 0`. An infeasibility pricing is a
  result about cost, not about truth. Re-running clean is
  bookkeeping; expanding the spec while re-running is a new
  demoted encoding (§1).
- **E5 — Spec non-closure.** The encoding as stated does not close
  (range overflow, length mismatch, alphabet gap) without an
  invented rule. Demoted, not rescued: no modulus, wrap, padding,
  or alphabet extension invented after the failure counts as the
  same encoding. E5 is not a null and adds no coverage.
- **E6 — Duplicate of enumerated space.** The run re-covers an
  encoding/variant already dead in round 1 or earlier batches
  (renamed axis, reordered variant list). Recorded as duplicate
  with the prior seat cited; zero new coverage; must not be counted
  toward batch exhaustion. Each seat states its overlap check
  against prior encoding work before running; a seat that cannot
  state it has its E2 downgraded to inconclusive.
- **E7 — Fragment yield.** Base58-clean extracts at a stated
  length, no separation. Routed per §4; a clean-count excess below
  the §2.2 bar is never reported as signal, and grey/colour yields
  at or below controls are expected under both hypotheses.

| Seat | E2 null closes | Null does **not** close | Seat-specific rule |
|---|---|---|---|
| 271 base conversions | Stated digit stream × stated bases/endianness/chunking × output class, as run | Other streams (letters, pairs, colours); bases/chunkings not in the frozen list — residue, not a new plausible cell | Controls shuffle digits preserving distribution *and* the letter-cycle pairing the stream was drawn from. Whole-stream conversion vs chunked conversion are distinct variants, priced separately. A converted value that is merely the right byte length is compatibility. |
| 272 pair→byte | Stated pair mapping(s) × stream order × output class | Mappings with different overflow handling; letter-only or digit-only reductions | 26 letters × 10 digits = 260 pair values > 256: the overflow rule (reject / wrap / offset) is part of the spec, frozen pre-run; choosing it after seeing output is E5→demoted-new. Letter index base (0- vs 1-based, cycle order vs alphabetical) is likewise a priced variant, not a free choice. |
| 273 colour-as-data | Stated colour alphabet/order × take rule × output class | Grey-map semantics (separate line, §0); colour readings under other orders | Two control families required: label permutation preserving colour counts, and position shuffle preserving counts — they test different claims. Colour order must come from a stated source (hint, spectrum, artefact frequency), not fitted. Reopens grey only via a §2.2 separation on a grey-map-shaped extraction or a sourced parameter; a colour null neither confirms nor further demotes grey beyond the capped batch update (§6). |
| 274 stego round 2 | The examined file(s) × stated channels (LSB/palette/metadata) as run | The author's original upload, if the repo asset is a derivative | **Provenance gate first:** `assets/puzzle.jpg` comes via the agntn archive (README/PUZZLE.md); the seat states what is known about re-encoding between the X post and the repo file. LSB claims on a recompressed JPEG derivative close that file only, and an LSB "payload" in such a file is presumed compression artefact until §2.3 verifies-tier with controls. Metadata absence in a stripped derivative is E5/inconclusive for the original, not E2. Palette claims state the palette source; a JPEG has no palette to read. |
| 275 QR/barcode matrix | Stated binarisation(s) × module mapping × symbology, as run | Other binarisations/thresholds; symbologies not attempted | Judged on the §2.3 ladder only. Binarisation threshold is a priced variant; scanning thresholds until a decoder fires is multiplicity and the scan count enters the Bonferroni price. Finder-pattern resemblance is parses-tier, LR = 1. |
| 276 phonetic/word | Stated mapping × frozen lexicon/scoring rule × stream | Other lexica, languages, or scoring rules | Lexicon and scoring frozen pre-run; readability judged by the rule, never by eye. The author's purposeful misspelling ("Brian", "hit", "imagine", HINTS.md) is a theme hint, LR = 1 — it does not raise this seat's prior or license a bespoke lexicon fitted to output. Controls: shuffled pairs through the identical lexicon. |
| 277 coordinate streams | Stated (row,col) derivation × reading order × output class, where ranges close | Forms needing modulus/wrap rescue; other grid shapes | Range-closure gate first (agent-230 cell 7 generalised): coordinates exceeding the grid make that form E5/demoted, not E2 and not modulus-rescued. Row-major vs column-major vs serpentine are priced variants; dihedral re-readings already dead in earlier batches are E6 if re-run. |
| 278 musical/keyboard | Stated mapping(s) as run, at demoted prior unless sourced | The unbounded space of note/key mappings — residue by construction | Needs an author-plausibility source (§2.4), not ingenuity. Without one, the seat is census-only in effect: its E2 closes its listed mappings and nothing about the puzzle, and any E3 claim pays the demoted prior in full. Keyboard-shift families (QWERTY offsets etc.) are variants priced individually, not one "keyboard encoding". |

## 4. Fragment-yield routing (E7 from any seat)

- Yields are deduped against R0's F = 169 and against each other
  (dedupe artefact: hash set, counts only), priced by seat 220's
  tiers, and tiered R1b/R2/R3 by length. They never join frozen R0,
  never delay Run A, and never enter a tier on the strength of the
  encoding that produced them — tiering is by length and dedupe
  status only (seat 220 D5/D6).
- Length ≤ 33 yields are deferred with counts (seat 220 R5/R6),
  not searched. Control yields are attribution only, never
  searched (§1).
- A yield is sizing information, not signal. The batch README must
  not present total yield, clean rate, or "encodings that produce
  fragments" as evidence for any construction family.
- Gross vs unique honesty: generated / checked / duplicates /
  truncated / hits / relation_hits per seat, with duplicates
  counted against the batch dedupe artefact, not per-seat in
  isolation. No seat's null or yield is summed with another's as
  unique coverage without that artefact.

## 5. Seat 279 — the ranking is a prior or it is a label

279's ranking has evidentiary force only if it was fixed
independently of 271–278 outcomes:

- **Prior (counts):** ranking derived from HINTS.md / PUZZLE.md /
  construction facts, with per-encoding plausibility sources named
  (§2.4), and no use of sibling results. Applied to seats before
  their results are read, it sets the prior each E3 claim pays and
  the order of any follow-up.
- **Posterior label (does not count as prior):** if 279 read
  sibling outcomes, or cannot show independence, its ranking is
  recorded as a post-hoc ordering for Batch 30 / Round 4 planning
  only. It cannot upgrade a separation, downgrade a null, or
  re-price multiplicity after the fact. Fitting the prior to the
  winner is the zoo's canonical self-deception and voids the E3 it
  touches.
- Either way, 279 checks 0 candidates, and a ranking with no named
  plausibility sources is opinion, recorded as such. Disagreement
  between 279's prior and a seat's self-stated prior is resolved in
  favour of the *lower* prior for LR arithmetic until the parent
  rules otherwise — priors are not shopped.

## 6. Batch verdict states (exactly one at batch close)

There is no "promising", "warm", or "worth another look" state.
Default entering the batch is **ENC-INCONCLUSIVE**; missing
evidence never upgrades a verdict.

| State | Meaning | Entered only by |
|---|---|---|
| **ENC-SOLVED** | A sibling reports an oracle hit (E1). | Sealed-hit protocol; stops everything, verified outside this framework. |
| **ENC-SEPARATION** | ≥1 seat passes §2.2 in full (or §2.3 verifies-tier), no hit. | Pre-registration, matched controls, batch-wide Bonferroni price, thresholds, resolvable p, prior stated — all evidenced in the README. Consequence: parent report + LR arithmetic + one bounded follow-up proposal; pre-empts Batch 29 roster (§7) but authorises no sweep. Other seats' nulls stay null. |
| **ENC-YIELD-ONLY** | No separation; ≥1 E7 yield routed per §4. | Dedupe artefact + tier pricing recorded. No weight moves; grey/generator/direction carry forward verbatim. |
| **ENC-NULL-AS-ENUMERATED** | Every seat that ran closed E2 (or E5/E6, counted honestly below), no separation, no yield. | Effective-coverage statement: e.g. "6 of 8 encoding seats newly closed, 1 duplicate, 1 spec non-closure" — never "encoding zoo dead". The zoo is unbounded; what died is the enumerated list at its stated priors. |
| **ENC-INCONCLUSIVE** (default) | Siblings missing, caps/controls/priors unstated, truncation unaccounted, dedupe absent, 279 fitted to outcomes, or bookkeeping in §8 incomplete. Authorises nothing. | Any material deviation from §§1–5. A batch that is part null, part inconclusive is inconclusive with the null seats listed — nulls do not average away missing gates. |

Per-seat classes (271–278: E1–E7; 279: prior / posterior-label /
opinion) are recorded before the batch state; the batch state is
not a vote. One E3 among seven E2s is ENC-SEPARATION; seven E2s do
not dilute it, and it does not resurrect them.

**Weight discipline:** no Batch 28 outcome except ENC-SOLVED or an
ENC-SEPARATION whose LR arithmetic clears §0's thresholds moves
K/P/N. A null/yield-only batch applies the capped null update at
most Δlog₁₀ N ≤ +0.05 **once for the batch** (agent-270 §4), not
per seat, shown as a Δ table against K 6.4 / P 5.5 / N 88.1.
E5/E6 seats contribute nothing to the update — non-closure and
duplication are not evidence about the puzzle. Grey (demoted) and
generator (CLOSED, provenance-only) carry forward verbatim unless
their own named triggers fired; name the trigger if so.

## 7. Batch 29 entry gates (algebraic lanes, seats 281–290)

Quality gates, not stop orders: the standing order is the owner's.
A lane that cannot meet its entry gate runs in design/census mode
only and says so in its file and the batch README. An
ENC-SEPARATION, a parameter-bearing author answer, or a hit
pre-empts this roster: one bounded pre-registered batch sized to
the mechanism first, then resume. An ENC-NULL / ENC-YIELD-ONLY /
ENC-INCONCLUSIVE outcome neither blocks nor promotes Batch 29 —
algebra does not inherit the zoo's verdict in either direction,
and no Batch 29 lane may present itself as rescuing an encoding
that failed §2 (fitting algebra to a near-miss is post-hoc rescue
with better notation).

**General entry gate (every lane, before computing):** the exact
algebraic object it would produce (interval, relation, constraint,
bound), what would make that object *actionable*, the declared
search/relation space with its multiplicity correction, the null
distribution or chance rate, and the cap. A lane without all five
is design-only and checks 0 candidates.

| Seat | Entry gate specifics | Close rule |
|---|---|---|
| 281 pubkey relation hunt r2 | Relation space declared and deduped against round 1 (renamed relations are duplicates, zero coverage); multiplicity correction over the whole declared space; what a found relation would *do* (interval? fragment constraint? nothing?) stated in advance | A relation at chance rate under the declared null is a null, not a lead. A relation with no stated use is recorded as structure, LR = 1, however elegant. |
| 282 fragment algebra: checksum constraints | Which fragment set (R0 frozen F = 169 vs expansion tiers) and whether the constraint changes Run A's frozen spec — it does not, unless seat 296 re-freezes with reasons | Constraints are priced as reductions in placements/streams, with the arithmetic shown. A constraint derived by assuming a fragment true is priced as that assumption, not as algebra. |
| 283/284 BSGS interval derivation A/B | Derived interval **and** containment argument (why the key is inside it), each stated before any run plan; the two attempts declare how they differ, or the second is a duplicate | Width priced against the standing rule (agent-198 §4 via agent-270 §4): ≤ 2^90 run-eligible, > 2^110 refuse, between = owner decision with measured benchmark. No interval, no BSGS — the seat is a derivation attempt and its failure is a null for that derivation, not for BSGS. |
| 285 Kangaroo distinguished-point plan | Labelled **conditional** unless 283/284 produced a run-eligible interval with containment | Without an interval it is a design document; it authorises no run, no owner-PC ask, and no resource claim. With one, it still needs owner approval and the seat-210-style gate checklist evidenced against artefacts. |
| 286 scalar structure: small factors / smooth parts | Null distribution for the tested structure stated in advance, with the test's power at the declared cap | A smooth part / small factor at chance rate is a null. Structure found by scanning factor sizes until something appears pays the full scan multiplicity. |
| 287 WIF prefix/suffix constraint algebra | Which constraints are format-forced (true of every WIF) vs puzzle-specific; format-forced constraints earn nothing and must be labelled so | Only puzzle-specific constraints that change a priced search (Run A tiers, interval width) count as output; the rest is exposition. |
| 288 hash160 preimage structure lanes | Declared structure space and chance rate; hash-lane discipline from §2.1 applies — near-misses are avalanche noise | Hit or null-as-enumerated; there is no separation metric on hash output. Any claimed structure must state its falsifiable prediction before checking. |
| 289 algebraic MITM variants (split-scalar) | How the variant differs from seat 201–210's frozen design; whether it changes Run A spec (it does not, absent seat 296) | A variant that only re-prices Run A is pricing, recorded as such. Algebraic "fragments" from simulation, surface claims, or Batch 28 yields below tier length never enter a tier. Batch 28 E7 yields feed this seat's pricing only via §4 routing. |
| 290 Batch 29 synthesis | This file's §7–§8 applied mechanically; sibling results unknown at its writing are undecided, never interpolated | Exactly one algebra verdict state (actionable object / null-as-enumerated / inconclusive, mirroring §6 vocabulary); capped null Δ at most once; interval widths with containment status, or "none derived" plainly. |

**Hard interval gate (283–285, restated because it is the batch's
only irreversible-ish ask):** no BSGS/Kangaroo run, plan execution,
or owner-PC request without a derived interval, a containment
argument, width pricing, benchmark evidence, checkpoint/resume and
sealed-hit protocol, and owner approval. An interval obtained by
assuming the conclusion (fragment true, encoding true, grey true)
is conditional arithmetic and must be labelled with the assumption
in every sentence that quotes its width.

**Batch 29 close gate:** 290 records which lanes produced an
actionable object (expected possibly none), per-seat
generated/checked/duplicates/truncated/hits/relation_hits with
gross-vs-unique honesty, and the single verdict state. No
actionable object ⇒ null-as-enumerated; it does not strain or
support either construction family, does not reopen grey,
generator, or the encoding zoo, and applies at most the capped
null update once. Batch 30 then enters under agent-270 §4's gates
(synthesis cites batch verdicts, ledger honesty, MITM final gate
296, Round 4 roster with flip paths) — Batch 29's verdict, whatever
it is, does not substitute for the still-unrun Run A or the author
ask, and 298's decision pack must still lead with them if
unapproved.

## 8. Batch-28 close protocol (coordinator checklist + placeholders)

The batch README must record, before any verdict sentence:

- Actual seats ran: `__/10` (planned ≠ ran); cumulative:
  `270 + __ = ___` programme seats.
- CI run id(s) and verdict, verified at job level:
  `run __________ GREEN/RED, first push / after fix __________`.
  No verdict may rest on a still-running CI state.
- Batch-wide multiplicity price: total declared
  (encoding × variant × metric) triples across 271–278: `____`,
  and the corrected threshold it implies.
- Per-seat bookkeeping (no strings, keys, WIFs, scalars, payloads):

  | Seat | Prior + source stated | Cap | Controls (families, replicates) | Output class | Generated | Checked | Duplicates | Truncated | Hits | Relation hits | Class E1–E7 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 271 base conversions | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 272 pair→byte | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 273 colour-as-data | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 274 stego r2 | ___ (+provenance) | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 275 QR/barcode | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 276 phonetic/word | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 277 coordinates | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 278 musical/keyboard | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
  | 279 ranking | prior / posterior / opinion | — | — | — | 0 | 0 | 0 | 0 | 0 | 0 | ___ |
  | 280 this seat | design only | — | — | — | 0 | 0 | 0 | 0 | 0 | 0 | — |
  | **Batch total** | | | | | ___ | ___ | ___ | ___ | **___** | ___ | |

- Effective coverage in one line: `__ of 8 encoding seats newly
  closed (E2), __ separation (E3), __ truncated (E4), __
  non-closure (E5), __ duplicate (E6), __ yield-only (E7)`.
- Every E3 claim, if any: metric, direction, control families and
  replicate counts, uncorrected and batch-corrected p, excess,
  rate ratio, prior paid, LR arithmetic vs §0 thresholds — or
  "none", plainly. Every E7 yield: length, deduped count, tier
  routed to — or "none".
- Per-seat classes, then the single batch state (§6), vocabulary
  only: `seats ___; batch ___`.
- Any deviation from §§1–5, named with its downgrade consequence,
  in the same README that reports it. Any author contact by any
  seat — there must be none — is a boundary breach, reported as
  such, not folded into results.
- Grey (demoted), generator (CLOSED, provenance-only), direction
  (D-BOTH-STRAINED, K 6.4 / P 5.5 / N 88.1) carried forward
  verbatim unless a named trigger fired — name it if so. Weight
  update, if any, shown as a Δ table; capped null Δ applied at
  most once.
- Owner-decision state (agent-270 §5) in one line each: author ask
  not approved / approved-not-sent / sent / answered; MITM Run A
  gates evidenced/open, not started / started / verdict.
- Hits as a number; if 0, "NOT SOLVED" plainly.

If the close cannot fill an item, the README says so and the batch
state defaults to ENC-INCONCLUSIVE. Missing bookkeeping never
upgrades a verdict.

## 9. What would change my mind

On the zoo: one pre-registered encoding separating from each
matched control at the batch-wide multiplicity price, or a
structural decode that verifies where controls fail — not a
clean-looking output, a parse, a readable-by-eye string, or a
ranking fitted to the winner. On the null's lead: only the flip
instruments (that separation with LR arithmetic clearing 20–30, a
parameter-bearing author answer, a hit); no accumulation of
encoding nulls, yields, or compatibilities reaches those LRs, and
the capped Δ exists precisely to stop nulls compounding into
confidence they did not earn. On grey/generator: their own named
triggers, not colour or digit-stream resemblance. On the puzzle
itself: MITM Run A's verdict or an author worked example — both
worth more than batches 28–30 combined, both awaiting owner
approval, neither gated on this batch.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no search or run was performed. Sibling results were not read,
predicted, or counted. The author was not contacted.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Coordinator: fill §8's placeholders from seats 271–279 and batch-28
CI, apply §§2–6 mechanically (batch-wide multiplicity price first,
per-seat classes second, single batch state last), route any E7
yields per §4, and hand Batch 29 the §7 entry gates. Parent: keep
agent-270 §5's two owner decision lines (author ask; MITM Run A
session) in front of the owner explicitly and in parallel —
approval needed for both, contact and run prohibited until then.
Carry grey (demoted), generator (CLOSED, provenance-only), and
D-BOTH-STRAINED weights forward unchanged absent a named trigger.
No commit or push from this seat.
