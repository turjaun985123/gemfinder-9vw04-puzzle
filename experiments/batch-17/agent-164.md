# Agent 164 — 'I don't like rainbows' = use grey only

Status: NOT SOLVED. Hits: 0 at write time (160/200 seats, hits 0,
per coordinator context). Script written, not run locally (CI is
the judge): `tools/ci/check_164_rainbow.py`, cap 20,000,
truncated must be 0 by arithmetic (below). Counts/hits only; no
candidate is printed anywhere. A hit in CI is a bare `HIT` line
and work stops.

Roster line (agents/ROSTER2.md, batch 17): "Agent 164: 'I don't
like rainbows' = use grey only: non-rainbow extraction exhaustive
lanes".

## 1. The exact hint record (sources/)

Three early posts carry the phrase; wording and dates verbatim
(curly apostrophe as archived):

| Date | Source file | Exact wording |
|---|---|---|
| 2024-12-22 | `sources/gemfinderofx-2024-12-22.md` | "I don’t really like rainbows." |
| 2025-01-04 | `sources/gemfinderofx-2025-01-04-1875574373853360303.md` | "I don’t like rainbows. Everything else is in the post" |
| 2025-01-13 | `sources/gemfinderofx-2025-01-13-1878634169410203733.md` | "I don’t like rainbows is a hit" [sic — "hit" for "hint", in the same post that calls the Daniel Shanks image "very important here"] |

Later rainbow records that bear on the reading: rainbow GIF
confirmed as a hint (2026-11-16), rainbow-gradient table with a
`#` plate (2026-11-24), "the main thing is utility of the
repeated hints 🌈" (2026-11-24), "Rainbow table my friend 😊"
(2026-12-08, `sources/gemfinderofx-2026-12-08-2130427801325154716.md`),
and the H/R1–R3 chain diagram (2026-12-08). The grey-specific
record is separate and much later: "Those grey numbers aren't
shift instructions — they're a map. They tell you which
characters to take, and in what order." (2026-12-11, HINTS.md).

## 2. Reading strength, honestly: weak as stated

The grey-only reading says: rainbows = the coloured pairs, so
discard colour and extract from the achromatic grey O pairs only.
It is a coherent pun — grey is the one non-rainbow colour class
in the grid (white/pink majority, blue M/G, lavender N, grey O) —
but the record cuts against it three ways:

1. The author later endorses the rainbow-table mechanism
   explicitly and repeatedly (GIF, table image, chain diagram,
   "Rainbow table my friend"). A negation that points *at* the
   rainbow table by wordplay fits "not taking things at face
   value" (2026-11-21) far better than a literal instruction to
   avoid colour.
2. Nothing in the three early posts mentions grey, O, or any
   colour class. Grey salience arrives only with the 2026-12-11
   map hint, two years later; retrofitting it onto the 2024
   phrase is our construction, not the author's sentence.
3. "Everything else is in the post" (2025-01-04) pairs the phrase
   with completeness of the post, not with a filtering rule.

So this seat is a cheap exhaustive closure of a weak reading, not
a favoured mechanism. Its value is bounding: after it, "grey
pairs/positions/digits/neighbours/gaps only, under E1–E3" is a
closed cell, and any future grey claim must name what it adds
(transforms, wider windows, a real scan predicate — agent 130's
map) rather than re-proposing grey restriction in general.

## 3. Pre-registered lanes (486 extracts per source)

Grey letters are all O, so the letter carries no information;
every lane is driven by anchor digits, positions, gaps, or grid
characters neighbouring an anchor. No lane reads a non-anchor
pair except as an anchor's neighbour or as a pool element named
by an anchor-derived index. Anchors: the 20 O pairs, digits
`10219675314392290314` in reading order.

- **A direct (14):** digit string listed / reversed / sorted
  ascending / descending; pairs (letter+digit) listed, in
  reversed anchor order, digit+letter listed; letters only;
  anchor flat positions unpadded, padded to 3, char positions
  (2p) padded to 4; rows padded to 2; pair-columns padded to 2;
  wrap-inclusive gaps padded to 2.
- **B fixed neighbour offsets (312):** pair offset −26..+26
  excluding 0 (one full 26-letter cycle each side; ±25 is the
  row above/below, ±26 the same letter one cycle away), take
  letter / digit / pair at anchor+offset (wrap mod 525), anchors
  listed and reversed. 52×3×2. Single-character neighbours at
  any char offset are the letter/digit takes here, so separate
  char-offset lanes are subsumed, not omitted.
- **C digit-driven offsets (84):** flat offset sign·(d+base),
  sign ∈ {+1,−1}, base ∈ {−1,0,+1} (6 rules; d=0, base 0 is the
  anchor itself); 2D offset (dr,dc) ∈ {(d,0),(−d,0),(0,d),
  (0,−d),(d,d),(−d,−d),(d,−d),(−d,d)}, rows wrap mod 21,
  pair-columns mod 25 (8 rules). Take letter / digit / pair,
  anchors listed and reversed. (6+8)×3×2.
- **D anchor-derived indices into pools (60):** index sequences
  gaps (20, wrap-inclusive), gaps−1, anchor positions, anchor
  digits, two-digit digit chunks (10 values); selection absolute
  index mod pool length, or cursor-advance by value+base
  (base 0/1, the batches 11–12 rule); pools grid letters (525),
  grid pairs (525), grid digit stream (525), alphabet cycle
  (26). 5×3×4.
- **E digit-sorted anchors (16):** anchors stably sorted by
  digit ascending / descending (ties keep listed order), take
  pair, digit, or letter/digit/pair at offset +1 or −1. 2×8.
  Listed/reversed orders of these units are already A/B cells.

Shaping/encoding: mirror M0 as-is, M1 string-reversed (972
shaped per source); **E1** sha256(shaped), **E2** sha256 of the
36-char mask frame (shaped tiled to 6 + `9vw04` + shaped
tiled/truncated to 20 + `9vw04`), **E3** sha256(sha256(shaped)).
Literal-WIF gate on every shaped string of length 51/52; only
survivors become offers. No T1–T4 case transforms: this seat's
axis is the grey restriction, not shaping.

Controls, identical pipeline, counts separate, never merged:
M, G, and N anchors (their 20 positions and digits) through
lanes A–E unchanged, plus shuffled grey (O anchors, digits
permuted with seed 20261211, the ROSTER2 convention). Shuffled
position/gap lanes duplicate the real source by construction;
only its digit-driven lanes are a control.

## 4. Degeneracy and overlap, stated before the run

- Letters cycle with period 26 over 525 pairs, so every
  20-anchor source (O/M/G/N alike) sits at positions p0+26i with
  gaps of nineteen 26s and one wrap gap of 31. The script
  asserts this. Gap/position lanes therefore encode only the
  first anchor's offset; their duplication across controls is
  expected arithmetic, not signal, and a null there closes
  almost nothing beyond p0 itself.
- Some cells repeat earlier seats under E1 (digit-cursor pools
  from batches 11–12; +(d±1) neighbour takes from seat 074).
  The claim here is the exhaustive grey-restricted grid under
  E1/E2/E3 × mirror with paired controls, not that every cell
  is new. Within-run duplicates are harness-counted.
- "Exhaustive" is bounded and the bounds are the ones above:
  neighbour window ±26 pairs, digit offsets with base −1/0/+1,
  the four named pools, no transforms. Wider windows or T2–T4
  shaping are different cells, not silently included.

## 5. Accounting (cap, truncation)

486 extracts × 2 mirrors × 3 encodings = 2,916 encoding offers
per source; × 5 sources (real + M/G/N/shuffled) = 14,580.
Literal offers are bounded by the 4,860 shaped strings, so
total offers ≤ 19,440 < cap 20,000. Checked ≤ offers, hence
**truncated = 0 by arithmetic**, harness-enforced cap
notwithstanding. Duplicates and invalid scalars do not consume
the cap and are reported per family.

## Candidates checked

0 at write time. CI will report generated / invalid /
duplicates / truncated / checked / hits per family
(real, control_M, control_G, control_N, control_shuffled).

## Hits

0 at write time. Puzzle remains NOT SOLVED (160/200, hits 0).

## Verdict

The phrase is real, repeated, and called a hint by the author —
but as a literal "use grey only" instruction it is the weakest
of the rainbow readings, contradicted in spirit by the author's
own later rainbow-table endorsements and unsupported by any
mention of grey until 2026-12-11. This seat closes it anyway,
exhaustively within stated bounds: every extraction driven
solely by grey digits, positions, gaps, fixed/digit-driven
neighbour offsets, sorted-anchor orders, and anchor-indexed
pools, under E1/E2/E3 × mirror, against M/G/N and shuffled
controls, inside a 20,000 cap with truncation arithmetically
excluded. Whatever CI returns, the grey-restriction cell will
not need re-proposing; a future grey mechanism must add a named
ingredient beyond restriction itself.

## Next

1. Coordinator: wire `tools/ci/check_164_rainbow.py` into batch
   17 CI; report per-family counts and the CI verdict.
2. If hits stay 0, record grey-only as closed-weak in the batch
   17 synthesis (seat 170) alongside the rainbow-table verdict,
   rather than letting the pun resurface as a fresh idea.
