# Agent 190 — Red-team: the fragmentation tax is overstated; 36-char interior fragments were wrongly gated as prefix-only

**Candidates checked: 0. Hits: 0. NOT SOLVED** (180/200, hits 0).
No local grind; optional synthetic/arithmetic verifier
`tools/ci/check_190_adv.py` (cap 20,000 synthetic checks, counts
only, not run locally — CI is the judge).
Sources read: agents 091/097/098/099/100, syntheses
130/140/150/160/170/180, plus the seats they rest on for this claim
(041, 050, 067, 096, 138, 139, 173, 177, 179) and batch 11–18
READMEs.

## Verdict up front

**One wrong kill found, with a material consequence.** Since agent
050, the programme prices a known WIF fragment placed in the scalar
zone by "union-BSGS": shared baby steps `m`, one giant step per
interval, cost `≈ m + B·ceil(W/m)`, optimised to `≈ B` when `B > W`
— "Fragmentation destroys the square-root speedup"
(`experiments/batch-05/agent-050.md:108`). That optimisation is over
the wrong variable set: it never splits the **interval index**.
Splitting both the interval index and the in-interval offset
(meet-in-the-middle, exactly as agent 041 already noted for scattered
unknown WIF positions, `experiments/batch-05/agent-041.md:143`)
recovers square-root cost at **every** scalar-zone placement, up to a
small residue-class factor `R = 2^max(0,p−12)`.

Consequences:

- A known **36-char fragment at centred placement `p=8`** (or any
  `p=2..9`) costs `≈2^23.556` group ops with a `2^22.556`-entry
  table — **cheaper than the prefix route** (`2^27.864`) and with
  **no attainability gate at all**: agent 067 itself records that at
  `p≥2, e≤44` every Base58-clean string is attainable
  (`experiments/batch-07/agent-067.md:50`). The repeated claim
  "a 36-char fragment is feasible only as a prefix"
  (`experiments/batch-10/agent-099.md:101`,
  `experiments/batch-18/agent-180.md:255`, echoed 091 row 3, 097 §C,
  098, 173 §6) is false.
- Agent 138's gate census — the lane's stated blocker, expected
  attainable passers ≈0.17 — censused only the **prefix** gate
  (`L[1-5]` start). Interior placement needs only Base58-cleanliness,
  which pair-pattern extracts pass at ≈3.6% per config (138's own
  charset figure), not ≈0.08%. The census was run (on paper) against
  the wrong gate, and the mask-frame fragment claim (agent 140
  claim 3, "undecided pending seat 138",
  `experiments/batch-14/agent-140.md:140`) was never actually
  decided.
- 20-char fragments and the token remain dead in practice (below);
  this correction does not manufacture an extraction. It removes a
  false gate and a false cost wall from the one fragment length the
  mask actually supplies.

## 1. The exact correction

Compressed WIF integer `X = C0 + k·2^40 + chk`,
`C0 = 0x80·2^296 + 2^32`, `0 ≤ chk < 2^32` (agents 050/067).
A known fragment of length `L` at placement `p`, end `e = p+L−1 ≤ 44`,
trailing chars `s = 52−p−L ≥ 7`, value `r`, says
`floor(X/58^s) mod 58^L = r`. Allowing `chk` free in its range (a
superset of the true matching set; the true `chk(k)` only filters
afterwards), the matching scalars are exactly

```
k ∈ ⋃_i [ ceil(α + iD),  ceil(α + iD + W′) − 1 ],
α = (r·58^s − C0 − 2^32 + 1)/2^40,
D = 58^(L+s)/2^40,   W′ = (58^s + 2^32 − 1)/2^40,
```

`B ≈ 2^(296−(52−p)·5.858)` intervals, width `W ≈ 58^s/2^40`,
measure `M = B·W ≈ 2^(256−5.858L)`, as before. The new content is
the shape of the starts:

- `L+s = 52−p`, so `D = 58^(52−p)/2^40` has denominator
  `R = 2^max(0,p−12)` in lowest terms. For `p ≤ 12`, `D` is an
  **integer**: interval starts are one exact arithmetic progression
  and every interval contains the same number of integers.
- For `p > 12`, starts are an exact AP within each of the `R`
  residue classes `i ≡ c (mod R)` (step `R·D`, integral; fractional
  part of `α+iD`, hence interval count, constant within a class).

Within a class the set is a rectangle
`{a_c + i′·(R·D) + j : i′ < B/R, j < W}`. Split
`i′ = i0 + u·i1`, `j = j0 + v·j1` with `u ≈ sqrt(B/R)`,
`v ≈ sqrt(W)`: both meet-in-the-middle sides have
`≈ sqrt(M/R)` entries, enumerated incrementally (one group op per
entry, steps `G`, `v·G`, `D_R·G`, `u·D_R·G`), table reused per
class. Total cost

```
≈ 2·sqrt(M·R)  group ops,   table ≈ sqrt(M/R) entries,
```

plus `O(W)` boundary handling for the first/last partial interval
(`k ∈ [1,n)` clipping) and a final full-WIF filter on any collision
(spurious wrap-mod-`n` or free-`chk` matches are filtered; the true
key, if its fragment matches, is in the superset and is found).
Agents 050/067/096/173§1b priced only the sub-family
`m + B·ceil(W/m)` (baby table = contiguous offsets, giant step per
interval) and reported its optimum `≈B` as the cost. That bound is
valid but, like the suffix truncation bound seat 173 corrected, far
from tight — here by up to ~61 bits.

### Corrected table (cost exponent, `log2` group ops)

| Fragment | Programme claim | Corrected `1+½(log2 M+log2 R)` | Flips? |
|---|---:|---:|---|
| 36 @ centred `p=8` | 2^38.249 (067/096/173) | **2^23.556**, table 2^22.556 | cheaper than prefix 2^27.864; no gate |
| 36 @ latest `p=9` | 2^44.107 (067) | **2^23.556** | placement ranking collapses |
| 40 @ latest `p=5` | 2^20.675 (067) | **2^11.840** | already GO, cheaper |
| 20 @ centred `p=16` | 2^85.113 (067) | 2^72.420 | still infeasible |
| 20 @ latest `p=25` | 2^137.835, "no gain over generic" (067) | 2^76.920 | gains ~51 bits over generic; still infeasible |
| token 5 @ `p=31` | 2^173.0 (050) | 2^123.855 | still infeasible |
| 36 suffix scalar part 29 @ `p=16` | 2^85.113 pre-173 | 2^46.060 | seat 173's AP route 2^41.556 still better; keep it |

Thresholds restated: a scalar-zone fragment is at the programme's
run cost (`≤2^45` ops) iff `M·R ≤ 2^88`, i.e. `L ≥ 29` chars at
`p ≤ 12` (not "29 early / 36 prefix / 35 suffix" as three different
walls — 173 §6), with `+ (p−12)/5.858` chars for later placements.
Placements ending at chars 45–51 truncate to their scalar part as
before and inherit this pricing (e.g. 36 @ `p=12`: scalar part 33,
cost 2^32.340, remaining chars filter).

What does **not** flip: 20-char anything (≥2^70.420 even optimally
placed, table ≥2^69.420 — agent 173's "20 cannot power BSGS alone"
stands), token-only routes, preimage/hash lanes (no interval
structure, unchanged), mask-middle **preimage** demotion to weak
(agent 140 §5, batch-14 CI null — stands), and every extraction
null: no seat has produced a fragment known to be true. What flips
is only the **gate and price** of testing declared 36-char extracts
as interior fragments — from "expected 0.17 passers, probably
nothing to run" to "every Base58-clean extract is runnable, union
included, at trivial cost".

## 2. Reopened lane design (cap 20,000; census in CI, search on owner PC)

**Lane: interior-36 fragment census + union MITM.** Pre-register
before any count is seen:

1. **Objects (declared, deduped, deterministic order):** (a) all
   batch-13 36-char extracts (seats 121–129 declared configs, real
   family — not only 138's pair-take/`L[1-5]` subset; letter-only,
   digit-only, lowercase-transform and mirror forms included, each
   counted once after dedupe); (b) batch-14 repaired-token mask
   frames `head6+9vwo4+middle20+9vwo4` over agent 130's admitted
   middles (seat 139's 24-mechanism subset is the floor, not the
   ceiling). Identical pipeline for M/G/N/shuffled controls,
   reported separately, never merged.
2. **CI census, counts only, cap 20,000 objects total**
   (real+controls; truncate by pre-declared tier, report
   `truncated`): per source, distinct 36-char strings →
   Base58-clean count `F`. That is the **only** gate at interior
   placement. No strings printed; regeneration is deterministic
   from seat configs. Expected `F ≥ 1` in real *and* controls
   (charset pass ≈2–6% per config) — a clean passer is **not**
   signal and needs no control separation, because step 3 is a
   direct search, not a statistic.
3. **Owner-PC union MITM (never CI, per agent 096 P5–P8):** all
   `F` real clean extracts × placements `p ∈ {2,…,9}` (8 declared
   placements, multiplicity stated; `p=8` centred and `p=5`
   mask-aligned are the motivated ones, the rest are counted
   closure). Per placement, shared baby table `m = 2^24` entries,
   giant steps `F·M/m` with `M = 2^45.113`: at `F=210`,
   `2^28.827` giant steps per placement, `2^31.827` for all eight —
   hours on a PC in compiled code, table ~0.5 GB. Even `F=20,000`
   (the whole census cap, all clean) is `2^38.4` total. Controls
   are **not** searched (no solve value; their census counts are
   the attribution baseline if a hit lands).
4. **Reading rules, fixed now:** hit ⇒ solved, decisive regardless
   of controls (union measure `8·F·2^45.113 ≪ 2^256`; chance hit
   negligible), report counts only. Null ⇒ every censused extract
   is dead **as a scalar-zone 36-char WIF fragment at any placement
   `p=2..9`** — a strictly stronger closure than 138's prefix-only
   null — and mask-frame claim 3 (agent 140) closes with it for the
   admitted middles. Null says nothing about preimage forms,
   40-char extracts (same design, `M=2^21.681`, cheaper; natural
   follow-on), or mechanisms outside the declared configs.
5. **Solver proof before the real run:** synthetic fragment at
   `p=8` recovered by the rectangle MITM in CI
   (`check_190_adv.py` synthetic leg is the algebra proof; the PC
   solver additionally self-tests on a synthetic union at
   `F`-scale, agent 096 P6), x-only baby steps with parity/relation
   reporting per seat 179 §5 (a negated-key collision is a solve,
   must not be discarded).

## 3. Audit trail — other candidate areas checked, no second wrong kill

- **Suffix correction (seat 173):** re-derived. `58^L = 2^L·29^L`,
  CRT split, `k ≡ a (mod 29^L)`, 36-suffix cost 2^41.556 behind a
  1/16 checksum gate — correct. But agent 180's synthesis (§2–§3)
  still quotes pre-173 placement maths ("36 only as prefix"); batch-18
  README records the correction, 180's checklist does not. Quote
  173 + this seat, not 180, on fragment pricing.
- **Harness parity (seat 179):** verified in `tools/ci/harness.py`
  (`is_hit_scalar`, `scan_range`): x-match without parity is silently
  counted hits 0; no `RELATION_HIT` counter exists yet. Seat 179's
  flag is accurate and still open. It does not invalidate past
  nulls (negated-key probability negligible in non-relation lanes),
  but "mirror lane searched, hits 0" (batch-16 README) has exactly
  the reporting hole 179 named. Fix before the lane in §2 runs.
- **Overlap double-counts:** batch-14 README already warns gross
  offers must not be summed as unique; agent 177 correctly removes
  token/middle overlap (substring+exact ≈54.15 bits, not 62.06).
  Cumulative "checked" totals across batches are gross offers
  including controls and repeats — usable as effort accounting, not
  as unique-candidate coverage. No kill rests on the summed total.
- **Control logic:** seat 139's chance accounting (grey outside a
  4-control range with probability 2/5 per metric) is correct;
  syntheses 160/170/180 require Bonferroni-corrected interaction
  separation and demote mirror/rainbow/Shanks to
  imagery/vocabulary/pointer-only on all-zero CI. Those are
  pre-registered **label demotions**, not proofs of absence — hash
  lanes cannot separate by construction, as 170/180 themselves
  state. Conservative, not wrong; do not quote them as kills.
  Seat 159's mirror-image pixel diff is still `NOT_RUN` (image not
  archived, batch-16 README), so "depiction is identity" remains
  transcription-level only.
- **Cap truncations:** batches 13/14/16/17 READMEs record
  `truncated 0`; batches 11/12/15 totals are far below per-seat
  caps; batch-18 CI pending at 180/200. No family was killed by a
  cap silently cutting its enumeration. (Batch-16 "real ~20,429
  gross" exceeds 20,000 only because the cap is per seat, as
  designed.)
- **Generator (150) / mask-middle preimage (140):** class kills are
  stated as "dead as sole mechanism" / "dead as enumerated" with
  the composite and match-count residues explicitly live. No
  overstatement found.

## Candidates checked / Hits

0 / 0. No extraction was generated, placed, gate-tested, or
oracle-checked in this seat; the synthetic verifier uses a synthetic
scalar and synthetic union only.

## Next step

Coordinator: (1) correct the fragment-pricing record (050 §4,
067 §3, 096 §3, 173 §1b/§6, 180 §2–§3 superseded by §1 above);
(2) run the §2 census in CI (cap 20,000, counts only) reusing
batch-13/14 generators; (3) on `F ≥ 1`, owner-PC union MITM over
`p=2..9` with seat-179 relation reporting. A null there closes the
36-fragment lane at all scalar placements — the closure agent 138
aimed at but, pricing fragmentation wrongly, only reached for the
prefix.
