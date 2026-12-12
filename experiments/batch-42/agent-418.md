# Agent 418 — Oracle relation-blindness follow-up disposition (batch 42)

Source: batch-38 README seat-376 line ("relation blindness in 11 old
checkers; property script wired") and agent-376 §2.4, §3.2, §5–§7.
Static read + grep census only; no local execution (CI-only law).
Counts only; no candidate, scalar, or key material in this file.

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**

## 1. Disposition

**PERMANENT GATE — required, not waived.** The follow-up stays OPEN
until the coordinator lands the gate in §3; this seat's write scope
(one file) cannot land it, and claiming closure without it would be
false. One sub-item is waived with reason (§4): retroactive re-runs
of the legacy relation-blind families.

## 2. Current state, measured

- `.github/workflows/verify.yml` runs exactly 2 steps: unit tests
  (`tests/`) and the census grep. No `check_*.py` runs in the
  permanent workflow, including `tools/ci/check_376_oracle.py`.
  (Batch-38's "property script wired" was batch-scoped CI, not the
  permanent gate; the script exists on disk, unwired today.)
- `tests/` (2 files) contains 0 mentions of relation, classify,
  harness, or negation. The permanent gate therefore proves nothing
  about relation detection: a future edit breaking
  `classify_point`'s parity-mismatch branch, or a new seat writing
  a bare pubkey compare, turns no CI red.
- Checker census at this seat: 190 `check_*.py` files; 96 reference
  the harness; 20 mention RELATION; 17 reference
  `pubkey_compressed`. By the criterion "references
  `pubkey_compressed` and mentions none of relation/classify/
  harness", 12 legacy checkers are relation-blind (seats 071–075,
  077–079, 092, 093, 172, 181). Seat 376 counted 11 by the narrower
  direct-compare criterion; the difference is criterion, not drift.
- Practice since seat 181 is already clean by the same census: 0 new
  blind checkers in seats 182–410, and the recent pubkey-touching
  checkers (314, 376) both carry explicit relation legs/pins. The
  convention works; it is simply unenforced, which is exactly the
  gap 376 §7 flagged ("ban new bare compares; harness only").

## 3. The gate (coordinator shared edit, specified exactly)

Two parts, both in the permanent workflow, neither batch-scoped:

1. **Behavioural, in `tests/`** (new test file or `test_verify.py`
   addition): synthetic-target classification asserting all 3
   outcomes — hit, relation, none — through the harness
   classification path, plus a pin that the bare-compare path
   (`verify.check`) reports no relation signal, so its blindness is
   documented behaviour, not an accident. Synthetic targets only;
   0 real candidates. This is the relation slice of
   `check_376_oracle.py` promoted into `tests/`, as 376 §5
   recommended for target integrity; promoting the whole script's
   target-integrity section at the same time closes that sibling
   item too, but is not required by this disposition.
2. **Static, in the workflow**: a grep step failing CI if any
   `check_*.py` outside a frozen 12-file legacy allowlist (the
   seats named in §2) contains a bare pubkey-equality compare
   against the target, or calls the deprecated scalar-hit helper
   376 §3.2 named. Allowlist entries are never added to; a new
   checker needing a pubkey compare uses harness classification.

Acceptance: both parts green in CI on the landing commit, and the
static step demonstrably red on a planted bare compare in a scratch
checker (negative control), then removed. Until that CI run exists,
batch READMEs must carry this item as OPEN, not closed.

## 4. Waived, with reason: retroactive re-runs

Re-running the 12 legacy blind families purely to catch a negated
key is **waived**. Reason (376 §3.2, unchanged): the probability a
closed family contained exactly the negated key equals the
probability it contained the key, so those nulls are not materially
weakened; the re-run cost is the full family cost to test 1
additional scalar per family. If any legacy family is ever re-run
for another reason, it must go through harness classification and
the waiver lapses for that family.

## 5. Why not waive the gate itself

A relation hit is a solve (the negated scalar inverts directly), so
relation blindness is a false-negative channel with the same payoff
as the hit channel. The cost asymmetry is extreme: the gate is a
few synthetic assertions plus one grep step, running in seconds on
every push, versus an unenforced convention that 12 historical
checkers already violated before the harness existed. Waiving would
also contradict 376's ranking (§6 item 3) with no new evidence
against it — the census in §2 confirms the risk is dormant, not
absent. Dormant + cheap to pin = pin it.

## 6. What this seat did not do

No shared file edited (tests, workflow, harness, verify all
untouched — coordinator scope), no checker written, no candidates
checked (0), no hits (0), no commit. NOT SOLVED stands.
