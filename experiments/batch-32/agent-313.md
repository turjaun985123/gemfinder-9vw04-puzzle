# Agent 313 — Checksum/tail gate integration into the solver spec

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0.**
Checker written, NOT run locally (workspace law); counts below are the
pre-registered CI-pending bound. Checker:
`tools/ci/check_313_mitm.py` — stdlib only, deterministic,
synthetic/arithmetic only, counts/hits only, hard cap 20,000 checks,
at most 13,628 checks asserted in-script. No real fragment, candidate,
scalar or WIF is generated or printed; no author contact; no shared
edits; no commit by this seat.

Sources: agent 205 (placement table, `O(R)` tail gate), agent 282
(checksum algebra: share `clamp(32 − 5.858s, 0, 32)` bits, unspendable
before candidate generation, suffix CRT), agent 216 (corrected
pricing: tail passer searches the full-fragment width-1 rectangle,
not 205's truncated superset), agent 210 (frozen Run A spec + exit
codes), agent 220 (placement classes by length), agent 300 (batch-32
entry gate: re-freeze stated with reasons, silence = frozen stands).

## Verdict up front

**Run A needs no re-freeze for checksum/tail reasons.** Run A is
`L = 36, p = 2..9` (210/220): every placement ends at char ≤ 44
(`s = 52 − p − L ≥ 7`), attainability is proven ungated (205 §2), and
the checksum share of the fragment constraint is 0 bits (282 §2).
The tail gate is a **no-op inside Run A** and must not be applied
there: any gate that could kill a `p = 2..9` fragment would be a bug
that voids the null. Inside Run A the checksum appears exactly once,
where 210 already puts it — the full-WIF filter on collisions
(exact fragment + `chk(k)` + compressed pubkey + derived address,
`RELATION_HIT` classification preserved).

Outside Run A the gate integrates as a **pre-search, per-(fragment,
placement) exact test** with a richer return value than a boolean
(§2), priced by actual survivors (§3), with accounting/exit
semantics that keep a gate-killed placement distinct from a
precondition failure (§4). It reopens nothing: `p ≥ 12` at `L = 36`
stays dead at family scale (216), and no checksum-first lane exists
(282 §4).

## 1. Classification (normative)

For fragment length `L` at placement `p` in the 52-char compressed
WIF, `s = 52 − p − L` trailing chars, end char `e = p + L − 1`:

| Class | Condition | Gate | Search |
|---|---|---|---|
| out of spec | `L ≥ 45` | none applied | flagged, not searched, not killed (§5) |
| prefix | `p ≤ 1` (and `L < 45`) | prefix gate (205), separate mechanism | passers only, own pricing |
| ungated | `p ≥ 2`, `e ≤ 44` | **none — applying one is a bug** | all fragments, `log2 M = 256 − 5.858L` |
| tail | `p ≥ 2`, `e ≥ 45` (so `s ≤ 6`) | exact tail gate (§2), `O(R)` | survivors only, width-1 rectangle (§3) |

Counts: `L = 36` → prefix 2 / ungated 8 (`p = 2..9`, Run A) / tail 7
(`p = 10..16`); `L = 40` → 2 / 4 / 7; `L = 44` → 2 / 0 / 7 (220's
frontier: every `L = 44` placement is gated). The tail gate formula
must never be applied to prefix or ungated placements — at `s ≥ 7`
its width exceeds one scalar and the width-1 rectangle argument
below collapses; at `p ≤ 1` attainability is a leading-char
constraint, not the checksum-tail mechanism.

## 2. The gate: exact form, and why it returns a class

Free-checksum superset, exact integers (205/282):
`X = C0 + k·2^40 + chk`, `C0 = 0x80·2^296 + 2^32`, fragment value
`r = floor(X / 58^s) mod 58^L`. For prefix block `i` the scalars
consistent with `r` for *some* `chk < 2^32` form the interval
`[ceil(α + iD), ceil(α + iD + W′) − 1]` with
`α = (r·58^s − C0 − 2^32 + 1)/2^40`, `D = 58^(52−p)/2^40`,
`W′ = (58^s + 2^32 − 1)/2^40`. Interval count is constant within
each residue class modulo `R = 2^max(0, p−12)` (denominator of `D`).

**Solver gate API (frozen by this seat):**
`tail_gate(L, p, r) -> (populated_classes, counts)` where a class
`c ∈ [0, R)` is populated iff some block `i ≡ c (mod R)`,
`i < 58^p`, has a nonempty interval meeting `k ∈ [1, n)`. The
`k`-range and prefix bounds are part of the gate, not an afterthought:
with them, **gate fail is a certain kill of that (fragment,
placement)** — no scalar at any checksum produces it — while gate
pass means only that the free-checksum superset is nonempty. It is
necessary, not sufficient: `chk = chk(k)` is a hash equation that
can only post-filter collisions (282 §4); a pass is not signal
(controls pass at the same rate, 205 §4), and a fail kills one
placement of one fragment, never the fragment at other placements
and never the family.

Two shape facts the solver must use, both asserted in the checker:

- **Width 1.** Tail means `s ≤ 6`, so `W′ ≤ 0.0386 < 1`: a populated
  interval contains **exactly one** scalar.
- **One class.** Class fractional parts form a coset of `(1/R)Z`
  (spacing `1/R`); a class is populated only if its fractional part
  falls in a window of width `W′`. Where `R·W′ < 1` — every
  `L = 36` tail placement (`R·W′ = g ≤ 6.25%`) — **at most one
  class is populated**. A boolean gate would throw this away and
  search `R×` too much (16× at the suffix); the returned class is
  what makes 216's rectangle `log2 M_cond = log2 B − log2 R` real.
  Defensive rule: if a future declared `(L, p)` ever populates
  more than one class, search each populated class and price per
  class — never silently drop one.

The suffix CRT split (282 §5: low checksum bits in the 2-part, scalar
content in the 29-part congruence) is a consequence of the full-WIF
filter, **not** an additional filter stage; implementing it as one
would double-count the same constraint.

## 3. Pipeline order and pricing by survivors

Normative order per placement, extending 210 §4 / 216:

1. Base58-clean + length check (a `0`-containing claim such as the
   literal token dies here, before any gate arithmetic).
2. Classify (§1). Prefix / out-of-spec placements stop here with a
   flag (§4), ungated placements skip to step 4 with `S = F`.
3. Tail gate every fragment (`O(R)` each, `R ≤ 16` at `L = 36`).
   Record `gate_tested`, `gate_fail`, survivors `S`, and each
   survivor's populated class. **Budget from actual `S`, never from
   the expectation `F·g`** (216): at `F = 169`, expected survivors
   are `p = 10: 6.5`, `11: 0.76`, `12: 0.66`, `13: 1.32`,
   `14: 2.64`, `15: 5.28`, `16: 10.6` — but one actual passer at
   `p = 11` is a `2^31.823` capped-giant commitment, and that is
   known exactly before any baby table is built.
4. Build the baby table **only if `S ≥ 1`** (216), once per
   placement, shared across survivors.
5. Search each survivor's width-1 rectangle in its populated class:
   `log2 M_cond = 296 − (52−p)·5.858 − log2 R` (`p = 10: 49.965`
   … `p = 16: 81.113`), capped giant `S·M_cond / m` at frozen
   `m = 2^24` unless a re-freeze (seat 312's negation-tiling
   question, not this seat's) changes `m`. Do not search 205's
   truncated superset (`log2 M_s = 50.971 … 86.119`); 216 superseded
   it. The superset inflation over the true matching measure is
   exactly the unspent checksum bits `2^clamp(32 − 5.858s, 0, 32)`
   (282 §2) — a floor, not an inefficiency to optimise away.
6. Full-WIF filter on every collision (210): exact fragment
   including tail chars, `chk(k)`, pubkey parity/`RELATION_HIT`,
   derived address. This is the only place the checksum equation
   itself is ever evaluated.

Reading unchanged from 216: `p = 10` is interior-priced in
expectation (`log2 E = 45.266`) and gate-testing it is nearly free;
`p = 11` is the last tail placement in session range; `p ≥ 12`
dominates any sweep it joins and stays excluded from family-scale
runs. Gate integration changes none of these prices — it makes them
executable without ambiguity. Appending any tail placement to Run A
remains a separate declared decision (220), not a consequence of
this seat.

## 4. Accounting, checkpoint, exit semantics

Per-placement run record (counts only, extends 210 §4):
`class, F_in, F_clean, gate_tested, gate_fail, S, baby_built,
planned_giant, completed_giant, collisions by class`. Rules:

- **All gate-fail at a placement** (`S = 0`): no baby build,
  `planned_giant = 0`, placement status `COMPLETED_NULL`. This is a
  completed result for that placement — every claimed fragment there
  is certainly dead — **not** exit 3 (precondition failure) and not
  an incomplete run. A run whose placements all complete, gated or
  not, with `completed = planned` is exit 0 under 210's frozen
  codes; `HIT`/`RELATION_HIT` remains exit 2.
- **Prefix / out-of-spec placement requested without its own gate
  implemented**: precondition failure (exit 3), nothing searched,
  nothing recorded as killed. Silently searching or silently
  dropping such a placement both void the null's scope.
- **Checkpoint/resume** (seat 317 owns the protocol): gate results
  are deterministic functions of the regenerated fragments, so a
  checkpoint stores counts and survivor indices only — never fragment
  strings, never scalars — and resume recomputes the gate and
  asserts `S` and populated classes match before continuing. A
  mismatch is exit 3, same as a census mismatch (210 §6).
- **Self-test** (`--self-test`, 210 §3) gains three tail legs,
  mirrored by this seat's checker: planted synthetic tail fragments
  pass in exactly one class with the planted scalar in the interval;
  a synthetic gate-failing fragment yields `S = 0`, no baby build,
  `COMPLETED_NULL`; an ungated placement reports `gate_tested = 0`.
  Seat 314/315 own the planted-recovery and negative-control
  re-proofs at the re-frozen spec; this seat does not duplicate them.

## 5. Boundaries

- `L ≥ 45` is out of spec, deliberately: at suffix `L ≈ 45.1`
  checksum consistency itself becomes evidence and error-correction
  repair turns decisive (282 §3/§6), and prefix+tail gates overlap.
  A future `L ≥ 45` extract is a trigger for a new spec, not a row
  this solver may improvise.
- Uncompressed WIF (51 chars) is not covered; the prize is P2WPKH
  with exposed compressed pubkey (282 §7). The gate constants
  (`C0`, `2^40`, char 45 boundary) are compressed-form facts.
- Nothing here supplies, validates, or ranks a fragment. Gate rates
  apply to controls equally; only a collision surviving step 6 is
  decisive.

## Checker (CI-pending, synthetic counts only)

`check_313_mitm.py`, at most 13,628 checks ≤ 20,000 cap: classification
table for `L = 36/40/44` + out-of-spec flag (41); pricing identities
`M_cond` rectangle / `E = g·M_cond` / 282 inflation floor at
`p = 10..16` (21); exact gate vs 282 modular gate agreement plus
one-class/width-1 shape on 6,600 random synthetic values across
`(36, 10..16), (40, 8/10/12), (44, 8)`; 300 planted synthetic WIFs ×
4 tail specs — pass in exactly one class, class equals planted block
class, scalar in interval, substring match (1,200) — plus checksum
valid / tail-mutant invalid (600); random clean controls at
`(36,10), (36,12), (36,16), (44,8)`, 1,200 each vs 205/216 rates
(4,800); pipeline accounting — mixed planted+random survivors,
all-fail `COMPLETED_NULL` with no baby build, ungated
`gate_tested = 0`, prefix/out-of-spec flagged not killed (≤ 366).
Output is counts + `hits=0` only. A checker failure falsifies the
gate equivalence, the one-class/width-1 shape, or the pipeline
accounting — it cannot be a puzzle result (no oracle contact).

## Candidates checked / Hits

0 locally; 0 real candidates in the checker. Hits: 0. NOT SOLVED.

## Next step

Coordinator: (1) wire `check_313_mitm.py` into batch-32 CI, counts
only; (2) record in the batch-32 gate table that checksum/tail
integration requires **no Run A re-freeze** (`p = 2..9` ungated,
gate is a no-op there) and that any tail placement beyond Run A
enters only via §3's survivor-priced pipeline with the class-returning
gate of §2; (3) hand §4's self-test legs to seats 314/315/317 as
acceptance criteria, not as results.
