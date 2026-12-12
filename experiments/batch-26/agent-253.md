# Agent 253 — Brainwallet-native transcription formats (Batch 26, seat 253)

Status: **NOT SOLVED. Candidates checked by this seat locally: 0.
Hits: 0.** Script `tools/ci/check_253_puz.py` written and
syntax-checked only, **not run locally** (CI-only law); oracle via
`tools/ci/harness.py`, counts/hits only, offers ≤ 328 ≤ 20,000 cap,
no commit by this seat. Sources: `PUZZLE.md`, `HINTS.md`,
agent-249 (batch 25), plus the prior brainwallet seats' scripts
(071/093/182/184) for disjointness.

**Verdict up front: phrase-first brainwallet is dead; the only live
brainwallet-native slice is format-preserving transcription, and it
is small enough to close exactly. This seat pre-registers that
closure (82 strings × 4 tool lanes, controls identical). A hit is a
solve and flips everything (agent-249 §5); a null closes only this
subfamily and, per 249's pre-cap, moves the weights by at most the
capped null update. Prior for a hit: low — this is a completeness
seat, not a promising lane.**

## 1. Author-workflow simulation

Brainwallet-native means: author types/pastes a passphrase into a
common tool (bitaddress-style Brain Wallet: `k = SHA256(passphrase)`,
BE), imports the resulting WIF, funds it. Timeline constraint from
PUZZLE.md: the address was funded 2021-01-05 and spent from in 2021
and 2024, so under this model the passphrase was fixed by 2021 and
retained ~3 years before the 2024 grid/post encoded it. Three
submodels, by where the passphrase came from:

| Submodel | Author steps | Solver reconstruction | Status |
|---|---|---|---|
| A phrase-first | Pick memorable phrase → hash → fund (2021) → later hint the phrase ("Brian", misspelling-on-purpose, rainbows, mirror) | Guess the exact phrase from visible text | **Dead**: seat 071 ran 1,343 visible-phrase/atom rows (post sentences, bio, handle, transforms incl. mirror/case/apostrophe) under SHA256, hits 0; seat 182 ran KDF/import lanes (WarpWallet-style, Electrum stretch, BIP39/BIP32, PBKDF2, scrypt) over 10 author phrases, hits 0 |
| B grid-first | Generate the pair grid → take a readable chunk/format of it as the passphrase → hash → fund → publish grid 2024 | Re-transcribe the grid exactly as typed | **Partly dead**: concat/newline whole-grid (184), skip/mirror/colour streams (093), grey extracts + encoding tail (184). **Unspent: separator/unit/row-join transcription formats and UTF-16 paste encodings** — no prior check script contains a UTF-16 or spaced-pair lane (grep over `tools/ci/*.py`, this seat) |
| C frame-first | Invent 36-char frame with token twice → hash → fund | Recover head-6 + middle-20 | Dead/demoted: batch-14 frames, 182 frame lanes; 249 prices puzzle-first P ≈ 6.5% overall |

Simulation of B, the live slice: author generates pairs in a script
or spreadsheet (batch-24: two-stage programmatic generation), copies
a rendering of it — pairs separated by spaces/commas/tabs as a
spreadsheet or terminal would show, rows newline- or space-joined,
or only the coloured-letter stream — pastes it into the brainwallet
box, hashes, funds. The solver's only unknown is then the
transcription format, which is a small enumerable set, *provided*
the format is one a human/tool would produce. That proviso is the
pre-registration discipline: formats are enumerated from tool
behaviour (spreadsheet TSV, CSV, spaced pairs, char-spaced), not
from search convenience. Whitespace variants of visible post/bio
text (trailing/leading space, CRLF, widened gap) cover the
paste-accident version of A that 071's transforms (+LF, case,
mirror, apostrophes) did not. UTF-16LE/BE lanes cover the
Windows-era editor/tool encoding accident; SHA256d covers the
double-hash tool variant. Each lane is named-tool or named-accident;
no lane is "hash it another way because we can".

Honest strains on B: (i) a 525-pair passphrase is not memorable —
author must keep the grid file 2021→2024, which is plausible for a
file but then "just your Brian" is false; (ii) colour streams as
passphrase require the colour scheme to predate funding, while
colour = f(letter class) exactly (batch-19) looks like a rendering
choice; (iii) 249's weights (K ≈ 10%, P ≈ 6.5%, N ≈ 83%) already
price brainwallet-origin inside P, so even a clean null here barely
moves anything. The seat is justified only because the family is
tiny, exact, and closes a named gap — not because it is likely.

## 2. Pre-registered family (exact, before any run)

Strings (82), deterministic order, families reported separately:

| Family | n | Construction |
|---|---:|---|
| real_grid | 12 | Whole grid: sep {space, comma, tab} × unit {pair, char} × row-join {newline, space} |
| real_streams | 12 | Letter sets O, {M,G}, {M,G,N,O} × {pairs spaced, pairs comma, digits spaced, letters spaced}, grid order |
| real_post | 24 | 6 visible bases (bio, first post sentence, "Everything for the private key…", rainbow line, "just your Brian", token) × {trailing space, leading space, CRLF suffix, widened first gap} |
| real_token | 4 | Token spaced, token twice space-joined, token twice newline-joined, mask with space-grouped token/middle |
| control_shuffled_grid | 12 | Digit stream shuffled (seed 20261211, as 182/184), letters unchanged, same 12 formats |
| control_streams | 12 | Letter sets M, G, N × same 4 forms |
| control_post | 6 | Word-reversed visible bases, identity form |

Lanes per string (4 offers, BE scalar): SHA256(UTF-8),
SHA256(SHA256(UTF-8)), SHA256(UTF-16LE), SHA256(UTF-16BE).
Offers ≤ 82 × 4 = **328** (duplicates, e.g. widened-gap on the
token base, deduped and counted by the harness); cap 20,000;
truncated must be 0 or the run is invalid, not a null.

Controls' role, stated plainly: in a hash lane there is no
near-signal (249 §5), so controls cannot give a separation
statistic. They guard pipeline/format bugs (control counts must
mirror real counts family-by-family) and specificity of any hit
claim. A control hit would be reported identically (bare HIT,
exit 2) and reproduced privately from generation order; it would
mean the pipeline, not the puzzle, needs investigation first.

Disjointness: concat/newline grid forms excluded (184), phrase
identity/case/mirror/apostrophe/+LF excluded (071), KDF lanes
excluded (182/184), skip/colour-stream unspaced forms excluded
(093). What remains is exactly separator/whitespace/encoding
format — the gap named in §1.

## 3. Reading the CI result (pre-committed)

- **Hit (real family):** solve. Weights collapse; coordinator
  reproduces privately from family + counters; key never printed.
- **Hit (control only):** pipeline alarm, not a solve claim;
  investigate before any interpretation.
- **Null, truncated = 0, control counts mirror real:** submodel B's
  format-preserving slice and the paste-accident slice of A are
  closed. Brainwallet-native then survives only as an unguessable
  passphrase (unfalsifiable, no lane) or inside 249's P mass via
  constructions already dead. Apply at most 249's capped null
  update; do not re-open with more separators/encodings — the
  format space beyond tool behaviour is unbounded and unpriced.
- **Red CI / truncated > 0 / count mismatch:** no verdict; fix and
  re-run, do not interpret partial counts.

## Candidates / hits

- Checked by this seat locally: **0**. Hits: **0**.
- Script offers (CI): ≤ 328, cap 20,000, counts/hits only.

## Verdict

Brainwallet-native is mostly a closed book: phrase-first dead at
071/182, frame-first dead/demoted, grid extracts dead at 093/184.
The one exact, tool-motivated remainder — transcription format
(separators, spaced streams, whitespace, UTF-16) — is pre-registered
here at 328 offers with mirrored controls. Expected outcome is a
null that closes the subfamily; that closure, not a discovery, is
the deliverable. Nothing here raises brainwallet above 249's
P ≈ 6.5% pricing.

## Next step

Coordinator: wire `tools/ci/check_253_puz.py` into the Batch-26 CI
share, read counts through §3 (truncated must be 0; control counts
mirror real). No follow-on format variants regardless of outcome.
