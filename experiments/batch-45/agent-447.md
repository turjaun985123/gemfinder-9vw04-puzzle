# Agent 447 — Run C (R3/R4) decision pricing refresh: owner decision brief

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Pricing/brief seat only: no search, no local build/test/grind, no
fragment/candidate/scalar constructed, printed, or committed, no
author contact, no shared-file edit, no commit from this seat.
This brief is for the coordinator/parent; it asks the owner nothing
directly and authorises nothing.

Sources read: batch-37 README (TIER-TABLE-FINALISED, CI 48933814407
GREEN, truncated=0), agent-365 (R3 admission/bands), agent-366 (R4
admission routes), agent-369 (deferred ledger law), batch-39 README
+ agent-388 (Gate B decision brief, G8/G9/G11, sealed-hit protocol),
batch-44 README (MAINTENANCE-CARRIED, CI 48935520090 GREEN, exit-code
table updated to 0/2/3/4/5). Programme state carried verbatim:
cumulative 440 agents at batch-44 close, weights K 6.4 / P 5.5 /
N 88.1, Gate A UNAPPROVED, **Gate B NO-GO, solver UNBUILT, Run A
NOT STARTED**.

## Headline

**Run C is NOT authorised and is not authorisable today.** There is
no solver to benchmark (G8/G9 open), so every figure below is a
session-cost exponent on the frozen pricing model, not hours. On
measured counts, the only Run C purchase that fits a declared
session band is an **R3 subset**; R4's 143 qualifiers are **not a
session** (frozen total exponent ≈41.31, ~79× the ≤35 long-session
band), and buying 1–3 of them at band cap closes 0.7–2.1% of the
qualifier set on row-level evidence only. Default recommendation
for the coordinator to carry forward: **defer Run C until after an
A+R1 verdict and a measured benchmark; if Run C is ever put to the
owner, put R3-subset and R4 as separate decisions, never bundled
under one band claim.**

## 1. Session cost basis (measured F_unique, batch 37)

All counts measured, truncated=0 (batch-37 README). Exponents are
model arithmetic (agents 365/366): R3 `G = log2(F) + 28.1399` frozen
(p=2..10 ungated, P_eff=9, b=26), tiled −0.91 bits **iff** tiling is
declared before the build and re-proven; R4 `G = log2(F) + 34.15`
frozen / `+33.24` tiled (p=2..11, P_eff=10). Run A reference total
≈2^31.514 untiled (agent-388 §3). No exponent converts to hours
until the G9 benchmark measures the rate on the owner PC at the
declared variant; any hour figure quoted before that is invented.

### R3 (L=35, F_unique=479)

Real 479 is **not control-beating** (controls 388/393/477/476,
batch-37 README): the census gives no signal that the real row is
enriched, so an R3 purchase buys closure of a ranked subset, not a
lead. Rank order (agent-365 §3): family prior grey > post_token >
scan > mirror, then multiplicity, then D4 flag as tiebreak, then
first-seen.

| Scope | Admitted | Deferred | G (exponent) | × Run A | Closure fraction |
|---|---:|---:|---:|---:|---:|
| Frozen, ≤32 same-session band | 14 | **465** | 31.95 | ~1.4× | 2.9% of 479 |
| Frozen, ≤35 long-session band | 116 | 363 | 35.00 | ~11.2× | 24.2% |
| Tiled, ≤32 (conditional) | 27 | 452 | 31.98 | ~1.4× | 5.6% |
| Tiled, ≤35 (conditional) | 218 | **261** | 34.99 | ~11.1× | 45.5% |
| Whole union, frozen | 479 | 0 | 37.04 | ~46× | 100% |
| Whole union, tiled (conditional) | 479 | 0 | 36.13 | ~25× | 100% |

Reading warning, because the shorthand invites error: **"465 frozen /
261 tiled" are different bands, not the same scope at two prices.**
465 deferred is the frozen ≤32 subset; 261 deferred is the tiled
≤35 subset. Tiling at fixed band roughly doubles admitted fragments
(14→27, 116→218); it never makes the whole 479 fit a ≤35 band.
Whole-union R3 requires the owner to explicitly raise the cap to a
2^37.04-class (frozen) commitment — ~4.1× the long-session band —
as its own declared decision, not as a rounding of "long session".

### R4 (L=34, F_unique=490, qualifiers=143 lower bound)

Admission evidence (batch-37 README, agent-366): multiplicity ≥2
route admitted **0**; all 143 qualifiers come from the single
D4-flagged `post_text_token` family row. Per agent-366 §2, a D4 flag
promotes a **row**, not a fragment: there is no per-fragment evidence
ranking these 143 above each other beyond family prior/multiplicity
tiebreaks, and none has independent-family corroboration. That is
the weakest admission class in the tier design, priced at the
highest per-fragment cost in Run C (one fragment ≈2^34.15 frozen,
~6.2× all of Run A).

| Scope | Admitted | Deferred qualifiers | G | × Run A | Closure fraction |
|---|---:|---:|---:|---:|---:|
| Frozen band cap | 1 | 142 | 34.15 | ~6.2× | 0.7% of 143 |
| Tiled band cap (conditional) | 3 | 140 | ≈34.83 | ~10× | 2.1% of 143 |
| All qualifiers, frozen | 143 | 0 | 41.31 | ~889× | 100% of qualifiers |
| All qualifiers, tiled | 143 | 0 | 40.40 | ~473× | 100% of qualifiers |
| Whole L=34 union, frozen (for scale; not admissible scope) | 490 | — | 43.09 | ~3,046× | — |

Two bookkeeping cautions before any R4 scope could be frozen:
(1) the recorded verdict is `QUALIFIERS_LOWER_BOUND` while batch 37
also reports truncated=0 everywhere — the coordinator must reconcile
which definition makes 143 a lower bound before `--expect-*` counts
for an R4 session can be asserted, since a lower-bound denominator
cannot support an exact closure fraction; this seat does not guess
the reconciliation. (2) The 490−143=347 non-qualifiers are
`DEFERRED-INADMISSIBLE` (agent-369 §1), not closed, and ride beside
any R4 quote; if 143 is a lower bound, 347 is correspondingly an
upper bound, not an exact count.

### Bundling check

R3 frozen ≤35 (2^35.00) + R4 frozen band cap (2^34.15) sum to
≈2^35.64 — **over** a single ≤35 band. A combined "Run C session"
is therefore either two sessions, or one session under an explicitly
raised cap, with per-tier census assertions and verdicts kept
separate (agent-388 §3 sequencing discipline). It must never be
sold as one long-session band.

## 2. Closure value: what a null would and would not close

Per agent-369 §6 (binding on any verdict sentence):

**A completed R3-subset null closes exactly** the admitted unique
fragments (14/27/116/218 by scope above) at exactly p=2..10, and
the verdict's **first sentence must carry the deferred count**
(465/452/363/261 respectively). A whole-union null (479, raised cap)
closes the L=35 census union at p=2..10. **A completed R4 null
closes exactly** the 1 or 3 admitted qualifiers at p=2..11.

**Neither null closes, demotes, or discounts:** the deferred R3
remainder (exactly as live as before, `DEFERRED-BUDGET`/`BAND-CUT`);
the 140–142 deferred R4 qualifiers; the ~347 `DEFERRED-INADMISSIBLE`
non-qualifiers; prefix (p=0,1) or checksum-tail placements unless
declared in scope pre-run at their own priced counts
(`DEFERRED-GATE-EXCLUDED` otherwise); other lengths (R5 L=29–33
stays `DEFERRED-DEFAULT`, R6/controls `EXCLUDED`); other families or
extract forms; hash lanes; undeclared configs; or the grey-map
hypothesis itself. Direction matters: an A+R1 null closes **nothing**
at L=35/34 (longer-fragment nulls do not close shorter fragments) —
that residue is precisely this ledger — and an R3/R4 null shrinks
longer deferred rows only via recorded subsumption pairs (D6,
short→long only). An incomplete, aborted, or census-mismatched run
produces **no verdict**; searched counts are provisional and
`--expect-*` counts are never adjusted on the owner PC to make a
run start.

Value judgement for the coordinator, stated plainly: R3-subset
closure is real but partial (best band scope closes 45.5% of a
non-control-beating row); R4 band-cap closure is token (≤2.1% of
qualifiers, row-flag evidence, zero multiplicity corroboration) at
6–10× Run A's cost. If closure-per-session is the owner's criterion,
R4 does not compete with R3; if the owner ever wants R4, it is a
deliberate evidence-waiver-class purchase of 1–3 fragments, judged
one fragment at a time (agent-369 §5), not a tier closure.

## 3. Sequencing after A+R1

1. **First, the build** (§4): no Run C decision is put before a
   solver exists CI-green at the declared variant.
2. **Then A+R1** (agent-388 Option 2, recommended scope: Run A
   F=169 p=2..9, then R1 L37–40 F_unique 348/346/338/336, ~+8%
   over A alone), under its own G11 approval. R1b (novel L36,
   F_unique=311, 2^30.9) remains its own later decision.
3. **Only after A+R1 completes null** (a HIT/RELATION_HIT cancels
   everything after it; an incomplete stage blocks the next) is
   Run C re-priced with the **measured** benchmark rate, the actual
   solver variant, and this brief's measured counts — and put, if
   at all, as R3-subset and R4 separate decisions with deferred
   counts in the first sentence of the ask, not only of the verdict.
4. **Pre-emption:** parameter-bearing author evidence (Gate A),
   breakdown yield, or a bar-passing separation creates new rows
   priced on their own counts and re-prices this brief before any
   Run C session; theme-level statements and K/P/N weight movement
   do not (agent-369 §5 non-triggers). Silence/elapsed batches are
   not decisions; deferring Run C indefinitely is a legitimate
   `DEFERRED-DECISION`/`OWNER-DEFER` ledger state with counts
   recorded, not a gap.

## 4. Approvals needed (none granted, none requested by this seat)

| Gate / decision | Status | What it requires |
|---|---|---|
| Solver build, G7/G10-as-implementation | OPEN — solver UNBUILT | One compiled solver, variant (tiled/untiled) declared **before** build; synthetic recovery + negative control + checkpoint + sealed-hit legs CI-green on the exact checkout commit; L=35/L=34 shapes proven incl. planted recovery at those geometries before any Run C scope |
| G8 compiled loop / flag contract / exit codes | OPEN — spec frozen | Exit table as amended in batch 44: **0/2/3/4/5** (supersedes agent-388's 0/2/3/4 wording); every flag honoured or rejected loudly; pure-Python giant loop is FAIL by construction |
| Tiling adoption (if tiled prices are to be used) | NOT ADOPTED | Declared pre-build + re-freeze + synthetic re-proof (agent-365/366 conditional −0.91 bits); until then frozen prices are the only quotable ones and no hybrid is permitted |
| G9 benchmark + RSS gate | OPEN — unpassable today | Owner-PC `--bench` at declared variant, window W declared **before** benchmark, projection `T_upper ≤ W`, RSS ≤4096 MiB, zero swap, rate floor (agent-388 §5); FAIL/CONDITIONAL stops for a new declared decision, never a silent scope/window change |
| G11 session approval | OPEN — not granted | Explicit owner approval naming scope (R3 subset size **or** R4 1/3, separately), placements, variant, W, caps, abort/reading rules, in agent-388 §4 form extended with the deferred count. An A+R1 approval covers **no** Run C scope; a fast bench expands nothing |
| Band-cap raise (whole R3 / all-qualifier R4 only) | NOT PUT | Separate explicit owner decision at 2^37.04-class (R3 whole frozen) or 2^41.31-class (R4 qualifiers frozen); this brief prices them so they cannot be smuggled in as "long session" |

## 5. Sealed-hit protocol pointer

Agent-388 §6 governs unchanged: seal path pre-proven synthetic
before any real fragment is searched; on HIT/RELATION_HIT (exit 2)
stop immediately, no further tiers/placements; verify locally twice
on the owner PC only; report bare token + counts only (commit,
variant, scope/tier, placements, F asserted, planned vs completed,
collisions by class, elapsed, peak RSS, exit code) — tier/fragment
identity of a hit is not reported; key material, fragment strings,
scalars, indices, and offsets are never printed, logged, committed,
pasted, or put on a command line. The same counts-only field list
covers the null/incomplete report. After a hit, remaining approved
scope is cancelled, not deferred, and next steps are a fresh owner
decision.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Weights K 6.4 / P 5.5 /
N 88.1 unchanged. Run C NOT authorised, solver UNBUILT, Gate B
NO-GO; this seat priced a hypothetical and asked the owner nothing.

## Next step (exact)

Coordinator/parent: carry this brief as the Run C pricing refresh
(R3 deferred 465 frozen ≤32 / 363 frozen ≤35 / 452 tiled ≤32 / 261
tiled ≤35, bands named; R4 qualifiers 143 lower bound, 1 frozen / 3
tiled at band cap, ~347 inadmissible beside it), reconcile the
`QUALIFIERS_LOWER_BOUND` vs truncated=0 tension before any R4
`--expect-*` is frozen, and put no Run C ask until the solver build
(G7/G8/G10) lands CI-green, A+R1 has a verdict, and G9 gives a
measured rate — at which point R3-subset and R4 go to the owner as
separate G11 decisions or stay `DEFERRED-DECISION` with counts
recorded. No author contact.
