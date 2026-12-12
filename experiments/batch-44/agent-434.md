# Agent 434 — Census-gate fix + relation permanent gate: exact YAML (batch 44)

Source: `.github/workflows/verify.yml` (current, read verbatim) and
batch-42 agent-418 §2–§3 (permanent gate required, specified in prose;
this seat turns it into paste-exact YAML). Static read + grep census
only; no local execution (CI-only law). Counts only; no candidate,
scalar, or key material in this file. Coordinator applies; this seat
edits no workflow, no shared file, and commits nothing.

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**

## 1. Measured state at this seat

- Current `verify.yml`: 2 steps — `unittest discover -s tests`, then
  a Census step echoing 3 file counts and running a bare substring
  grep for the uppercase hit token over `experiments/`, with an
  `|| echo` fallback. No `check_*.py` runs permanently (418 §2
  unchanged).
- Census counts now: assets 6, sources 55, experiments 474 files.
  The current grep matches 227 prose lines (protocol descriptions of
  the bare-marker convention) and exits 0 — so the step passes
  *because* the token is everywhere, the `hits: 0` fallback is
  unreachable, and a real marker would be buried in the same output
  and still pass. The counts are echoed, never asserted: deleting
  assets, sources, or experiment files stays green. That is the
  census-gate defect: it is a printer, not a gate, and its logic is
  inverted (found = pass).
- Anchored real-marker pattern (bare marker line, or a hits-count
  line with a non-zero count) matches 0 files today. That is the
  pattern a gate can actually fail on without false-positiving the
  227 prose lines.
- Checkers now: 193 `check_*.py` (418 counted 190; +3 since), 95
  reference the harness, 21 mention RELATION, 16 reference
  `pubkey_compressed`. Relation-blind by 418's criterion: still
  exactly the same 12 files (seats 071–075, 077–079, 092, 093, 172,
  181); 0 new blind checkers since seat 181. Convention clean,
  still unenforced.
- Bare-compare pattern in §3 (pubkey-function call or bare `pub`
  variable equality-compared against a TARGET symbol) matches 11
  files, all inside the frozen 12 (172 is blind by criterion but
  makes no candidate compare, so it never trips the pattern; it
  stays allowlisted so the list remains exactly 418's 12). It does
  not match target-integrity anchors (metadata-pubkey equality
  asserts in seats 281/288/376/413), the synthetic-target guard in
  seat 201, or vector asserts — those are not candidate compares
  and must not red the gate.
- Deprecated scalar-hit helper (`is_hit_scalar`, 376 §3.2): exactly
  1 checker names it — `check_202_relation.py`, deliberately, as a
  wrapper-agreement assert. 418 §3.2's "outside the 12-file
  allowlist" wording would red on 202 on landing; the YAML below
  fixes that with its own one-file frozen exemption. Likewise the
  bare-compare path `verify.check(` has exactly 1 checker user,
  `check_376_oracle.py`, which pins its blindness; it gets its own
  one-file exemption. Neither exemption list ever grows.
- Behavioural half needs no new test file: `check_376_oracle.py`
  already asserts, on synthetic targets only, all 3 classification
  outcomes (hit / relation / none), calls `harness.self_test()`,
  and pins that the bare-compare path reports no relation signal —
  exactly 418 §3.1's content. Running it permanently is the same
  gate with zero duplicated assertions. (Promoting it into
  `tests/` remains optional cosmetics, not a requirement.)
  `tests/` itself still has 0 mentions of relation/classify/harness.

## 2. What changes, and only this

Replace `.github/workflows/verify.yml` wholesale with §3. Triggers,
checkout, Python setup, and the unit-test step are byte-preserved in
substance. Three steps change/are added:

1. **Relation gate (behavioural)** — runs `check_376_oracle.py` on
   every push/PR. A future edit breaking the parity-mismatch
   (relation) branch of classification turns CI red. Synthetic
   targets only; its output is counts only.
2. **Relation gate (static)** — fails CI if any checker outside the
   frozen allowlists contains a bare pubkey-equality compare
   against the target, names the deprecated helper, or calls the
   bare-compare path. New checkers must use harness classification.
3. **Census gate** — counts asserted against raise-only floors
   (6 / 55 / 474, today's counts; coordinator raises floors as the
   tree grows, never lowers), and the anchored-marker scan fails
   the job (exit 1, filenames only — no line content, so no key
   material can ever be echoed by this step) if any experiment file
   declares a hit or relation hit. The 227 prose lines no longer
   print and no longer mask anything.

## 3. Exact YAML (coordinator: replace the whole file with this)

```yaml
name: verify
on: [push, pull_request]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Oracle + data tests
        run: python -m unittest discover -s tests -v
      - name: Relation gate (behavioural, synthetic classify pins)
        run: python tools/ci/check_376_oracle.py
      - name: Relation gate (static, no new bare pubkey compares)
        run: |
          allow="tools/ci/check_071_brainwallet.py tools/ci/check_072_hashes.py tools/ci/check_073_trivial.py tools/ci/check_074_greymap.py tools/ci/check_075_greymap2.py tools/ci/check_077_colours.py tools/ci/check_078_positions.py tools/ci/check_079_dates.py tools/ci/check_092_gen1.py tools/ci/check_093_gen2.py tools/ci/check_172_shanks.py tools/ci/check_181_adv.py"
          pattern='(pubkey_compressed|pubkey_fast)\([^)]*\)[[:space:]]*==[[:space:]]*([A-Za-z_]+\.)?TARGET|\bpub[[:space:]]*==[[:space:]]*([A-Za-z_]+\.)?TARGET'
          bad=0
          for f in tools/ci/check_*.py; do
            case " $allow " in *" $f "*) continue ;; esac
            if grep -qE "$pattern" "$f"; then
              echo "bare-compare: $f"
              bad=1
            fi
          done
          for f in tools/ci/check_*.py; do
            [ "$f" = "tools/ci/check_202_relation.py" ] && continue
            if grep -q 'is_hit_scalar' "$f"; then
              echo "deprecated-helper: $f"
              bad=1
            fi
          done
          for f in tools/ci/check_*.py; do
            [ "$f" = "tools/ci/check_376_oracle.py" ] && continue
            if grep -qE 'verify\.check\(|oracle\.check\(' "$f"; then
              echo "bare-check-path: $f"
              bad=1
            fi
          done
          if [ "$bad" -ne 0 ]; then
            echo "relation gate: FAIL"
            exit 1
          fi
          echo "relation gate: ok"
      - name: Census gate
        run: |
          assets=$(find assets -type f | wc -l | tr -d ' ')
          sources=$(find sources -type f | wc -l | tr -d ' ')
          experiments=$(find experiments -type f | wc -l | tr -d ' ')
          echo "assets: $assets sources: $sources experiments: $experiments"
          if [ "$assets" -lt 6 ] || [ "$sources" -lt 55 ] || [ "$experiments" -lt 474 ]; then
            echo "census floor breached"
            exit 1
          fi
          markers=$(grep -R -l -E '^(HIT|RELATION_HIT)$|Hits?: \*{0,2}[1-9][0-9]*' experiments/ --include='*.md' || true)
          if [ -n "$markers" ]; then
            echo "hit markers declared in:"
            echo "$markers"
            exit 1
          fi
          echo "hits: 0 relation_hits: 0"
```

Notes for the coordinator, binding on the apply:

- Floors are minimums at this seat's counts. Batch-44's own files
  land above the experiments floor, so no bump is needed at apply
  time; raise floors in later batches, never lower them. A floor
  breach means files were deleted — investigate, do not just lower.
- The three allowlists are frozen. A new checker that trips the
  static gate is rewritten to harness classification; it is never
  added to an allowlist. The 12 legacy files stay as-is under
  418 §4's waiver (no retroactive re-runs); if one is ever re-run
  for another reason it goes through harness classification and
  leaves the allowlist in the same commit.
- Shell is written for the default `bash -eo pipefail` step shell:
  every grep that may legitimately find nothing is inside an `if`
  or guarded with `|| true`, so a clean tree cannot fail on grep's
  exit 1, and a dirty tree fails only via the explicit `exit 1`s.

## 4. Acceptance (coordinator, on the landing commit)

1. Landing CI green with all 5 steps, relation-gate and census
   steps printing their `ok` / zero-hit lines.
2. Negative control A (scratch commit or PR, then removed): a
   throwaway checker containing a bare pubkey-vs-target equality
   compare turns the static step red naming that file; same for a
   throwaway checker naming the deprecated helper.
3. Negative control B (scratch, then removed): a throwaway
   experiment `.md` containing a bare marker line, and separately
   one declaring a non-zero hits count, each turn the census step
   red naming only the filename.
4. Negative control C (scratch branch only, never main): break the
   relation branch of classification; the behavioural step reds.
5. Until 1–4 are observed in CI, batch READMEs keep both the
   census-gate and relation-gate items OPEN. This file alone
   closes nothing — it is the specification, not the landing.

## 5. What this seat did not do

No workflow edited, no shared file touched, no checker written, no
candidates checked (0), no hits (0), no commit. NOT SOLVED stands.
