# Agent 071 — CI implementation: brainwallet lists v1 + v2

Status: NOT SOLVED. Candidates checked: 0 (locally; CI run pending
coordinator wiring). Hits: 0 known.

This seat implements, and does not run, the check pre-registered by
agent 032 (v1, `experiments/batch-04/agent-032.md`) and agent 049
(v2, `experiments/batch-05/agent-049.md`). Deliverable:
`tools/ci/check_071_brainwallet.py`. Nothing was hashed or checked
locally (CI-only law); the script was verified by careful reading
plus grep only (see Verification). No workflow was edited and
nothing was committed — the coordinator wires the workflow.

## Hypothesis (inherited, unchanged)

Pure text/grid-input brainwallet: `k = SHA256(UTF-8 bytes of a
candidate passphrase)`, scalar read big-endian, hit iff
`pubkey_compressed(k)` from `tools/verify.py` equals the published
target pubkey. This seat adds no candidates and no construction
variants; it is the falsification instrument for exactly the
frozen v1+v2 list (1343 generated rows), no more and no less.
Expected outcome, per agents 025/032/049, is negative.

## Implementation spec

### Generator (exactly as pre-registered)

- **v1 (agent 032), 592 generated rows**, groups in order:
  G1 atoms 19 bases × U = 95; G2 post phrases + bio 21 × T = 189;
  G3 full-post templates 8 (paragraph joins LF/LF, LF, space;
  straight-apostrophe and trailing-LF variants as specified);
  G4 hint phrases 24 × T = 216; G5 token concatenations
  4 placements × 21 G2 bases = 84.
- **v2 (agent 049), 751 generated rows**, groups in order:
  E1 grid-derived 230 (17 whole-grid templates W01–W17, then
  21 rows × {identity, lowercase, mirror}, then 50 columns ×
  {identity, lowercase, mirror}); E2 hint-era phrases 28 × T = 252;
  E3 misspelling swaps 20 × T = 180; E4 atoms 5 × U = 25 plus
  token combinations 16 partners × 4 placements = 64, total 89.
- **Combined: 592 + 751 = 1343 generated rows.** The script
  asserts each group's generated count and the 1343 total before
  checking, and aborts with a generic count-mismatch message
  (no candidate material) if any differs.
- **Transform T** (9 rows/base, in order): identity; strip one
  terminal `.`; `str.lower`; `str.upper`; apostrophe swap
  U+2019 ↔ U+0027 (simultaneous, one `str.translate` pass);
  delete both apostrophe forms; mirror (code-point reversal);
  strip-period then lowercase; apostrophe-swap then strip-period.
- **Transform U** (5 rows/base, in order): identity; lowercase;
  uppercase; mirror; identity + LF.
- **Canonicalisation** (032 rules 1–3, inherited by 049): UTF-8,
  no BOM, no trimming, no whitespace collapsing, no Unicode
  normalisation, no trailing newline except where a transform or
  template explicitly adds LF. Non-ASCII characters are written
  in the source as explicit escapes so no retyped glyph can
  differ: U+2019, U+2248, U+2B07+U+FE0F, U+1F60A (v1) and
  U+1F308, U+2026 (v2 additions). Bases are otherwise verbatim,
  including deliberate misspellings and spacing.
- **E1 grid guard** (049 requirement): the script reads
  `data/grid.txt` (path resolved from the script location, so the
  CI working directory does not matter) and aborts before
  generating if the grid is not 21 rows × 50 chars, if any row
  breaks letter/digit alternation, or if the first row does not
  start with `T9`. Abort messages name only the shape property,
  never grid content.

### Checking

- Generation order is dedup priority order: v1 groups first, then
  v2 groups, each in pre-registered order, so v1 keeps priority
  on duplicates against v2 (049 addition 1) and the first
  occurrence of any exact UTF-8 byte string is the one checked
  and the group its unique/hit counts are attributed to.
- Per unique candidate, in-process only: single SHA256 of the
  UTF-8 bytes, `k = int.from_bytes(digest, "big")`; `k == 0` or
  `k >= n` (secp256k1 order, imported from `tools/verify.py`) is
  rejected, never wrapped — such a candidate counts as unique
  and cannot count as a hit. Otherwise a hit is
  `pubkey_compressed(k) == TARGET_PUB`, both imported from
  `tools/verify.py` (located via the script's own path:
  `tools/ci/` → `tools/`). No WIF is ever constructed.

### Output discipline (seat 071 order — stricter than 032/049)

Agents 032/049 specified "a hit prints only its candidate ID".
This seat's order supersedes that: the script prints **only
generated / unique / hits counts** — never a candidate string, a
digest, a scalar, or a candidate ID, on any path, hit or not.
Concretely it prints, in order: `generated_total`,
`unique_total`, `hits_total`; the same three for `v1` and for
`v2`; then the same three per group (`v1_g1` … `v1_g5`,
`v2_e1` … `v2_e4`). That split preserves 032's requirement to
distinguish G4 and 049's to split E1–E4 and state combined
unique, using counts only. The script always exits 0 on a
completed check (a hit changes only the hits counts; it does not
stop early, print an ID, or fail the job). Deliberate
consequence: if CI reports `hits_total > 0`, the log alone
cannot identify the hitting candidate — identification is then
an owner-only follow-up outside CI logs, per README law 4, not
something this script may reveal.

## Verification (this seat)

- **Not run.** No local execution, no byte-compile: CI-only law,
  per assignment. Syntax was checked by reading the full file
  back after writing.
- Grep checks performed: no `pass=` anywhere; no keyword-named
  argument of the form `<python-keyword>=` anywhere (the
  historical `pass=` SyntaxError class); every `print(` call in
  the file is one of the counts-only lines listed above; every
  `raise SystemExit(` message is a generic shape/count mismatch
  with no candidate material.
- Transcription spot-checks by reading against 032/049: base
  lists in order and count per group (19/21/24, 28/20, 5 atoms +
  16 partners), transform order T0–T8 and U, G3 template joins,
  E1 W01–W17 definitions, concatenation spacing at every
  split-string join, and the 36-char mask atom's length.
- Residual risk, stated plainly: a transcription slip in a base
  string that preserves group counts would not be caught by the
  count guards and would silently test a near-miss string
  instead of the pre-registered one. The reading pass is the
  only defence this seat was permitted; the CI counts will at
  least confirm the generator's shape (1343 generated, unique
  ≤ 1343).

## Candidates checked

0. No candidate was hashed or checked in this seat, per
assignment and the CI-only law. Candidates checked will be the
script's `unique_total` (≤ 1343) once the coordinator wires and
runs the workflow.

## Hits

0 known. Puzzle remains NOT SOLVED.

## Verdict

The frozen brainwallet v1+v2 list (1343 generated rows) now has
a CI-ready, counts-only checker implementing the pre-registered
generator exactly: same bases, transforms, canonicalisation,
code points, grid guard, dedup priority, and pubkey oracle, with
output tightened beyond the original spec so that no candidate,
digest, scalar, or ID can reach a CI log even on a hit. A
negative CI result kills exactly this list and demotes the pure
brainwallet reading as agents 032/049 framed it; it says nothing
about skip-extracted passphrases, alternative KDFs, or the
grid-construction/BSGS hybrids.

## Next step

1. Coordinator: wire `tools/ci/check_071_brainwallet.py` into the
   workflow (plain `python3 tools/ci/check_071_brainwallet.py`
   from the repo root; stdlib only, no arguments) and report the
   CI verdict with the generated/unique/hits counts, total, per
   version, and per group.
2. If `hits_total > 0`: do not re-run with logging or print any
   candidate/ID in CI or chat logs; hand to the owner for the
   private identification step.
3. If negative: do not extend the list ad hoc. Any follow-up
   (skip-extracted readable passphrase, one alternative KDF)
   gets its own pre-registered seat file, per 032/049.
