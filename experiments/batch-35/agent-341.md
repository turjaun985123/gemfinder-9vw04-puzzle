# Agent 341 — 36-char mask arithmetic: formal classes

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Design/formalisation only (batch-35 design-default, agent-300 §3):
no local run, no candidate constructed or printed, no author
contact, no shared file edited. Script `tools/ci/check_341_mask.py`
(pure stdlib, counts only, cap 20,000 enumerated arithmetic
objects, planned < 5,000) is for the coordinator's CI; every count
below is hand-derived and asserted in the script, pending CI.
Sources: `PUZZLE.md`, `HINTS.md`, `agents/ROSTER4.md` (batch 35),
batch-14 README + agent-140, agent-242, batch-28 README/agent-280,
batch-30 agents 291/293/300.

## 0. The object, exactly

2025-01-02 author example (HINTS.md):
`******9vw04********************9vw04`, "All 5 of these numbers and
letters appear 2 times in the private key example."

- Length 36 = 6 stars + token(5) + 20 stars + token(5). Stars 26,
  token chars 10, token starts at offsets 6 and 31, start-to-start
  spacing 25, chars between tokens 20, tail after second token 0.
- A WIF is 51 (uncompressed) or 52 (compressed) chars: the mask is
  short by 15 or 16 chars. Base58 excludes `0`, so the token cannot
  occur literally in WIF text (PUZZLE.md contradictions 1–2).
- Standing verdicts this seat must not re-spend: literal-in-WIF is
  proof-dead (agent-140 claim 1); the 36-char preimage frame
  `[head6][token][middle20][token]` was enumerated in batch 14
  (real 9,304, controls 36,848, hits 0) and **demoted to weak**,
  head-6 unsourced, no control-beating middle; seat 242 priced
  token-twice grinding (substring-twice 48.7–58.6 bits, not ground;
  each-char-twice ~13–14 bits, feasible) and concluded the mask is
  **schematic** — "evidence about counts/spelling, not about
  substring positions"; batch-30 (291 row 7, 293 token/mask row)
  carries token/mask as a strained shape, literal-in-preimage only.
  Batch 28 (ENC-NULL-AS-ENUMERATED) spent the encoding-zoo forms.
  **Duplicates of any of those lanes are zero coverage** (§5).

One distinction governs everything below: **the stars are
wildcards, not known characters.** The mask alone therefore yields
**zero fragments** to the MITM census in every class — its known
content is 10 token chars in two runs of 5, far under the ≥29-char
contiguous-fragment frontier (seats 190/205/217; L24–28 infeasible
at any F≥1). A fragment exists only if an *extraction* supplies the
star characters; that yield belongs to the extraction, is routed
through dedupe + seat-220 tier pricing with placement recorded,
and requires matched controls (M/G/N + shuffled) before it counts
as anything. This seat does not grind, and no class below
authorises grinding.

## 1. Partition and priors

Classes are partitioned by **what the star-run lengths (6, 20) map
to**. Priors are judgement, conditional on the mask utterance
being one of these readings, stated before any check (this seat
runs none), with sensitivity ranges. They are priors over author
intent; several classes are observationally overlapping (§3), so
evidence must never be summed across them. Every WIF-locus class
is conditional on the `0`→`o` repair (`9vwo4`); the literal-token
subcase of each has prior **0**, proof-dead. The repair itself is
seat 342's scope.

| # | Class | Prior | Range |
|---|---|---:|---|
| A1 | Illustration / schematic, no count or position content | 0.38 | 0.25–0.50 |
| A2 | Count-only: each of 5 repaired chars exactly twice in WIF | 0.17 | 0.08–0.25 |
| B | Exact 36-char other string (preimage/passphrase frame) | 0.05 | 0.02–0.10 |
| C | Exact contiguous WIF fragment, placement p free | 0.08 | 0.03–0.15 |
| D | Truncated / deletion / ellipsis-compressed display | 0.07 | 0.03–0.12 |
| E | Scaled / proportional star runs | 0.01 | 0.00–0.03 |
| F | Two-token spacing constraint only (d = 25) | 0.06 | 0.02–0.10 |
| G | Full-WIF mask miscount (author meant 51/52, gaps free) | 0.10 | 0.05–0.18 |
| H | Residual (wrap, mirror, length-changing encoding, other error) | 0.08 | 0.03–0.15 |
| | **Sum** | **1.00** | |

A1+A2 = 0.55 is the seat-242 schematic conclusion priced: the
author drew an example of "appears 2 times", and the cheapest
author-cost reading of "2 times" is the count property. B is
priced at its post-batch-14 demoted-weak level, not its
pre-enumeration level. Nothing here moves the batch-30 judgement
weights (K 6.4 / P 5.5 / N 88.1); these priors subdivide one hint's
semantics, they are not construction-direction weights.

## 2. Classes: arithmetic, falsifier, fragment yield

Notation: L ∈ {51, 52}; omitted = L−36 ∈ {15, 16}; gaps
(a, b, c) = chars before token 1, between tokens, after token 2,
so a+b+c = L−10 ∈ {41, 42} in any full-WIF reading. Mask gaps are
(6, 20, 0).

### A1. Illustration / schematic
Stars are filler typed to look like a redacted key; 6 and 20 carry
no information (author stopped typing stars). Arithmetic: none —
that is the claim. Consistent with the 2021 funding predating the
puzzle and with "not taking things at face value" (2026-11-21).
*Falsifier:* only positive evidence against it — an author
parameter stating positions/counts, or a control-beating
extraction whose output matches mask arithmetic (exact spacing,
exact gaps) beyond matched-control rates. Null enumerations can
never falsify A1; do not quote them as doing so.
*Fragment yield:* 0, by definition.

### A2. Count-only (each char twice)
"All 5 … appear 2 times" read as a multiset property of the
(repaired) WIF; the mask's contiguity is drawing, not substring.
Arithmetic (seat 242, not re-derived as new coverage): expected
grind ~1.1×10⁴ trials at L=52 (~13.4 bits), ~1.6×10⁵ in a 36-char
string; an existing key satisfies it with probability ~10⁻⁴, so
noticing needs no grind. As a *filter* on candidate outputs it is
worth only those ~13 bits (agent-193: tens of bits vs ≥176
needed) — no search consequence.
*Falsifier:* the solved key (each-char counts ≠ 2), or an author
statement that positions are exact. No enumeration falsifies it.
*Fragment yield:* 0. A count filter is not a fragment and must not
be routed to the MITM census.

### B. Exact 36-char other string (preimage frame)
The mask is exact-length and exact-position, but its locus is not
the WIF: a 36-char passphrase/preimage `[head6][9vw04][middle20]
[9vw04]` hashed/decoded to the scalar — the one locus where `0`,
lowercase and 36 are all legal at zero author cost (agent-140
claim 2). Arithmetic: 6+5+20+5 = 36; middle 20 matches the
grey-pick count, which was the original structural argument.
**Status: demoted weak.** Batch 14 enumerated the pre-registered
middles (real 9,304 / controls 36,848 / hits 0); head-6 remains
unsourced; batches 22–23 produced no control-beating middle
(agent-293). Re-running any enumerated middle/head/hash
combination is a duplicate: zero coverage.
*Falsifier:* enumerated subcases are already falsified as
enumerated. The class revives only on a *sourced* head rule or a
control-beating middle mechanism outside agent-130's list, stated
before checking, with M/G/N + shuffled controls.
*Fragment yield:* 0 to MITM (a preimage is not a WIF fragment).
Conditional yield is to the hash lane, and only for a genuinely
new sourced middle — none is proposed here.

### C. Exact contiguous WIF fragment (interior included)
The 36 shown chars are a contiguous substring of the WIF (token
repaired), stars = literal unknown WIF chars, at placement
p = omitted head chars. This is one class; prefix, suffix,
interior and centred are placements, not separate hypotheses, and
must not each collect prior mass.
Arithmetic: p ∈ 0..15 (L=51, 16 placements) or 0..16 (L=52, 17).
Token starts at p+6 and p+31 (L=52: 6..22 and 31..47); tail =
omitted−p. Interior (both ends omitted): p = 1..14 (14) /
1..15 (15). Prefix p=0 (gaps 6,20,15|16); suffix p=15|16
(gaps 21|22,20,0). Centred: L=52 p=8, tail 8, tokens at 14,39;
L=51 p=7 (tail 8, tokens 13,38) or p=8 (tail 7, tokens 14,39).
Seat 190/205 pricing applies *if* the 36 chars were known
(centred ≈2^23.556 MITM, no attainability gate; p≥12 dead at
family scale, seat 216) — but they are not known: 26 of 36 are
wildcards. Pricing a search on mask positions as if the author
paid 58.6 bits to put repaired tokens at slots 6/31 is exactly
what seat 242 forbids.
*Falsifier:* per-extract only. If an extraction supplies a
36-char string and union MITM nulls at all p in scope, that
extract is dead as a fragment; class C survives (some other
string could be the fragment). Class-level falsifier is again an
author statement or the solved key.
*Fragment yield:* **0 from the mask alone.** Conditional: an
extraction-supplied, Base58-clean 36-char string routes to the
MITM census (dedupe vs frozen F=169 and tiers, seat-220 pricing,
placement p recorded, controls mandatory) — that is the existing
Run A/B lane, not new yield created by this formalisation.

### D. Truncated / deletion / ellipsis-compressed
The display omits chars: shown order and shown star counts are a
compressed rendering of a 51/52-char string.
- *Single contiguous deletion* of 15/16 chars (truncation of head
  or tail, or a cut between the tokens): extra chars concentrated
  in exactly one gap — exactly **3 gap triples per L**:
  (21|22, 20, 0), (6, 35|36, 0), (6, 20, 15|16). The first and
  third are C's suffix/prefix placements (duplicates, §3); only
  the middle-cut triple (spacing expands to 40|41 start-to-start)
  is observationally new.
- *Ellipsis / lower-bound runs:* each star run is a minimum,
  a≥6, b≥20, c≥0, extra 15/16 distributed freely:
  C(17,2)=**136** triples (L=51), C(18,2)=**153** (L=52).
*Falsifier:* solved key / author statement; the middle-cut
subcase additionally dies if a control-beating extraction ever
fixes spacing at exactly 25. No enumeration is proposed: 136–153
gap triples × unknown star chars is a constraint set, not a
candidate set.
*Fragment yield:* 0 (wildcards remain wildcards under compression).

### E. Scaled / proportional
Star runs scaled from 36 to WIF length. Four conventions exist and
they disagree, which is itself the finding:
- S1 scale everything by L/36: token length 5·51/36 = 85/12 ≈ 7.08
  / 5·52/36 = 65/9 ≈ 7.22 — incoherent, the token is known to be
  5 chars. Dead by identity.
- S2 scale runs only by L/36, tokens fixed: head 8.5/8.67, middle
  28.33/28.89, total 46.83/47.56 — short by 25/6 ≈ 4.17 /
  40/9 ≈ 4.44 chars; needs an invented tail.
- S3 scale runs to fill L−10 (factor 41/26 / 42/26): head
  9.46/9.69, middle 31.54/32.31; sum-preserving floor/ceil
  roundings: {(9,32),(10,31)} / {(9,33),(10,32)} — 2 variants
  per L.
- S4 scale token starts by L/36: starts 8.5/8.67 and 43.92/44.89;
  floor/ceil roundings 4 variants per L, all fitting with tail ≥2.
No convention is sourced in any hint; choosing one post hoc is
multiplicity without a prior (≥4 conventions × 2 lengths ×
roundings). Prior 0.01, and no test is authorised by this seat.
*Falsifier:* none available short of author statement — a further
reason it earns no enumeration.
*Fragment yield:* 0.

### F. Two-token placement arithmetic (spacing only)
Only the relative placement is asserted: repaired token occurs
twice at start-to-start spacing exactly 25 somewhere in the WIF;
star counts beyond that are not literal (head may be <6).
Arithmetic: exact-spacing window pairs = **22** (L=51, first start
0..21) / **23** (L=52, 0..22). Adding head≥6 collapses to C's
16/17 placements — the same objects, duplicate. Any-spacing
non-overlapping window pairs = **903** (L=51) / **946** (L=52),
identical to the free gap-triple counts (§G) — a useful identity
check, asserted in the script. Cost side (seat 242): twice at
exact spacing anywhere ≈54.1 bits grind — not ground; as a filter
it is ~54 bits against ≥176 needed, still no search consequence,
and the 20 chars between tokens are unknown, so there is no known
contiguous run longer than 5.
*Falsifier:* solved key / author statement. A null over extracted
candidates falsifies only those candidates.
*Fragment yield:* 0. A spacing constraint over wildcards is not a
census object; routing it to MITM would be a category error.

### G. Full-WIF mask miscount
Author meant to mask a whole WIF and typed 26 stars instead of
41/42; token positions in the drawing are approximate, gaps free:
a+b+c = 41/42, a,b,c ≥ 0 → C(43,2)=**903** / C(44,2)=**946** gap
triples. This contains D's 136/153 minima triples and F's
exact-spacing placements as subsets. Intent differs from D/F
(error vs compression vs spacing claim); observations do not.
*Falsifier:* author statement / solved key only.
*Fragment yield:* 0.

### H. Residual
Wrap-around token (second occurrence straddling the WIF end),
mirrored mask (runs read 20,6 — note the script's control:
permuted runs give identical placement counts 16/17, so placement
counting cannot distinguish mirror from original), length-changing
encodings (36-char hex/base36/decimal form of something), or plain
author error of another shape. Hex/base decoding lanes were
enumerated in batch 14 (seat 136) — duplicates there are zero
coverage. Prior 0.08 is a honesty reserve, not a lane.
*Falsifier:* per-subcase only, as enumerated.
*Fragment yield:* 0 unless a named subcase supplies a sourced,
control-tested extraction — none does here.

## 3. Overlap / non-identifiability (do not double-count)

- C placements ⊂ F exact-spacing pairs ⊂ G free triples;
  D minima triples ⊂ G; D deletion triples: 2 of 3 are C
  placements. Any future observation fitting one fits its
  supersets; LR must be computed once, against the most specific
  class the observation actually distinguishes.
- A2, F, G are all compatible with a key-first author reading a
  property off an existing 2021 key; B requires puzzle-first
  construction; C/D/E require the author to know WIF positions —
  strained by batches 25–26 in both directions (agent-291/293).
- The mask's tail-0 (second token flush at the end) is evidence
  for nothing by itself: it is predicted by A1 (stopped typing),
  C-prefix, D-tail-cut and B alike.

## 4. Controls and multiplicity

No extraction is performed, so no extraction control is owed by
this seat; the script carries the two controls that apply to
counting itself: permuted runs (20,6) → identical placement counts
(16/17), and literal-vs-repaired Base58 membership (4/5 vs 5/5).
Any future seat claiming mask-arithmetic separation from an
extraction must pre-register: class (one of A2/B/C/D/F/G), exact
gap/spacing prediction, matched M/G/N + shuffled controls at equal
length/alphabet, dedupe against the frozen census, and a
batch-35-wide multiplicity price (seats 341–348, seat 349 owns the
audit). Base58-clean passers and near-misses are non-signal by
pre-registration (agent-300 batch-35 close rule).

## 5. Duplicate ledger — zero coverage, stated plainly

This seat's new coverage is the partition, priors, overlap
accounting and exact counts only. The following are **duplicates
if re-run, contributing zero coverage**: batch-14 mask-middle
enumerations and seats 075/092 frame checks (class B as
enumerated); seat-242 grind/count pricing (A2/F cost side);
seats 190/205/216 placement pricing and 210/220 census tiers
(class C finish, already built and gated); batch-28 zoo forms
touching token/mask (276 phonetic, 278 keyboard); seat-136
decoding lanes (class H subcases). Candidates checked by this
seat: **0**. The script enumerates integer arithmetic objects
only (placements, gap triples, window pairs, rounding variants),
cap 20,000 asserted, counts only, no oracle.

## 6. Verdict and routing

The 36-vs-51/52 contradiction resolves formally into nine
classes, of which the schematic/count pair (A1+A2, prior 0.55)
needs no arithmetic rescue, the exact-frame class B is demoted
weak as enumerated, and every positional class (C/D/E/F/G, prior
0.32 combined) asserts constraints over wildcards that **yield
zero MITM-census fragments from the mask alone** — the known
content is two 5-char runs, under the ≥29-char frontier by 24
chars. No class authorises a new enumeration from this seat.
Routing: (i) any future extraction-supplied ≥29-char string goes
to the existing census/dedupe/tier lane with placement and
controls, whatever class motivated it; (ii) the discriminating
observation remains an author parameter (mask = example or actual
positions? — seat 242's question) or a control-beating extraction;
(iii) seat 350 should record mask semantics as
**formalised, schematic-leaning, yield-zero**, with capped Δ at
most once for the batch. NOT SOLVED. Hits: 0.
