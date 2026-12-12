# Agent 366 — R4 (L=34) admission routes: multiplicity / control-excess, or empty-as-result

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Counts-only measurement design + CI script. No fragment, candidate,
or scalar was constructed for checking, oracle-checked, printed, or
committed by this seat; no local run (CI is the judge); no author
contact; no shared-file edit; no commit from this seat. This seat
writes only this file and `tools/ci/check_366_r4.py` (pure stdlib,
cap stated, counts only out — never fragments). Coordinator wires
the script into batch-37 CI; until that CI runs, **no R4 count is
measured and none is quoted below** — the admission evidence was
absent on the record entering this seat (agent-319 §2 item 3), and
this seat's job is to make it measurable, with the empty outcome
pre-registered as a first-class result.

Sources read: `agents/ROSTER4.md` batch-37 seat list (361–370;
366 = this seat), agent-220 (tiers R0–R6; R4 admission in §4,
decision rules D2/D4/D5/D7 in §5, pricing §1, sequencing §6),
agent-319 (Run C pricing; R4 = 1 fragment ≈ giant 2^34.15 frozen /
2^33.24 tiled-if-adopted, band cap total exponent ≤ 35, empty R4 =
zero cost), and the census scripts whose declared generation this
seat reuses without inventing semantics: `check_211_census.py`
(capture method, tier A/B derivation, group partition),
`check_212_census.py` (control denominators, balanced cap),
`check_213/214/215_census.py` (scan / mirror-dihedral /
post-text+token-frame generation), `check_219_dedupe.py`
(multiplicity/overlap accounting shape).

## Verdict up front

1. **R4 admission is exactly two routes, nothing else**
   (agent-220 §4): multiplicity ≥ 2 across **independent**
   families (D5), or a D4 control-excess flag on the fragment's
   family row. A lone length-34 fragment with neither does not
   spend a long session — at ≈2^34.15 giant steps frozen, one
   R4 fragment costs more than the first 15 R3 fragments
   combined (agent-319), so admission evidence is the whole
   decision.
2. **Zero qualifiers = empty tier, zero cost, stated as a
   result, not a failure** (agent-220 §4: "If no fragment
   qualifies, R4 is empty and that is a result, not a gap";
   agent-319: "Empty as result; spend nothing"). The script
   prints `R4_VERDICT=EMPTY_AS_RESULT` in that case. An empty R4
   closes nothing and demotes nothing; it simply means the
   design's two evidence gates admitted no length-34 fragment,
   and Run C, if it ever runs, is R3-only.
3. **Empty may only be declared at `truncated = 0`** (D2). If
   the cap binds, a zero qualifier count is a lower bound and
   the script prints `INDETERMINATE_TRUNCATED` instead of an
   empty verdict; qualifiers actually found under truncation
   remain valid admissions, with their count a lower bound
   (`QUALIFIERS_LOWER_BOUND`).

## 1. Families: independence is a partition, not a label

Multiplicity is only meaningful if the families counted are
distinct generation paths (D5: "not the same path counted
twice"). Seat 211's headline "grey" is the **union** of its
cross/scan/mask groups, so counting grey + scan (or grey + mask)
would manufacture multiplicity ≥ 2 out of one path. The script
therefore partitions generation into five disjoint families and
never uses a union as a family:

| Family | Generation path (declared, reused) | L=34 derivation |
|---|---|---|
| `cross` | seats 101–120 capture (211 group) | tier A exact-34 + tier B 34-prefix of distinct captured 36..64 (211 rule) |
| `scan` | seats 121–129 capture (211/213 group) | same tier A/B rule |
| `mask` | seats 131–136, 139 capture (211 group) | same tier A/B rule |
| `mirror_dihedral` | seat 214 generation, imported (7 transforms × 9 streams × 4 shapings) | 34-prefix of each shaped 40-char stream (214 rule) |
| `post_text_token` | seat 215 generation, imported (windows + repaired-token frames) | length-34 windows/frames exactly (215 rule) |

Within-family multiplicity (several seats or configs of one
family producing the same fragment) is dedupe noise and promotes
nothing (D5); the script's multiplicity is the size of the
**family set** per distinct clean real fragment, histogram
1–5, plus the 5×5 clean-overlap matrix (diagonal = family
F_clean). Literal-token frames (digit zero, never Base58-clean)
stay excluded as in seat 215. Controls are censused per family
for D4 denominators — M/G/N/shuffled for the capture and mirror
families, shuffled/word-shuffled for post-text (each family's
own declared controls) — never merged with real, never searched,
never qualifying (agents 190/196/220).

## 2. Route D4: control excess, pre-registered exactly

One row per family at L=34 (5 rows). Per D4: expected clean =
row distinct_real × pooled control clean rate of the same family
at the same length (Σ control F_clean / Σ control distinct;
denominators mandatory — a family with no control denominator
gets no flag). Tail = P(X ≥ F_clean_real),
X ~ Binomial(distinct_real, pooled rate), computed in log space
(pure stdlib `math.lgamma`). Flag threshold: tail < 0.001 after
Bonferroni correction across all (family, length) cells tested
(D4). **Primary flag in the script: tail × 60 < 0.001** — the
full 5-family × 12-length (29..40) census grid, even though
this seat tests only L=34. That is the stricter, programme-wide
correction, chosen here before any count exists so the flag
cannot be loosened after seeing a tail. The L=34-only correction
(tail × 5) is printed alongside for the coordinator; admission
uses the primary flag only. No flag, or a deficit, demotes and
removes nothing (D4) — it only means route D4 admits nothing
from that row.

A D4 flag promotes a **row**, it does not identify a fragment.
So route-D4 eligibility = every clean fragment of a flagged
family, and the band cap (§3) selects among all qualifiers by
pre-registered rank. That asymmetry is stated plainly because
it is the weak point of the D4 route at R4 prices: if a whole
family flags, the owner is still buying one fragment at a time
from a row-level signal, which is exactly why the cap and the
deferred count are part of the verdict, not bookkeeping.

## 3. Band cap, ranking, deferred ≠ closed

Pricing (agent-319 §1/§3, L=34, P_eff = 10 ungated p=2..11,
b=26): G = log2(F) + 34.15 frozen, ≈ log2(F) + 33.24
tiled-if-adopted; band total exponent ≤ 35. Hence the script's
caps: **frozen admits 1 qualifier, tiled admits 3**; both are
printed, and which solver spec runs is the owner's declared
decision (agent-319 §6), not this seat's. Qualifiers are ranked
before subsetting: family prior first — agent-220's grey >
post-text/token-frame > scan-semantics > mirror/dihedral mapped
onto this partition as cross, scan, mask (the grey-side groups),
then post_text_token, then mirror_dihedral — then multiplicity
descending. Eligible-but-not-selected qualifiers are **deferred
with their count recorded, never closed** (D7; seat 369's
ledger). Prefix/tail placements are not in this seat: gate-passers
are seat 368's pricing and enter Run C only if declared at their
own counts (agent-319 §1).

## 4. Cap and output contract

Cap: **20,000 distinct census objects** (family, source,
fragment), admitted balanced round-robin across family × source
cells so no control cell is starved (seat 212's method);
`truncated` counted per cell and printed. Output is counts and
labels only: per-cell offers/distinct_generated/
distinct_censused/truncated/F_clean/clean_rate; per-family D4
row (distinct, F_clean, control denominators, pooled rate,
expected, tail, tail×60, tail×5, both flags); union F_unique at
L=34; multiplicity histogram 1–5; 5×5 clean-overlap matrix;
admission counts per route (multiplicity ≥2, D4-flagged families
and their fragment count, both-routes overlap, qualifiers
union); band selection/deferred counts under both specs; and
the machine-readable verdict line
`R4_QUALIFIERS=<n> R4_VERDICT=<EMPTY_AS_RESULT |
QUALIFIERS_ADMITTED | QUALIFIERS_LOWER_BOUND |
INDETERMINATE_TRUNCATED>`. No fragment string appears in any
print or assertion message; synthetic self-tests (Base58
predicate, multiplicity buckets, binomial tails 1/1024 and
11/1024) run first in CI.

## 5. Reading the CI result (pre-registered)

- **`EMPTY_AS_RESULT`** (qualifiers 0, truncated 0): R4 is an
  empty tier at zero session cost. This is the result, not a
  failure and not a gap to fill by loosening admission. Run C
  pricing collapses to R3-only (seat 365); the fragment lane's
  remaining spend is R3 plus deferred rows. It says nothing
  against the grey hypothesis and closes no fragment.
- **`QUALIFIERS_ADMITTED`**: the qualifier count, route split,
  and overlap are the R4 size the owner brief (agent-319 §6)
  prices: 1 qualifier = one long session frozen; 2–3 = the
  tiling decision decides whether all qualifiers fit the band;
  more = subset by the §3 rank, remainder deferred with count.
  Admission evidence per qualifier class (multiplicity vs D4
  row flag) must be shown to the owner before any R4 session.
- **`QUALIFIERS_LOWER_BOUND` / `INDETERMINATE_TRUNCATED`**:
  cap bound; no empty claim and no exact qualifier count may
  be quoted. Re-run split or with a raised cap until
  truncated = 0 before the tier table (seat 361) quotes R4.
- A D4 flag at tail×5 but not tail×60 is **not** admission
  under this seat's pre-registration; it is reported so the
  coordinator can see the margin, and changing the correction
  scope afterwards would be a new declared decision, not a
  reinterpretation.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. No R4 count exists yet:
multiplicity and control-excess evidence at L=34 was absent on
the record (agent-319 §2) and exists only when batch-37 CI runs
`check_366_r4.py`.

## Next step (exact)

Coordinator: wire `tools/ci/check_366_r4.py` into batch-37 CI
(counts only, cap 20,000 as stated), report the CI verdict and
the `R4_QUALIFIERS` / `R4_VERDICT` line verbatim to seat 361's
tier table and seat 370's synthesis. If `EMPTY_AS_RESULT`,
record R4 as an empty tier at zero cost in the Run C brief —
a result, not a failure — and do not re-open admission by
loosening D4/D5. If qualifiers exist, carry the route split
and deferred counts into the owner decision (agent-319 §6);
R4 still runs only after Run A/B nulls, measured counts with
truncated = 0, and the b=26 benchmark gate. No author contact.
