# Agent 179 — BSGS on negated/related points; x-only match implications

**Analysis checked 0. CI census pre-registered below: 19,500 relation
checks, cap 20,000, hits pending CI. NOT SOLVED** (programme 170/200,
hits 0, entering batch 18). Script: `tools/ci/check_179_shanks.py`,
not run locally (CI-only law).

## Verdict up front

Negation and the GLV endomorphism are real, free, and nearly useless
here. Bankable gain: **factor √2 in BSGS time** (x-only baby steps),
equivalently **+1 bit of interval width** at fixed cost. Generous
ceiling if GLV equivalence classes applied to an interval (they do
not, automatically): factor √6 in time, +2.585 bits of width. The
missing interval is **≥117.3 bits of constraint** even to the
pre-registered run threshold (agent-099). Related-point tricks close
at most ~2% of that gap. They change no GO/NO-GO verdict; seat 180
should bank at most the 1 negation bit and not the GLV bits.

One genuine audit finding: the programme harness already matches
x-only but **silently discards a negated-key match** (§5). That is a
solve in disguise being counted as hits 0. Fix the reporting before
any mirror/related lane is claimed searched.

## 1. The related points, exactly

Target `P = dG`, compressed pubkey `039d7ce8…3475b`: x known, y odd.
Related points with algebraically known scalars:

| Point | Scalar | x | y parity / prefix |
|---|---|---|---|
| `P` | `d` | `x` | odd / `03` |
| `−P` | `n−d` | `x` | even / `02` |
| `λP = φ(P)` | `λd` | `βx` | odd / `03` |
| `λ²P` | `λ²d` | `β²x` | odd / `03` |
| `−λP, −λ²P` | `−λd, −λ²d` | `βx, β²x` | even / `02` |

`φ(x,y) = (βx, y)` is secp256k1's GLV endomorphism: `β³ = 1 mod p`,
`λ³ = 1 mod n`, `φ(P) = λP`. The orbit `{±λᵏP}` has exactly 6
points and 3 x-values: orbit size < 6 would need `(λ±1)d ≡ 0` or
`2d ≡ 0 mod n`, impossible for `d ≠ 0` in prime order. Agent-154's
"mirror key dead by construction" is the `−P` row: a candidate equal
to `n−d` has prefix `02 ≠ 03`, so it is not the target key — but
finding it *is* finding `d` (negate once). Dead as a candidate,
alive as a relation. Same for every orbit row.

**Parity/prefix accounting.** Given x, the two roots `±y` have
opposite parity (p odd), so prefix `03` is a deterministic function
of x plus a sign choice: it carries **zero bits about the
equivalence class** `{±d}` and exactly 1 bit resolving sign inside
it. `φ` preserves y, so prefix does not distinguish `P, λP, λ²P`
(all `03`) from each other, only from their negations. The P2WPKH
address hashes the compressed pubkey, so `−P` is a different
address; an x-only hit is not an address hit, but converts to one
by negation. No vanity/parity shortcut exists beyond this.

## 2. What x-only matching buys, by regime

The recurring error is "factor 2". Factor 2 in *space* is 1 bit of
width and only **0.5 bit (√2) in square-root time**. Keep the three
regimes separate:

**(a) Enumeration / hash lanes.** Checking a candidate point against
the x-orbit `{x, βx, β²x}` instead of the full pubkey tests 6 scalars
`{±λᵏs}` per candidate for ~free: hit probability per uniform
candidate `6/(n−1) ≈ 2^-253.4` vs `2^-256`. Gain **factor 6 =
2.585 bits of coverage** (negation alone: factor 2, 1 bit). Caveat
that kills most of it here: this only helps if the *related* scalar
is what the mechanism produces. If `d` is structured (token in WIF),
`λd` and `n−d` are unstructured, so a structured lane gains nothing
plausible from orbit checking — a relation hit there would refute
the structure hypothesis, not confirm it. Orbit checking is worth
adding to uniform/hash lanes and to reporting (§5), not as search
power for grey-map lanes.

**(b) Interval BSGS — the bankable √2.** Known interval width `W`
(e.g. a WIF-prefix fragment, agent-138: `W = 2^53.728`). Ordinary
BSGS: `2√W` ops. X-only: baby table stores `x(jG)`, `j = 0..m−1`,
which covers both `±j` — a contiguous block `[−m+1, m−1]` — so giant
steps of size `2m` tile the interval. Total `m + W/(2m)`, optimised
`m = √(W/2)`, total **`√(2W)`**: factor √2 saved, baby table halved.
Sign is resolved at collision by full-point comparison. On
agent-138's fragment: `2^27.864 → 2^27.364` ops, table
`2^26.864 → 2^26.364` entries. Already trivial; gain immaterial
there, and exactly 1 bit of width anywhere.

**(c) Unrestricted DLP / Pollard rho — √6, conditional.** With no
interval, BSGS/rho cost `~2^128`. Equivalence-class rho under
`{±λᵏ}` searches `n/6` classes: `2^126.71`, factor √6 = 1.292 bits
of time (negation alone `2^127.5`). This is textbook for rho, with
fruitless-cycle and distinguished-point constants eating part of it.
It does **not** transfer automatically to interval BSGS/kangaroo:
the baby orbit set `{±λᵏj}` is three scaled intervals, not a
contiguous block, so it does not tile `[0, W]` under arithmetic
giant steps. Kangaroo-with-negation variants exist but are
implementation-specific; do not bank them in a pre-registered
checklist. Bankable interval gain remains (b)'s √2.

**(d) Two-sided / symmetric prior — factor 2 coverage, not time.**
If the prior were `d ∈ [−W/2, W/2]` or "interval or its negation"
(sign unknown), one x-only run covers both sides: factor 2 coverage
at equal cost. Not our case: prefix `03` already fixes the sign,
and every derived interval in this programme (WIF prefix) is
one-sided. The negation of a prefix interval is a different,
unstructured interval nobody has evidence for.

**(e) `P + small` relations.** If `d = s + t` with `s` a candidate
and `t` in a known set `T` (seat 178's grid scalars), checking
`x(sG)` against the orbit of `P − tG` tests `d − t = ±λᵏs`:
`6|T|` relations per candidate. Equivalently `Q = P − sG` is an
interval problem of width `|T|` and regime (b) applies. The factor
6 is relation-count only; the structured-`s` caveat of (a) applies
to the `λᵏ` forms. Small-`t` alone is just interval width
`log2|T|` bits of constraint — it must still be supplied by a
mechanism, which is the whole missing piece.

## 3. Exact bit accounting vs the missing interval

Agent-099 thresholds: run at residual width `≤ 2^90`, kangaroo
`≤ 2^80`, classic BSGS `≤ 2^64`; i.e. contiguous constraint
`≥ 166 / 176 / 192` bits. Best supplied constraint, token twice in
WIF: 48.7 bits, residual `2^207.3`.

| Threshold | Constraint needed | Missing vs token | After bankable −1 bit (neg) | After generous −2.585 bits (GLV) |
|---|---|---|---|---|
| Run `2^90` | 166 | 117.3 | 116.3 | 114.7 |
| Kangaroo `2^80` | 176 | 127.3 | 126.3 | 124.7 |
| Classic `2^64` | 192 | 143.3 | 142.3 | 140.7 |

Related points move the requirement by 1–2.585 bits against a
≥117-bit hole. **No threshold flips. BSGS remains NO-GO** until a
mechanism supplies an interval; if one ever does, x-only baby steps
are a free √2 and should simply be in the solver.

## 4. Pre-registered CI census (cap 20,000)

`tools/ci/check_179_shanks.py`, counts only, no scalars printed.
No memorised GLV constants: `β`, `λ` are derived as cube roots of
unity mod p / mod n, and `λP = (βx, y)`, `λ²P = (β²x, y)` are
asserted on the target point itself; orbit asserted 6 points / 3
x-values, prefixes `03` for `λᵏP`, `02` for negations.

- **Lane B** (`s = 1..2500`, 15,000 relations): `x(sG)` in x-orbit
  ⟺ `d = ±λᵏs`. Plus y-parity census of `sG` (expect ≈1250 odd,
  sd 25 — prefix as 1-bit sign selector, measured) and orbit-x
  collision census over 7,500 orbit x-values (a collision ⟺
  `λᵏs = ±s'`, small; expect 0 — this verifies the factor-6
  coverage is not eroded by collisions at census scale).
- **Lane C** (`t = 1..750`, 4,500 relations): `x(P − tG)` in x-orbit
  ⟺ `(1 ∓ λᵏ)d = t`, the `P + small` relation forms of §2(e)
  including `2d = t` (`k=0`, negated).

Total **19,500 relation checks ≤ cap 20,000**; 3,250 point checks.
Expected hits `19500/2^256 ≈ 0`: this is machinery proof (orbit
matching, GLV pairing, parity split), not search progress, and a
null result refutes only these small-relation families. A hit
prints bare `RELATION_HIT` + count, exit 2, never the `s`/`t`.

## 5. Harness audit finding (for coordinator / seat 180)

`tools/ci/harness.py` matches candidates x-only
(`x_matches`), then confirms full-pubkey parity before counting a
hit. A candidate equal to `n−d` therefore fires the x-match, fails
parity, and is silently counted as checked/hits 0 — despite being a
complete solve after one negation. Probability in past lanes was
negligible, but mirror/related lanes (batch 16, this seat) are
exactly where a negated relation is the designed outcome. Fix,
outside my write scope: report x-match-without-parity as a bare
`RELATION_HIT` count with exit 2 (same discipline as `HIT`), and
optionally match the 3-value x-orbit in hash lanes (§2a). Until
then, "mirror lane searched, hits 0" claims have a reporting hole
at precisely the relation they were hunting.

## 6. Bottom line for seat 180

- Bank: x-only BSGS √2 / +1 bit width. Do not bank GLV interval
  gains; √6 is unrestricted-rho only, conditional on constants.
- Prefix `03`: sign selector inside `{±d}`, zero bits on the class;
  `λᵏP` share `03`, negations are `02` (agent-154 consistent).
- Enumeration orbit-checking: factor 6 coverage on uniform lanes,
  ~nothing on structured lanes; still add it for reporting (§5).
- Missing interval after all related-point gains: **≥114.7 bits**
  (generous) / **≥116.3 bits** (bankable) to the run threshold.
  Shanks verdict unchanged: NO-GO without a mechanism-supplied
  interval; related points are solver polish, not a mechanism.
