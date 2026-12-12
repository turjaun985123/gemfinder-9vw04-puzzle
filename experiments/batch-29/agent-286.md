# Agent 286 — Scalar structure: small factors / smooth parts test

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0
(cumulative, unchanged). Checker written, NOT run locally (workspace
law); counts below are the pre-registered CI-pending bound.**
Checker: `tools/ci/check_286_alg.py` — stdlib + `tools/ci/harness.py`,
deterministic, counts/hits only, hard cap 20,000 oracle checks
(real + control), generated-offer bound 17,080 asserted in-script.

Programme state at seat start: 280 agents ran (batches 21–28 read:
MITM solver ready but real run NO-GO, fragment census frozen, grey
residual 9/9 cells null, digit generator closed provenance-only,
key-first and puzzle-first both strained, public surface null,
encoding zoo ENC-NULL-AS-ENUMERATED), hits 0, NOT SOLVED, null leads.
Seat 280 §7 entry gate for this seat: state the null distribution and
the test's power at the declared cap in advance; a smooth part at
chance rate is a null; scanning factor sizes until something appears
pays the full scan multiplicity. This file meets that gate below —
including one correction to its phrasing: there is no observable
"smooth part" statistic to compare against chance (see Theory), so
the test is exact enumeration of pre-registered structured classes,
with power stated per class.

## Theory: no small-factor oracle exists

Let `P = k·G`, `1 ≤ k < n`, `n` prime (seat 088: `P` is a generic
full-order point; no subgroup, no Pohlig–Hellman). For any small
`d`, `gcd(d, n) = 1`, so `t = k·d⁻¹ mod n` always exists: `P` always
has exactly one `d`-th root in the group, whether or not `d | k` as
integers. Root existence therefore carries **zero bits** about
divisibility. The exact equivalence (asserted on synthetic scalars
in the checker, 70 trials, counts only) is:

> `t ≤ (n−1)//d` ⟺ `d | k`,

because if `d | k` then `t = k/d`, and if `t ≤ (n−1)//d` then
`0 < d·t ≤ n−1` with `d·t ≡ k (mod n)`, forcing `d·t = k`. So
"testing whether `d | k`" *is* an interval discrete log of width
`≈ n/d` on the point `d⁻¹·P` — BSGS cost `≈ √(n/d) ≈ 2¹²⁸/√d`.
Even `d = 2⁶⁴` leaves width `2¹⁹²`, cost `2⁹⁶`, above the standing
`2⁹⁰` run gate (agent-198 §4 via agent-270 §4); reaching that gate
needs a proven factor `d ≥ 2⁷⁶`, and no such proof can come from
`P` alone. The same argument kills every "smooth part" test:
writing `k = s·m` with `s` the maximal `B`-smooth divisor, the group
sees only `k mod n`, and `s` is not a group-theoretic invariant.
Factoring *public* integers (grey number, chunks, pubkey x) was
already closed by seat 172; this seat is about the unknown scalar
itself, and the only testable form is: **enumerate structured
scalars and check them against the oracle.**

Prior is very low and stated plainly: no author hint mentions
factors, smoothness, factorials or powers ("a little bit of
understanding with math" is generic; the Shanks hint was defined by
the author as baby-step giant-step, which motivates an *interval*,
not a smooth scalar). The prize wallet predates the puzzle
(funded 2021, `PUZZLE.md`), so under the old-wallet reading `k` was
wallet-generated long before any puzzle design, and a smooth `k`
would be a Dickman-probability accident (below). The seat's value
is finite closure plus the anti-waste proof above: no future seat
should spend cap on a divisibility oracle, a Pohlig–Hellman variant,
or a "smooth-part statistic" read off `P`.

## Null distribution and power at cap (pre-registered)

Under the null `k` uniform on `[1, n)`:

- `P(d | k) = ⌊(n−1)/d⌋/(n−1) ≈ 1/d`. Small factors are common
  (`P(2|k) ≈ 1/2`) and, per Theory, unobservable and unactionable:
  a factor at chance rate is a null, and even a *proven* small
  factor would not price a search (width `n/d`, above).
- `P(k is B-smooth) ≈ ρ(u)`, `u = 256/log₂B` (Dickman): `B = 2³²`
  gives `u = 8`, `ρ ≈ 3.2×10⁻⁸`; `B = 2⁶⁴` gives `u = 4`,
  `ρ ≈ 0.0049`; `B = 2¹²⁸` gives `u = 2`, `ρ ≈ 0.307`. For fixed
  small `B` the count `ψ(2²⁵⁶, B)` is instead a simplex volume,
  `≈ (ln 2²⁵⁶)^π(B) / (π(B)! · Π_{p≤B} ln p)` (estimates, not
  measured counts): `B=2`: 256; `B=3`: ≈2.1×10⁴; `B=5`: ≈7.6×10⁵;
  `B=7`: ≈1.7×10⁷; `B=11`: ≈2.6×10⁸; `B=13`: ≈3.0×10⁹.
- Expected hits from this seat's enumeration under the null:
  `≤ 17,080/n ≈ 10⁻⁷³`. A CI miss is the null outcome; a CI hit is
  decisive with no multiplicity correction needed (exact oracle,
  x-only relation hits included), but the *scan* multiplicity is
  paid in coverage honesty: only the classes below are closed, and
  widening `B` after a miss would be a new pre-registration, not a
  continuation of this one.

Power, per hypothesis class (this is the honest form of "power at
cap" — there is no single number):

| If the truth is… | Power of this seat |
|---|---|
| `k` 3-smooth with `k ≥ 2¹⁹²` (full-size) | **1** — R1 is complete for that class |
| `k` 3-smooth uniform among all `ψ(2²⁵⁶,3)` | ≈0.44 (volume fraction `1−(192/256)²`; estimate) |
| `k` = factorial/primorial/lcm/double-/super-factorial × `c ≤ 6`, `k > 200000` | **1** for the enumerated ranges |
| `k = a^b`, `3 ≤ a ≤ 32` (excl. spent pure forms), `b ≥ 2` | **1** |
| `k = c·10^e`, `c ≤ 39`, `e ≥ 30` | **1** |
| `k` 5-smooth / 7-smooth in general | ≈0 — counts ≈7.6×10⁵ / 1.7×10⁷ exceed cap; only the R2–R4 intersections are covered |
| `k = s·m`, `s` large smooth part, `m` arbitrary `> 6` | ≈0 — smooth part alone is untestable (Theory); `P(s₃(k) ≥ 2¹⁹²) ≈ 10⁻⁵⁶` under the null (union bound `Σ 1/s` over 3-smooth `s ≥ 2¹⁹²`), so this class needs an author-construction story no hint supplies |
| `k` has a small factor `d`, quotient unstructured | **0** — interval width `n/d`, no oracle (Theory) |

## Method (pre-registered; caps fixed before any CI run)

Already spent, **not re-offered**: small scalars `[1, 200000]`
(seat 079 — every family filters `k > 200000`); pure `2^a`, `10^e`,
`2^a ± 1`, `10^e ± 1` (seat 073 — R1 requires `a, b ≥ 1`, R3
excludes bases `{4, 8, 10, 16, 32}`); factoring of public integers
(seat 172); Pohlig–Hellman / subgroup structure (seat 088).

| Family | Construction | Offers (bound) |
|---|---|---:|
| R1 `smooth23_top64` | `2^a·3^b`, `a,b ≥ 1`, `2¹⁹² ≤ k < n` — complete 3-smooth above `2¹⁹²`. Bound: `b ≤ 161` (`3¹⁶² > 2²⁵⁶`); per `b`, admissible `a` span a ratio `< 2⁶⁴`, so ≤64 values | ≤10,304 |
| R2 `factorial_forms` | `base·c`, `c = 1..6`, `200000 < k < n`; bases `m!` (`m≤60`), primorials `p#` (`p≤100`), `lcm(1..m)` (`m≤200`), `m!!` (`m≤80`), superfactorials (`m≤20`); ≤382 bases | ≤2,292 |
| R3 `small_base_powers` | `a^b`, `a = 3..32` excl. `{4,8,10,16,32}`, `b ≥ 2`, `200000 < k < n` | ≤2,054 |
| R4 `round_decimal` | `c·10^e`, `c = 2..39`, `e = 30..76`, `k < n` (≥30 trailing decimal zeros, small cofactor) | ≤1,786 |
| C1 `control_offset_smooth23` | every 16th R1 candidate minus `2¹⁹¹` — same pipeline/size class, smoothness destroyed | ≤644 |
| **Total** | | **≤17,080 generated, cap 20,000** |

Controls (mandatory, counts separate, never merged): C1 is the
oracle control — an exact-oracle hit there would still be a solve,
so its role is pipeline/size-class symmetry, and its counters must
be reported separately from R1–R4. Synthetic controls check no real
candidate: root-vacuity trials (70, Theory equivalence), reduced
enumeration completeness (generator vs brute-force filter on
`[2²⁰, 2²⁴)`, count printed), and small-value anchors for the R2
constructions. Anchors asserted in-script from `data/puzzle.json`
(pubkey, token, hits) before any candidate. Output is family
counters + synthetic counts + bare `HIT`/`RELATION_HIT` only; no
candidate scalar or WIF is ever printed.

Exclusions are named, not hidden: 3-smooth `k < 2¹⁹²` (estimated
≈1.2×10⁴ remaining — one future cap-20,000 seat could complete all
3-smooth, but a sub-`2¹⁹²` scalar contradicts the full-size WIF
reading and the old-wallet prior, so it is priced, not run);
5-/7-smooth complete enumeration (≈7.6×10⁵ / 1.7×10⁷ offers —
compiled owner-PC scale, not this cap; no run authorised here);
`a^b ± 1` for `a ≥ 3` (near-power is not smooth structure);
trailing-zero-bit forms `c·2^e` with `c` odd `> 1` beyond R1/R2
overlap (a large power-of-two factor with arbitrary cofactor is
the untestable smooth-part class above); any class needing a
second rule, salt, or grid-derived cofactor (that is an extraction
hypothesis, not scalar structure).

## Candidates checked

0 locally (checker not run, per law). CI-pending: ≤17,080 generated
offers under the 20,000 hard cap, real + control, dedupe/invalid/
truncated counted by the harness; `truncated` must print 0 or the
bound reasoning above is wrong and must be reported as such.
Relation hits are counted separately by the harness and are a solve
if they fire.

## Hits

**0.** NOT SOLVED. Cumulative programme hits remain 0.

## Verdict

Prepared, unverified. The theory result stands regardless of the CI
outcome: **small-factor / smooth-part structure of `k` is not
observable from `P`; divisibility testing is interval DL of width
`n/d`; no Pohlig–Hellman or smooth-part statistic exists for this
pubkey.** If CI prints hits 0 / relation_hits 0 with truncated 0,
the enumerated classes are closed as listed — in particular there
is no 3-smooth scalar `≥ 2¹⁹²`, no factorial-family scalar in the
enumerated ranges, no small-base power `a^b` (`a ≤ 32`), and no
decimal-round scalar with ≥30 trailing zeros and cofactor `< 40` —
consistent with the null-leads state after 280 agents and with the
old-wallet prior. That null would not strain or support either
construction family and must not be read as evidence about
5-/7-smooth or smooth-part classes, whose power here is ≈0 by
design. If CI fires, the bare token plus the deterministic family
order in the script header reproduces the candidate privately;
nothing is printed or committed.

## Next step

Parent: run `tools/ci/check_286_alg.py` in CI and record the
printed counters here / in the batch-29 README. Seat 290 should
record this lane as: actionable object = none (theory closure +
enumerated-class closure only), per-family counters as printed,
gross-vs-unique honesty via harness duplicates. Do not widen to
5-/7-smooth enumeration, sub-`2¹⁹²` 3-smooth completion, or any
divisibility-oracle variant without a new pre-registered cap and a
named author-construction story; the priced extensions above are
owner decisions, not continuations. No author contact, no shared
files, no commit by this seat.
