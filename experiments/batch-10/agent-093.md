# Agent 093 — Candidate generator v2 (runner-up): grid-extracted passphrase → SHA256

Status: NOT SOLVED. Candidates checked: 0 (locally; CI run pending
coordinator wiring). Hits: 0 known.

Deliverable: `tools/ci/check_093_gen2.py`. Nothing was hashed or
checked locally (CI-only law); no workflow was edited and nothing
was committed — the coordinator wires the workflow.

## Hypothesis

Runner-up to the grey-map line, and the strongest brainwallet hybrid
left standing after batch 08: batch-03's best hybrid (1) was
"grid-extracted passphrase -> SHA256", batch-04 kept the brainwallet
reading of the rainbow hints alive (rainbow tables crack hashed
passwords; the literal table lookup is dead for want of a target
hash), and batch-09 left the extraction step as the burden of proof.
Seat 071 falsified the frozen text/grid-string list (1,343 generated,
852 unique, hits 0) — but that list contains no *extracted*
passphrase: its grid group E1 is whole-grid / row / column strings
only, and its token affixes (G5/E4) were applied to phrases, never
to a grid extraction. This seat generates the extraction families
071 never touched, under the identical construction:

`k = int.from_bytes(SHA256(UTF-8 passphrase), "big")`, rejected
(not wrapped) if `k == 0` or `k >= N`; hit iff the compressed
pubkey equals the published target (`tools/verify.py`). No double
hash, no alternative KDF, no scalar-from-string: those were seat
072's territory and stay out.

Disjointness from 071 is enforced mechanically, not by inspection:
the script loads the exact 1,343 strings of
`check_071_brainwallet.build_groups()` as an exclusion set and
drops any generated candidate equal to one of them before hashing
(counted as `excluded_071`). Whatever CI checks here is therefore
provably not a re-check of seat 071. Candidates are then
deduplicated by exact UTF-8 bytes in family order.

## Families (generated counts asserted in-script; cap 20,000)

| Family | Bases | Variants/base | Generated |
|---|---|---|---|
| skip_primary | 10 sources × 92 offsets | 8 | 7,360 |
| skip_alt | 10 sources × 49 offsets | 8 | 3,920 |
| mirror | 56 readings | 10 | 560 |
| colour | 212 streams | 18 | 3,816 |
| **Total** | | | **15,656** |

### skip_primary — skip-cipher extractions, N = 20, 21, 25, 26

Batch-03's strongest skip parameters (1050/20 → 52 chars,
1050/25 = 42, 525/25 = 21, plus 21 and 26), pre-registered here
before use as batch-03 demanded. Stride = N, every offset
`0..N-1` (so 1-indexed "every Nth" is offset N-1), over 10 source
streams: whole grid row-major; letters only; digits only;
column-major; swapped pairs (digit-letter); mirror-whole (reversed
grid); each row mirrored; rows reversed; pair units
(letter+digit as one unit); swapped-pair units. The mirror sources
make skip-on-mirror distinct from mirror-of-skip; both are
generated and dedupe arbitrates.

Variants per extraction (8, bounded): identity, lowercase, mirror,
mirror+lowercase, all unaffixed; plus identity with the token
`9vw04` in the four placements 071 used for phrases
(`9vw04␣s`, `s␣9vw04`, `9vw04s`, `s9vw04`). Lowercase+affix and
mirror+affix are deliberately out of bound — that is where the cap
would blow, and neither has a hint behind it.

### skip_alt — "skip N, then take" (strides 22, 27)

The other reading of a skip cipher: skip N characters, take one,
i.e. stride N+1. For N = 20, 25 that gives strides 21, 26, already
generated as primary strides, so only the genuinely new strides
22 (from 21) and 27 (from 26) are generated, same sources,
offsets and variants. This closes the stride ambiguity for the
four pre-registered N without double-counting.

### mirror — dihedral and boustrophedon readings

071's E1 held identity, mirror-whole, reversed rows, mirrored
rows, column-major and its mirror. New here: the remaining
dihedral readings (rotations and the other reflections) of the
whole 21×50, letter 21×25, digit 21×25 and pair grids (8 readings
× 5 grids = 40 bases), plus boustrophedon/snake readings (rows
L→R-first, rows R→L-first, columns top-down-first, columns
bottom-up-first) of the whole/letter/digit/pair grids (16 bases).
Variants (10/base): identity and lowercase, each unaffixed and
with the 4 token affixes. Readings that coincide with a 071 E1
string (identity whole grid, its lowercase, etc.) are dropped by
the exclusion set and counted, not checked; an affixed version of
such a reading is a new string and is checked, which is the point
of the runner-up.

### colour — colour-class streams as passphrases, bounded affixes

Colour is a pure function of the pair's letter (batch-01
agent-002, 525/525): M/G blue, N lavender, O grey, the other 22
letters default (white letter, pink digit). Batch-04 killed
colour *order* as a channel; this family instead uses the class
partition as an extraction filter, which no prior seat hashed.
The script asserts the census (default 445, blue 40, lavender 20,
grey 20 pairs) before generating, so a transcription slip aborts
instead of silently testing the wrong streams.

Bases (212): for each class subset — default, blue, lavender,
grey, all-special {blue, lavender, grey}, and the three
special-class pairs — and for each complement of blue / lavender /
grey (complement of special is just default, already a subset),
the letters, digits, pairs and swapped pairs of
the chosen pairs, in row-major, reversed, column-major and
reversed column-major order (8×4×4 + 3×4×4 = 176); class-label
code streams over all 525 pairs in three alphabets (pair class
D/B/L/G, letter colour W/B/L/G, digit colour P/B/L/G) and the
same restricted to special pairs (24); full colour-name streams
(525 names, letter colours and digit colours, separators
none/`-`/space, row-major and reversed — 12).

Variants (18/base): identity and lowercase, each unaffixed, with
the 4 token affixes, and with spaced `rainbow` / `Brian` prefix
and suffix — the two hint words batch-04/071 tie to the
brainwallet reading, bounded to this family as assigned. Reverse
orderings are bases already, so no mirror transform here.

## Checking and output discipline

- Grid guard as in 071: 21×50, letter/digit alternation, first row
  starts `T9`; abort messages name only the shape property.
- Generated total asserted = 15,656 ≤ cap 20,000 before checking;
  per-family counts asserted likewise. Unique checked will be
  lower after exclusion and dedupe; CI prints the exact split.
- Jacobian double-and-add with mixed addition of G (Z3 factor as
  fixed in seat 079), x-match first, parity confirmed through the
  `verify.py` oracle on an x-match only. Self-test runs before any
  candidate: full compressed pubkey vs oracle for fixed scalars,
  incremental addition vs double-and-add for 1..50, and one
  digest-derived scalar through the candidate SHA256→k path.
  Prints `self_test=ok` or aborts.
- Prints counts/hits only, per family and total: `generated`,
  `excluded_071`, `duplicates`, `unique`, `invalid` (scalar 0 or
  ≥ N), `hits`, plus the cap. Never a candidate, digest, scalar or
  ID, on any path. Always exits 0 on a completed check; a hit
  changes only the hits counts and identification is an owner-only
  follow-up outside CI logs, per programme law.

## Verification (this seat)

- **Not run.** No local execution, no byte-compile, no hashing of
  any candidate: CI-only law. The file was read back in full after
  writing; counts above are arithmetic from the enumeration
  (10×92×8, 10×49×8, 56×10, 212×18), and the script asserts them
  itself in CI before checking anything.
- Grep checks: no `pass=` or other `<python-keyword>=` argument
  (the historical SyntaxError class); every `print(` is a
  counts-only line; every abort message is a generic
  shape/count/census mismatch with no candidate material.
- Residual risk, stated plainly: the exclusion import couples this
  script to `check_071_brainwallet.build_groups()` — if that file
  is renamed or its generator changed, this seat aborts on the
  1,343-row guard rather than checking a wrong set, which is the
  safe failure. A dihedral reading mislabelled in a comment would
  not matter: all 8 readings are generated regardless of name, and
  dedupe/exclusion decide what is actually checked.

## Candidates checked

0. No candidate was hashed or checked in this seat. Candidates
checked will be the script's `unique` total (≤ 15,656) once the
coordinator wires and runs the workflow.

## Hits

0 known. Puzzle remains NOT SOLVED.

## Verdict

The runner-up hypothesis now has a bounded, CI-ready instrument:
15,656 generated grid-extraction passphrases — skip-cipher at the
four pre-registered N (both stride readings), mirror/dihedral and
snake readings, and colour-class streams with bounded affixes —
provably disjoint from seat 071's list, deduped, capped, and
counts-only in output. A negative CI result exhausts exactly this
enumeration and demotes "extracted passphrase → SHA256" to the
same standing as the pure text brainwallet; it says nothing about
grey-map selection/order (the lead line), other N, other KDFs, or
affixes beyond the stated bound. A positive result stops the
programme line immediately per law and goes to the owner privately.

## Next step

1. Coordinator: wire `tools/ci/check_093_gen2.py` into the workflow
   (plain `python3 tools/ci/check_093_gen2.py` from the repo root;
   stdlib only, no arguments) and report the CI verdict with the
   per-family and total counts.
2. If `hits > 0`: do not re-run with logging or print any
   candidate/ID in CI or chat; hand to the owner for the private
   identification step.
3. If negative: do not extend N, sources or affixes ad hoc. Any
   follow-up gets its own pre-registered seat; the grey-map line
   remains the lead.
