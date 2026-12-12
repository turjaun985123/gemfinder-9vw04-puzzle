# Agent 227 — Chunk-as-coordinate on alternate grids + chunk-as-count to 96

Status: NOT SOLVED. Candidates checked: 0 in this seat (CI spec
below, not run locally). Hits: 0.

## Hypothesis

Agent 195 §1A cell 7, the last coordinate/count cell ranked
plausible-author: the grey `O` digits `10219675314392290314`
chunked as `10 21 96 75 31 43 92 29 03 14` (max 96), where each
chunk `v = 10a + b` is (T) a coordinate on the transposed 25×21
pair grid, (C) a coordinate on the 21×50 character grid in a form
seat 128 did not state, or (K) a count — skip-count / match-count
with counts to 96 instead of single digits. Per 195/066: **if the
ranges don't close, the form is demoted, not rescued** — no
modulus rescue anywhere in this seat. The single declared
exception is not a rescue: match-count wrap lanes state
wrap-around scanning as their semantics up front, beside strict
no-wrap lanes that gate-fail on their own census.

Not re-run (duplicates, named so the null is not double-counted):

- Digit-split `(a, b)` / `(b, a)` on the transposed grid: maps
  back to seat 128's `paircol_ba_0` / `paircol_ab_0` exactly.
- 1-based digit-split: 128 strict-all gate-fails for grey
  (chunk `10` has `b = 0`, chunk `03` has `a = 0`).
- 128's `divmod(v, 25)`, `divmod(v, 50)`, mod rescues, absolute
  index, and offset-from-own-anchor (group C).
- Cursor-advance by `v` / `v+1` from index 0 modulo pool at chunk
  granularity (batches 11–12 cursor cube, pair/letter/digit
  pools). This seat's skip-counts use the offsets the cube did
  not: take-the-`v`-th from before the first element, skip-`v`
  -take-next from the same start, reverse counting, and the
  1050-char pool the cube never had.
- Single-digit match-count (seat 157: take the `d`-th pair whose
  digit is `d`). Counting to the 96th match is the new part.

## Method (pre-registered; `tools/ci/check_227_grey.py`)

Grid `data/grid.txt`: 21×50 chars, 525 pairs, paircol 0..24.
Transposed pair grid 25×21: `trow` = original paircol,
`tcol` = original row. 22 semantics, generation order:

- **T. Transposed pair grid (4, pair targets):** `(trow, tcol) =
  divmod(flat, 21)` for `flat = v`, `v-1`, `524-v`, `525-v`.
  Grey ranges close strict, but the divmod forms are confined to
  `trow ≤ 4`, i.e. original paircol 0..4 — 054's confinement
  warning applies and lowers the prior; it is not a gate. The
  mirror forms reach `trow ≤ 24` and are not confined.
- **C. Char grid 21×50 (6):** column-major flat index `v`, `v-1`,
  `1049-v`, `1050-v` → `(row, charcol) = (flat mod 21, flat div
  21)`, char take (the `v` forms are confined to charcol ≤ 4,
  same demotion note); plus char cell `(a, b)` / `(b, a)` taking
  the whole containing pair — 128 took only the single char at
  that coordinate, so pair-expansion is a new take, not a new
  coordinate claim.
- **D. Demoted chunk-pair coordinates (3, 5 targets):** chunk
  pairs `(10,21), (96,75), …` as `(row, charcol)`, swapped, and
  `(trow, tcol)` transposed. Grey ranges do not close — `(96,75)`
  breaks 21×50, `(21,10)` already breaks it swapped, `(10,21)`
  breaks `tcol ≤ 20` — and there is no modulus rescue, so these
  are expected gate-failed for the real source. They stay in the
  script so the CI census records the demotion instead of this
  file asserting it; controls run identically and are checked
  iff their ranges close. Chunk-as-row alone (`v` up to 96
  against 21/25 rows) is demoted on the same arithmetic and not
  scripted, since it states no column.
- **K. Chunk-as-count (9):** skip-count pair take-`v`-th (cursor
  from −1, advance `v`, strict; grey cumulative sum 414, final
  cursor 413 < 525, closes with no wrap), skip-`v`-take-next
  (final 423), reverse take-`v`-th from past the end (final 111);
  the same take-`v`-th / skip-`v` forms over the 1050-char pool,
  char take; match-count take the `v`-th pair whose digit equals
  `b` (resp. `a`), in declared-wrap and strict-no-wrap lanes.
  Strict match-count is demoted a priori: `v = 96` needs one
  digit to hold ≥96 of 525 pairs against a mean of 52.5, and the
  first two chunks consume matches before it; the census decides,
  no rescue. A chunk of `00` (controls only, if any) gate-fails
  match-count whole — counting to the 0th match is undefined.

Take modes: pair targets → both/letter/digit extracts, char
targets → 1; lengths 5/10/20. At most 50 extracts per source
(T 12 + C 10 + D 5 + K 23). Axes canonical for comparability:
transforms T1 identity, T2 lowercase, T3 lowercase + `0->o`,
T4 `O->0` then swapcase; mirror M0/M1; encodings E1 `sha256`,
E2 `sha256(mask-frame)` (extract tiled to 6 + `9vw04` + tiled to
20 + `9vw04`), E3 `sha256d`. Literal-WIF lane gate-fails on
5/10/20-char extracts; counts reported, not oracle-checked.

### Gates, controls, cap

Strict-all gate: any chunk out of range, or a strict count
exhausting its pool, gate-fails the whole extract — counted in
the per-family census (semantics valid/gate-failed by group
T/C/D/K), never oracle-checked, never repaired by dropping the
chunk or taking a modulus. Controls identical pipeline, counts
separate, never merged: `control_M`, `control_G`, `control_N`
(that letter's digits chunked the same way) and
`control_shuffled` (`random.Random(20261211).shuffle` of the grey
digits; no anchor semantics here, so shuffling breaks chunk
values/order only). Hard cap 20,000 oracle checks, real+controls,
harness-enforced. Bound asserted in-script before any check:
5 sources × 50 extracts × 4 transforms × 2 mirrors × 3 encodings
= 6,000 offered lanes at most; gate failures and duplicates only
reduce it. Counts/hits only output; on a hit the harness prints
counters then bare `HIT`/`RELATION_HIT` and exits 2, candidate
reproduced privately from the documented generation order.

Secondary readout if hits stay 0: the gate census. The D group
and strict match-count are predicted gate-failed for grey; if
they instead pass for grey while failing all controls, that
validity separation is worth reporting, and the reverse further
demotes the chunk reading. Neither is asserted here — nothing
was run locally (workspace law, CI only), so every number above
is a pre-registered bound or arithmetic on the chunk list.

## Candidates checked

0. Script written, not run in this seat; coordinator wires CI.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Untested, exactly specified. If CI returns hits 0, chunk-as-
coordinate on the transposed/char alternate grids and chunk-as-
count to 96 — in these 22 semantics × take/transform/mirror/
E1–E3 — join 128's forms as dead, closing 195 §1A cell 7; the
demoted D/strict-match forms stay demoted regardless, since a
form that only works under a modulus nobody stated is residue
(§1B), not a cell. A hit in K skip-count or T mirror would be
the most author-plausible outcome (ranges close unconfined, no
rescue); a hit only in a confined divmod/column-major lane or a
declared-wrap match lane should be reproduced before it is
believed, as those lanes carry the confinement/wrap demotions.

## Next step

Coordinator: wire `tools/ci/check_227_grey.py` into CI with the
rest of batch 23, one push, report the CI verdict, per-family
counters and gate census, and the cumulative tally. Do not raise
the 20,000 cap, add a modulus rescue, or add semantics post hoc;
any follow-up chunk variant is a new pre-registered seat.
