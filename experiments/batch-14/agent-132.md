# Agent 132 — Mask frame head-slot variants: head6 rules × token form × middle sources

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law).
Expected in CI: **8,750 sha256 offers** (1,750 real + 1,750 each
M/G/N/shuffled control, before harness dedupe; fewer only if a
take-`d` middle drops short), hard cap **20,000** (real + controls).
Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.
Script: `tools/ci/check_132_mask.py` (harness-based, counts/hits only).
No candidate string is printed here or by the script.

## Hypothesis

The author's mask example `******9vw04********************9vw04`
(2025-01-02) fixes the token slots and a 20-char middle, but says
nothing about the 6-char head. Batches 11–13's canonical E2 frame
filled the head with the extract's first 6 chars by convention, not
by evidence. This seat varies exactly that slot — 18 deterministic
head rules in the roster's three families — crossed with both token
spellings (`9vw04` as posted, `9vwo4` the Base58 repair, since a
real WIF cannot contain `0` and the author said the spelling is
incorrect on purpose) and with the middle sources agent 130
pre-registered for batch 14. Frame is always
`head6 + token + middle20 + token` (36 chars), sha256 lane only:
hash variants are seat 131, placements seat 134, passphrase forms
seat 135, decoding lanes seat 136. Both token slots always carry
the same form; mixed slots have no hint support and are not
generated.

## Head rules (18 = 6 + 6 + 6, all exactly 6 chars)

- **Token-derived** (function of the token form in the slots):
  `token+token[0]`, `token[0]+token`, `token+token[-1]`,
  `token[-1]+token`, `reversed(token)+reversed(token)[0]`,
  `reversed(token)[0]+reversed(token)`. The head is then a
  one-char extension/rotation of the known token — the cheapest
  way an author could have filled the slot from material already
  in the mask. Case variants are excluded (seat 135's axis).
- **Cycle** (function of the middle): rotations at offsets
  0/5/10/15 (`middle[15:20]+middle[:1]` closes the wrap), last 6,
  reversed first 6. Offset 0 is the canonical E2 head (see overlap
  audit); the quarter offsets are the tiling readings an author
  repeating the middle into the head could plausibly land on.
- **Grey-derived** (function of the source digit sequence, so
  controls carry their own): first 6 digits, last 6, reversed
  first 6, 6 smallest ascending, 6 largest descending, and
  letter-cycle[`d`] for the first 6 digits (cycle
  `TUVWYZROBMJKHLXQNPACDEFGIS`). This tests the head being filled
  from the grey map's input rather than its output.

## Middle sources (50 nominal per family, agent-130 tiers)

Identity form only (T1), exact-20 or declared first-20, no tiling;
a source whose natural length is short is dropped and counted,
never repaired. In generation order:

- Tier 1 items 1–12, canonical forms: next-matching cont-fwd /
  restart-per-anchor / cont-back / cont-fwd-next-letter,
  per-anchor offsets `+(d+1)` and `+(d-1)`, char-level skip-`d`,
  local-window index within row / 26-cycle block / own colour
  class (the colour middle is degenerate-constant for O and N —
  admitted by agent 130, judged accordingly), two-digit chunk as
  offset-from-first-anchor (mod 525) and as absolute pair index,
  both take-pair (10 × 2 = 20 exactly; chunk ≤ 99, no rescue).
- Tier 1 item 13: cursor-advance, digit granularity, pools
  grid-letters / post-text-alnum / alphabet-cycle × base 0/1 ×
  take/sorted order = 12 sources (batches 11–12 semantics).
- Tier 1 item 14: cont-fwd from each of the 20 anchors as start
  (anchor included, digit sequence fixed from digit 0).
- Tier 2: take-`d` runs (next `d` chars / next `d` pairs / first
  `d` chars of anchor's row, each declared first-20), bucket
  reading first-appearance over all pairs and over the 80 special
  pairs (first-20), cont-fwd take-digit (all-digit middle,
  weakest admission).

Not admitted here: agent-130 items 20 (bucket sort/descending),
21 (skip-across-pools), 23 (no-wrap/wrap-once), 24 (token/mirror
starts), and the excluded pair-take-truncated, tiled, and
ascending-bucket forms. This seat's axis is the head slot; the
admitted list already spans every Tier-1 mechanism family, and
the omitted items remain available to seats 131/133–140 under the
same pre-registration. If a batch-13 seat reports a signal
(agent 130's override), that mechanism is already in the list
above except for items 20/21/23/24 forms — coordinator to note.

## Overlap audit

`(cycle_offset0, token 9vw04)` is exactly the canonical E2 frame
of batches 11–13 (head = first 6 of extract, middle = extract,
`9vw04` twice), already checked for the scan/cursor middles. That
one cell per middle is **excluded and counted**
(`excluded_overlap` = admitted middles per family), not
re-offered. `cycle_offset0` with `9vwo4`, and every other head
with either token, are new cells. Residual overlap: if some other
head string happens to equal a middle's first 6 chars under token
`9vw04`, that frame duplicates a prior E2 frame; the harness
dedupes within this run, and such a cell must not be counted as
new evidence. Dedupe against seat 092's frames (agent 130) is the
coordinator's hash-level check on the printed counts; this script
does not regenerate 092's constructions. Middles are censused
(unique count printed per family) but offers are not suppressed,
so harness `duplicates` measure the collapse (anchor-start and
window middles are expected to collapse heavily).

## Controls and accounting

Identical pipeline, counts separate, never merged: `control_M`,
`control_G`, `control_N` (that letter's anchors, digits, and
colour class), `control_shuffled` (O anchors, grey digits
shuffled with `random.Random(20261211)`, asserted a permutation).
Grey-derived heads use each family's own digits, so the control
separation covers the head rule too, not only the middle.

Per family: ≤ 50 middles × (18 heads × 2 tokens − 1 excluded)
= 1,750 offers; five families = 8,750 ≤ cap 20,000, asserted
before any oracle work, so `truncated` must be 0 in CI. The
script prints per family: middles nominal/admitted/unique/
dropped, offers, excluded_overlap; the harness prints
generated/invalid/duplicates/truncated/checked/hits per family
and in total. Generation order (hit reproduction): family real,
control_M, control_G, control_N, control_shuffled; within a
family middle in the order above, then token `9vw04`, `9vwo4`,
then head rule in the order above, skipping the excluded cell.
Exit 0 = exhausted, hits 0; exit 2 = bare `HIT`, no key material.

## Candidates checked

0 locally; 8,750 offers expected in CI (real 1,750, controls
7,000), subject to take-`d` drops and harness dedupe.

## Hits

0 pending CI. Puzzle remains NOT SOLVED at this writing.

## Verdict

Inconclusive pending CI. What this seat will settle, if CI is
green with hits 0: the mask head is not any of these 18
token/cycle/grey fillings, under either token spelling, over 50
pre-registered middles — i.e. the E2 convention's head choice is
not the single wrong slot, at least for these middles. It will
not settle head rules outside the three roster families (e.g.
head from post text, address fragment, or a second extraction),
mixed token slots, or the omitted middle items listed above.

## Next

1. Coordinator: wire `check_132_mask.py` into CI with the rest of
   batch 14, one push; report the verdict and the per-family
   census (especially `middles_unique` and harness `duplicates`)
   against the 8,750-offer bound.
2. Seat 139: use this seat's control families as the frame
   pipeline's separation baseline for head-rule cells.
3. Seat 140: fold the head-rule bound (18 rules × 2 tokens ×
   admitted middles, minus the excluded E2 cell) into the
   mask-middle live/dead enumeration.
