# Agent 017 — Token twice: repeated-substring constraint maths

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
No grind, build, or test was run; this seat is exact combinatorics only.

## Hypothesis

The 2025-01-02 author example

```text
******9vw04********************9vw04
```

(36 chars: 6 stars, token, 20 stars, token) with "All 5 of these
numbers and letters appear 2 times in the private key example" is a
constraint on the WIF that, alone or with the grid, shrinks the search
space enough for the author's other hints (grind / BSGS / rainbow
table) to become feasible. This seat measures exactly how much
shrinkage each reading of that sentence buys.

## Method

Two models, kept separate because conflating them is the usual error:

1. **Uniform-string model (exact):** strings of length `n = 52` over an
   alphabet of size `sigma = 58` (Base58), each position independent
   uniform. All probabilities below are exact in this model (closed
   form or exact automaton/inclusion–exclusion count).
2. **Key model (heuristic):** a real compressed WIF is the Base58Check
   encoding of `0x80 || 32-byte key || 0x01 || 4-byte checksum`
   (38 bytes). It is *not* a uniform 52-char string: `52*log2(58) =
   304.62` bits of string space vs 256 bits of key, the first char is
   essentially fixed (`K`/`L`), and the checksum ties the tail to the
   key. For interior-position constraints the uniform model is a good
   approximation, so the expected number of keys satisfying a
   constraint of string-probability `P` is estimated as
   `2^256 * P`, i.e. remaining entropy `256 + log2(P)` bits. This is
   an expectation heuristic, not an exact count of valid WIFs.

**Literal reading first:** Base58 excludes `0` (and `O`, `I`, `l`).
The token `9vw04` contains `0`, so a literal occurrence in a WIF has
probability **exactly 0**, under every interpretation. All numbers
below are therefore for a *counterfactual valid token* — equivalently
for any bijective relabelling of the alphabet, which preserves every
count. The cheapest such relabelling is `0 -> o` (lowercase `o` *is*
Base58; uppercase `O` is not), giving the valid string `9vwo4`. Any
mirror/case/shift transform that is a bijection on the alphabet has
identical combinatorics; a non-injective transform would need its own
count.

## Evidence

### 1. A given 5-char substring twice in 52 chars (sigma = 58)

The token's 5 chars are all distinct, so it has no self-overlap:
occurrences cannot overlap, and two occurrences have start positions
separated by at least 5. There are `52 - 5 + 1 = 48` possible starts.

- Expected occurrences: `lambda = 48 / 58^5 = 48 / 656,356,768
  = 7.3131e-8`.
- At least one occurrence (inclusion–exclusion; the pair term is the
  first correction):

  ```text
  P(>=1) = 48/58^5 - 946/58^10 + ... = 7.313095e-8   (1 in 13,674,101)
  ```

- Pairs of non-overlapping starts: separations `d = 5..47` give
  `43 + 42 + ... + 1 = 946` start pairs. Hence

  ```text
  P(>=2 occurrences) = 946 / 58^10 - (triple correction)
                     = 2.195893e-15                  (1 in 4.554e14)
  ```

  The triple-occurrence correction is bounded by
  `C(48,3)/58^15`, a relative error under `2.8e-8`, so the pair term
  is exact to every digit shown (confirmed by exact automaton DP over
  the pattern-matching states, occurrences capped at 2).
  Information content: `-log2(P) = 48.69` bits. Note this is exactly
  the fixed-position value `10*log2(58) = 58.58` bits minus
  `log2(946) = 9.89` bits for not knowing where the two copies sit.

### 2. Each of 5 given chars exactly twice in 52 chars (sigma = 58)

Choose positions for the 5 pairs; the remaining 42 chars must avoid
all 5 specified chars:

```text
count = 52! / (2!^5 * 42!) * 53^42
      = 1,793,990,746,548,000 * 53^42
P     = count / 58^52 = 9.443893e-5                  (1 in 10,589)
```

Information content: only `-log2(P) = 13.37` bits. Variants:

| Event (52 chars, sigma=58) | P | 1 in | Info (bits) |
|---|---|---|---|
| Substring occurs >= 1 time | 7.313095e-8 | 13,674,101 | 23.70 |
| Substring occurs >= 2 times | 2.195893e-15 | 4.554e14 | 48.69 |
| Each of 5 chars >= 1 time | 6.922851e-2 | 14.4 | 3.85 |
| Each of 5 chars >= 2 times | 3.763584e-4 | 2,657 | 11.38 |
| Each of 5 chars exactly 2 times | 9.443893e-5 | 10,589 | 13.37 |

(`>=2 each` is the exact multinomial sum over counts `c_i >= 2`,
`sum c_i <= 52`, remainder drawn from the other 53 symbols;
`>=1 each` is inclusion–exclusion `sum_k (-1)^k C(5,k) (58-k)^52 / 58^52`.)

The wording "all 5 ... appear 2 times" most naturally reads as
*exactly twice each*; the example additionally shows the two copies
as contiguous blocks, but the stars could in principle hide further
copies of the chars, so the example alone does not prove "exactly".

### 3. Entropy remaining under the three interpretations

| Interpretation | Constraint | Info (bits) | Remaining key entropy* | Optimistic BSGS cost† |
|---|---|---|---|---|
| (a) Substring twice **at mask positions** 7–11 and 32–36 of a 52-char WIF | 10 chars fixed, 42 free | 58.58 | **197.42 bits** | 2^98.7 |
| (a′) Substring twice **anywhere** (positions unknown) | §1 | 48.69 | **207.31 bits** | 2^103.7 |
| (b) Each char **exactly twice anywhere** | §2 | 13.37 | **242.63 bits** | 2^121.3 |
| (b′) Each char at least twice anywhere | §2 | 11.38 | 244.62 bits | 2^122.3 |
| (c) **Literal 36-char skeleton**, 26 stars are the only unknowns, secret derived from that string | 26 free chars | — | **152.31 bits** if stars are Base58 (`26*log2(58)`); 154.81 if alphanumeric (`26*log2(62)`) | 2^76.2 |
| Literal `9vw04` in a real WIF | contains `0` | — | **0 valid WIFs, exactly** | — |

\* `256 - info`, the heuristic expected log2 count of satisfying keys.
† `sqrt(remaining set)` — see feasibility caveats; this is an
optimistic benchmark, not an available algorithm.

Notes on (c): 36 chars cannot *be* a WIF (51/52 chars), and the token
is not Base58, so the literal skeleton has zero valid WIFs. It only
has content if the 36-char string is a pre-image/seed from which the
key is derived, or if it is a truncated/redacted view. If it were the
first 36 chars of a 52-char WIF (16 chars omitted), free chars =
26 + 16 = 42 and it collapses to case (a). If the stars are mere
redaction (counts not literal), it collapses to case (a′).

### 4. Feasibility: grind / BSGS / rainbow

- **Remaining entropy is not enumeration cost.** A constraint only
  helps a grind if satisfying candidates can be *generated*
  constructively. Case (a) generates `58^42 = 2^246.0` strings and
  filters by prefix+checksum (only ~`2^-48.6` pass) — worse than the
  `2^197.4` set size suggests. Cases (a′)/(b) generate
  `946 * 58^42 = 2^255.9` / `2^291.2` strings respectively, so
  filtering all `2^256` keys is no worse. Only case (c), where the
  skeleton *is* the secret, enumerates at its entropy: `2^152.3`.
- **Grind:** even granting a constructive generator at the set size
  and a generous `10^12` candidates/sec, expected times are
  `10^39.9` years for (a), `10^42.9` for (a′), `10^53.5` for (b),
  `10^26.4` for (c). At `10^18`/sec subtract 6 from each exponent.
  All are dead.
- **BSGS:** baby-step giant-step (and Pollard kangaroo) solve the
  discrete log in `sqrt(N)` only when the key is known to lie in an
  *interval* of length `N` (or a set with equivalent additive
  structure). A fixed-substring / char-count constraint is a union of
  astronomically many tiny intervals, not one interval, so `sqrt(N)`
  is not directly available. Even if it were, the optimistic costs
  above (2^76.2 to 2^121.3 operations, and for BSGS that many stored
  entries — 2^76.2 entries at 32 bytes each is ~2.7e24 bytes) are
  infeasible. BSGS becomes interesting only at remaining entropy
  ≲ 80 bits (2^40 work).
- **Rainbow / Hellman TMTO:** a rainbow table does not reduce total
  work for one target; precomputation must still cover the candidate
  set (order `N` chain steps), trading storage against online time
  (classic Hellman: `T * M^2 ~ N^2`). It rescues nothing at
  `N >= 2^152` unless a table for exactly this structured space
  already exists, which for a bespoke constraint it does not.
- **Gap to feasible:** to reach BSGS range (≲80 bits remaining) the
  rest of the puzzle must supply a further ~117 bits beyond (a),
  ~127 bits beyond (a′), ~163 bits beyond (b), or ~72 bits beyond
  (c). To reach grind range (≲50 bits) add ~30 bits to each. The
  token-twice constraint, in its strongest reading, is at most a
  58.6-bit contribution — necessary-feeling, nowhere near sufficient.
  This quantitatively supports the author's BSGS/rainbow/grind hints
  pointing at some *other*, much stronger structure (a reduced key
  interval or a low-entropy derivation) that the grid presumably
  encodes, with the token as a marker/validator rather than the lock.

### 5. Value as a filter

Where the constraint does earn its keep: validating candidates from
some other generator. False-positive rates for a random WIF are
`1/10,589` for (b), `1/4.554e14` for (a′), and `1/58^10 =
2.32e-18` for (a) with known positions and known transform. If
another seat produces a candidate stream of size `S`, expected
survivors are `S * P`; (a)/(a′) can certify a hit from an enormous
stream, (b) only thins it by ~13 bits.

## Verdict

**Dead as a standalone solve path; live as a validator.** Literally,
`9vw04` cannot occur in a WIF at all (`0` ∉ Base58), so some
transform (cheapest: `0 -> o`) or non-literal reading is mandatory.
Under any bijective transform, the strongest reading (substring twice
at the mask positions) removes only 58.58 bits, leaving ~197.4 bits —
grind, BSGS, and rainbow are all infeasible by 70+ orders of
magnitude, and BSGS/rainbow do not even apply to this constraint
geometry without an interval structure. The "each char twice" reading
removes only 13.37 bits. Even the literal-skeleton-as-secret reading
leaves 152.3 bits. The token's real role must be marking/validating a
structure supplied elsewhere (grid), not shrinking the space itself.

## Next

- Other batch-02 seats: pin the transform (`0 -> o`? case/mirror?)
  and whether star counts/positions are literal; the maths above is
  transform-invariant for any bijection, so only non-injective
  transforms need a recount.
- Whoever models the grid (batches 06–08): the target is now
  quantified — the grid must contribute ≳117 further bits (with (a))
  before BSGS, or ≳147 bits before grind, is even discussable; a
  claimed structure contributing less is not a solve path.
- If a candidate generator appears, apply (a)/(a′) as the acceptance
  filter before the pubkey oracle; do not spend grind budget
  enumerating the constraint set itself.

Candidates checked: 0. Hits: 0.
