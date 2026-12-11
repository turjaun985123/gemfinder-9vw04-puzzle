# Agent 122 — Next-matching scan: continuous backward + restart-per-anchor beyond 074

Status: NOT SOLVED. Candidates checked locally: **0** (CI only, per law;
script written, not run). Expected in CI: **674 real encoding offers**
(+ literal-WIF gate at 51/52, expected 0 passes) and the same 674
through each of 4 controls = **3,370 offers**, cap 20,000.
Hits: **0 pending CI**. Verdict: **inconclusive pending CI**.

## Hypothesis

Author (2026-12-11): "Those grey numbers aren't shift instructions —
they're a map. They tell you which characters to take, and in what
order" (HINTS.md). Agent 066 ranked the next-matching-digit scan #1
among hand rules: read grey digits `10219675314392290314` in order;
scanning the grid, each time a pair's digit equals the next grey
digit, take its letter; keep scanning (digits cycle) to the wanted
length. Seat 074 ran the base form of the backward and
restart-per-anchor modes but only one lane (exact-uppercase
sha256). This seat (ROSTER2 batch 13) enumerates what 074 did not:
the mirror/anchor-order restart variants, reversed digit order on
the backward scan, and the canonical transform/mirror/encoding
lanes (ROSTER2 batches 11–12 definitions) plus new lengths, on
those modes — with the exact 074 scalars excluded, not re-offered.
A hit in `real` with no hit in controls identifies the exact
mode/length/transform/mirror/encoding; a clean miss kills exactly
this enumeration, not the scan family (continuous-forward is seat
121, take-semantics seat 123, skip-count seat 124, wrap semantics
seat 125, starting points seat 129).

## Overlap audit (what was already closed, and what is new here)

| Prior seat | Already covered | This seat's delta |
|---|---|---|
| 074 family A | Continuous-backward (from pair 524) and restart-per-anchor-forward (exclusive), plus continuous-forward; take letter **and** pair; lengths 20/36/40/51/52; exact-uppercase sha256 + literal-WIF gate; O/M/G/N sources | Same two modes only through new lanes (below), exact 074 scalars excluded in-script; pair take not repeated (also seat 123's partition) |
| 092 gen1 | Single-mutation **forward** scans (traversal, reversed grey, pointer, take-offset, start, eligibility) × lower/reverse/repair/token-affix × sha256/sha256d/blake2s, mask frame, extend-52 | Its transforms/frame never touched backward or restart-per-anchor picks; no overlap. Its reversed-grey was forward-only; CB-RD here is backward + reversed |
| 101–120 cross-product | Cursor-advance selection over 5 pools × base/granularity, T1–T4 × M0/M1 × E1–E3 | Different selection mechanism (advance-by-value, not next-matching); only the T/M/E lane definitions are reused, per ROSTER2 canonical semantics |
| 066 spec A | Pre-registered A1 letter / A2 pair, A3 restart-per-anchor, A4 backward | A3/A4 base forms ran in 074; this seat is the beyond-074 remainder of A3/A4, not a re-run |

Structural exclusions found by audit, not offered:

- **Inclusive restart-per-anchor is degenerate.** Anchor *k* carries
  digit `digits[k]` by construction, so an inclusive seek for
  `digits[k]` from anchor *k* always self-picks the anchor (extract
  = the source letter repeated). Excluded with proof, both
  directions.
- **T3 = T2 on a letter-only extract** (T3 adds `0->o`; there is no
  `0`). Dropped rather than offered as harness duplicates.
- **E2 mask-frame at lengths ≠ 20** would reuse the same first 6/20
  chars (extracts are nested prefixes / period-20 tiles), i.e.
  exact duplicates. E2 runs at length 20 only, where the extract is
  exactly the mask's 20-char middle run (6+5+20+5=36).
- Restart extracts are **period-20** (pick *k* depends only on
  *k* mod 20) and continuous-backward extracts are **nested
  prefixes** across lengths: the 9 lengths are distinct strings but
  not independent evidence; multiplicity accounting must treat each
  mode as one mechanism (agent 060 §5).

## Method

`tools/ci/check_122_scan.py`, pure stdlib,
`harness.Harness(cap=20000)`, exit via `harness.run(...)`. Not run
locally; CI is the judge. Counts/hits only in output; no candidate,
scalar or key is printed or recorded anywhere.

- **Modes (6):** `CB` continuous backward from pair 524, digits
  forward (074 mode, new lanes only); `CB-RD` continuous backward,
  digits reversed (new); `RF` restart-per-anchor forward exclusive
  (074 mode, new lanes only); `RB` restart-per-anchor **backward**
  exclusive (new, mirror of RF); `RF-RA` / `RB-RA` restart forward /
  backward exclusive with **anchors in reverse order**, digits
  forward (new). Digits and anchors cycle with period 20; seeks wrap
  the 525 pairs; take = letter only.
- **Lengths:** 10, 20, 26, 32, 36, 40, 51, 52, 64 (10 = pair-chunk
  count, 26 = letter-cycle length, 32/64 = byte/hex-key lengths;
  20/36/40/51/52 retained so new lanes apply at the canonical
  lengths too).
- **Transform:** T1 identity; T2 lowercase; T4 `O->0` first, then
  swapcase (canonical; T3 dropped, see audit). **Mirror:** M0
  as-is; M1 reversed. (Per-character transforms commute with
  reversal.)
- **Encoding:** E1 `sha256(extract)` and E3
  `sha256(sha256(extract))` at every length; E2
  `sha256(mask-frame)` at length 20 only, frame = extract tiled to
  6 + `9vw04` + extract tiled/truncated to 20 + `9vw04`. Plus
  literal-WIF gate at 51/52 for every transform/mirror (gate
  failures counted and printed per family, not oracle-checked; a
  gate pass is itself a signal, cf. 074).
- **074 exclusion:** modes CB/RF × lengths 20/36/40/51/52 × T1 × M0
  × E1 (10 scalars/family) and the same combo's literal gate
  (4/family) are skipped and counted (`excluded_074=14` asserted
  per family), so nothing 074 checked is re-offered under a new
  label. Harness dedupe still guards accidental collisions
  (e.g. a palindromic extract making M0 = M1); any `duplicates`
  in CI are accounting, not signal.
- **Controls, identical pipeline, reported separately, never merged
  into candidate totals:** `control_M`, `control_G`, `control_N`
  (that letter's 20 digits + anchors from `data/grid.txt`, reading
  order) and `control_shuffled`
  (`random.Random(20261211).shuffle` of the grey digit list,
  asserted a permutation; anchors = grey O anchors, so restart
  modes shuffle digits against fixed anchors). Grey digits asserted
  in-script against the O pairs; grid shape 21×50 / 525 pairs
  asserted.
- **Deterministic generation order:** family `real`, `control_M`,
  `control_G`, `control_N`, `control_shuffled`; within a family
  mode CB, CB-RD, RF, RB, RF-RA, RB-RA × length ascending ×
  transform T1/T2/T4 × mirror M0/M1 × encoding E1/E2/E3 (E2 at
  length 20 only), literal-WIF gate before encodings at 51/52 —
  a hit is reproducible privately from the printed counters alone.
  Hard cap 20,000 oracle checks (real+controls).

## Evidence

- Grey-map hint, scan ranking and A3/A4 spec: HINTS.md
  (2026-12-11), agent 066 #1/A. 074's exact enumeration (modes,
  takes, lengths, single lane, expected 490 checks) is the audit
  baseline above; 092's forward-only mutation neighbourhood and
  the 101–120 cursor-advance cross-product bound the rest.
- Expected CI accounting per family, exact generation arithmetic:
  6 modes × 9 lengths × 6 transform/mirror × 2 encodings (E1/E3)
  = 648, + E2 6 × 6 at length 20 = 36, − 10 excluded 074 scalars
  = **674 encoding offers** (asserted in-script); literal-WIF gate
  attempts 6 × 2 × 6 − 4 excluded = **68**, offers only on a
  valid-shape pass (expected 0 — most extracts fail charset/prefix,
  a pass is a ~2^-40-class event per string, cf. 074). Five
  families: **3,370 offers**, far under cap, so `truncated` must
  be 0 and `checked` = offers − duplicates (+ any literal passes).
  The signal is only `hits` in `real` vs controls, plus any
  literal gate pass.
- No local evidence is claimed: the script was written, not run.
  Syntax, assertions and counts are unverified until CI.

## Candidates checked

0 locally. Expected pending CI: 674 real encoding offers (+68
literal-WIF gate attempts), same through each of 4 controls
(3,370 offers total, cap 20,000).

## Hits

0 pending CI.

## Verdict

Inconclusive pending CI. A `real`-only hit solves the puzzle and
identifies the backward/restart mechanism exactly; hits 0
everywhere kills exactly this enumeration (6 backward/restart
modes × 9 lengths × T1/T2/T4 × M0/M1 × E1/E3 + E2@20 + literal
gate, minus the 074-exact scalars) and nothing broader — in
particular not continuous-forward (121), other takes (123), or
non-hash completions of these extracts.

## Next step

Coordinator wires `check_122_scan.py` into CI with the other
batch-13 seats (one push per batch), reports the printed counts
verbatim, and only then judges `real` against the control rows —
equal performance is generic, not a lead (agent 060 §7).
