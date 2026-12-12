# Agent 527 — R3 admitted-subset composition tension (361 vs 365 scan families)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Artefact-reading
seat only: no local build/test/grind/enumeration, no candidate/
fragment/scalar constructed or oracle-checked, no author contact,
no shared-file edit, no commit from this seat. Counts/hits only.

Sources read: `experiments/batch-37/agent-361.md`, `agent-365.md`,
`experiments/batch-45/agent-441.md`, `agent-447.md`; plus the
artefacts they cite for this question — `experiments/batch-37/
README.md` (CI 48933814407 GREEN, truncated=0), the two CI scripts
`tools/ci/check_361_tiers.py` and `tools/ci/check_365_r3.py`, and
agent-220 §2/§4/D5 (family list, family prior, multiplicity rule).
Programme state carried: HEAD 02a3747, cumulative 480, hits 0.

## Verdict up front

**Settled in definition, carried as a Run C scope blocker in
evidence.** The artefacts do not contain two competing R3 admitted
subsets. They contain two differently-scoped partitions, and only
one of them ever defines an R3 cut:

- **For the R3 admitted subset, scan is a disjoint family**
  (agent-365 / `check_365_r3.py`): grey = cross seats 101–120 +
  mask seats 131–136/139, scan = seats 121–129 carved out as its
  own family, prior grey > post_token > scan > mirror,
  multiplicity counted across the four families. This is the only
  artefact that ranks fragments and cuts an admitted set; agent-361
  explicitly does not admit any R3 subset (its §4) and its script's
  `r3_subset` row is count-only (`min(F_unique, cap)`), with no
  rank order and no composition. Agent-447's Run C brief likewise
  prices R3 under the 365 rank order.
- **For tier-table novel/multiplicity accounting, scan is a
  non-additive sub-row of grey** (agent-361 / `check_361_tiers.py`):
  `grey_exact`/`grey_prefix` already contain the scan group, scan
  is printed as `scan_semantics_nonadditive … inside_grey_not_
  independent`, and D5 multiplicity runs over 3 independent paths
  (grey, post_token, mirror_dihedral).

Both scripts agree on the underlying generation fact — seats
121–129 sit inside seat-211's capture (361: "scan group"; 365:
"captured once, labelled scan, never double-counted") — so the
union is identical either way and **no count moves**: R3 L35
`F_unique = 479`, controls 388/393/477/476, frozen ≤32
14 admitted / 465 deferred, tiled ≤35 218 / 261, truncated=0
(batch-37 README; carried verified by agent-441, priced by
agent-447). The tension is purely about attribution inside the
cut: under 365 a fragment produced by both grey (cross/mask) and
scan has multiplicity ≥2 and best-family grey; under 361's
accounting that same fragment is one grey path, multiplicity
contribution 1. Family prior also differs in effect: a scan-only
fragment ranks below post_token under 365, but would rank inside
grey (first) if 361's partition were (incorrectly) used as a rank
order — which no artefact does.

## Why this is still a Run C scope blocker

Agent-441 §2 already flagged the composition caveat and no later
artefact on record closes it (grep of `experiments/` finds no
coordinator ruling on the scan partition after 441; agent-447
adopts the 365 rank order implicitly, without declaring the
partition or publishing composition). Specifically, the batch-37
README publishes counts only — none of agent-365 §4's fill-in rows
(per-family × source rows, overlap matrix, novel contribution,
multiplicity histogram m1–m4, D4 rows, admission/cut/sensitivity
composition by family and multiplicity, cut neighbourhood) is in
the repo record. Consequences:

1. The admitted subsets (14 / 116 / 27 / 218 by band) are **priced
   but not identified** in the published record: their family/
   multiplicity composition cannot be quoted, and a future session
   could not assert `--expect-*` composition counts from artefacts
   alone.
2. The size of the partition effect is **unquantifiable from
   published counts**: the grey∩scan clean overlap at L35 (the set
   whose multiplicity differs between the two accountings) is not
   published, so nobody can state from the record how many admitted
   fragments, if any, would change under the alternative accounting.
   Claiming "composition unaffected" would be as unsupported as
   claiming it changes.
3. The D5 wording needs one explicit reconciliation: agent-220 D5
   promotes on ≥2 *independent* families ("not the same path
   counted twice"), agent-361 denies scan that independence, yet
   agent-365 lets scan contribute to R3 multiplicity. The coherent
   reading — 365 multiplicity is a rank tiebreak inside R3, not an
   independence/corroboration claim — is this seat's inference,
   not a recorded ruling, and must not be quoted as one.

None of this touches pricing, deferred counts, or closure scope
arithmetic (agent-441 §1–§3, agent-447 §1–§2 stand verbatim:
deferred ≠ closed; a subset null closes exactly the admitted
fragments at p=2..10 with the deferred count in the first
sentence). It blocks only the step from "priced subset" to
"declared Run C scope", alongside the already-open prerequisites
(Run A/B verdicts, solver, `b = 26` benchmark — agent-447 §4).

## Exact evidence needed to close the blocker

Any one of (a) or (b), plus (c), all counts-only, no new search:

- **(a) Transcription:** the `check_365_r3.py` rows from batch-37
  CI 48933814407 — `family_row`, overlap matrix, `novel`,
  `multiplicity_hist`, `d4`, and `admission`/`cut`/`sensitivity`
  lines for all four bands (agent-365 §4 list) — transcribed into
  the batch record verbatim, confirming `F_unique=479`,
  truncated=0.
- **(b) Re-run:** if the CI log rows are not retrievable, one
  counts-only CI re-run of `check_365_r3.py` at a named commit
  (coordinator wires it; this seat runs nothing locally), same
  transcription, with any count drift reported as a supersession
  line, never edited into the 479 line.
- **(c) Coordinator declaration, one paragraph in the batch
  record:** the 365 four-family partition (scan disjoint) governs
  R3 rank/cut/composition; the 361 three-path accounting (scan
  sub-row of grey) governs tier-table novel/multiplicity; R3
  multiplicity including scan is a rank tiebreak, not D5
  independent corroboration. This supersedes agent-441 §2's caveat
  by name.

With (a)/(b) + (c) on record, the composition question is closed
and R3 scope declaration is blocked only by the agent-447 §4
gates. Without them, any Run C brief must carry the blocker in
the same sentence as the admitted/deferred counts.

## Candidates checked / Hits

Checked: **0**. Hits: **0**. NOT SOLVED. Counts unchanged:
R3 `F_unique = 479` (controls 388/393/477/476), 14/465 frozen ≤32,
218/261 tiled ≤35, truncated=0. No run authorised by this seat.

## Next step (exact)

Coordinator: obtain evidence (a) or (b) above and record
declaration (c) before any Run C scope is declared; until then
carry "R3 subset priced, composition unpublished — scope blocker"
beside the 14/465 and 218/261 lines. Owner: no action from this
seat.
