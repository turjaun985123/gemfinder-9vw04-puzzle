# Agent 182/200 — Hints-only re-derivation: what would a non-expert author actually build?

Seat 182, batch 19 (adversarial fresh eyes), Round 2.
**Candidates checked locally: 0. Hits: 0. NOT SOLVED** (CI lane below
pending; counts/hits only). Context inherited: 180/200 seats, hits 0,
grey digits `10219675314392290314`.

## Method

Read `HINTS.md` and the `sources/` chronology first, then agents
091 (ranking), 098 (hint cross-check, +10.5/27 independent), 099
(remaining gap = extraction function), plus `PUZZLE.md` facts those
seats rest on and the Round-2 roster to avoid re-spending lanes.
Question restricted to author construction: given only the hint
record, what pipeline would a non-expert with common tools —
spreadsheet, online generators, wallet apps — actually build, and
what are the exact solver steps for each? No local grind (law);
one unspent lane is implemented for CI under cap 20,000 with
M/G/N/shuffled controls.

## The author the hints describe

Skill signals, in chronology order:

1. **Wordplay, not parameters.** The designed vocabulary is puns:
   "Brian" (brain), "hit" (hint), "imagine" (image), spelling
   "incorrect on purpose", negation ("I don't like rainbows"),
   mirror, BINGO GIF. Across 26 posts the author never gives a
   parameter a constructor would know cold: no hash name, no skip
   interval N, no interval width, no pool, no derivation path.
   He gives *concept names* — WIF, rainbow table, Daniel Shanks /
   baby-step giant-step — the way someone repeats terms heard in
   puzzle-community discussion.
2. **Stock-media hints.** Shanks meme (imgflip), rainbow GIF,
   rainbow-table/`#` plate picture, textbook H/R1–R3 chain diagram,
   wikiHow mirror cartoon. A constructor with a working extraction
   usually hints at his own artefact; this author hints with
   clip-art for concepts.
3. **Errors a tested constructor would not make.** `9vw04` "appears
   as is in the WIF" including `0` (Base58 has no `0`); a 36-char
   "private key example" (WIF is 51/52); "just your Brian", no
   software — alongside BSGS and rainbow tables, which are nothing
   but software. Agent 098: without the author's own non-literal
   licence, two hints alone falsify the literal pipeline. The
   errors are exactly those of someone who has *seen a key string*
   (or a passphrase) but never validated its alphabet/length, or
   who is describing a passphrase while calling it a WIF.
4. **Hint escalation tracks solver theories, not a design doc.**
   Dec 2024–Jan 2025 cluster (token, rainbow dislike, mask, mirror,
   overlooked small thing, WIF, Shanks, Brian, spelling) is plausibly
   original. Then ~13 months silence. The 2026 hints add *new
   mechanisms* in generic solver language: "there could be a fixed
   interval skip cipher hidden in the sequence" (2026-03-01 — "there
   could be" is a guess, not a disclosure), rainbow-table pictures,
   endorsement of privatekeys.pw as "a good starting place", and
   finally the grey-map sentence (2026-12-11), typeset on an image,
   precisely negating the *shift* theory solvers were using.
   Metered disclosure of a real design and post-hoc adoption of
   solver theories produce the same chronology; the hints alone
   cannot separate them, and any ranking must carry both.
5. **The wallet predates the puzzle.** Funded 2021-01-05, spends
   2021 and 2024-11-28 exposing the pubkey (PUZZLE.md). Whatever
   was built in Dec 2024 was built *around an existing key*, or
   around a passphrase/seed chosen years earlier. A fresh
   puzzle-generated key would normally be funded once, for the
   puzzle amount, after construction.

## Ranked author pipelines

Rank = fit to the hint record × what a non-expert can actually
operate. "Spent" = already oracle-exhausted in Rounds 1–2 as
enumerated; a spent verdict kills the enumeration, not the family.

### P1 — Brainwallet passphrase, mask is the passphrase (best construction fit)

Author build: pick/type a passphrase shaped like the mask —
6 chars + `9vw04` + 20 chars + `9vw04` (36 total) — paste it into
bitaddress.org "Brain Wallet" (or brainwallet.io), which computes
SHA256(passphrase) as the private key, shows WIF + address; fund
the address. Grid is then manufactured as the hiding place for the
20 middle characters (grey O pairs = map: which characters, in
what order); mirror/rainbow/Brian are pun-signposts to
brainwallet + rainbow-table cracking. This is the only pipeline
where every "error" stops being an error: `0` and lowercase `v,w`
are legal in a passphrase, 36 is a passphrase length, token-twice
is by construction, "no software, just your Brian" is the
brainwallet pitch, and BSGS is decorative name-dropping.
Solver steps: (1) extract the 20 middle characters via the grey
map; (2) assemble the 36-char frame; (3) SHA256 it *offline*
(never paste a candidate passphrase/WIF into a website);
(4) scalar → compressed pubkey, compare with the published
pubkey/address; (5) on match, import WIF into a wallet offline
and sweep.
Status: **spent as enumerated** — 852 brainwallet candidates,
232 hash constructions, grey-map cross-product (960 combos),
mask-frame hash variants and passphrase forms (batches 11–14),
all hits 0. Unspent sub-lane: KDF tools a non-expert was told to
use *instead* of raw brainwallet (WarpWallet, Electrum stretch,
BIP39/BIP32 via iancoleman) — deferred by seats 032/049/079,
never oracle-run. Tested by this seat (below).

### P2 — Retrofitted old wallet, hints improvised (best chronology fit; null pipeline)

Author build: none. He holds an old wallet (2021), notices or
invents a pattern (`9vw04` twice — misreading `o` as `0`, or
counting each character twice), generates a coloured grid in a
spreadsheet/image editor as a haystack, posts it, then improvises
hints from solver discussion for two years (rainbow table, BSGS,
skip cipher, grey map), sincerely believing each is "close"
because it sounds like the kind of thing that cracks keys.
Solver steps: none exist; the only routes are author disclosure
of the actual key/passphrase/seed, or a published interval
enabling BSGS/kangaroo (agent 099: ≥~176 bits of constraint
needed, token supplies ≤48.7).
Status: **live, unfalsifiable from hints**; it predicts exactly
the observed parameter-free, stock-media, escalating hint record
and the 180-seat, hits-0 census. It is the hypothesis every
further candidate list must beat, not a counsel of despair: one
control-beating extraction (agent 099 evidence item 3) demotes it.

### P3 — Spreadsheet word-search / bingo haystack embedding the WIF

Author build: take the existing WIF, scatter its characters into
a spreadsheet grid (every Nth cell, or in grey-map order), fill
the rest with a tiled shuffled alphabet + random digits,
conditional-format M/G/N/O pairs, screenshot it. BINGO GIF =
bingo/word-search card; skip-cipher hint = the embedding interval.
Solver steps: (1) read cells in the stated order/interval;
(2) fix case (grid is uppercase, WIF is not — the author may not
have noticed, hence the BINGO reply to the lowercase objection);
(3) validate Base58Check; (4) compare pubkey; sweep.
Status: **spent as enumerated** — scan/selection semantics
(batch 13), mirror/dihedral readings (batch 16), fixed-N lanes;
grey never beat M/G/N/shuffled controls. The uppercase grid vs
lowercase token remains a construction-level objection: an author
embedding a real WIF would have had to uppercase it, destroying
information he then could not expect solvers to recover.

### P4 — Wallet-app seed phrase encoded in the grid

Author build: create wallet in Electrum/Trust/Exodus (12/24-word
mnemonic), encode the words in the grid/post ("every word is a
clue"), call the result a WIF loosely. Solver steps: (1) recover
the mnemonic words in order; (2) offline BIP39 seed
(PBKDF2-HMAC-SHA512, salt `mnemonic` + optional passphrase);
(3) BIP32 path for a bc1 address (m/84'/0'/0'/0/0, also try
m/44'/… and Electrum m/0/0); (4) compare address; sweep.
Status: **weak**. No wordlist-shaped material has been found in
grid or post (letter layer is one fixed 26-cycle, agent 091 row
17 dead), token/digits/WIF-talk fit poorly. The BIP39/BIP32
*derivation* lane over canonical strings was nonetheless unspent
and is included in this seat's CI script for closure.

### P5 — Password-generator / spreadsheet random string imported as a key

Author build: generate a random string (password manager,
online generator, Sheets `RANDBETWEEN`/`CHAR`), type `9vw04`
into it twice, import via bitaddress "Wallet Details" (accepts
hex, Base64, mini-key, B6 dice formats) or an online SHA256
generator whose hex output he imports. Solver steps: reconstruct
the exact string, apply the same import decoding offline,
compare pubkey.
Status: **mostly spent / gate-blocked**. Hex cannot contain
`v,w`; a hand-typed Base58 string fails checksum unless a tool
repairs it; Base64 is the one alphabet where `9vw04` is legal
verbatim (agent 020 C3) but 36 chars is not a 32-byte Base64 key
(44 chars) and seat 136 explicitly left Base64 out. Included as
a gated lane in the CI script; expected gate-failures are counted,
not repaired.

### P6 — Vanity/grind generation, grid as decoy, grind expected of solvers

Author build: generate keys (vanitygen, privatekeys.pw-style
search) until the WIF contains `9vwo4` (misread as `9vw04`) or
each token character twice; post grid + token; expect solvers to
grind/BSGS/rainbow-table their way to it ("Grind", 2026-02-13;
privatekeys.pw endorsement). Solver steps: none bounded — a
5-char Base58 substring twice is ~58^10 work, once is ~58^5 with
no way to recognise the right key except the address, which is
just brute force over the full keyspace.
Status: **dead as a solve path** (agent 091 rows 24/27); retained
only as an author-psychology explanation for the grind/BSGS/
rainbow vocabulary. If this is what he built, P2's conclusion
applies: unsolvable as published.

### P7 — Small-number / date / token-as-number scalar, BSGS finish

Author build: private key = a small integer (date, token value,
spreadsheet `RAND` in a small range); BSGS hint is then literal.
Solver steps: scan the range / BSGS against the pubkey.
Status: **spent** — small scalars [1, 200000], dates/ids,
trivial scalars, token-as-number all CI-exhausted, hits 0
(agent 091 rows 20/27/30).

## Test run by this seat (unspent lane, pre-registered)

`tools/ci/check_182_adv.py`, pure stdlib, `harness.Harness(cap=20000)`,
counts/hits only, not run locally. It closes the KDF/import lanes
seats 032/049/079 deferred and seat 168 only discussed, over a
small canonical input set — it is a closure test, not a search:

- **Inputs (35 strings, deterministic order):** per digit source
  (real grey O; controls M, G, N; shuffled grey, seed 20261211)
  five strings — digit string, mask frame with digit middle,
  next-matching-scan 20 letters, mask frame with that middle,
  mask frame with cursor-advance (base 0) middle — plus 10 exact
  author hint phrases (`9vw04`, token twice, rainbow/Brian/mirror/
  spelling/face-value/grey-map phrases).
- **Lanes per string:** SHA256 baseline (spent, dedupe measured);
  Electrum-style stretch (100,000× SHA256(x+seed), direct scalar —
  not claimed as exact Electrum child derivation); BIP39 seed →
  BIP32 master + m/84'/0'/0'/0/0 + m/44'/0'/0'/0/0 + m/0/0;
  PBKDF2-HMAC-SHA256 (100k, salt `9vw04`); scrypt n=16384 with
  empty/token salts; Base64 decode gated to exactly 32 bytes
  (gate failures counted).
- **WarpWallet-style lanes** (scrypt n=2^18 XOR PBKDF2 65536, the
  WarpWallet construction) on frame strings + phrases only
  (20 strings), salts `""` and `9vw04`. Exact WarpWallet needs the
  author's email as salt, which no hint supplies; these are
  declared salt-guess lanes, and a null does not close WarpWallet
  with the true email.
- **Accounting:** offers ≤ 35×10 + 20×2 = **390**, cap 20,000,
  truncated must be 0; controls identical pipeline, separate
  families, never merged. Overlap: SHA256 of frame/phrase strings
  repeats spent lanes and surfaces as harness duplicates only
  within this run; every KDF/BIP32/Base64 scalar is new coverage
  by construction. A hit prints bare `HIT`, exit 2, candidate
  reproduced privately from the generation order in the script
  docstring; never committed.

## Candidates / hits

- Checked locally by this seat: **0** (law: CI only).
- Expected in CI: ≤390 offers (real + controls + phrases),
  cap 20,000. Hits: **0 pending CI**.

## Verdict

**NOT SOLVED.** Hints-only, the author is a wordplay-first
non-expert who names concepts (rainbow table, BSGS) without
parameters and makes alphabet/length errors a tested constructor
would not. Two pipelines survive that reading: **P1**, a
brainwallet passphrase whose 36-char mask shape makes every
"error" legal, spent as enumerated except the KDF-tool sub-lane
this seat sends to CI; and **P2**, a retrofitted 2021 wallet with
improvised hints, which fits the chronology best and predicts
the hits-0 census. P3–P7 are spent, weak, or dead as solve paths.
The discriminating evidence remains agent 099's: a
control-beating extraction, or one author-supplied parameter
(pool, semantics, encoding, interval, or — new from this seat —
the KDF tool/email if P1-WarpWallet is the build).

## Next step

Coordinator wires `check_182_adv.py` into CI (one push per batch,
counts/hits only) and reports the verdict against the ≤390-offer
expectation. If null, P1's remaining space is exact-WarpWallet
(needs author email) and passphrase strings outside every
enumeration — both author-disclosure items for the batch-20
decision pack, alongside P2's single question: *was there ever
an extraction, and if so, from what set of characters?*
