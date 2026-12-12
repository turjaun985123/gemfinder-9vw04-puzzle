# Agent 292 — Negative ledger v3: unique vs gross honesty (batches 21–29)

Seat 292/300, batch 30. Sources: `experiments/batch-21..29/README.md`
only, plus the carried baselines of agent-097 (v1, batches 01–09)
and agent-192 (v2, batches 11–19; batch 20 oracle-checked 0).
No enumeration, no local run, no oracle query by this seat.
Cumulative programme: 290 seats, hits 0, NOT SOLVED.

## Hypothesis

Batches 21–29 can be reconciled into the v3 ledger with every count
labelled by lane (real oracle / control oracle / unsplit oracle /
relation-or-point / synthetic / simulation / census-structural) and
by gross-vs-distinct status, so that no gross sum is quoted as
unique coverage. "Dead" always means dead *within the stated
enumeration or argument*, unless marked **proof**.

## 1. Reconciled ledger, batches 21–29

| Batch | Oracle-lane checked (gross) | Real / control split | Other lanes (not oracle candidates) | Truncated |
|---|---:|---|---|---|
| 21 MITM fragment solver (201–210) | 0 (real candidates 0, synthetic proofs only) | — | Synthetic 70,231 = 201:10,657 + 202:3 + 203:16,409 + 204:1,318 + 205:14,279 + 206:15,670 + 207:0 + 208:11,895 (209/210 unlisted, taken as 0) | n/a |
| 22 Fragment census expansion (211–220) | 0 (census/pricing only) | — | Census: distinct F=169 real vs controls 202/254/267/228; seat 219 dedupe duplicate excess real F 161 (denominator not in README) | **Yes — 211 expansion capped** (census lane) |
| 23 Grey residual 9 cells (221–230) | 35,239 | Unsplit (no real/control split in README) | Generated 71,777, duplicates 36,538; relation_hits 0 | 0 |
| 24 Digit generator round 2 (231–240) | 19,022 (seat 236 date seeds) | **Real 11,482 / control 7,540** | Sims ~99k streams + 457,376 stream-prefix trials + 20,000 seed prefixes; relation 0 | Not stated |
| 25 Key-first retrofit sim (241–250) | 0 | — | Sims ~140k | n/a |
| 26 Puzzle-first construction (251–260) | 324 | Unsplit | Relation 0 (seat 253 slice ≤328 offers; 324 checked, gap unexplained in README) | Not stated |
| 27 Public surface (261–270) | 0 | — | Prize UNMOVED 2026-12-12 (268, two explorers); SURFACE-NULL (index) | n/a |
| 28 Encoding zoo round 2 (271–280) | 83,432 = 271:16,529 + 272:15,170 + 273:15,448 + 274:0 + 275:9,301 + 276:13,592 + 277:13,257 + 278:135 | Unsplit (272 runs M/G/N, so controls are inside, share unstated) | Structural 6,300 signals (275) correctly **outside** the 83,432; seat 274 pixel leg PIL_MISSING, checked 0; relation 0 | 0 |
| 29 Algebraic lanes (281–290) | **38,930 by seat breakdown** = 281:13,521 + 284:11,263 + 286:13,721 + 288:425 (README headline says ~39,930 — see §3.1) | Unsplit (no controls declared; real share not stated) | Point checks 808 (relation lane, inside/outside headline unclear); synthetic 31,164 = 282:12,560 + 283:4,014 + 287:10,072 + 289:4,518 | 0 |
| **Batches 21–29 gross** | **176,947** oracle-lane checks | Known-split real **11,482**, known-split control **7,540**, unsplit **157,925** | Synthetic 101,395; sims ~716k trials in mixed units; structural 6,300; point 808; census distinct F=169 | 0 where stated; 1 census cap (22); unstated in 24/26 |

Arithmetic checks: batch 23 generated = checked + duplicates
exactly (35,239 + 36,538 = 71,777). Batch 28 seat breakdown sums
to 83,432 exactly with the 6,300 structural signals excluded.
Batch 24 split sums exactly (11,482 + 7,540 = 19,022). Batch 29
seat breakdown does **not** sum to its headline (§3.1).

## 2. What can and cannot be summed — plainly

- **Gross oracle-lane checks performed, batches 21–29: 176,947.**
  This is workload, not unique candidates, not coverage of any
  defined space. Hits 0 throughout.
- **Only 6.5% of the new gross is known-split real** (11,482 of
  176,947, all from batch 24). 157,925 (89.2%) is unsplit: batches
  23, 26, 28, 29 give no real/control split in their READMEs, and
  batch 28 provably contains M/G/N controls (seat 272). Quoting
  176,947 as "real candidates checked" overstates known real
  coverage by up to ~15×; the true real share is unknown from the
  record. This is worse split discipline than Round 2 (agent-192:
  50,715 known-split real of 207,557 gross).
- **No unique-candidate total exists, still.** Cross-seat and
  cross-batch overlap is nowhere quantified in batches 21–29.
  Batch 23 is the honourable exception in method — it reports
  generated/duplicates/checked and declares overlap exclusions
  against seats 092/153 (224/225) — but the excluded count is not
  given, and its 50.9% duplicate rate (36,538 of 71,777 generated)
  is a warning about every batch that reports checked-only:
  gross generated can be ~2× checked even before cross-batch
  overlap. Batch 28 alone is 47.1% of the new gross (83,432) and
  its encoding families (base conversions, pair→byte, colour
  stream, phonetic, coordinate) can in principle reach the same
  scalar by different routes; no cross-family dedupe is reported.
- **Synthetic is not candidates.** 101,395 synthetic checks
  (batch 21 MITM proofs 70,231 + batch 29 algebra synthetics
  31,164) sit beside the oracle gross. Adding them would inflate
  the headline by 57% while checking zero real candidates — batch
  21 is explicit that real candidates checked = 0, and that
  honesty must survive quotation.
- **Simulations are not candidates, and their units differ.**
  ~99k streams + 457,376 stream-prefix trials + 20,000 seed
  prefixes (batch 24) and ~140k sims (batch 25) are approximate
  (~) and incommensurable; summed naively (~716k) they would
  dwarf the oracle gross. They evidence generator/construction
  models, not key coverage.
- **Census distinct counts are the rare true uniques.** Batch 22's
  F=169 is a distinct-fragment union count (controls 202–267,
  all higher — no separation, as before), and seat 219's dedupe
  work is the right instinct; but the README's "duplicate excess
  real F 161" has no denominator, so no duplicate rate can be
  derived or generalised from it.
- **Cumulative programme gross (workload only):** Round 1 275,629
  (agent-192 baseline, incl. the seat-074 control ambiguity) +
  Round 2 207,557 + batches 21–29 176,947 = **660,133 oracle-lane
  checks performed, hits 0**. Known-split real cumulative:
  326,344 (agent-192) + 11,482 = 337,826, with 73,452 (Round 2)
  + 157,925 (batches 21–29) unsplit on top. Neither figure is
  unique coverage; overlap between rounds is declared in places
  (e.g. batch 23 vs 092/153) and unmeasured everywhere.
- **Relations/point/structural lanes stay separate:** 808 point
  checks (batch 29) and 6,300 structural signals (batch 28) join
  Round 2's 34,783 relation checks as non-oracle predicates.
  Relation hits 0 wherever reported (23/24/26/28).

## 3. Double-counts, gaps and overclaims flagged in the READMEs

1. **Batch 29 headline does not reconcile.** Seat breakdown sums
   to 38,930; headline says "~39,930+808 point" — an exact 1,000
   gap, and whether the 808 point checks are inside or additional
   is unstated (38,930 + 808 = 39,738, still not 39,930). The "~"
   does not cover a round 1,000. This ledger uses 38,930.
   Coordinator should correct the README from CI logs.
2. **Batch 22 truncation breaks the programme's "truncated 0"
   refrain.** Seat 211's expansion census was capped. It is the
   census lane, not oracle, so no candidate was silently eaten —
   but any future "truncated 0 throughout" claim is false as
   stated and must be lane-qualified.
3. **Batch 28 green ≠ stego fully checked.** Seat 274's pixel leg
   is PIL_MISSING / checked 0 inside a GREEN batch (the batch-16
   seat-159 pattern again). ENC-NULL-AS-ENUMERATED must carry
   "pixel leg NOT_RUN" whenever quoted.
4. **Truncated unstated in batches 24 and 26.** Both oracle-check
   (19,022; 324) without a truncated line. Probably 0, but the
   ledger records "not stated", not 0.
5. **Approximate sim counts** (~99k, ~140k) cannot enter any exact
   total; batches 24/25 correctly keep them out of oracle counts.
6. **Batch 26's 324 vs seat 253's ≤328 offers:** a 4-offer gap
   (dedupe? gate?) unexplained in the README. Immaterial, but it
   is exactly the generated-vs-checked distinction batch 23
   reports and batch 26 does not.
7. **Split discipline regressed.** Round 2's READMEs mostly split
   real/control; batches 23/26/28/29 do not. Batch 24 is the only
   new batch whose real coverage is known exactly.
8. No other README count failed arithmetic: batches 21 (synthetic
   sum), 23, 24, 28 reconcile exactly as printed.

## 4. Negative census v3 — what batches 21–29 killed (scope-bound)

| Family | Verdict | Scope / citation |
|---|---|---|
| MITM fragment solver readiness | Design READY, real run NO-GO until CI gates; owner-PC spec frozen | Synthetic proofs only, 0 real candidates (201–210); readiness is not a negative result about the key |
| Fragment census tiers | R0 frozen F=169 distinct; p≥12 dead at family scale; L24–28 MITM infeasible any F≥1 (memory-bound); L37–40 priced | Census/pricing, oracle 0 (211–220); controls ≥ real throughout |
| Grey residual 9 cells (pool-restricted, seek-order, source-sequence, traversal, before-match, word-level, chunk coordinate, L37–40 census, hybrid state) | All null as enumerated | 35,239 checked unsplit, hits 0, relation 0 (221–230). Closes the nine ranked residual cells from batch 20, not grey-map in general |
| Digit generator round 2 (Python MT, JS Math.random, numpy, spreadsheet, date/time seeds, small seeds 0–999, constrained models) | All simple RNG/spreadsheet/constrained models rejected as sole mechanism; generator CLOSED provenance-only | Sims + 19,022 oracle (real 11,482); letter cycle two-block, not shuffle-shaped (239); image pair-unit machine, no spacing code (235) |
| Key-first retrofit | K-STRAINED as simulated; null weights lead (K10.2/P6.5/N83.4 judgement) | Sims ~140k, oracle 0 (241–250); weights are judgement, not counts |
| Puzzle-first construction | P-STRAINED as simulated; D-BOTH-STRAINED, null leads (K6.4/P5.5/N88.1 judgement) | Oracle 324 unsplit (251–260); old-wallet LR~10.5 is a likelihood judgement, not coverage |
| Public surface | SURFACE-NULL (index); prize unmoved; no new operational item | Oracle 0 (261–270); X replies unindexed — live-browser check flagged to parent, so null is index-scoped |
| Encoding zoo round 2 (base conversions, pair→byte, colour stream, stego residuals, QR/barcode, phonetic, coordinate, musical/keyboard) | ENC-NULL-AS-ENUMERATED; QR/barcode structurally dead | 83,432 checked unsplit, truncated 0 (271–280); **seat 274 pixel leg NOT_RUN**; colour period-26 zero conditional entropy (273) |
| Algebraic lanes (pubkey relations, checksum algebra, BSGS A/B containment, kangaroo plan, small-factor, prefix/suffix taxes, hash160, negation tiling) | ALG-CONDITIONAL-ONLY, no interval derived | 38,930 oracle unsplit + 808 point + 31,164 synthetic (281–290); BSGS B metadata >86-bit shortfall (284); negation tiling giant 2^31.514→~2^30.6 (289) is a cost reduction, not a run |

Carried forward unreversed: agent-097 proof-kills and agent-192
Round 2 census. Nothing in batches 21–29 revives a killed family;
the fragment/MITM lane remains sized-and-gated, not run.

## 5. Quoting rules (binding on future seats)

1. Quote lane-split gross only: "176,947 oracle-lane checks
   (11,482 known real, 7,540 known control, 157,925 unsplit),
   hits 0" for batches 21–29; "660,133 gross oracle-lane checks
   programme-wide" with the same qualification. Never a unique
   total — none exists.
2. Never add synthetic (101,395), sims (~716k mixed units),
   structural (6,300), point (808) or census (F=169) counts to an
   oracle headline.
3. Every future batch README must report, per seat: generated,
   duplicates, checked, real, control, truncated — batch 23's
   format is the template; batch 24's split is the minimum.
4. A unique-candidate claim requires a counts-only hash-set union
   across seats/batches, run in CI, with the union size published
   instead of the gross sum. Until then "unique" is banned from
   totals.
5. Correct batch 29's headline (38,930 vs ~39,930) and state
   whether the 808 point checks are inside it; re-run or
   permanently caveat seat 274's pixel leg; lane-qualify any
   truncated-0 claim (batch 22 census cap).

## Candidates checked (this seat)

0. Census and arithmetic on published README counts only; no
enumeration, no local run, no oracle query, no author contact.

## Hits

0 (batches 21–29 gross: 176,947 oracle-lane checks incl. controls
and unsplit, + 101,395 synthetic, + ~716k sim trials, + 808 point,
+ 6,300 structural; cumulative programme 290 seats, 660,133 gross
oracle-lane checks, hits 0, NOT SOLVED, prize unmoved).

## Verdict

Batches 21–29 performed 176,947 gross oracle-lane checks — only
11,482 known-split real, 7,540 known-split control, 157,925
unsplit — plus 101,395 synthetic proofs, ~716k simulation trials
in mixed units, 808 point checks and 6,300 structural signals,
all hits 0, and **no unique-candidate total exists** because
cross-seat overlap is unmeasured and four of five oracle batches
do not split real from control. Batch 23's 50.9% duplicate rate
is the standing warning against reading any gross as coverage.
The negatives are real but scope-bound: nine grey residual cells
null, simple generators closed provenance-only, key-first and
puzzle-first both strained with nulls leading, public surface
null (index-scoped), encoding zoo null as enumerated (pixel leg
NOT_RUN), algebra conditional-only with no interval. Two record
defects need coordinator correction: batch 29's unreconciled
1,000-count headline gap and batch 22's census truncation inside
the programme's truncated-0 refrain.
