# Agent 171 — Tonelli-Shanks sqrt lanes: sqrt(x) gives y, not d

Status: NOT SOLVED. Candidates checked by this seat: 0 locally
(CI script only, no local run, per workspace law). Hits: 0,
pending CI verdict on `tools/ci/check_171_shanks.py`. Counts/hits
only; no root, scalar, hash, extract or key appears in this file
or the script output. The public pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
is public and may be named.

Sources read: `README.md`, `PUZZLE.md`, `HINTS.md` (Shanks
records), `agents/ROSTER2.md` batch 18, `data/puzzle.json`,
`data/grid.txt`, `tools/verify.py`, `tools/ci/harness.py`,
`experiments/batch-10/agent-091.md` (row 26: alternative Shanks
dead), `agent-099.md`. Context carried in: grey digits
`10219675314392290314` are a selection/order map (2026-12-11);
170/200 seats, hits 0; BSGS without an interval is dead (no
contiguous scalar constraint anywhere near the ~176+ bits it
needs); rainbow is vocabulary-only (no target hash published).

## 1. The headline error this seat exists to close

Daniel Shanks is attached to (at least) three algorithms:
baby-step giant-step, Tonelli–Shanks (square roots mod a prime),
and SQUFOF / class-group methods (seat 172's cell). The author
disambiguated himself, 2025-01-13: "an imagine of Daniel shanks
the creator of 'baby step giant step' and trust me that's very
important here". So Tonelli–Shanks starts with the evidence
against it; agent-091 already ranked it dead. This seat runs it
anyway, bounded and gated, so the cell is closed by exhaustion
of a stated enumeration rather than by ranking alone.

And the most tempting lane is vacuous, which must be said
plainly because it recurs in solver folklore:

- The target point is P = (x, y) on secp256k1:
  y² = x³ + 7 (mod p), p the field prime.
- Therefore sqrt(x³ + 7) mod p = ±y **by definition of the
  curve**. The compressed prefix `03` says y is odd, which picks
  the sign. Computing this sqrt is exactly pubkey
  decompression: it recovers the public y that anyone holding
  the published compressed pubkey already has. It is not a step
  toward the private key.
- sqrt(x) mod p (if x is a quadratic residue at all — the gate
  decides) is likewise just a field element whose square is x.
- The private scalar d satisfies P = d·G. Recovering d from P
  is the elliptic-curve discrete logarithm. Field square roots
  in F_p and the group discrete log are unrelated operations;
  there is no known or implied map from y, sqrt(x), or any
  F_p-root to d. **Any lane claiming sqrt(x) or sqrt(x³+7)
  "gives d" is an error**, full stop. If such a root, used as a
  scalar, ever hit, it would mean the author had perversely
  chosen d := y (or similar) — a key-generation claim, not a
  mathematical derivation — which is why the roots are still
  offered to the oracle once, for closure.

The same applies mod n (the group order, also prime): sqrt of
anything mod n is a scalar only in the trivial sense that every
number in [1, n) is. It would be the key only if the author had
constructed the key by squaring something published, for which
there is zero evidence. Hash values are the least arbitrary
inputs for that construction story ("author squared the hash of
the extract"), so they are what the enumeration below tests.

## 2. Gates first

Every sqrt is preceded by a Legendre-symbol residue test:
a is a quadratic residue mod prime m iff a^((m−1)/2) ≡ 1 (mod m).
Non-residues produce **no candidate** and are counted as gate
failures; roots are verified r² ≡ a (mod m) before any scalar
is offered. About half of random values should fail each gate —
that ~½ rate, identical across real and control sources, is the
null expectation, and the script prints per-family gate
pass/fail counts (counts only) so it is auditable. A real-source
gate rate far outside the control range would be the only
signal short of a hit, and even that would not be a key: it
would say the extract values are residue-biased, nothing more.

Modulus facts that shape the lanes: p ≡ 3 (mod 4), so the
p-lane root is the closed form a^((p+1)/4) — Tonelli–Shanks is
not even needed there. n ≡ 1 (mod 4), so the n-lane needs the
general Tonelli–Shanks algorithm (implemented in the script,
self-tested on small primes incl. a 1-mod-4 case, and on the
decompression fact above: odd root of x³+7, on-curve, never
printed).

## 3. Pre-registered enumeration (cap ≤ 20,000)

Deterministic order; identical pipeline for real and controls;
counts never merged. Scalar variants per verified root r mod m,
ordered and locally deduped: r mod n, (−r) mod n, (m−r) mod n.

| Family | Values | Moduli | Levels |
|---|---|---|---|
| `pubkey_public` | x; x³+7 mod p | p, n | 1 only (iterating sqrt on y would be an invented lane, not closure) |
| `real` (O/grey), `control_M`, `control_G`, `control_N`, `control_shuffled` | 5 extracts × 5 value lanes (below) | p, n | 1, then sqrt(root) gated again (level 2) |
| `grid_integers` | 46 whole-grid integers (below) | p, n | 1–2 |
| `public_strings` | token, prize address, pubkey hex, mask example × 5 value lanes | p, n | 1–2 |

Extracts per source (the programme's best-extract forms; D =
that letter's 20 pair digits in reading order, real asserted
equal to the grey digits, shuffled = standing seed 20261211
shuffle of grey, pairs formed with O): `digits20`, `pairs40`,
`nextmatch20`, `cursor20` (seat 074/161 semantics), `mask36`
= nextmatch20[:6] + token + nextmatch20 + token (the 6+5+20+5
mask shape). Value lanes per extract/string: SHA-256,
double-SHA-256, SHA-1, MD5 (digest as big-endian integer), and
raw UTF-8 bytes as integer.

Grid integers (46): each row's digit stream as a decimal
integer and each row's pairs as a UTF-8 integer (21×2), the
whole-grid digit stream as decimal, the whole grid as UTF-8
integer, the token as a base-36 integer, the grey digits as a
decimal integer.

Count bound, asserted in the script: gate tests ≤ 4 (pubkey)
+ 5 sources×5 extracts×5 lanes×2 moduli×2 levels (500)
+ 46×2×2 (184) + 4×5×2×2 (160) = **848**; scalar offers ≤ 3 per
passed gate ≤ **2,544 ≤ cap 20,000**, so truncation must be 0
and the cap is a backstop, not a plan. Expected checked count
is roughly half the bound (the residue gate), minus duplicates.

## 4. What each outcome would mean

- **Hit** (bare `HIT` from the harness, exit 2): stop, report
  to owner in chat only, never commit the key. Interpretation
  would be author-construction (d set to a root of published
  material), not a sqrt attack on secp256k1.
- **Gate rates ≈ ½ everywhere, hits 0** (expected): the
  Tonelli–Shanks cell is closed as enumerated — sqrt of pubkey
  material, of hash/raw values of the best extracts (real vs
  M/G/N/shuffled controls), and of grid-derived integers, mod
  p and mod n, two levels deep. Combined with the author's own
  BSGS disambiguation, "Shanks" should never again be read as
  Tonelli–Shanks in this puzzle without new author evidence.
- **Real-source gate rate anomalous vs controls, hits 0**:
  residue bias in grey-extract values; a curiosity about the
  extract, not a key path, and it would need a pre-registered
  follow-up before meaning anything (848 gate tests is a large
  multiplicity surface; a lone ~2σ wobble is noise).

## 5. Verdict

Prior: dead (author disambiguated BSGS; sqrt(x³+7) = y is
public decompression, and no root-to-d map exists). This seat
converts that ranking into a gated, control-separated oracle
enumeration of every sqrt lane the hint vocabulary could
plausibly mean, at ≤2,544 offers against a 20,000 cap.
**NOT SOLVED; hits 0 pending CI.** Nothing here revives BSGS
either: sqrt lanes produce isolated scalars, never the
contiguous interval BSGS/kangaroo need.
