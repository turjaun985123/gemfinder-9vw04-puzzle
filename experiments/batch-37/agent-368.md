# Agent 368 — Tail-attainability gates p=10..16: final pricing

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
Arithmetic only; verifier `tools/ci/check_368_tail.py` (pure stdlib,
cap 500 arithmetic checks, counts only, not run locally — CI is the
judge). No fragment was generated, gate-tested, or oracle-checked;
no author contact; no shared edits; no commit by this seat.
Sources: agent 205 (tail gate, placement table), agent 216
(corrected pricing p=10..16 at F=66/169/1000), agent 313 (gate
integration: class-returning gate, survivor-priced pipeline),
ROSTER4 Batch 37 (this seat's line).

## Verdict up front

Final pricing confirms 216/313 with no movement: **p=10 is
interior-priced in expectation and gate-testable for free; p=11 is
the last tail placement in session range, priced per actual
passer; p≥12 is dead at family scale under both the expectation
and the per-passer price, and the re-check below shows this is not
an artefact of averaging** — at F=169 a p=12 passer exists with
≈48.5% probability, and that single passer alone costs ≈72× the
whole 8-placement Run A giant. The gate test itself stays free
(`O(R)`, `R ≤ 16`) at every tail placement; what is dead is
*searching* its passers at family scale without independent
motivation. A gate pass is not signal (controls pass at the same
rate, 205 §4) — at p=15/16 passers are guaranteed in bulk.

## Pricing rules (frozen inputs, restated for the tier table)

L=36 at placement p, trailing chars `s=16−p`, residue classes
`R=2^max(0,p−12)`. Gate pass fraction `g ≈ R·W′`,
`W′=(58^s+2^32−1)/2^40 < 0.039` (205 §3); a passer populates at
most one class and searches its width-1 rectangle,
`log2 M_cond = log2 B − log2 R`, `log2 B = 296−(52−p)·log2 58`
(216, superseding 205's truncated superset; 313 §2–3). Capped
baby `m=2^24` shared per placement, built only if survivors
`S ≥ 1` (313 §3). Hence, per placement:

- **capped giant per passer** `= log2 M_cond − 24` (marginal;
  the one-off `2^24` baby adds ≤0.34 bit to a single-passer p=10
  total and is negligible from p=11 on);
- **expected capped giant** `= log2 F + log2(g·M_cond) − 24
  = log2 E[S] + per-passer giant`, exact in expectation because
  the giant side is linear in S;
- **survivors** `S ~ Binomial(F, g)`: `E[S]=F·g`,
  `P(S≥1)=1−(1−g)^F`. Budget from actual S after gating, never
  from `E[S]` (313 §3): the distribution is bimodal in cost —
  most fragments die free, each passer is a full rectangle.

Family scale is F=66 (headline) / F=169 (grand census) per
216/210; F=1000 is a hypothetical scaling column (+2.565 capped
bits over F=169 at every placement), not a census count. A *true*
fragment passes its gate with probability 1, so its price is the
per-passer column, not the expectation.

## Final table (exponents are log2; giant per single placement)

| p | R | gate g | log2 M_cond | log2 E=g·M_cond | giant / passer | E[S] F=66 | E[S] F=169 | P(S≥1) F=66 | P(S≥1) F=169 | exp. giant F=66 | exp. giant F=169 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1 | 3.853% | 49.965 | 45.266 | 25.965 | 2.54 | 6.51 | 92.5% | 99.9% | 27.310 | 28.667 |
| 11 | 1 | 0.450% | 55.823 | 48.030 | 31.823 | 0.30 | 0.76 | 25.8% | 53.4% | 30.074 | 31.431 |
| 12 | 1 | 0.392% | 61.681 | 53.685 | 37.681 | 0.26 | 0.66 | 22.8% | 48.5% | 35.729 | 37.086 |
| 13 | 2 | 0.781% | 66.539 | 59.539 | 42.539 | 0.52 | 1.32 | 40.4% | 73.4% | 41.583 | 42.940 |
| 14 | 4 | 1.563% | 71.397 | 65.397 | 47.397 | 1.03 | 2.64 | 64.6% | 93.0% | 47.441 | 48.798 |
| 15 | 8 | 3.125% | 76.255 | 71.255 | 52.255 | 2.06 | 5.28 | 87.7% | 99.5% | 53.299 | 54.656 |
| 16 | 16 | 6.250% | 81.113 | 77.113 | 57.113 | 4.13 | 10.56 | 98.6% | ~100% | 59.157 | 60.514 |

Reference points: ungated interior placement (p=2..9) expected
capped giant `2^28.514` at F=169; whole Run A (8 placements)
`2^31.514`. Gate fractions reproduce 205; M_cond/E/giant columns
reproduce 216; E[S] at F=169 reproduces 313 §3 (6.5 / 0.76 /
0.66 / 1.32 / 2.64 / 5.28 / 10.6). The checker asserts every
cell above from the closed forms, plus the linearity identity
`expected giant = log2 E[S] + per-passer giant`.

Shape of the tail, for the tier table: `log2 M_cond` climbs
5.858 bits per step right, softened to 4.858 where R doubles
(p≥13) — but `log2 E` climbs the full ≈5.86 bits per step from
p=12 on, because once `58^s < 2^32` (p≥11) the free-checksum
superset stops shrinking (checksum floor, 205 §3 / 216): the
search pays for checksum alignments the full-WIF filter then
discards. The reopening gate at p=14..16 (R growth) therefore
buys more passers, each more expensive — it never buys relief.

## Re-check: p≥12 dead at family scale

Three independent readings, all against the Run A giant
`2^31.514` as the programme's session-scale yardstick:

1. **Expectation.** Expected capped giant at p=12 is already
   `2^35.729` at the smaller family F=66 (+4.215 bits, ≈18.6×
   Run A) and `2^37.086` at F=169 (+5.572 bits, ≈47.6×),
   rising ≈5.86 bits per step to `2^60.514` at p=16. Any sweep
   including a p≥12 placement is dominated by that placement
   alone (216).
2. **Per passer (the price actually committed).** One p=12
   passer is a `2^37.681` capped-giant commitment (+6.167 bits,
   ≈72× Run A); p=13..16 passers run `2^42.539 … 2^57.113`.
   This is also the price of a *true* fragment declared there —
   attainability does not rescue it, it triggers it.
3. **Passers are not a rare escape.** The expectation is not
   carried by a vanishing tail: P(S≥1) at F=169 is 48.5% (p=12)
   rising to ~100% (p=16), and E[S] exceeds 1 from p=13 on.
   "Gate first and hope for zero survivors" fails as a plan at
   p≥13, and at p=12 it is a coin flip whose losing branch
   costs 72× Run A. Conversely S=0 at p=12 (51.5% at F=169) is
   a completed null for that placement (313 §4), obtained free
   — the only family-scale value the p≥12 gate offers.

The memory-unbounded optimum does not reopen the tail either
(216: baby tables `2^29.865 … 2^43.540` entries at p=12..16,
past owner-PC memory; capped pricing is the production number).
Conclusion stands as frozen in 313: p≥12 excluded from
family-scale runs; a passer there is searched only under a
separately declared decision with independent motivation for
that placement, priced from the per-passer column × actual S.

## Admission reading for Batch 37 tiers

- **p=10:** admit to gate-testing alongside any declared family
  run; expected giant within 0.153 bit of an interior placement
  at F=169, per-passer `2^25.965` below the Run A total. Budget
  by actual S (E[S]=6.51 at F=169, sd ≈2.5 — plan for the
  count the gate returns, not the mean).
- **p=11:** gate-test free; search only by declared decision.
  E[S]<1 at both family scales, but P(S≥1)=53.4% at F=169 and
  one passer (`2^31.823`) ≈ the whole Run A giant. Last
  session-range tail placement (216/313); no independent
  motivation recorded.
- **p=12..16:** gate-test free and record S / populated class
  (counts only, 313 §4 accounting; S=0 is `COMPLETED_NULL`, not
  a precondition failure); do not search passers at family
  scale. Deferred ≠ closed: the per-passer prices above are the
  re-entry cost if a future extract is ever declared at these
  placements with placement-specific evidence.
- Nothing here ranks or validates any fragment; gate rates
  apply to controls equally, and only a collision surviving the
  full-WIF/pubkey filter (313 §3 step 6) is decisive.

## Candidates checked / Hits

0 / 0. Pricing arithmetic only; no candidate, fragment, or scalar
was constructed, gate-tested, or oracle-checked.

## Next step

Coordinator: (1) wire `check_368_tail.py` into batch-37 CI,
counts only; (2) enter the table above as the final p=10..16
pricing in the Batch 37 tier table (seat 361), with p=10
gate-admissible, p=11 declared-decision-only, p=12..16
gate-record-only at family scale; (3) hand the p≥12
deferred-but-priced rows to seat 369's ledger at the per-passer
costs above.
