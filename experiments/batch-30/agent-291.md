# Agent 291 — Ranking v3 after 290 seats

Status: **NOT SOLVED. Candidates checked by this seat: 0. Hits: 0.**
Analysis/synthesis only: no local run, no candidate constructed or
printed, no author contact, no shared file edited. Sources:
`README.md`, `PUZZLE.md`, `HINTS.md`, `agents/ROSTER3.md`, batch
READMEs 21–29, and synthesis seats 191–200 (batch-20 README plus
agent-191…200). Programme state taken as given and consistent with
those sources: 290 seats actually ran, cumulative hits 0. The
top-level `README.md` still describes the 100-seat Round 1 state;
ROSTER3 and the batch READMEs are the current record (a carried
reproducibility gap, cf. agent-199).

## 0. Ranking rules (unchanged from agent-191, one clarification)

Rows are ranked by **expected value of the next test** — evidence
strength × decisiveness ÷ cost — not by raw posterior probability.
V3 makes the two orderings explicit side by side (§3), because
Round 3 widened the gap between them: the null models are more
probable than ever and still almost unactionable, while the one
decisive unilateral test is now built, censused, and repriced —
and still unrun on real extracts. Judgement weights quoted from
seats 186/249/259 are judgement, not measurement. Hypotheses
overlap across axes (author model × key origin × extraction ×
endpoint); rows are not a partition and weights do not sum across
rows. "Dead" always means dead *as enumerated / as stated*
(agent-091's rule), never "every conceivable variant". Gross
counts include controls, duplicates, synthetic and simulation
lanes in separate categories; per agents 192/219 they must not be
summed as unique-candidate coverage. Seat 292 owns the ledger.

## 1. What Round 3 (batches 21–29, 90 seats) actually did

No hypothesis was strengthened by a positive result. Every
movement is a closure, a demotion, a repricing, or a readiness
gain. In one line per batch, counts as reported in the READMEs:

- **21 MITM solver:** design + synthetic proofs only, real
  candidates 0. RELATION_HIT harness fix specified by seat 199
  implemented and self-tested (202). Correction: residue factor R
  survives as stream count; cost ~2√M at all placements (204).
  Tail attainability gate for p=10..16 (205). Readiness verdict
  (210): design READY, real run NO-GO until CI gates; owner-PC
  command spec frozen. Synthetic checks per seat sum to 70,231
  across the eight reporting seats; hits 0.
- **22 Fragment census:** oracle-checked 0 (census/pricing only).
  Anchors reproduced: grand-union F=169 real vs controls
  202/254/267/228 — controls equal or higher, no separation, as
  pre-registered not signal. Duplicate excess inside real F: 161
  (219). L24–28 fragments MITM-infeasible at any F≥1 (217);
  p≥12 dead at family scale (216). Ranked tiers: R0 frozen F169,
  R1 L37–40, decision rules D1–D8 (220).
- **23 Grey residual:** all nine plausible-author residual cells
  from agent-195 §1A enumerated null. Generated 71,777, checked
  35,239, duplicates 36,538, truncated 0, hits 0,
  relation_hits 0. This is the batch that moves the ranking:
  the last named, by-eye-plausible grey semantics are spent.
- **24 Digit generator round 2:** oracle-checked 19,022 (date-seed
  lane: real 11,482 + control 7,540), hits 0; ~99k simulated
  streams + 457,376 stream-prefix trials + 20,000 seed prefixes,
  no full match. All simple RNG / spreadsheet / constrained
  models rejected as sole mechanism; generator CLOSED,
  provenance-only (240). Letter cycle is a two-block
  decomposition, not shuffle-shaped (239); image layout is a
  pair-unit machine with no spacing code (235).
- **25 Key-first retrofit simulation:** ~140k simulations, oracle
  0, hits 0. Key-first K-STRAINED as simulated; judgement weights
  K 10.2 / P 6.5 / N 83.4 (249). Token-twice grind infeasible,
  mask schematic (242); colour assignment M/N/O+G post-hoc (245);
  WIF-cycle retrofit dead by membership, manual skip survives
  (248).
- **26 Puzzle-first construction simulation:** oracle-checked
  324, hits 0. P-STRAINED as simulated; D-BOTH-STRAINED, null
  leads, judgement weights K 6.4 / P 5.5 / N 88.1 (259/260).
  Passphrase expansion does not predict (251); skip-native
  strained (252); manual construction rejected as sole mechanism
  (255); old-wallet likelihood ratio ~10.5 (258).
- **27 Public surface:** oracle 0, hits 0, prize UNMOVED
  2026-12-12 (269, two explorers). SURFACE-NULL in the public
  index; aggregators lag the repo; X replies unindexed (flagged
  for parent live-browser check, not done here); close-call
  claims unreconstructible, likelihood ratio ~1 (267);
  author first-puzzle, flawed favoured ~3:1 over metering
  (judgement). One new author post (2026-12-12, in HINTS.md):
  a "fast breakdown on the puzzle so far" promised sometime the
  following week. No new operational content yet.
- **28 Encoding zoo round 2:** checked 83,432, truncated 0,
  hits 0, relation 0; ENC-NULL-AS-ENUMERATED (280). Colour stream
  has period 26 and zero conditional entropy (273); QR/barcode
  structurally dead (275); stego residuals negative with one
  caveat — the pixel leg reports PIL_MISSING, so that sub-lane
  is not a clean null (274). Residual encoding plausibility
  order (279): colour > coordinate > base > pair > phonetic >
  keyboard > QR > music > stego — an ordering of weak rows, not
  a signal.
- **29 Algebraic lanes:** oracle-checked ~39,930 + 808 point
  checks, synthetic 31,164 across four reporting seats,
  truncated 0, hits 0. ALG-CONDITIONAL-ONLY; **no interval
  derived**. BSGS derivation A fails containment (283), B is
  >86 bits short on metadata (284); kangaroo remains a
  conditional plan (285); small-factor structure unobservable
  (286); hash160 inert beyond the pubkey (288); no
  checksum-owned digit (282). One repricing gain: negation
  tiling cuts the MITM giant-step count from 2^31.514 to
  ~2^30.6; GLV/kangaroo/rainbow closed for this shape (289).

Net effect of 90 seats: the grey-map's plausible semantics space
is exhausted (23), both construction directions are strained as
simulated with the null leading by a wide judgement margin
(25–26), the generator is closed (24), the encoding zoo is null
as enumerated (28), algebra supplies no interval (29), the
public surface supplies nothing (27) — and the fragment lane
went from "repriced" (seat 190) to "built, censused, frozen,
gated, unrun" (21–22, 289).

## 2. The ranked table v3

| # | Hypothesis / lane | Movement since v2 (agent-191) | Status |
|---|---|---|---|
| 1 | Declared extracts are a true WIF fragment; frozen grand-union F=169 closed by owner-PC union MITM | Solver designed + synthetically proven, RELATION_HIT fixed, census frozen, negation tiling repriced giant steps 2^31.514 → ~2^30.6; real run still 0 | **Live, actionable — top test row; gated** |
| 2 | Author's promised breakdown (2026-12-12) + dummy-example ask if it is non-operational | New: breakdown promised "sometime next week"; surface otherwise null | **Live, imminent, free** |
| 3 | Null B: fixed intended construction, flawed/underspecified, endpoint never verified | Strengthened: both constructions strained, flawed ~3:1 over metering (27) | **Live null — most probable single model** |
| 4 | Null C: no fixed solution (improvised / lost / engagement-driven) | Strengthened modestly: surface-null, close claims LR~1, another 90 null seats | **Live null** |
| 5 | Grey digits are a map (selection + order), mechanism unspecified | **Demoted**: all nine plausible residual cells null (23); only combinatorial residue remains | **Weak** (was live-narrowed, v2 #1) |
| 6 | Key-first retrofit: random single WIF, grid built around it, token post-hoc | Strained as simulated (25); still ahead of puzzle-first in both weightings | **Weak-live, strained** |
| 7 | Puzzle-first structured brainwallet / 36-char frame preimage | Strained as simulated (26); head-6 still unsourced | **Weak** |
| 8 | Extraction → hash/KDF (brainwallet hybrid tail) | No revival; brainwallet format slice small and null (26: 324 checked) | **Weak; enumerated forms dead** |
| 9 | L37–40 extracts as fragment (R1 tier, same MITM design) | Censused and gated (218, 228); fold into row 1 as tail | **Weak, cheap closure** |
| 10 | Token repair / each-char-twice as filter | Unchanged as filter; checksum/prefix-suffix algebra adds taxes, no separation (282, 287) | **Live as filter only** |
| 11 | Expert metering a verified-solvable puzzle | Demoted further: flawed favoured ~3:1 over metering (27); breakdown is its test | **Weak-live, demoted** |
| 12 | Fixed-interval skip cipher | Skip-native construction strained (252); still no N, no sequence | **Weak, weaker** |
| 13 | Encoding residue (colour / coordinate / base / pair / phonetic…) | Zoo null as enumerated, 83,432 checked (28); colour zero conditional entropy | **Weak** |
| 14 | Special set {G,M,N,O} joint explanation / non-grey drivers | Colour = f(letter), zero extra bits re-confirmed (273); controls census null | **Weak; dead as data channel** |
| 15 | Digit generator (composite) | Round-2 families all rejected; CLOSED provenance-only (240) | **Closed as key lead** |
| 16 | Mirror = imagery; rainbow = vocabulary; Shanks = pointer/conditional finisher | No revival; algebra confirms no interval, >86-bit shortfall (283–284) | **Labels; dead as mechanisms** |
| 17 | "Really close" solvers had correct ingredients | Unreconstructible from public claims, LR~1 (267); surface-null (27) | **Weak, weaker** |
| 18 | Uncompressed WIF target | Untouched by Round 3 | **Weak** |
| 19 | canalqb public method | Untouched; still self-labelled example/fictitious | **Weak** |

Dead ledger: agent-191 §4 stands, extended by Round 3 —
grey plausible-residual cells (23), simple RNG/spreadsheet/
constrained generator families (24), encoding-zoo forms as
enumerated (28), algebraic interval derivations A/B and
hash160-structure lanes (29), L24–28 fragment lengths and
p≥12 placements at family scale (216–217). Nothing dead was
revived. The mirror-image archival hole (seat 159 NOT_RUN) and
the stego pixel leg (274 PIL_MISSING) remain the two
not-cleanly-closed sub-lanes; neither is a ranking row.

## 3. The two orderings, stated plainly

**By probability** (judgement, overlapping rows): null family
leads by a wide margin — simulation-conditioned weights put
"neither construction as simulated" at 83–88% (249/259), and the
author-model judgement (186, updated by 27) keeps flawed-fixed
ahead of no-fixed ahead of expert metering. Key-first stays
ahead of puzzle-first in every weighting, but both are now
"strained", not "live" in the v2 sense. Grey-map-as-stated sits
below both construction models: its plausible instantiations
are spent, and what remains is residue with no prior mass
(agent-195 §1B) plus the author's sentence itself.

**By expected value of next test**: row 1 (MITM) and row 2
(breakdown/ask) are the only tests that are decisive, bounded,
and priced. Everything below them either has no test short of
an author answer (rows 3–8, 11), is a tail of row 1 (row 9), is
a free scoring stage (row 10), or would require inventing a new
named mechanism before a seat could even be pre-registered
(rows 12–14). That is the v3 headline: **the programme no
longer lacks hypotheses; it lacks exactly two observations, one
in our control and one in the author's.**

## 4. Top rows in detail

### Row 1 — Frozen fragment union MITM (F=169, R0; R1 L37–40 tail)

**Statement.** One of the frozen, deduped, Base58-clean declared
extracts (grand union F=169; tier-12 headline 66) is a true
contiguous fragment of the WIF at a scalar-zone placement, and
the union MITM finds the key. Controls (202/254/267/228 clean)
exceeding real F is expected charset arithmetic, not signal and
not counter-signal: this is a direct search, decisive in both
directions for its declared scope (agents 190/195/196).

**Round 3 did:** everything except run it. Solver core, baby
table, giant engine, interval audit, synthetic end-to-end
planted-fragment recovery, negative controls, checkpoint/resume
and sealed hit protocol (201–209); census expansion with
matched controls, placement pricing, length frontier, dedupe
(211–220); L37–40 census and gates (228); negation tiling
repricing (289). Real candidates checked across batches 21–22:
0. The lane's prior did not rise — no extract is known true —
but its cost fell and its readiness is now an engineering gate,
not a research question. Seat 210 froze the owner-PC command
spec and set NO-GO until CI gates pass; seat 296 owns the final
gate verdict. This seat does not override that gate.

**Deciding test.** Pass the seat-296 final gate, then execute
the frozen spec on the owner PC (never CI): R0 F=169 over the
declared placements, R1 L37–40 folded in only if its gates
(218/228) pass. Pre-registered readings, unchanged since
190/196: hit ⇒ solved, counts only, key never printed or
committed; null ⇒ every censused extract dead as a scalar-zone
fragment at the searched placements, mask-frame fragment claim
closed for admitted middles — and silent on preimage forms,
undeclared mechanisms, and the grey sentence in hash form.
L24–28 and p≥12 are already closed by pricing (216–217) and
must not be re-added to make the run look bigger.

**Cost.** Owner-PC time in the minutes-to-hours class per the
batch-21 performance model (207, estimates) at ~2^30.6 giant
steps after negation tiling (289), plus the gate. Cheapest
decisive test in the programme by orders of magnitude — now for
the third consecutive ranking.

### Row 2 — Author breakdown, then the dummy-example ask

**Statement.** The author's 2026-12-12 post promises a fast
breakdown "sometime next week" (HINTS.md). It is the first
scheduled, author-supplied information event in the programme's
history; every prior operational hint was unsolicited and
reactive (186).

**Why it ranks #2, ahead of sending the ask today.** It is free,
imminent, and its content reprices the ask: an operational
breakdown (pool, semantics, output type/length/alphabet, a
worked fragment) collapses unknowns U0–U5 (agent-197) and
launches exactly one bounded pre-registered lane; a theme/social
breakdown is the documented deflection pattern and strengthens
rows 3–4, after which the agent-186/198 dummy-example message
is sent once, with the breakdown as its polite hook. Sending
the ask before the breakdown spends the one-message budget
against a scheduled answer. No author contact is made or
recommended by this seat beyond that sequencing; the owner
decides.

**Deciding observation.** The breakdown's content class,
read through agent-198 §4's pre-committed table (operational /
partial / theme / refusal / silence-after-window). Silence past
the promised window is weak evidence only (silence is this
author's default, 186), but it does retire the "wait" reason
and return the ask to top of the author channel.

**Cost.** Capture and classification only. X replies remain
unindexed in the public record (270) — reading them is a
parent live-browser task, flagged, not done here.

### Rows 3–4 — Null B (flawed-fixed) and Null C (no fixed solution)

Round 3 strengthened both without separating them. Batch 25/26
simulations strain both coherent constructions and put the
neither/null weight at 83.4% then 88.1% (judgement,
simulation-conditioned — quote as such, never as measurement).
Batch 27 adds: first-puzzle author, flawed favoured ~3:1 over
metering, close claims carry LR~1, surface-null. Batch 23/28/29
nulls are exactly what B/C predict and only weakly what a
verified construction predicts. B stays ahead of C on the same
evidence as v2: the grey-map sentence's specificity (it negates
a rival and names selection+order) and 720+ days of theme
consistency are not pure-improvisation-shaped; but B's
"intended extraction" has now survived the exhaustion of every
plausible semantics anyone could state for it, which is B
absorbing damage C does not need to absorb. The gap B–C
narrowed in Round 3; it did not close.

**Deciding test.** Row 2 only. A coherent dummy example kills C
and most of B's underspecification; an incoherent example
strengthens B specifically; theme/refusal reprices B/C upward
jointly. No enumeration separates B from C — 290 null seats
are consistent with both, by construction.

### Row 5 — Grey map, demoted to weak

Agent-191 kept grey at #1 on the author's explicit statement
plus nine unrun plausible cells (agent-195 §1A). Batch 23 ran
all nine: pool-restricted, seek-order, source-sequence,
traversal, before-match, word-level, chunk-coordinate/count,
L37–40 fragment census, hybrid state/boundary — 35,239 checked,
hits 0, relation_hits 0, truncated 0. Combined with batches
11–14/16 (960-combo cross-product, scan semantics, match-count,
mirror forms) and the KDF tail, every semantics anyone has
stated in one by-eye sentence and pre-registered is now
excluded exactly. Grey has still never beaten M/G/N/shuffled
controls in any pipeline — with agent-195 §2's caveat intact:
on hash lanes that null has likelihood ratio ≈1 and must not be
quoted as misdirection evidence; on metric lanes it kills only
the WIF-shaped/readable forms. What survives is agent-195 §1B
combinatorial residue (unbounded, near-zero prior mass, must
not be swept) and the sentence itself under null B.

**Revival conditions, exhaustive:** (a) the author's worked
dummy example or pool answer (row 2); (b) a pre-registered
mechanism outside the dead families whose real lane separates
from each control under agent-160 §5 rule 2. Another axis sweep
without a new named semantics is explicitly not a test.

### Rows 6–8 — Construction models and hash tail, all strained

Key-first (6) remains the better-fitting key-origin model —
wallet biography (189), old-wallet LR ~10.5 (258), ahead in
both simulation weightings (10.2 vs 6.5; 6.4 vs 5.5) — but
batch 25 strains its simulated forms: fingerprint comes from
filler not key (241), token-twice grind infeasible (242), grey
embedding integrated only (243), colour post-hoc (245).
Puzzle-first (7) keeps the only literal reading of token/mask
and loses on gestation, savings use, the unsourced head-6, and
batch 26's strains (passphrase expansion does not predict,
skip-native strained, manual sole mechanism rejected). The
hash/KDF tail (8) has no enumerated form left standing;
batch 26's brainwallet-format slice (324 oracle-checked, hits
0) is the last small lane of its kind. None of rows 6–8 earns a
seat without a row-2 answer naming its missing parameter
(token origin for 6/7, head rule for 7, named extraction+KDF
pair for 8). Output shape of any future control-beating
extraction remains the computation-side discriminator
(189 §5.3); none exists in 290 seats.

### Rows 9–19 — Tails, filters, labels, weak residue

Row 9 (L37–40) is row 1's tail, not a programme: censused
(228), gated (218), cheaper per fragment, lower prior. Row 10
(token filter) stays free and stays a filter; batch-29 algebra
(282/287) prices its taxes without creating separation. Row 11
(expert metering) is the model the promised breakdown tests
most directly — a metering author with a verified puzzle is
the one who can produce an operational breakdown on schedule;
failure to do so is its demotion trigger, pre-registered here.
Rows 12–14 (skip, encoding residue, special set) each need a
sourced parameter before a seat is even specifiable; batch 28's
83,432-check null and colour's zero conditional entropy (273)
mean variant sweeps in these rows are census enlargement, not
tests. Row 15 (generator) is closed: identification would add
zero key bits absent a seed=key link (150/194), and Round 3
rejected the remaining simple families (24); reopen only on
author/tool evidence or exact stream reproduction. Row 16
labels stand; batch 29 confirms Shanks has no interval to
finish (>86-bit metadata shortfall, 284) while making the
fragment finisher cheaper (289) — pointer-only for the hint,
conditional-only for the algebra, exactly as 180/290 ruled.
Rows 17–19 are untouched-or-weaker weak rows carried for
completeness; none earns spend.

## 5. What would change this ranking

1. **MITM hit** — solved; every model question collapses.
   **MITM null** — row 1 and row 9 close as enumerated; the
   programme's remaining value concentrates entirely in row 2,
   and parking (agent-198 option B) becomes the honest default
   if row 2 also deflects.
2. **Operational breakdown or dummy example** — rows 5–8
   reprice instantly around the named mechanism; one bounded
   pre-registered batch, sized to the mechanism, not 100.
3. **Theme breakdown / refusal / silence past window** — rows
   3–4 strengthen, row 11 demotes again, send the ask once,
   then park absent a trigger.
4. **Control separation** under agent-160 §5 rule 2 from any
   pre-registered lane — first signal in 290 seats; follow with
   exactly one seat.
5. **Archived mirror image with a real asymmetry** (seat 159
   rerun) or a clean stego pixel leg (274 caveat) — archival
   closures that could, at low probability, name an operation.
6. **Prize moves / materially increases** — proof of solve or
   repriced EV; either ends the current ranking.

## 6. Verdict

After 290 seats the hypothesis space has a sharper shape than
v2: one built-and-gated decisive test unrun on real extracts
(row 1), one scheduled author information event (row 2), null
models leading by probability with flawed-fixed still ahead of
no-fixed (rows 3–4), the grey map demoted to weak now that its
nine plausible cells are spent (row 5), both construction
directions strained with key-first still ahead (rows 6–7), and
every theme, generator, encoding, and algebraic lane closed,
demoted, or conditional-only (rows 12–16). Round 3's
contribution is exhaustion with exact bounds plus solver
readiness; it produced no signal and no new mechanism. The
ranking therefore inverts v2's top: the fragment lane, not the
grey sentence, is now the programme's #1 row — not because it
is likely, but because it is the only place where a decisive
observation is fully in our control, and grey's claim to #1
rested on cells that batch 23 has since closed.

**Single highest-value next action:** pass the seat-296 final
gate and run the frozen R0 union MITM on the owner PC exactly
as specified by seats 190/210/220, in parallel with capturing
and classifying the author's promised breakdown when it lands.
If both null/deflect, send the dummy-example ask once and park.
Another undirected 100 agents is not justified on current
evidence; Round 4 (seat 300) should be designed only around
rows 1–2 outcomes and the archival closures, not around new
variant sweeps.

## Candidates / hits

- Candidates checked by this seat: **0**
- Hits: **0**
- Programme state: 290 seats actually ran, NOT SOLVED,
  cumulative hits 0. Round-3 gross counts are per-batch in §1
  by category (oracle / control / synthetic / simulation /
  census) and must not be summed as unique coverage.
