# Agent 339 — Tool-class prior synthesis: named tool / narrowed class / provenance null, LR priced (Batch 34)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pre-registration /
synthesis only: no script, no simulation, no local run, no candidate
constructed, checked, or printed, no author contact, no shared file
edited, no commit from this seat. Counts only.

Sources read for this seat, by assignment: `experiments/batch-24/README.md`,
`experiments/batch-25/README.md`, `experiments/batch-26/README.md`,
`agents/ROSTER4.md` Batch 34 (seats 331–340); plus the verdict seats those
READMEs name — agent-240 (generator verdict design), agent-250 (key-first
framework, §5 triggers), agent-259 (construction weights), agent-260
(direction verdict design) — and agents 235/239/245/246 where Batch 34
explicitly follows them up.

**Sibling status at writing:** `experiments/batch-34/` was empty — seats
331–338 had not landed. Nothing below asserts, predicts, or pre-counts
their results. Per ROSTER4: 331 grid font vs candidate tool defaults,
332 JPEG quantisation/encoder fingerprint of puzzle.jpg, 333 exact palette
values vs tool-default palettes, 334 pair-unit layout geometry vs the
seat-235 machine (crop/continuation), 335 hint-media provenance
(GIF/MP4/JPG metadata + encoders), 336 post-text typography + token
placement, 337 letter-cycle two-block provenance (239 follow-up),
338 colour-assignment provenance (tool palette vs author choice),
340 Batch-34 synthesis (seat-240 trigger (i) verdict + prior update).
This file fixes, in advance, how whatever they produce must be priced.
A seat with no landed result stays **undecided**, never interpolated as
a null, a match, or a miss.

**Verdict up front: Batch 34 prices provenance, not construction. The
expected landing — a renderer/encoder class consistent with seat 235's
pair-unit machine, JPEG tables explained by downstream X re-encode, or an
outright provenance null — has construction LR ≈ 1 and leaves
K 6.4 / P 5.5 / N 88.1 exactly where agent-259 put them. Even a clean
named-tool identification at the rendering or encoding layer is capped
at a ×1.25 multiplier on K and P jointly (≈ 7.8 / 6.7 / 85.6) and does
not fire seat-240 trigger (i), because trigger (i) names the *generator*
tool, and 240 lists "renderer/provenance detail" as an explicit
non-trigger. Only evidence naming the digit-generation tool itself can
reopen the generator line, and even then it reopens *testing that named
thing* — it proves nothing about seed, key, extraction, or direction
without trigger (ii) exact reproduction or trigger (iii) a seed↔key
link. No Batch-34 outcome priced here reaches the LR 20 (K) / LR 30 (P)
flip criteria of agent-249/259; provenance cannot flip N off the top.**

## 0. State entering Batch 34 (not re-litigable by provenance)

- Batch 24 (10/10, cumulative 240, hits 0, CI 48927716865 GREEN):
  all simple Python/JS/numpy/spreadsheet/constrained generator models
  rejected as sole mechanism; generator **CLOSED, provenance-only**
  (agent-240). Seat 235: image layout is a pair-unit machine — pair
  origins snapped to integer pixels, monospace text inside each pair,
  no hand jitter; JPEG fingerprint (via seat 010) progressive 4:2:0,
  custom DQT identical across all four assets = downstream X re-encode,
  Apple Display P3 ICC on puzzle.jpg only. Seat 239: letter cycle is a
  two-block decomposition (14 alphabetical + 12 scrambled), not
  shuffle-shaped; partial/manual construction shape fits.
- Batch 25 (10/10, cumulative 250, hits 0, CI 48929721987 GREEN):
  key-first **K-STRAINED as simulated**. Seat 245: colour assignment
  M/G/N/O post-hoc, no tested hypothesis explains selection + colours
  with prior plausibility. Seat 246: grid dimensions
  coincidence/crop territory.
- Batch 26 (10/10, cumulative 260, hits 0, CI 48930083342 GREEN):
  puzzle-first **P-STRAINED as simulated**; direction
  D-BOTH-STRAINED / null leads. Agent-259 operative weights
  (judgement, correlation-discounted): **K ≈ 6.4%** (key-first retrofit
  with a recoverable fixed extraction), **P ≈ 5.5%** (puzzle-first
  ditto), **N ≈ 88.1%** (operational null: no recoverable fixed
  extraction as intended). Odds N:K ≈ 13.7, N:P ≈ 16.1, K:P ≈ 1.18
  (nominal; effectively tied). Flip criteria (249, unmoved by 259):
  LR ≥ 20 for K over N, LR ≥ 30 for P over N; "interesting/close"
  is LR ≤ 2 in advance.
- Agent-259 block B3 already charged both K and P for colour/dimensions
  reading as defaults/coincidence (245/246). Batch 34 may not charge
  that again (see §4): a default-palette or default-font match is the
  *same* evidence B3 priced, seen closer up.

**The question Batch 34 can answer is narrow:** which tool or tool
class, at which layer of the production chain, most plausibly produced
the artefacts we hold — and how much should that move anything else?
Provenance is not identification of the generator, identification of
the generator is not a seed, a seed is not key material, and none of
these is an extraction function. Seat 240's sentence governs the whole
batch: I(key; generator ID | digits) = 0 if the seed was chosen
independently of the key.

## 1. Three layers, three different tools — never conflated

Every Batch-34 observation belongs to exactly one causal layer. A named
tool at one layer names nothing at the others; the same author can
generate in one tool, render in a second, and be re-encoded by a third
(X) without choosing it.

| Layer | What it decided | Seats | Prior state entering Batch 34 |
|---|---|---|---|
| **G — generation** | digit stream, letter order, colour assignment rule | 337, 338 (content side) | Composite PRNG + asymmetric postprocess shape (240 §1); letter cycle partial/manual-shaped (239); colour assignment post-hoc (245). No named mechanism. |
| **R — rendering** | font, palette values as displayed, pair-unit layout, crop | 331, 333, 334, 336 (placement side) | Pair-unit machine, monospace-in-pair, no hand jitter (235); script/formula + monospace renderer shape (188 via 240). Manual glyph placement effectively excluded. |
| **E — encoding/distribution** | JPEG quantisation, GIF/MP4 encoders, metadata, platform typography | 332, 335, 336 (typography side) | Downstream X re-encode already established for the JPEGs (235/010). Encoder fingerprints are therefore *expected* to identify the platform, not the author. |

Tool-class priors (judgement, stated so siblings' LRs have a denominator;
not measurements, and no sibling result may be quoted against a prior
invented after seeing it):

- **R layer:** author code / HTML-browser render ≈ 60%, image-editor
  text elements ≈ 20%, spreadsheet-export render ≈ 10%, AI image
  generation ≈ 5%, other ≈ 5%. Manual per-glyph placement < 1%
  (235 residuals are orders of magnitude below hand jitter).
- **G layer:** custom script/formula (author-written rule) ≈ 45%,
  AI-assisted code ≈ 15%, partial/manual construction ≈ 15%
  (239's shape), spreadsheet RNG/formulas ≈ 10%, AI raw text ≈ 10%,
  other ≈ 5%. Simple single-mechanism versions of each are already
  rejected as sole mechanism (batch 24); these priors are over
  *composite* procedures within each class.
- **E layer:** platform re-encode (X) ≈ 85% for puzzle.jpg's JPEG
  tables specifically, given the identical-DQT observation; author-side
  encoder surviving identifiably ≈ 15%. For hint media (335) no such
  anchor exists; prior is diffuse and metadata absence is the base rate.

Sensitivity: no conclusion in §§2–5 changes if any prior above moves
±15 points. The caps, not the priors, do the work.

## 2. Outcome states and LR priced per outcome

Exactly one batch-level state at close, assigned by seat 340 using this
table. Two LR axes are priced separately and must never be merged:
**LR_tool** (named tool/class vs best alternative class, at its layer)
and **construction multipliers** mK/mP applied to agent-259's weights
(mN = 1; posterior ∝ w·m). A large LR_tool with mK = mP = 1 is a
normal, publishable outcome — provenance learned, construction unmoved.

| State | Entered only by | LR_tool | mK / mP cap | Resulting K/P/N (at cap) | Seat-240 trigger (i)? |
|---|---|---|---|---|---|
| **T-NAMED-G** | Named G-layer tool + version/settings, discriminating fingerprint per §3 bar | priced, may exceed 10 | ≤ 1.25 / ≤ 1.25, direction tilt only per §5 | ≤ 7.8 / 6.7 / 85.6 | **Yes** — REOPENED scoped to testing that named generator only |
| **T-NAMED-R/E** | Named renderer, editor, or encoder only | priced, may exceed 10 | = 1 / = 1 (1.25/1.25 only if §5's capability argument is made explicitly) | 6.4 / 5.5 / 88.1 (≤ 7.8 / 6.7 / 85.6) | **No** — explicit non-trigger (240 §2) |
| **T-CLASS** | Class narrowed *beyond* the §1 prior state (e.g. spreadsheet vs script separated), no named tool | 2–10 typical | ≤ 1.25 / ≤ 1.25 | ≤ 7.8 / 6.7 / 85.6 | No, unless the class is G-layer and named testably — then T-NAMED-G rules |
| **T-NULL** | Provenance null: indistinguishable, ubiquitous defaults, or fingerprint destroyed by re-encode | ≈ 1 by construction | = 1 / = 1 | 6.4 / 5.5 / 88.1 | No |
| **T-CONFLICT** | Siblings name incompatible tools at the same layer, unresolved | unpriced | = 1 / = 1 | unchanged | No |
| **T-INCONCLUSIVE** | Unrun legs, unpriced candidate search, missing bookkeeping | unpriced | = 1 / = 1 | unchanged | No |

Rules attached to the table:

1. **T-NULL is the predicted outcome at the E layer and a live
   possibility everywhere.** A null is evidence of nothing about the
   author: not concealment, not manual construction, not AI, not
   care. It must not be converted into an N update ("no tool found ⇒
   flawed") — N already prices loose construction, and the null was
   predicted under K, P, and N alike. LR = 1, recorded, closed.
2. **Re-measuring the §1 prior state is T-NULL, not T-CLASS.**
   "Consistent with a script/formula + monospace renderer" restates
   188/235; "pair-unit machine confirmed" restates 235; "two-block
   letter cycle confirmed" restates 239. Class narrowing must exclude
   a class that was live entering the batch, with the exclusion priced.
3. **No state authorises a candidate lane, seed search, or oracle
   checks.** T-NAMED-G authorises one thing: a pre-registered test of
   the named generator (240 §2, REOPENED). A capped seed-as-key lane
   requires trigger (ii) — named pipeline + seed reproducing all 525
   digits exactly in CI, per 240 §5's identification bar — which no
   provenance fingerprint in seats 331–338 can supply by itself.
4. **Direction tilt within the cap** (§5) is the only K-vs-P movement
   provenance may claim, and K:P = 1.18 means a tilt at cap can flip
   the nominal K/P order. That flip is bookkeeping, not a finding:
   report it as "order nominal, effectively tied" either way (259 §3).

## 3. The named-tool bar (what "named" must mean)

A sibling claims a named tool only if all of the following hold;
otherwise the claim is downgraded to T-CLASS or T-INCONCLUSIVE by
seat 340, whatever the sibling's own framing:

1. **Candidate census declared.** How many tools / fonts / palettes /
   encoder tables were compared, and how the candidate set was chosen.
   A best match selected from an uncounted search is unpriced:
   LR_tool capped at 2. This is the multiplicity correction, and it is
   not optional (cf. 240 §3 on post-hoc slices).
2. **Denominator priced.** LR_tool = P(observation | named tool) /
   P(observation | best alternative class). A match to a ubiquitous
   default — a common monospace font, sRGB white/pink, standard
   libjpeg tables post-X — has a high denominator and LR_tool ≈ 1
   however exact the match. Exactness is not discrimination.
3. **Discriminating parameter.** At least one version-specific quirk,
   non-default value, or joint multi-parameter coincidence that rival
   tools do not share. Single-parameter matches (one hex value, one
   advance width) cap at LR_tool ≤ 3.
4. **Downstream transform accounted.** Any R/E claim on puzzle.jpg
   must show the fingerprint survives, or is invariant under, the
   known X re-encode and the P3 ICC conversion. A fingerprint that
   X's pipeline would produce from *any* input identifies X.
5. **Layer stated.** The claim names its layer (G/R/E) and does not
   borrow strength across layers: a named renderer does not make a
   named generator more likely than the §1 priors already say.

Priced tiers, for seat 340's mechanical use: LR_tool 1–2 weak
(consistent-with), 3–10 material (class genuinely narrowed or tool
favoured over named rivals), > 10 strong (exact multi-parameter quirk,
census priced, rivals excluded). Strong provenance is still
provenance: the mK/mP caps in §2 do not scale with LR_tool.

## 4. Aggregation rule — no double-counting the same artefact

Seats 331–338 observe overlapping artefacts through one production
chain. Their LRs must not be multiplied as if independent.

**Clusters (same artefact / same causal step ⇒ one LR, the strongest;
the rest contribute LR = 1 unless a distinct causal step is shown):**

- **Cluster A — puzzle.jpg surface (331 font, 333 palette, 334
  geometry):** one rendering event. Font, palette values, and layout
  geometry are jointly determined by the single renderer choice;
  three matches to one tool are one match, priced once at the joint
  discriminating strength (§3.3), not 331 × 333 × 334. Seat 334's
  increment over 235 is only its new observable (crop/continuation);
  re-measured pair-unit geometry is LR = 1 (rule §2.2).
- **Cluster B — colour interpretation (333 values, 338 assignment):**
  338 interprets the same M/G/N/O + pink/white values 333 measures,
  on ground 245 already priced and 259 B3 already charged. 338 earns
  an independent increment only if it sources an assignment *rule*
  (not a palette) from outside the artefact. A default-palette match
  in 333/338 removes apparent design evidence symmetrically from K
  and P (250 S5) — and that removal is B3, already booked; Batch 34
  records it, it does not re-charge it.
- **Cluster C — encoding/distribution (332 JPEG, 335 hint media,
  336 typography):** platform transforms are correlated across files
  (same upload pipeline, same re-encode). Metadata absence in three
  files is one observation, not three. 336's typography is platform
  rendering (LR_tool ≈ 1 for author tool); its token-placement side
  was priced by 242/257 and is not re-spent here.
- **Cluster D — content order (337 letter cycle):** the only G-layer
  seat with a potentially independent increment, and it overlaps 239
  (two-block shape) and 248 (manual A-skip survives). Increment =
  an exact source-order match (named text/tool order) with priced
  search space, beyond the two-block shape itself. Shape
  re-confirmation is LR = 1.

**Across clusters:** at most one priced LR per causal layer (G, R, E).
Construction multipliers combine as: sum log₁₀ m over layers, apply
agent-259's correlation discount d = 0.5, and cap total
|Δlog₁₀ m| ≤ 0.30 (≈ ×2) for provenance-only evidence, ≤ 0.15 if only
R/E layers contributed. Worked ceiling: even if all three layers land
material and same-signed, mK, mP ≤ 2 jointly ⇒ K/P/N ≈ 11.4 / 9.8 /
78.7 — N still dominant by ~7:1 over K. There is no aggregation of
Batch-34 provenance, however favourable, that flips the ranking;
anyone claiming otherwise has multiplied within a cluster or
re-spent B3.

**Sibling contradiction:** if two seats name incompatible tools at the
same layer, the state is T-CONFLICT until the discrepancy is resolved
by a stated discriminating observable; averaging two named tools into
a class is forbidden. A seat with no landed result is undecided and
contributes nothing in either direction (250/260 discipline).

## 5. How a tool ID would move K/P/N — and what it would not prove

Construction movement is allowed only through a stated mechanism
connecting the tool to construction direction, priced inside §2's caps:

- **Capability argument (both up, small):** a named G/R tool showing
  the author had a programmable pipeline (script, spreadsheet
  formulas) makes a *recoverable fixed extraction* slightly more
  plausible than a purely manual/AI-raw procedure does: mK = mP ≤ 1.25
  ⇒ ≈ 7.8 / 6.7 / 85.6. Symmetric because the same pipeline serves
  key-first embedding and puzzle-first generation equally; capability
  does not discriminate direction.
- **Manual/flawed argument (N up, small):** a named tool or class
  implying hand assembly, AI raw text, or a procedure with no place
  for a fixed extraction to live: mK = mP ≥ 0.8 ⇒ ≈ 5.3 / 4.6 / 90.2
  at the floor. (239's partial/manual letter shape already leans
  this way and is already in the weights via B4's manual-survival
  credit to P; 337 may not charge it twice.)
- **Direction tilt (one up, one flat, cap ×2 on the ratio):** only
  where the tool's procedure is itself direction-shaped — e.g. an
  exact source-order match in 337 showing the letter cycle was built
  by a puzzle-first manual procedure (P-shaped, cf. 248/B4): mP ≤ 2,
  mK = 1 ⇒ ≈ 6.1 / 10.4 / 83.5. Conversely a G-tool whose native
  operation is embedding a supplied string into filler would be
  K-shaped at the same cap: mK ≤ 2 ⇒ ≈ 12.0 / 5.2 / 82.8. Tilt claims
  must name the procedure, not the vibe; "author used code" tilts
  nothing.
- **Defaults argument (both down — already booked):** tool-default
  font/palette/layout explaining designed-looking features is 259 B3.
  Batch 34 confirmation moves mK = mP = 1. Only a default explanation
  for a feature B3 did not price may claim mK = mP ≥ 0.8, once.

**What a tool ID would NOT prove, at any LR_tool:**

1. **Not the seed.** Tool + settings without seed/parameters
   reproduces nothing; 240 §5's bar (named pipeline + seed, all 525
   digits, in CI) is untouched by provenance.
2. **Not seed = key.** That is trigger (iii), requiring independent
   evidence linking seed/parameters to key material. A tool that
   *could* take a key-derived seed is not evidence it did.
3. **Not extraction semantics.** Grey-map or any other extraction
   function is silent in font tables and quantisation matrices.
   Grey reopens only by its own triggers (250 §5); provenance
   cross-crediting is forbidden in both directions.
4. **Not direction.** The same script/spreadsheet/editor builds
   key-first and puzzle-first artefacts; §5's tilt is the capped
   exception, and it requires a direction-shaped procedure.
5. **Not intent.** A default palette/font/layout shows the author
   accepted a default; it does not show the colours/dimensions were
   *meant* as signal or *meant* as noise. Both readings were priced
   in B3; provenance does not reopen them.
6. **Not solvability or fragment validity.** MITM/fragment tiers are
   independent of construction direction and provenance alike
   (250 §6); Batch 34 does not re-rank, re-price, or delay them.
7. **Not author identity, and not a contact route.** No author
   contact from this batch; a tool fingerprint is not an attribution.
8. **Not that the digits weren't post-processed elsewhere.** The
   artefact chain we hold is the last step of production, not
   necessarily the only one; G-layer claims from R/E evidence are
   exactly the conflation §1 forbids.

For scale: flipping N off the top needs LR ≥ 20 (K) / ≥ 30 (P)
(249/259), i.e. mK ≈ 20 ⇒ K ≈ 57.8% or mP ≈ 30 ⇒ P ≈ 63.4% (259 §5).
Batch 34's total provenance ceiling is m ≤ 2 (§4). The gap is an
order of magnitude and is structural, not a matter of sibling quality:
provenance evidence is *about the container*, and the flip criteria
price evidence *about the extraction*. The only Batch-34-adjacent
event that could ever reach flip grade is not in this batch — it is
trigger (ii) exact reproduction followed by trigger (iii) seed↔key
evidence, or a parameter-bearing author answer (owner-gated, not a
seat).

## 6. Per-seat pricing card for 340 (mechanical application)

| Seat | Layer / cluster | Increment that earns LR > 1 | Cap / failure mode |
|---|---|---|---|
| 331 font | R / A | Rare or version-specific monospace match, census priced, rivals excluded | Ubiquitous font ⇒ LR_tool ≈ 1; font ID ≠ generator |
| 332 JPEG | E / C | Pre-X encoder fingerprint shown to survive re-encode (§3.4) | Expected: identifies X ⇒ T-NULL for author tool, LR = 1, not a disappointment to be narrated |
| 333 palette | R / A+B | Exact non-default values matching one tool's default palette jointly | Default match = B3 already booked; values ≠ assignment rule (338) |
| 334 geometry | R / A | Crop/continuation evidence new beyond 235 (continuation would touch 188's counter-evidence and must be priced as its own claim) | Pair-unit re-measurement ⇒ LR = 1 |
| 335 hint media | E / C | Named editor/encoder with discriminating metadata across media | Platform re-encode / absent metadata = base rate; hint theme LR = 1 regardless |
| 336 post text | E+R / C | Token-placement provenance beyond 242/257 pricing | Platform typography ⇒ LR = 1 |
| 337 letter cycle | G / D | Exact named source-order match, search space priced | Two-block shape re-confirmation ⇒ LR = 1 (239); tilt cap §5 |
| 338 colour assignment | G / B | Assignment *rule* sourced outside the artefact | Palette-default reading = 245/B3, LR = 1 increment |

Seat 340 close must record: actual seats ran (x/10) and cumulative
count; CI run id and verdict verified at job level (or "still
running" plainly); per-seat state from §2's vocabulary with cluster
and layer; the single priced LR per layer and the §4 aggregation
arithmetic shown; trigger (i) verdict with the G/R/E distinction
explicit; resulting K/P/N with mK/mP shown, or "unchanged
6.4 / 5.5 / 88.1" stated plainly; hits as a number. Missing
bookkeeping defaults the batch to T-INCONCLUSIVE and moves nothing.

## 7. What would change my mind

Exactly seat-240's triggers, at their stated strength: (i) evidence
naming the *generator* tool — from this batch, only a §3-bar G-layer
identification, which reopens testing that named generator and
nothing more; (ii) a named pipeline + seed reproducing all 525 digits
in CI; (iii) independent evidence linking seed/parameters to key
material. Short of those, Batch 34's honest yield is a priced
provenance statement — which layer, which class, how discriminating —
folded into the author-question pack (a named tool makes a sharper
question) and into §1's priors for any future batch. That is worth
having. It is not a step toward the key, and this file exists so the
batch close cannot report it as one.

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
no simulation or local run was performed. Sibling results were not
read (none had landed), predicted, or counted. No author contact.

## Hits

0. Puzzle remains NOT SOLVED.

## Next step

Seat 340: apply §§2–4 and the §6 card mechanically to whatever
331–338 land; state the trigger-(i) verdict with the G/R/E layer
distinction explicit; publish the K/P/N update table against
6.4 / 5.5 / 88.1 with multipliers shown, or state "unchanged"
plainly. Coordinator: batch README per §6 checklist. No commit or
push from this seat.
