# Agent 249 — Retrofit likelihood synthesis (Batch 25, seat 249)

Status: **NOT SOLVED. Candidates checked: 0. Hits: 0.**
Simulation-only synthesis: `tools/ci/check_249_retro.py` (written,
syntax-checked, **not run locally**; CI only, counts/statistics only,
15,000 simulated draws ≤ 20,000 cap). No candidate constructed,
checked, or printed. Sources read for this seat, by assignment:
agent-191 (ranking v2), agent-198 (decision pack v2), batch-23 README,
batch-24 README. Batches 21–22 and sibling Batch-25 seats are **not**
in the assigned sources; §6 gives the fold-in rule for them. Nothing
below asserts their results.

**Verdict up front: the operational null carries ~83%, key-first
retrofit ~10%, puzzle-first ~6–7%. Key-first is the best
fixed-construction model and still a clear minority. The digit-generator
fingerprint — the most precisely measured evidence in the programme —
is nearly non-discriminating between the three models. Batch 26 flips
this only with a named, pre-registered, control-beating result or a
parameter-bearing author answer (§5); another null enumeration batch,
another fingerprint, or another theme hint cannot.**

## 1. Hypotheses (a partition, by construction)

Agent-191's rows overlap across axes; weights need a partition, so
this seat defines one operationally, by *solvability-as-intended ×
key origin*:

| Hyp. | Definition | 191/198 anchor |
|---|---|---|
| **K** key-first retrofit | A fixed intended extraction exists and is recoverable; the key pre-existed the grid (random single WIF, 2021 savings wallet repurposed 2024, grid built around the known WIF, token post-hoc) | 191 row 3; 187 Model II / 189 R1 via 191 |
| **P** puzzle-first | A fixed intended extraction exists and is recoverable; the secret was designed before funding (36-char frame `[head6][9vw04][middle20][9vw04]`, hashed; token/mask literal) | 191 row 5 (weak); 187 Model I / 189 R4 via 191 |
| **N** operational null | No recoverable fixed extraction as intended: fixed-but-flawed/underspecified with unverified endpoint, or no fixed solution | 191 rows 7+8 (186 models B ~50% + C ~30%) |

Note the deliberate re-cut: 186's model B (fixed intent, flawed
endpoint) sits in N here, because for planning what matters is
whether the intended path recovers the key, not whether intent
existed. A B-world where we guess the broken rule and repair the
endpoint ourselves would be scored, if it ever hits, as a solve —
not retroactively as K/P weight. Expert metering (186 model A, ~20%)
is the K∪P mass in the baseline mapping (§3b).

## 2. Evidence blocks and judgement scores

Eight blocks, log₁₀ likelihood scores (relative; only differences
matter). **These are judgement scores, not measured likelihoods.**
The simulation propagates that judgement uncertainty; it does not
convert opinion into measurement. Blocks are correlated (E3/E6/E7
especially), which is why §3 applies a correlation discount instead
of naive Bayes — undiscounted, the same table gives N ≈ 98%, which
is overconfidence, not information.

| Block | K | P | N | Basis (assigned sources) |
|---|---:|---:|---:|---|
| E1 wallet biography | +0.30 | −0.30 | +0.10 | Funded 2021, non-round amounts, spend + receive-reuse + inferred self-change, manual trim to just above 0.02 BTC before posting: savings wallet repurposed (191 row 3). Strains purpose-built puzzle wallet (row 5); N also repurposes, so only mildly K-specific |
| E2 token/mask structure | −0.20 | +0.35 | 0.00 | 20 grey digits = 20-char middle, 36-char mask, token twice, lowercase/`0`: all literal only under P (191 row 5); under K each is post-hoc selection/loose talk, a cost already partly paid by proven loose statements |
| E3 endpoint impossibilities | −0.35 | −0.35 | +0.40 | `0` "as is" in a WIF, 36-char "private key example", BSGS/rainbow named with zero parameters, "no software" contradictions standing two years (191 rows 7/9, 198 §1). A verified solve path predicts none of this |
| E4 grey extraction nulls | −0.30 | −0.40 | +0.30 | 960-combo cross-product, scan semantics, match-count, mirror variants, relabellings all null; grey never beat M/G/N/shuffled controls (191 row 1); batch-14 frame enumerations null (row 5, hence P lowest); batch-23 adds 9 residual cells null, 35,239 checked, hits 0. Capped: unspecified mechanism space is not exhausted, so this is −0.3/−0.4, not −2 |
| E5 digit-generator fingerprint | +0.10 | 0.00 | +0.10 | Conjunction fingerprint (lag-1–3 bans, +1:6 vs −1:28, ±3/±4 = 62.6%, gap clock, P-arc) with every sole-mechanism class killed (191 row 12); batch-24: simple Python/JS/numpy/spreadsheet/constrained models all rejected, generator CLOSED provenance-only, ~99k sim streams + 457,376 prefix trials, no full match. Two-stage programmatic construction fits K-encoding and N-flawed-code equally; digits known exactly, I(key; generator ID \| digits) = 0 absent a seed=key link. **Near-zero discrimination by design** |
| E6 hint behaviour | −0.20 | −0.20 | +0.35 | Bursts/silences, ~15/28 rows unfalsifiable, precise questions answered around, closeness claims zero progress weight (191 rows 7–9, 198 §1). Partially offset inside N: grey-map specificity cuts against pure improvisation (C), favouring B-within-N — it does not move mass to K/P |
| E7 theme demotions | −0.05 | −0.10 | +0.10 | Mirror imagery-only, rainbow vocabulary-only, Shanks pointer-only (191 rows 13–15). Small: largely the same evidence as E3/E6 re-seen from the mechanism side; P loses slightly more (rainbow-as-hash was its support) |
| E8 prize/theme consistency | +0.15 | +0.15 | −0.10 | Real, deliberately sized prize; themes consistent 720 days; spelling device pre-registered; grey-map correction volunteered (191 row 9, 198 §2A). Cuts against pure C; within N it favours B |
| **Sum** | **−0.55** | **−0.85** | **+1.25** | |

## 3. Two syntheses (double-counting discipline)

**(a) De novo** — flat prior, all 8 blocks, correlation discount
d = 0.5 on summed log₁₀ scores:
weights ∝ 10^(−0.275), 10^(−0.425), 10^(+0.625) →
**K 10.4%, P 7.3%, N 82.3%.**
This lands near 186's judgement (fixed ~20% / null ~80%) — a
calibration sanity check only. The block scores were written with
191 in view, so agreement is partly anchoring and must not be quoted
as independent confirmation.

**(b) Incremental (operative)** — baseline from 191/198 (expert ~20%
split K:P = 60:40 per row 3 > row 5; B+C ~80% → N), updated **only**
by post-191 evidence in the assigned sources, so E1–E8 are not
counted twice: batch-23 grey null Δlog₁₀ = (−0.10, −0.12, +0.08);
batch-24 generator closure Δ = (+0.02, 0.00, +0.02); discount 0.5:
**K 10.2%, P 6.5%, N 83.4%.**

The script asserts both point estimates, then Monte-Carlo-propagates
judgement error (per-block sd 0.15 log₁₀ + per-hypothesis latent bias
sd 0.10, so errors correlate within a hypothesis) over a
discount × LR-scale × prior grid. Pre-registered reading of its
output: report medians and p10–p90 per scenario and the rates
P(N top) / P(K > P); a scenario is not a finding, the *spread across
scenarios* is the finding. If CI point estimates differ from §3 by
>1pt, the script or this arithmetic is wrong — stop and reconcile,
do not average.

## 4. Sensitivity (analytic, stated before the run)

Discount (de novo, flat prior; LR-scale is degenerate with d —
only the product matters, which the grid will show):

| d | K | P | N |
|---:|---:|---:|---:|
| 0.35 | 16.5% | 13.0% | 70.5% |
| 0.50 | 10.4% | 7.3% | 82.3% |
| 0.65 | 6.1% | 3.9% | 90.0% |

Prior at d = 0.5: generous-fixed (K .35 / P .25 / N .40) →
K 9.5%, P 4.8%, N 85.8% (evidence dominates the prior). The
mapped-186 prior with all 8 blocks (K 1.8%, P 0.9%, N 97.3%) is in
the script as a stress bound only — it double-counts and is **not**
an estimate.

Leave-one-block-out (de novo, d = 0.5; script prints all 8):
N stays top under every single deletion (range 66–86%). The three
load-bearing blocks are E3 (drop → N 66.2%, K 19.8%, P 14.0%),
E4 (N 68.9%) and E6 (N 71.2%). Dropping E5, the generator
fingerprint, moves N 82.3% → 81.6% and K/P by ≤1pt — the formal
statement that generator work, however exact, does not price the
retrofit question. **K > P is fragile**: it rests on E1 alone —
drop wallet biography and the order flips (K 8.1%, P 11.4%,
N 80.6%). K-over-P is a one-block conclusion; N-over-both is a
three-block conclusion. Quote them with that difference attached.

## 5. Pre-registered Batch-26 flip criteria

From the operative posterior, odds are N:K ≈ 8.2, N:P ≈ 12.9,
K:P ≈ 1.6. A result flips the ranking only if its pre-declared
likelihood ratio clears the relevant odds; "interesting", "close",
and "clean-looking" are assigned LR ≤ 2 in advance and flip nothing.

**Flip to K on top** — requires LR ≥ 20 for K over N (tie at 8.2;
20 gives K ≈ 69%, a declaration-grade flip). Any one of:
(i) a pre-registered extraction outside the dead families whose real
lane separates from *each* of M/G/N/shuffled controls under 191 row
1's rule (declared metric, Bonferroni p < 0.001, excess ≥ 5, rate
ratio ≥ 3×) **and** whose output shape is WIF-like and case-resolved;
(ii) author answer: token taken from the key, or output = WIF /
WIF fragment ≥ 29 chars (198 §4 rows); (iii) a fragment-lane hit
(counts only, key never printed — that is a solve, weights collapse,
not a "flip" to debate).

**Flip to P on top** — requires LR ≥ 30 for P over N (tie at 12.9).
Any one of: (i) a head-6 rule sourced from published material,
stated before checking, whose framed lane separates from controls
or hits; (ii) author answer: token predates the grid **and** output
= ~36-char frame hashed to reach the WIF. Token-predates alone is
LR ≈ 3–5: it flips K/P order, not the top.

**Flip K/P order only** — LR ≥ 1.6 for P over K: e.g. token-predates
answer alone, a sourced head-6 rule with a null-but-separated frame
lane, or full spend-tx data refuting single-key handling (fresh-address
change reviving un-collapsed HD, 191 row 3 test c).

**Explicit non-flips, whatever their dress:** exact generator
reproduction without a seed=key/payload link (provenance, E5);
a Base58-clean census passer (controls pass at the same ~2–6%);
near-miss/checksum-close outputs in hash lanes (avalanche — no
near-signal exists); theme hints, closeness claims, GIFs (LR = 1,
198 §4); another fingerprint metric against iid (straw null);
mirror/rainbow/Shanks variant seats without their 191 revival
conditions.

**Confirm-and-park:** a Batch-26 null batch (≤ 20,000 cap, controls
declared) moves Δlog₁₀ N by at most +0.05 — pre-capped so repeated
nulls cannot grind N to 100% by re-spending narrowed space. Author
deflection/refusal of the dummy-example ask: Δ = (−0.10, −0.10,
+0.15) once, then park per 198 §2B/§4. Silence: no update.

**Batch-26 design constraint implied by the above:** undirected
enumeration has no path to LR 20 — its modal outcome is the capped
+0.05 null update. A justified Batch 26 is either (a) one named
mechanism with a declared separation metric and controls, sized to
that mechanism, or (b) no batch, with the author ask (198 §3) as the
only live instrument. Anything else spends the most to move the
weights least.

## 6. Limitations and fold-in rule

- Scores are one seat's judgement anchored on 191/198; the Monte
  Carlo spread measures judgement sensitivity, not sampling error.
  A second seat re-scoring blocks blind to §2 would be a real check;
  re-running this script is not.
- Batches 21–22 (seats 201–220) and Batch-25 siblings are outside
  the assigned sources. Fold-in, pre-registered: a closed-null
  fragment/census lane from those batches applies Δlog₁₀ K ∈
  [−0.15, −0.05], P ∈ [−0.05, 0], N ∈ [0, +0.05] once — it cannot
  flip N off the top and at most narrows K:P toward parity; a hit
  or control separation there is judged by §5's LRs, not by this
  paragraph. Coordinator: apply before quoting §3b as current.
- N is a composite (B vs C unseparated). Nothing here prices
  B-vs-C; only the author ask does (198 §4).

## Candidates / hits

- Candidates checked by this seat: **0**. Hits: **0**.
- Simulated draws in script: 15,000 ≤ 20,000 cap; counts/statistics
  only; no candidate constructed or printed.

## Verdict

Retrofit (K ≈ 10%) beats puzzle-first (P ≈ 6–7%) on wallet
biography alone, and both lose decisively to the operational null
(N ≈ 83%) on endpoint impossibilities, exhaustive grey nulls, and
hint behaviour — three independent-ish blocks, robust to discount,
prior, and any single deletion. The generator fingerprint, batch-24
closure included, is provenance and moves nothing. This synthesis
changes no lane's status: it prices why 191/198's recommendation
(author ask + bounded lanes + park) is the only Batch-26 shape with
a path to flipping the weights, and fixes in advance what "flip"
must mean so the next batch cannot move the goalposts.

## Next step

Coordinator: run `tools/ci/check_249_retro.py` in the Batch-25 CI
share and read it through §3–§4 (point estimates must match §3;
report scenario spread, P(N top), P(K > P)). Fold in batches 21–22
per §6 before quoting operative weights. Batch 26 only under §5's
design constraint; otherwise send the 198 §3 author message and park.
