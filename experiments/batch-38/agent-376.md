# Agent 376 — Oracle + data-integrity audit (batch 38)

Scope: static read of `tools/verify.py` (63 lines), `tools/ci/harness.py`
(446 lines), `tests/` (`test_verify.py` 25 lines, `test_grid.py` 45
lines), `.github/workflows/verify.yml`, plus grep census of
`tools/ci/check_*.py` call sites and the seat-209/210 exit-code specs.
No local execution (CI-only law); all findings below are by reading.
One new file: `tools/ci/check_376_oracle.py`, pure-stdlib additional
oracle property checks, counts-only, synthetic/boundary scalars only.
It is **not wired into the workflow** — `verify.yml` currently runs
only `python -m unittest discover -s tests -v` plus a census step, no
`check_*.py` at all — so the coordinator must add a step for it (and
for any seat checker) or it never runs. Unverified until CI green.

**Candidates checked: 0. Hits: 0. Relation hits: 0. NOT SOLVED.**
(The property script offers no real candidate; its only real-target
classifications are the known non-hits k=2,3,4, as seat 202 did.)

## 1. Verdict in one paragraph

The core oracle is sound: secp256k1 constants, compressed-pubkey
derivation, Base58Check WIF decode, and the harness x-match +
parity-confirm classification are all correct by reading, and the
harness self-test ties the Jacobian paths to the affine oracle. The
risks are around the edges, not the centre: (a) target integrity in
the permanent test gate is circular (pubkey/address tied only to
`data/puzzle.json`, never derived from each other or checked
on-curve); (b) relation (negated-key) detection exists **only** in
the harness — `verify.check`, `is_hit_scalar`, and every direct
`pubkey_compressed(k) == TARGET_PUB` seat are relation-blind;
(c) `Harness.run()` returns 0 both for "exhausted" and for
"truncated at cap", so exit code alone can overclaim a null;
(d) seats 209 and 210 froze **conflicting** exit-code meanings for
3/4 and no solver exists to have resolved them; (e) several
input-normalisation gaps (whitespace, `0x`, unpadded hex) fail
closed with an exception rather than a miss — safe if the caller
notices, a false negative if the caller swallows it.

## 2. `tools/verify.py` — WIF decode and pubkey compare

Correct by reading:

- Constants `P`, `N`, `G` (lines 10–13) are the standard secp256k1
  values; `TARGET_PUB` is 66-char lowercase hex with `03` prefix.
- `_add` (16–26): inverse points (`x1==x2`, `y1+y2≡0`) return
  infinity before the doubling branch, so doubling a y=0 point also
  returns infinity; slope formulas standard. No on-curve validation,
  but all internal points are multiples of G.
- `pubkey_compressed` (28–34): range-gated `1 <= priv < N`,
  double-and-add, parity prefix `02`/`03`, x zero-padded to 64 hex.
  Comparison in `check` (55–60) is exact string equality against a
  lowercase target — no case or padding mismatch possible from this
  function.
- `b58decode` (36–42): leading `1`s become leading zero bytes,
  minimal big-endian body; bijective except `"" -> b""`. Rejects
  `0 O I l` and whitespace via alphabet membership. Error message
  names the offending character — harness correctly swallows it
  whole (`literal_wif_scalar`, harness 237–253); any other caller
  that prints the exception leaks one candidate character.
- `wif_to_priv` (44–53): double-SHA256 checksum, mainnet `0x80`
  only (testnet `0xEF` rejected), accepts exactly 32-byte
  uncompressed or 32-byte + `0x01` compressed; a 33-byte key not
  ending `01`, 31-byte and 34-byte keys all rejected. Extra leading
  `1`s shift the prefix byte to `0x00` and are rejected.

Edge cases / defects (all pinned in `check_376_oracle.py`):

1. **No range check in `wif_to_priv`.** A checksum-valid WIF for
   scalar 0, `N`, or `2^256-1` decodes happily; only `check()` /
   `pubkey_compressed` / harness `_offer` reject it. Any seat using
   `wif_to_priv` output without a range gate (9 files reference it)
   must gate itself.
2. **Empty-body WIF raises `IndexError`, not `ValueError`.** A
   4-byte payload that is exactly the checksum of `b""` passes the
   checksum, then `body[0]` (line 49) indexes an empty body.
   Unreachable through the harness (51/52-char shape gate + broad
   `except`), reachable through `verify.check` directly.
3. **`check()` normalisation gaps.** Only exactly-64-char hex is
   treated as hex. Unpadded 63-char hex, `0x`-prefixed, or
   whitespace/newline-padded candidates fall into the WIF path and
   raise `ValueError`. Fail-closed, but a caller with a broad
   `except: continue` turns the true key in the wrong format into a
   silent miss. Uppercase 64-char hex **is** accepted.
4. **Relation blindness.** `check()` returns `hit: False` for the
   negated key with no relation signal (pinned synthetically by
   monkeypatching `TARGET_PUB` to the generator pubkey in the
   property script, restored in `finally`). Same for the CLI
   (62–63), which also exits 0 whether `hit` is true or false and
   prints the pubkey — fine for a manual tool, never wire it into
   a grind.
5. **Bool scalar.** `pubkey_compressed(True) == pubkey_compressed(1)`
   (bool is an int subclass). Harness `_offer` explicitly rejects
   bool; verify does not. Harmless, pinned.
6. **Unbounded input.** `check()`/`b58decode` accept arbitrarily
   long strings (quadratic-ish big-int work). The harness shape
   gate bounds this; direct callers do not.

## 3. `tools/ci/harness.py` — classification and accounting

Correct by reading:

- Jacobian double/add/mixed-add (80–143), MSB `jac_mul_g` (145–152),
  cross-multiplied x-match with no inversion (170–175, duplicated
  inline in `classify_point` 178–189). `classify_point` confirms an
  x-match against the affine oracle: parity match = `hit`, mismatch
  = `relation`. This is the right design: the cheap path can only
  over-trigger into one oracle call, never silently miss a negated
  key.
- `self_test` (202–234) ties mul vs oracle at k = 1,2,3,5,0x12345,
  N−2, N−1, general add, inverse add, 50 incremental steps, and
  synthetic hit/relation/None classification. Seat 202's checker
  re-proves classification against two synthetic targets. The
  property script extends this: 64 deterministic pseudo-random
  scalars Jacobian-vs-oracle, 16 general-add splits, 200 incremental
  steps, group-order and target-on-curve checks.
- `_offer` (314–334): bool/non-int/out-of-range counted `invalid`;
  duplicates counted before the cap check; truncated offers are not
  added to `seen`, so repeats past the cap keep counting as
  truncated. Hit counters increment before `HitFound` raises, and
  `run` (425–446) reports counters then a bare `HIT` /
  `RELATION_HIT` token, returning 2 for both — token, not exit
  code, distinguishes them, as documented.

Risks / defects:

1. **`run()` returns 0 when truncated.** Cap exhaustion and true
   exhaustion are indistinguishable by exit code; only the printed
   `truncated=` counter separates them (pinned). Every seat report
   claiming "exhausted" must quote `truncated=0`, and the
   coordinator should treat a missing truncated count as unknown,
   not zero. Empty family set also returns 0.
2. **Relation blindness outside the harness.** Census at audit time:
   `verify.check` used only in `tests/`; `is_hit_scalar` (196–199,
   deprecated, returns False for a relation hit) referenced only by
   seat 202's checker — good. But 11 seat checkers contain a direct
   `pubkey_compressed(...) == TARGET_PUB` comparison (071, 072, 073,
   074, 078, 079, 093, 181, plus 201/281/288 anchor asserts), and
   only 18 of ~185 checkers mention `RELATION` at all, while 80
   import the harness. The pre-harness seats (071–093 era) and 181
   would have counted a negated-key candidate as a plain miss.
   Probability any given family contained exactly the negated key
   is the same as containing the key, so this does not weaken those
   nulls materially — but it must not recur: new seats should use
   `classify_scalar` / `Harness` only, never a bare pubkey compare.
3. **`classify_point(pt, k)` trusts `pt == k*G`.** A mismatched
   pair with an x-match yields a spurious `relation` (false
   positive, oracle-confirmed only for parity), and a wrong `pt`
   yields a false negative. `scan_range`'s incremental point is the
   load-bearing caller; its correctness rests on `jac_add_g`, which
   the self-test + property script now cover to 200 steps, but a
   million-step scan is still extrapolation — the formula is
   step-local and mod-P, so no drift accumulates; risk is low.
4. **Public-API edge crashes (pinned).** `classify_point(None, k)`
   and `classify_scalar(0)` raise `TypeError` (unpacking infinity);
   `classify_scalar(k >= N)` wraps modulo the group order and, on
   an x-match, raises `ValueError` from the oracle;
   `jac_mul_g(-1)` silently returns G (`bin(-1)[2:] == "b1"`).
   All unreachable through `_offer`'s range gate; all traps for
   direct callers.
5. **Inapplicable lanes vanish from counters.** `check_string`
   (354–363) counts only scalars a lane actually derives; a
   WIF-shaped string failing the checksum, or any string through
   the `wif` lane, leaves no trace in `generated`. Family counters
   therefore undercount strings offered — a seat cannot distinguish
   "10,000 strings, none WIF-shaped" from "0 strings" from counters
   alone (pinned).
6. **`derive` decimal lane** (256–288): `str.isdigit()` accepts
   Unicode digits — Arabic-Indic digits parse to a scalar (checked,
   harmless), superscript `²` raises `ValueError` and crashes the
   run (CI red, not a silent miss). `utf8be/utf8le` on a huge string
   builds a huge int before the range gate rejects it.
7. **`scan_range(dedupe=False)`** (369–396): repeats consume cap and
   count as `checked`; the disjointness guarantee is the caller's
   word. Cap burned on duplicates can truncate real coverage while
   counters look healthy (pinned).
8. **Asserts everywhere** (`self_test`, cap, range, `HitFound`
   kind): `python -O` would strip the entire safety net. CI runs
   plain `python`; keep it that way and never add `-O`.
9. `x_matches` (170–175) is dead code inside the harness
   (`classify_point` inlines it); seats 079/093 carry their own
   copies. Harmless, but three copies of the x-match predicate is
   two too many.

## 4. Exit codes: seats 209 vs 210 conflict — still open

| Code | Seat 209 (§3.5) | Seat 210 (§4, "frozen") | Harness (actual code) |
|---|---|---|---|
| 0 | complete null | completed null, completed = planned | exhausted **or truncated or empty** |
| 2 | hit / relation hit | hit / relation hit | hit / relation hit |
| 3 | paused, resumable | precondition failure (census/self-test/RSS/checkpoint) | — (exceptions exit 1) |
| 4 | resume refused / invalid state | interrupted, valid checkpoint, resumable | — |
| 5 | internal error | — (unassigned) | — |

3 and 4 mean opposite things in the two specs: resumable-pause is
209's 3 but 210's 4; invalid/refused is 209's 4 but closest to
210's 3. Seat 296's gate table (G8) cites "exit codes 0/2/3/4, spec
frozen (210 §4)" and §2 says "same exit codes", implicitly adopting
210 — but G7/G10 still incorporate seat 209's checkpoint protocol,
whose §3.4 table hard-codes exit 3 = pause and exit 4 = resume
refused. No solver exists in the repo, so nothing implements either
spec and the conflict is purely documentary — but it must be
resolved **before** the owner-PC solver is built, in one place, or
the run record's exit code will be unreadable. Recommendation:
adopt 210's 0/2/3/4 (it is the frozen command spec and 296 already
points at it), amend 209's §3.4/§3.5 to match (pause → 4, resume
refused → 3), keep 5 = internal error from 209 as an addition, and
note the harness convention separately (0/2, exceptions = 1, hit
turns the CI step red — read the token, not the colour). Also note
`verify.py` CLI exits 0 on hit and non-hit alike (§2.4 above), and
the workflow census step `grep -R "HIT" experiments/` matches
documentation prose, so it can never print `hits: 0` — it is not a
hit detector and should not be quoted as one.

## 5. Test coverage gaps

`tests/` is the only permanent CI gate, and it is thin on the
oracle: 4 tests in `test_verify.py` (k=1 pubkey, compressed WIF for
k=1, base58 rejects `9vw04`, data integrity) and 3 strong grid tests
in `test_grid.py` (shape/alternation, letter cycle, digit census +
lag repeats — no gaps found there). Missing from `tests/`:

- **Non-circular target integrity.** `test_data_integrity` ties
  `puzzle.json` to `verify.TARGET_PUB/TARGET_ADDR` — two copies of
  the same transcription. Nothing in `tests/` checks the pubkey is
  on-curve, its parity prefix matches a real y, or
  `HASH160(pubkey)` equals the bech32 witness program. Seat 080's
  checker derives exactly that (pure-Python RIPEMD160 fallback +
  bech32 decode) and seat 288 re-asserts it, but seat checkers are
  not in the permanent workflow. A single-character transcription
  error copied into both files would make every seat a false
  negative forever while CI stays green. `check_376_oracle.py`
  re-asserts all three properties (on-curve, parity, address
  derivation, reusing seat 080's `hash160`/`witness_program`);
  ideally these move into `tests/test_verify.py` permanently —
  that is a shared edit, so it is a coordinator decision, not done
  here.
- WIF: uncompressed form, bad checksum, testnet prefix, bad
  compression marker, wrong key lengths, boundary scalars
  (1, 2^255, N−1) shape-gate first characters (`K`/`L`/`5`).
- Pubkey vectors beyond k=1 (k=2, k=3, N−1/N−2 parity flips),
  range rejects (0, N, negative).
- `check()` hex path (lower/upper), synthetic hit path, relation
  behaviour.
- Harness: nothing in `tests/` imports it. `self_test` runs only
  when a seat script runs; classification, cap/dedupe/truncation
  accounting, and lane behaviour have no permanent gate. Seat 202's
  checker covers classification; `check_376_oracle.py` covers the
  rest as pins. Neither runs unless wired into CI.

`check_376_oracle.py` (321 lines) covers all of the above as
property checks with a counts-only summary line; quirks are pinned
and labelled as pins, so a future fix that changes one fails CI
loudly and forces the audit text to be updated with it. Its own
failure mode is assertion traceback, exit 1 — never 2, never a hit
token — so it cannot be mistaken for a solve.

## 6. False-negative risk ranking

1. **Target transcription error** (circular integrity, §5) — low
   probability, total impact, cheap to close permanently. The
   property script closes it for any CI run that includes it.
2. **Truncated run read as exhausted** (§3.1) — exit 0 either way;
   mitigated only by quoting `truncated=0` in every seat report.
3. **Relation-blind call sites** (§2.4, §3.2) — pre-harness seats
   only in practice; ban bare pubkey compares in new seats.
4. **Format normalisation** (§2.3) — true key in unpadded-hex /
   `0x` / whitespace form raises instead of hitting; dangerous
   only under a swallowing `except`. `literal_wif_scalar`'s broad
   `except` is the same shape: any future `wif_to_priv` bug becomes
   a silent "not a WIF".
5. **Lane/counter invisibility** (§3.5) and **dedupe=False cap
   burn** (§3.7) — coverage overclaimed from counters.
6. **209/210 exit-code conflict** (§4) — no solver yet, so no run
   has been misread; resolve before building one.
7. EC arithmetic itself — no defect found by reading; self-test +
   seat 202 + property script cross-checks make a silent EC false
   negative the least likely failure on this list.

## 7. Recommendations (coordinator decisions, none applied here)

- Wire `tools/ci/check_376_oracle.py` into the batch-38 CI steps;
  consider promoting its target-integrity section into
  `tests/test_verify.py` so it runs on every push.
- Resolve 209 vs 210 exit codes in favour of 210 (+209's 5) before
  any solver work; amend the losing document.
- Require `truncated=0` quoted in seat reports claiming exhaustion;
  consider making `Harness.run` return a distinct code (e.g. 3) on
  truncation in a future shared edit — that would change seat
  conventions programme-wide, so it needs a ruling, not a patch.
- Ban new bare `pubkey_compressed == TARGET_PUB` / `verify.check`
  grind paths; harness classification only.

Candidates checked: **0**. Hits: **0**. Relation hits: **0**.
**NOT SOLVED.** New file `tools/ci/check_376_oracle.py` unverified
until CI; no shared files edited, nothing committed by this seat.
