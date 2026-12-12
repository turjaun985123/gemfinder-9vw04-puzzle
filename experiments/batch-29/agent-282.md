# Agent 282 — Fragment algebra: checksum constraints

**Status: NOT SOLVED. Candidates checked locally: 0. Hits: 0
(cumulative 280 seats, unchanged). Checker written, NOT run locally
(workspace law); counts below are the pre-registered CI-pending bound.**
Checker: `tools/ci/check_282_alg.py` — stdlib only, deterministic,
synthetic/arithmetic only, counts/hits only, hard cap 20,000 checks,
12,560 checks asserted in-script. No real fragment, candidate, scalar
or WIF is generated or printed; no author contact; no shared edits.

Programme state at seat start: 280 agents ran (batches 21–28 read:
MITM solver ready but real run NO-GO, fragment census frozen at
F=169 / L=36, grey residual 9/9 null, generator closed
provenance-only, key-first and puzzle-first both strained, public
surface null, encoding zoo null-as-enumerated), hits 0. Seats 205/216
already priced placement gates and the checksum-tail cost. This seat
does not re-price; it asks what the checksum *algebraically is* as a
constraint on a fragment, and whether it can ever be spent as search
power rather than as a post-filter.

## Hypothesis

A claimed fragment of length `L` at placement `p` in the 52-char
compressed WIF is a constraint on the pair `(k, chk(k))`, not on `k`
alone. Claim: (i) the constraint splits cleanly into scalar bits and
checksum bits, with the checksum share determined only by the number
of trailing chars `s = 52 − p − L`; (ii) the checksum share is a
hash equation, non-separable in `k`, so it can filter candidates but
cannot shrink an EC/MITM search space below the free-checksum
superset seats 205/216 priced — the inflation of that superset is
exactly the unspent checksum; (iii) the one place checksum algebra
is exact and exploitable is the suffix, via CRT, and near-complete
strings, via error correction — neither of which the current census
(L ≤ 44, ≥8 chars missing) can use. If any of (i)–(iii) failed, a
tail placement or a checksum-first search would deserve re-pricing.

## Method

Exact integer decomposition as in 205/216, extended:

```
X = C0 + k·2^40 + chk,   C0 = 0x80·2^296 + 2^32,
chk = first32(SHA256(SHA256(0x80 ‖ k32 ‖ 0x01))),  0 ≤ chk < 2^32
```

Fragment value `r = floor(X / 58^s) mod 58^L`, `s = 52 − p − L`
trailing chars. Three analyses, no extraction: (1) digit-sensitivity
and constraint-bit accounting over all placements; (2) CRT split of
the suffix congruence `X ≡ r (mod 58^L)`, using `58^L = 2^L · 29^L`
with coprime factors; (3) random-oracle accounting for `chk(k)` as a
search constraint, plus erasure/substitution repair capacity.
`log2(58) = 5.857981`. Expected-match counts `λ ≈ 2^(256 − 5.858L)`
are labelled heuristic (digit uniformity away from the prefix gate),
never quoted as exact.

Checker (CI-pending, synthetic controls mandatory): digit-sensitivity
table (52 checks); inflation identity vs seat-216 `E` values at
`L=36, p=9..16` (8); 400 planted synthetic WIFs — free-checksum gate
at `p=10` and `p=16`, suffix CRT identity at `L=20`, Base58Check
validity and one-char tail-mutant invalidity (2,000); random clean
control fragments, 1,500 each at `(L,p) ∈ {(36,9),(36,10),(36,11),
(36,12),(36,13),(36,16),(44,8)}`, gate-pass counts vs 205/216 rates
(10,500). Total 12,560 ≤ 20,000 cap. Controls are the point: a gate
pass rate is only meaningful against the random-clean baseline, and
planted fragments must pass at 100% or the gate implementation is
wrong. Output is counts + `hits=0` only.

## Evidence

### 1. No digit is checksum-owned; sensitivity crosses at char 45/46

The full checksum range moves digit `i` by `2^32 / 58^(51−i)` digit
steps; a unit step in `k` moves it by 256× that. Log2 checksum span:
`i=44: −9.006` (0.00195 steps), `i=45: −3.148` (0.113 steps),
`i=46: +2.710` (6.55 steps), rising 5.858 per char to `i=51: +32`.
So chars ≤45 are scalar-determined up to a sub-digit checksum
perturbation (char 45 is the only genuinely mixed digit, matching
205), and chars 46–51 are digits the checksum can move by many
values — but their values still depend on `k` through
`floor(X/58^s)`. "Checksum-owned tail" (067/205 shorthand) is a
sensitivity statement, not an independence statement. Any algebra
that treats tail chars as a function of `chk` alone, or scalar chars
as a function of `k` alone at char 45, is wrong at exactly the
boundary placements `p=9,10` for `L=36`.

### 2. Constraint-bit budget: checksum share depends only on `s`

Nominal constraint of an `L`-fragment is `5.858L` bits on `(k, chk)`.
Expected true matches `λ ≈ 2^(256−5.858L)` regardless of placement
(away from prefix); the free-checksum superset measure `E` (216)
exceeds `λ` by the inflation factor, and at `L=36`:

| p | s | log2(E/λ) | max(0, 32 − 5.858s) |
|---:|---:|---:|---:|
| 9 | 7 | 0.000 | 0 |
| 10 | 6 | 0.153 | 0 |
| 11 | 5 | 2.917 | 2.710 |
| 12 | 4 | 8.572 | 8.568 |
| 13 | 3 | 14.426 | 14.426 |
| 14 | 2 | 20.284 | 20.284 |
| 15 | 1 | 26.142 | 26.142 |
| 16 | 0 | 32.000 | 32.000 |

Reading: a fragment ending `s` chars before the end constrains
`≈ clamp(32 − 5.858s, 0, 32)` checksum bits and the rest scalar
bits. Ending at or before char 45 (`s ≥ 6`) spends essentially no
checksum constraint — `chk` variation is absorbed by the trailing
digits — which is why the interior lane is ungated. Each trailing
char removed exposes 5.858 checksum bits until the full 32 at the
suffix, where the superset is inflated by exactly `2^32`: every
scalar can be made suffix-consistent by a suitable free `chk`, so
the checksum equation is carrying 32 of the fragment's constraint
bits and the scalar congruence only `5.858L − 32`. The small excess
at `s=5,6` (≤0.21 bit) is the `+58^s` term in 205's `W′`. This is
the algebraic content of 216's "checksum floor": it is not a pricing
artefact, it is the checksum bits themselves, unspendable in advance
(§4).

### 3. Gate pass is bimodal, and its meaning flips at L ≈ 45

The free-checksum gate (205) is necessary, not sufficient: it asks
for some `chk′ < 2^32`, not `chk(k)`. Conditional expected true
matches given a gate pass are `λ/g`. At `L=36` tail placements this
is astronomically large (`λ = 2^45.113`, `g ≤ 6.25%`), so a gate
pass essentially guarantees true matches exist (Poisson heuristic) —
the difficulty is purely finding the target among them by EC search.
At suffix `L=44`: `λ = 2^−1.75 ≈ 0.30`, `g = 2^−8`, so
`λ/g ≈ 76` — still bimodal: most claimed suffixes match no scalar,
the rare aligned one matches dozens. Crossover `λ = g` at suffix
`L ≈ 45.1`: only for `L ≥ 46` does a gate pass leave the checksum
equation genuinely selective (`λ/g < 1`), i.e. only there does
"checksum-consistent" start to certify a fragment rather than merely
align it. Consequence for census reading: gate-pass counts at
`L ≤ 44` (seats 218/228 territory) carry no signal beyond alignment,
exactly as controls will show; a future `L ≥ 46` extract would be
the first length at which checksum consistency itself is evidence.

### 4. Checksum bits cannot be spent before candidate generation

`chk(k)` is a 32-bit hash of the whole 34-byte payload. Knowing `b`
checksum bits (from a tail fragment, §2) is a `b`-bit hash-preimage
condition on `k`: it does not split over `k = k_lo + 2^m·k_hi`, does
not commute with the EC group law, and admits no baby/giant
decomposition. In random-oracle accounting, `q` hash evaluations
find a `k` satisfying a `b`-bit checksum condition with probability
`≈ q/2^b`, independent of any EC structure; conversely EC/MITM
candidate generation (201–210) produces scalars whose checksum bits
are then a free post-filter keeping `≈2^−b`. There is no third
option short of exploiting SHA-256 structure, for which there is no
evidence and no author-plausible story ("a little bit of
understanding with math", HINTS 2026-11-24, does not reach SHA-256
cryptanalysis). So 216's superset pricing is not an engineering
inefficiency to optimise away: the inflation factor of §2 is a lower
bound on what any fragment search must generate-and-filter, up to
the EC side's square-root. A "checksum-first" lane would pay `2^b`
hash evaluations to recover what the MITM filter gets for free.

### 5. Suffix CRT: the exact algebra, and its limit

Suffix fragment (`s=0`, length `L`): `r = X mod 58^L`, and
`58^L = 2^L · 29^L` with coprime factors, so the congruence splits:

- **Mod `2^L`, `L ≤ 32`:** `C0 ≡ 0` and `k·2^40 ≡ 0 (mod 2^L)`, so
  `r mod 2^L = chk mod 2^L` exactly. A suffix fragment reveals the
  low `L` checksum bits and, through this factor, zero scalar bits.
  The checker asserts this identity on planted synthetics at `L=20`.
- **Mod `2^L`, `32 < L ≤ 40`:** `r mod 2^L = 2^32 + chk` — the
  compression marker bit, a known constant; no new information.
  Scalar bits enter the 2-part only at `L > 40`, as
  `(k mod 2^(L−40))·2^40`.
- **Mod `29^L`:** `k·2^40 + chk ≡ r − C0 (mod 29^L)`, one coupled
  congruence worth `4.858L` bits — this is the AP structure seat 173
  exploits, and it is where all scalar information in a suffix lives.

Total: `5.858L = L` (pure checksum, 2-part) `+ 4.858L` (coupled,
29-part), consistent with §2 at `s=0` once `L > 32` saturates the
checksum share. The split also explains the residue classes
`R = 2^max(0,p−12)` (205): `58^(52−p)` has 2-adic valuation `52−p`,
so interval starts modulo `2^40` collapse to one class iff
`52 − p ≥ 40`. Nothing here manufactures a suffix fragment; it
certifies that if one is ever declared, its scalar content is
exactly the 29-part congruence and its checksum content is exactly
the low bits — no more can be extracted by algebra.

### 6. Error correction: powerful, and unusable at census lengths

Base58Check is an error-detecting code with 32 checksum bits. A
claimed full 52-char string with `e` erased scalar-zone positions
has `58^e` completions and expected false checksum-valid survivors
`≈ 58^e / 2^32`: `e=3 → 4.5×10^−5`, `e=5 → 0.15`, `e=6 → 8.9`,
`e=7 → 514`. A single substitution error has `52×57 = 2,964`
neighbours, expected false survivors `≈ 6.9×10^−7` — checksum plus
neighbour enumeration repairs it uniquely with high probability
(checker: tail mutants of synthetic valid WIFs must all fail). But
identification is not search: enumerating `58^6` completions is
itself infeasible naively, erasures in chars 46–51 are trivially
recomputed from the scalar prefix while erasures in the scalar zone
are hash inversion (§4), and the programme holds no near-complete
string — census fragments are `L ≤ 44`, ≥8 chars missing, where
expected false survivors exceed `58^8/2^32 ≈ 3.0×10^4` before the EC
oracle and the completion space is the MITM problem already priced.
Checksum repair becomes relevant only if a future extract reaches
`L ≥ 46` (§3) or a full claimed WIF with ≤5 doubtful positions
appears from the public surface (batch 27: none has).

### 7. What this does not do

No fragment is supplied, validated, or ranked; gate rates apply to
controls equally (checker §4 is pre-registered to prove the
implementation against them, not to find signal). The token `9vw04`
remains Base58-impossible literally (`0` ∉ alphabet, PUZZLE.md), so
no checksum constraint can be hung on it without a declared
transformation — that is seat 287's prefix/suffix algebra, not
assumed here. Uncompressed-WIF algebra (51 chars, different `C0`)
is likewise not assumed: the prize address is P2WPKH with exposed
compressed pubkey, so compressed WIF is the only form whose checksum
the oracle in `tools/verify.py` validates.

## Candidates checked

0 locally; 0 real candidates in the checker. CI-pending: 12,560
synthetic/arithmetic checks (2,000 planted-synthetic + 10,500
random-clean controls + 60 arithmetic, per Method), cap 20,000,
counts/hits only.

## Hits

0. Puzzle remains NOT SOLVED. A CI hit is impossible by construction
(no oracle contact); a checker failure would falsify §1/§2/§5
identities or the gate implementation, and must be read that way.

## Verdict

Checksum constraints on fragments are fully accounted and offer no
new search power at census lengths: the checksum share of a
fragment's constraint is `clamp(32 − 5.858s, 0, 32)` bits (§2), it
is non-separable hash equation that can only post-filter (§4), the
free-checksum superset inflation priced by 205/216 is exactly those
unspent bits and is a floor, not an inefficiency, and gate passes at
`L ≤ 44` certify alignment only, with checksum consistency becoming
evidence first at `L ≥ 46` (§3). The exact suffix algebra is the CRT
split — low checksum bits in the 2-part, all scalar content in the
29-part congruence (§5) — and checksum error correction is real but
needs a near-complete string the programme does not hold (§6).

## Next step

Coordinator: (1) wire `check_282_alg.py` into batch-29 CI and read
counts only — planted 400/400 on every leg and control gate counts
inside pre-registered bounds confirm the algebra; any planted miss
is an implementation bug, not a puzzle result. (2) Quote §2's
inflation identity, not raw superset measure, when explaining tail
pricing to the owner; do not commission a checksum-first or
tail-placement search on the hope of spending checksum bits early.
(3) If any future extract reaches `L ≥ 46` or a full claimed WIF
with ≤5 doubtful positions surfaces, re-open §3/§6 immediately —
that is the first regime where checksum consistency is itself
evidence and repair is decisive. Interior `L=36, p=2..9` MITM
(210/220) is unchanged and remains the cheapest decisive test.
