# Agent 193/200 — Hint cross-check v2: every theme vs Round 2 evidence

Status: NOT SOLVED. **Candidates checked: 0. Hits: 0.**
Desk analysis only; no local run, no script, no other file touched.
Sources: `HINTS.md` (28 rows; 26 posts / 31 hint records), `sources/`
chronology (27 `.md` records; the 2026-12-11 grey-map image itself is
absent from the repo — batch-16 README / seat 159 archival gap),
agent-098 (Round 1 cross-check), seats 160/170/180 (demotions),
182/186/187 (author models, literalness budget), batch READMEs 11–19.
Batch-19 CI was still pending at its README, so seats 181–190 are
cited as pre-CI verdicts, not CI results.

## What changed since agent-098

Agent-098 scored the grey-map hypothesis **+10.5/27** (excluding its
own defining hint) on narrative consistency, and warned the score was
not evidence: grey had never beaten M/G/N controls. Round 2 spent
~90 seats testing exactly the mechanisms the hints seemed to name,
all hits 0:

- Grey-map cross-product, 960 combos exactly once (batches 11–12,
  CI green: real 334+270, controls 1,208+990).
- Scan/selection semantics (batch 13, CI green: real 6,035,
  controls 23,464).
- Mask-middle 36-char frame (batch 14, CI green: real 9,304,
  controls 36,848) — demoted to **weak** (agent-140).
- Digit generator: not identified, provenance-only (batch 15).
- Mirror: **imagery-only** (batch 16, CI green, 37,565 checked;
  seat 160 pre-registered demotion).
- Rainbow: **vocabulary-only** (batch 17, CI green, 53,247 oracle
  checked; seat 170).
- Shanks/BSGS: **pointer-only** (batch 18, CI green; seat 180,
  NO-GO, ~117 bits short of the run ceiling on the best constraint).
- Batch 19 (pre-CI): author models (182/186), solvability audit
  (187), and one correction that matters here — seat 190: a known
  36-char WIF fragment at interior placement is *not* prefix-gated
  (~2^23.556 at centred p=8, no attainability gate); quote 173+190,
  not 180, on fragment pricing. 20-char/token verdicts unchanged.

So v2 does not re-score narrative fit — 098's arithmetic stands for
what it measured. V2 reclassifies each theme by what kind of content
survives contact with that census.

## Classification scale

- **Literal** — names an executable step with its input object;
  failure of a pre-registered instantiation counts against it.
- **Metaphor** — names a real step by analogy (e.g. "rainbow table"
  for a hashing step); content survives translation, parameters don't.
- **Vocabulary-only** — concept name with no step attached
  (seat 170's demotion target).
- **Imagery-only** — picture/GIF framing with no operation
  (seat 160's demotion target).
- **Pointer-only** — directs attention to a locus or a conditional
  finisher whose input does not exist yet (seat 180's target).
- **Misdirection** — actively steers to a false mechanism. Requires
  evidence of intent or of a mechanism known-false when stated;
  demotion alone does not earn this label.
- **Unfalsifiable** — no observation short of confession/solve could
  refute it (seat 186 classes F0/F1; ~15 of 28 rows).

A theme can carry a primary and a secondary class; the table gives
both where the record forces it.

## Theme-by-theme table

| Theme (records) | V2 class | Operational content left? | Round 2 evidence |
|---|---|---|---|
| **Rainbow / rainbow table** (8 rows, 2024-12-22 → 2026-12-08) | **Vocabulary-only** (secondary: metaphor for hash/search step; early negation = pointer to grey cells) | **No**, as a table. Literal lookup cannot start: no target hash, plaintext space, or reduction functions ever supplied (170 §2; batch-17 README: single-target table strictly dominated by enumeration, DP-TMTO dead, `#` plate a parameter-free pun, seat 169). Residue is two already-known ingredients: "ignore colours, use grey" and "a hash/search step exists" — both inside the grey-map hypothesis, neither a separate mechanism (170 verdict). | Batch 17 CI green, 53,247 checked, hits 0; demotion pre-registered by 170, applied in README. Revival only via author-supplied hash/space/target (170 §5.5). |
| **Shanks / BSGS** (2 rows, 2025-01-06/13; never revisited) | **Pointer-only** (secondary: unfalsifiable as "very important") | **Conditional only.** BSGS is a mathematically valid finisher the moment a bounded set exists; none has been published or derived. Best constraint (token twice) 48.7 bits vs ≥176 needed — ~127 bits short (180; 187 §4). Alternative Shanks readings dead by author's own disambiguation (batch-18 README: Tonelli-Shanks, SQUFOF). Seat 190 reopens one door: *if* an extraction ever yields a true 36-char fragment, interior-placement completion is ~2^23.556, not dead — but no seat has produced a fragment known true, and a 20-char fragment can never power BSGS at any placement (173 via batch-18 README). | Batch 18 CI green, hits 0; 180 NO-GO checklist unmet on items 1–3. |
| **Mirror** (2 rows: 2025-01-04 sentence; 2026-12-11 image) | **Imagery-only** (secondary: unfalsifiable sentence) | **No.** The 2025 sentence names no object, axis, or operation; the 2026 image depicts identity/duplication (grid identical both faces), not reflection (160 §1; 154). Token/glyph mirroring proof-dead (`40wv9` as Base58-invalid as `9vw04`); reversal/doubling/dihedral/layout readings enumerated null; mirror is a permutation of a grey substrate that has never beaten controls, so there is no signal to amplify (160 §2). Caveat: identical-blocks claim is transcription-level only — image not archived, seat 159 pixel diff NOT_RUN (batch-16 README). | Batch 16 CI green, hits 0; demotion pre-registered by 160. |
| **Skip / every-Nth** (1 row, 2026-03-01, hedged "there could be") | **Pointer-only** (secondary: unfalsifiable as stated — 186 F0/F3 boundary) | **Family only, no parameter.** No N, no sequence, no start ever given; the hedge makes it a guess in form (182 §4). Fixed-interval selection lanes were enumerated in batch 13 scan semantics and mirror+skip (batch 16), hits 0, grey never control-beating. It remains *compatible* with a hand-extraction construction (187 §2: counting every Nth is hand-feasible) but specifies nothing a solver can execute that batches 13/16 didn't already cover. | Batches 13/16 CI green, hits 0. Revival needs N + sequence from author. |
| **Grey map** (1 row, 2026-12-11; digits `10219675314392290314`) | **Literal-weak** — the only operational hint in 720 days (186 §1.1, §3 F3-weak) | **Yes, but underspecified.** It names an operation (selection + order), kills a rival (shifts), and is the sole hint that could straightforwardly be wrong. Pool, indexing base, digit-vs-pair, order rule, output type/length/alphabet all remain open (098 residual 2; 187 §6: the gap is exactly this rule). Every fully specified instantiation in batches 11–14/16 missed, and grey has never beaten M/G/N/shuffled controls in any pipeline — so the hint is live as a *shape*, unconfirmed as a mechanism, and any failed instantiation is absorbable by re-choosing an open axis until one is pre-registered (186 §3). | Batches 11–14, 16 CI green, hits 0; extraction function still unknown (099 via 170/180). |
| **Token / mask** (`9vw04` twice; 36-char example 2025-01-02; `0`-in-WIF 2026-11-16) | **Literal-in-preimage only**; literal-in-WIF is **provably false** (186 F2); as a WIF claim, secondary class unfalsifiable-by-immuniser | **Shape constraint only.** Base58 excludes `0`; WIF is 51/52 chars, mask is 36 (PUZZLE.md contradictions 1–2). The one locus where token-twice + `0` + lowercase are all legal at zero author cost is a 36-char passphrase/preimage frame `[6][9vw04][20][9vw04]` hashed to the scalar (137 via 187 §3; 182 P1). That frame was deep-dived in batch 14 and demoted to weak (140); head-6 unsourced, middle-20 never control-beating. As a *filter* on outputs it is tens of bits against a ≥176-bit requirement (160 §7) — no search consequence. | Batch 14 CI green, hits 0. Token-as-misdirection (184, pre-CI) unproven; do not label misdirection. |
| **Spelling / face-value** (2025-01-13; 2026-11-21 ×2) | **Unfalsifiable immuniser** (186 §3), with one operational residue | **Meta only.** "Spelling incorrect on purpose" (burst 1, pre-registered device) licenses the `O`/`0` conflation — that much is real content, already consumed by the grey reading. The 2026 pair ("technically not 'correct'", "not taking things at face value") was issued *in reply to* the Base58 refutation, converting a provably false literal claim into indirection (186 §3). It predicts nothing, excludes nothing, and is the licence doing the work in 098's score. Whether "Brian"/"hit"/"imagine" encode anything beyond wordplay: no evidence either way (182: wordplay-first author). | No CI lane can test it; that is the finding. |
| **Brian / no-software** (2025-01-09; vs "Grind" 2026-02-13, AI/math 2026-11-24) | **Literal only under deterministic extraction; otherwise metaphor** (brainwallet pun, 182 P1) | **As a constraint, yes; as a step, no.** If literal, residual unknown must be ≲10–13 bits and BSGS/rainbow/hash-search are all excluded (187 §1–§2, hand bound). That is a real, falsifiable-in-principle restriction on construction shape — and it is jointly unsatisfiable with literal BSGS/rainbow (187 §5). Chronology (Brian → BSGS "very important" 4 days later → grind/AI/tools-site in 2026) reads as scope drift or story change (187 §4); the 2026 hints concede tools whatever was intended. | No by-hand pipeline constructible today; obstruction is the extraction rule, not compute (187 verdict). |
| **Bingo / word-search** (BINGO GIF 2026-11-27, reply to lowercase objection) | **Imagery-only / locus confirmation** (186 §1.1) | **No.** A GIF with no text, answering a precise question (how does lowercase `9vw04` fit an uppercase grid?) by confirming the locus and withholding the mechanism. Word-search embedding as a construction (182 P3) was enumerated via batch-13 scan semantics + batch-16 dihedral readings, hits 0, and carries a construction-level objection: embedding a real WIF in an uppercase grid destroys case information the solver cannot recover. | Batches 13/16 CI green. The GIF itself tests nothing. |
| **privatekeys.pw endorsement** (2026-12-09) | **Pointer-only** | **No.** "A good starting place" + link; no parameter, no stage, no claim about what the site provides for this puzzle (098 row 27: Neutral; 186 F0). Consistent with every author model (182 P6 grind expectation; 186 Model A resource endorsement; engagement). It endorses a *venue* for search, which presupposes a search space nobody has derived — same missing-input problem as Shanks/rainbow, one level removed. | Nothing to run; no lane opened or closed by it. |
| **Closeness claims** ("He's close" 2025-01-13; "really close" 2026-11-21; "leeway" 2026-11-24; "headway" 2026-12-08; "so so close" 2026-12-09) | **Unfalsifiable** (186 F0, social proof) | **Zero.** No method, name, or artefact ever disclosed (098 rows 12/23/26 Neutral; 186 §2 curve 2). Four claims in 18 days of burst 2 with rising superlatives and flat specification is the retention signature (186); the one checkable substrate — this programme, ~190 seats, hits 0, no control-beating extraction — bounds their weight as progress signal. Batch 19 community mining (185, pre-CI): no public close-call corroboration since Round 1. | Carry zero progress weight in any future seat unless a method is disclosed (186 Next 2). |

**Misdirection: no theme earns the label on current evidence.**
Demotion (mirror/rainbow/Shanks) shows a theme carries no mechanism,
not that it was planted to deceive; grey-as-misdirection and
token-as-misdirection were run as adversarial seats (183/184, pre-CI)
precisely because the control census already covers the trap — M/G/N
drivers were oracle-checked through every grey pipeline, hits 0
(batch-19 README). Under 186's models, flawed-but-fixed construction
(~50%) and no-fixed-solution (~30%) both predict this record without
deliberate misdirection; expert metering (~20%) predicts it worst.

## Which hints still carry operational content?

Exactly **one and a half**:

1. **Grey map** — operation named, rival killed, axes open. It is
   the only hint whose failure could count against the author, and
   only once an instantiation is pre-registered with controls
   (098 next step; 186 §6 dummy-example ask).
2. **Token/mask shape** — a 20-char middle inside a 36-char frame is
   a concrete, testable shape; batch 14 tested it to weak. It
   survives as a *frame to fill* if a control-beating middle ever
   appears (140 revival terms via 160 §6), not as evidence.

Everything else is vocabulary, imagery, pointer, immuniser, or
social proof. That is the v2 delta from 098: the narrative fit is
unchanged, but Round 2 converted eleven themes from "partial fit"
into named non-mechanisms, each with a pre-registered demotion and a
stated revival condition. Repetition never converted into
specification (186 headline) — rainbow said eight times supplied
fewer parameters than grey said once.

## Joint satisfiability: one construction, which clusters?

Seat 187's literalness budget: at most one hint cluster can be
literal, because each literal cluster excludes the others. Scored
against Round 2, four coherent packages remain — three constructions
and a null. "Satisfiable" means internally consistent, not evidenced;
all four are consistent with hits 0, which is the problem.

| Package | Literal | Demoted to non-literal | Status after Round 2 |
|---|---|---|---|
| **A. Brainwallet / preimage** (182 P1; 187 Model I) | Grey map (extracts middle-20), token/mask (in preimage), spelling/`0`/lowercase (legal in passphrase), Brian except one hash | Rainbow = vocabulary for hashing step; Shanks = name-drop/pointer; mirror = imagery; bingo = locus; closeness = unfalsifiable | Best construction fit; **spent as enumerated** (batches 11–14; 182 KDF lane pre-CI). Commits author to passphrase derivation at key generation ≤2021 — a 2024 author cannot retro-design a hash preimage of a 2021 key (187 §3). |
| **B. Known-WIF retrofit extraction** (187 Model II; 182 P3 shape) | Brian (fully, for discovery), grey map and/or skip as selection rule, bingo/word-search as embedding | Token literal (needs `9vwo4` repair or each-char-twice), mask length (illustration), rainbow/Shanks algorithms, `0`-as-is | Hand pipeline exists as template with one blank step (187 §2/§6). Uppercase-grid case-loss objection stands (182 P3). Extraction rule unidentified after batches 11–13/16. |
| **C. Fragment + search finish** (187 Model III) | Grey map yielding a fragment, Shanks as conditional finisher, grind/privatekeys as venue | Brian (false), rainbow table literal (still no target hash), token literal | Not executable as specified: 20-char fragment dead at any placement; needs a true ≥36-char fragment (190 interior pricing) that no extraction has produced, or ~117+ bits nobody has derived (180). The only package where Shanks could regain operational content — via seat 190's reopened interior-36 census, not via the hint. |
| **D. Null — flawed intent or no fixed solution** (182 P2; 186 Models B/C ~80% combined) | Nothing need be literal; grey-map sentence is intended-but-unverified (B) or reactive adoption (C) | All themes vocabulary/imagery/pointer/unfalsifiable, exactly as classified above | Predicts the observed record best: parameter-free algorithm names, stock imagery, endpoint impossibilities, deflection answers, hits-0 census (182/186). Falsifiable only by a control-beating extraction or an author parameter — neither has occurred. |

Jointly **unsatisfiable** combinations, for the record: Brian-literal
+ BSGS/rainbow-as-algorithms (187 §5); token-literal-in-WIF + Base58
(proof-dead, not merely untested); rainbow-table-literal + anything
(no target hash exists to look up, 170 §2); mirror-as-reflection +
the author's own identical-blocks depiction (160 §1, transcription
caveat noted). Any future seat proposing a construction must declare
which package it inhabits and which cluster it spends as literal —
proposals that quietly draw literalness from two packages are
refuted before CI.

## Verdict

Hint cross-check v2: of eleven themes, one is literal-weak (grey
map), one is a demoted shape constraint (token/mask), three are
formally demoted non-mechanisms (rainbow vocabulary-only, mirror
imagery-only, Shanks pointer-only), and the rest are pointer,
imagery, immuniser, or unfalsifiable social proof. No theme is
proven misdirection. Agent-098's +10.5/27 stands as narrative
consistency and must not be quoted as support: Round 2's census
(~90 seats, batches 11–18 CI green, hits 0 throughout, grey never
control-beating) is what the hints' operational content was worth
when enumerated. The puzzle's entire remaining hint-derived content
is: *grey digits select characters in some order, possibly into a
36-char token-twice frame* — plus four mutually exclusive packages
for what that could mean, of which the null currently fits best.
Candidates checked: **0**. Hits: **0**. NOT SOLVED.

## Next

1. No further theme seats absent a revival condition (160/170/180
   §5.5 lists are exhaustive); the discriminating observation is an
   author parameter, best asked as 186 §6's dummy worked example or
   output type+length+alphabet — which also decides package A vs B
   vs C in one answer.
2. The one hint-independent lane Round 2 reopened is seat 190's
   interior-36 fragment census + owner-PC union MITM; it belongs to
   package C and should be labelled as such, not as Shanks evidence.
3. Synthesis seats: quote 098 for narrative fit only, this seat for
   operational content, 186 for falsifiability, 187 for the
   literalness budget. Closeness claims carry zero weight.
