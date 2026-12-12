# Agent 441 — R3 deferred ledger refresh (Batch 45, ROSTER5)

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Ledger-refresh seat only: reading, grep, and arithmetic on
published counts. No local build/test/grind, no search, no
candidate/fragment/scalar/passphrase constructed, printed, or
oracle-checked, no author contact, no shared-file edit, no commit
from this seat. **Priceable only: this seat authorises no run**
— not Run A, not Run B, not Run C, not any R3 subset.

Sources read: `experiments/batch-37/README.md` (post-CI verdict,
CI 48933814407 GREEN, truncated=0), `agent-365.md` (R3 admission
design, pre-CI), `agent-369.md` (deferred-row ledger format,
pre-registration), `agent-361.md` (tier table, pre-CI UNSET
cells), `experiments/batch-44/README.md` (MAINTENANCE-CARRIED,
cumulative 440, CI 48935520090 GREEN), plus grep verification of
the carried R3 line in batches 38–44 and seat 438's discrepancy
list (D2–D8/D10) for §5. Programme state carried: HEAD a878fe4,
440 agents, hits 0, weights K 6.4 / P 5.5 / N 88.1 unchanged.

## Verdict up front

1. **Carried counts verified, unchanged.** R3 at L35:
   `F_unique = 479` (real, deduped, truncated=0), controls
   388/393/477/476 in published sequence — **real is not
   control-beating** (479 vs two controls at 477/476 is parity,
   not separation; a clean-count excess is never signal, D4).
   Frozen ≤32: **14 admitted / 465 deferred**. Tiled ≤35:
   **218 admitted / 261 deferred**. Both partitions sum exactly:
   14 + 465 = 479 and 218 + 261 = 479.
2. **Deferred ≠ closed.** The 465 (frozen) / 261 (tiled)
   deferred unique fragments are exactly as live as before any
   neighbouring run (agent-369 §1, agent-319 §4 as cited there).
   They are not searched, not closed-no-search, not empty, not
   unranked, and not excluded. No batch since 37 has searched,
   closed, or re-censused them; batches 38–44 re-quote the same
   line verbatim (grep: seats 372/373, 382/389, 395/396/397/400,
   437, 440 all carry 479 with 14/465 and 218/261).
3. **No run is authorised by this refresh.** R3 remains
   priceable-only material inside a future Run C owner decision,
   gated on Run A/B verdicts, solver proof, and a `b = 26`
   benchmark (§4). Nothing here moves K/P/N weights.

## 1. The ledger row (agent-369 format, filled from batch-37 CI)

| Field | Value |
|---|---|
| Row | R3, L35, ungated placements `p = 2..10` (`P_eff = 9`) |
| `F_unique` (real, deduped) | **479** measured, truncated=0 (batch-37 README, CI 48933814407) |
| Controls `F_unique` | 388 / 393 / 477 / 476 (published sequence; labels not assigned here beyond that sequence) |
| Control reading | real not control-beating; no D4 promotion claimed from the union count |
| State | `DEFERRED-BUDGET` for the remainder; admitted subset is `ADMITTED-UNSEARCHED` only inside a declared future scope — today nothing is in a live run scope |
| Reason code | `BAND-CUT` (rank-ordered subset fills the exponent band); prerequisites also open (§4), so `PREREQ-OPEN` applies to the run, not as a second cut reason |
| Searched / closed | searched 0, closed-no-search 0, partially searched 0 |
| Reopening trigger | §4 owner decision with named band/solver variant; non-triggers in §3 |

Pre-CI vs post-CI is temporal, not a discrepancy: agents 361/365
correctly left every R3 cell UNSET/pending-CI at writing, and the
batch-37 README filled them from CI. The UNSET cells must not be
quoted as current, and the filled cells must not be back-dated
into the seat files.

Accounting identity (agent-369 §4.1), per band variant:
`F_unique = searched-all + partially searched + deferred +
closed-no-search` → 479 = 0 + 0 + deferred + 0 only after the
admitted-but-unsearched subset is counted: admitted-unsearched
(14 or 218) + deferred (465 or 261) = 479, with searched = 0.
Deferred-pair count, if a subset ever runs at all 9 ungated
placements: 465 × 9 = 4,185 pairs (frozen ≤32 scope) or
261 × 9 = 2,349 pairs (tiled ≤35 scope) — arithmetic on the
published counts, labelled as such; gate placements
(prefix `p ∈ {0,1}`, checksum-tail) are separate rows, priced
per gate-passer, and are **not** in these counts (agent-365 §2).
A Run C scope must declare them in or out; silently adding them
changes the claim.

## 2. Admission rules (agent-365, exact band floors)

Pricing model (arithmetic, not measurement): ungated `p = 2..10`,
`P_eff = 9`, baby `b = 26`,
`G = log2 F_unique + 28.1399`. Band caps are exact floors, not
the rounded landmarks (frozen ≤32 cap is 14, not 15; agent-365
§2 prints G at cap and cap+1).

| Band variant | Cap F | Admitted | Deferred | Status of the numbers |
|---|---:|---:|---:|---|
| frozen ≤32 | 14 | **14** | **465** | published (batch-37 README) |
| frozen ≤35 | 116 | 116 | 363 | cap published in agent-365; split is arithmetic 479 − 116, not a separately published census line |
| tiled ≤32 | 27 | 27 | 452 | cap published in agent-365; split arithmetic 479 − 27 |
| tiled ≤35 | 218 | **218** | **261** | published (batch-37 README) |

Whole-union readings pre-registered in agent-365 §3 do not
apply: `F_unique = 479 > 116`, so even the frozen ≤35 band takes
only a rank-ordered subset; there is no band on record in which
the whole R3 union is admitted. Tiled variants are conditional
on negation tiling being re-frozen **and** re-proven
(−0.91 bits, seat-312 condition via agent-365 §2); until then
218/261 is a conditional price, not an available scope, and the
operative carried pair is frozen 14/465.

Rank order for the cut (agent-365 §3, literal): (1) family prior
grey > post_token > scan > mirror; (2) multiplicity across
independent families, descending; (3) D4 control-excess flag of
the best family as tiebreak inside the tier (Bonferroni-corrected
p < 0.001), not a tier jump; (4) first-seen generation order.
Deferred = clean fragments above the cap, unsearched;
deferred ≠ truncated (truncated=0 here, so 479 is a measured
count, not a lower bound).

**Composition caveat, not silently resolved:** agent-361 treats
scan-semantics as a non-additive sub-row inside grey, excluded
from novel/multiplicity accounting (3 independence paths), while
agent-365 partitions scan as its own disjoint family with
multiplicity across 4 families. Both keep the same union, so
`F_unique = 479` and the admitted/deferred **counts** above are
unaffected; but the **composition** of any admitted subset
(which fragments sit above the cut, multiplicity histogram,
cut neighbourhood) depends on which partition the CI script
actually implemented, and the batch-37 README does not publish
the R3 composition rows. This seat does not pick a side: before
any Run C scope is declared, the coordinator must state which
partition produced the cut and publish the admitted/deferred
composition by family and multiplicity (agent-365 §4 fill-in),
or the subset is priced but not identified.

Subsumption (D6) is not netted in these counts: they are
pre-netting admission counts. An R3 null would close longer
fragments containing a searched L35 fragment at the offset;
Run A/B nulls close nothing at L35. The deferred count shrinks
only by searched fragments, recorded D6/D1/D3 closures with
named sub-counts, or a re-census supersession line — never by
editing the 465/261 line (agent-369 §5 versioning).

## 3. Deferred is not closed — reading rules carried

- A future subset null closes **exactly** the admitted fragments
  at **exactly** the searched placements, and the deferred count
  (465 or 261, per declared variant) must appear in the
  verdict's **first sentence** (agent-369 §6). A subset null
  reported without it is a misreport.
- A null elsewhere — Run A, Run B tiers, R4, hash lanes — does
  not close, demote, or discount the R3 deferred remainder.
  Direction matters: longer-fragment nulls do not close shorter
  fragments.
- Non-triggers (agent-369 §5): a null in another tier/run; a
  gate pass; control excess alone; within-family multiplicity;
  theme-level author statements or K/P/N weight movement; elapsed
  batches. None of these reopens or closes a deferred fragment.
- Controls (388/393/477/476) are denominators, never searched,
  never admitted, never deferred; their cells are `NA`, not 0,
  in searched/deferred accounting.
- R3 deferred must not be merged into Run A counts (R0 frozen
  L36 F=169, p=2..9, NOT STARTED / solver UNBUILT / NO-GO,
  unchanged) or summed with other tiers' deferred rows without
  the gross→unique bridge and overlap accounting
  (agent-369 §4.3–4.5). No programme-wide "total deferred"
  figure is quoted here, because none is licensed by the record.

## 4. What a future Run C would need (none of it done here)

Per agent-365 §5 / agent-319 §5 as cited there, all of:

1. Run A completed null, and Run B completed or formally
   deferred tier-by-tier with counts recorded.
2. This measured table with truncated=0 — **already satisfied**
   for the counts; composition rows still owed (§2 caveat).
3. Solver proven at L35 shape: synthetic planted recovery,
   negative control, checkpoint exact accounting, sealed-hit
   protocol, census assertion with Run C's own `--expect-*`
   counts (never adjusted on the owner PC).
4. Benchmark at `b = 26` on the owner PC projecting the declared
   scope inside the owner's hour/RSS caps — the exponent table
   does not convert to hours by itself.
5. Declared scope fixed pre-run: band variant (frozen/tiled;
   tiling only if re-frozen and re-proven), admitted/deferred
   counts, placements including gate-passers explicitly in or
   out, hour/RSS caps, and the owner decision recording all of
   it. Silence, elapsed time, and batch count are not decisions.
6. On any hit: stop everything under the sealed-hit protocol;
   tier/family of a hitting fragment is not reported.

Until 1–5 exist, the correct statement is: **R3 deferred ledger
refreshed and verified; 465 frozen-deferred / 261
tiled-deferred carried; deferred ≠ closed; no run authorised.**

## 5. Batch-44 discrepancies D2–D8/D10 vs these counts

Checked against seat 438's list (carried in batch-44 README;
D1 corrected by seat 436, D9 fixed in the batch-44 verdict
commit). **None of D2–D8/D10 touches the R3 census counts**
(479; 388/393/477/476; 14/465; 218/261):

- D2 (seat 074 checked > generated, Round-1 split), D3
  (batch-26 offers vs checked gap), D4 (batch-16 approximate
  split): oracle-lane workload splits in rounds 1–2; R3 is a
  batch-37 deduped census count, not an oracle-check total.
- D5 (lane-definition shifts): the reason gross workload is not
  one quantity; it does not move a within-census `F_unique`.
- D6 (truncation refrain lane-false): batch-37 census is
  truncated=0 on its face (CI 48933814407); D6 warns against
  assuming truncation=0 where unpublished, which is not this row.
- D7 (cross-seat overlap unquantified, no unique oracle total):
  R3's 479 is already a deduplicated unique count inside one
  census; D7 blocks summing it with other lanes/tiers into a
  programme unique total (§3), not quoting the row itself.
- D8 (relation-lane evidence tiers): separate lane, never added
  to candidate or census counts.
- D10 (cumulative phrase missing, batches 08–10): cosmetic;
  seat census exact.

Where a discrepancy could be read two ways (notably D7 on any
summed total, and the §2 scan-partition composition caveat,
which is a batch-37 internal tension, not a D-item), this seat
records both readings and picks neither. The carried R3 counts
stand as published; any future correction must arrive as a
delta line citing the superseding artefact.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Cumulative 440 agents
at batch-44 close; this seat is 441 of batch 45. Weights
K 6.4 / P 5.5 / N 88.1 unchanged — a ledger refresh is sizing
and bookkeeping, not signal.

## Next step (exact)

Coordinator: carry 465 frozen-deferred / 261 tiled-deferred
(deferred ≠ closed) into the batch-45 synthesis verbatim; if a
Run C brief is ever drafted, first close the §2 composition
caveat (which scan partition, composition rows published) and
the §4 prerequisites — in that order, before any owner ask.
Owner: no action from this seat; no run is authorised.
