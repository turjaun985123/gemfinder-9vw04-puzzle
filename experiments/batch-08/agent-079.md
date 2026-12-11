# Agent 079 — Date/time/ID + obvious scalars, and small-scalar [1, 200000] (CI closure)

**Candidates checked locally: 0. Hits: 0. NOT SOLVED.**
Nothing was run locally (standing law). This seat writes the bounded
checker `tools/ci/check_079_dates.py`; closure is claimed only when CI
runs it green and prints `hits=0`. Until then this family is
*specified*, not *excluded*.

## Hypothesis

The overlooked thing is metadata/obvious-number shaped: the key scalar
is (a) a date, time, status/author ID, or obvious puzzle number used
directly as a scalar, (b) a brainwallet-style hash of such a string in
some standard format, or (c) simply a small integer in [1, 200000]
("overlook the obvious", Shanks meme). Agent-024 inventoried the
numbers and agent-029 argued IDs/dates are dead as *designed*
parameters (snowflake = clock + server bits; causality), but both
checked **0 candidates**. This seat closes the empirical gap cheaply
so the argument never has to be re-litigated: if CI is green with
hits=0, no format in the bounded set below is the key, whatever one
thinks of the priors.

## Method — exactly what the CI script checks

Corpus transcribed from PUZZLE.md / HINTS.md / agent-024 / sources/:

- **Dates**: all 18 author post dates (2024-12-21 … 2026-12-11
  grey-map post) + 4 on-chain dates (funded 2021-01-05, spends
  2021-10-20 and 2024-11-28, balance verified 2026-12-10). 26 format
  templates each: ISO, `YYYYMMDD`, `DD-MM-YYYY`, `MMDDYYYY`, slash and
  dot orders, 2-digit-year orders, `YYYY-MM`, month-name forms
  (`21 December 2024`, `December 21, 2024`, `21 Dec 2024`, …),
  unpadded `YYYYMD`/`DMYYYY`, epoch s/ms at 00:00 UTC, epoch hex.
- **Datetimes**: the exact snowflake-decoded UTC instant of every one
  of the 28 status IDs (agent-029 decode: `(id >> 22) + 1288834974657`
  ms; integer arithmetic, no float rounding), all 15 `archive_date`
  timestamps in `sources/*.md`, the recorded original minute
  2024-12-21T04:05Z, and its UTC-5 screenshot rendering
  2024-12-20 23:05. 16 templates each: ISO with/without `Z`/ms,
  space form, compact `YYYYMMDDHHMMSS`/`HHMM`, `DDMMYYYYHHMMSS`,
  `HH:MM[:SS]`, `HHMM[SS]`, epoch s/ms, epoch hex.
- **IDs**: all 28 status IDs (agent-024's 26 + 2026-12-11
  `2131392651085906022` + the duplicate-picture reply
  `1876302952450883586` noted in the 2025-01-06 source) and author ID
  `1478800308889395208`, as decimal, hex lower/upper, three URL forms,
  and the snowflake high/low fields (`id >> 22`, `id & 0x3FFFFF`).
- **Obvious**: agent-024 tiers 1/4 — `9vw04` and case/mirror/`9vwo4`
  variants, `904`, `0405`, `0.02`, `0.0202076`, `0.02547616`,
  `$2,000.00`, sats figures (2020760, 1928356, 92404, 2547616, 20760),
  structural counts (21, 50, 525, 1050, 26, 36, 51, 52, 42, 20, 25, 6,
  7, 11, 32, and the single digits), the address, the compressed
  pubkey with and without its `03` prefix, both account names, and the
  36-char mask example.
- **Affixed core**: token/handle/`bitcoin`/`Bitcoin` as prefix or
  suffix with 5 separators (`""`, `-`, `_`, space, `:`) applied to a
  13-string core (token, original date/datetime/ID, on-chain dates,
  handle, address) — deliberately *not* affixed onto every hint date;
  that product is where bounded closure turns into unbounded grind.

Every base string also gets its reverse (mirror hint) and lower/upper
case variants where they differ. Scalar derivations per variant:
sha256, sha256∘sha256, sha1, md5 (brainwallet family), raw UTF-8 bytes
as big-/little-endian integer, direct decimal integer for digit
strings, and hex integer where parseable. Scalars are reduced mod the
curve order, zero dropped, deduplicated across families (script
prints per-family base-string and new-unique-scalar counts, so the
exact checked total is a CI output, not a claim made here).

- **Small range [1, 200000]**: every scalar, no sampling.

## Why the full 200,000 fits in CI (runtime estimate, not measured)

Naive per-candidate `verify.pubkey_compressed` is affine
double-and-add: ~256 point operations, each with a modular inverse
(`pow(x, P-2, P)`). For 200,000 keys that is ~51M inversions —
hours in pure Python; that route would force a much smaller range.

The script instead uses Jacobian coordinates (a=0 formulas), where
the addend is always the affine generator G:

- Small range: incremental addition, one Jacobian+affine add
  (~15 modular multiplications, zero inverses) per step from `1·G`
  upward; each step is tested by `X == target_x · Z² (mod P)`.
  ~3M modular multiplications total — estimated **1–5 s** on CI.
  The full [1, 200000] therefore stands; no reduction needed.
- Hash family: MSB double-and-add in Jacobian form (~256 doubles +
  ~128 adds) per unique scalar; expected order 10⁴ unique scalars —
  estimated **under ~30 s** on CI.

An x-coordinate match (probability ~2⁻²⁵⁶ per wrong candidate) is
confirmed for parity through `tools/verify.py` before counting as a
hit. A built-in self-test ties the Jacobian code to the oracle first
(1·G, 2·G known x, incremental-vs-multiply agreement for k=1..50);
if the formulas were wrong, CI goes red instead of silently
reporting hits=0 — the failure mode that would fake a closure.

## Safety

The script prints **counts and hits only** — never a candidate string,
scalar, or WIF. If CI ever prints `hits>0`, nothing secret is in the
public log; the owner re-derives the hit locally from this bounded,
deterministic construction and reports to the puzzle owner per
`tools/verify.py`'s standing instruction. No hitting key material is
committed anywhere by this seat.

## Evidence / limits

- Prior seats: agent-024 (complete numeral inventory; prize figures
  rounded, `100%` idiom, dates/IDs metadata) and agent-029 (snowflake
  causality argument) both make a hit here unlikely; this seat is
  closure, not a lead. A green hits=0 converts "dead by argument"
  into "dead by exhaustion of the stated formats".
- Bounded means bounded: formats outside the templates (other
  separators, other languages' month names, PBKDF2/scrypt/bcrypt
  brainwallets, salted hashes, date+grid hybrids) are **not**
  excluded by this seat, and no claim is made about them. Widening
  needs a mechanism from another seat predicting a specific format
  (agent-029's pre-registration rule), not a bigger net.
- The small-range leg excludes only [1, 200000] as the raw scalar.
  It says nothing about BSGS-sized ranges, which remain the Shanks
  seats' territory; 200,000 is a CI-budget choice, not a hint-derived
  bound (no reduced range has been published, PUZZLE.md).
- Exact candidate counts are intentionally not stated here: they are
  printed by CI after deduplication. Any number written in this file
  before that run would be unverified.

## Candidates checked

0 locally. CI will check: all unique scalars from the five families
above plus the 200,000 small scalars, and print the totals.

## Hits

0. Puzzle remains NOT SOLVED.

## Verdict

Specified, pending CI. On a green run with `hits=0`: date/time/ID
strings in all standard formats, obvious puzzle numbers, their
brainwallet hashes, and every scalar in [1, 200000] are empirically
dead, corroborating agent-024/029 — and the "overlooked obvious"
reading survives only in forms this net does not cover (a mechanism,
not a number). On `hits>0`: stop, do not commit anything, re-derive
locally, report to owner.

## Next

- Coordinator: wire `python tools/ci/check_079_dates.py` into CI (or
  run it in the batch-08 CI job) and record the printed counts/hits
  against this seat; this file's closure claim activates only then.
- Do not widen the format net without a predicting mechanism.
