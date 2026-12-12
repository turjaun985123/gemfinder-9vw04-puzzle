# Agent 319 — Run C decision pricing: R3/R4 session cost vs closure value (owner brief)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Pricing/decision brief only: no search, no local run, no candidate,
fragment, or scalar constructed or oracle-checked, no author contact,
no shared-file edit, no commit from this seat. This seat writes only
this file, and **does not authorise Run C** — Run C is a separate
owner decision (agent-220 §6), taken after Run B's verdict with the
measured R3/R4 counts in hand. Those counts do not exist yet (§2);
everything below is therefore a price *function* plus labelled
scenarios, never a quoted census.

Sources read: `agents/ROSTER4.md` (batch-32 seat list; batch-37
seats 361/365/366/368/369 own final tier admission), agent-210
(frozen Run A spec, §3 gates, §5 runtime model, §6 reading rules),
agent-220 (tiers R0–R6, pricing model §1, placement sets §3,
decision rules D1–D8, sequencing §6), agents 203/207 (baby-table
memory, rate model), agent-289 via agents 295/296 (negation tiling
repricing, solver gates G7–G9/G11 open), agent-295 (grey very weak,
illustrative posterior ≈0.03–0.07), agent-298 (Decisions A/B/C,
unapproved), agent-300 §0/§2 (state entering Round 4; Run B/C tiers
unfinalised as measured counts), batch-31 README (10/10 ran,
cumulative 310, INTAKE-NOT-LANDED, LR = 1, CI 48931955339 GREEN).

**Sibling status at writing:** `experiments/batch-32/` was empty —
seats 311–318 and 320 had not landed. In particular seat 312
(negation-tiling re-freeze), seat 313 (checksum/tail gate), seat 316
(benchmark protocol), seat 317 (checkpoint/sealed-hit), and seat 318
(Run B pack) may sharpen or replace numbers below; none is assumed,
pre-counted, or interpolated here. Where tiling matters, both the
frozen-spec price and the tiled-if-adopted price are shown.

## Owner brief, one screen

**Recommendation: do not approve Run C today, and do not bundle it
into any Run A/B approval. Approve at most the decision rule in §6,
to be executed only after (i) Run A and Run B complete as nulls,
(ii) the measured, deduplicated R3/R4 counts exist with
`truncated = 0`, and (iii) a benchmark on your PC converts exponent
to hours. On today's record Run C cannot even be sized: nobody has
published the length-35/34 unique clean counts it would search.**

What Run C is (agent-220 §4/§6): the first expansion tier that can
consume a long session, searched only after Run A (R0, L = 36,
F = 169) and Run B (R1 L37–40 + R1b new L36 + R2 L41–44
gate-passers), in that order, never merged into their counts.

- **R3** — length-35 fragments, ungated placements p = 2..10
  (9 placements). Whole union only if it prices inside the
  deliberate-long-session band (total exponent ≤ 35); otherwise a
  rank-ordered subset (family prior grey > post-text/token-frame >
  scan-semantics > mirror/dihedral, then multiplicity, then control
  excess), remainder **deferred, not closed**, count recorded.
- **R4** — length-34 fragments, p = 2..11 (10 placements), top
  fragments only, and only if admitted: multiplicity ≥ 2 across
  independent families (D5) **or** a D4 control-excess flag
  (Poisson/binomial upper tail < 0.001 after Bonferroni). No
  qualifier ⇒ R4 is empty, and that is a result, not a gap — at
  zero session cost.

The price cliff in one line: each character below 36 multiplies
the giant side by ≈58 at fixed baby size (agent-220 §1), so one
length-34 fragment costs ≈64× the giant steps of one length-35
fragment (58 × 10/9 placements), and a single admitted R4 fragment
(giant ≈2^34.15 frozen) costs more session than the first 15 R3
fragments combined (≈2^32.05). R3 is a purchasable session; R4 is
a purchasable *fragment*, and should be judged one at a time.

| If the measured count turns out to be… | Giant steps (frozen / tiled) | Session class | Brief's advice |
|---|---|---|---|
| R3 `F_unique` ≤ 15 (≤ 28 tiled) | ≤ ≈2^32.0 | Same-session (Run-A class) | Cheap add-on after Run B; approve under §6 rule |
| R3 `F_unique` 16–116 (29–218 tiled) | 2^32–2^35 | Deliberate long session | Explicit approval + bench-projected hours required |
| R3 `F_unique` > 116 (> 218 tiled) | subset capped at 2^35 | Long session, partial closure | Subset by rank; deferred count is part of the verdict |
| R4: 0 qualifiers | 0 | — | Empty as result; spend nothing |
| R4: 1 qualifier (≤ 3 tiled at band cap) | ≈2^34.15 / ≈2^33.24 per fragment | Long session per fragment | Approve per fragment, only with admission evidence in hand |

Closure value, honestly: a hit solves the puzzle outright
(prize recorded 0.0202076 BTC, README) and is decisive regardless
of controls — chance-hit measure at the R3 band cap is ≈2^61.0
against a 2^256 space, negligible. But the prior is background:
grey never beat controls (F = 169 real vs 202/254/267/228), its
nine residual cells are null, illustrative posterior ≈0.03–0.07
(agent-295), and no fragment is known true. The modal outcome is
a null whose entire value is closing exactly the searched unique
fragments × placements — no wider (agent-210 §6, agent-220 §6).
Run C buys the *shortest, most expensive, least specific*
fragments in the tier design, after the cheaper and more specific
ones (Runs A/B) have already had their chance. That sequencing is
correct; it also means Run C's expected value is the lowest of
the three runs per session hour, and it should be priced as
closure, not as a solve attempt with meaningful hit probability.

## 1. Pricing model (agent-220 §1, restated for R3/R4)

For fragment length `L`, deduplicated clean count `F_unique`
(gross counts price nothing, agents 219/220), searched placements
`P_eff`, baby-table log2 size `b`:

```
log2 M(L)  ≈ 256 − 5.858·L        L=35 → 50.97    L=34 → 56.83
giant exponent G = log2 F_unique + log2 P_eff + log2 M(L) − b
baby builds      = P_eff · 2^b insertions   (one build per placement)
total exponent   = logsumexp(log2 P_eff + b,  G)
```

Budget bands fixed by agent-220 §1: total ≤ 32 same-session;
32–35 deliberate long session (owner approval + benchmark
projection); > 35 no union run — subset by rank until ≤ 35 or
defer. For L ≤ 35 the baby cap binds: `b = 26` (2^26-entry table,
2 GiB in agent-203's hash format, against ≈6.7 GiB usable RAM on
the owner PC), so `G` is the verdict and there is no larger-table
escape inside the declared memory envelope.

Ungated placement sets (agent-220 §3): R3 `P_eff = 9`
(p = 2..10), R4 `P_eff = 10` (p = 2..11). Prefix placements
(p = 0, 1) and checksum-tail placements (R3 p = 11..17;
R4 p = 12..18) are attainability-gated, gate-tested first, and
priced separately per gate-passer count — they are **not** in the
prices below, and their counts do not exist yet (seat 313 this
batch, seat 368 in batch 37). A Run C approval must state whether
gate-passers are included at their own priced counts or excluded
by declaration; silently adding them changes the claim (D7).

Substituting:

```
R3:  G = log2 F_unique + 3.170 + 50.97 − 26 = log2 F_unique + 28.14
     baby builds 9 · 2^26 = 2^29.17 ≈ 6.04×10^8 insertions
R4:  G = log2 F_unique + 3.322 + 56.83 − 26 = log2 F_unique + 34.15
     baby builds 10 · 2^26 = 2^29.32 ≈ 6.71×10^8 insertions
```

Baby builds are negligible beside the giant side everywhere
except a near-empty R3 (at `F_unique = 1`, R3 giant 2^28.14 is
below its own baby builds; total ≈2^29.7 — still same-session).
Peak memory is one 2 GiB table at a time if placements run
sequentially and tables are rebuilt/discarded (agent-203);
running R3 then R4 in one session is ≈1.28×10^9 baby insertions
across 19 builds, not a bigger table. No RSS cap is frozen for
Run C in the record (Run A's 4096 MiB cap, agent-210 §4, is the
obvious declared starting point, to be confirmed in the run spec,
not assumed here).

**Negation tiling (agent-289, via 295 §3 / 296 §2):** if seat 312
re-freezes the solver with diagonal tiling, the giant side falls
by ≈0.91 bits (≈1.88×) wherever the block-row count `C` is large,
at unchanged baby size and unchanged null scope. Agent-295
explicitly routes applying that factor to R3/R4 through a declared
decision — tier boundaries do not move by arithmetic drift
(agent-220 D8). Prices below therefore carry both columns; the
tiled column is conditional on 312's re-freeze **and** on the
synthetic re-proof agent-296 gates as G7. Tiling buys either
≈1.88× more fragments at the same band cap or the same fragments
in ≈53% of the giant steps — not both.

## 2. What is not known, and why no total can be quoted today

1. **`F_unique` at L = 35 and L = 34 is unpublished.** Batch 22
   censused expansion families (grey L29–40 design, scan,
   mirror/dihedral, post-text/token-frame; CI 48926232343 GREEN),
   but the batch-22 README records only the reproduced L = 36
   anchor (F = 169 vs controls 202/254/267/228), a seat-211
   expansion **truncated at cap**, and dedupe duplicate excess
   (161) — not the filled ranked table agent-220 §2 required.
   Agent-295 §1 names this gap explicitly; agent-300 §2 item 8
   routes final tier counts to batch 37 (seats 361/365/366), with
   seat 318/320 this batch packaging Run B and the gate table.
   Any Run C total quoted before those counts exist would be an
   estimate wearing a measurement's clothes.
2. **Truncation voids closure scope (D2).** If any contributing
   census row still has `truncated > 0` when Run C is proposed,
   its count is a lower bound: the admitted subset may be priced
   and searched, but no closure claim may quote the row until the
   census is re-run split or with a raised cap at
   `truncated = 0`. The owner should see the truncation count
   printed beside every R3/R4 row before approving (agent-220 §2
   input contract: distinct generated/censused, `F_clean`,
   control denominators, gate-pass counts, `F_unique`, overlap
   matrix, multiplicity histogram — a row missing a field is
   unranked, never interpolated).
3. **R4 admission evidence does not exist yet.** Multiplicity
   ≥ 2 across independent families and D4 control-excess flags
   both need the dedupe/overlap and control-denominator artefacts
   above (seats 365/366). Until then R4's size is unknown in the
   strongest sense: it may legitimately be zero.
4. **No compiled solver exists** (agent-296 G7/G8 OPEN: `mitm36`
   is a spec, `tools/ci/` holds synthetic proof scripts). Run C
   inherits every Run A gate — synthetic end-to-end recovery,
   negative control, checkpoint totals, sealed-hit protocol,
   census assertion with its own `--expect-*` counts — plus
   re-proof at L = 35/34 shapes and `b = 26`. A null from an
   unproven L35/L34 code path closes nothing (agent-210 verdict,
   generalised).
5. **No measured rate exists.** Agent-207 is a model; agent-210
   §5's rate classes are planning figures. Worse for Run C
   specifically: those classes were modelled around a 2^24-entry
   table, while Run C's 2^26 table is 2 GiB of random-access
   lookup, and agent-207 already warns the rate may sag as the
   table grows. The benchmark gate must therefore measure at
   `b = 26`, on synthetic data, on the owner PC (seat 316's
   protocol), before any hour figure in §3 is treated as a
   commitment. Exponent is the honest unit until then.

## 3. Session cost: scenarios (labelled, not predictions)

Giant-step counts from §1's formulas; hours from agent-210 §5's
model rate classes (aggregate giant steps/sec: 0.3M slow
compiled/lookup-bound, 1M compiled few threads, 3M compiled
6 threads, 10M well-optimised). Baby-build time is excluded —
unmeasured, minutes-class in compiled code by agent-210 §5's
accounting for Run A, but 19 builds at 2^26 must be benched, not
assumed. Checkpoint/resume (agent-209 design, seat 317
re-verification) is mandatory at these sizes: an interrupted
Run C without exact completed = planned accounting is no verdict.

### R3 (L = 35, 9 placements, b = 26)

| Scenario `F_unique` | G frozen | Giant steps | 0.3M/s | 1M/s | 3M/s | 10M/s | Reading |
|---:|---:|---:|---:|---:|---:|---:|---|
| 15 | 32.05 | 4.4×10^9 | 4.1 h | 1.2 h | 25 min | 7 min | Band ≤32 edge; same-session |
| 50 | 33.78 | 1.47×10^10 | 13.6 h | 4.1 h | 1.4 h | 25 min | Long session |
| 116 | 35.00 | 3.44×10^10 | 31.8 h | 9.5 h | 3.2 h | 57 min | Band cap; whole union iff F ≤ 116 |
| 200 | 35.78 | — | — | — | — | — | Over band: subset 116, defer 84 |
| 500 | 37.11 | — | — | — | — | — | Over band: subset 116, defer 384 |

Tiled-if-adopted: subtract ≈0.91 from G, or equivalently the
same rows hold at `F_unique` ≈ 28 / 94 / 218. The scenario rows
are arithmetic landmarks (band edges and round counts), **not**
a forecast of the census: shorter extracts pass Base58-clean
more easily per distinct string, but distinct-string counts,
family mix, dedupe, and the seat-211 truncation are all
unmeasured in the record this seat can cite, so no expected
`F_unique` is stated.

### R4 (L = 34, 10 placements, b = 26)

| Admitted fragments | G frozen | Giant steps | 0.3M/s | 1M/s | 3M/s | 10M/s | Reading |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | — | 0 | 0 | 0 | 0 | 0 | Empty as result |
| 1 | 34.15 | 1.91×10^10 | 17.7 h | 5.3 h | 1.8 h | 32 min | One fragment, long session |
| 2 | 35.15 | 3.82×10^10 | 35.4 h | 10.6 h | 3.5 h | 64 min | Over band frozen; tiled G ≈ 34.24 |
| 3 | 35.74 | — | — | — | — | — | Over band frozen; tiled G ≈ 34.82, at cap |

Tiled-if-adopted admits up to 3 fragments inside the ≤35 band
where frozen admits 1 (agent-220's ≈1.6 at G ≤ 35). This is the
one place tiling changes a *decision*, not just a duration: if
exactly 2–3 fragments qualify for R4, the frozen spec forces
choosing between them or breaching the band, while the tiled
spec searches all qualifiers. Conversely, if the owner prefers
the untiled solver's existing CI evidence over re-proof
(agent-296 notes this is legitimate), R4's price is the frozen
column and its admission cap is 1 — stated now so it is a choice,
not a surprise.

**Placement restriction is the other price lever, and it narrows
the claim.** Searching one declared motivated placement instead
of the full ungated set divides giant steps by 9 (R3) or 10 (R4)
— e.g. one R4 fragment at one placement is G ≈ 30.83 frozen,
same-session class. But the null then closes that fragment at
that placement only (D7: a reduced placement set is a different
claim, declared with its exact set before the run). This brief
prices the full-set claim as the default because that is what
agent-220 ranked; a motivated-placement R4 is a legitimate
cheaper decision the owner may substitute explicitly, with the
narrower closure quoted verbatim in the verdict.

**Combined Run C at both caps** (R3 subset 116 + R4 1, frozen):
giant ≈ 3.44×10^10 + 1.91×10^10 ≈ 5.35×10^10 ≈ 2^35.64 —
≈49.5 h / 14.9 h / 5.0 h / 1.5 h across the model rate classes.
Tiled at the same fragment counts: ≈2.85×10^10 centres, roughly
half. Tiled at both caps (218 + 3 fragments): ≈6.87×10^10
centres for 1.88× the closure. For scale, frozen Run A is
3.07×10^9 giant steps and tiled Run A ≈1.63×10^9 (agents
210/295): a capped Run C is ≈17× frozen Run A, ≈33× tiled
Run A. Nobody should approve it in the same breath as Run A.

**Converting an hour cap to a fragment cap** (the form the owner
decision should actually take, once the bench rate `r` is
measured): max giant steps = `r × hours × 3600`; R3 admits
`F_unique ≤ 2^(log2(r·hours·3600) − 28.14)` frozen
(+0.91 in the exponent if tiled), further capped by the ≤35
band. Worked examples at model rates, frozen: 4 h at 1M/s
(1.44×10^10 steps, 2^33.75) admits R3 `F_unique` ≤ 48; 4 h at
3M/s exceeds the band cap, so the band, not the clock, binds.
The band is a programme convention; the hour cap is the owner's
real constraint, and §6's rule asks for both.

## 4. Closure value: what a null buys, what it does not

**Buys, exactly:** every searched unique L35 fragment dead as a
scalar-zone WIF fragment at p = 2..10, and every admitted L34
fragment dead at p = 2..11 (agent-220 §6 reading rules), quoted
with searched/deferred counts and no wider. Two structural
bonuses, both bounded:

- **Subsumption flows short → long (D6).** If a longer fragment
  contains a searched L35/L34 fragment at offset `d`, the short
  null closes the longer at `p + d`. But Run B runs *before*
  Run C, so by the time Run C nulls, the L37–44 rows it could
  retroactively shrink are already searched or deferred; the
  bonus is real only against Run B's deferred remainder, and
  only for subsumption pairs the dedupe census actually records
  (counts unpublished, §2). The converse is false and cuts the
  other way: Run A/B nulls close **nothing** at L35/L34, which
  is precisely the residual Run C exists to spend on.
- **Tier exhaustion.** A completed R3 (whole union, not subset)
  plus an empty-or-completed R4 leaves L ≤ 33 as the only
  unsearched fragment lengths, already priced dead as a union
  lane (R5: no union, no subset; single-fragment exception only
  at multiplicity ≥ 3 with its own declared decision) and
  L24–28 excluded outright (R6, seat 217). Run C is therefore
  the last fragment-tier spend the design contains; after it,
  the fragment lane is closed as enumerated and only a new
  fragment *source* (author parameter, breakdown yield,
  separation) reopens it (agent-300 §1).

**Does not buy:** any demotion of the grey-map hypothesis itself
(fragment null ≠ grey kill, agents 195/210/295), any movement in
the K 6.4 / P 5.5 / N 88.1 judgement weights beyond the
once-per-batch Δ discipline, closure of deferred subset
remainders, prefix/tail placements not declared and searched,
preimage/hash-input forms, or undeclared configs. A subset R3
null is explicitly partial: the deferred fragments are exactly
as live after the run as before, and the verdict must carry
their count in its first sentence.

**Hit value vs hit probability, kept separate.** A hit or
relation hit at any tier is the solve, full stop, under the
sealed-hit protocol (token + counts only leave the machine; key
never printed, committed, or logged). But nothing in the record
raises L35/L34 extracts above background: census counts at or
below controls, grey posterior ≈0.03–0.07 illustrative, no
control-excess or multiplicity evidence yet for any specific
short fragment. R4's admission gates are the design's answer to
this — a lone length-34 fragment with neither multiplicity nor
control excess does not spend a long session (agent-220 §4) —
and this brief endorses holding that line even if R4 comes back
empty. The honest pitch for Run C is *finishing the fragment
lane's closure*, purchased with session hours, after the cheap
tiers. If that closure is not worth the hours in §3, declining
Run C and recording the deferral with counts is a complete and
respectable decision (agent-298: doing none of the decisions by
default is also a decision, recorded as one).

**Opportunity cost.** Run C hours compete with Decision A (the
author ask — still the only named action that can reach the
LR ≥ 20 / ≥ 30 flip thresholds, agent-298) only in owner
attention, not in mechanism: they are independent, and neither
gates the other. They do compete with the breakdown watch
(Decision C): if a parameter-bearing breakdown lands before
Run C executes, it pre-empts the roster and may reprice or
replace R3/R4 entirely (agent-300 §3 pre-emption; batch 31
intake protocol). Approving Run C *conditionally* (§6) rather
than *immediately* keeps that option value for free.

## 5. Prerequisites before any Run C session (all must hold)

1. **Run A completed** (null; a hit stops everything) under
   agent-210 §6 reading rules, and **Run B completed or formally
   deferred** tier by tier under D7 — Run C never jumps the
   queue, and its counts are never merged with theirs.
2. **Measured tier table in hand:** per-row `F_unique`, `P_eff`,
   total exponent, searched/deferred counts, truncation counts,
   control denominators, multiplicity and overlap accounting
   (agent-220 §2 contract; seats 361/365/366/369, packaged by
   seat 320's gate table). Rows missing fields stay unranked.
3. **R4 admission evidence** per fragment (multiplicity ≥ 2
   independent families, or D4 flag with denominators), or R4
   declared empty.
4. **Solver proven at Run C shapes:** compiled giant loop,
   synthetic planted recovery at L = 35/34 including edge
   placements, wrong-fragment negative control with
   completed = planned, checkpoint/resume exact accounting,
   sealed-hit protocol embodied, census assertion with Run C's
   own `--expect-*` counts (never adjusted on the owner PC to
   make a run start, agent-210 §6). Tiled variant additionally
   needs seat 312's re-freeze + agent-296 G7 re-proof.
5. **Benchmark gate passed at `b = 26`** on the owner PC:
   measured giant-step rate and peak RSS project the declared
   scope inside the owner-approved hour cap (§6) and RSS cap.
   If the projection exceeds the cap, subset by rank or defer —
   do not silently start a multi-day run (agent-210 §3 rule,
   generalised).
6. **Declared scope before starting:** exact fragment counts,
   placement sets (including whether prefix/tail gate-passers
   are in, at their priced counts), baby size, tiling on/off,
   hour/RSS caps, exit-code and reading rules. Scope fixed
   pre-run is what makes the null's meaning exact; a fast bench
   does not authorise post-hoc expansion (agent-210 §5).

## 6. The decision, in approvable form

> **Owner line (Run C, conditional — not for execution today):**
> "Run C (R3 length-35 subset/union, then R4 length-34 admitted
> fragments only) is approved **in principle**, to execute only
> after Run A and Run B complete as nulls, the measured
> deduplicated counts with `truncated = 0` are presented, and a
> benchmark on my PC at baby 2^26 projects the declared scope
> inside **[owner sets: hour cap]** and the declared RSS cap.
> Scope cap: total exponent ≤ 35 per tier, subset by the
> pre-registered rank order if over, deferred counts reported.
> R4 runs only for fragments with multiplicity/control-excess
> admission evidence shown to me. Tiled solver **[owner picks:
> allowed if re-frozen and re-proven / frozen spec only]**.
> If any prerequisite fails, Run C defers and the deferral is
> recorded with counts. Approve the rule / decline / defer
> entirely?"

Cheaper variants the owner may substitute explicitly, each with
its narrower closure stated in the verdict: (a) R3 only, R4
declined regardless of qualifiers; (b) R3 capped at exponent
≤ 32 (same-session subset, larger deferred remainder);
(c) R4 motivated-placement only (≈÷10 giant steps, single-
placement closure); (d) decline Run C outright and close the
fragment lane as "searched through Run B, R3/R4 deferred with
counts" — a final state, not a failure.

What this brief advises against, in all variants: approving
Run C before Run A/B verdicts exist; approving it on estimated
counts; breaching the ≤35 band to avoid subsetting; searching
controls (never, agents 190/196/210/220); and quoting any Run C
null wider than the searched unique fragments × declared
placements.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Cumulative programme
state cited: 310 seats (batch-31 README, CI 48931955339 GREEN,
INTAKE-NOT-LANDED); Run A frozen and unrun, solver unbuilt
(agent-296), Run B/C counts unmeasured (§2). All exponents and
hours above are arithmetic on agent-220 §1's model and
agent-210 §5's rate classes — labelled model, not measurement.

## Next step (exact)

Coordinator/seat 320: carry into the batch-32 synthesis (i) Run C
**not approved, not sized** — decision rule §6 drafted, execution
gated on Run A/B nulls + measured `F_unique` table + `b = 26`
benchmark; (ii) the two decision-relevant unknowns in order —
measured R3 `F_unique` (whole-union vs subset vs same-session)
and R4 qualifier count (0 = free empty tier; 2–3 = tiling decides
admission at band cap); (iii) seat 312's tiling verdict applied
to §3's columns by declared re-freeze or not at all. Batch 37
(seats 361/365/366/368/369) owns producing the counts this brief
prices. Owner: no action required today; §6 is ready to approve,
amend, or decline whenever Runs A/B make it live.
