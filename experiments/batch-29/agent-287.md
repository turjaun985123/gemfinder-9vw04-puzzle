# Agent 287 — WIF prefix/suffix constraint algebra

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No local run; synthetic/arithmetic verifier
`tools/ci/check_287_alg.py` (cap 20,000 synthetic checks, counts
only, no candidates printed — CI is the judge). Programme state at
seat start: 280 agents ran, hits 0; MITM fragment solver ready but
real run NO-GO, grey/fragment census frozen, encodings closed as
enumerated (batch-28). Sources read: README, PUZZLE, HINTS,
ROSTER3, batch 21–28 READMEs; seat 205 (36-char placement audit,
interval geometry reused), `tools/verify.py` (oracle semantics).

## Hypothesis

End-anchored knowledge of the WIF — a claimed prefix of `a` chars,
a claimed suffix of `b` chars, or both — is sometimes treated as
interchangeable with a contiguous interior fragment of the same
total length. Claim: it is not. Prefix and suffix each pay a fixed
tax before their per-char rate starts, the taxes differ by
23.385 bits, and a split prefix+suffix claim pays **both** taxes,
making it strictly worse than the same number of contiguous
interior chars (seat 205: no tax, 5.857981 bits/char on average).
The algebra below prices every end-anchored claim exactly, gives
its attainability gate, and states where the pricing breaks.

## Method

Compressed WIF as in 205: integer `X = C0 + k·2^40 + chk`,
`C0 = 0x80·2^296 + 2^32`, `1 ≤ k < n`, `0 ≤ chk < 2^32`, 52
Base58 chars, `log2(58) = 5.857981`. Prefix = interval condition
on `X`; suffix = congruence condition on `X mod 58^b` with `chk`
free (superset) unless stated. No extraction, candidate, or oracle
contact; the verifier uses synthetic `(k, chk)` pairs and uniform
random strings as positive/negative controls.

## Evidence

### 1. Prefix: tax 8.615 bits, constant 0.255% gate

An attainable `a`-char prefix (`a ≥ 2`) confines `k` to one
interval of width `58^(52−a)/2^40`, so its conditional
information is

```
I_pre(a) = 5.857981·a − 8.615 bits      (a = 2: 3.101, 3: 8.959,
                                          6: 26.533, 12: 61.681)
```

The first two chars together buy only 3.101 bits: char 0 is `K`
or `L` (both substantial shares of the key range — the verifier
asserts the attainable set is exactly `{K, L}`), and only ~9
two-char prefixes are attainable at all. The attainable fraction
of `a`-char strings is `2^296/58^52 = 2^−8.615 ≈ 0.255%`,
**constant for every `a ≥ 2`** (exact interval count in the
verifier for `a = 2,3,4,6,9,12`): the `X` range is a narrow slice
at the top of the 52-char space, so lengthening a claimed prefix
never makes the gate stricter — it only narrows the interval
once the gate passes. This is the `p=0` gate of seat 205,
generalised from 36 chars to any `a`. Domain: `a ≤ 45`; beyond
that the prefix reaches checksum-owned chars and the interval is
a superset needing the ~32-bit checksum filter, as in 205 §3.

### 2. Suffix: tax 32 bits, first five chars free of information

A claimed `b`-char suffix `v` requires
`C0 + k·2^40 + chk ≡ v (mod 58^b)` for some `chk ∈ [0, 2^32)`.
Since `58^5 < 2^32 < 58^6`, the checksum slack absorbs any suffix
of `b ≤ 5` chars completely: **zero information about `k`** in
the superset sense, however the chars were obtained. For
`b ≥ 6`:

```
I_suf(b) = 5.857981·b − 32 bits         (b = 6: 3.148, 7: 9.006,
                                          12: 38.296, 20: 85.160)
```

Structurally, dividing the congruence by `2^b` (valid for
`b ≤ 40`, since `gcd(2^40, 58^b) = 2^b`): `k` lies in
`R = 2^(32−b)` residue classes modulo `29^b` (for `6 ≤ b ≤ 32`),
fraction `R/29^b = 2^32/58^b` exactly. Unlike the prefix, the
superset gate is **100%** in this range: the image of `k ↦
C0 + k·2^40 (mod 58^b)` has spacing `2^b ≤ 2^32`, inside the
checksum slack, so every claimed suffix is superset-attainable —
a suffix claim can never be gate-killed, only searched. (For
`b > 32` spacing exceeds slack and a gate `≈2^(32−b)` appears;
for `b > 40` the gcd regime changes. Neither is priced here;
no plausible claim reaches them.) The 32-bit tax is exactly the
checksum slack of 205's tail analysis, isolated: it is paid
once, however long the suffix.

### 3. Prefix beats suffix by 23.385 bits; split pays both taxes

For equal length `a = b ≥ 6`, `I_pre − I_suf = 32 − 8.615 =
23.385 bits` — a suffix claim needs ~4 extra chars to match a
prefix claim. Joint disjoint prefix+suffix (`a + b ≤ 52`,
prefix interval much wider than `58^b` so the two conditions are
independent) has superset measure and generic MITM cost
(205 convention, baby table shared across the `R` AP classes):

```
log2 M_sup = 256 − I_pre(a) − I_suf(b),   cost ≈ 1 + ½·log2 M_sup
(a,b) = (6,6): 226.319 / 114.160    (12,12): 156.023 / 79.012
        (6,20) and (20,6): 144.307 / 73.154  (equal: taxes, not
                                               split, decide)
```

The comparison that matters: 12 known chars as all-prefix give
61.681 bits, all-suffix 38.296, split 6+6 only 29.681 — worse
than either end alone, because both taxes are paid — while 12
contiguous interior chars give `12·5.857981 = 70.296` bits on
average with no tax (205). **End-anchored knowledge is the most
expensive way to know a WIF.** Any future extract claiming the
first and last chars (e.g. a reading that wraps the grid) must
be priced by this table, not by its char count; and the mask
example `******9vw04…9vw04` gains nothing from its token sitting
near the ends of the 36-char example — quite apart from `0`
being non-Base58, which kills the literal reading at any
placement (PUZZLE.md contradiction 1).

### 4. Uncompressed form and format bit

If the author's WIF were the 51-char uncompressed form
(`X = 0x80·2^288 + k·2^32 + chk`, same scalar, still a solve),
char 0 is forced to `5`, the prefix tax rises to 10.757 bits
(constant gate `2^−10.757 ≈ 0.058%`), and the suffix tax is
unchanged at 32. So the first char alone is a format test
(`K`/`L` vs `5`, ~1 bit), and every end-anchored price above
shifts by at most the 2.142-bit tax difference — no lane opens
or closes on format uncertainty.

### 5. Controls (verifier, CI-pending)

Positive: 2,000 synthetic `(k, chk)` pairs must satisfy their
own 6-char prefix interval and 8-char suffix congruence
`k·2^32 + (C0+chk−v)/256 ≡ 0 (mod 29^8)` exactly. Negative:
4,000 uniform 3-char prefixes must pass the attainability gate
at ≈0.255% (assert ≤40 passes, expect ~10); 4,000 uniform
6-char suffixes against one fixed synthetic base must pass at
`2^32/58^6 ≈ 11.3%` (assert 340–570, expect ~452). A gate pass
by a claimed string is therefore never signal by itself — the
rates above apply to controls equally (cf. 205 §4).

## Candidates checked

0. No extraction was generated, placed, gate-tested, or
oracle-checked; synthetic checks only, under the 20,000 cap
(10,000 control samples + table/gate rows).

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Prefix/suffix constraint algebra is closed-form: prefix tax
8.615 bits with a constant 0.255% attainability gate, suffix tax
32 bits with the first five chars information-free and no
superset gate for `b ≤ 32`, prefix ahead of equal-length suffix
by 23.385 bits, and split end-anchored claims paying both taxes
— strictly dominated by contiguous interior fragments of the
same length. Nothing here manufactures a fragment or reopens a
lane; it is a pricing rule for future claims.

## Next step

Coordinator: price any future end-anchored extract by §3 before
sizing a search (gate-test prefixes in O(1) interval arithmetic;
never gate-test suffixes `b ≤ 32` — they always pass); do not
commission a prefix+suffix lane in preference to the interior
fragment lane of 205/190. Seat 282 (checksum constraints) owns
the `chk`-determined filter that converts these superset
measures to true counts; this seat deliberately does not.
