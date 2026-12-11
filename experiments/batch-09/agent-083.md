# Agent 083/100 — Close-call solvers: public discussion mining

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

Public discussion may identify who was "close", or at least which
method the author was endorsing when saying so, narrowing the search
space beyond the hints already in `PUZZLE.md` / `HINTS.md`.

## Method

Read `PUZZLE.md`, `HINTS.md`, `experiments/batch-03/README.md`.
Web-searched, 2026-12-11: `9vw04 Bitcoin puzzle GemfinderOfX`;
the full address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`;
`privatekeys.pw puzzles 9vw04`; `GemfinderOfX puzzle close rainbow
table BSGS discussion`; `"9vw04"` with youtube/bitcointalk/reddit/
github; Portuguese `Desafio 9vw04`; `"GemfinderOfX" "really close"`;
solver-method terms (brainwallet/rainbow/mirror); KryoTutorias.
Opened every relevant result found. No local runs, no candidates.
Only what sources actually say is reported below; paraphrase is
labelled as such.

## Evidence (with URLs)

### 1. The "close" claims are author assertions with no method attached

The agntn research record reproduces the author's posts and their
immediate context:

- 2026-11-21: "I've given a lot of clues and 1 person was really
  close. Everything I've said and wrote has a reason even if
  technically not 'correct'".
- 2026-11-24: "I've seen a handful of you guys making some leeway."
- 2026-12-08: "A few of you guys are making good headway on the
  puzzle!"
- 2026-12-09: "a few people are so so close".

Per agntn's paraphrase of the thread, that last remark answered a
player asking what the rainbow table should look up — a hash of
text from the post, the address, or the public key hash — and the
author declined to say. Earlier the same day, per agntn, a player
asked where the `0` sits and whether the masked example was a
positional template; the author answered only "Rainbow table my
friend 😊". No source found names the close person/people or
describes their method.
Source: https://puzzles.agntn.dev/collections/9vw04

Agntn's own editorial cautions (not author statements): "Treat
Shanks as a clue, not an instruction to start a key search", and
after the rainbow-table diagram, "What it looks up remained
unsaid." Same URL as above.

### 2. Author-endorsed privatekeys.pw page: catalogue, no solver methods

States UNSOLVED, 0.0202076 BTC, no spend since 2024-11-28
(verified on-chain 2026-11-23 per the page). It lists published
hints only up to 2026-03-01 and warns, in its own words, that
`9vw04` cannot be copied literally into a WIF (Base58 excludes
`0`; 36-char mask vs 51/52-char WIF), so the token/spelling/
mirror/colours/skip interval "remain clues to a transformation
rather than known key positions", and that the Shanks reference
"is a published clue, not a disclosed private-key range" with "no
evidence that an unrestricted baby-step giant-step search is
intended". It reports no attempted or close methods.
Source: https://privatekeys.pw/puzzles/9vw04

### 3. writteninbitcoin catalogue: pointers to the only solver activity found

Says unsolved at its 2026-11-25 check, summarises hints, and under
"Where to follow and discuss it" lists exactly two solver-side
items besides author posts and the agntn record: a bitcoinpuzzles.io
team ("alliance") page, described there as about 55 members, and
the canalqb GitHub repo, described as a "Portuguese image-analysis
script and notes for the 0.02 BTC grid" (active 2025-10-30 per
that page). No close-call method is reported.
Source: https://writteninbitcoin.com/en/puzzles/gem-finder

### 4. bitcoinpuzzles.io alliance: active team, discussion not public

The page itself (fetched 2026-12-11) shows 75 members, leader
"CRS", "Last message 2 days ago", and "Chat is members only — Join
the alliance to read and take part in the conversation." So the
team's actual methods are not publicly readable. Its public
description links, as third-party analysis ("analise de
terceiros"), a KryoTutorias YouTube video
(https://www.youtube.com/watch?v=ZVqCO1ZCHus), the canalqb repo,
privatekeys.pw, and agntn. It does not state any method or
close-call claim in the public text.
Source: https://bitcoinpuzzles.io/en/puzzles/aliancas/7

### 5. canalqb GitHub repo: the one concrete public method found

Public repo (created 2025-10-29 per GitHub; root contains
`puzzle_analyzer_01.py`, a `Baby_step_Giant_step` directory, the
grid image, and README). The README (Portuguese) describes its
own method: split the image into cells, identify colours **not**
inside the rainbow spectrum (hue ranges), combine those colours
into a hex string, turn that into demonstrative ("demonstrativos",
i.e. fictitious/example) WIFs, and also compute a Mersenne
(2^31-1) pseudo-inverse variant. Example output in the README
includes "HEX muito curto para WIF" (hex too short for WIF) for
one parameter set. The fetched README does not claim a hit, a
near-hit, or author endorsement, and does not describe the
contents of the `Baby_step_Giant_step` directory — nothing about
that directory's method is claimed here.
Source: https://github.com/canalqb/puzzle_bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v

### 6. Portuguese YouTube overview ("He's close ngl", 2025-01-13)

`HINTS.md` records the author's "He's close ngl 😂" about a
Portuguese YouTube overview; batch-03 already noted the video was
not found/verified (429). The bitcoinpuzzles.io page above links
a KryoTutorias video as third-party analysis, but no source
fetched explicitly identifies it as the overview the author meant.
Fetching that YouTube URL in this seat returned HTTP 429, so its
contents/method remain unverified; nothing about its method is
reported.
URLs: https://bitcoinpuzzles.io/en/puzzles/aliancas/7 and
https://www.youtube.com/watch?v=ZVqCO1ZCHus

### 7. Negative results

- Searching the full prize address returned only generic
  explorer/validator pages, no discussion of methods.
- No Bitcointalk, Reddit, or other forum thread about this puzzle
  surfaced in any query above; no public post found claims a
  specific near-miss (e.g. partial WIF, matching prefix, reduced
  range) for this puzzle.
- No source found reports anyone actually running a rainbow-table
  lookup or BSGS against this target with stated parameters or
  results; those appear only as author hints and catalogue
  warnings.

## Verdict

Public discussion does **not** disclose what the "close" solvers
did. The close/leeway/headway remarks are unaccompanied author
assertions; the one context recoverable (agntn's thread
paraphrase) ties "so so close" to a player asking what a rainbow
table should look up, which the author refused to specify — it
does not confirm that player's method. The only concrete public
solver method is canalqb's non-rainbow-colour → hex → demonstrative
WIF (+ Mersenne pseudo-inverse), presented by its own README as
example/fictitious keys with no hit or endorsement claim. The
largest solver group (bitcoinpuzzles.io alliance, 75 members on
the fetched page) keeps its chat members-only. Consistent with
batch-03: "'Close' discriminates nothing."

**Candidates checked: 0. Hits: 0.**

## Next step

Do not spend compute imitating an undisclosed "close" method.
If public mining is revisited, the only concrete leads are
(a) obtaining the KryoTutorias video's actual content (transcript)
to test whether it is the 2025-01-13 "he's close" overview and
what it proposed, and (b) the canalqb repo's
`Baby_step_Giant_step` directory contents, unread in this seat.
Otherwise treat rainbow-table/BSGS as unparameterised hints, as
privatekeys.pw and agntn both caution.
