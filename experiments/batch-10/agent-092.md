# Agent 092/100 — Candidate generator v1 for the top hypothesis

**Candidates checked in this seat: 0. Hits: 0. NOT SOLVED.**
Cumulative before this seat: 259,274 oracle-checked, hits 0.
Nothing run locally (CI-only law); no commit, no workflow edit.
Script: `tools/ci/check_092_gen1.py` — counts/hits only, never a
candidate, scalar, WIF, passphrase or construction label; cap 20,000
checks; Jacobian EC self-tested against `verify.pubkey_compressed`
on 5 scalars before the sweep; scalars deduped globally; on a hit it
prints counts so far and exits 2 (reproduce privately from the
deterministic generation order).

## Top hypothesis

Agents 066 + 069 + 090 converge on one shape: the grey digits
`10219675314392290314` are a selection-and-order map (author,
2026-12-11), the leading hand rule is the **next-matching-digit
scan** (066 #1: scan forward, take the letter of the next pair whose
digit equals the next grey digit), 20 picks fill the mask's middle
run exactly (069: 6+5+**20**+5=36, strongest as a hashed preimage),
and any near-miss is most plausibly **one pipeline step / one
mutation** away (090). Generator v1 therefore enumerates the
single-mutation neighbourhood of that shape — and only what batch 08
did not already exhaust.

## Duplicate avoidance (what 074/075/077/078 already closed)

| Seat | Exhausted | Deliberately not regenerated here |
|---|---|---|
| 074 | Scan A (continuous fwd / restart-per-anchor / backward), B skip, C take-d, D bucket; O+M/G/N; lengths 20/36/40/51/52; literal gate + sha256 of exact uppercase string; digit scalar | The base scan itself, B/C/D standalone, M/G/N controls (oracle hit needs no control, cf. 078) |
| 075 | Mask frame `[6][token][20][token]` with **batch-06** picks × 24 sixes × 4 token/hash combos; pair-collapse windows; take-d windows | Those picks in the frame; pair-collapse; take-d windows |
| 077 | Colour-sequence maps F1–F7 × 12 hash/scalar stages incl. lower/reverse/token-affix | Colour sequences as map source |
| 078 | Base scan (start 0 / after first O) as selector for position value streams, scalar transforms and 9×10 hash reps | Position encodings; base-scan hash reps |

The unexhausted intersection is exactly: **066 A–E picks inside the
069 frame** (074 hashed them alone, 075 framed older picks), plus
the mutations 074 explicitly deferred (reversed digit order,
case-folding, `0/O→o` repair, E rules) and 090's single-mutation
axes (traversal/mirror order, pointer, take offset, start,
eligibility, chunk parsing).

## Enumeration (exact, as coded)

**Picks — 36 strings of 20 chars before dedupe** (a scan variant
whose sought digit has no eligible match in a full 525 loop yields
no pick and is counted `skipped_no_match`, never looped on):

- **Scan mutations (11)** — each mutates one axis of the exhausted
  base scan: column-major traversal; per-row-mirror traversal;
  reversed grey digit order; inclusive pointer (restart at match);
  restart-from-start pointer; take next pair; take previous pair;
  start at first grey pair inclusive; coloured pairs ineligible;
  coloured pairs only; two-digit-chunk pair indices mirror-doubled
  to 20 (weakest variant — parsing mutation, flagged).
- **Agent 066 E rules (14)** — deferred in 074 until A–D returned
  null, which batch 08 confirmed: E1 nth-occurrence (letters A–T and
  cycle[0:20], `0→10`, take paired digit, 2); E2 cumulative skip
  along alphabet/cycle strip (starts A/O/T × advance `d`/`d+1`, 12).
- **B/C/D picks (11), frame-only** — B per-O `+(d+1)`/`+(d−1)`
  letter+digit (4); C take-d runs truncated to 20 (3); D bucket
  reading first-20 letters (2 orders × 2 pools = 4).

**Stages:**

1. **Standalone** (scan+E picks, ≤25 unique): transforms exact /
   lower / reverse / repair `0,O→o` / token-prefix / token-suffix /
   token-both-ends (7) × sha256 / double-sha256 / BLAKE2s-256 (3)
   = **≤525** generated.
2. **Frame36** (all ≤36 unique picks): same 24 leading-six sources
   and same 4 token/hash combos as seat 075 (literal token × 3
   hashes, repaired token × sha256), for comparability
   = **≤36×24×4 = 3,456** generated.
3. **Extend52**: the 10 scan mutations continued natively to 52
   chars (grey digits cycle), transforms exact/lower/reverse/repair
   × sha256 (**≤40**) plus a literal-WIF gate (52 chars, `K`/`L`
   prefix, `verify.wif_to_priv` frame+checksum) on exact and
   repaired strings (gate-pass expected 0; any pass is itself a
   signal, cf. 074).

**Total ≤ 4,041 generated** before dedupe, far under the 20,000 cap
(asserted in-script; truncation cannot engage). Double mutations
(e.g. mirror traversal × reversed grey), other sixes, other hashes
and separator/salted spellings are v2 axes, excluded by the
single-mutation discipline — widening them now is the multiplicity
trap agents 060/075 warned about. The leading six remains unsourced
(069); reusing 075's list spends the same post-hoc budget on the
top-ranked picks rather than inventing a new one.

## Verdict / interpretation (pre-registered)

Prepared, unverified — CI is the judge. A hit in any family is
decisive and reported by counts only. A clean miss closes exactly
this enumeration: the single-mutation neighbourhood of the
scan→20-picks→frame/hash shape, E rules, and B/C/D-in-frame. It
does not close double mutations, other traversals/starts, a sourced
leading six, or a non-hash completion (BSGS placement, batch 07).
If this returns clean, the top hypothesis as stated is materially
weakened: base scan (074/078), frame with old picks (075) and now
its one-mutation neighbourhood would all be null, and the next
generator should be built on the next-ranked hypothesis rather than
widening this one's axes without a new sourced reason.

## Next

Integrator: wire `python3 tools/ci/check_092_gen1.py` into CI,
record the printed counts verbatim here and in the batch-10 README.
Candidates checked / hits remain **0 / 0** until that run.
