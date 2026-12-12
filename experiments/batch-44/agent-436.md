# Agent 436 — Batch-29 1,000 gap correction (Batch 44)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

Counts only; arithmetic on published counts only; no enumeration,
no local run, no oracle query. This file is the seat's only write;
no commit. Coordinator applies the correction below.

## Finding

`experiments/batch-29/README.md` line 4 headline does not reconcile
with its own seat breakdown:

- Oracle seats: 281:13,521 + 284:11,263 + 286:13,721 + 288:425
  = **38,930**, not ~39,930. Gap = **exactly 1,000**.
- The 808 are seat 281's H point checks, a separate lane, **not**
  inside 38,930 and not inside 281:13,521: `check_281_alg.py`
  counts scalar families through the harness and prints
  `h_point_checked=808` separately (planned 14,464 scalar + 808 H
  = 15,272; 13,521 ≤ 14,464 after dedupe). Prior ledgers already
  book it this way (292 §3.1, 373, 392: 38,930 oracle + 808 point).
  38,930 + 808 = 39,738 ≠ 39,930, so the 808 cannot explain the gap.
- Synthetic seats: 282:12,560 + 283:4,014 + 287:10,072 + 289:4,518
  = **31,164** (was un-summed in the README; stated now so the
  line is fully checkable).
- The "~" does not cover an exact round 1,000 over an exact seat
  breakdown; the corrected total carries no "~".

## Exact correction text for coordinator

In `experiments/batch-29/README.md`, replace line 4 verbatim:

> CI: 48931372409 RED (281 count), 48931417576 RED (289 assert), 48931520740 GREEN. Oracle checked ~39930+808 point (281:13521 284:11263 286:13721 288:425) + synthetic 282:12560 283:4014 287:10072 289:4518, truncated 0 hits 0. ALG-CONDITIONAL-ONLY, no interval. Steps removed.

with:

> CI: 48931372409 RED (281 count), 48931417576 RED (289 assert), 48931520740 GREEN. Oracle checked 38930 (281:13521 284:11263 286:13721 288:425) + 808 point checks (281 H, separate lane, not in 38930) + synthetic 31164 (282:12560 283:4014 287:10072 289:4518), truncated 0 hits 0. ALG-CONDITIONAL-ONLY, no interval. Steps removed. Correction (seat 436): prior headline ~39930 overstated the seat sum by exactly 1000; 38930 is the sum of the breakdown above.

## Downstream effect

None on totals: the cumulative ledger already uses 38,930
(seat 292; batch-30 README "batch29 sum corrected 38930";
cumulative 660,133 unchanged). Files quoting ~39,930 historically
(291, 293, 297, 299) are superseded by this correction, not
rewritten. Hits remain 0 everywhere; no verdict changes.

Candidates checked: **0**. Hits: **0**. NOT SOLVED.
