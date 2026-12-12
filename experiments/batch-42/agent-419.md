# Seat 419 — S1 ledger entry: closed vs still-open relations

**Candidates checked 0, hits 0. NOT SOLVED. Counts only. No commit by
this seat.** Roster line (ROSTER5, batch 42): "S1 ledger entry: closed
relations vs still-open, no weight movement claimed." Sources read:
seat 328 §2/S1 (pre-registration), seat 268 (spend record), seat 371
leg B + `tools/ci/check_371_nonce.py` (relation box, controls, fixture
spec), seat 410 §4 (batch-42 readiness/ledger rule), ROSTER5 batch 42.
Repo state at writing: `experiments/batch-42/` held 0 sibling files and
`data/` held 2 files (`grid.txt`, `puzzle.json`) — no
`data/tx_spend_fixtures.json`. This entry therefore books the ledger as
it stands before seats 411–418 land; §4 gives the integrator the exact
count transfers if they do. No sibling result is assumed.

## 1. The pre-registered S1 relation space (seat 328, as narrowed by 371)

One signature pair: the 2 prize-address spends (2021, 2024), 1 input
each. Relation family: affine nonce relation k2 = a·k1 + b with
a ∈ {−2, −1, 1, 2} (4 values) and b ∈ [−1024, 1024] (2,049 values),
i.e. 4 × 2,049 = **8,196 relations**, inside seat 328's cap of 10,000.
Plus the headline equality test r1 = r2, which is the observable
signature of 2 of those 8,196 points (see §2). Kill criterion (328):
distinct r, no −k relation, and no affine hit inside the capped box ⇒
reuse/related-nonce dead **as stated**; the box is not widened post hoc.

## 2. Closed relations (2 of 8,196, plus the r-equality test)

| Relation | Count | Closed by | Basis |
|---|---|---|---|
| r1 = r2 (equality test) | 1 test, result: distinct | seat 268 | archived spend record; r prefixes differ |
| (a, b) = (1, 0), same-k | 1 | seat 268, re-stated 371 | same-k forces r1 = r2; r values differ |
| (a, b) = (−1, 0), k2 = −k1 | 1 | seat 268, re-stated 371 | −k forces r1 = r2; r values differ |

These 2 points are closed on archived record, not on full fixtures,
and no seat should re-spend them as open (371). Seat 414's rostered
re-assertion on real fixtures, if fixtures land, is a provenance
upgrade of these 2 closures, not 2 new closures — the ledger count
does not double.

## 3. Still-open relations (8,194 of 8,196)

- **Affine box remainder: 8,196 − 2 = 8,194 relations unrun on real
  signatures.** Full (r, s, z) for the 2 spends is not in the repo;
  `check_371_nonce.py` takes the `FIXTURES_MISSING` /
  `NONCE_LEG_UNRUN=1` path: real signatures parsed 0, real relations
  tested 0, hits 0 (seat 371 leg B; batch-38 README). An unrun leg is
  not a null result: these 8,194 are **still-open**, not closed, and
  must not be booked into any negative ledger as searched.
- **Controls are not closures.** 3 control pairs × 8,196 = 24,588
  control relations are encoded and CI-asserted (planted same-k must
  hit; distinct-nonce and shuffled-sighash must miss). They prove the
  checker can fire; they test 0 real relations and close 0 of the
  8,194.
- **Outside the box, nothing is closed and nothing is licensed:**
  a ∉ {−2, −1, 1, 2}, |b| > 1024, and non-affine nonce relations were
  never pre-registered. A null inside the box would leave them exactly
  as open as today, closable only by a new pre-registration with its
  own prior (328 kill criterion). Conversely their openness is not a
  reason to widen this box post hoc.
- **Adjacent lanes are not S1 closures:** biased/small-nonce leakage
  (S3, gated on signature count) is untouched by any S1 outcome,
  null or unrun; extra signatures from sibling addresses (S2) would
  create new pairs, each a new 8,196-relation instance requiring its
  own fixture record — 0 such pairs are in the repo today. Seat 415's
  rostered residual list, if it lands, books under its own
  pre-registration; it does not retroactively enlarge §1's box.

Ledger summary as of writing: **closed 2 / still-open 8,194 /
real relations tested in CI 0 / control relations 24,588 /
candidates 0 / hits 0.** S1 state: **S1-STILL-OPEN** (fixture-blocked),
consistent with seats 371, 391, 397, 400, 410. The single artefact
that changes this is `data/tx_spend_fixtures.json` fetched outside CI
per seat 371's spec (2 fixtures, public chain data, no key material);
no script change is needed for the box to run.

## 4. Integrator count transfers (apply only on landed evidence)

- Fixtures land (411–413) + box runs null with controls green
  (414–416): transfer 8,194 still-open → closed-as-searched; ledger
  becomes closed 8,196 / still-open 0 **inside the box as stated**;
  S1 verdict at 420 may read S1-CLOSED. Outside-box, S2-pair, and S3
  openness in §3 is unchanged by that transfer.
- Fixtures do not land: no transfer. 420 records S1-STILL-OPEN with
  the `FIXTURES_MISSING` leg named (417), per seat 410 §4; simulated
  or synthetic spends never count as fixture closure.
- Relation hit in 414–415: stop-and-report under the sealed-hit
  protocol (328/371) — hit count only, no scalar, no (a, b), no quiet
  ledger entry. That is batch 42's only flip path; none is expected
  and none is claimed here.
- Partial fixture landing (1 of 2 spends) closes 0 relations: the
  test is pairwise, so the transfer is all-or-nothing at 2 fixtures.

## 5. Weight movement: none claimed

Weights **K 6.4 / P 5.5 / N 88.1 verbatim, Δ = 0/0/0.** Seat 328's
0.1–0.5% prior for S1 is a judgement recorded at pre-registration;
this ledger neither spends it nor updates it. Closing the remaining
8,194 relations null would retire one named bypass test and is
booked, per ROSTER5 batch 42 and seat 410 §4, with **no weight
movement claimed from S1 either way** — a null is silent on the
pool/semantics/output-type unknowns the weights price (seat 397),
and a hit ends the programme rather than moving weights. No lane is
opened, widened, or re-ranked by this entry.

## 6. What this seat did not do

No candidates checked (0), no hits (0), no fixtures fetched, no
network, no code or shared file edited, no sibling batch-42 file
read (0 present at writing), no author contact, no run authorised,
no commit. Only file written: this one.
