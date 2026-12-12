# Agent 283 — BSGS interval derivation attempt A (scalar-first / constraint intersection)

**Candidates checked: 0 real. Hits: 0. NOT SOLVED** (280 seats before
batch 29, hits 0). Analysis + arithmetic only; optional verifier
`tools/ci/check_283_alg.py` (arithmetic + toy containment controls,
cap 20,000, counts only, **not run locally** — CI is the judge).
No author contact, no shared-file edit, no commit from this seat.

Sources: `README.md`, `PUZZLE.md`, `HINTS.md`, `agents/ROSTER3.md`,
batch 21–28 READMEs; seats 173 (interval routes/missing bits), 174
(kangaroo pricing), 177 (token bits), 179 (x-only √2), 180 (NO-GO
checklist), 190 (fragmentation-tax correction), 205 (placement audit),
210/220 (MITM readiness, frozen grand union F=169).

## Hypothesis

Attempt A is the top-down direction: start from the scalar `k` and
every constraint the artefact/author statements actually supply, and
try to *derive* — not assume — a set `S` with (i) width `≤ 2^90`
(the pre-registered run ceiling, seats 046/173; refuse `> 2^110`,
seat 180) and (ii) a containment argument that `k ∈ S`. BSGS needs
both halves. A narrow set without containment is a guess; containment
in a wide set is the whole keyspace. The Shanks hints (2025-01-06
meme, 2025-01-13 "very important", HINTS.md) supply neither half:
no interval, bound, step size, or range has ever been stated, and
PUZZLE.md records "No reduced key range has been published."

## Method

1. Enumerate every constraint type available after batch 28 and score
   each on four fields: **structure** (interval / AP / rectangle /
   unstructured), **width/measure**, **containment evidence**, and
   **multiplicity F** (how many equally-licensed variants must be
   unioned; union width grows by `log2 F`, seat 173 §0).
2. Try intersections: independent constraints multiply measures only
   if independence *and* containment are both proven for each factor.
   Check the three plausible intersections for double-counting.
3. Controls: (a) matched disjoint-interval control in the toy BSGS
   verifier — same width, same algorithm, interval shifted off the
   planted scalar must return null, proving width alone earns nothing;
   (b) the programme's standing controls for the underlying extraction
   lanes (grey F=169 real vs 202/254/267/228 controls, batch-22
   README — grey never beat controls; batch-23 residual cells null;
   batch-28 encoding zoo ENC-NULL-AS-ENUMERATED). Any interval derived
   from an extraction inherits that extraction's control standing.

## Evidence

### The constraint ledger (conditional widths; containment separate)

| Constraint | Structure | Width / measure | Containment | F / tax |
|---|---|---|---|---|
| Full keyspace | interval | 2^256 | certain | — |
| Compressed-WIF prefix chars ∈ K/L… (format only) | interval | ≈2^255 class | certain (format) | 0 usable bits |
| Known WIF prefix, L chars | single interval | L=20: 2^147.455; L=29: 2^94.734; **L=30: 2^88.876**; L=36: 2^53.728 (173 §1a) | only if the L chars are *known correct* | +log2 F over candidate prefixes |
| Known WIF fragment, L chars, scalar-zone placement | rectangle (interval-index × offset), **not** an interval | measure 2^(256−5.858L): L=29 → 2^86.119, L=36 → 2^45.113 (173/190/205) | only if fragment + placement correct | F=169 frozen union ⇒ +7.401 bits (220) |
| Known WIF suffix | arithmetic progression | BSGS-able as AP (173 §1c) | only if suffix known | as above |
| Token `9vw04` twice, repaired substring reading | unstructured | residual 2^207.3, **117.3 bits missing** to ceiling (177/179) | reading itself unproven; literal reading impossible in Base58 (PUZZLE.md contradiction 1) | unbounded readings |
| Token each-char-twice | unstructured | residual 2^242.6 (177) | unproven | unbounded |
| Grey 20 digits as decimal bound `k < 10^20` | interval | 2^66.439 — width fits | **none**: no statement links grey digits to scalar magnitude; small-scalar lanes already null in earlier batches | many digit-stream choices |
| Date/small-seed scalar | interval | tiny | none; seed lanes null (batch-24 README: date/time + small-seed scans, hits 0) | seed-space F already paid there |
| x-only matching / GLV (179) | — | √2 time, +1 bit width | certain, and nearly useless vs ≥117-bit gap | — |

### Intersection attempts (where attempt A actually tries to derive)

1. **Fragment ∩ token.** Does not multiply. If the fragment is the
   36-char mask extract, the token positions are *inside* it — same
   characters counted twice. If the fragment is a different extract,
   token containment is unproven (literal `9vw04` cannot occur in a
   Base58 WIF), so the product has an unproven factor. Either way: no
   derived interval.
2. **Fragment ∩ known prefix chars.** The K/L first-char restriction
   is already inside the attainability tax (173 §1a: prefix width
   exceeds measure by 2^8.615) and the placement pricing (205).
   Knowing more prefix chars *is* the L≥30 prefix route — which
   requires knowing 30 correct chars, the very thing no extraction
   has evidenced. Circular, not a derivation.
3. **Fragment ∩ checksum.** The 4-byte checksum is a deterministic
   function of `k`, not 32 independent known bits. It filters
   candidates (residue-class factor R in 190/205) but cannot shrink
   the search set below the fragment measure. Counting it as interval
   narrowing is the classic double-count; rejected.
4. **Two fragments at two placements.** Genuinely multiplicative
   *if* both extractions are correct and independent — but that
   squares the containment burden, and no single extraction has yet
   beaten its controls (batches 22/23/28). Intersection of two
   unevidenced sets is unevidenced, however narrow.

### What a valid derivation would have to exhibit (containment certificate)

Any future BSGS GO claim must present all five, pre-registered:
(1) the set `S` in closed form (interval/AP/rectangle parameters);
(2) width `≤ 2^90` after the `log2 F` multiplicity tax;
(3) a containment argument whose every step cites an author statement
or a control-beating extraction — not a theme hint (LR=1, seat 280);
(4) the matched control (disjoint/shuffled variant) returning null
under the identical procedure; (5) the failure reading fixed in
advance (null ⇒ which hypothesis dies). Attempt A could fill (1)+(2)
for several rows above and (3) for none of the narrow ones.

## Candidates

Real candidates generated/checked: **0**. Synthetic checks are in
`tools/ci/check_283_alg.py` only: arithmetic threshold rows plus
2,000 planted in-interval toy recoveries and 2,000 matched
disjoint-interval controls (counts only; CI verdict pending
coordinator — nothing here claims a CI result).

## Hits

**0.** Relation hits: 0 (none attempted against the real target).

## Verdict

**Attempt A fails to derive a BSGS interval, and the failure is
located precisely: containment, not width.** Width is cheap — a
30-char prefix (2^88.876), a 29-char fragment measure (2^86.119), or
even a decimal bound (2^66.439) all fit the 2^90 ceiling on paper.
What no route supplies is evidence that the true scalar lies in the
named set: the token reading is unproven and literally impossible as
stated, grey/encoding extractions never beat controls through batch
28, and every intersection either double-counts (token-in-fragment,
checksum, prefix attainability) or squares an unevidenced containment
burden. This confirms seat 180's NO-GO from the scalar-first side and
does not disturb the one feasible structured set the programme has:
the L=36 fragment **rectangle**, searchable by MITM (190/205/210) —
which is not a BSGS interval and whose containment question is
exactly "is one of the F=169 fragments correct at p=2..9", already
frozen as Run A pending owner approval. Shanks remains pointer-only;
the missing input is still ≥117.3 bits of *evidenced* constraint on
the token lane, or one control-beating extraction on the fragment
lane. Attempt B (seat 284) should not re-derive these rows; its
non-overlapping space is bottom-up constructions (e.g. author-plausible
scalar-generation procedures that would *imply* a range).

## Next

1. Coordinator: wire `check_283_alg.py` into batch-29 CI; report
   counts/hits only. A red arithmetic row invalidates the table
   numbers above, not the containment argument.
2. Seat 290 synthesis: carry the five-field containment certificate
   as the BSGS GO gate; no interval search above 2^90 without it,
   none above 2^110 at all (seat 180 rule, reaffirmed).
3. Revival conditions only: a parameter-bearing author answer
   (range/bound/step), or a pre-registered extraction beating matched
   controls — either converts a conditional row above into a derived
   set. Theme hints, closeness claims, and narrower paper widths do
   not.
