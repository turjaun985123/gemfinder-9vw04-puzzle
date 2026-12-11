# Agent 155 — Palindromic structures; mirror-pair layout 11+5+20+5+11

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: palindrome census (no oracle offers) plus **896 real
hash offers** and the same through each of 4 controls (4,480 total,
cap 20,000, truncated 0 by construction), plus 448 literal-WIF gate
attempts per family (2,240 total). Hits: **0 pending CI**.
Programme context at write time: 150/200 seats, hits 0.
Verdict: **inconclusive pending CI**.

Sources: `README.md` / `PUZZLE.md` / `HINTS.md` (mask, token, mirror
hint 2025-01-04, mirror image 2026-12-11), `agents/ROSTER2.md`
(batch 16, seat 155), `data/grid.txt`, `tools/ci/harness.py`,
agent 130 (Tier 1 middle admission), agent 134 (placements, M1–M7
construction, gate census form), agent 137 (token loci /
designability), agent 140 (mask-middle bounds). No local run; the
script was written, not executed. Syntax, census counts and frame
counts are unverified until CI.

## Hypothesis

Two mirror readings of the mask are usually conflated, and they make
different predictions:

- **Translation (the mask as written):** `******9vw04<20>9vw04`
  (6+5+20+5 = 36) repeats the token in the same orientation. This is
  *not* a palindromic layout. The 36-char mirror axis falls between
  positions 17/18; token slot 1 (positions 6–10) mirrors onto
  positions 29–25, inside the middle's tail, and token slot 2
  (31–35) mirrors onto positions 4–0, inside the head. Neither slot
  mirrors onto the other.
- **Mirror (the 52-char layout):** 11+5+20+5+11 = 52 puts the axis
  between positions 25/26, the exact centre of the 20-char middle
  (16–35). Token slot 1 (11–15) now mirrors onto token slot 2
  (40–36) *reversed*, and the two outer 11s mirror onto each other
  reversed. So a true mirror frame predicts: second token =
  reverse of first, tail = reverse of head, and — for a full
  palindrome — a palindromic middle. The mask's both-forward tokens
  contradict the strict mirror reading; the layout's symmetry
  contradicts pure translation. This seat tests both token modes
  instead of choosing by rhetoric.

The token itself is not palindromic in either form (literal `9vw04`
and repaired `9vwo4` both have 0/2 mirrored-pair matches; centre
char `w`), and the grey digit sequence `10219675314392290314` is not
palindromic either (first/last `1`/`4`; 2/10 mirrored-pair matches
and 1/10 complement-pair matches by hand count, printed by the
script as counts for verification). So if mirror structure exists,
it lives in the frame layout and/or the grid, not in the token or
the digit sequence as strings. Agent 137's locus discipline applies
throughout: mirror structure in a hashed preimage frame is
zero-cost designable; mirror/token structure demanded of the final
WIF text is a vanity-search claim (and literal `9vw04` there is
impossible, `0` ∉ Base58). The gate census below measures the
literal-WIF reading; it does not gate or rank the hash lanes.

## Method

`tools/ci/check_155_mirror.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Output is
counts/hits only; no candidate, scalar or key is printed or recorded
anywhere. On a hit the harness prints counters and a bare `HIT` and
stops; the candidate is reproduced privately from the deterministic
generation order in the script docstring, never from CI output.

### Part 1 — palindrome / reverse-complement census (no offers)

Complement is Atbash for letters (`A↔Z`, `a↔z`) and `9−d` for
digits. It preserves letter/digit type and has no fixed point on
alphanumerics (asserted in-script), so a substring cannot be both
palindromic and reverse-complement, and `s = complement(s)` without
reversal is impossible on grid text.

Lines: rows (21 × 50), columns (50 × 21), down-right diagonals and
down-left diagonals (70 lines each, length-1 diagonals included in
the line count, contributing no substrings). Per direction the
script counts, for substrings of length ≥ 3: palindromic total with
odd/even split and maximum length; reverse-complement total with
odd/even split and maximum length; whole-line palindrome /
reverse-complement counts (length ≥ 2); and whole-line mirrored-pair
matches and complement-pair matches over all mirrored pairs.

Type constraint, stated before any count is seen: rows and both
diagonal directions alternate letter/digit, so an even-length
palindrome or reverse-complement there would need a letter to equal
(or complement to) a digit — impossible. Even-length hits can only
occur in columns (all-letter or all-digit). Any even-length
row/diagonal count above 0 in CI is therefore a script bug, not a
discovery, and invalidates the census until fixed.

Nulls, same census, seed 20261211: (a) global shuffle of all 1,050
characters; (b) type-preserving shuffle — letters shuffled among
letter cells, digits among digit cells — which keeps the
alternation and column types and is the primary null. Token, mask
and 52-layout pattern symmetry are also printed as mirrored-pair
match counts (for the star patterns, complement matches count stars
as self-complementary by convention and are not interpreted; mirror
matches are the pattern metric: forward/forward layout 22/26 by the
slot arithmetic above, forward/reverse 26/26 pattern-wise).

Pre-registered census reading: a single shuffle is one null draw,
not a p-value. Separation is claimed only if the real grid beats
the type-preserving shuffle on *both* palindromic and
reverse-complement totals *and* on maximum length in the same
direction; anything less is reported as no separation. Even a
separation is a ranking lead for seats 151–154/160, not evidence
about the key: the census touches no candidate.

### Part 2 — mirror-frame grind (11+5+20+5+11 = 52)

Frame: `[head 11][token 5][middle 20][token 5][tail 11]`.

- **Middle (7):** agent 130 Tier 1 items 1–7, exact-20, identity —
  M1 next-matching continuous forward take-letter; M2
  restart-per-anchor exclusive; M3 continuous backward; M4
  next-pair's letter; M5 per-anchor offset `+(d+1)`; M6 offset
  `+(d−1)`; M7 char-level skip-`d` after the anchor digit. Built
  exactly as seat 134 built them. Middle orientation is not flipped
  here (extract reversal is seats 151/152 territory); instead each
  family's middles are censused for palindromicity,
  reverse-complementarity and mirrored/complement pair matches
  (7 middles, 70 mirrored pairs), printed as counts, real vs
  controls — the full-palindrome reading needs a palindromic
  middle, and this says whether any admitted middle is one.
- **Head 11 (4 bases, source-derived so controls differ):**
  middle first 11, middle last 11, digit-sequence first 11,
  digit-sequence last 11. No grid-global head (it would be identical
  across families and destroy control separation) and no
  token-bearing head (a third token copy would violate the
  exact-twice reading, agent 137 §3.3).
- **Tail (4 mirror relations to the head):** identical, reverse
  (the strict mirror), complement (positionwise Atbash/`9−d`),
  reverse-complement. The task's three relations plus
  reverse-complement, since "complement" alone is ambiguous between
  the last two and they are different frames.
- **Token (2 forms × 2 modes):** literal `9vw04` / repaired
  `9vwo4`; forward/forward (mask as written) and forward/reverse
  (second slot reversed — the strict-mirror prediction). Mixed
  literal/repaired slots are not enumerated, as in seat 134.
- **Lanes (2):** `sha256` and `sha256d` on every frame.
- **Literal-WIF gate census:** every frame is 52 chars, so every
  frame is stage-counted — prefix (`K`/`L`), Base58 alphabet, then
  frame+checksum via the oracle — with prefix and alphabet failures
  also counted independently, printed per family × token form.
  Gate failures are never oracle-checked; a gate survivor is
  oracle-checked immediately. Known before any run, by construction:
  every literal-token frame alphabet-fails (the token contains
  `0`, in both modes), so half the gate attempts are dead as WIF
  text and live only in the hash lanes. Repaired frames can still
  alphabet-fail through the middle/head/tail (uppercase `I`/`O` and
  digit `0` are all Base58-excluded and all can occur there), and
  prefix survival needs a head starting `K`/`L`, which only the two
  middle-derived bases can supply. A checksum survivor on top is a
  ~2⁻³² event per surviving frame; any gate survivor count above 0
  is itself a signal, hit or not.
- **Controls, identical pipeline, counts separate, never merged:**
  `control_M`, `control_G`, `control_N` (that letter's anchors and
  digit sequence through M1–M7 and all frame axes) and
  `control_shuffled` (O anchors, grey digits shuffled, seed
  20261211, asserted a permutation).

**Accounting:** per family 7 middles × 4 bases × 4 relations ×
2 token forms × 2 token modes = 448 frames; × 2 hash lanes = 896
hash offers; 448 gate attempts. Five families: 2,240 frames, 4,480
hash offers, 2,240 gate attempts. Even if every gate attempt
survived to an oracle offer, total offers would be 6,720 < 20,000
cap, so `truncated` must be 0. `checked` will fall below 4,480 by
the duplicate count (relations coincide when a head is palindromic
or complement-symmetric; bases/middles can coincide across
mechanisms and families).

**Overlap with seat 134, declared:** seat 134 enumerated
`[filler A][token][middle 20][token][filler B]` at lengths
36/40/51/52, every placement. This layout is exactly its L=52,
A=11, B=11 geometry — the only placement whose token slots (11 and
36) match — but with a different tail rule: seat 134's tail is the
continuation of a tiled filler stream (middle-tile or digit-tile),
here the tail is a mirror transform of the head, and the head bases
include middle-last-11 and digit-last-11, which seat 134 never used
as a head. Structural coincidence is therefore possible only in
forward/forward mode where a mirror tail happens to equal the
tiled continuation; forward/reverse frames can coincide with a
seat-134 frame only as accidental string equality. Rather than
assert the overlap size, the script measures it: per family, the
distinct frames built here are intersected by digest (in memory
only) with seat 134's distinct L=52 frames at all 23 placements and
at A=11 specifically, and both intersection sizes print as counts.
The coordinator should net the measured intersection (× 2 hash
lanes, nominal offers) out of any cumulative tally; the remainder
is this seat's new coverage. Overlap with seats 151–154 (mirrored
readings, mirror doubling, dihedral pools) is by theme only: those
seats transform the pool/extract, this seat holds the middle
identity-fixed and transforms only the outer 11s and the second
token slot.

## Evidence

- The mirror hint is author-stated twice in different forms: "you
  just need to look in the mirror" (2025-01-04) and the 2026-12-11
  mirror image with the grid identical over both faces, which also
  carries the grey-map sentence this programme is built on
  (`HINTS.md`). Neither statement specifies *what* is mirrored;
  frame-layout mirroring is the one form not yet enumerated —
  batches 11–12 mirrored extracts inside a fixed frame, seat 134
  varied placement with a tiled tail, neither mirrored the outer
  frame material against itself.
- 11+5+20+5+11 is the unique symmetric placement of the
  token/middle/token block in a 52-char frame, and 52 is the
  compressed-WIF length, so this is also the only placement where
  the literal-WIF reading and the mirror reading make joint
  predictions (gate census + token mode). Against it: the mask as
  written is 36 chars with both tokens forward, which fits
  translation, not mirror; the strict-mirror token prediction
  (second slot reversed) contradicts the mask's depiction, and the
  full-palindrome form additionally needs a palindromic middle,
  which the middle census will confirm or kill for M1–M7 in CI.
  Both token modes are enumerated precisely so the null, if it
  comes, kills both readings of this layout rather than the one
  the author happened to draw.
- No local evidence is claimed: nothing was run, no census count is
  asserted from inspection beyond the slot arithmetic and the
  token/grey pair counts above, which the script reprints.

## Candidates checked

0 locally. Expected pending CI: census counts for real + 2 shuffle
nulls; 896 real hash offers (+448 gate attempts), and the same
through each of the 4 controls (4,480 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A real-only hit solves the puzzle and
identifies the middle mechanism, head base, mirror relation, token
form/mode and lane jointly. Hits 0 everywhere kills exactly this
set — M1–M7 middles in 11+5+20+5+11 frames with source-derived
heads, identical/reverse/complement/reverse-complement tails,
literal/repaired tokens in forward/forward and forward/reverse
modes, under sha256/sha256d, plus the literal-WIF reading of those
52-char frames — and the census settles, with counts against a
type-preserving null, whether the grid carries palindromic or
reverse-complement structure beyond its letter/digit alternation.
It does not kill mirrored pool readings (151–153), mirror doubling
of extracts (152), other middles or head rules, or a mirror applied
to material outside this frame anatomy.

## Next step

Coordinator wires `check_155_mirror.py` into CI with the other
batch-16 seats (one push per batch), reports the census table,
per-family counts, gate census and measured seat-134 overlap
verbatim, plus the CI verdict and cumulative tally net of that
overlap. Seat 160 (mirror synthesis) should consume: (i) whether
the census separated from the typed shuffle under the
pre-registered rule, (ii) whether any M1–M7 middle is palindromic
or reverse-complement in the real family vs controls, and (iii)
the gate census — if repaired-token gate survivors are 0 and
prefix/alphabet failures account for all 52-char frames, the
literal-WIF mirror frame is closed as a class and any remaining
mirror hope rests on the hashed-preimage reading alone.
