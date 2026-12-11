# Agent 138 — 36-char fragment as WIF prefix: BSGS union width recomputed with round-2 extractions

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Pure arithmetic and
census of already-declared round-2 extraction shapes; no candidate
generated, placed, completed, or oracle-checked, and no script run.

Sources: batch-05 (agent-050 WIF geometry, agent-046 rule via batch-05
README), batch-07 agent-067 (placement costs), batch-10 agent-096
(run plan, P1–P8, variant accounting P4), ROSTER2 batches 11–13
seats 101–130 (round-2 extraction shapes and declared counts).

## Hypothesis

Agent-067/096 priced a *single* attainable 36-char WIF prefix:
one interval `W = 2^53.728`, BSGS ≈ `2^27.864` group ops. Round 2
does not produce one extraction; it produces hundreds of shaped
strings. This seat recomputes the union: if `N` distinct round-2
36-char strings are each claimed as the WIF prefix, what is the
total union width, what does union-BSGS cost, and — the binding
constraint — how many of the round-2 strings can even pass the
prefix gates? Claim: compute is never the wall at round-2 scale;
structural eligibility and variant accounting kill the lane first.

## Method

Exact exponents from agent-050/067 (`log2(58) = 5.858`), union-BSGS
cost model `min_m (m + N·ceil(W/m))` with shared baby steps
(agent-050 §4, agent-067 §3), agent-096 thresholds and P4. Round-2
shapes taken from the seats' declared semantics only — batch-13 CI
was still pending in its README, so no distinct-string or gate-pass
count is claimed from CI; every `N` below is a declared-config upper
bound or a labelled scenario, never a measured census.

## Evidence

### 1. Single interval, restated exactly

Compressed WIF, fragment length `L = 36` at `p = 0`, unknown trailing
`s = 16` chars: encoded integer in `[v·58^16, (v+1)·58^16)`, scalar
interval width

```
W = 58^16 / 2^40 = 2^(16·5.858 − 40) = 2^53.728
```

conditional on attainability. Unconditional measure is
`M = 2^(256 − 36·5.858) = 2^45.113`; the ratio is the attainability
rate `2^−8.615 = 0.255%` of Base58 strings (agent-067 §1). Chars
0–1 must be one of `Kw Kx Ky Kz L1 L2 L3 L4 L5`; ~95.3% of two-char
gate passers are attainable. No checksum chars are touched
(36 ≤ 44), so this is clean interval structure — *if* a string
passes. Uncompressed-WIF alternative (51 chars, `5…`, batch-07:
carry both targets): `W = 58^15/2^32 = 2^55.870`, one extra union
member at most; it moves every exponent below by ≤0.5 and changes
no verdict.

### 2. Union over N claimed prefixes

Distinct prefixes give disjoint encoded-integer ranges, hence
disjoint scalar intervals (agent-096 P2 widening by 1 per side is
negligible). Union measure `M_N = N·W`, covering fraction
`N·2^−202.272` of scalar space. Shared-baby-step union-BSGS:
optimal table `m* = sqrt(N·W)`, cost `≈ 2·sqrt(N·W)`:

```
cost exponent  C(N) = 27.864 + 0.5·log2(N)
table exponent      = 26.864 + 0.5·log2(N)   entries (32 B/entry, agent-088/096)
```

This *improves* on agent-096 P4's naive `N ×` per-interval budget
(exponent `27.864 + log2(N)`) by a factor `sqrt(N)` — shared baby
steps are the correct price for a declared union. P4 still applies
evidentially (§4); it just overstates compute.

| N (distinct attainable prefixes) | union width `M_N` | BSGS cost | baby table |
|---|---|---|---|
| 1 (agent-067/096) | 2^53.728 | 2^27.864 | 2^26.864 entries, ~3.9 GB |
| 10 | 2^57.050 | 2^29.525 | 2^28.525, ~12 GB |
| 210 (round-2 eligible-config bound, §3) | 2^61.442 | 2^31.721 | 2^30.721, ~57 GB |
| 1,000 | 2^63.694 | 2^32.847 | 2^31.847, ~124 GB |
| 16,384 = 2^14 (far beyond round 2) | 2^67.728 | 2^34.864 | 2^33.864, ~500 GB |

Capping the table at the single-prefix size `m = 2^26.864` instead
trades RAM for giant steps: cost `≈ 2^(26.864 + log2 N)` (N=210 →
2^34.578), still trivial against agent-046. Cost-side limits:
`C(N) ≤ 45` (agent-096 run zone for unions) holds up to
`N ≈ 2^34.3`; the table wall binds first — `m ≤ 2^28` entries
(~8.6 GB) allows `N ≲ 5`, `m ≤ 2^32` (~137 GB) allows `N ≲ 1,240`.
**Compute verdict: any union round 2 could plausibly declare is
deep inside the GO zone. Width is not the problem.**

### 3. How many round-2 strings can even be prefixes? Almost none, structurally

This is where round 2 changes the picture — against the lane.

**Batches 11–12 (960-combo cross-product): zero natural 36-char
extracts.** Pool element × picks: grid-letters/post-text/alphabet/
digit-stream give 20 (digit granularity) or 10 (pair granularity)
chars; grid-pairs give 40 or 20. Transforms/mirror/order preserve
length. The only 36-char objects are E2 mask-frames
(head-6 + `9vw04` + middle-20 + `9vw04`), which are hash *preimages*,
not fragments — and as literal WIF prefixes they fail charset
deterministically: `9vw04` contains `0`, which is not Base58.
Repairing to `9vwo4`, truncating a 40-char pair extract to 36, or
tiling a 20-char extract to 36 are each new, unregistered variants
that must be counted as such (agent-096 P2/P4), not read back into
the cross-product.

**Batch 13 (scan semantics): 36-char extracts exist, but the
transform/take axes collapse against the prefix gates.** WIF char 0
∈ {K, L}, char 1 ∈ {w,x,y,z,1,2,3,4,5} (agent-050). Grid extracts
are uppercase-letter/digit streams, so:

- **T2/T3 (lowercase): dead.** Char 0 would be `k`/`l`/digit, never
  `K`/`L`.
- **T4 (O→0, swapcase): dead** on grid extracts — uppercase becomes
  lowercase, digits stay digits; char 0 ∈ {K,L} is unreachable.
  (Only post-text-pool extracts containing lowercase `k`/`l` could
  swapcase into the gate; seat 124 only, ≤8 configs.)
- **Letter-only takes (seats 121, 122, 126-C1, 129-S1/S3/S4): dead
  even at T1.** Char 1 is an uppercase letter, never in
  {w,x,y,z,1–5}.
- **Digit-only takes (123-digit, 126-C2, digit pool): dead.** Char 0
  is a digit.
- **Pair takes (letter+digit alternating): the only survivors, and
  only T1/M0.** Char 0 must be `L` (raw `K` needs char 1 ∈ {w,x,y,z},
  impossible for a digit), char 1 ∈ {1..5}. Mirror M1 reverses a
  36-char alternating string to digit-first: dead. Digit+letter
  contents (126-C4) are digit-first: dead.

Eligible-config upper bound, real family, before dedupe and before
charset/attainability gates: seat 123 pair-take 1; seat 124
pairs-pool × 4 skip modes = 4 (plus ≤8 post-text T1/T4 configs);
seat 125 pair-take 4 scans (if they reach 36); seat 126 C3 streams
4 orders × 3 traversals = 12; seat 129 S2 pair-take 189 start
configs (collapse census pending CI — distinct extracts will be far
fewer, and several seats regenerate the same scan prefixes, so
cross-seat duplicates must be removed before `N` means anything).
Seats 121/122/127/128 contribute 0 (letter-only, or no 36 length).
**Total ≲ 210 configs, realistically far fewer distinct strings.**

Then the gates proper: a pair-pattern string must additionally be
Base58-clean across all 36 chars (no `O`/`I` in 18 letter slots, no
`0` in 18 digit slots) and start `L[1-5]`. Order-of-magnitude under
uniform letter/digit assumptions: charset survival
≈ (24/26)^18 · (9/10)^18 ≈ 0.036, start gate given survival
≈ (1/24)·(5/9) ≈ 0.023, joint ≈ 8×10^−4 per config — **expected
gate passers from the whole round-2 eligible set ≈ 0.17**, i.e.
probably zero, and one passer would still need the control families
(M/G/N/shuffled, identical pipeline) to show separation before it
meant anything. This estimate is labelled rough (grid letter/digit
distributions are not uniform); the exact count is a counts-only CI
census (§5), not something this seat may run locally.

### 4. Variant accounting is the real threshold

For uniform Base58 strings the attainability rate is 0.255%, so
expected chance passers reach 1 at `N ≈ 392` claimed variants and
`P(≥1 passer) ≈ 22%` already at `N = 100`. A gate pass is strong
evidence only for a pre-registered handful of variants (agent-096
P4). Round 2's eligible set (≲210 configs, effective per-config
pass rate ~8×10^−4 for pair-pattern strings) sits below the
chance-passer flood line, so a *single* passer with clean controls
would be interesting — but the expected count is <1, meaning the
likeliest census outcome is an empty union: `N = 0`, no interval,
nothing to run. Note encoding offers are not intervals: E1/E3 hash
lanes over the same string add zero union members, and nested
lengths of one stream (20/36/52) are one mechanism, not three
(multiplicity rules already stated in seats 124/126/129).

### 5. What would make this lane live

Exactly one thing: a counts-only CI census over the ≲210 eligible
configs (and identical control families) reporting, per seat,
distinct 36-char strings → Base58-clean → `L[1-5]` start →
attainable, with duplicates removed across seats. No candidate
strings printed. If attainable `N ≥ 1` in `real` with controls at
0, agent-096's checklist applies mechanically: union width
`2^(53.728 + log2 N)`, cost `2^(27.864 + 0.5·log2 N)`, solver proof
and the real run on the owner PC only (P5–P8). If `N = 0` or
controls pass at the same rate, the prefix lane is dead for round-2
extractions and no BSGS budget should be spent on it.

## Candidates checked

0. No extraction was placed as a prefix, gate-tested, completed, or
oracle-checked by this seat; all counts above are declared-config
bounds and labelled probability estimates.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

**Union width recomputed: `M_N = N·2^53.728`, union-BSGS cost
`2^(27.864 + 0.5·log2 N)` with shared baby steps — cheaper than
agent-096 P4's naive `N×` budget, and inside the agent-046 GO zone
for any `N` round 2 could declare (even the ≲210-config eligible
bound prices at 2^31.721 ops, ~57 GB table, or 2^34.578 with a
capped table). But round-2 extractions almost cannot supply the
union: batches 11–12 produce no natural 36-char extract at all and
their E2 36-frames fail Base58 charset by construction (`0` in
`9vw04`); batch 13's 36-char strings are structurally gate-dead
except T1/M0 pair-takes starting `L[1-5]` with full Base58
cleanliness — ≲210 configs before dedupe, expected attainable
passers ≈0.17.** The lane is compute-trivial and
extraction-starved, exactly as agent-067/096 predicted; round 2
narrows, rather than widens, the set of strings that could ever
enter the union.

## Next step

Coordinator option, counts-only and CI-only: gate census of the
eligible pair-take configs (seats 123/124/125/126-C3/129-S2) plus
identical controls, distinct-string dedupe across seats, reporting
clean → `L[1-5]` → attainable counts. `N ≥ 1` real-only triggers
the agent-096 checklist; `N = 0` or control parity closes the
36-prefix lane for round 2. No BSGS run is justified before that
census exists.
