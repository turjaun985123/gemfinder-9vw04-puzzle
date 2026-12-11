# Agent 135 — Passphrase forms of the mask frame: separators, spaces, case, reversed, mirrored

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **≤7,920 lane offers** (5 sources × 8 middles × 66 forms
× 3 lanes, minus 3 per excluded-spent form), hard cap **20,000**.
Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

If the 36-char mask example (`******9vw04********************9vw04`)
is a passphrase/preimage shape rather than a literal WIF fragment,
the author would have typed or written it in some human spelling:
segments separated, grouped, spaced, in some case, or read in the
mirror (2025-01-04: "sometimes you just need to look in the
mirror"). Every earlier frame check hashed the *canonical* spelling
— `head6 + 9vw04 + middle20 + 9vw04` exactly, or its lowercase.
This seat hashes only changed spellings of that frame. It does not
vary the head slot (seat 132), the placement/length (seat 134), or
the hash of the plain frame (seat 131); agent-130 §4 assigns
separators/case/reversal of the frame to this seat explicitly.

## Middles (agent-130 §4 admission)

Exact-20 only, identity middle, no tiling. Eight mechanisms per
digit source, in generation order: (1) next-matching cont-fwd take
letter, (2) restart-per-anchor, (3) cont-back, (4) cont-fwd take
next letter after match, (5) per-anchor `+(d+1)`, (6) per-anchor
`+(d-1)`, (7) char-level skip-`d` after the anchor digit — all
074 definitions verbatim, agent-130 Tier 1 items 1–7 — and
(8) cursor-advance over grid-letters, base 0, take-order
(Tier 1 item 13; ROSTER2 batches 11–12 cursor definition).
Frame head is canonical: first 6 chars of the middle.
Sources, identical pipeline, counts separate and never merged:
`real` (grey O), `control_M`, `control_G`, `control_N`, and
`control_shuffled` (`random.Random(20261211).shuffle` of the grey
digits on the grey anchors). This is a bounded Tier-1 subset, not
the whole §4 list: local-window/chunk/bucket/Tier-2 middles are
left to seats 131/139's fuller enumeration, and a null here must
not be read as covering them.

## Forms (66 per middle, categories A–H in generation order)

- **A** separator between the 4 segments (11): space, `- _ . / : | # *`,
  tab, newline.
- **B** spelled out char-by-char (3): space/`-`/`_` between every char.
- **C** grouped chunks of the flat 36 chars (10): sizes 4/5/6/9/12 ×
  space/`-` joiner.
- **D** whitespace affixes (6): leading/trailing/both space, leading
  or trailing newline, leading tab.
- **E** internal space placements (4): double spaces between
  segments; space after head only; spaces around the middle only;
  spaces after head and first token only.
- **F** case + repair of the whole frame (9): upper, swapcase,
  per-segment capitalize, lower head/middle with upper token,
  alternating case (upper-first and lower-first), `0->o`, `O->o`,
  and both repairs. Note `0->o` here rewrites the tokens too
  (`9vwo4`), unlike the canonical T3 lane, which repairs only the
  extract and keeps the frame token intact.
- **G** reversed/mirrored (10): whole frame reversed; segment order
  reversed; each segment reversed in place; mirror doubling both
  ways (`frame+reverse`, `reverse+frame`); middle-only, head-only,
  both-tokens, first-token-only, second-token-only reversal.
  Segment-order-reversed *with* each segment reversed is identical
  to whole-frame reversal and is not generated twice. No glyph
  mirror substitution is invented — "mirrored" means these order
  operations only.
- **H** combined (13): separator (space/`-`/`_`) × case
  (upper/swapcase/lower) on the joined form, plus reversed
  space-joined, reversed hyphen-joined, upper/lower of the
  reversed frame.

**Excluded as spent, counted in-script:** any generated form equal
to the plain frame or its lowercase. The plain frame under sha256
is the canonical E2 lane already run for these scan families
(seats 121–123; 075/092 frame work on their own picks), and the
lowercase frame is exactly the T2-then-E2 string. The guard stops
degenerate forms (e.g. `O->o` on a frame containing no `O`, a
palindromic middle reversed) from silently re-checking either.
The plain frame's other hashes are seat 131's, not re-run here.

## Lanes and accounting

Per offered form, in order: `sha256`, `sha256d` (harness lanes),
`blake2s`-256 digest as big-endian scalar (092's variant). The
roster names the sha256 lane; the two variants ride on the same
changed spellings only, inside the same cap. Expected: per family
8 middles (unique count printed), ≤528 forms offered, ≤1,584 lane
offers; total ≤7,920 offers, cap 20,000, `truncated` must print 0.
Duplicate middles across mechanisms and coinciding forms are
offered and counted as harness `duplicates`, not suppressed.
Deterministic order: source real/M/G/N/shuffled → mechanism 1–8 →
form categories A–H → lanes as above; a hit is reproducible
privately from the printed counters. Counts/hits only in output;
no candidate, scalar or key is printed or recorded anywhere.
Script: `tools/ci/check_135_mask.py`, pure stdlib,
`harness.Harness(cap=20000)`. Written, not run locally; syntax,
assertions and counts are unverified until CI.

## Evidence

- ROSTER2 batch 14 seat 135 fixes this slice; agent-130 §4 freezes
  middle admission (exact-20, identity middle, paired controls)
  and assigns transforms/separators/reversal to this seat.
- Overlap boundaries read from source: `check_074_greymap.py`
  (mechanism definitions), `check_121_scan.py` (canonical T/M/E,
  E2 frame, T2-lowercase equivalence), `check_092_gen1.py`
  (frame36 on mutation picks, blake2s lane, space-affixed *head*
  sources — not whole-frame spellings), `check_075_greymap2.py`
  (frame on batch-06 picks). None of those scripts joins frame
  segments with separators, groups, affixes whitespace to the
  whole frame, or reverses/mirrors the whole frame.
- Mirror hint (2025-01-04) and the "not taking things at face
  value" / incorrect-spelling hints are the author-side prior for
  spelling variants; they are weak evidence and are not upgraded
  here.

## Candidates checked

0 locally. Expected pending CI: ≤1,584 lane offers real, same
through each of M/G/N/shuffled controls; ≤7,920 total, cap 20,000.

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the exact spelling lane. Hits 0 everywhere kills
exactly this neighbourhood — the 66 separator/space/case/
reverse/mirror spellings above, of the canonical frame over the
8 Tier-1 middles, under sha256/sha256d/blake2s — and nothing
broader: not other middles (Tier-2, local-window, chunk), not
head-slot or placement variants (132/134), not plain-frame hash
variants (131), not separator choices outside A–H (e.g. `,`, `;`,
brackets, quotes), and not word-level passphrases (071/093).

## Next step

Coordinator wires `check_135_mask.py` into CI with the other
batch-14 seats (one push per batch), reports per-family
middles/unique/forms/excluded-spent/lane offers and hits verbatim,
plus the CI verdict and cumulative tally. If this seat is null and
131 is also null, passphrase-spelling of the frame should be
recorded dead for Tier-1 middles rather than re-shopped with new
separator lists.
