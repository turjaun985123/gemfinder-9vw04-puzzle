# Agent 365 — R3 (L35 subset) admission at measured F_unique, deferred count recorded

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Census/admission seat only: no search, no local run, no fragment,
candidate, or scalar constructed for oracle checking, printed, or
committed; no author contact; no shared-file edit, no commit from
this seat. Script: `tools/ci/check_365_r3.py` (pure stdlib, cap
20,000 distinct census objects, counts only, not run locally — CI
is the judge, coordinator wires it). This seat **does not authorise
Run C**: R3 execution remains a separate owner decision after Run A
and Run B verdicts, with the measured counts and a `b = 26`
benchmark in hand (agent-220 §6, agent-319 §5–§6). Until batch-37
CI runs the script, every measured cell below is **pending CI** —
no count is estimated, interpolated, or quoted from a sibling.

Sources read: `agents/ROSTER4.md` batch-37 seat list (361–370),
agent-220 (tiers R0–R6, pricing §1, placements §3, rules D1–D8,
sequencing §6), agent-319 (Run C pricing, R3 F thresholds, decision
rule), batch-22 README + agents/scripts 211/213/214/215 (the
declared census families this seat reuses), seat 219 (dedupe
method). Sibling seats 361–364, 366–370 had not landed at writing
(`experiments/batch-37/` was empty); nothing from them is assumed.

## Verdict up front

1. **The admission rule is fixed now; CI fills exactly one number
   first: deduped `F_unique` at L = 35 (real).** Everything else —
   admitted count, deferred count, cut composition — is mechanical
   from the script output. Coordinator does not re-rank by hand.
2. **Band caps are exact floors of agent-220/319 pricing, not the
   rounded landmarks.** Frozen solver: whole union inside the
   ≤35 long-session band iff `F_unique ≤ 116`; same-session ≤32
   iff `F_unique ≤ 14` (agent-319's "≤15" prices at G ≈ 32.05,
   marginally over the band — the script prints G at cap and
   cap+1 so the edge is visible, not argued). Tiled-if-adopted
   (−0.91 bits, conditional on seat-312 re-freeze + re-proof):
   ≤218 at ≤35, ≤27 at ≤32.
3. **Deferred ≠ closed, and deferred ≠ truncated.** Deferred =
   admitted-to-census clean fragments above the band cap,
   unsearched, exactly as live after any R3 null as before
   (agent-220 D7, agent-319 §4). Truncated = distinct objects
   beyond the 20,000 census cap, never censused; if
   `truncated > 0`, `F_unique` is a lower bound and no closure
   claim may quote the row (D2). The script prints both, never
   summed.

## 1. What is measured, and the family partition

`F_unique` = distinct Base58-clean length-35 strings in the union
of the declared batch-22 census families, real source, deduplicated
by exact string (at fixed length, distinct strings are distinct
fragment values — seat 219). Gross counts price nothing.

The batch-22 seats overlap by construction (211 already contains
the scan group that 213 censuses separately), so the script
partitions generation paths **disjointly**, keeping the union
identical to 211 ∪ 214 ∪ 215 at L = 35 while making multiplicity
count independent families (D5: the same path counted twice
promotes nothing):

| Family (prior order) | Generation path | L35 derivation (as declared) | Controls |
|---|---|---|---|
| grey | seats 101–120 cross + 131–136/139 mask (211 groups) | tier A exact-35 offers + tier B 35-prefixes of distinct captured 36–64 strings | M/G/N/shuffled |
| post_token | seat 215 post-text windows + token frames | 35-windows, both transforms; repaired-token frames, total 35 | shuffled, word_shuffled only |
| scan | seats 121–129 (211 scan group = 213 family, captured once) | tier A + tier B, as grey | M/G/N/shuffled |
| mirror | seat 214 dihedral readings | 35-prefixes of shaped 40-char streams | M/G/N/shuffled |

Declared deviations/notes, stated so they are decisions, not drift:

- **Mask sits in grey**, because seat 211 declared it there and
  agent-220's grey row is seat 211. Moving mask to post_token
  would change rank order only, never `F_unique`; if seat 361's
  tier table rules otherwise, re-ranking is mechanical from the
  script's per-family rows, but the union count stands.
- **Literal-token frames are excluded and counted separately**
  (seats 196/213/215 precedent); they can never be Base58-clean,
  so exclusion moves denominators, never `F_unique`.
- **Post_token has no M/G/N controls** (seat-215 construction).
  The script reports those cells `absent=1`, never zero-filled
  into a pooled control rate. Its D4 baseline is its own two
  shuffled controls.
- **Cap admission is round-robin across sources** (real, M, G, N,
  shuffled, word_shuffled), first-seen order within a source, so
  a binding cap spreads truncation instead of starving the last
  control (seat-212 lesson). At one length the census is expected
  to sit far under 20,000 — that is an expectation, not a claim;
  the printed `truncated` decides.

Controls are measured on the identical pipeline, reported per
family × source (distinct generated/censused, `F_clean`, clean
rate) and as per-source `F_unique`, **never merged with real and
never admitted to search** (agents 190/196/210/220). A clean-count
excess is never signal; a deficit removes nothing (D4).

## 2. Pricing and band caps (arithmetic, labelled as such)

Agent-220 §1 / agent-319 §1, restated for R3: ungated placements
p = 2..10, `P_eff = 9`, baby `b = 26` (2 GiB table class,
agent-203), `log2 M(35) = 256 − 5.858·35 = 50.97`:

```
G = log2 F_unique + log2 9 + 50.97 − 26 = log2 F_unique + 28.1399
baby builds = 9 · 2^26 insertions (one per placement)
```

Prefix placements (p = 0, 1) and checksum-tail placements
(p = 11..17) are attainability-gated, priced separately per
gate-passer, and **not** in these caps (seat 368 owns tail
pricing). A Run C scope statement must declare them in or out;
silently adding them changes the claim (D7).

| Band variant | Cap F (exact floor) | G at cap | G at cap+1 | Reading |
|---|---:|---:|---:|---|
| frozen ≤32 | 14 | 31.95 | 32.05 | same-session (Run-A class) |
| frozen ≤35 | 116 | 35.00 | 35.01 | deliberate long session; whole union iff F ≤ 116 |
| tiled ≤32 | 27 | 31.98 | 32.04 | conditional on tiling re-freeze + re-proof |
| tiled ≤35 | 218 | 34.99 | 35.00 | conditional; ≈1.88× the fragments, or ≈53% steps — not both (319) |

These caps are arithmetic on the frozen model, asserted as
self-tests in the script; they are not measurements. The
benchmark-measured giant-step rate at `b = 26` on the owner PC,
not this table, converts exponent to hours (agent-319 §2 item 5).

## 3. Rank order and the cut

Fragments are ranked inside the script (strings never leave the
process; only counts and cut attributes print), agent-220 R3
literal order:

1. **Family prior** of the best family producing the fragment:
   grey > post_token > scan > mirror.
2. **Multiplicity** across the four independent families,
   descending (D5).
3. **D4 control-excess flag** of the best family: binomial upper
   tail of the family's real clean count at its pooled same-family
   control clean rate, Bonferroni over the 4 family cells at
   L = 35, flag iff corrected p < 0.001. Interpretation declared:
   D4 is a tiebreak inside the R3 order, not a tier jump over
   family prior, because R3 lists the order explicitly; D4's
   "promotes within its tier" is satisfied at tiebreak strength.
   If the coordinator rules D4-first, that is a new declared
   decision and the cut must be recomputed, not eyeballed.
4. **First-seen generation order** (deterministic, reproducible;
   cross-family interleaving cannot affect the cut because keys
   1–3 already separate families).

For each of the four band variants the script prints: cap,
admitted count, **deferred count**, whole-union flag, admitted
and deferred composition by family and by multiplicity, and the
cut neighbourhood (family + multiplicity of last admitted and
first deferred). It also prints a multiplicity-first sensitivity
ordering per band (`admitted_set_differs_by` = how many admitted
fragments would change) — counted so the ordering choice's cost
is known, adopted only if declared.

Reading the outcome, pre-registered:

- **`F_unique ≤ 14`:** whole union is same-session class; R3 is a
  cheap add-on after Run B, deferred = 0 at every band.
- **15–116:** whole union inside the long-session band frozen;
  deferred = 0 at ≤35, positive at ≤32 (the same-session subset
  price, if the owner caps hours there — agent-319 variant (b)).
- **`F_unique > 116`:** subset by rank to 116 frozen (218 tiled
  if adopted); deferred = `F_unique − cap`, reported in the first
  sentence of any R3 verdict. A subset null is partial closure:
  exactly the admitted fragments × p = 2..10, no wider.
- **`F_unique = 0` with truncated = 0:** R3 is empty as a result
  (D1 for these extract forms at L = 35), zero session cost.
- **Any `truncated > 0`:** all counts are lower bounds; admission
  may be priced on admitted counts but closure scope is void
  until the census is re-run split or with a raised cap at
  truncated = 0 (D2). The script prints this scope line itself.

Subsumption (D6) is not netted here: an L35 null closes longer
fragments containing it at the offset, and Run B nulls close
nothing at L35. Overlap/subsumption accounting against R1/R1b/R2
is seats 362–364/369; R3 admission counts above are pre-netting
and must not be quoted as post-netting closure.

## 4. What CI must return (coordinator fill-in, verbatim)

From `check_365_r3.py` output, no estimated cells:

- `union source=real … F_unique=… truncated=…` — the headline.
- Per-source control `F_unique` (M/G/N/shuffled/word_shuffled)
  and per-family × source rows with denominators.
- Family overlap matrix (real clean), novel contribution per
  family in prior order, multiplicity histogram m1–m4.
- D4 row per family: expected, excess, p, Bonferroni p, flag,
  control sources used.
- `admission` + `cut` + `sensitivity` lines for all four bands:
  admitted, **deferred**, compositions.
- `total … truncated=… oracle_checked=0 hits=0` and the
  `verdict_scope` line.

If any line is missing because CI failed, the seat is unmeasured,
not approximately measured: fix in CI, do not fill from this file.

## 5. Prerequisites before any R3 session (unchanged from 319 §5)

Run A completed null and Run B completed or formally deferred
tier-by-tier; measured table above with `truncated = 0`; solver
proven at L35 shape including synthetic planted recovery,
negative control, checkpoint exact accounting, sealed-hit
protocol, census assertion with Run C's own `--expect-*` counts
(never adjusted on the owner PC); benchmark at `b = 26` projecting
the declared scope inside the owner's hour/RSS caps; declared
scope fixed pre-run (counts, placements incl. gate-passers in/out,
tiling on/off). A hit stops everything under the sealed-hit
protocol; tier/family of a hitting fragment is not reported.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Measured `F_unique`,
admitted, and deferred counts are pending batch-37 CI and are not
quoted here; band caps in §2 are model arithmetic, labelled as
such, with exact-floor correction to agent-319's rounded ≤15/≤28
same-session landmarks (14/27 strict).

## Next step (exact)

Coordinator: (1) wire `tools/ci/check_365_r3.py` into batch-37 CI
(counts only, cap stated, controls mandatory) and report the CI
verdict; (2) on green, fill §4 verbatim into the batch-37 tier
table (seat 361) and the deferred-row ledger (seat 369) — R3 row:
`F_unique`, G frozen/tiled, admitted/deferred at frozen ≤35 as
the primary line, other bands as variants; (3) carry the deferred
count, not just the admitted count, into any Run C owner brief
(agent-319 §6 form). Owner: no action from this seat; Run C
approval stays gated on Run A/B verdicts + these counts + the
`b = 26` benchmark.
