# Agent 226 — Word-level pool: grey digit indexes words/lines of the post

**Status: NOT SOLVED. Candidates checked: 0. Hits: 0.**
Script: `tools/ci/check_226_grey.py`, cap 20,000 oracle checks
(real + controls), counts only, not run locally — CI is the
judge, coordinator wires it. Context read: agent-195 §1A cell 6,
`HINTS.md`, `PUZZLE.md` (original post), `tools/ci/harness.py`,
and the post-pool definitions of seats 109/124, which this seat
reuses for its concatenation assertions.

Cell 6 (195): "Word-level pool: grey digit indexes words (or
lines/sentences) of the post text — take the d-th word, its
first letter, or the d-th character of successive words. The
post-text pool was only ever alnum-character granularity
(109/110/124)." This seat runs the words and lines forms.
Sentence units are not run; see Limits.

## Semantics, fixed before any run

**Units** (original post only). *Words*: the 56 whitespace
words of the post in order; the approx-symbol token and the
arrow on "Address" are dropped (neither is a word), apostrophes
ASCII as in seat 109. *Lines*: the 3 transcript lines
(paragraph / Address line / address line), alnum lengths
194/31/42. Both unit lists' alnum projections concatenate to
the 267-char post pool of seats 109/124 — asserted in CI, so a
transcription slip turns CI red instead of silently testing the
wrong text. Characters are always counted over a unit's alnum
projection; punctuation never occupies a position.

**Selection** of a unit by each digit `d` (20 source digits,
cycling; state continues across cycles, never resets):
`absolute_zero` unit `d`, `absolute_one` unit `d-1` (`d=0`
wraps to the last unit), `absolute_ten` unit `(d or 10)-1`
(0 read as the tenth), `cursor_zero`/`cursor_one` cursor
advances by `d`/`d+1` from unit 0 and takes that unit (all
indices modulo unit count), and `successive` step *i* takes
unit *i* — the digit then only picks the character.
Successive runs only with the d-th-character takes: successive
whole-unit and first-letter extracts are digit-independent,
identical for real and every control by construction, so they
are not a grey-map test and are excluded.

**Take** from the selected unit: `whole` alnum projection
concatenated; `first` first alphabetic character, with the
stated closure rule that a letterless unit (the two numeric
words) yields its first alnum character, so every step yields
one character; `dth_zero` character at index `d`, `dth_one`
at index `d-1`. Under absolute/cursor selection the d-th index
wraps modulo unit length (sole overflow rule there). Under
successive selection — the core "d-th character of successive
words" form, where short words make overflow unavoidable —
all three overflow rules run: wrap, clamp into range, and
skip (step yields nothing, scanning continues). A 5,000-step
guard asserts every extract reaches its length.

**Phrase form** (words only): the 20 units selected by one
pass of absolute/cursor selection, alnum projections joined
with single spaces — the passphrase reading of "take words".
Successive phrase is digit-independent and excluded.

**Lengths / shaping / lanes.** Stream extracts are built by
continuation to 20/36/52 chars, truncated at the length (whole
units may overshoot); phrase extracts are exactly 20 words.
Transforms T1 identity, T2 lowercase, T3 lowercase + `0->o`;
mirror M0/M1 reversed. T4 (swapcase + `O->0`) is a grid-extract
repair with no basis on already-mixed-case post text and is
not run. Per shaped extract, in order: literal-WIF lane when
the shaped length is 51/52 (gate failures counted and printed,
not oracle-checked), then E1 `sha256(extract)`, E2 `sha256` of
the mask frame (head-6 tiled + `9vw04` + 20 tiled/truncated +
`9vw04`), E3 `sha256(sha256(extract))`.

**Controls**, identical pipeline, reported separately:
`control_M`/`control_G`/`control_N` (that letter's pair
digits, reading order) and `control_shuffled`
(`random.Random(20261211)` shuffle of the grey digits, as in
seats 109/124).

## Counts

Per source: stream configs = 2 pools × 5 selections × 4 takes
(40) + successive 2 pools × 2 d-th bases × 3 overflow rules
(12) = 52, × 3 lengths = 156 extracts; phrase configs = 5;
base extracts 161. Shaped: 161 × 3 transforms × 2 mirrors =
966. Encoding offers: 966 × 3 = 2,898. Literal offers at most
the 312 shaped length-52 stream extracts plus 30 shaped phrase
extracts (if a phrase lands at 51/52 chars). Generated offers
≤ 3,240 per source, ≤ 16,200 across all 5 sources — under the
20,000 cap by construction, so `truncated` must print 0; a
nonzero truncated count is a script bug, not a result.
Duplicates are expected and deduped by the harness, not a
signal: line-pool indices collapse modulo 3, whole-line
extracts are mostly prefixes of the paragraph line, overflow
rules coincide on the long lines (every line is longer than
any digit), and T1/T2 coincide on already-lowercase extracts.

## Pre-registered reading

- A hit (or relation hit) in any family is decisive for that
  exact config; it is reproduced privately from the
  deterministic generation order stated in the script
  docstring, never from CI output. A control-family hit would
  mean the mechanism is real but the driver is not grey —
  equally decisive, differently attributed.
- A null closes exactly the enumerated cells above: these
  unit lists, selections, takes, overflow rules, lengths,
  transforms, mirrors and encodings, for grey and for each
  control driver. It says nothing about the residual forms in
  Limits.
- No real-vs-control separation claim may be drawn from the
  hash lanes: per agent-195 §2, a wrong-semantics grey map and
  a misdirecting grey sentence predict the identical all-zero
  outcome there. Controls here are attribution if a hit lands
  and a duplicate/gate-rate baseline, not a signal test. The
  only metric with a chance rate is the literal-WIF gate at
  length 52, and a gate pass alone is not evidence (checksum
  and oracle decide).

## Limits — residual word-level forms not run

- Sentence units (195's parenthetical): the transcript's
  sentence boundaries inside the paragraph, with the decimal
  points in the amounts as a stated ambiguity. Words and
  lines are run; sentences are a distinct sub-cell.
- Tokenisation variants: counting the approx symbol as a
  word, alnum-token words (splitting contractions and amounts,
  61 tokens), curly-apostrophe raw text, punctuation retained
  in whole/phrase takes, phrase joined from raw words.
- Strict first-letter with skip for letterless units (here:
  first-alnum closure), and clamp/skip overflow under
  absolute/cursor d-th takes (here: wrap only).
- Sorted/reversed digit order (195 cell 2, another seat),
  T4, separator forms beyond the one space-joined phrase,
  lengths other than 20/36/52, and encodings beyond
  E1/E2/E3/literal (KDF tail is dead per 182/184 and is not
  re-run on a new pool without a sourced parameter).

## Candidates / hits

Checked: 0 (not run locally; CI verdict pending coordinator
wiring). Hits: 0. Puzzle NOT SOLVED.

## Next

Coordinator: wire `check_226_grey.py` into the batch-23 CI
round and report the verdict with the per-family counts. If
null, cell 6's words/lines forms are closed as enumerated and
only the sentence sub-cell above remains of 195 cell 6.
