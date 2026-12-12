# Agent 202 — RELATION_HIT harness fix (Round 3, Batch 21)

**Candidates checked: 0 real (9 synthetic). Hits: 0. Relation hits: 0.
NOT SOLVED. Unverified until CI runs `tools/ci/check_202_relation.py`.**

## Hypothesis

Per seat 199 §2 (finding from seat 179 §5, confirmed open by seat
190): `harness.is_hit_scalar(k)` and `Harness.scan_range`'s inline
check required x-match **and** parity match, so a candidate equal to
the negated key — a complete solve after one negation — fired the
x-match, failed parity, and was silently counted as checked/hits 0.
Mirror/relation lanes are exactly where a negated relation is the
designed outcome, so the hole had to be closed in the shared harness
before any further mirror/relation/fragment lane runs.

## Method

Implemented seat 199 §2 items 1–8 exactly in `tools/ci/harness.py`
(this seat's assigned shared file), plus a counts-only self-test
script `tools/ci/check_202_relation.py`. No local runs (CI-only
law); syntax verified by reading the diff. No candidate material is
printed anywhere; no commit/push by this seat.

Changes to `tools/ci/harness.py`:

1. `_COUNTERS` gains `"relation_hits"`; `report()` prints it per
   family and in the total.
2. `classify_point(pt, k, target_x=TARGET_X, target_pub=TARGET_PUB)`
   returns `"hit"` / `"relation"` / `None` exactly as specified
   (parameterised for synthetic-target testing);
   `classify_scalar(k)` wraps it over `jac_mul_g(k)`.
   `is_hit_scalar(k)` kept as a deprecated wrapper returning
   `classify_scalar(k) == "hit"`. `x_matches()` retained unchanged.
3. `HitFound.__init__(self, kind)`, kind ∈ {"hit", "relation"}
   (asserted; carries no candidate material).
   `_record_hit(family, kind)` increments `hits` or
   `relation_hits`, sets `self.hit`, raises `HitFound(kind)`.
4. `check_scalar` uses `kind = classify_scalar(k)` and records any
   non-None kind.
5. `scan_range` uses `kind = classify_point(pt, k)` and records any
   non-None kind, removing the duplicated x-match/parity logic.
6. `run()` catches `HitFound as e`, prints counters, then bare
   `HIT` if `e.kind == "hit"` else bare `RELATION_HIT`, returns 2
   in both cases. Never prints family/candidate.
7. `self_test()` gains the specified synthetic-target (generator)
   assertions: scalar 1 → `"hit"`, negated generator →
   `"relation"`, `classify_scalar(2) is None` — proving the
   relation path fires before any real candidate is trusted, in
   every harness run.
8. Module docstring updated: an x-match without parity is a
   relation hit (negated key = solve), reported as bare
   `RELATION_HIT`, exit 2, never silently counted as checked.

Self-test script `tools/ci/check_202_relation.py` (cap 8, counts
only, no bare hit token printed): runs `harness.self_test()`, then
6 synthetic `classify_point` cases over two synthetic targets
(generator and twice-generator: 2 hit / 2 relation / 2 None, each
asserted), `classify_scalar` + deprecated-wrapper agreement on a
known non-hit scalar, `HitFound` kind carrying/rejection,
`_record_hit` counter+kind plumbing for both kinds on synthetic
families, and one small-cap `Harness.run()` over 3 known non-hit
scalars asserting rc 0 with `relation_hits=0` in the report.

## Evidence

- Static: full `git diff tools/ci/harness.py` read line by line
  against seat 199 §2 items 1–8; each item present, nothing else
  changed in the file.
- Compatibility grep over `tools/ci/*.py`: the only external
  reference to the changed API is `except harness.HitFound` in
  `check_106_cross.py`, which remains valid (the exception is now
  raised with a kind, caught the same way). No seat script calls
  `is_hit_scalar`, `_record_hit`, or `harness.x_matches` directly
  (seats 079/093 define their own local `x_matches`).
- No execution evidence yet: by design. The verdict below is
  conditional on CI running `check_202_relation.py` green
  (expected prints include `self_test=ok`,
  `classify_point synthetic_cases=6 hit=2 relation=2 none=2`, and a
  total line with `relation_hits=0`).

## Candidates checked

0 real candidates. 9 synthetic scalars total (6 classification
cases + 3 in the small-cap run), all with outcomes known by
construction. Cap 8 on the harness run; truncated 0 by
construction.

## Hits

0. Relation hits 0. Puzzle remains NOT SOLVED; this seat searched
nothing — it closed a reporting hole so future lanes cannot
silently miss a negated-key solve.

## Verdict

Fix implemented exactly per seat 199 §2 items 1–8, **unverified
until CI**. Item 9 (same x-only branch in the pre-harness
direct-compare scripts 071–075, 077, 079, 092, 093, 181, and the
seat-script template) is outside this seat's assigned file and was
not applied; past nulls keep the recorded caveat (negated-key
probability negligible outside relation lanes, per seat 190), and
past lanes should not be re-run solely for this.

## Next

- Coordinator: add a workflow step running
  `python tools/ci/check_202_relation.py` in the batch-21 CI round
  and record the verdict; a red run here blocks trusting any
  batch-21 lane that uses the harness.
- Future mirror/relation/fragment seats must use the harness (or
  replicate the classify/RELATION_HIT discipline) and quote
  `relation_hits` alongside `hits` in their counts.
- Seat 199 §2 item 9 remains open for the coordinator/template
  owner.
