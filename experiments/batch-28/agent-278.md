# Agent 278 — Musical/keyboard encodings (author-plausible?)

**Candidates checked by this seat: 0. Hits: 0. NOT SOLVED.**
Cumulative programme state at seat start: 270 seats, hits 0
(batch-21…27 READMEs). This seat writes only this file and
`tools/ci/check_278_enc.py`; the script is **not run locally**
(workspace law: CI is the judge), so every count below is a
pre-registered planned count, pending the coordinator's CI run.
No author contact. No shared-file edits, no commit by this seat.

## Hypothesis

A residual encoding layer the author could plausibly have used
without specialist tooling, in exactly three casual forms:

- **H1 (note+octave).** Grid pairs are musical notes: the letter is
  a note name, the digit its octave (`C4`, `A4` = 440 Hz). Either
  only the A–G pairs are the melody and the other 19 letters are
  filler, or every letter folds onto A–G (mod 7). The resulting
  note-name / MIDI-number / solfege / interval stream is hashed
  (brainwallet bridge, cf. "just your Brian") or read as bytes.
- **H2 (virtual piano).** The grid is typed on a computer-keyboard
  piano of the kind free websites offer: home-row chromatic
  (`A`=C4, `W`=C♯4, `S`=D4, … `K`=C5) or top-row white keys with
  digit black keys (`Q`=C4, `2`=C♯4, `W`=D4, … `P`=E5). The played
  note stream is hashed as in H1.
- **H3 (keyboard shift).** The visible text is offset-typed or
  typed on the wrong layout: every character replaced by a QWERTY
  neighbour (left/right/up/down), or the shift key toggled
  (digits→symbols, case flipped — token `9vw04` under shift is the
  shape seat 020 already noted). Applied to the grid, token, mask,
  rainbow phrase, and bio, then hashed; plus every 51/52-char
  window of the shifted grid and of the H1/H2 note-name streams
  offered as a literal WIF, in case the transform yields the WIF
  directly rather than a passphrase.

Explicitly out of scope (owned elsewhere, not duplicated):
keyboard *layout provenance* of the letter cycle (seat 239),
QWERTY properties of the coloured letters (seat 245), token
keyboard-shift as a substring filter (seat 020 C14), `(row,col)`
coordinate streams (seat 277), phonetic encodings (seat 276),
colour-as-data (seat 273). No tempo/rhythm, chord, frequency-in-Hz,
MIDI-file, or other-layout expansion: each added convention is a
free parameter no hint selects.

## Method

`tools/ci/check_278_enc.py`, deterministic order, harness
counts/hits only, EC cap 20,000, window-offer cap 60,000.

| Family | Construction | Planned offers |
|---|---|---|
| `musical_strings` | 4 streams (A–G subsequence, all-letter mod-7, each + note-rotated control) × 8 forms: note names concat/spaced, MIDI numbers spaced/concat, solfege+octave concat/spaced, interval-mod-12 concat/spaced; SHA256 lane | 32 strings |
| `musical_bytes` | SHA256 of the raw MIDI-number byte stream, same 4 streams | 4 scalars |
| `vpiano_strings` | 5 streams (home-row, top-row, each +1-semitone transpose control, top-row on shuffled-digit grid) × 3 forms: note names concat/spaced, MIDI spaced; SHA256 lane | 15 strings |
| `kb_qwerty_real` | QWERTY shift L/R/U/D (edge keys unchanged, case preserved) × 6 sources (grid flat, grid newline-joined, token, mask, rainbow phrase, bio) | 24 strings |
| `kb_layout_controls` | Same 24 under Colemak and under Dvorak | 48 strings |
| `kb_shuffled_control` | QWERTY shift of shuffled-digit grid (seed 20261211, programme precedent), flat + newline | 8 strings |
| `kb_shiftkey_real` / `_control` | Shift-key toggle of token/mask/grid; unshifted originals as control | 3 + 3 strings |
| `win_*` (6 families) | Every 51/52-char window of QWERTY-shifted grid (real), Colemak/Dvorak-shifted grid (control), H1 note-name streams (real/control), H2 note-name streams (real/control), offered through the harness literal-WIF lane (Base58 shape + checksum gate before any EC work) | keyboard part exactly 12 × 1,999 = 23,988 windows; total bound printed by the script, asserted ≤ 60,000 |

Non-window total: **133 strings + 4 scalars = 137 offers**, far
under cap; `truncated` must be 0 for the run to count as
exhausted. Controls are matched-count where the construction
allows (note rotation, semitone transpose, layout swap) and are
reported as separate families, never merged with real families.
Anchors asserted in-script before any candidate: grid shape
21×50, 525 pairs, letter cycle `TUVWYZROBMJKHLXQNPACDEFGIS`,
MIDI C4=60/A4=69, QWERTY left-shift of the token reproducing
seat 020's `8cq93`. A hit or relation hit in *any* family,
control included, is a solve: the harness prints only the bare
token and returns 2; the candidate is reproduced privately from
generation order + counters and reported to the owner only —
never printed or committed (programme law 4).

## Evidence

Author-plausibility, weighed before spending the cap:

- **No hint selects this family.** Across all 26 author posts
  (`HINTS.md`) there is no music, piano, song, typing, keyboard,
  or layout reference. The repeated, load-bearing hints are
  rainbow table, Shanks/BSGS, mirror, skip cipher, spelling,
  BINGO, and (2026-12-11) the grey-numbers map. A musical or
  keyboard layer would be a wholly unhinted second mechanism
  stacked on those.
- **The one glyph that could be musical is not.** The `#` on the
  rainbow-table plate is a hash/number sign with horizontal
  crossbars, not a sharp sign ♯ (seat 036, image-measured).
- **H1 fights the grid's own structure.** Letters are a fixed
  26-cycle scaffold (seat 003): an A–G "melody" would sit at
  positions predetermined by the cycle, and 19 of 26 letters are
  not note names at all. Digits run 0–9, but a piano spans
  A0–C8, so octave-9 notes (and most octave-0/8 notes) are
  unplayable; the digit layer shows no sign of being
  range-restricted to playable octaves. The mod-7 fold that
  rescues all letters is an invented convention no casual author
  or tool applies.
- **H2 has no canonical mapping.** Virtual-piano key maps differ
  by site (starting octave, which row, black-key assignment);
  the two tested are the most common shapes, but the author
  would have had to expect solvers to guess the site. Nothing in
  the post (no instrument, no audio, no note names) points there.
- **H3 is the only generic mechanism, and the author's errors
  are not keyboard errors.** The deliberate misspellings are
  semantic puns — "Brian" for brain (a transposition of distant
  keys), "hit" for hint, "imagine" for image (seat 015) — not
  neighbour-key typos or wrong-layout output. The letter cycle
  is not a keyboard-layout traversal (seat 239, batch-24 CI
  green; two-block alphabetical+scrambled shape), and the
  coloured letters {G,M,N,O} share no QWERTY row/column/hand
  property (seat 245). Seat 020 already priced the token shift:
  "no keyboard hint anywhere."
- **Programme context lowers the prior further.** Batches 21–27
  (270 seats, hits 0) leave the grey-map/fragment/MITM lane as
  the only live operational lead, with generator and
  construction-direction weights favouring the null
  (batch-25/26) and the public surface null (batch-27). This
  seat is a completeness sweep of the encoding zoo, not a lead:
  judgement prior for any musical/keyboard layer ≲1–2%, ordered
  H3 > H2 > H1 within it.

That prior is exactly why the test is small, fully
pre-registered, and control-matched: 137 hash offers and a
checksum-gated window sweep close the casual forms at negligible
cap cost, and a null must not be inflated into "no encoding
exists" beyond the listed transforms.

## Candidates

Planned, pending CI (nothing checked locally):

- Hash-lane strings: 133 (32 musical + 15 virtual-piano + 80
  keyboard-shift incl. controls + 6 shift-key incl. controls).
- Byte-hash scalars: 4.
- Literal-WIF windows offered: 23,988 from shifted grids plus
  the note-name-stream windows; exact total bound printed by the
  script and asserted ≤ 60,000. Only windows passing Base58
  shape and WIF checksum consume EC checks (expected ≈0); the
  harness counters, not the window count, are the candidate
  count of record.
- EC cap 20,000; expected checked ≈137 + (valid WIF windows),
  `truncated` = 0 required.

## Hits

**Hits: 0. Relation hits: 0. Candidates checked by this seat: 0**
(script written, not run locally; CI verdict pending coordinator
run). NOT SOLVED. No candidate material is printed in this file
or by the script.

## Verdict

Pre-registered decision rules for the coordinator:

- **Any HIT / RELATION_HIT** (real or control family): stop,
  reproduce privately from counters, report to the owner in chat
  only, never commit the key. A control-family hit would still
  be the solve, and would additionally mean the "control"
  transform was the author's.
- **Null with `truncated=0`**: closes exactly the listed forms —
  note+octave (subsequence and mod-7, 8 text forms + byte hash),
  the two virtual-piano maps, QWERTY neighbour shift in 4
  directions over the 6 sources, shift-key toggle, and literal
  WIF windows of those streams. It does not close unlisted
  layouts, other piano maps/octaves, rhythm/chord encodings, or
  musical encodings of streams other than the grid; those stay
  formally open but demoted below every hinted lane, and this
  seat recommends **no expansion** without a new author hint
  that actually mentions music or keyboards.
- **Red CI / assertion failure**: no verdict; fix is a script
  bug, not evidence about the puzzle. Quote counts only from a
  green run.

Standing verdict on plausibility, independent of the CI null:
musical/keyboard encoding is **author-implausible** — unhinted,
structurally strained (H1), non-canonical (H2), and unsupported
by the author's error pattern (H3). It should rank at or near
the bottom of seat 279's encoding-likelihood table.

## Next

1. Coordinator: add `check_278_enc.py` to the batch-28 CI run;
   record generated/checked/truncated/hits per family from the
   green run; remove the step after green per programme habit.
2. Seat 279 (encoding ranking): place musical/keyboard last or
   near-last on the evidence above; a CI null here is a
   completeness closure, not a surprise to re-weight around.
3. Seat 280 (batch-28 synthesis): fold this null in as
   "casual musical/keyboard forms closed as listed"; do not
   carry a musical/keyboard follow-up into Round 4 unless a new
   public author post introduces music/typing vocabulary
   (public-record check only; no author contact).
