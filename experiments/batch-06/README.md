# Batch 06 — Grey map I

**Actual agents ran: 10/10 (cumulative 60/100). Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Coordinator synthesis

All nine direct grey-map mechanisms tested; none produces WIF-shaped
output or token fragments above isolated 2-char noise:

- Row-index (051): dead — edge strip only, zero token bigrams.
- Offset-from-O (052): weak — d=0 self-selects O0, letters forced.
- Permutation sort (053): not a true permutation (8 absent, ties);
  two-digit chunks are distinct -> clean 10-permutation, only
  tie-free parsing. Outputs gibberish.
- Coordinates (054): invalid/confined/mod-rescued; nothing token-like.
- Variable skip walk (055): unsupported, conflicts fixed-interval
  hint; grey sum is 72 (not 57). Base58-clean rate = chance.
- Mirror doubling (056): length coincidence; mirror fixes order
  (forward vs reverse 41309229341357691201), not count. Mask middle
  run = exactly 20 = one face.
- Cycle selection (057): mostly dead; cycle[d-1] Base58-clean with
  WV once — intermediate layer at best.
- Colour sequences (058): underdetermined; index leaves dead half.
- Chaining (059): collapses (attractors, zero absorbing).
- Scoring (060): stage declaration + hard gates + multiplicity
  correction; core parameter space 155,520 tuples; grey must beat
  N/M/G + shuffled controls. CI design pre-registered (<=20k checks).

Open: map target may be non-grid (post/address/cycle), per-digit
count/take semantics, or order-only over a set defined elsewhere.
Batch 07 explores those + controls.
