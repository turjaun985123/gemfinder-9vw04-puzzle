# Agent 060 — Grey-map outputs scored vs WIF shape + `9vwo4` filter; CI set design

**Candidates checked: 0. Hits: 0. NOT SOLVED.** No oracle check was
run in this seat (per brief); this is scoring design + parameter-space
arithmetic only. Grey digits (agent 008):
`10219675314392290314` (20 digits, no `8`). Batch-06 siblings present
at final check: 051–059 (all nine siblings); their mechanisms are incorporated below.

## Hypothesis

The 2026-12-11 hint ("grey numbers … are a map. They tell you which
characters to take, and in what order") makes grey-map *outputs* the
thing to judge. Claim of this seat: a single pre-registered scoring
scheme — stage declaration, hard WIF-shape gates, the repaired-token
filter `9vwo4` (batch 02: `0->o` is the only one-glyph Base58-valid
repair), checksum-possibility by claimed length, and a multiplicity
correction — can rank every batch-06 mechanism's outputs without
post-hoc repair shopping, and bounds the CI candidate set before any
oracle check is spent.

## Method

Read `PUZZLE.md`, `HINTS.md`, `sources/gemfinderofx-2026-12-11.md`,
`data/grid.txt`, batch-01..05 READMEs, agents 008 (grey census), 017
(token maths), 050 (WIF prefix/checksum geometry), `tools/verify.py`
(oracle interface), and batch-06 siblings 051–059.
All numbers below are exact combinatorics or the cited seats'
arithmetic; no candidate was constructed or checked.

## Evidence

### 1. Stage declaration is mandatory — scores are only comparable within a stage

Every grey-map output must declare one stage before scoring:

| Stage | Meaning | Shape gates that apply |
|---|---|---|
| `L` literal | output *is* the claimed WIF string | all of §2 |
| `F` fragment | output is a claimed prefix/substring of the WIF | length/charset/prefix as far as claimed; checksum-possibility (§4) |
| `S` scalar | output determines a scalar/bytes; WIF is then *encoded* | scalar in `1<=k<n` only; encoded WIF passes shape by construction (0 evidence) |
| `H` hash | output is passphrase/preimage; scalar = hash of it | none on the string; token filter applies to the *derived* WIF |

Cross-stage score comparison is meaningless: a 20-char fragment is
not "worse" than a 52-char string, and a hash-lane passphrase must
not be penalised for lacking a `K`/`L` prefix. All sibling outputs
so far are stage `F`/`H` intermediates: 051 (18 same-row column
readouts, 20 chars, zero token bigrams — dead), 052 (24 spatial-
offset variants, 20/40 chars, no `VW` fragment), 053 (20/40-char
permutations, multiset-preserving), 054 (10/20-char coordinate
picks), 055 (138 variable-skip walks × 5 lengths, no token/Base58
signal — unsupported), 056 (20/40 mirror orders — only 2 distinct digit orders
exist), 057 (20-letter cycle/alphabet selections), 058
(20/40/60/80 digit-only strings), 059 (chained/repeated map —
collapses to period-≤3 attractors, second half of positions dead).
None is stage `L`; under this scheme that is a classification, not
a failure — but none may be *promoted* to `L` by padding/repair
chosen after seeing the output.

### 2. Hard gates for a literal (stage `L`) compressed WIF

Lexicographic, in order; failing a gate caps the score there (no
partial credit downstream):

1. **Length** exactly 52 (51 = uncompressed secondary lane, prefix
   `5`; the P2WPKH address implies compressed, so 51 is recorded
   but ranked below any 52).
2. **Charset** all chars in Base58
   (`123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz`);
   report invalid count by type (`0`/`O`/`I`/`l`/other). Any repair
   (`0->o`, `O->o`, case-fold, drop-invalid) is a *separate variant*
   counted in the multiplicity budget (§5), declared before scoring.
3. **Prefix** char 0 in {`K`,`L`} (K = bottom 44.07% of scalars,
   agent 050), and chars 0–1 in
   {`Kw`,`Kx`,`Ky`,`Kz`,`L1`,`L2`,`L3`,`L4`,`L5`}.
4. **Frame** Base58-decodes to 38 bytes `0x80 || k(32) || 0x01`.
5. **Checksum** last 4 bytes = double-SHA256 of the first 34.
   Exact pass/fail only: matching some tail chars is chance
   (chars 46–51 are checksum-owned, agent 050) and earns nothing.

Two structural facts make raw grid extractions almost never stage
`L`, and the scorer must encode them rather than rediscover them
per mechanism:

- **Alternation kills the token and the K-prefix.** Grid output
  alternates letter/digit. The token pattern `9vwo4` is
  digit-letter-letter-letter-digit, which aligns with *neither*
  alternating phase — substring occurrence in a raw alternating
  string is impossible even after case-fold + `0/O->o` repair.
  Likewise a raw alternating 52-char string can pass gate 3 only
  as `L1`–`L5` (letter slot `L`, digit slot 1–5); `Kw`–`Kz` need a
  lowercase second char the grid does not have, and a digit-first
  phase fails gate 3 immediately. Token substring / K-prefix
  therefore require a reordering, a letters-only/digits-only
  selection, or stage `S`/`H` encoding — each a declared variant.
- **Raw charset base rate is low.** A random grid pair is
  Base58-clean with probability ~(24/26)·0.9 ≈ 0.83 (letters `I`,`O`
  and digit `0` excluded), so a raw 52-char alternating string is
  fully clean only ~0.8% of the time, a raw 20-char string ~16%.
  Charset-cleanliness of a short fragment (e.g. 057's
  `cycle[d-1]`, 054's pair-`v` output) is therefore weak evidence
  and must be quoted against this base rate, not against 58^-n.

### 3. Token filter tiers (repaired token `9vwo4`)

Literal `9vw04` in a WIF has probability exactly 0 (`0` ∉ Base58);
all tiers are for `9vwo4`, or for a pre-declared raw-stage variant
(`9VW04`/`9VWO4` before repair — scored only in stage `F`, never
mixed with post-repair counts). Probabilities in a uniform 52-char
Base58 string (agent 017, exact):

| Tier | Event | P | Bits | Expected in N=18,000 | N=155,520 | N=3,763,200 |
|---|---|---|---|---|---|---|
| T2 | substring `9vwo4` ≥2× | 2.20e-15 | 48.7 | 4.0e-11 | 3.4e-10 | 8.3e-9 |
| T1 | substring ≥1× | 7.31e-8 | 23.7 | 0.0013 | 0.011 | 0.28 |
| C= | each of `9,v,w,o,4` exactly 2× | 9.44e-5 | 13.4 | 1.70 | 14.7 | 355 |
| C≥ | each at least 2× | 3.76e-4 | 11.4 | 6.8 | 58.5 | 1,416 |

Rules: take the *highest* applicable tier only (T2/T1/C are
dependent events — never add their bits). Note C= is attainable in
alternating output (3 letter chars ×2 = 6 letter slots, 2 digit
chars ×2 = 4 digit slots) while T1/T2 are not (§2). The author's
wording ("all 5 … appear 2 times", mask `6+5+20+5=36`) supports
C= as the literal reading and T2 as the strong reading; both are
kept, ranked T2 > T1 > C= > C≥.

### 4. Checksum possibility for fragments (stage `F`)

A claimed WIF *prefix* of length m is completable to a valid WIF
only if its scalar interval contains a valid key
(interval width ≈ 58^(52−m)/2^40 scalars, agent 050):

| m | 36 | 40 | 44 | 45 | 46 | 47 | 52 |
|---|---|---|---|---|---|---|---|
| expected completions | 2^53.7 | 2^30.3 | 2^6.9 | 2^1.0 | 2^-4.9 | 2^-10.7 | 2^-40.0 |

So: prefixes ≤44 chars are always completable (checksum imposes
nothing — no credit, no penalty); a 45-char prefix is a mild
filter; a ≥46-char claimed prefix is *usually impossible* and its
completability is itself a ~5–11-bit check; a full 52-char string
passing frame+checksum is a ~40-bit event against random
K/L-prefixed strings (2^256 valid / 9·58^50 with valid 2-char
prefix ≈ 2^-40.1) — **unless it was produced by encoding a scalar
(stage `S`/`H`), in which case it is guaranteed and worth 0 bits.**
The same construction-vs-emergence rule applies to the token:
a token inserted by the construction (056's 40+2×token length
arithmetic) scores 0; only an emergent token counts. Every
generated candidate must carry construction flags
(`token_inserted`, `checksum_constructed`, `prefix_forced`) and
flagged features are excluded from its score. A fragment with
m≤44 must never be oracle-checked via an arbitrarily chosen
completion — completions number ≥2^6.9 and picking one is
inventing ~all of the key.

### 5. Score tuple and multiplicity correction

Score is a tuple, compared lexicographically within a stage, not
a single sum (nested gates must not double-count: K/L ⊂ 2-char
prefix ⊂ frame ⊂ checksum is one chain, take the deepest gate):

```
(stage, deepest hard gate passed, token tier,
 emergence_bits − log2(N_variants_tried), −invalid_char_count,
 −|length − target_length|)
```

`emergence_bits` = bits of the highest *unflagged* emergent event
(token tier from §3, or checksum pass at stage `L`, whichever
chain applies — not both if one implies the other).
`N_variants_tried` is the total number of parameter tuples
generated in the sweep (§6), including repairs, controls excluded.
Consequences at the §6 core size (N=155,520, log2 N≈17.3): C=
(13.4 bits) is *expected ~15 times by chance* and can never alone
promote a mechanism; T1 (23.7 bits, net +6.4) is suggestive;
T2 (48.7 bits, net +31.4) is decisive. At the extended size
(N=3,763,200, log2 N≈21.8) even T1 is only net +1.9 bits —
one expected false T1 per ~4 extended sweeps. Any claim must
quote its net bits, not its raw tier.

### 6. Map-variant parameter space

Core pre-registered schema (each batch-06 mechanism must express
its variants as tuples in these axes; anything outside needs an
amendment *before* generation, not after scoring):

| Axis | Core values | n |
|---|---|---|
| sequence source | grey O, lavender N, blue M, blue G digit strings (controls incl.) | 4 |
| parse | single-digit index, single-digit step/skip, two-digit index, cumulative-sum index | 4 |
| target domain | 21 rows, 25 pair-cols, 26 letter cycle, 50 char-cols, 525 pairs | 5 |
| indexing base | 0-based (`d mod m`), 1-based (`(d−1) mod m`) | 2 |
| anchor | grid start, first source pair, each source pair (relative) | 3 |
| order | forward, reverse, mirror-append (fwd+rev) | 3 |
| take | letter, digit, pair | 3 |
| length completion | as-is, tile→36, tile→51, tile→52 | 4 |
| charset repair | none, glyph (`0/O->o`), case-fold+glyph | 3 |
| final lane | literal/fragment scoring, SHA256→scalar, SHA256d→scalar | 3 |

Core space = 4·4·5·2·3·3·3·4·3·3 = **155,520 tuples** (upper
bound; many are invalid or duplicate — dedupe by
`(stage, SHA256(candidate))` before counting N actually tried).
Grey-source-only subset = 38,880. Extended space (adding:
concatenated colour sources ×7/4, pair-reversed parse, domains
52/1050, no-wrap-drop base, end anchor, mirror-prepend,
reversed-pair take, tile→40, drop-invalid repair, direct-scalar
lane; axes 7·5·7·3·4·4·4·5·4·4) = **3,763,200 tuples** — shape-
scoring only, never oracle-checked wholesale (§5 shows why: at
that N even T1 is near chance).

Sibling families as subsets, with their own internal bounds:
051 same-row column = 18 declared outputs (unit × base × direction,
mirror readings coincide with from-right — dedupe, do not
double-count; `0=10` repair is a flagged variant); 052 spatial
offset = 18 pair-level + 6 char-level variants (strict vs wrap:
wrap is an invented parameter, flagged; strict variants losing
2–7 of 20 targets score on their actual length, not 20); 053
sort-permutation = 4 orderings (asc/desc × take/place) per
20-set — the 20,736 within-tie orderings are *excluded* unless a
tie-break rule is sourced; 054 coordinates = grouping (primary /
offset / reversed / whole-reversed) × reading family, tens/ones
and flat/pair index only (mod/scale rescues flagged as invented
parameters, +1 axis value each); 056 mirror = 2 digit orders ×
5 combine rules (concat-identical, concat-reversed,
reverse-concat, 2 interleaves); 057 ring selection = 11
single-digit schemes + 4 mod-26 pair schemes; 058 colour-target
= index (3 targets × 2 bases), sort (3 × 2), select-colour
(mod 3/4 × same-index/advancing × colour order — colour order
capped at 2 pre-registered orders, cycle order and alphabetical,
not all 6–24); 055 skip-walk = 138 named walks per length
(stream × orientation × advance rule × named start — all-starts
scans are a separate, larger N and must be counted as such, not
folded into the 138); 059 chaining/repetition = iteration count and
pool-change rule must be declared per pass (same-pool iteration
is information-destroying per 059, so chained variants beyond
2 passes need new-state justification, and tile→36/51/52 in the
core schema already covers plain repetition).

### 7. Pre-registered bounded CI candidate generation

For the implementing seat (not run here):

1. **Generation.** Each batch-06 mechanism family (seats 051–059)
   submits parameter tuples in the §6 schema, cap **2,000 generated
   strings per family**, ≤18,000 total, plus the core sweep
   shape-scored only. Deterministic: tuples sorted canonically,
   generation seeded/recorded, candidate strings never committed —
   log tuple, stage, construction flags, score tuple, and
   SHA256(candidate) only; gate-passers reported masked
   (first/last 4 chars) per 054.
2. **Controls.** Every grey-source tuple is also shape-scored with
   N/M/G digit sequences and with grey digits shuffled under a
   fixed recorded seed. A mechanism is interesting only if grey
   beats its own controls' score distribution after the §5
   correction; equal performance = generic, regardless of tier.
3. **Oracle budget.** Hard cap **20,000 deduped scalar checks**
   per CI run, spent in priority order: (a) stage-`L` valid WIFs
   with emergent T≥1; (b) other stage-`L` valid WIFs; (c)
   stage-`S`/`H` candidates whose derived WIF has emergent T2,
   then T1; (d) C= emergent; (e) grey-source stage-`H` in tuple
   order; (f) controls only if they pass the same gates as (a)–(d),
   labelled as controls. Token tier *prioritises* but does not
   veto within budget — the token reading may be wrong, and a
   bounded set is cheap to check whole. Truncation at the cap is
   reported explicitly (how many of which tier went unchecked);
   silent expansion past 20,000 or past a family cap invalidates
   the run's multiplicity accounting.
4. **Reporting.** Counts generated/deduped/checked per family and
   tier, score histogram vs controls, net bits of the best
   emergent event, hits 0 or hit-boolean only. On a hit: stop,
   report to owner privately, never print/commit the WIF
   (`tools/verify.py` rule). CI is the only judge (workspace law);
   nothing here was run locally.

## Candidates checked

0. No candidate was constructed, scored, or oracle-checked in this
seat; §7 is a design for a later CI seat.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Grey-map outputs can be judged without repair-shopping if stage,
gates, token tier, checksum-possibility, construction flags, and
multiplicity are all fixed in advance, as above. The discriminating
facts: raw alternating grid output cannot contain `9vwo4` or a
`K`-prefix at all; C= (each char twice) is chance-level at any
sweep ≥~10k variants and proves nothing alone; T1 is suggestive
only at core-sweep size; T2 or an emergent valid checksum at stage
`L` would be decisive. Core variant space is 155,520 tuples
(38,880 grey-only), extended 3,763,200 shape-only. All nine
siblings (051–059) produce stage-`F`
intermediates of length 10–80, none stage `L`, none with an
emergent token tier above isolated 2-char fragments — consistent
with the map needing a further declared stage (selection target
or hash/scalar lane) before WIF shape is even reachable.

## Next

- Integrator/CI seat: implement §7 exactly as pre-registered
  (schema tuples, 2,000/family cap, controls, 20,000 oracle cap,
  masked reporting);
  amend the schema in writing before generating anything outside §6.
- Selection-target seats: a mechanism that cannot state its stage
  and construction flags in §1/§4 terms is not yet scorable —
  send it back rather than scoring it leniently.
- If any family produces an emergent T1+ at core size or beats its
  colour controls after correction, that family — not the token
  tier alone — is the lead for batch 07.
