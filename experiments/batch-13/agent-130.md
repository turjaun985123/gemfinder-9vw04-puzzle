# Agent 130 — Scan-semantics coverage map + batch-14 input pre-registration

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.
Synthesis only: no script, no candidate constructed or printed, no
local run. Sources read: `agents/ROSTER2.md`, `experiments/batch-07/
agent-066.md`, batch-11 and batch-12 READMEs, `tools/ci/
check_074_greymap.py` (plus batch-08/10 READMEs for the recorded CI
counts of seat 074 and the seat-092 frame work).

Scope caveat, stated once and applied throughout: seats 121–129 are
**roster-planned, not results** at this writing. "Planned (13)" below
means ROSTER2 assigns that semantics to a batch-13 seat; it does not
claim the seat's exact enumeration, counts, or verdict. Likewise
batch 12's README records 10/10 seats ran with CI verdict pending at
read time, while batch 11 is recorded CI-green (real 334, controls
1,208, hits 0). Nothing below upgrades either status.

## 1. What "scan semantics" decomposes into

A scan rule is a point in this axis space; coverage claims are only
meaningful per axis value, not per family name:

1. **Predicate** — what makes a pool element the pick: digit equals
   the sought grey digit (match), a count of elements skipped
   (skip), a count of elements copied (take-run), membership in a
   digit bucket, or a cursor advanced by the digit value.
2. **Direction / traversal order** — forward, backward, reading
   order vs some other order over the grid.
3. **Start** — pool start, an anchor, each anchor in turn, a token
   position.
4. **State** — continuous pointer vs restart per anchor/pick;
   pointer position after a pick (on it, past it, advanced further).
5. **Boundary** — wrap modulo pool, no-wrap stop, wrap-once.
6. **Take unit** — letter, digit, pair, next char, neighbouring
   element.
7. **Digit order** — as listed, cyclically repeated, sorted,
   first-appearance, descending, reversed.
8. **Pool** — all 525 pairs, coloured pairs, a row / 26-cycle block /
   colour class window, post text, alphabet cycle, digit stream.
9. **Stop / length** — 20 (natural pick count), 36/40/51/52 by
   continuation, tiling, or truncation — these are different claims.
10. **Post-processing** — transform (T1–T4 in ROSTER2), mirror /
    reversal of the extract, encoding lane (literal WIF, E1 sha256,
    E2 mask-frame, E3 double-hash, decimal-digit scalar).

Agent 066's prior still governs ranking: one sentence, by eye, no
arithmetic rescue; `0`, the missing `8`, and repeated digits must be
ordinary; length must close without invention (20 picks = the mask's
20-char middle segment is the best length clue). A semantics that
needs a tie-break, a modulus rescue, or an invented scale factor
starts demoted however cheap it is to enumerate.

## 2. Coverage map

### 2.1 Tested in round 1 — seat 074 (`check_074_greymap.py`)

Exact enumeration, grey source plus M/G/N controls through the
identical pipeline (no shuffled-grey control in this script):
generated 460, checked 486, literal-valid 0, hits 0 (batch-08 CI).

| Family | Predicate | Direction / start / state | Boundary | Take | Lengths | Lanes |
|---|---|---|---|---|---|---|
| A cont-fwd | digit = sought grey digit | forward from pair 0, continuous pointer, moves past pick | wrap mod 525 | letter, pair | 20/36/40/51/52, digit sequence cycled | literal-if-valid, else sha256; +decimal scalar if all-digit |
| A cont-back | match | backward from pair 524, continuous, moves past pick | wrap mod 525 | letter, pair | same | same |
| A restart-fwd | match | restart per pick, seek forward **exclusive** from that pick's anchor, anchors cycling | wrap mod 525 | letter, pair | same | same |
| B per-anchor skip | skip-count from own anchor | offsets `+(d+1)` and `+(d-1)` flat; row-strict `+(d+1)` (pick dropped if it leaves the anchor's 25-pair row); char-level skip `d` chars after the anchor digit, take next char | wrap mod 525 / 1050 chars; row-strict drops instead | letter, digit, pair (flat/row); single char (char-level) | bases tiled/truncated to 20/36/40/51/52 | same |
| C take-d runs | copy `d` per anchor | next `d` chars after anchor pair; next `d` pairs after it; first `d` chars of anchor's row; concatenated in anchor order, `d=0` contributes nothing | wrap flat where applicable | chars / pairs as copied | concatenated base tiled/truncated to 20/36/40/51/52 | same |
| D bucket | digit bucket membership | pool scanned bucket by bucket; order 0–9 ascending, or source first-appearance with unseen digits appended ascending | whole pool, then truncate | letter only | first 20/36/40/51/52 | same |

What 074 did **not** cover, and therefore what its null does not
close: E2 mask-frame and E3 double-hash encodings of any A–D
extract; transforms T2–T4 or extract reversal applied to A–D;
shuffled-grey control; any pool restriction for family A (all 525
pairs only — coloured pool appears only in D); sorted / descending /
reversed digit order as the *seek* order in A; no-wrap termination;
take-digit or take-neighbour in A; two-digit-chunk granularity in
any family. (Seat 092 later put 066 A–E picks inside a mask frame —
36 unique picks, frame-36 checked 3,456, hits 0, batch-10 CI — so
"074 extract as frame middle" is partly spent already; §4 dedupes
against it rather than recounting it as new.)

Round-1 non-scan closures recorded by agent 066 (batches 01–06),
relevant because they bound what a scan variant may re-propose:
offset `±d` from own anchor, same-row column `d`, variable skip
walk, digit-as-index into cycle/alphabet, digit-pair coordinates,
sorting 20 things by grey digit, grey indexing M/G/N sequences,
mirror doubling / chaining. These are dead or weak as stated there;
a batch-13/14 variant that is one of them with a new name is not new
coverage.

### 2.2 Tested in round 2 — batches 11–12 (cursor-advance, not matching)

The 960-combination cross-product, covered exactly once across seats
101–120: pool 5 (grid-letters, grid-pairs, post-text-alnum,
alphabet-cycle, digit-stream) × base 0/1 × granularity digit/pair ×
order take/sorted × transform T1–T4 × mirror M0/M1 × encoding
E1–E3, with M/G/N and fixed-seed shuffled-grey controls; literal-WIF
lane where length allows. Semantics: cursor starts at pool index 0
and **advances by `v+base` modulo pool length** per map value `v`.

This is a skip-walk over five pools with transforms, mirror, and
all three encodings — broad on axes 7, 8, 10, narrow elsewhere. It
does not test: the match predicate at all; per-anchor restart;
bucket order; take-d runs; local windows; chunk-as-coordinate;
no-wrap; any start other than cursor 0; take-neighbour units.
Conversely, batch 13 should not re-spend seats re-deriving
cursor-advance variants that differ only in transform/mirror/
encoding — that cube is closed (subject to batch 12's pending CI
verdict in its README).

### 2.3 Planned in batch 13 — seats 121–129 (roster scope only)

| Seat | Roster semantics | New axis values vs §2.1–2.2 |
|---|---|---|
| 121 | Next-matching cont-fwd, take letter, lengths 20/36/40/52, E1–E3 + controls, audit 074 first, only new lanes | E2/E3 lanes for A cont-fwd (074 had sha256/literal only) |
| 122 | Next-matching cont-backward + restart-per-anchor beyond 074 | whatever backward/restart variants 074's single forms missed |
| 123 | Take pair / take digit / take next-letter-after-match | take units in A beyond letter/pair |
| 124 | Grey digit = count to skip then take (skip-`d`, skip-`d+1`, skip-`d-1`) across pools | skip predicate over pools other than anchor-relative B; note offset naming must be reconciled with 074 B (`+(d+1)`, `+(d-1)`) so identical offsets are not recounted as new |
| 125 | No-wrap (stop at grid end) and wrap-once; length-outcome census | boundary axis for scan |
| 126 | Bucket/order: stable sort by digit over special pairs, first-appearance, descending | bucket pool/order beyond 074 D |
| 127 | Per-anchor local window: digit indexes within row / 26-cycle block / colour class | local-window pool + index predicate |
| 128 | Two-digit chunk: absolute pair index / row+col coordinate / offset from anchor | chunk granularity (066: coordinate form was dead in round 1 for out-of-range values; 128 must state its range handling, not silently rescue with mod) |
| 129 | Starting points: each anchor as start, token-position starts, mirror starts | start axis for scan |

### 2.4 Still untested after 121–129 (assuming roster scope executes)

Ranked in §3; listed here for completeness of the map:

- **Match-count scan**: take the `d`-th matching pair (skip `d-1`
  matches), with `d=0` read as first match / tenth match / no pick.
  Neither 074 A (first match) nor 124 (skip pool elements) is this.
- **Seek-order variants of A**: grey digits sorted ascending /
  descending, or reversed, as the order of digits sought. Sorted
  order was tested for cursor-advance (11–12) and bucket (126
  planned), not for next-matching.
- **Pool-restricted matching**: next-matching within coloured pairs
  only, within non-coloured pairs, or within the anchor's colour
  class as a *continuous* scan (127 is per-anchor window indexing,
  a different state model).
- **Traversal orders other than reading order**: column-major,
  serpentine (boustrophedon), row-reversed-only, column-reversed-
  only as the scan order for family A. Batch 16 plans dihedral
  readings as *pools for the grey map*; dihedral order under the
  match predicate is a distinct cell unless 151–153 state it.
- **Transformed target digit**: seek `d+1 mod 10`, `d-1 mod 10`, or
  first pair whose digit is `≠ d` / `> d` / `< d` (anti-match and
  inequality scans).
- **Neighbour takes**: letter/pair immediately *before* the match
  (123 plans next-letter-after; before-match is the mirror cell),
  and pair-before/pair-after.
- **Hybrid state**: after a match, advance pointer by `d` further,
  or by 26 (same letter, next block), before seeking the next digit.
- **Bounce boundary**: reverse scan direction at grid end instead
  of wrapping or stopping (125 plans no-wrap and wrap-once only).
- **No-repeat / dedupe scan**: skip a match whose letter was
  already taken; seek the same digit until a new letter appears.
- **Chunk-as-count**: two-digit chunk as a skip count or match
  count (128 plans chunk as index/coordinate/offset, not count).
- **Local windows beyond 127's three**: column window, diagonal,
  3×3 neighbourhood around the anchor.
- **Post-processing of scan extracts**: T2–T4 transforms and
  extract reversal applied to family-A/B extracts under E1/E3
  (11–12 applied them to cursor extracts only; 121 adds E1–E3 to
  cont-fwd letter-take, transform coverage there is roster-silent).
- **Restart-inclusive matching**: degenerate — the anchor's own
  digit equals the sought digit by construction, so inclusive
  restart always self-selects. Dead by construction; do not spend
  a seat. Likewise counting pairs between anchors is constant
  (agent 066) and carries no information.

## 3. Ranked remaining scan semantics

Ranking = author-plausibility (066 constraints) × distinctness from
§2.1–2.3 × cheapness. All entries: grey source plus M/G/N and
shuffled-grey controls through the identical pipeline, counts/hits
only, pre-registered cap per seat, lengths 20 first then 36/52 by
continuation (not tiling) where the rule naturally continues.

1. **Match-count scan (take the `d`-th match).** One sentence a
   human can do with a finger: "for each grey number, find that
   many of that digit, take the letter." `0` needs one stated
   reading (first match is the natural by-eye rescue; tenth and
   no-pick as declared variants, not shopped afterwards). Repeats
   and missing `8` ordinary; any letter selectable; continues to
   36/52. The strongest untested cell in the map.
2. **Seek-order variants of next-matching** (sorted ascending,
   descending, reversed grey order; cont-fwd, take letter).
   "Which characters, in what order" makes order a first-class
   unknown; the sorted form also tests whether the map is a set of
   digits to find rather than a sequence. Cheap: three lanes.
3. **Pool-restricted next-matching** (coloured-only, non-coloured,
   same-colour-class continuous). The mirror image shows the grid
   on both faces and the grey pairs are coloured; "look only at
   the coloured ones" is a plausible by-eye restriction 074 A never
   applied. Length closure must be stated: coloured pool is small,
   so wrap behaviour is part of the spec, not an afterthought.
4. **Before-match neighbour take** (letter and pair immediately
   preceding each match, cont-fwd). Completes 123's after-match
   cell; by-eye equally simple. Demoted below 1–3 only because
   "take the character before the one the number names" fits the
   hint wording worse than taking the named character itself.
5. **Traversal-order scans** (column-major, serpentine). A human
   scanning a printed grid could plausibly read down columns;
   serpentine is a puzzle-book staple. But neither is hinted, and
   batch 16's dihedral work may cover part of this space — check
   151–153's stated predicate before spending a seat, and only run
   the match-predicate cells they do not claim.
6. **Chunk-as-count** (two-digit chunk = skip count, then take;
   and chunk = match count). Chunk granularity is otherwise only
   index/coordinate/offset (128) or cursor values (11–12). Counts
   up to 96 are tedious by eye, which demotes it; `03`/`14` chunks
   are the only small ones. Include only with a stated wrap rule.
7. **Bounce boundary + hybrid advance** (reverse at grid end;
   advance `d` or 26 after a match). Mechanically distinct, weak
   hint fit: each adds a second rule to the sentence. Run as one
   combined "state variants" seat if 1–4 are null, not before.
8. **Anti-match / inequality / transformed-target scans.**
   Distinct but hint-hostile: the author said the numbers tell you
   which characters to take, not which to avoid or a shifted digit
   to seek (and explicitly denied shift instructions). Lowest
   priority; a positive here would need to beat controls by a wide
   margin to overcome the prior.
9. **No-repeat-letter scan, column/diagonal/3×3 windows.**
   Apparatus-heavy or state-heavy with no hint support. Recorded
   so the map is complete; do not schedule unless 1–8 and batches
   14–19 all close null and a fresh-eyes seat re-raises them.

Explicitly not remaining: restart-inclusive matching and
between-anchor gap counting (degenerate, §2.4); any re-run of the
11–12 cursor cube under new transform/mirror/encoding labels;
074 A–D under sha256/literal lanes already checked.

## 4. Batch-14 inputs pre-registered (20-char middles, mechanism names only)

Batch 14 (seats 131–140) is the mask-middle deep dive. This section
freezes **which mechanism sources may supply a 20-char middle**, by
name and parameters only — no candidate strings anywhere. Admission
rules, binding on 131–140 unless amended before any batch-14 run:

- **Exact-20 rule**: a source is admitted only if its natural
  extract is exactly 20 chars, or it is a declared first-20 of a
  longer natural extract (marked †). Tiled extracts are excluded —
  tiling invents the middle's tail. The coordinator verifies length
  from each seat's generation code before CI; a source whose
  natural length is not as claimed here is dropped, not repaired.
- **Identity middle**: the middle is the extract as generated
  (T1). T2–T4 transforms, reversal, separators, and case variants
  belong to seat 135's passphrase lanes, not to extra middle
  sources, so the middle list is not multiplied by post-processing.
- **Dedupe before counting**: middles deduped against each other
  and against seat 092's already-checked frame constructions
  (in CI, by hash, never printed); duplicates are reported as
  duplicates, not as new checks. Novelty in batch 14 is the hash
  variants (131), head-slot rules (132), placements (134), and
  decoding lanes (136) — not re-checking 092's exact frames.
- **Paired controls**: every admitted mechanism also runs with
  M/G/N digit sequences and shuffled grey as its control middles
  (seat 139's separation test); control counts reported separately,
  never merged into real totals.
- **Caps**: per-seat cap 20,000 oracle checks as rostered for 131;
  if the admitted list × a seat's frame/hash variants would exceed
  its cap, the seat truncates by the tier order below and reports
  the truncation — it does not raise the cap or shop variants.
- **Signal override**: if any batch-13 seat (121–129) reports a
  readable, token-bearing, or control-beating extract, that
  mechanism's middle moves to the head of Tier 1 and the decision
  is recorded before batch 14 runs. Absent such a signal, tier
  order is by 066 plausibility and length naturalness only.

### Tier 1 — natural 20, highest plausibility

1. Next-matching cont-fwd, take letter, first 20 picks (074 A / 121).
2. Next-matching restart-per-anchor, take letter, 20 anchors (074 A).
3. Next-matching cont-back, take letter, first 20 picks (074 A / 122).
4. Next-matching cont-fwd, take next letter after match, 20 picks (123).
5. Per-anchor skip-`d`-take-next, take letter (074 B, offset `+(d+1)`;
   letters cycle-forced per 066 — admitted as a core/passphrase-stage
   middle, judged accordingly).
6. Per-anchor offset `+(d-1)`, take letter (074 B).
7. Char-level skip-`d` after anchor digit, take next char (074 B).
8. Per-anchor local-window index, within row, take letter (127).
9. Per-anchor local-window index, within 26-cycle block, take letter (127).
10. Per-anchor local-window index, within colour class, take letter (127).
11. Two-digit chunk as offset from anchor, take pair (128;
    10 chunks × 2 chars = 20 exactly).
12. Two-digit chunk as absolute pair index, take pair (128; same
    length arithmetic; admitted only if 128 states a non-rescue
    range rule).
13. Cursor-advance extracts, digit granularity, take-order and
    sorted-order, base 0 and base 1, pools grid-letters /
    post-text-alnum / alphabet-cycle (batches 11–12; 12 named
    sources, each admitted only under the exact-20 rule).
14. Next-matching cont-fwd from each anchor as start, take letter,
    20 picks (129; a family of at most 20 sources, deduped;
    token-position and mirror starts from 129 admitted in Tier 2).

### Tier 2 — declared first-20 or weaker length closure

15. Take-`d` runs: next `d` chars after anchor pair, first 20† (074 C).
16. Take-`d` runs: next `d` pairs after anchor, first 20† (074 C).
17. Take-`d` runs: first `d` chars of anchor's row, first 20† (074 C).
18. Bucket reading, first-appearance order, all pairs, take letter,
    first 20† (074 D / 126).
19. Bucket reading, first-appearance order, coloured pairs, take
    letter, first 20† (074 D / 126). (Ascending-order bucket is a
    control, not a real middle: grey plays no role in it.)
20. Bucket/order over special pairs, stable sort by digit and
    descending forms, first 20† (126; admitted only if the pool
    yields ≥20 before truncation).
21. Skip-count across pools, letter-take variants (124; admitted
    family capped at 12 sources, coordinator lists the exact
    pool × skip-variant names before CI, offsets reconciled with
    074 B so no 074-identical source is double-admitted).
22. Next-matching cont-fwd, take digit of match, 20 picks (123;
    all-digit middle — frame and decimal lanes only, weakest
    Tier-2 admission).
23. No-wrap / wrap-once scan extracts (125; admitted only for
    variants whose census reaches 20 picks before termination —
    a short extract is a length result, not a middle).
24. Token-position-start and mirror-start next-matching extracts,
    take letter, 20 picks (129; family deduped against item 14).

Excluded as middles: pair-take next-matching truncated to 20
(10 picks, no length story — its natural form is 40 and belongs to
seat 134's placement census, not the 20-char middle); any tiled
base; ascending bucket (control); transform/mirror copies of the
above (seat 135 lanes); chunk coordinate form if it requires a
modulo rescue (066-demoted; 128's stated rule decides).

## Candidates checked

0. No candidate was constructed, checked, or printed in this seat;
§4 names mechanisms only.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Scan coverage is now legible as a map rather than a pile of family
names. Round 1 (074) closed first-match scanning in three state
forms, per-anchor skip, take-`d` runs, and bucket reading — but
only under sha256/literal lanes, all-pairs pool, as-listed digit
order, and wrap boundaries. Round 2 batches 11–12 closed the
cursor-advance cube across five pools with transforms, mirror, and
E1–E3, which is broad but never touches the match predicate.
Batch 13 as rostered fills take units, skip-across-pools, boundary,
bucket order, local windows, chunk forms, and start points. What
remains genuinely untested after that is headed by the
**match-count scan** (take the `d`-th match) — the one simple
by-eye rule neither 074 nor the batch-13 roster states — followed
by seek-order and pool-restricted variants of next-matching. For
batch 14, the admissible 20-char middles are frozen above by
mechanism name in tier order, with exact-20 admission, dedupe
against seat 092's spent frames, paired controls, and caps that
truncate by tier rather than expand. Nothing here is evidence of a
solve; it is a coverage claim with its seams showing, so later
seats spend checks on new cells instead of renamed ones.

## Next

1. Coordinator: when integrating batch 13, reconcile seats 121–129's
   actual enumerations against §2.3 and record any axis value they
   covered beyond roster scope (especially 122's backward/restart
   variants and 124's offset naming vs 074 B).
2. Schedule ranked-remaining items 1–3 (§3) as the first scan seats
   after batch 14, or fold item 1 into batch 14 only if a seat is
   freed — do not displace the frozen middle list mid-batch.
3. Batch-14 seats 131–140: admit middles only per §4; report
   admitted / dropped-under-exact-20 / duplicate-vs-092 counts per
   mechanism name, controls separate, hits 0 unless the oracle
   says otherwise in CI.
