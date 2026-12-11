# Agent 018 — BINGO GIF frame analysis

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

Seat: inspect `assets/bingo.mp4` (author's 2026-11-27 reply, with no
other text, to "how does `9vw04` appear in the WIF when the grid has no
lowercase?") frame by frame; compare briefly with `assets/rainbow.mp4`;
decide between (a) "bingo = you got it / correct" confirming the
questioner's premise and (b) "bingo card = grid/numbers clue".

## Hypothesis

Primary: the GIF is a stock reaction GIF used conversationally —
"BINGO!" = *exactly, you've spotted it* — affirming that the
lowercase/Base58 contradiction is real and is itself the point
(consistent with 2026-11-21 "not taking things at face value" and
2025-01-13 "the spelling is incorrect on purpose"). It carries no
extractable numbers/text beyond the caption.

Alternative to test: the bingo card in shot is a deliberate
grid/numbers pointer (bingo = 5 letter-columns B-I-N-G-O over a number
grid; token is also 5 chars), in which case card numbers or markings
should be legible or a frame should stand out.

## Method

- `ffprobe` on both MP4s (streams, duration, fps, metadata tags).
- Extracted **all** frames with ffmpeg to `/tmp` (bingo 36/36,
  rainbow 60/60), built labelled contact sheets, read them visually;
  2–3x upscaled crops of bingo frames 1 (card close-up) and 13 (shout).
- Per-frame uniqueness (SHA-256 of decoded pixels) and consecutive-frame
  mean absolute difference, to detect any hidden/flash frame (which
  would show a diff spike in *and* back out).
- `strings` scan for embedded text/metadata. No builds, tests, or
  candidate grinding (per seat orders).

## Evidence

### bingo.mp4 — container

- 480x360 (4:3), H.264 Main, 15 fps, **36 frames, 2.39 s**, 72,377
  bytes, video only (no audio, no subtitle stream).
- Only metadata: `handler_name=Twitter-vork muxer`, x264 encoder
  string (crf 27) — i.e. X's re-encode of a GIF, same as rainbow.mp4.
  No title/comment/embedded text. SHA-256
  `389725f278c766b258f047e3ce32ce185b1ae2a5cdc3728963e4c4c08b3babca`.

### bingo.mp4 — frame-by-frame (all 36 frames inspected)

Caption **"BINGO"** in bold white capitals with black outline, lower
centre, present and static in **every** frame (0.00–2.33 s). It is the
only legible text in the clip. Scene: a bald man with glasses, black
jacket over grey shirt, at a red-tableclothed bingo table, green-capped
dauber in his right hand, beige curtains behind.

| Frames | Time | Content |
|---|---|---|
| 1–6 | 0.00–0.33 s | Close-up: torso, hands, dauber, bingo sheet on red table; face out of frame. Card largest here. |
| 7–12 | 0.40–0.73 s | Camera zooms/pulls back; face enters, looking down at card, then up; second player (glasses, light shirt) appears at right edge ~0.67 s. |
| 13–19 | 0.80–1.20 s | Mouth wide open, shouting "bingo", dauber raised toward camera. |
| 20–24 | 1.27–1.53 s | Mouth closes; looks around, expectant. |
| 25–28 | 1.60–1.80 s | Grimace / teeth-bared expression. |
| 29–36 | 1.87–2.33 s | Sustained round "O" mouth, head tilting back slightly; clip ends mid-expression. |

Colours: dominant red tablecloth, beige/tan curtains, black jacket,
grey shirt, skin tones, green dauber cap and green daub marks on the
card, white caption. No colour flashes or palette anomalies; quantized
top colours of frames 1/18/36 are all scene browns/reds/blacks.

### The bingo card — no readable numbers

Frame 1 crop at 3x: the sheet holds several small bingo grids
(apparently 2 columns of cards) heavily marked with green dauber
blotches; printed numbers are **illegible** at 480x360 (blurred,
partly daubed over), and the BINGO caption occludes the bottom-centre
of the sheet in every frame. The dauber's label is likewise illegible.
No digit, letter, or number on the card can be read reliably — any
"reading" would be invention. If the author had wanted card numbers
used, this asset cannot carry them.

### No hidden frames

All 36 frames are unique but form one continuous shot. Consecutive
mean-abs diffs: large during the zoom-out (frames 3–18, ~4–25),
small thereafter (frames 20–36, ~1–6), decaying smoothly — no
in-and-out spike pair, no inserted text frame, no single-frame
anomaly. Frame 2 is near-identical to frame 1 (diff 0.06, a held
first frame, normal for GIF conversion).

### rainbow.mp4 — comparison

480x480, H.264, 15 fps, **60 frames, 3.99 s**, video only, same
Twitter-vork/x264-cr27 re-encode, no metadata text. Content: a rainbow
arc over clouds with a pink/white starburst at left, slow zoom/pan;
**no text, numbers, or people in any frame**; diffs smooth
(0.35–2.79), no hidden frame. Difference in status: the rainbow GIF
was explicitly confirmed as a hint ("Yes", 2026-11-16) and repeats a
theme the author later named ("Rainbow table my friend"); the bingo
GIF was never confirmed as a hint object — it is a reply to a specific
question. Both are generic/stock-style GIFs used as semantic pointers,
not data carriers: neither contains extractable stego at this
resolution/encoding.

### Curiosities noted, not evidence

- "BINGO" is 5 letters; `9vw04` is 5 characters.
- B-I-N-**G**-**O** contains G, N, O — three of batch-01's special
  colour letters {G, M, N, O} (M absent) — and O vs the token's `0`
  echoes the grey-O-pairs / O-0 ambiguity. A stock bingo GIF
  necessarily contains these letters, so this is almost certainly
  coincidence; recorded only so it is not rediscovered as "new".

## Interpretation

Reading (a) — affirmation — fits all evidence: a man shouting BINGO
under a BINGO caption is the canonical "exactly right / you found it"
reaction GIF, posted with zero accompanying text in direct reply to
the lowercase question. What it confirms is the questioner's premise:
the grid really has no lowercase, so `9vw04` cannot be lifted
literally from the grid into a WIF — the contradiction is intended
("not taking things at face value"; spelling "incorrect on purpose").
It does **not** say how the token maps into the WIF (case transform,
mirror, skip cipher, rainbow-table lookup all remain open); it marks
the lowercase gap as a noticed, real feature rather than an author
error.

Reading (b) — card-as-grid clue — is unsupported by the asset: the
card is illegible, occluded by the caption, and present only as set
dressing in a stock clip; no numbers, markings pattern, or frame
anomaly can be extracted. The weaker semantic version ("bingo =
scanning a grid for matching numbers/letters, marking hits") cannot be
excluded, but it adds nothing testable beyond what the grid/skip-cipher
hints already say, and the author chose a shouting-man reaction GIF,
not a card close-up.

## Verdict

**Bingo = "you got it" affirmation of the lowercase contradiction;
dead as a data/numbers channel.** No hidden frames, text, or readable
card numbers in either GIF. Candidates 0, hits 0.

## Next

- Treat 2026-11-27 as author confirmation that the no-lowercase grid
  vs lowercase token gap is deliberate; token seats should model a
  case/mapping transform (or non-literal reading) rather than literal
  grid extraction of `9vw04`.
- Do not spend further effort on bingo/rainbow frame stego; if GIF
  provenance is ever needed, identifying the stock clip would only
  confirm (a).
- The {G,N,O}⊂BINGO overlap should only be revisited if an independent
  seat finds B/I or M behaving specially in the grid.
