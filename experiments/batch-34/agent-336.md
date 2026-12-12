# Agent 336 — Post-text typography + token placement provenance (Batch 34)

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Provenance analysis
only: no script, no local run, no candidate generated, checked, or
printed, no grinding, no author contact, no shared file edited, no
commit from this seat. Counts below are hand counts from the
transcripts in `sources/` and closed-form alphabet arithmetic
(counts only); probabilities are analytic, not simulated.

Sources read: `PUZZLE.md`, `HINTS.md`, all `sources/*.md`
transcripts (original post 2024-12-21, mask post 2025-01-02, and
the hint posts through 2026-12-11), `agents/ROSTER4.md` Batch 34,
seat 240 (generator verdict / reopen triggers) for the trigger
question this batch feeds.

## 0. Null first

**H0 (null): the post text is ordinary human social-media typing,
and `9vw04` is a short string the author chose, invented, or copied
and pasted/typed as a label-like fragment. Its format — 5 chars,
lowercase letters + digits — is compatible with every provenance
class below and, by itself, discriminates almost nothing.**

That null is not a formality. A 5-character lowercase-alphanumeric
string is what you get from (a) a human inventing something
random-looking, (b) a fragment copied out of a longer lowercase
string (bech32 address, hash, base36), (c) a random-string
generator customised to lowercase+digits at length 5, and (d) the
first 5 characters of almost anything. Typography can at most
price *default-tool output pasted verbatim* against the rest; it
cannot separate (a)/(b)/(c), and none of (a)/(b)/(c) links the
token to key material. Everything below is priced against H0, and
the headline result is that H0 survives essentially untouched.

## 1. The original post as typed artefact

Transcript (`sources/gemfinderofx-2024-12-21.md`, checked against
X API text per that file):

> Today I wanted to do something special. I've been in Bitcoin for
> many years now. And I've loved it. I want to have you all the
> chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all.
> Everything for the private key can be found within this message.
>
> Address⬇️ showing proof of funds. 9vw04
>
> bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v

Typography, counted/observed:

- **Sentence case, inconsistently applied.** Sentence-initial
  capitals throughout the paragraph (`Today`, `And`, `I`,
  `Everything`, `Address`), but `Bitcoin` capitalised in sentence 2
  and `bitcoin` lowercased in sentence 4 of the same post.
- **Punctuation mostly present, one run-on.** 6 sentence-ending
  periods in 6 sentences, but the money sentence has no punctuation
  before `best of luck` (`$2,000.00 best of luck to you all.`), and
  `have you all the chance` is unidiomatic word order. This reads
  as composed-in-the-box typing, not edited copy.
- **Formatted numbers and symbols.** `0.02`, `$2,000.00` (thousands
  comma, two decimals), `≈`, and `⬇️` with **no space before the
  emoji** (`Address⬇️ showing…`). Curly apostrophes in `I've`
  (×2). These are phone/social-client artefacts: smart punctuation
  and an emoji picker, or paste from a rich-text surface. They are
  platform traces, not evidence about any puzzle-construction tool.
- **Layout.** Blank line, address-descriptor line, blank line,
  bech32 address alone on its own line (lowercase forced by the
  encoding, so its case carries no author signal).

### Token placement

`9vw04` sits at the **end of the descriptor line**, after
`showing proof of funds.` + single space, with no label, no colon,
no quotes, no hashtag, no trailing punctuation, and a blank line
before the address below it. Three readings fit the placement
equally well typographically:

1. a **tag/identifier** for the puzzle (the role it later acquired
   publicly — privatekeys.pw uses it as the slug, but that site
   adopted the token, so this is circular as provenance evidence);
2. a **fragment** displayed without explanation, relying on
   "everything … can be found within this message";
3. a **label for the address line** that follows it.

Placement prices none of these against the others (LR = 1): an
unlabelled trailing token is exactly how a human drops a code into
a post, and also exactly how a pasted fragment would look. Paste
leaves no typographic trace — there are no surrounding quotes or
spacing anomalies around the token (single spaces both sides,
line-final), so typed-vs-pasted is undecidable from the text.

## 2. Author typography across the hint corpus

The later posts (`sources/`, 2024-12-22 → 2026-12-11) establish
the author's baseline habits, against which the original post is
unremarkable:

- **Terminal period frequently omitted** in short posts (e.g.
  2025-01-04 mirror post, 2025-01-05 "overlooked", 2025-01-09
  "Brian", 2026-02-13 "…Grind", 2026-03-01 skip cipher,
  2026-11-16 "appears as is in the WIF", 2026-12-09 "so so
  close"), while some early short posts have one (2024-12-22,
  2025-01-01 with `…`). Inconsistent, informal.
- **Capitalisation slips:** `the spelling is incorrect on purpose`
  begins lowercase after a period (2025-01-13); `Daniel shanks`
  (capital first name, lowercase surname); `ai` lowercase
  (2026-11-24); acronyms kept uppercase (`WIF`, `Nth`).
- **Spacing slip:** `Yes it is a 0 ( zero ) not a "o"` (2026-11-16)
  — spaces inside the parentheses, the corpus's clearest
  nonstandard spacing.
- **Smart punctuation throughout:** curly apostrophes (`don't`,
  `It's`, `aren't`, `that's`, `Wouldn't`), curly quotes
  (`"baby step giant step"`, `"o"`, `"correct"`, `"🌈"`), ellipsis
  `…`, emoji sentence-finally with no period (😉 😊 💪). Consistent
  with one mobile/social client over two years; no post shows
  ASCII-only/code-editor texture.
- **Deliberate misspellings are author-declared** ("the spelling
  is incorrect on purpose", 2025-01-13; `Brian`, `hit` ×2,
  `imagine`). Consequence for this seat: surface errors **cannot**
  be read as pure carelessness or autocorrect failure, because an
  unknown subset is planted. That weakens every
  "errors ⇒ human-typed, no tool" inference — including for the
  token. (Which errors are planted is seat 344's question, not
  this one's.)

Net: the corpus is one human typing informally on a phone-like
client, with some errors admitted as deliberate. Nothing in the
typography suggests the *prose* was tool-generated, templated, or
pasted from a document — but prose provenance does not transfer
to the token, which could have been pasted into human prose
without leaving a trace.

## 3. Token format vs generator classes

Token: `9vw04` — pattern **digit-letter-letter-digit-digit**
(DLLDD), 3 digits + 2 lowercase letters, no uppercase, no symbol.
Author-typed instances in the record: 3 (original post ×1, mask
×2), byte-identical in case and spelling every time; the author
later insists the `0` is a zero, not `o` (2026-11-16). Consistency
says "fixed string, remembered or copied", not re-invented per
post — compatible with all of H0(a)/(b)/(c).

Analytic counts (closed form, no enumeration):

| Reference class | Count / probability of token shape |
|---|---|
| Uniform lowercase+digits (36 chars), length 5 | 36⁵ = 60,466,176 strings; DLLDD pattern = 10·26·26·10·10 = 676,000 (1.12% of the space) |
| Uniform 36-char, digit count | Expected digits 1.39; P(exactly 3 digits) ≈ 11.2%, P(≥3 digits) ≈ 13.5% — digit-heavy but unexceptional |
| Uniform alphanumeric (62 chars: upper+lower+digits) | P(no uppercase in 5) = (36/62)⁵ ≈ 6.6%; P(exact DLLDD shape) ≈ 0.074% |
| Base58 (WIF alphabet) | `0` is not in the alphabet: literal WIF fragment **impossible** (already in PUZZLE.md); even ignoring `0`, P(no uppercase in 5 Base58 chars) = (34/58)⁵ ≈ 7.0% |
| Bech32 charset (32 chars) | All 5 token chars are bech32-legal, but P(random lowercase-alnum 5 all bech32-legal) = (32/36)⁵ ≈ 55.5% — no signal |
| Hex | `v`, `w` not hex: excluded as hex fragment |
| Grid alphabet (uppercase + digits) | Lowercase `v`,`w` absent from grid (PUZZLE.md): token is not a literal grid extract; any grid origin needs a case transform |

Class-by-class pricing against H0:

- **Default password / random-string generator, output pasted
  verbatim.** Defaults are typically length ≥ 8 with mixed case
  (± symbols). A 5-char all-lowercase+digits token is the wrong
  length and the wrong case profile: P(no uppercase) ≈ 6.6% even
  before the length mismatch. **LR ≈ 0.05–0.2 against** this
  class (judgement range; not smaller, because truncating or
  regenerating until it "looks right" is always available to the
  author and invisible to us).
- **Customised generator** (charset = lowercase+digits, length 5)
  or **base36-style ID generator.** Perfectly compatible;
  indistinguishable from H0(a) human invention and H0(b) fragment
  copy. **LR ≈ 1** (0.7–1.4 judgement band; the mild digit-heaviness,
  13.5% tail under uniform-36, is far too weak and too
  selection-prone to price further).
- **Vanity generation.** A vanity token would normally be a word,
  a pattern, or visible in the thing it was ground for. `9vw04`
  is not a word, not a keyboard run (`v`/`w` are not adjacent
  keys), not a date in any obvious reading beyond the generic
  `9…04`, and does **not** appear in the published address.
  Vanity-for-address is effectively excluded by absence from the
  address; vanity-for-its-own-sake is unfalsifiable and therefore
  unpriceable. **LR ≈ 1, no update.**
- **Human-invented "random-looking" string.** Compatible. Humans
  inventing such strings often favour pronounceability, keyboard
  patterns, or meaningful digits; `9vw04` has none clearly, which
  is mildly more fragment-like than invention-like — but "mildly"
  here is well inside the LR ≈ 1 band once author selection
  (keeping a string that looks suitably random) is allowed.
- **Fragment copied from a longer lowercase string.** Compatible
  and typographically invisible. The two candidate source alphabets
  that survive are bech32-like/base36-like; Base58 and hex are
  excluded as literal sources by `0` and `v`/`w` respectively.
  This restates PUZZLE.md contradiction 1/4 in provenance form; it
  does not resolve it.

## 4. Mask construction (2025-01-02)

`******9vw04********************9vw04` = 6 stars + token + 20
stars + token = **36 chars**; token copies at positions 7–11 and
32–36, the second flush with the end. Wording: "appear 2 times in
the private key **example**" (emphasis mine).

Provenance observations only (formal classes are seat 341's):

- A **redaction** of a real string preserves its length. 36 ≠
  51/52 (WIF), so this is not a length-preserving redaction of a
  WIF by any tool or by hand. Either it is a hand-built
  illustration (supported by the author's own word "example", the
  round 20-star middle run, and the end-flush second copy — the
  shape of someone typing stars around two pasted/typed tokens
  until it looks like a masked key), or it encodes a length/offset
  claim about some other 36-char object.
- Star runs of 6 and 20 typed by hand are exactly where counting
  error lives; the counts should be treated as author-asserted
  positions only at the strength seat 341 assigns them, not as
  tool-measured offsets.
- **LR ≈ 5–20 in favour of hand-built illustration over literal
  redaction** (judgement), driven almost entirely by the length
  mismatch + "example" wording, both already known. This seat adds
  no new observable to that ratio; it records that the typography
  (round star run, end-flush copy, no other characters) is
  consistent with the illustration reading and offers no
  counter-signal.

## 5. What this does and does not move

- **Seat-240 trigger (i)** (author/tool evidence naming the
  generator or tool): **not met.** Typography names no tool, no
  generator, no pipeline. Per seat 240, renderer/provenance detail
  is an explicit non-trigger; this seat is provenance detail and
  must not be dressed as more.
- **Construction-direction weights (K ≈ 6.4 / P ≈ 5.5 / N ≈ 88.1,
  judgement, seat 259): no update, LR = 1.** Token format and
  placement are equally expected whether the key predates the
  puzzle, the puzzle was built around a chosen token, or neither
  story holds. The only priced exclusions — default-generator
  verbatim output (LR 0.05–0.2), literal Base58/hex fragment
  (impossible), length-preserving WIF redaction (impossible) —
  were either already in PUZZLE.md or concern tool defaults, not
  construction direction.
- **Usable residue for siblings:** (1) seat 339/340 should carry
  "post prose = human mobile typing; token provenance
  undetermined, LR ≈ 1 across human/fragment/custom-generator;
  default-generator-verbatim disfavoured" as this seat's whole
  contribution; (2) seat 344 inherits the warning that declared
  deliberate misspellings contaminate error-based provenance;
  (3) seat 341 inherits star-run counts 6/20 and positions 7–11 /
  32–36 as hand-typed, error-prone quantities.

**Verdict: provenance null.** The post text is human-typed with
platform smart-punctuation; the token's placement is label-like
and unlabelled; its lowercase-alphanumeric 5-char format excludes
only default-tool-verbatim and literal Base58/hex-fragment
origins, and is otherwise exactly as compatible with invention,
fragment-copy, and customised generation as H0 requires. No
candidate was generated or checked; hits remain 0.
