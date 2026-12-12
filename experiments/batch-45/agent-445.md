# Seat 445 — Hash lane H2 design + pricing (pre-registered, NOT run)

**Candidates checked 0, hits 0, NOT SOLVED. Counts only. No commit,
no checker script written or run by this seat. Execution is
decision-gated (§7); this file is the complete design so a later
execution seat needs no redesign.**

Sources read: `experiments/batch-37/agent-367.md` (H1 integration,
H2 proposed unrun), `experiments/batch-23/README.md` (H1 run:
CI 48926512066 GREEN, truncated 0, hits 0),
`experiments/batch-44/README.md` (Batch 45 priceable only, no run
authorised; Gates A/B UNAPPROVED / NO-GO; weights K 6.4 / P 5.5 /
N 88.1), `experiments/batch-44/agent-440.md` (pre-registration
format), plus cell-definition sources 211/214/215/228. Inherited
state: HEAD a878fe4, cumulative 440 agents, hits 0.

## 1. What H2 is

H1 (seat 228, run, null as enumerated) hash-checked the
complementary `sha256`/`sha256d` lanes of exact-declared L37–40
grey strings (cross 101–120, scan 121–129, mask 131–136/139).
Seat 367 named exactly three populations H1 did **not** cover.
H2 is those three, and nothing else:

- **MIRROR** — mirror/dihedral census strings (seat 214 pipeline),
  L = 37–40.
- **POST** — post-text + token-frame census strings (seat 215
  pipeline), L = 37–40.
- **PREFIX** — prefix-derived strings (seat 211 tier B over the
  cross/scan/mask partition), L = 37–39 only. L40 prefixes are
  out: exact L40 is H1/grey territory, and 367 scoped this row
  to L37–39.

H2 prices the brainwallet hypothesis "`sha256(s)` or
`sha256d(s)` is the scalar" for these strings. It is a separate
ledger row beside the fragment tiers (367 verdict 1): no term
inside `F_unique`, `P_eff` or `G`; its null closes no fragment
placement and no fragment null closes it; its null is never
merged with H1's. Hash lanes apply to **all** distinct strings
`D` in a cell, including non-Base58 strings dead as fragments
(367 verdict 3). No other lengths, families, or lanes
(`sha1`, `md5`, encodings, KDFs) are in H2; adding any is a new
seat, not an execution detail. The still-missing mirror image
(seat 159, batch-44 item 431 OPEN) is **not** covered by the
MIRROR cell, which is the 214 reading pipeline only; no H2
report may cite it as sourced.

Prior honesty: MIRROR L37–39 strings are prefixes of 40-char
streams and POST strings are sliding windows/frames — census-
derived, not exact-declared. That weaker prior is why H2 sits
behind H1 in sequence, not a reason to leave it unpriced.

## 2. Cell definition (frozen)

A cell is (family, source, length). Dedupe is exact-string per
cell; the same string in real and a control is two census
objects but one scalar pair (harness dedupe, §5). Subcells are
accounting partitions only; `D` is always the per-cell union.

| Family | Generation (identical pipeline, all sources) | Lengths | Sources | Subcells |
|---|---|---|---|---|
| MIRROR | Seat 214 exactly: 7 non-identity dihedral transforms × pair/char grids × 9 streams × 4 shapings, prefix of shaped 40-char stream. Declared exclusions of 214 (152/155/156/157/158/159 families, traversal-order axis) stay excluded. | 37–40 | real, M, G, N, shuffled (`random.Random(20261211)`) | grid pair/char |
| POST | Seat 215 exactly: A = sliding windows over 267-char pool, identity + lowercase `0→o`; B = token frames `head6+token+middle+token`, 54 word-boundary middles. **Literal-token frames are included in H2** (dead as fragments, live as hash preimages, 367 verdict 3) as their own subcell — the one deliberate deviation from 215's cap exclusion, declared here. | 37–40 | real, shuffled, word_shuffled (seed 20261211) | A-identity, A-lower_0o, B-repaired, B-literal |
| PREFIX | Seat 211 tier B exactly: length-L prefixes, L < len, of distinct captured strings of length 36–64 from cross 101–120 / scan 121–129 / mask 131–136,139, capture-stub reconstruction, no tiling generalised. | 37–39 | real, M, G, N, shuffled (as captured) | group cross/scan/mask |

POST has no M/G/N controls: the family has no grid input, so its
control axis is text order (215). M/G/N/shuffled are mandatory
for MIRROR and PREFIX; shuffled + word_shuffled are mandatory
for POST (§4). Substituting one family's controls for another's
is forbidden.

**Complementary-lane subtraction.** Per cell, partition `D` by
declared hash lanes captured from the named partition only:
`both_hash=a`, sha256-only `b`, sha256d-only `c`, `no_hash=d`,
`D=a+b+c+d`. Offered new checks `new = b + c + 2d = 2D −
n_sha256 − n_sha256d` (367 §2 identities, both forms asserted).
`wif`/`other` lane counts never subtract. Capture partitions,
frozen: MIRROR ← `check_151_mirror.py` + `check_153_mirror.py`
(the core 214 re-declares); POST ← `check_131_mask.py` +
`check_196_synth.py`; PREFIX ← the 211 declaring partition
(101–129, 131–136, 139) **plus seat 228's offers**, so a prefix
string already hash-checked as an exact-declared H1 string
subtracts to `new=0` instead of being re-bought. Fail-closed
rule: if a named script has no capture interface at execution
time, it contributes no subtraction, the cell is priced at the
`new=2D` bound, and the report carries
`declared_capture_incomplete=1` for that family — never an
estimated lane mix. Novelty is partition-relative exactly as
H1: programme-unique coverage ≤ offered, stated in every report.

## 3. Caps (pre-registered) and pricing

Two direct caps, deliberately split (H1's single 20,000 cap
would let real starve the mandatory controls, §4):

- **Candidate cap: 20,000 real EC checks** (exponent 14.288).
  This is H2's price ceiling; coverage is charged real only.
- **Control cap: 20,000 control EC checks**, attribution spend,
  reported separately, never summed into coverage or price.
- **Enumeration ceiling: 100,000 distinct objects** across all
  cells during census. Tripping it aborts before any oracle
  contact, counts reported, closure void (§6). It exists only
  because PREFIX `D` is unmeasured; MIRROR+POST cannot trip it.

Admission/offer order, deterministic: real before controls;
within each, length 40→37; within a length, MIRROR, POST,
PREFIX (PREFIX has no L40). Controls in source order
M, G, N, shuffled, word_shuffled. Truncation therefore bites
controls and short lengths first, as in H1.

Pricing in candidate-count terms (gross offers are exact
arithmetic from 214/215; distinct `D ≤ gross`; `new ≤ 2D`):

| Row | Gross offers | Real checks bound | Control checks bound |
|---|---|---|---|
| MIRROR L37–40 | 7·9·4·4 = 1,008 / source × 5 | ≤ 2,016 | ≤ 8,064 |
| POST L37–40 | A: 2·(231+230+229+228)=1,836; B: 216 repaired + 216 literal = 2,268 / source × 3 | ≤ 4,536 | ≤ 9,072 |
| MIRROR+POST | — | **≤ 6,552** (2^12.678) | **≤ 17,136** (2^14.066) |
| PREFIX L37–39 | unmeasured (211 truncated at cap) | `new_prefix = Σ_L (b+c+2d) ≤ 2·D_prefix_real` | same form, control sources |

Consequences, fixed now: MIRROR+POST real fits the candidate
cap by construction with ≥ 13,448 checks to spare, so PREFIX
real is guaranteed to fit iff `D_prefix_real ≤ 6,724` (all-
`no_hash` worst case); above that, fit depends on the measured
lane mix. MIRROR+POST controls fit the control cap by
construction; only PREFIX controls can truncate. Total EC work
≤ 40,000 checks (2^15.288) — decisive checks that must never
wait behind a 2^32-class MITM session (367 sequencing: H2
before Run B's R1 MITM, if the gate opens). Length orders cap
priority only; it does not change price (≤2 checks/string).

**Completeness condition** (all must hold for a closure claim):
`new_real_total ≤ 20,000` **and** `truncated_census = 0` and
`truncated_direct = 0` in every real cell. Phase 0 (§7)
measures this before any oracle contact.

## 4. Controls — mandatory for any extraction claim

Controls run the identical pipeline, cells, subtraction, caps
order and oracle lane as real. Rules:

- **No extraction claim without full controls.** Any claim of
  real-vs-control separation, excess, or signal in `D`,
  `F_clean`, clean rate, lane mix or `no_hash` requires every
  mandatory control for that family run with
  `truncated = 0` in the compared cells. Otherwise counts are
  inventory only. `F_clean > 0`, `no_hash > 0` and lane-mix
  differences are not signal (211/214/215/367 reading rules).
- Controls never enter the search list and control nulls are
  attribution, not evidence; control excess reorders nothing
  in H2 (367 §3, D4 reading).
- A control-cell oracle hit is still a hit (§5 protocol): the
  scalar does not care which source produced the string.

## 5. Oracle lane and hit protocol

Execution, if gated open, is one CI checker script (name chosen
by the execution seat; this seat writes none), pure stdlib +
programme harness, counts only, not run locally. Two phases in
one script run: **Phase 0** census + declared-lane capture,
publishing per-cell `D, F_clean, hash_only=D−F_clean, a, b, c,
d, new, new_clean, new_nonclean` (clean split computed
per-string at generation, not from aggregates — the H1
unknown-split problem does not recur) and the cap-fit verdict;
**Phase 1** oracle offers, only the missing lane(s) per string:
`sha256` and/or `sha256d` of the string's UTF-8 bytes exactly
as generated — no added newline, no re-shaping, no case folding
beyond the cell's own shaping. Harness scalar dedupe and
validity checks apply; `checked = offered − duplicates −
invalid − truncated_direct` per source class, asserted.

**Hit protocol (bare token).** On any hit or relation hit, in
any cell including controls: print only the bare token
(`HIT` / `RELATION_HIT`) plus counters (family, source class,
length, lane, harness totals). Never print the string,
fragment, scalar, key or WIF, in output, logs or assertions.
Stop: no further cells, no confirmation re-run, programme
halts under the sealed protocol (agent-210 §6) pending
coordinator/owner. A null closes exactly the complementary
checks performed, quoted with harness counters — nothing wider:
not the grey/mirror/post-text hypotheses, not fragment
encodings of the same strings, not other lengths or lanes.
Weights do not move on an H2 null (no flip path; LR not
booked), and a hit is not booked as a weight edit either —
it stops the programme.

## 6. Truncation reporting

Every cell reports: gross offers, `distinct_generated`,
admitted, `truncated_census`, offered, duplicates, invalid,
`truncated_direct`, checked. Identities asserted in-script;
a failed identity fails the run, it is not explained away.
Any `truncated_* > 0` in a cell voids closure scope for that
cell (D2): its counts are lower bounds, the family extraction
claim is forbidden (§4), and closure requires a split re-run
under a fresh decision — truncation never masquerades as a
zero or a null. Enumeration-ceiling abort (§3) is reported as
`enumeration_overflow=1` with counts to the abort point and
zero oracle contact. Gross vs unique: gross = offers + control
offers + re-offers of duplicate scalars; unique coverage =
`new_real_total` at most; the two are never summed or swapped
(batch-44 seats 437/438 discipline). If seat 444 carries H1
per-cell counts as unpublished, H2 reports stand alone beside
that line; no H1 number is estimated to complete an H2 table.

## 7. Decision gate — must open before execution

H2 is **not authorised** by Batch 45 launching, by this design,
or by H1's null. Execution requires **all** of:

1. An explicit owner/coordinator decision naming H2 execution
   (Batch 45 is priceable only; Gates A/B remain UNAPPROVED /
   NO-GO per batch-44 README — this gate is separate and
   narrower: it authorises H2's ≤40,000 direct checks only,
   not author contact, solver build, or any MITM run).
2. Seat 444's H1 state on record (recovered counts or carried
   unpublished), so H2 is not merged into an unknown H1.
3. Phase-0 cap-fit: the execution script's census phase
   reports the §3 completeness condition satisfiable. If
   PREFIX `D` or lane mix makes `new_real_total > 20,000`, or
   enumeration overflows, the gate **re-closes automatically**
   before oracle contact: counts are reported, and any split
   or cap raise needs a fresh named decision. Raising a cap
   inside the execution seat is forbidden.
4. Carried batch-44 limits stated in the execution report:
   gate negative controls outstanding (434), provenance
   431–433 open and non-citable. Neither blocks H2; both bound
   what its report may claim.

If the gate never opens, H2 remains a priced, deferred row —
deferred ≠ closed, and its absence from the ledger is recorded
as unrun, never as null.

## Attestation

Design and pricing only. No checker script written, nothing
run, no author contact. Candidates checked by seat 445: **0**.
Hits: **0**. NOT SOLVED. Weights K 6.4 / P 5.5 / N 88.1
unmoved. Only this file written; no commit.
