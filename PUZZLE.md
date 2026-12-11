# PUZZLE.md — every known fact

Collected 2026-12-11 from the original X post (read live), the
agntn/puzzles research record, and privatekeys.pw (author-endorsed).

## The original post (2024-12-21 04:05 UTC, @GemfinderOfX)

> Today I wanted to do something special. I've been in Bitcoin for many
> years now. And I've loved it. I want to have you all the chance to win
> 0.02 bitcoin ≈ $2,000.00 best of luck to you all. Everything for the
> private key can be found within this message.
>
> Address⬇️ showing proof of funds. 9vw04
>
> bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v

Attached: one image (`assets/puzzle.jpg`), a coloured character grid.
Bio: "I love Bitcoin. I hope you enjoy my puzzle :)"

## The grid image

- 21 visible rows x 50 characters = 1,050 characters on black.
- Alternating letter, digit, letter, digit...
- Letters run through all 26 in one fixed order starting with `T`.
- Colour is by pair, not per character. Five colours: most pairs are a
  white letter + pink digit; `M` and `G` pairs blue, `N` pairs lavender,
  `O` pairs grey.
- Bottom row sits on a thin line at the image edge, no margin below;
  first row has margin above. The grid may continue past the picture
  (cropped longer sequence).
- No lowercase letters in the grid.

## The token `9vw04`

- Sits right after "showing proof of funds" in the post.
- 2025-01-02 author example: `******9vw04********************9vw04`
  (36 chars) — "All 5 of these numbers and letters appear 2 times in the
  private key example."
- A real WIF is 51/52 chars and Base58 has no `0`, so `9vw04` cannot
  appear literally in a WIF. Author (2026-11-16): "Yes it is a 0 (zero)
  not a 'o' and yes it appears as is in the WIF", then agreed with the
  Base58 objection: "The main idea of this is not taking things at face
  value." Also: "the spelling is incorrect on purpose" (2025-01-13).
- 2026-11-27: asked how `9vw04` fits a WIF when the grid has no
  lowercase, author replied only with a BINGO GIF (`assets/bingo.mp4`).

## On-chain

- Address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (P2WPKH).
- Not fresh: funded 2021-01-05 (0.02547616 BTC); spends 2021-10-20 and
  2024-11-28 (23 days before the post) exposed the public key.
- Balance 0.0202076 BTC = 1,928,356 + 92,404 sats, unmoved since
  2024-11-28 (verified 2026-12-10 by agntn record).
- Compressed pubkey:
  `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
  — exact offline oracle for any candidate.
- No reduced key range has been published.

## Hint themes (see HINTS.md for all 26 posts)

- **Rainbows / rainbow table**: "I don't really like rainbows"
  (2024-12-22, repeated); rainbow GIF confirmed as hint (2026-11-16);
  rainbow gradient table + plate marked `#` (2026-11-24,
  `assets/table.jpg`); "the main thing is utility of the repeated hints
  🌈"; "Rainbow table my friend 😊" (2026-12-08); textbook rainbow-table
  chain diagram H/R1-R3 (`assets/chains.jpg`). What the table should
  look up was never said.
- **Daniel Shanks / baby-step giant-step**: Shanks meme
  (`assets/shanks.jpg`, 2025-01-06) "THE FACE YOU MAKE WHEN PPL OVERLOOK
  THE OBVIOUS"; 2025-01-13 BSGS "very important here". But also
  2025-01-09: no software needed, "just your Brian and everything in
  the post" [sic].
- **Mirror**: "Every word is a clue sometimes you just need to look in
  the mirror" (2025-01-04).
- **Skip cipher**: "Every Nth character has something to say there could
  be a fixed interval skip cipher hidden in the sequence"
  (2026-03-01). N and sequence unspecified.
- **Overlooked small thing**: "the small thing everybody has overlooked
  so far" (2025-01-05); "you just aren't looking hard enough"
  (2025-01-01); "All the clues are in the post".
- **Close calls**: "1 person was really close" (2026-11-21); "a few
  people are so so close" (2026-12-09); "He's close ngl 😂" about a
  Portuguese YouTube overview (2025-01-13).
- **Math**: "a little bit of understanding with math would be helpful
  (ai can do it if you couldn't)" (2026-11-24).
- Author-endorsed starting place (2026-12-09):
  https://privatekeys.pw/puzzles/9vw04

## Contradictions to resolve, not paper over

1. `9vw04` "appears as is in the WIF" vs Base58 excluding `0`.
2. 36-char mask vs 51/52-char WIF.
3. "No software, just your Brian" vs BSGS + rainbow table + "Grind".
4. Grid has no lowercase vs token `9vw04` having lowercase `v`,`w`.
