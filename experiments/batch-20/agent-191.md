# Agent 191 — Ranking v2: all live hypotheses after 190 seats

Status: **NOT SOLVED. Candidates checked by this seat: 0. Hits: 0.**
Analysis/synthesis only: no script, no candidate constructed or printed,
no local run. Sources: `README.md`, `PUZZLE.md`, `HINTS.md`,
`agents/ROSTER2.md`, agent-091 (Round-1 ranking), batch READMEs 11–19,
and seats 140, 150, 160, 170, 180, 186, 187, 189, 190 in full or in
their verdict sections.

Target (for reference only): 0.0202076 BTC at
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`,
token `9vw04`, 21x50 grid, letter cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, colour = f(letter), grey = O pairs,
grey digits `10219675314392290314`. Author, 2026-12-11: the grey
numbers are a map — which characters to take, and in what order.

## 0. Ranking rules, and what Round 2 actually did

**Ranking criterion.** Rows are ranked by *expected value of the next
test* — evidence strength × decisiveness ÷ cost — not by raw posterior
probability. The two orderings differ, and conflating them is how
programmes grind: the null models (§3) are collectively the most
probable explanation and simultaneously the least actionable, while
the seat-190 fragment lane (§2, row 2) is individually improbable and
almost free to decide. Where a seat assigned judgement probabilities
(agent-186's author models), they are quoted as judgement, not
measurement. Hypotheses overlap across axes (author model × key origin
× extraction × endpoint); rows are not a partition and probabilities
do not sum across rows. "Dead" always means dead *as enumerated /
as stated* (agent-091's rule), never "every conceivable variant".

**Round 2 in one paragraph.** Batches 11–12 exhausted the pre-registered
960-combo grey-map cross-product exactly once (real 334 + 270,
controls 1,208 + 990, hits 0). Batch 13 ran scan/selection semantics
(real 6,035, controls 23,464, hits 0). Batch 14 framed the admitted
20-char middles as mask-middle preimages (real 9,304, controls 36,848,
hits 0) and demoted mask-middle to weak (agent-140's pre-registered
reading). Batch 15 rejected every sole-mechanism digit-generator class
in CI (0 oracle candidates by design); generator unidentified,
provenance-only (agent-150). Batch 16 closed mirror-as-mechanism
(total checked 37,565, hits 0; demoted imagery-only, agent-160), with
one archival hole: seat 159's pixel diff is `NOT_RUN` because the
2026-12-11 mirror image is not in the repo. Batch 17 closed
rainbow-as-mechanism (oracle checked 53,247, hits 0; demoted
vocabulary-only, agent-170). Batch 18 audited Shanks/BSGS (oracle
171: 824, 175: 6,031; relations 178: 15,283, 179: 19,500; hits 0;
demoted pointer-only, agent-180) and corrected suffix-fragment pricing
(seat 173). Batch 19 (adversarial fresh eyes) re-derived the author/key
models (186/187/189), found no new public solver progress (185), and —
the round's one material correction — seat 190 showed the
fragmentation tax was overstated and **reopened the 36-char interior
fragment lane** (§2). Batch-19 CI verdict was still pending in its
README at the time of the sources read here; seats 181–184/188/190
lanes are therefore recorded below as *pre-registered, verdict not in
evidence*, and nothing below upgrades them. Gross checked counts
across batches include controls, repeats, and declared overlaps; per
agents 140/190 they must not be summed as unique-candidate coverage.

Net effect of 90 seats: **no hypothesis was strengthened by a positive
result.** Every Round-2 movement is a demotion, a closure, or a
repricing — except seat 190, which *un-killed* one lane by correcting
arithmetic, not by finding signal. Grey has still never beaten its
M/G/N/shuffled controls in any pipeline.

## 1. The ranked table (live and weak)

| # | Hypothesis | Round-2 movement | Status |
|---|---|---|---|
| 1 | Grey digits are a map (selection + order), mechanism unspecified | Narrowed hard: 960-combo cross-product, scan semantics, match-count cell all null; never control-beating | **Live, narrowed** — top mechanism row |
| 2 | Declared 36-char extracts are a true WIF fragment at interior placement p=2..9, closed by union MITM (seat 190) | **Reopened**: fragmentation-tax kill was wrong; ~2^23.556 at p=8, no attainability gate | **Live, actionable** — top test row |
| 3 | Key-first retrofit: random single WIF (2021 savings), grid built around known WIF in 2024, token post-hoc (189 R1 / 187 Model II) | Strengthened relatively: best-fit key-origin model after 189 | **Live** |
| 4 | Extraction → hash (brainwallet hybrid), passphrase defined by grey extraction | Narrowed: canonical forms dead; KDF tail (182/184) pre-registered, CI verdict pending | **Live, narrowed** |
| 5 | Puzzle-first structured brainwallet: 36-char frame `[6][9vw04][20][9vw04]` hashed, grey picks = middle (189 R4 / 187 Model I) | Demoted: batch-14 frame enumerations null; head-6 still unsourced | **Weak** (was live, agent-091 row 3) |
| 6 | `9vwo4` repair / each-token-char-twice as a filter on candidate families | Untouched as filter; batch-14 filter census produced no above-chance separation | **Live as filter only** |
| 7 | Null B: fixed intended construction, technically flawed/underspecified, endpoint never verified (186, ~50% judgement) | Strengthened: three theme demotions + falsifiability audit | **Live null — most probable single model** |
| 8 | Null C: no fixed solution (improvised, lost, or engagement-driven hints) (186, ~30%) | Strengthened modestly; grey-map specificity still cuts against pure improvisation | **Live null** |
| 9 | Expert metering a verified-solvable puzzle (186 Model A, ~20%) | Demoted by endpoint impossibilities surviving two years of hints | **Live, demoted** |
| 10 | Fixed-interval skip cipher (author-hedged, 2026-03-01) | Narrowed: mirror+skip (157) and special-letter strides (183, pending) lanes; no separation | **Weak** |
| 11 | Special set {G,M,N,O} has a joint explanation; non-grey drivers (blue-40, non-grey-60) | Mostly untouched; 183's unspent cells pre-registered, verdict pending | **Weak** |
| 12 | Digit stream from a composite PRNG + asymmetric postprocess | Sole-mechanism classes all killed (batch 15); composite fits by construction, underdetermined | **Weak, provenance-only** |
| 13 | Mirror = imagery/identity framing for the grey-map sentence | Mechanism demoted imagery-only (160); identity depiction is transcription-level until seat 159 runs | **Live as reading; dead as mechanism** |
| 14 | Rainbow = vocabulary: negation selects grey, "table" asserts hash/search completion | Demoted vocabulary-only (170); residue is part of row 1, not independent | **Live as vocabulary; dead as mechanism** |
| 15 | Shanks/BSGS = pointer ("overlook the obvious") + conditional finisher if a bounded set appears | Demoted pointer-only (180); fragment pricing corrected by 173 + 190, interval still missing | **Live as pointer/conditional; NO-GO as step** |
| 16 | 40-char extracts as fragment (same MITM design, cheaper) | Repriced by 190 (M = 2^21.681); natural follow-on to row 2 | **Weak, cheap closure** |
| 17 | Uncompressed WIF (51 chars, '5') as target | Untouched by Round 2 | **Weak** |
| 18 | "Really close" solvers had correct ingredients, one misapplied step | Demoted: 185 found no public method/progress since Round 1; closeness claims carry zero progress weight (186) | **Weak** |
| 19 | canalqb non-rainbow-colour → hex → WIF (only concrete public method) | Untouched; still self-labelled example/fictitious | **Weak** |

Dead rows are collected in §4. Detail for rows 1–15 follows; each
entry gives statement, evidence for/against, Round-2 movement, the
exact deciding test, and cost. Costs are in seats (one agent + its CI
share), CI runs, owner-PC time, or author messages — the currencies
this programme actually spends.

## 2. Rows in detail

### Row 1 — Grey-map extraction, mechanism unspecified

**Statement.** The 20 grey digits select characters from some pool in
some order (author, 2026-12-11), and the result — directly, hashed, or
as a fragment — determines the key. Pool, per-digit semantics, and
output encoding are the three unspecified axes (agent-099's gap,
unchanged in form).

**For.** The only operationally falsifiable hint in 28 records
(agent-186 §3: sole weak-F3 row); it negates a specific rival (shifts)
and names an operation, which pure improvisation rarely does; the
20-digit count matches the 20-char mask middle exactly; grid capacity
is ample for the map to point at embedded material (agent-187 §5:
20 picks from 1,050 positions span ≤200.7 bits of selection).

**Against.** Every specified instantiation has missed: batch-06 nine
mechanisms and 074 A–D (Round 1), the exact 960-combo cursor-advance
cross-product (batches 11–12), scan/selection semantics including
next-matching variants (batch 13), match-count — agent-130's top
untested cell — via seat 157 (batch 16), mirror variants of all of the
above (batch 16), reduction/index-table relabellings (batch 17 seats
161/166), two-level baby/giant relabelling (seat 175). Grey has never
separated from M/G/N/shuffled controls in any pipeline, at tens of
thousands of real vs control checks. A mechanism that survives only by
re-choosing an unspecified axis after each null is being immunised the
same way the author's hints are (186 §3).

**Round 2 did:** narrowed, severely. The surviving space is no longer
"some grey semantics" in general; it is semantics *outside* cursor-
advance, scan, match-count, mirror, and relabelling families, or a
known semantics with an output encoding nobody has declared (KDF tail,
row 4). Demotion trigger from agent-091 ("if grey again fails to beat
controls, demote to weak") has arguably fired on the enumerated
families; the row stays live only on the strength of the author's
explicit statement, not on any solver-side signal.

**Deciding test.** One of two observations, nothing weaker counts:
(a) a pre-registered mechanism outside the dead families whose real
lane separates from *each* of M/G/N/shuffled controls under
agent-160 §5 rule 2 (declared metric, direction-sensitive where
applicable, Bonferroni-corrected p < 0.001, excess ≥5 events, rate
ratio ≥3×), followed by exactly one follow-up seat; or (b) the
author's worked mini-example / output-type answer (row 7 test), which
specifies the mechanism directly. Another axis sweep without a new
named semantics is explicitly not a test — it is the multiplicity trap
agents 140/160/170 each warned against.

**Cost.** (a) 1 seat + CI share per named semantics, cap 20,000;
expected value falls with each unnamed sweep. (b) 1 author message
(see §5).

### Row 2 — 36-char interior fragment + union MITM (seat 190's reopened lane)

**Statement.** One of the already-declared 36-char extracts — batch-13
36-char extracts (seats 121–129 configs, all declared forms, deduped)
or batch-14 repaired-token mask frames `head6+9vwo4+middle20+9vwo4`
over agent-130's admitted middles — is a true contiguous fragment of
the 52-char WIF at some scalar-zone placement p ∈ {2,…,9}, and a
union meet-in-the-middle search over the matching scalar set finds the
key. This is agent-140's claim 3 (fragment), *not* claim 2 (preimage);
the preimage demotion stands untouched.

**Why it was dead, and why that kill was wrong.** Since agent-050 the
programme priced interior fragments by union-BSGS (shared baby steps,
one giant step per interval), optimised over baby-table size only,
giving ~2^38.249 at centred p=8 and the slogan "36-char fragment
feasible only as a prefix". Seat 138's census then gated extracts on
prefix attainability (`L[1-5]` start), expected passers ≈0.17, and the
lane was treated as blocked. Seat 190 showed the optimisation never
split the interval index: interval starts form an exact arithmetic
progression (residue-class factor R = 2^max(0,p−12)), so splitting both
index and offset recovers square-root cost at every scalar-zone
placement: **36 chars at p=8 costs ≈2^23.556 group ops, table
2^22.556 — cheaper than the prefix route (2^27.864) — and at p≥2 every
Base58-clean string is attainable, so there is no attainability gate
at all**, only Base58-cleanliness (≈2–6% pass per config, seat 138's
own charset figure). Seat 173's suffix correction (36-suffix
2^41.556) is subsumed for these placements; quote 173 + 190, not
agent-180 §§2–3, on fragment pricing (batch-18 README already flags
this). Threshold restated by 190: run-cost (≤2^45 ops) iff L ≥ 29
chars at p ≤ 12.

**For.** The mask supplies exactly 36 chars; 36 is now the cheapest
fragment length to test, not a gated one; the extracts already exist
as declared configs, so no new mechanism needs inventing; the test is
decisive in both directions (hit = solved; null = every censused
extract dead as a scalar-zone fragment at p=2..9, a strictly stronger
closure than 138's prefix-only null). It is also the only lane in the
programme whose blocker was removed by correcting our own arithmetic
rather than by hoping for author input.

**Against.** No extraction has ever produced output known to be true,
WIF-shaped, or control-beating; the prior that any specific declared
extract is a true fragment is low, and Base58-clean passers will
appear in controls too (≈2–6% per config) — a clean passer is *not*
signal, only a runnable object. The lane tests the conjunction
(extract correct ∧ fragment endpoint ∧ placement in 2..9); a null
says nothing about preimage forms, 40-char extracts, or mechanisms
outside the declared configs. Seat 179's harness parity hole
(x-match without parity silently counted as hits 0; no `RELATION_HIT`
counter) is verified still open by 190 and must be fixed before the
search, or a negated-key collision could be discarded.

**Round 2 did:** reopened and repriced. This row did not exist in
agent-091's ranking as an actionable item (091 row 3 mentioned
prefix-feasibility in passing); it enters at **#2 overall and #1 by
actionability**, above mask-middle preimage (row 5, demoted weak) and
above every other completion lane, because it is the only decisive
test that is fully in our control, already specified, and priced in
hours. It does not outrank row 1 as a *hypothesis about the author's
construction* — it is a test of declared extracts under one endpoint
reading — and a null demotes it straight to dead-as-enumerated without
touching row 1.

**Deciding test.** Exactly seat 190 §2, pre-registered before any
count is seen: (1) CI census, counts only, cap 20,000 objects
real+controls, deduped declared 36-char extracts → Base58-clean count
F per source, controls reported separately; (2) fix seat-179 parity
reporting; (3) solver self-test on a synthetic fragment at p=8 and a
synthetic union at F-scale; (4) owner-PC union MITM (never CI) over
all F real clean extracts × p ∈ {2,…,9}, shared baby table
m = 2^24. Reading rules fixed in advance: hit ⇒ solved (union measure
8·F·2^45.113 ≪ 2^256, chance hit negligible), counts only, key never
printed/committed; null ⇒ lane closed as above, mask-frame claim 3
closed for admitted middles.

**Cost.** 1 CI census run (cap 20,000) + owner-PC hours in compiled
code (at F=210: 2^31.827 giant steps across all eight placements,
table ~0.5 GB; even F=20,000 all-clean is 2^38.4 total). Cheapest
decisive test in the programme by orders of magnitude.

### Row 3 — Key-first retrofit (random single WIF, grid built around it)

**Statement.** The key began as an ordinary full-entropy secret in or
before 2021 (random single WIF, possibly an exported HD leaf —
observationally collapsed, agent-189 R1–R3); in 2024 the author built
the grid as a reversible encoding of the known WIF/scalar, with grey
digits as the selection/order map over embedded characters; `9vw04`
was selected or invented at puzzle time and token/mask statements are
loose talk (agent-187 Model II).

**For.** Best fit to the wallet's biography: funded 2021-01-05,
non-round amounts, spend + receive-reuse + inferred self-change
(single-key handling, opposite of default HD), manual trim to just
above 0.02 BTC 23 days before the post — a savings address repurposed
as a prize (189 §§1–3). Loose statements are already proven (6 of 15
catalogued statements false/impossible literally, 091 row 33), so this
model's cost — token non-literal — is already paid. "Just your Brian"
is fully true for discovery under this model: hand-extract 52 chars,
import. "So so close" is natural: right pool, wrong order/semantics,
checksum fails.

**Against.** Requires the extraction to be *exact* including case, yet
the grid is uppercase-only: lowercase `v`,`w` (and any lowercase WIF
chars) must come from a colour/position/digit case rule the author may
not have noticed he imposed — the BINGO-GIF reply to exactly this
objection reads as acknowledgement without a mechanism. No extraction
in 190 seats has produced WIF-shaped, case-resolved, control-beating
output. If the author built a reversible encoding, he also never
verified the reverse path end-to-end under Model B (row 7), which is
where this row and the null merge.

**Round 2 did:** strengthened relatively — 189's route reconstruction
reversed agent-137's token-literalness ranking by pricing wallet-use
likelihood, and 187 showed this is one of only two coherent
construction models. No direct evidence added; it rose because rivals
fell.

**Deciding test.** Any one of: (a) author answers 189 §5.1 — "Did
`9vw04` exist before you made the grid in 2024, or did you take it
from the key?" (token-from-key ⇒ this row); (b) a control-beating
extraction whose output *shape* is WIF-like and case-resolved (shape
is itself the discriminator, 189 §5.3); (c) full spend-tx data
confirming self-change + single input (cements single-key handling;
fresh-address change would revive un-collapsed HD). Note row 2's MITM
is also a partial test of this row: a fragment hit is key-first
encoding confirmed.

**Cost.** (a) rides on the §5 author message, free. (b) 1 seat per
named semantics under row 1's discipline. (c) archive/explorer
bookkeeping, no grind; coordinator's call.

### Row 4 — Extraction → hash (brainwallet hybrid, incl. KDF tail)

**Statement.** Grey extraction yields a passphrase/preimage (not
necessarily the 36-char frame of row 5); scalar = hash/KDF of it
(SHA256, double-SHA256, or a standard wallet KDF). Rainbow vocabulary
is the author's name for the hash step.

**For.** Brian/rainbow/hit vocabulary coheres; rainbow tables crack
hashed passwords; author confirmed rainbow as a hint (2025-01-13) and
escalated it to "the main thing" (2026-11-24). One generic hash is the
smallest possible violation of "no software" (187 §3). Survival since
2021 is compatible *iff* the passphrase is puzzle-structured /
high-rank (agent-168: guessing rank > ~4e12 demonstrated, practically
≳2^50) — a grid-encoded extract satisfies this.

**Against.** Literal rainbow lookup is mechanism-dead (no target hash
published; single-target table strictly dominated by enumeration,
seats 161/162/170). Canonical extraction→SHA256 forms are exhausted
across batches 11–14/16/17 (E1/E3 lanes, iterated hashing 2..1000 in
seat 165, hash-chain/reduction relabellings). Hashing destroys
interval structure, so this row and BSGS (row 15) are mutually
exclusive completions; at most one hint cluster is literal (187 §5).
Commits the author to passphrase-style derivation at original key
generation (≤2021): a hash preimage of an existing 2021 key cannot be
retro-designed in 2024 — which strains against row 3's wallet
biography.

**Round 2 did:** narrowed to a tail. Seats 182/184 pre-registered the
remaining standard-KDF lanes (Electrum, BIP39→BIP32, PBKDF2, scrypt,
Base64, WarpWallet-style; ≤390 and ≤18,836 offers respectively) and
seat 181 a cycle-template-fill + token-splice hash lane (≤11,232 real
+ 3,744 shuffled controls); batch-19 CI verdict pending in sources
read. If those close null, this row's enumerated space is spent and it
survives only as "some extraction, some hash" — i.e. as row 1 with an
endpoint guess.

**Deciding test.** Batch-19 CI verdict on 181/182/184 lanes as
pre-registered (hit decisive; null kills those KDF/template forms as
enumerated). Beyond that, only a *named* extraction+KDF pair declared
before checking, with controls, under row 1 discipline. Hash lanes
cannot produce near-signal (avalanche), so separation criteria do not
apply; do not report gate/filter passes in hash lanes as progress.

**Cost.** Already spent (batch 19); verdict is free. Any new pair:
1 seat, cap 20,000.

### Row 5 — Puzzle-first structured brainwallet / mask-frame preimage

**Statement.** ≤2020 the author constructed a 36-char frame
`[head6][9vw04][middle20][9vw04]`, scalar = SHA256(frame) or kin,
funded it in 2021, and published a grid encoding head + middle, the
20 grey picks selecting/ordering the 20 middle chars (189 R4,
187 Model I).

**For.** The only route where token, `0`, lowercase, 36-char mask, and
twice-at-fixed-positions are all literally true at zero search cost
(agent-137); 20 grey digits = 20-char middle is the cleanest structural
fit in the programme (090/140); Brian/rainbow vocabulary becomes
mechanistic.

**Against.** Batch 14 framed the admitted middles (agent-130 Tier 1/2
sources) across hash variants, head rules, placements 36/40/51/52,
passphrase forms, and decoding lanes: real 9,304 checked, controls
36,848, hits 0, no control separation (seat 139). Prior frame
enumerations were already null (075: 9,216; 092: 3,456; E2 cursor
frames in batches 11–12). The head-6 still has no sourced rule — every
head ever tested was enumerated post hoc or tiled from the extract.
Wallet biography strains: purpose-built puzzle wallet used as savings
with non-round amounts for four years (189 §3). An unconstrained
20-char middle is 2^94–2^119 of space (140 §3); batch 14 tested ~10^5
mechanism-named points, so the null kills enumerated mechanisms, never
the shape — which is exactly why the shape alone earns no more seats.

**Round 2 did:** demoted live → **weak**, per agent-140 §5's
pre-registered reading, applied verbatim in the batch-14 README.
Match-count middle (140's named revival path) has since been supplied
via seat 157's lane in batch 16, null — so of 140's two revival paths,
only a *sourced head-6 rule* remains. Note the repaired-token frame
still lives inside row 2 as a fragment candidate; that is claim 3,
not this row.

**Deciding test.** A head-6 rule sourced from published material
(stated before checking, not fitted), framed once with the best
declared middle under the declared hash set, controls identical.
Widening head/hash/separator axes post hoc is prohibited by 140 §5.
Alternatively the author answer in §5 (output type/length) confirms or
kills the frame shape directly.

**Cost.** 1 seat if a sourced head rule is ever stated; otherwise 0 —
parked. Do not spend seats re-framing middles.

### Row 6 — `9vwo4` repair / each-char-twice filter

**Statement.** The token's WIF-side form is `9vwo4` (0→o, the only
one-glyph Base58-valid repair), and/or each of the five token chars
appears twice in the WIF — usable as a scoring filter on candidate
families, not as a solve.

**For.** Ranked #1 independently by seats 011/020 (Round 1); explains
lowercase token, BINGO reply, grey O pairs, deliberate misspellings;
author re-attached the spelling note against the Base58-0 objection.

**Against.** Token alone leaves ≥197 bits (substring-twice 48.7 bits,
each-char-twice 13.4 bits — agent-180 §2 table; combined with middle
overlap ≈54.15 bits, seat 177). Type-constrained chance correction
makes single occurrences chance at sweep scale. A random 52-char WIF
already has ~13 distinct chars appearing ≥2×, so each-char-twice is
equally explained by post-hoc selection (189 §1.5) — and vanity
generation of `9vwo4`×2 would cost ~2^48.7 key generations, not
credible for this author (189 R6, dead). Batch-14 filter census
(seat 133) produced no above-chance separation.

**Round 2 did:** untouched as a filter; weakened as evidence (189's
post-hoc-selection accounting). Still worth applying as a *declared
scoring stage* because it is free, provided pass rates are read
against seat-133 type-constrained chance, never raw.

**Deciding test.** None standalone. It is decided incidentally: if a
future family (row 1/2/4) hits, check whether the filter would have
selected it above chance; if families keep closing null, the filter's
standing is moot. Pre-declare T2-independent occurrence as decisive,
T1 as chance (agent-091 test 2, retained).

**Cost.** 0 marginal (scoring stage inside other seats).

## 3. Null and author models (rows 7–9)

These three rows partition *author* space (agent-186 §4, judgement
weights updated by 80 further null seats and three theme demotions).
They are ranked below the mechanism rows only by the §0 criterion
(actionability); by probability they lead the table, and any honest
plan must price them.

### Row 7 — Null B: fixed intent, flawed/underspecified construction (~50%)

**Statement.** The author has a definite intended extraction (grey map,
token twice, mirror/rainbow/Shanks as thematic pointers) and believes
it yields the key, but never verified the endpoint encoding — hence
`0` "as is" in a WIF, a 36-char "private key example", algorithm names
without parameters, and reactive immunisation ("technically not
'correct'", "not taking things at face value") when refuted.

**For.** Explains the most with least strain: grey-map specificity and
mask structure, pre-registered spelling device, 720 days of theme
consistency, *and* endpoint impossibilities, *and* parameter-free
algorithm names, *and* deflection of precise questions (186 §§1–4:
two 13-row bursts separated by 396/260-day silences; naming and social
proof escalate, specification flat; ~15/28 hint rows unfalsifiable,
only money claim among checkable rows true). Batches 16–18 each
rediscovered this from the mechanism side: repetition never converted
into specification.

**Against.** The wallet is real and was used as savings; deriving a
grid from a known key is construction work, and "never verified"
must mean specifically the reverse path was never run — plausible,
but it is an added assumption. Under B, some intended extraction may
still be recoverable by guessing the author's intended (broken) rule
and repairing the endpoint ourselves — B is not fully null for
solving, only for solving *as stated* (187: solvability as literally
stated is impossible; as intended, unproven).

**Round 2 did:** strengthened. It is now the single most probable
model and the planning baseline: assume intent exists, assume the
endpoint description is unreliable, and do not let literal readings
gate candidate shapes (row 2's interior placement is exactly the kind
of repair B predicts might be needed).

**Deciding test.** The §5 author ask. A coherent dummy worked example
kills C and most of B's underspecification; a theme-answer/refusal
reprices B/C upward more than any non-answer. No solver-side
enumeration decides B vs A/C.

**Cost.** 1 author message.

### Row 8 — Null C: no fixed solution (~30%)

**Statement.** No exact mechanism determines the key: hints are
improvised reactively to sustain attention, or the construction was
lost/never existed beyond a vibe; "close" claims are retention copy.
Malice not required.

**For.** Burst/silence timing tracking attention; social-proof
escalation without methods; stock imagery throughout (Shanks meme,
chain diagram, wikiHow cartoon — all parameter-free, seats
154/170/180); BINGO GIF as a reply; "last hint" falsified by 15
further rows; precise questions answered around, never through
(186 §1.1).

**Against.** Pure improvisation struggles with the grey-map sentence
(it negates a specific rival and names selection+order), the mask's
20 = 20 structural fit, and theme consistency without drift over
720 days. An improviser would more likely have changed themes; he
escalated the same ones.

**Round 2 did:** strengthened modestly (185: no public solver
progress or method disclosure since Round 1, prize re-verified
unsolved; agent-100 reopen trigger not fired). 190 null seats are
consistent with C but do not prove it: exhaustion kills enumerated
families, not the unenumerated rule space (091/187).

**Deciding test.** Same author ask as row 7 — it is designed to
separate A/B from C. Solver-side, C is decided only by a solve
(refuting it) or author admission; continued nulls raise it slowly
and never settle it. Planning consequence: cap further enumeration
spend; park under agent-100 Option B if the ask goes unanswered,
with its four reopen triggers.

**Cost.** 1 author message (shared with row 7); parking is free.

### Row 9 — Expert metering a verified-solvable puzzle (~20%)

**Statement.** The author constructed the key from the post by a
definite procedure, verified it, and meters hints to keep it solvable
but hard.

**For.** Prize real and deliberately sized; themes consistent;
spelling device pre-registered in burst 1 before any documented
Base58 challenge; grey-map correction is what a metering author does
when solvers take a wrong turn; endorses a solver resource
(privatekeys.pw, 2026-12-09).

**Against.** A verifier who ran his own solve path would know a WIF
cannot contain `0`, is not 36 chars, and that BSGS/rainbow are not
no-software (PUZZLE.md contradictions 1–4, all still standing after
two years). Two algorithm names, zero parameters, despite direct
parameter questions. Hint bursts track attention, not a metering
schedule (186 §1).

**Round 2 did:** demoted. Nothing in batches 11–19 is what expert
metering predicts (a parameter, a bounded space, a worked fragment);
everything is what B/C predict.

**Deciding test.** A parameter-bearing author answer (pool, length,
hash, interval, N) would sharply revive A and convert the programme
to bounded enumeration (186 §5: ~5% of unsolicited next hints, ~10%
under direct multiple-choice questioning). Absent that, A earns no
seats.

**Cost.** Shared author message; waiting for unsolicited hints is
explicitly not a strategy (186 §5: ~65% theme/social-proof, ~15%
operational-or-parameter).

## 4. Weak rows 10–19, and the dead ledger

**Row 10 — Fixed skip cipher.** Author-hedged ("there could be",
2026-03-01), N and sequence unspecified. Arithmetic fits
(1050/20 → 52) are post hoc; prose every-Nth dead under permutation
null (Round 1); mirror+skip lane (seat 157, batch 16) null;
special-letter strides 7/13/14 pre-registered by seat 183, verdict
pending. *Test:* pre-registered N + offset + direction beating
shuffled controls in CI. *Cost:* 1 seat per declared parameter set;
no parameter set currently has a prior worth spending on. Weak.

**Row 11 — Special set {G,M,N,O} / non-grey drivers.** Colour marks
exactly these letters (blue M+G 40, lavender N 20, grey O 20) but is a
pure function of letter — zero extra bits; grey never special vs
M/G/N controls. Seat 183's control-trap point stands: M/G/N drivers
have already been oracle-checked as controls through every grey
pipeline, hits 0; unspent cells are combined blue-40 / non-grey-60
drivers (14,760 offers pre-registered, verdict pending). *Test:*
batch-19 verdict; beyond that, a joint rule for all four letters
predicting something checkable beyond the colouring itself. *Cost:*
spent / 1 seat. Weak.

**Row 12 — Digit generator (composite).** Fingerprint is real (no
equal digits lags 1–3, +1 step 6 vs −1 28, ±3/±4 share 62.6%, P-arc
{0,1,6,7,8}, near-uniform marginals) and every sole-mechanism class
is now killed analytically or in CI: rejection sampler (reflection
symmetry forces E[+1]=E[−1]), memoryless step kernel (~69 lag-2
repeats vs 0), shuffle-bag at every block size, letter-conditioned
(P alone distinct), raw human (wrong +1 sign), plain PRNG extraction
(P(lag ban) ~10^-81), low-discrepancy (marginals only),
ciphertext/payload (shape fails). Residual gap is a conjunction
(asymmetry + hard lag bans + gap clock + per-digit tilt + phase
effects) that only an underdetermined composite fits (agent-150).
Crucially, generator ID would not advance key recovery: digits are
already known exactly, I(key; generator ID | digits) = 0 absent an
evidenced seed=key / payload / continuation link, none of which
exists. Seat 188 adds provenance: two programmatic stages,
monospace/cell renderer proven, columns are wrap artefact, pixel
channel closed. *Test:* exact 525-digit reproduction by a named
pipeline + seed in CI, or author/tool evidence ("how was the grid
made?"). *Cost:* no further simulation seats without a new named
mechanism; author question rides on §5. Weak, provenance-only.

**Row 13 — Mirror as imagery/identity.** Two records, opposite pulls:
2025-01-04 names no object/axis/operation; 2026-12-11 depicts the
grid identical on both faces (identity/duplication, not reflection).
Batch 16 enumerated reversal, doubling, dihedral D4 pools, layout
11+5+20+5+11, reversed text, mirror+skip, colour census: total
37,565 checked, hits 0, demoted imagery-only per agent-160 §5.
Permutation argument (160 §2): mirror adds no entropy and most filter
metrics are mirror-blind, so near-signal was never attributable
without the interaction contrast. One hole: seat 159 pixel diff
`NOT_RUN` (image not archived) — "identical faces" is
transcription-level until the original from status
2131392651085906022 is archived and diffed. *Test:* archive image +
re-run seat 159 (glyph-level asymmetry enumerated cell by cell), or
author naming object+operation. *Cost:* archival action + 1 CI re-run.
Mechanism dead as enumerated; do not spend variant seats (160 §5.5
revival conditions are exhaustive).

**Row 14 — Rainbow as vocabulary.** Eight records, zero parameters;
literal table cannot start (no target hash to reduce — agent-170 §2,
not merely "too big"); corpora/brainwallet-lookup dead (seat 168:
survival floor); colour channel dead (zero bits); iterated hashing,
reduction formalisation, index-table reading, TMTO cost models,
`#` plate (exactly one `#`, no parameters, seat 169) all weak closure
work, batch-17 CI oracle 53,247 hits 0, demoted vocabulary-only.
Live residue — negation selects grey, "table" asserts hash/search
completion — is part of row 1/4, not independent. *Test:* author
naming object + parameter (hash, space, target), agent-170 §6
question. *Cost:* shared author message. No further rainbow seats.

**Row 15 — Shanks as pointer + conditional finisher.** Author named
BSGS "very important" (2025-01-13) and never supplied the one input
it needs: a bounded set known to contain the scalar. Best derived
constraint (token twice, 48.7 bits) is ~127 bits short of comfortable
kangaroo (≥176) and ~117 short of the programme run ceiling (≥166;
run ≤2^90 width, refuse >2^110). Batch 18: Tonelli-Shanks and
SQUFOF/class-group dead on objects (author disambiguated BSGS;
sqrt(x³+7)=y is decompression), meme parameter-free, kangaroo costing
paper-only (feasible ≤2^90, GO at 2^100 if interval evidenced,
negative EV ≥2^110), token+middle bits exact with fragmentation
penalty (seat 177), relation lanes null (178/179), x-only gain √2.
Demoted pointer-only (agent-180), **with the correction that 180's
fragment pricing is superseded by 173 + 190** — BSGS as a finisher is
now *cheaper than the programme believed* for fragment-shaped inputs
(row 2), which makes the pointer slightly less empty but does not
supply an interval. *Test:* agent-180 §3 checklist satisfied in full,
in writing, pre-registered (bounded set + containment argument +
exact width + algorithm matched to shape + no hash step + costed
verified implementation + oracle/stop protocol + controls). Until
items 1–3 pass, NO-GO. *Cost:* 0 until a derivation exists; then
owner-PC search priced by width. No Shanks variant seats.

**Row 16 — 40-char fragment follow-on.** Same MITM design as row 2,
M = 2^21.681, cheaper; declared 40-char extracts (batch-13 lengths
included 40) censused for Base58-cleanliness and searched at declared
placements. *Test/cost:* fold into row 2's census if objects fit the
20,000 cap by pre-declared tier, else one follow-on census + PC
minutes-to-hours. Weak prior, near-free closure; do it only as
row 2's tail, not as its own programme.

**Row 17 — Uncompressed WIF target.** Cannot be excluded; no positive
evidence; untouched by Round 2. *Test:* any construction fitting
51/'5' better than 52/'K'/'L'; carry both targets in oracle checks
meanwhile (already programme practice). *Cost:* 0 marginal. Weak.

**Row 18 — Close-solver ingredients.** Author closeness claims
("1 person was really close", "so so close") with no disclosed method;
seat 185 found no public solver progress/close-call since Round 1 and
re-verified unsolved. Agent-186: closeness claims carry zero progress
weight unless a method is disclosed; they are F0-unfalsifiable.
*Test:* disclosure of what a close solver actually did (gated
community access or solver write-up). *Cost:* 0 (passive). Weak,
demoted.

**Row 19 — canalqb method.** Only concrete public method found
(Round 1, seat 083); self-labelled example/fictitious by its author;
untouched by Round 2. *Test:* author endorsement or a
non-demonstrative worked instance. *Cost:* 0. Weak.

### Dead ledger (carry-forward, with Round-2 updates)

Agent-091 rows 16–33 remain dead; Round 2 confirmed or extended
several and revived none except via row 2's repricing:

- Mask-as-coordinates, letters-as-information, colour-as-channel,
  image stego/metadata, literal token in grid/address/WIF, BINGO
  encoding, misspelling-letter codes, prose channels: dead,
  untouched or re-confirmed (188 closes pixel channel; 169 closes
  `#` plate parameters).
- Literal rainbow lookup / author-built table, published weak
  brainwallet corpora: dead, strengthened (161/162/167/168).
- Alternative Shanks (Tonelli/SQUFOF/class group): dead, confirmed
  in batch 18 (171/172) — record as confirming 091 row 26, not as
  BSGS evidence.
- Grey digits as BSGS endpoints; union-BSGS over token intervals;
  grey-as-shift: dead (shift killed by author; token routes repriced
  by 190 and still infeasible: token 5 @ p=31 ≈ 2^123.855; 20-char
  fragment ≥2^70.420 optimally placed — "20 cannot power BSGS alone"
  stands).
- Direct grey-map mechanisms as enumerated (batch-06 nine, 074 A–D,
  960 cross-product, scan family, match-count, mirror variants,
  relabellings): dead as enumerated. Row 1 survives only outside
  these families.
- Enumerated CI candidate families (brainwallet lists, hash
  constructions, trivial/date/small scalars, HASH160 relations,
  letter-position streams, colour joint maps, mask frames as
  enumerated in 075/092/batch 14): dead as enumerated.
- Sole-mechanism digit generators (all batch-15 classes): dead as
  sole mechanism; composite residue is row 12.
- Mirror-as-mechanism, rainbow-as-mechanism, Shanks-as-executable-step:
  demoted to imagery-/vocabulary-/pointer-only (label demotions under
  pre-registered rules, not proofs of absence — agent-190 §3; hash
  lanes cannot separate by construction, so do not quote demotions
  as kills).
- Pubkey/wallet-history shortcut, vanity generation, weak-RNG tool
  key, custodial/multisig/patterned scalar: dead or collapsed
  (189 R6–R11).
- "Solvable exactly as literally stated": dead (187). Solvability as
  intended: unproven, burden on extraction.

## 5. Top 5 and the single highest-value next action

**Top 5 by expected value of next test:**

1. **Row 2 — 36-char interior fragment census + union MITM (seat 190
   lane).** Only decisive test fully in our control; blocker was our
   own arithmetic; cost is one CI census + owner-PC hours.
2. **Row 1/7/8 — Author dummy worked example** (agent-186 §6 primary
   message, incorporating 189 §5.1 token-origin and output
   type/length/alphabet). Highest information of any single action:
   separates A/B from C, specifies pool/semantics/order, collapses
   fragment-vs-preimage fork. Discounted only by response probability
   (~20% usable one-letter/parameter answer under direct questioning,
   186 §5) and by being outside our control.
3. **Row 4 tail — Batch-19 CI verdict** on seats 181/182/183/184
   pre-registered lanes (KDF, template-fill, non-grey drivers,
   token-free). Already paid for; verdict closes or (on hit) solves.
   Includes fixing/recording seat-179 parity reporting before any
   relation/fragment search reads its nulls.
4. **Row 13 hole — Archive the 2026-12-11 mirror image and re-run
   seat 159.** Cheap archival closure of the one `NOT_RUN` in
   Round 2; glyph asymmetry, if any, is a specifiable operation,
   and identity confirmed removes the last transcription-level claim.
5. **Row 16 — 40-char fragment tail** folded into row 2's census/
   search tiers. Near-free closure of the next fragment length at
   corrected pricing.

**Single highest-value next action: execute seat 190 §2 exactly as
pre-registered** — CI Base58-clean census (cap 20,000, counts only,
controls separate) of all declared batch-13 36-char extracts +
batch-14 repaired-token mask frames, seat-179 parity fix and synthetic
solver proof, then owner-PC union MITM over real clean extracts ×
p ∈ {2,…,9}. Rationale: it is the only remaining test that is
decisive, specified, and unilateral. The author ask (top-5 #2) has
higher information *if answered well* and should be sent in parallel
by the owner — but its modal outcome is a theme answer, and the
programme should not idle a priced-in-hours decisive lane while
waiting on a ~15–20% operational reply. If the MITM hits, the puzzle
is solved and every model question collapses. If it nulls, the
36-fragment lane and mask-frame claim 3 close at all scalar
placements — the closure seat 138 aimed at and, pricing fragmentation
wrongly, only reached for the prefix — and the programme's remaining
value concentrates entirely in the author ask, after which parking
(agent-100 Option B, four reopen triggers) is the honest end-state
rather than another enumeration batch.

## Candidates / hits

- Candidates checked by this seat: **0**
- Hits: **0**
- Programme state: 190/200 seats, NOT SOLVED, cumulative hits 0.
  Round-2 gross counts are per-batch in §0 and must not be summed as
  unique coverage (agents 140/190).

## Verdict

After 190 seats the hypothesis space has a clear shape: one
author-asserted mechanism with no surviving instantiation (grey map,
row 1), one wrongly-killed test lane now repriced to trivial cost
(36-char interior fragment, row 2), two coherent construction models
(key-first retrofit ahead of puzzle-first brainwallet, rows 3/5), a
hash-completion tail awaiting its CI verdict (row 4), three theme
hints demoted to imagery/vocabulary/pointer (rows 13–15), and null
models that collectively outweigh expert metering roughly 80/20
(rows 7–9). Round 2 strengthened nothing by positive evidence; its
contribution is closure with exact bounds, plus seat 190's correction
— which is why the fragment lane sits at #2: not because it is likely,
but because it is the only place where the programme was wrong in a
way that hid a decisive, cheap test. Everything else now waits on
either that test or one author answer.

## Next step

Coordinator/owner: (1) run seat 190 §2 (census in CI, MITM on owner
PC, parity fix first); (2) send agent-186 §6 author message in
parallel; (3) record batch-19 CI verdict and archive the mirror
image for seat 159. No new enumeration batch is justified before
(1)–(3) report.
