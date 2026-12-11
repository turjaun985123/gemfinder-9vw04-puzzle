# Agent 189 — Wallet/key generation reconstruction: how was the key probably created in 2021?

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Analysis only; cap
20,000 unused — no route below names an unspent, bounded candidate
family (see §6). No shared file edited, nothing committed.

Sources: `PUZZLE.md`, `HINTS.md`, agent-091 (ranked hypotheses),
agent-099 (remaining gap), agent-168 (brainwallet survival floor),
plus agent-087 (wallet history) and agent-137 (token-twice
designability) where they bear directly on generation route.
Programme context per brief: 180/200 seats, hits 0.

## 1. The fixed points any route must explain

1. **Chronology.** Address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
   (P2WPKH, compressed pubkey) funded 2021-01-05 with 0.02547616 BTC;
   spend 2021-10-20; receive-reuse 2021-11-03 (0.01928356 BTC, the
   larger surviving UTXO); spend 2024-11-28 paying out a round
   420,000 sats and landing at 0.0202076 BTC, 23 days before the
   2024-12-21 puzzle post (`PUZZLE.md`; tx3 via agent-087).
2. **It behaved like a real savings address first, a prize second.**
   Non-round funding and top-up amounts, a spend and a re-fund in
   2021, then a manual-looking trim to just above the advertised
   0.02 BTC in 2024 (agent-087 §2). A purpose-built puzzle wallet
   funded in 2021 would more naturally sit dormant at a round prize
   amount. This is the single strongest generation-route signal:
   **key first (≤2021), puzzle retrofit (2024)** — unless the author
   deliberately used a pre-designed puzzle wallet as savings for
   four years.
3. **Single-key handling at spend time.** Receive-reuse after a spend
   and inferred self-change on both spends are the opposite of
   default HD behaviour (fresh receive + fresh change addresses).
   They fit an imported single WIF, a single-address-mode wallet, or
   manual change override (agent-087 §3). Caveat: the self-change
   inference is arithmetic on snippet amounts, not archived
   input/output lists; co-spends are neither confirmed nor excluded.
4. **WIF-centric author vocabulary.** Every format statement is about
   "the WIF" / "private key example"; no hint mentions a seed phrase,
   derivation path, xpub, or account structure, across 26 posts
   (`HINTS.md`). Whatever the origin, the secret the author thinks
   he is encoding is one WIF-shaped string.
5. **Token/mask literalness is route-dependent.** Literal `9vw04`
   twice in a 36-char string is free by construction in a
   *preimage/passphrase* and impossible in a WIF (`0` ∉ Base58);
   repaired `9vwo4` twice as a WIF substring costs ~2^48.7 key
   generations, while five given chars each appearing ≥2× in a WIF
   costs only ~2^11.4 — and a random 52-char WIF already has ~13
   distinct chars appearing ≥2×, so five such chars can also be
   picked post hoc (agent-137 §2; expectation recomputed here,
   arithmetic only).
6. **Survival.** Un-swept since 2021 through two public-prize years.
   If brainwallet at all, guessing rank > ~4e12 demonstrated,
   practically ≳2^50 (agent-168). Small/trivial scalars and
   published weak sets are closed (agent-091 rows 25, 30).
7. **Generic pubkey.** No vanity pattern, subgroup, or interval
   signature in the exposed point (agent-091 row 31); address shows
   no readable vanity prefix beyond chance-length fragments.

## 2. Routes, observable implications, verdicts

| # | Route (2021-era plausible) | What it predicts / implies | Fit vs §1 | Status |
|---|---|---|---|---|
| R1 | **Random single key, key-first**: software/paper-wallet generator, `openssl`-style generation, dice-derived scalar; WIF kept, later imported to spend | P2WPKH compressed if generator was SegWit-era; single-address reuse + self-change natural for imported-WIF handling; generic pubkey; survival automatic; grid (2024) must losslessly encode a full-entropy WIF/scalar — grid capacity is ample (525 digit pairs alone ≈1,744 bits if digits were free), so burden is purely the extraction rule (agent-099 gap); token must be post-hoc selection or loose talk, mask illustrative | Fits 1–4, 6, 7; requires token statements non-literal (already forced: agent-091 row 33) | **Surviving — best fit** |
| R2 | **HD seed, hardware wallet** (BIP39 + BIP84 account, Ledger/Trezor class) | Bech32 P2WPKH is the default account type; but default spend behaviour = fresh change, no receive-reuse; author would hold a mnemonic, and puzzle would need seed+path *or* an exported leaf WIF; hints never mention seed/path | Address type fits; behaviour (3) and vocabulary (4) fit only if leaf WIF was exported and thereafter handled as R1 | **Surviving, collapsed**: indistinguishable from R1 once WIF exported; origin then irrelevant to solving |
| R3 | **HD seed, software wallet** (Electrum/Core/mobile class, incl. BIP39-passphrase variant) | As R2, plus easier WIF export (`dumpprivkey`-class) and single-address/import modes exist in this class; Electrum-style imported-key wallets reproduce reuse/self-change exactly | As R2, marginally better on (3) | **Surviving, collapsed** into R1/R2 |
| R4 | **Puzzle-first structured brainwallet**: ≤2020, author constructs a passphrase/frame (e.g. 36-char mask shape with literal `9vw04` twice), scalar = SHA256(passphrase) or kin, funds it 2021, publishes grid encoding the passphrase in 2024 | Only route where token, `0`, lowercase, 36-char mask, twice-at-fixed-positions are all literally true at zero search cost (agent-137 §2.1); "Brian"/rainbow vocabulary is then mechanistic; survival requires the passphrase be structured/high-rank, not human-guessable (agent-168 Tier C.1) — a grid-encoded middle satisfies this; but predicts a purpose wallet, against the 2021 spend/top-up pattern (2), and a ~4-year gestation with the passphrase retained throughout | Fits 4–7, strains 2; token literalness is its unique evidence | **Surviving — second**; the live brainwallet reading (agent-091 rows 3–4) |
| R5 | **Ordinary brainwallet, key-first**: memorable passphrase hashed in 2021, grid later encodes passphrase | Survival floor kills every human-plausible passphrase (agent-168 Tiers A/B); a surviving one must be high-entropy/idiosyncratic, i.e. effectively a written secret — then it is R4 without the token design, or R1 with extra steps | Fits only in its high-entropy corner | **Weak / collapsed** into R4 or R1 |
| R6 | **Vanity generation**: grind keys for a pattern in address, pubkey, or WIF | Address/pubkey show no pattern (7). WIF substring `9vwo4`×2 ≈2^48.7 generations — not credible for this author and invisible until told (agent-137). WIF each-char-twice ≈2^13.4 is cheap but equally explained by post-hoc selection from ~13 repeated chars in any random WIF, so it evidences nothing | No observable vanity signature anywhere checkable | **Dead** as explanation; cheap variant non-discriminating |
| R7 | **Weak-RNG tool key**: Milk Sad-class `bx seed` (MT19937-32 mnemonic), Randstorm-era browser JS, Debian OpenSSL, old Android SecureRandom; Profanity-class (Ethereum vanity scalar reused on BTC) | Each predicts membership in a swept/known-weak set or an era/tool mismatch: Randstorm/Debian/Android predate a 2021 P2WPKH wallet by years (would need later import); Milk Sad sets have been swept hard since 2023 disclosure; Profanity predicts an Ethereum-vanity scalar with no BTC-side reason to exist. Survival (6) argues against all | Contradicted by 6 and era | **Dead** (agent-168 §2, agent-091 row 25) |
| R8 | **Custodial/exchange-generated key** | No WIF export exists to encode or spend from directly; author demonstrably spends and claims a WIF | Contradicted by 1, 4 | **Dead** |
| R9 | **Multisig / Shamir-split / threshold** | Script is plain single-sig P2WPKH; Shamir backup of a seed is just R2/R3 with different paper | Contradicted by script type | **Dead** (Shamir collapses to R2) |
| R10 | **Custom patterned/small scalar** (chosen digits, date, token-as-number, bounded range for BSGS) | Trivial/date/small-scalar families oracle-exhausted; no interval published or derivable; token-as-number dead (agent-091 rows 20, 27, 30). A *large* hand-chosen scalar is just R1 with human entropy — and human-chosen digits would risk the agent-168 floor | Closed by census | **Dead** as stated |
| R11 | **Same scalar imported from another chain / reused key** | Observationally identical to R1 on BTC; sibling-address use is unknown and would reveal nothing about generation (agent-087 §4) | Unfalsifiable, no payoff | **Collapsed** into R1 |

## 3. Puzzle-first vs key-first — the actual fork

Everything reduces to one binary the routes hang on:

- **Key-first (R1–R3, R11):** a full-entropy secret existed in 2021
  for ordinary savings reasons; in 2024 the author built a grid
  around a known WIF. Design freedom in 2024 is large: he can embed
  WIF characters into a 1,050-char grid and define grey digits as
  the selection/order map over them (the 2026-12-11 hint reads
  naturally as exactly this retrofit). Costs: token/mask statements
  cannot be literal (forced anyway), and the extraction must be
  *exact* — one wrong character and the checksum/scalar fails,
  which matches a puzzle that is "so so close"-able yet unsolved
  (right pool, wrong order/semantics). Predicts: grid was generated
  *from* the WIF, so WIF characters (incl. lowercase) must be
  recoverable from grid material by *some* transform — the grid's
  uppercase-only letters mean case must come from colour/position/
  digit rules, a real design constraint the author may not have
  noticed he imposed (cf. BINGO-GIF reply).
- **Puzzle-first (R4):** the secret was *derived from* puzzle
  material ≤2020. Token/mask literal, rainbow/Brian mechanistic,
  grid encodes a passphrase middle (20 grey picks = 20-char mask
  middle, agent-099 hypothesis 1). Costs: four-year gestation,
  prize wallet used as savings with non-round amounts, passphrase
  retained and the 2024 trim still needed. Predicts: no WIF
  substring properties at all (hash destroys them), and the
  extraction output is a *preimage*, so Base58/case constraints on
  extracted text are the wrong gates — a 36-char alphanumeric frame
  is the target shape.

Note the asymmetry: key-first needs the author's *statements* to be
loose; puzzle-first needs his *behaviour* (2021 wallet use) to be
unusual. Loose statements are already proven (6 of 15 catalogued
statements false/impossible, agent-091 row 33); unusual behaviour
is only inferred. That, plus the savings-pattern amounts, is why
R1 outranks R4 here — reversing the token-literalness ranking in
agent-137, which priced design cost but not wallet-use likelihood.
Both remain live; nothing in 180 seats discriminates them directly.

## 4. What each surviving route says the grid must carry

| Route | Secret entropy | Grid must encode | Solver's finish |
|---|---|---|---|
| R1 random WIF | ~256 bits | WIF/scalar exactly (case included) | Oracle check; BSGS only if extraction yields a ≥176-bit contiguous fragment (agent-099) |
| R2/R3 HD leaf | 128/256-bit seed + path, or 256-bit leaf WIF | Leaf WIF (if exported) — seed+path only if author encoded those, against vocabulary (4) | As R1 |
| R4 structured brainwallet | Rank ≳2^50 unconditional, ~0 conditional on extraction | Passphrase/frame (36-char shape; 20-char middle via grey map) | Hash → oracle; rainbow = forward enumeration, not lookup (agent-168 §5) |

## 5. Discriminators that would actually separate R1 from R4

1. **Author, one question:** "Did `9vw04` exist before you made the
   grid in 2024, or did you take it from the key?" Token-first ⇒ R4;
   token-from-key ⇒ R1/R2 and each-char-twice post-hoc selection.
   (Agent-099's pool question remains the extraction-side twin.)
2. **Full tx data for the two spends** (inputs, outputs, change
   script/address, RBF, ordering): change to a *fresh* bc1q address
   would revive actively-used HD (R2/R3 un-collapsed); confirmed
   self-change + single input cements single-key handling. Also
   settles agent-087's untested ECDSA nonce-reuse check. This is
   archive/explorer bookkeeping, not a grind — coordinator's call;
   not done here (no live browsing in this seat).
3. **A control-beating extraction** (agent-091 test 1): WIF-shaped,
   case-resolved output separating grey from M/G/N/shuffled controls
   ⇒ key-first encoding; 36-char frame-shaped output with token
   frame intact ⇒ puzzle-first preimage. Output *shape* is itself
   the route discriminator.

## 6. Why no census was run

No surviving route names a bounded family not already spent:
R1–R3 predict a full-entropy secret (nothing to enumerate without
the extraction rule — agent-099's gap); R4's enumerable shapes are
the preimage-36/mask-frame families already oracle-exhausted in
round 1/2 (agent-091 rows 3, 30); R6's cheap variant is
non-discriminating; R7/R10 are closed by survival + census.
Spending the 20,000 cap re-testing any of these would re-spend
closed space. Candidates checked: **0**. Hits: **0**.

## Verdict

**NOT SOLVED.** Generation-route reconstruction: the key most
probably began as an ordinary full-entropy secret in or before
2021 — a random single WIF (R1), possibly an exported HD leaf
(R2/R3, observationally collapsed into R1) — held in a
single-address savings setup, trimmed to prize size in Nov 2024,
with the grid built around the known WIF and `9vw04` selected or
invented at puzzle time. The one serious rival is puzzle-first
structured brainwallet (R4), the only route making the token/mask
literal, at the price of a four-year gestation and savings use of
a purpose wallet. Vanity, weak-RNG, custodial, multisig, and
patterned-scalar routes are dead or collapsed. The fork is
decidable by one author answer (§5.1), by full spend-tx data
(§5.2), or by the shape of any future control-beating extraction
(§5.3) — not by further candidate enumeration.
