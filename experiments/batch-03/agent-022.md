# Agent 022 — Mirror text: reversed post readings

Status: NOT SOLVED. Candidates checked: 0. Hits: 0.

## Hypothesis

The 2025-01-04 hint — "Remember everything and I mean everything.
Every word is a clue sometimes you just need to look in the mirror"
(HINTS.md) — might be literal about the post text: reading the
original post backwards (whole, per line, per word, or as mirrored
glyphs) reveals readable words, a hidden string, or a transformed
token/address that repairs the `9vw04`-in-a-WIF impossibility.

## Method

Desk text transforms only; no builds, tests, grinding, keys, or
candidate construction. Read README.md, PUZZLE.md, HINTS.md,
`sources/gemfinderofx-2024-12-21.md`, and the batch-01/02 READMEs.
Source text = the 3 transcript blocks (338 chars incl. 2 newlines;
curly `’` normalised to `'`, `⬇️` kept as-is):

```text
Today I wanted to do something special. I've been in Bitcoin for many years now. And I've loved it. I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all. Everything for the private key can be found within this message.
Address⬇️ showing proof of funds. 9vw04
bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
```

Applied: (1) whole-post character reversal, (2) each line reversed,
(3) line order reversed, (4) word order reversed per line, (5) each
word reversed in place, (6) true mirror reading = reverse order +
vertically-mirrored glyphs, (7) reversed token/address/numbers,
(8) reversed initial/final-letter strings, (9) keyword search of the
reversed text. Nothing was fed to the oracle.

## Evidence

### 1. Whole post reversed (character level)

```text
v2yyecl38wq7kvxcmzd4xne9pqudmns6pssm5rq1cb
40wv9 .sdnuf fo foorp gniwohs ️⬇sserddA
.egassem siht nihtiw dnuof eb nac yek etavirp eht rof gnihtyrevE .lla uoy ot kcul fo tseb 00.000,2$ ≈ nioctib 20.0 niw ot ecnahc eht lla uoy evah ot tnaw I .ti devol ev'I dnA .won sraey ynam rof nioctiB ni neeb ev'I .laiceps gnihtemos od ot detnaw I yadoT
```

No readable words beyond chance fragments (below). Note the amounts
reverse to `20.0` and `00.000,2$` — no hidden figure.

### 2. Each line reversed (line order kept)

```text
.egassem siht nihtiw dnuof eb nac yek etavirp eht rof gnihtyrevE .lla uoy ot kcul fo tseb 00.000,2$ ≈ nioctib 20.0 niw ot ecnahc eht lla uoy evah ot tnaw I .ti devol ev'I dnA .won sraey ynam rof nioctiB ni neeb ev'I .laiceps gnihtemos od ot detnaw I yadoT
40wv9 .sdnuf fo foorp gniwohs ️⬇sserddA
v2yyecl38wq7kvxcmzd4xne9pqudmns6pssm5rq1cb
```

Same gibberish; the `⬇️` sequence reverses into a leading variation
selector + `⬇`, i.e. no glyph trick there.

### 3. Word order reversed (words intact, per line)

```text
message. this within found be can key private the for Everything all. you to luck of best $2,000.00 ≈ bitcoin 0.02 win to chance the all you have to want I it. loved I've And now. years many for Bitcoin in been I've special. something do to wanted I Today
9vw04 funds. of proof showing Address⬇️
bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
```

Readable only because the words are the originals; no new string,
instruction, or reordered acrostic emerges. Line-order reversal
alone likewise just puts address / token line / paragraph in that
order.

### 4. Each word reversed in place

```text
yadoT I detnaw ot od gnihtemos .laiceps ev'I neeb ni nioctiB rof ynam sraey .won dnA ev'I devol .ti I tnaw ot evah uoy lla eht ecnahc ot niw 20.0 nioctib ≈ 00.000,2$ tseb fo kcul ot uoy .lla gnihtyrevE rof eht etavirp yek nac eb dnuof nihtiw siht .egassem
️⬇sserddA gniwohs foorp fo .sdnuf 40wv9
v2yyecl38wq7kvxcmzd4xne9pqudmns6pssm5rq1cb
```

Of the 52 prose words, exactly one reverses to an English word of
length ≥ 3: **`now` → `won`** (in "many years now."). `I` is a
trivial palindrome; the 2-letter reversals (`od`, `ti`, `ni`, `fo`,
`eb`) are archaic/abbreviation noise. One common 3-letter reversal
pair in 52 words is chance-level, and it sits in the plainest
sentence of the post, not next to the token — a curiosity given the
win/luck theme, not evidence of a planted reading. Keyword search
of the fully reversed text: `won` occurs once (that instance);
`key`, `wif`, `bitcoin`, `private`, `mirror`, `rainbow`, `shanks`,
`win`, `luck`, `seed`, `brain`, `grid`, `nine`, `zero` all absent.

### 5. Mirror-glyph reading (reverse order + mirrored glyphs)

Strict Latin-to-Latin vertical mirror (typical sans): symmetric
glyphs `AHIMOTUVWXY ilovwx 0 8` map to themselves, `b↔d`, `p↔q`;
every other glyph mirrors to a non-Latin shape, shown as `□`
(font-dependent lookalikes would not change readability):

```text
.□□□□□□□ □i□□ □i□□iw b□□o□ □d □□□ □□□ □□□vi□q □□□ □o□ □□i□□□□□v□ .ll□ □o□ o□ □□□l □o □□□d 00.000,□$ ≈ □io□□id □0.0 □iw o□ □□□□□□ □□□ ll□ □o□ □v□□ o□ □□□w I .□i b□vol □v'I b□A .wo□ □□□□□ □□□□ □o□ □io□□i□ □i □□□d □v'I .l□i□□q□ □□i□□□□o□ ob o□ b□□□□w I □□boT
□0wv□ .□b□□□ □o □oo□q □□iwo□□ □□□□□□bbA
v□□□□□l□8wp□□vx□□□b□x□□□qp□b□□□□q□□□□□p□□d
```

No readable word survives mirroring; most glyphs have no Latin
mirror at all. The post was not written to be mirror-read.

### 6. Reversed token and address

- Token: `9vw04` → `40wv9`; mirror-glyph: `□0wv□` (`9` and `4`
  mirror to non-Latin shapes; the core `0wv` is mirror-symmetric).
  Still contains `0`, so still Base58-invalid — reversal does not
  repair the WIF impossibility (consistent with batch-02).
- Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` →
  `v2yyecl38wq7kvxcmzd4xne9pqudmns6pssm5rq1cb` (ends in `1cb`, the
  reversed `bc1` HRP). Same character multiset, so bech32-charset
  valid, but no HRP/checksum meaning; mirror-glyph form above is
  mostly `□`. No readable substring.
- Initial letters reversed:
  `vlqdesmqbvfopsAmtwfbckptfEaytlobbwtctayhtwIilIAnymfBibIssdtwIT`;
  final letters reversed:
  `vywkxpprcwsffgsesndenyeergluokftnnoeelueotItdedwsyrnnnelgoodIy`
  (address chunks included). Both gibberish — no mirrored acrostic.

## Verdict

Dead as a literal text reading. No reversal of the post — whole,
line, word-order, per-word, or mirror-glyph — yields a readable
hidden message or string; the sole English hit is `now`→`won`,
chance-level and contextually inert. Reversed/mirrored `9vw04`
(`40wv9`, `□0wv□`) keeps the impossible `0`. If "look in the
mirror" is operative, it must apply to a *sequence* rather than to
prose: grid reading direction, the digit stream, or the mask layout
(batch-02's unique mirror-pair layout `11+5+20+5+11` in 52 chars
remains the only mirror structure found anywhere so far).

Candidates checked: 0. Hits: 0. NOT SOLVED.

## Next

- Mirror seats on the grid itself: read rows/columns right-to-left
  and bottom-to-top, and test the reversed digit stream against the
  skip-cipher and rainbow/BSGS constructions.
- Keep `40wv9` / `□0wv□` on the token-transform list only as
  negative results; do not spend candidate budget on reversed prose.
