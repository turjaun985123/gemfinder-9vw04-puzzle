# Agent 187 — Solvability audit v2: the by-hand pipeline and its exact gap

Status: NOT SOLVED. Candidates checked by this seat: **0**. Hits: **0**.
No script, no candidate constructed or printed, no shared-file edit.
Sources: `PUZZLE.md`, `HINTS.md`, agents 091/099/100 (batch 10),
agent 137 (batch 14). Programme context per tasking: 180/200 seats,
hits 0.

## Question

The author said (2025-01-09) no software is needed, "just your Brian
and everything in the post" [sic], and also named baby-step giant-step
"very important" (2025-01-13), rainbow tables repeatedly (through
2026-12-08, with a chain diagram), "Grind" (2026-02-13), math help
where "ai can do it if you couldn't" (2026-11-24), and endorsed a
puzzle-tools site (2026-12-09). This seat either constructs an
explicit end-to-end by-hand pipeline with operation counts, or proves
the exact step where that is currently impossible and software (or an
author specification) becomes unavoidable, reconciling the
contradictions rather than papering over them.

## Verdict up front

**No unconditional by-hand pipeline can be constructed from the
published material today, and the obstruction is one named step, not
a general feeling of hardness.** The extraction function — pool,
per-digit selection semantics, output encoding (agent 099) — is
unspecified, and every mechanism specified exactly enough to test in
180 seats has missed. Everything before that step (transcription,
scanning, sorting, selecting) is hand-feasible in hours; everything
after it is either trivial (copy a 52-char WIF into a wallet) or
software by many orders of magnitude (hash search, BSGS, rainbow
chains, EC verification). The puzzle is therefore hand-solvable
*iff* the missing extraction rule deterministically yields the full
WIF or the full preimage; under every reading where a search step
does real work, "just your Brian" is false and, worse, the search
cannot even start, because BSGS has no interval and a rainbow table
has no target hash (agents 091/099). At most one hint cluster can be
literal; §5 assigns the literalness budget.

## 1. What "by hand" must mean to be testable

Three readings, only one coherent:

- **(A) Zero computation beyond reading.** Impossible end-to-end for
  any Bitcoin puzzle: importing/spending and even verifying a WIF
  checksum is software. This reading makes the author's claim false
  trivially and is not what a puzzle author means. Rejected as
  pedantry — but note it forces a scope distinction used below:
  *discovery* (deriving the string) vs *custody/verification*
  (wallet import, checksum, address derivation). "No software" can
  only sensibly govern discovery.
- **(B) No search software: deterministic extraction.** The post
  determines the answer; the solver's work is pattern recognition
  plus O(grid) copying/selecting/sorting. This is the only reading
  under which 2025-01-09 is true.
- **(C) No custom code, but existing tools allowed** (hash
  calculator, rainbow table, BSGS tool, AI, privatekeys.pw). This
  matches the 2026 hints and contradicts 2025-01-09 read literally.

Hand-feasibility bound used throughout (generous): a step is
hand-feasible if it needs ≲10^4–10^5 elementary operations and
≲10^2–10^4 candidate trials, i.e. hours-to-days with error checking.
Calibration: at one candidate trial per minute, 8 h/day (480/day),
2^20 trials take ~6 years and 2^30 take ~6,100 years; even at an
impossible one full trial per second, 2^40 trials take ~35,000
years. So a "Brian-literal" mechanism must determine all but
≲10–13 bits of the answer. Any step needing ≥2^20 trials, or even
one EC scalar multiplication done reliably, is software territory
regardless of cleverness.

## 2. The conditional hand pipeline (everything except the gap)

If the extraction rule were known and deterministic, the pipeline is
short. Operation counts are elementary hand operations (inspect,
copy, compare, mark):

| Step | Work | Ops | Hand-feasible? |
|---|---|---:|---|
| 1. Transcribe/check grid | 21×50 chars, double-read | ~2,100 | Yes, ~1 h |
| 2. Locate grey O pairs | scan 525 pairs, mark 20 | ~545 | Yes, minutes |
| 3. Read grey digits in order | copy 20 digits | 20 | Yes |
| 4. Sort/order by grey digits (if map = sort) | sort 20 items | ~50–100 comparisons | Yes |
| 5. Apply selection rule to pool | 20 picks (grey map) or 52 picks (skip cipher: count through 1,050, copy every Nth) | ~20–1,100 | Yes, <1 h |
| 6. Mirror/reverse/case-fold output | reverse ≤52 chars, fold case | ≤104 | Yes |
| 7a. If output = 52-char WIF: validate alphabet, copy to wallet | 52 lookups + import | ~52 | Yes (import = custody software, §1A) |
| 7b. If output = 36-char preimage: assemble frame, hash once, encode WIF | copy 36; SHA-256; Base58Check encode | see §3 | Borderline: one generic hash tool, or a heroic error-prone day by hand |
| 7c. If output = fragment/constraint: search the rest | BSGS / rainbow / grind | see §4 | **No — software, and inputs missing** |

Total for the direct-WIF branch (7a): ≲5,000 elementary ops, an
afternoon. Skip cipher, mirror, grey map, and colour lookup are all
in this class — they are selection operations over 1,050 characters,
and no arrangement of them exceeds ~10^4 ops. **Compute is not the
barrier to a by-hand solve. Specification is.**

## 3. The hash branch: hand-feasible in principle, not in practice

Agent 137 showed the only locus where `9vw04` twice is literally
true at zero author cost is a 36-char preimage frame
`[6][9vw04][20][9vw04]`, hashed to the scalar. Costing that finish
by hand, order-of-magnitude:

- **One SHA-256 of a 36-byte input** (one block): 64 compression
  rounds plus 48 message-schedule expansions ≈ 1.5–2.5×10^3 32-bit
  word operations; each word op is ~8 hex-digit ops with carries, so
  ~1.5–3×10^4 digit operations. At ~2 s per digit op with checking,
  8–17 hours, with near-certain undetected error somewhere and no
  intermediate checksum to catch it. Feasible as a stunt, not as a
  puzzle step.
- **Base58Check encoding** of the result: double SHA-256 for the
  checksum (two more blocks, as above) plus ~52 long divisions of a
  shrinking ≤38-byte number by 58 (~10^3 byte-division steps).
  Another day-scale, error-dominated task.
- **Verification** that the result controls the address: EC scalar
  multiplication is 256 doublings + ~128 additions; each Jacobian
  point op is ~10 field multiplications; each 256-bit field
  multiplication is ~64 limb multiplications plus reduction. Total
  ≳5×10^5 32-bit limb operations before the HASH160. By hand this
  is weeks-to-years with certain error. Verification is software,
  full stop — which is fine under §1's discovery/custody split, but
  it means a hand solver can never *confirm* a candidate by hand;
  they can only produce a string and trust a wallet to check it.

Conclusion for 7b: exactly one hash separates "Brian" from the key.
A single use of a generic hash calculator is arguably reading (C)
lite — no search, no custom code — and is the smallest possible
violation of 2025-01-09. But it is a violation, and it only works
if the *entire* frame, including the 6-char head, is determined by
the extraction. If the head is unknown alphanumeric, the residual
is 62^6 = 56,800,235,584 ≈ 2^35.7 trials (agent 137) — a grind, §4.
And per agent 137, this branch commits the author to a
passphrase-style derivation at original key generation (≤2021): a
hash preimage of an existing 2021 key cannot be retro-designed in
2024. That commitment is falsifiable in principle and must be
stated, not softened.

## 4. The search branches: software unavoidable, inputs absent

**BSGS / Shanks.** Baby-step giant-step needs a contiguous scalar
interval of width W, then ~√W baby steps, ~√W giant steps, storage
and sorting of √W points. Three independent failures:

1. *No input:* no interval has been published or derived; the token
   constraint is worth 48.7 bits against a ≥176-bit requirement,
   short by ~127 bits (agents 091/099). BSGS cannot start.
2. *Hand bound:* each baby/giant step is an EC point addition on
   256-bit coordinates — itself ~10^3–10^4 limb operations by hand
   (§3). Even W = 10^4 (100 + 100 steps) is ~10^6 limb ops:
   already not hand work. Any cryptographically meaningful W is
   absurd by hand.
3. *Software bound:* at the smallest useful residual, W = 2^64,
   BSGS needs 2^32 stored points (~176 GB at 41 bytes/point) and
   2^32 operations; kangaroo at W = 2^80 needs ~2^40 operations.
   That is a serious software campaign, the opposite of "just your
   Brian".

**Rainbow table.** Needs a target hash value, a charset/length, and
reduction functions; none published (agent 091). Against an address
or pubkey there is no hash to look up: a "table" would have to map
passphrases to addresses, which requires hash + EC + HASH160 per
chain step and is just a precomputed dictionary — for a single
target it saves nothing over direct grinding, it only moves the
work earlier and adds storage. Hand cost per chain step is one
SHA-256 (§3: ~10^4 digit ops); even a toy 1,000 chains × 1,000
steps is 10^6 hashes. Software, unconditionally. And if the exact
passphrase is extracted, the table is unnecessary — rainbow only
does work when part of the input is unknown, i.e. exactly when
"Brian" fails.

**Grind / AI / tools site.** Explicitly software. "Grind"
(2026-02-13) and "ai can do it" (2026-11-24) concede reading (C).
They cannot be reconciled with 2025-01-09 except by scope ("no
software to *find the clue*") or by the author changing his story
as hints escalated through 2026 — chronology supports the latter:
Brian (2025-01-09) → BSGS "very important" four days later → grind,
AI, explicit rainbow table, tools site (2026). Either the early
claim was about clue-finding only, or it was superseded. Both
cannot be literal instructions for the same step.

## 5. Reconciling the contradictions: a literalness budget

Agents 081/082 (via 091/100): 6 of 15 catalogued statements are
provably false/impossible literally; the author confirms deliberate
wrongness ("spelling is incorrect on purpose", "not taking things
at face value", "even if technically not 'correct'"). The audit
adds: the contradictions form clusters, and **at most one cluster
can be literal**, because each literal cluster excludes the others:

| If this is literal… | …then these must be non-literal |
|---|---|
| "Just your Brian" (deterministic extraction, §2) | BSGS and rainbow table as algorithms (they become signposts/puns: the coloured grid *is* a "rainbow table" you look characters up in by hand; "baby steps" = the overlooked small thing; Shanks meme's own caption is about overlooking the obvious); "Grind"/AI as execution steps |
| BSGS + rainbow table as algorithms (§4) | "Just your Brian"; also currently vacuous — no interval, no target hash — so this cluster is not even software-executable today |
| Token twice + 36-char mask, literally (agent 137 locus i) | "appears as is in the WIF" (it appears in the *preimage*; author calls the frame "private key example" loosely); grid-uppercase objection dissolves (token is inserted, not extracted; BINGO = acknowledgement); one hash (§3) is owed |
| Final 52-char WIF as the locus | Literal `9vw04` (Base58 has no `0`; repair `9vwo4` contradicts "not a 'o'", or each-char-twice at 13.4 bits with mask contiguity invented); 36-char mask becomes illustration |
| Grey map (2026-12-11, latest, falsifiable) | Grey-as-shift (author-retracted); any mechanism already exhausted in batches 06–08 |

Two author-construction models remain coherent, plus a null:

- **Model I — brainwallet origin.** Frame → hash → key, designed at
  key generation; grid encodes head + 20-char middle; solver hand-
  extracts (§2), hashes once (§3). Token/mask literal; BSGS/rainbow
  are puns or decoys; "Brian" true except one generic hash.
- **Model II — known-WIF retrofit.** Author knew the 2021 WIF in
  2024 and built the grid as a reversible encoding of it (or of the
  scalar); solver hand-extracts 52 chars (§2, branch 7a). "Brian"
  fully true for discovery; token/mask non-literal (repair,
  each-char-twice, or illustration); hash/BSGS/rainbow unnecessary.
- **Model III — fragment + search.** Extraction yields a partial
  constraint; BSGS/rainbow/grind finish. Software unavoidable
  (§4), "Brian" false, and on current evidence the constraint is
  ~127 bits too weak to finish even with software. Not a solvable
  puzzle as specified.
- **Null — no exact mechanism / author mistaken.** Statements are
  signposts around a construction that does not determine the key;
  "so so close" is unaccompanied assertion (agents 083/090). 180
  seats at hits 0 is consistent with this but does not prove it:
  exhaustion kills enumerated families, not the unenumerated rule
  space (agent 091).

Information check (no free lunch, no false impossibility): the 20
grey digits alone carry ≤66.4 bits and cannot specify a 256-bit
scalar; but as indices into a grid the author designed around the
key, 20 picks from 1,050 positions span ≤200.7 bits of selection,
and the grid itself is the storage. So Models I–II are not excluded
by entropy — the author can embed the answer in the grid and let
the map point at it. What is missing is not capacity but the
pointing rule.

## 6. The exact gap, stated as a proof obligation

A by-hand pipeline is a finite list of steps a solver can execute
and check. Constructing one today requires step 5 of §2 — "apply
the selection rule" — to name a rule. The published material names
a shape ("which characters to take, and in what order") but not the
pool, the per-digit semantics, or the output encoding (agent 099);
every fully specified candidate rule in 180 seats is dead by
exhaustion or control-null (agent 091). Therefore any purported
hand pipeline written today either (a) invents the rule — an
unbounded search over rule space, which is the agent/software grind
already running, not a hand solve — or (b) leaves step 5 blank,
which is not a pipeline. **The gap is exactly step 5's rule, and
the software-unavoidable region is exactly everything downstream
of a partial output: unknown head (≥2^35.7 trials), BSGS (no
interval; ≥2^32 steps at best), rainbow (no target hash; ≥10^6
hashes for a toy table), and EC verification (≳5×10^5 limb ops)
under any branch.** Conversely, if step 5 is ever specified and
yields a full WIF or full frame, the remaining hand work is
≲5,000 ops (WIF) or one generic hash (frame) — the "Brian" claim
becomes true in reading (B) or near-true in reading (C)-lite, and
BSGS/rainbow/grind are retroactively demoted to signposts.

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**. NOT SOLVED.
- No arithmetic script was needed; all counts above are closed-form
  or cited from agents 091/099/100/137.

## Verdict

Solvability as literally stated: **impossible** (no WIF contains
`0`, none is 36 chars, BSGS/rainbow are not no-software). Solvability
as intended under Model I or II: **unproven but not excluded** —
the hand pipeline exists as a template (§2) with exactly one blank
step, the extraction rule, and filling that blank is an
identification problem, not a compute problem. Solvability under
Model III (search finish): **not currently executable even with
software** — no BSGS interval, no rainbow target hash, token
constraint ~127 bits short. The author's statements reconcile only
under a literalness budget (§5): "Brian" literal forces BSGS/
rainbow to be puns about a coloured lookup grid and overlooked
small steps; BSGS/rainbow literal forces "Brian" false and still
leaves the puzzle unspecified. The 2026 hints (grind, AI, tools
site) read as the author drifting from (B) to (C), or conceding
that solvers will use tools whatever he intended.

## Next step

1. Future seats: classify every hint as *executable step* (names its
   input object: interval, target hash, pool, encoding) or
   *signpost*; do not schedule BSGS/rainbow work until the input
   object exists. Any proposed extraction must declare its hand op
   count and residual unknown bits; residual >~13 bits = not
   "Brian"-literal, residual ≥2^20 trials = software grind, say so
   in the seat file.
2. The one author question that closes the gap remains agent 100's:
   the grey map selects from what pool, by what per-digit rule,
   producing what encoding? One answer converts §2 from template
   to pipeline; a refusal reprices Models I–II down and the null up.
3. Absent that, further candidate enumeration enlarges the negative
   census without touching the gap (agent 099); mechanism
   identification with controls (agent 091 test 1) is the only
   seat type with positive expected value.
