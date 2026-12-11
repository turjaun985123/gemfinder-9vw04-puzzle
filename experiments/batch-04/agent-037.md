# Agent 037 — Rainbow = colour order in grid (spectrum sort)

Status: NOT SOLVED. Hits: 0. Candidates checked: 0.

## Hypothesis

The author's repeated rainbow hints might refer not (only) to a
rainbow *table*, but to ordering the grid's own colours by spectrum
(hue/wavelength), assigning each pair a colour rank, and reading
something off (a) the colour-rank sequence in reading order, or
(b) the letter cycle re-sorted by colour rank. Testable form: the
5 colours have a natural spectral order; the special letters
{G, M, N, O} appear in hue order (or reverse) in the cycle; and the
rank sequence carries information beyond the letter sequence.

## Method

Used only `PUZZLE.md`, `data/grid.txt` (21x50 = 525 pairs), and the
exact colour census in `experiments/batch-01/agent-002.md` (median
core RGB per colour, colour = pure function of letter, 525/525).
Computed HSV hue/saturation/value and HSL lightness from those
medians; reconstructed the pair-colour sequence in reading order;
checked its period, runs, and transitions; sorted the 26-letter
cycle by colour rank (ties by cycle order and by alphabet); and
compared hue order vs cycle order for {G, M, N, O}. No candidates
generated, no builds/tests/keys.

Clarification of terms: there are 5 *colours* but only 4 *pair
classes* — default pairs are two-coloured (white letter + pink
digit), while M/G (blue), N (lavender), O (grey) pairs are
monochromatic in both characters.

## Evidence

### The 5 colours by hue (batch-01 median RGB)

| Colour | Median RGB | Hue | Sat (HSV) | Value | Lightness | Spectral? |
|---|---|---|---|---|---|---|
| Blue (M, G) | (171,198,233) | 213.9° | 0.266 | 0.914 | 0.792 | yes, blue (~470-490 nm region) |
| Lavender (N) | (200,197,234) | 244.9° | 0.158 | 0.918 | 0.845 | approx., indigo/violet side |
| Pink (default digits) | (219,135,224) | 296.6° | 0.397 | 0.878 | 0.704 | **no** — magenta/purple, non-spectral, no single wavelength |
| White (default letters) | (247,247,247) | undefined | 0.000 | 0.969 | 0.969 | no — achromatic |
| Grey (O) | (121,121,121) | undefined | 0.000 | 0.475 | 0.475 | no — achromatic |

So a spectrum sort only partially exists. By hue angle the three
chromatic colours order cleanly blue (213.9°) < lavender (244.9°) <
pink (296.6°) — i.e. continuing past violet around the hue circle —
but pink/magenta does not occur in a rainbow at all, and white and
grey have no hue or wavelength to sort by. Any total rank order of
the 5 colours therefore requires arbitrarily placing 3 of the 5
(white, grey, and spectrally pink). In ROYGBIV terms the grid
contains only blue and a violet-adjacent lavender; there is no red,
orange, yellow, or green to form a rainbow progression.

Adopting the least arbitrary convention (hue order, achromatic
last, default pair represented by its pink digit):

- rank 0 = blue (M, G), rank 1 = lavender (N),
  rank 2 = white/pink (22 default letters), rank 3 = grey (O).

Every other convention (achromatic first, reversed hue, lightness
order grey < pink < blue < lavender < white) is just a relabelling
of the same 4 classes and cannot change the information content
below.

### Colour sequence in reading order: exactly period 26, zero extra bits

Pair-class counts over 525 pairs: white/pink 445, blue 40,
lavender 20, grey 20. Because colour is a pure function of the
letter (agent-002, 525/525) and letters follow the fixed cycle
`TUVWYZROBMJKHLXQNPACDEFGIS`, the colour sequence is exactly
periodic with period 26 (verified 525/525; 525 = 20 cycles + 5).
One cycle of ranks (convention above):

```
letter  T U V W Y Z R O B M J K H L X Q N P A C D E F G I S
rank    2 2 2 2 2 2 2 3 2 0 2 2 2 2 2 2 1 2 2 2 2 2 2 0 2 2
```

Transitions in the full sequence are only default<->special
(40 into blue, 20 into lavender, 20 into grey, and back); no two
special pairs are ever adjacent. Cyclically, the default runs
between specials are 9 (G->O, wrapping the cycle boundary), 1
(O->M), 6 (M->N), 6 (N->G) — all determined by the special
letters' cycle positions {O:7, M:9, N:16, G:23}, gaps 2/7/7/10.
The rank sequence is a deterministic relabelling of the letter
phase: it encodes nothing the letter cycle does not already fix,
and its only "message" would have to be the choice of which
letters are special, which is a property of the cycle, not of the
reading-order sequence.

### Letter cycle sorted by colour

Sorting the 26 letters by colour rank (ties by cycle order):

```
blue: MG | lavender: N | white/pink: TUVWYZRBJKHLXQPACDEFIS | grey: O
=> MGNTUVWYZRBJKHLXQPACDEFISO
```

Ties by alphabet instead: `GMNABCDEFHIJKLPQRSTUVWXYZO`. Neither
string is meaningful, and structurally the sort can do almost
nothing: 22 of 26 letters share one class, so within-class order
(cycle or alphabetical) is supplied by the sorter, not the
colours. The colour sort yields only the partition
{M,G} / {N} / {22 defaults} / {O}.

### Special letters: hue order vs cycle order — no match

- Cycle order: **O (7) -> M (9) -> N (16) -> G (23)**, i.e. in
  reading order the special colours run grey, blue, lavender,
  blue, repeating.
- Hue order: **M = G (blue, 213.9°, exact tie) < N (lavender,
  244.9°) < O (grey, no hue)**.
- Alphabetical: G, M, N, O.

Hue order is not cycle order, not reverse cycle order, and not
alphabetical. The blue pair M/G is split by the cycle (positions
9 and 23, with N between them), so the reading-order colour
sequence blue -> lavender -> blue -> grey is not a spectral
progression in either direction under any placement of grey:
blue (213.9°) -> lavender (244.9°) rises, then falls back to blue
(213.9°) at G. A rainbow reading would need the specials grouped
by hue; they are interleaved instead. The one suggestive fragment
— M (blue) before N (lavender) matches hue order, and M/N are
alphabetically adjacent — is undone by G (blue again, after N)
and by O (grey, before both).

## Candidates checked

0. This seat tested colour ordering only; no key candidates were
generated or verified.

## Hits

0.

## Verdict

**Dead** as a spectrum/rainbow-order encoding. (1) The 5 colours
do not form a rainbow: only blue and lavender are spectral, pink
is non-spectral magenta, white/grey are achromatic, so no natural
total rank order exists. (2) The colour-rank sequence in reading
order is exactly period-26 and a pure function of letter phase —
zero bits beyond the known cycle. (3) Sorting letters by colour
gives only the partition {M,G}/{N}/{defaults}/{O}, no meaningful
string. (4) Special-letter hue order (M=G < N < O-undefined)
matches neither cycle order (O,M,N,G) nor its reverse; the blue
letters straddle lavender N, breaking any spectral progression.
If "rainbow" is a real hint, this seat's evidence points away from
the grid's literal colours and back toward the rainbow-table
reading recorded in `PUZZLE.md`.

## Next step

Do not spend further agents on colour ordering/spectrum sorts of
the grid. The remaining colour question is only why {G,M,N,O} were
chosen as the special set (a letter/hint question, e.g. initials
or the Nth-link and O/0 pointers from batch-01), not anything
their hues or sequence encode.
