# Agent 196 — BSGS/rainbow verdict v2 + seat-190 lane step 1: Base58-clean census of batch-13 extracts and batch-14 repaired mask frames

**Status: NOT SOLVED. Candidates oracle-checked: 0. Hits: 0**
(no oracle contact in this seat; census objects are counted
separately by the script). Script: `tools/ci/check_196_synth.py`,
cap 20,000 distinct census objects, counts only, not run locally —
CI is the judge, coordinator wires it. Sources read: seats 170
(rainbow vocabulary-only), 173 (suffix AP correction), 174
(kangaroo costs), 179 (harness parity hole), 180 (Shanks
pointer-only; fragment pricing superseded), 190 (fragmentation-tax
correction + reopened lane design), batch-13/14 READMEs, agent 130
§4 (admitted middles), agent 139 (24-mechanism floor), the
extract-generating seat scripts 121–129 and mask scripts
131–136/139 in `tools/ci/`, and `tools/ci/harness.py`.

## What this seat executes

Seat 190 §2 step 1, exactly as pre-registered there: a
Base58-clean census (counts only) of all batch-13 36-char extracts
plus batch-14 repaired-token mask frames, deduped, with
M/G/N/shuffled controls separate, reporting
`F` = distinct Base58-clean count per source. At interior
placement `p = 2..9` Base58-cleanliness is the **only** gate
(seat 190 §1: no attainability gate; every clean string is
runnable), so `F` is the complete input that sizes the owner-PC
union MITM in step 3. No string is printed; regeneration is
deterministic from the seat configs.

**Pre-registered reading, fixed before any count exists:**

- `F_real = 0` (tier-1+2 scope below) **closes the lane**: no
  declared extract/frame can be an interior 36-char WIF fragment,
  and there is nothing to run on the owner PC.
- `F_real > 0` **sizes the MITM** by the formula in §3 and is
  **not signal**: seat 190 expects `F ≥ 1` in real *and* controls
  (charset pass ≈2–6% per config), so a clean passer needs no
  control separation — step 3 is a direct search, not a statistic.
  Control `F` values are reported as the attribution baseline only.
- A later MITM hit is decisive regardless of controls (union
  measure `8·F·2^45.113 ≪ 2^256`); a null closes every censused
  extract as a scalar-zone 36-char fragment at all placements
  `p = 2..9` and closes mask-frame claim 3 (agent 140) for the
  admitted middles. It says nothing about preimage forms, 40-char
  extracts, prefix/suffix placements, or undeclared configs.

## 1. Reconstruction: what is censused, and what is not

No source proved impossible to reconstruct exactly; generation is
reused, not re-derived.

**Tier 1 — batch-13 extracts (seats 121–129).** The script runs
each seat script's own `main()` with its harness class replaced by
a capture stub, so the exact declared configs generate the strings
and nothing is oracle-checked: all transforms (identity,
lowercase, lowercase+`0→o`, swapcase forms), mirror/reversed
forms, letter-only, digit-only and pair-take forms are included
exactly as offered, deduped per source. Two classification rules,
stated plainly:

- A captured 36-char string offered only via the sha256 lane with
  the literal token in both frame slots is that seat's E2 mask
  frame, not a direct extract. It is counted separately
  (`e2_literal_frames`, distinct and `F_clean`, the latter
  asserted 0 — the literal token contains `0`, never Base58) and
  excluded from the extract census. Direct extracts also arrive
  via their sha256d/decimal lanes, so seats' 074-overlap exclusion
  of a single encoding lane removes no declared extract.
- Seats 127 and 128 declare no 36-char extract at all (127:
  20/40-char extracts; 128: 10/20-char extracts), so their tier-1
  distinct count is 0 by construction, not by omission. Seat 125
  contributes only lengths its scans actually reach; seat 129
  contributes its declared first-36 of each 52-char extract.
  Truncating other seats' 40/52-char extracts to 36 would invent
  configs nobody declared; that is the separate 40-char follow-on
  seat 190 names, not this census.

**Tier 2 — batch-14 canonical repaired frames (190-literal).**
Frames `middle[:6] + 9vwo4 + middle + 9vwo4` over the union of
middles implemented by seats 131, 132, 133, 134, 135, 136 and 139,
each fed by that seat module's own source construction (real O,
M, G, N, and shuffled grey seed 20261211 on O anchors). This is
agent 130's admitted-middle set as implemented across batch 14 —
seat 131 alone generates 192 middles per source in agent-130
order — so seat 139's 24-mechanism subset is the floor, not the
ceiling, as seat 190 required. `None` middles (exact-20 admission
drops) are counted as `dropped_middles`, never repaired. Seats
137, 138 and 140 are analysis/synthesis with no
middle-generating script; the script prints that status rather
than silently skipping them.

**Tier 3 — labelled extension, beyond the 190-literal scope.**
Seat 132's 18 head-rule repaired frames per middle and seat 134's
length-36 repaired placement frames (head lengths 0–6, both
fillers). These are declared batch-14 repaired frames, so testing
them as interior fragments is the same lane logic, but they are
reported as their own tier: `tier12_190_literal` is the headline
`F` for seat 190's design as written, `grand_union` is `F` if the
owner run also includes the extension. Either way the sizing
formula is the same function of the chosen `F`.

**Cap and truncation.** 20,000 distinct census objects total
(real + controls), admitted in pre-declared tier order (tier 1,
then 2, then 3; within a tier real, M, G, N, shuffled; within a
source first-seen generation order). Distinct objects beyond the
cap are counted per source as `truncated` and printed; all `F`
values are over admitted (censused) distinct objects, with
`distinct_generated` printed alongside so any truncation is
visible. Expected `truncated = 0` at declared-config scale, but
the count prints either way.

**Output.** Per subsource × source: offers, dropped middles,
distinct generated/censused, `F_clean`, clean rate. Per tier
union and grand union × source: distinct and `F_clean`. Then the
MITM sizing lines for real `F` (both scopes), and totals with
`oracle_checked=0`. Counts only throughout.

## 2. Verdict v2: rainbow and Shanks after seats 170–190

**Rainbow: vocabulary-only, final.** Batch-17 CI closed green,
hits 0 (run 48832907757), so seat 170's pre-registered demotion
triggered: rainbow is metaphor/vocabulary, not mechanism. A
literal table cannot start (no published target hash to look up,
seat 170 §2), is strictly dominated by enumeration for a single
target even if it could (seat 162), and no batch-18/19 result
meets any seat-170 §5.5 revival condition. The live residue is
vocabulary already inside the grey-map hypothesis — negation
selecting the grey cells, "rainbow table" asserting a hash/search
completion step. Seat 190's lane does not revive rainbow: it is a
fragment-completion search over declared extracts, and it neither
needs nor supplies a rainbow parameter. No further rainbow seats
absent a §5.5 revival condition.

**Shanks: pointer-only, with the fragment pricing corrected.**
Batch-18 CI closed green, hits 0, so seat 180's demotion to
pointer-only triggered, and its generic verdict stands: no
bounded set with a containment argument has been derived, the
best derived constraint (token twice, 48.7 bits) is ~117 bits
short of the `2^90` run ceiling, and textbook BSGS memory is
disqualifying at every width seat 174 priced (`2^80`–`2^110`;
kangaroo-with-DPs is the right tool there, `2^90` hours,
`2^100` a deliberate GO if evidenced, `2^110` negative-EV for
this prize). What does **not** stand is seat 180's fragment
pricing ("36 known chars only as prefix", checklist item 4),
superseded twice: seat 173 showed a 36-char suffix is an
arithmetic progression (`k ≡ a mod 29^36`, BSGS `2^41.556`
behind a 1/16 checksum gate), and seat 190 showed interior
36-char fragments at `p = 2..9` cost `≈2^23.556` with no
attainability gate, because the interval index can be split too.
Quote 173 + 190, not 180, on fragment pricing.

That correction changes the *status of the conditional finisher*,
not the pointer-only label for the hint: there is now one
concrete, cheap, fully declared search the finisher can run —
the union MITM over this census's clean extracts — whose null
closes a named set and whose hit solves. It is not a BSGS run on
a derived interval and must not be reported as one: containment
("this extract is the true fragment") is the hypothesis under
test, not an established premise, which is exactly why the run is
justified as closure at trivial cost rather than as evidence.
20-char fragments and the token remain dead as BSGS fuel at every
placement (seats 173/190); mask-middle *preimage* remains weak
(agent 140); neither is reopened here. This census also does not
size the suffix lane (seat 173's gate is charset + checksum-range,
a different census) or the prefix lane (agent 138's `L[1-5]`
gate, expected ≈0.17 passers) — interior `p = 2..9` only.

## 3. Owner-PC union MITM cost as a function of measured F

Seat 190 §2 step 3, restated as the function the census feeds.
All `F` real clean extracts × 8 placements `p ∈ {2,…,9}`
(`p = 8` centred and `p = 5` mask-aligned motivated, the rest
counted closure), shared baby table `m = 2^24` entries
(~0.5 GB at 32 B/entry), per-fragment measure `M = 2^45.113`:

```
giant steps per placement  =  F · M / m  =  F · 2^21.113
giant steps, 8 placements  =  F · 2^24.113
log2 giant (8 placements)  =  24.113 + log2(F)
```

| F (real, chosen scope) | giant steps, 8 placements | reading |
|---:|---:|---|
| 0 | — | lane closed, nothing to run |
| 1 | 2^24.113 | minutes-scale compiled job |
| 10 | 2^27.435 | trivial |
| 210 (seat 190 example) | 2^31.827 | hours on a PC, per seat 190 |
| 1,000 | 2^34.079 | still a deliberate but small job |
| 20,000 (whole census cap, all clean) | 2^38.398 | worst case the cap allows |

Plus one `2^24`-entry baby-table build, reused across placements.
Controls are not searched. The script prints this sizing for both
the tier-1+2 and grand-union real `F` once CI measures them; the
table above is the pre-registered function, not a result.

## 4. Prerequisites before any owner-PC run

None of these is optional, and this census satisfies none of them
by itself:

1. **Solver proof.** Synthetic fragment at `p = 8` recovered by
   the rectangle MITM, and a synthetic union self-test at the
   measured `F` scale (seat 190 §2 step 5; `check_190_adv.py` is
   the algebra proof, not the PC solver). Collisions pass a
   full-WIF filter (the searched set is the free-checksum
   superset; spurious free-`chk`/wrap-mod-`n` matches are filtered,
   the true key, if present, is in the set).
2. **Seat-179 relation reporting.** `tools/ci/harness.py` as read
   for this seat still matches x-only and silently discards an
   x-match without parity (`is_hit_scalar`, `scan_range`); no
   `RELATION_HIT` counter exists. A negated-key collision is a
   solve and must be reported as a bare relation hit with exit 2,
   in the harness and in the PC solver's x-only baby steps,
   before the lane runs. This hole does not affect the present
   census (capture stub, no oracle), but "searched, hits 0" must
   never again be claimable over it.
3. **Deterministic regeneration, counts-only reporting.** The
   clean set is regenerated privately from this script's configs
   on the owner PC; no candidate string appears in CI output, the
   run log, or any commit. A hit stops the line, is verified
   against the target pubkey, and the hitting key is never
   committed or printed. Placements and multiplicity (8) are
   stated in the run record; a null is reported as closing
   exactly the censused set at `p = 2..9`, nothing wider.

## Candidates checked / Hits

Oracle-checked: **0**. Census objects: counted by the script in
CI under the 20,000 cap, `truncated` printed. Hits: **0** (no
oracle contact; nothing here can hit).

## Next step

Coordinator: wire `check_196_synth.py` into batch-20 CI, report
the per-source `F_clean` lines (tier-1+2 headline, grand union
alongside), `truncated`, and the CI verdict verbatim. Then, per
the pre-registered reading: `F_real = 0` closes the interior-36
lane with no owner-PC run; `F_real > 0` sizes the union MITM by
§3, gated on the §4 prerequisites (solver proof, seat-179
`RELATION_HIT` fix) before any run.
