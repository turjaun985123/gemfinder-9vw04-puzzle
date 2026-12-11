# Agent 168 — Brainwallet rainbow: known corpora coverage argument, updated

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Analysis + web
research only; no local grind, no dataset fetched. Cap 20,000 unused:
no genuinely new trivial family was found that round 1 / round 2 had
not already spent or killed by argument (see §6).

## Hypothesis

If the target scalar is `SHA256(passphrase)` (classic brainwallet,
the literal reading of "Brian" + "rainbow table"), then survival of
0.0202076 BTC at `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
(funded 2021-01-05, owner spends 2021-10-20 and 2024-11-28, unmoved
since, public prize since 2024-12-21 — `PUZZLE.md`) puts a hard
floor under the passphrase's guessing rank. This seat updates
agent-039's survival argument with current corpus sizes, cracking
rates, and hashcat modes, and quantifies that floor. It does not
re-litigate agent-025/039's mechanism verdict (no hash target exists
for a literal rainbow lookup; agent-097 ledger §C).

## 1. What is certainly already swept (demonstrated, not conjectured)

Three independent lines of evidence, all pre-dating the 2021 funding
except the last, which proves the sweepers are still active:

1. **Academic-scale corpora.** Vasek et al. evaluated ~300 billion
   (2^38.1) candidate passwords and found 884 brainwallets in use
   2011–2015, all but 21 drained, "usually within 24 h but often
   within minutes", by about a dozen competing drainers [1]. The
   2017 follow-up reached **3.9 trillion (2^41.8) candidate
   passwords**, 2,005 distinct brainwallets [2]. Corpora of this
   class are wordlists + mangling rules + lyrics/quotes/Wikipedia
   text + brute force — i.e. everything a human plausibly memorises
   unaided, in its common spellings.
2. **Published weak sets.** Milk Sad's curated list holds **20,397
   BTC addresses** from `SHA256(passphrase)` (3,606.59 BTC historical
   volume) plus 75 from double-SHA256, built on the phrutis list,
   privatekeys.pw passphrases, and the 18.5k+ BitcoinTalk weak-
   brainwallet thread; their additional finds were "all empty",
   which they attribute to prior sweeping [3]. Membership in any of
   these sets is therefore a drained-wallet property, not a
   surviving-wallet property.
3. **Sweepers still live in 2025.** Milk Sad's most recent incident:
   5.26 BTC moved in Feb 2025 through a wallet whose passphrase was
   in public weak lists [3]. Recent honeypot work likewise found
   competing bots claiming weak-key deposits within seconds,
   sometimes before first confirmation [4]. So the 2021–2026 window
   was not a quiet period the target could have slept through.

Encoding gives no shelter: compressed P2PKH, P2SH-P2WPKH and P2WPKH
share HASH160, and sweepers watch HASH160 sets (agent-039 §5). The
exposed compressed pubkey `039d7ce8…3475b` adds nothing a sweeper
needs and removes nothing they use.

**Tier A — certainly swept** (in a demonstrated corpus or published
set, or trivially enumerable at demonstrated scale): empty/common
phrases; any single dictionary word or common phrase with standard
mangling (case, leet, appended digits/punctuation); famous quotes,
lyrics, and slogans in canonical spelling; breach-corpus passwords
(RockYou's 14,344,392 lines = 2^23.8 [5] is three orders of magnitude
inside the 3.9T corpus); brute-force strings up to ~7 alphanumeric
(62^7 = 3.5e12 ≈ 2^41.7, the demonstrated corpus size), ~8 lowercase
(26^8 = 2.1e11), or ~12 digits (1e12). A passphrase in Tier A would
have been drained long before the author's own 2024-11-28 spend,
let alone surviving ~2 years as a publicised prize.

## 2. What is almost certainly swept (scale argument)

**Tier B — swept unless every sweeper was lazy:** the big breach
compilations and rule-expanded variants. RockYou2021 (8.46e9) and
RockYou2024 (9,948,575,739 entries, 2^33.2, of which only ~1–1.5e9
judged usable) [5][6] are *smaller* than the 2017 brainwallet corpus
by count; their marginal value is post-2017 breach strings, and any
sweeper refreshing wordlists since 2021 has them. Hashcat makes the
forward check commodity: modes 28501–28506 cover Bitcoin WIF
private keys for P2PKH / P2WPKH (Bech32) / P2SH(P2WPKH),
compressed and uncompressed — mode **28503** is exactly this
target's form (P2WPKH, compressed) [7] — so no bespoke tooling
gates a dictionary+rules run against this address. Rates: Brainflayer
did 130,000 passphrases/s on 2015 consumer hardware, ~560M per
dollar of compute [8]; a custom hashcat brainwallet module reached
7.6M/s on rented RTX 3080s in 2024 [9], and GPU tools are now
reported in the tens of millions/s [10]. At a conservative 1e7/s,
one GPU covers 2^48.2 guesses/year, 2^50.5 over the 5 years since
funding; a modest fleet or cloud budget reaches the low-2^50s.
Eight alphanumeric chars (62^8 = 2.18e14, 2^47.6) is ~253 days at
1e7/s on one GPU — inside Tier B for a motivated sweeper amortising
across *all* funded addresses at once, which is how brainwallet
sweeping has always worked [3][8]. Four random common words
(~2^44, the XKCD yardstick) fall in ~20 days at that rate.

Weak-scalar (non-passphrase) classes sit in the same tiers: small
integers and other trivial scalars were oracle-exhausted in round 1
(agent-073, 2,095 unique, hits 0; agent-097 §E), and the known
broken-RNG ranges (Milk Sad MT19937-32, Randstorm, Profanity,
Debian OpenSSL) were swept years ago and mostly predate a 2021
P2WPKH wallet anyway (agent-039 §4).

## 3. The quantified floor, and its exact meaning

Survival implies, *if* this is a brainwallet at all:

- **Guessing rank > ~4e12** in any standard attacker ordering
  (demonstrated corpus, §1), and practically **> ~1e15 (2^50)**
  given five funded years, two public-prize years, and GPU rates
  (§2). Equivalently: unconditional guessing entropy ≳ 42 bits
  proven-style, ≳ 50 bits as a working floor.
- This is a floor on *rank in a human-password ordering*, not on
  nominal length or charset entropy. A 36-character grid-derived
  string has enormous nominal entropy and near-zero guessing rank
  *conditional on knowing the extraction rule* — which is precisely
  the puzzle. Conversely a short but truly random string can clear
  the floor while being unmemorable and unrecoverable from the post.

Caveats, stated plainly: survival is overwhelming evidence, not a
proof of non-membership. Vasek's 21/884 undrained wallets show
sweepers miss some (typically low-value or researcher) wallets [1];
a sweeper who found this key and chose to wait, or the author
sweeping his own wallet, cannot be excluded by argument. But the
balance (~0.025 BTC at funding, 0.0202076 BTC now) was always worth
taking, the owner demonstrably retained control at two spends years
apart, and ~2 years of public puzzle attention added targeted
searchers on top of ambient sweepers. Tier A membership is as close
to excluded as a non-enumeration argument gets; Tier B nearly so.

## 4. What can still be alive (Tier C)

Only passphrase shapes whose rank is high *unconditionally* but low
*conditional on puzzle material*:

1. **Puzzle-structured passphrase**: grid/token-derived string
   (grey-map extract, mask-frame `******9vw04…9vw04` shape, skip-
   cipher output) hashed brainwallet-style — the agent-025 hybrid,
   still the only coherent brainwallet reading. Such a string is in
   no corpus because it did not exist as a string before the puzzle
   was constructed; sweepers cannot have precomputed it, and its
   conditional entropy given the right extraction rule is ~0.
2. **Genuinely high-entropy memorised secret**: ≥5 random words
   (7776^5 = 2^64.6), ≥12 random alphanumeric (62^12 = 2^71.5), a
   long idiosyncratic sentence with exact punctuation. Alive, but
   then the post cannot contain "everything for the private key"
   unless the grid encodes it — which collapses back to case 1 or
   to direct scalar encoding.
3. **Salted/stretched variants** (WarpWallet-style scrypt, double
   SHA256 with a twist): double-SHA256 is in the published sets
   (75 addresses [3]) and swept; a real KDF would slow sweepers by
   orders of magnitude [10] but no hint names one, and it would make
   the author's own "rainbow table" hint even less literal.

Note what Tier C excludes: any passphrase the author merely *thought
of* in 2021 in ordinary language. Human-invented phrases are exactly
what 3.9T-candidate corpora eat.

## 5. Implication for the rainbow hint

"Rainbow table" cannot mean *look it up in an existing table*:
there is no published hash target to look up (agent-039 §1,
agent-097 §C), generic SHA-256 rainbow tables only cover short
charset-limited inputs (coverage collapses past ~8–10 chars; 62^8
alone is 2.2e14 candidates), and §§1–2 show the space any existing
table/corpus covers is the space survival already excludes. If the
hint is mechanistic at all, it must mean the solver *builds* the
forward enumeration — dictionary-attack machinery (hashcat mode
28503, Brainflayer-style streaming) pointed at puzzle-derived
candidates, not at human passwords. That is a statement about the
checking tool, not about where candidates come from; candidate
generation remains the grey-map/grid problem. Rainbow-as-metaphor
(brain + table wordplay, agent-038) remains equally consistent with
everything above.

## 6. Why no census was run

The only formal closure not yet executed is agent-039's proposed CI
job (Milk Sad address-list HASH160 membership + known-passphrase
forward check + RockYou). That is a *known* family with a known
expected result (0 hits, by §1), not a genuinely new one, and it
belongs to the coordinator's discretion as bookkeeping, not to this
seat's cap. Spending 20,000 checks re-testing Tier A/B shapes
(common phrases, short brute force, trivial scalars) would re-spend
space that survival + agent-071/073 already close. If the
coordinator wants the membership check run for the record, agent-039
§"How to check in CI later" is still the correct spec (fetch in-job,
pin by hash, counts/hits only, bare `HIT` marker and stop on any
hit, never log a hitting passphrase).

## Verdict

**Coverage argument strengthened, brainwallet-as-lookup dead.**
Certainly swept: everything in demonstrated corpora up to
3.9e12 candidates (2^41.8), all published weak sets (20,397+
addresses), short brute force to ~7 alphanumeric. Almost certainly
swept: breach compilations to ~1e10, rule-mangled commons, 8-char
alphanumeric, 4-word phrases — practical floor ≳2^50 guessing rank.
A surviving brainwallet passphrase must therefore be
puzzle-structured (low conditional entropy given grid/token
material) or genuinely high-entropy (then unrecoverable from the
post unless encoded). Either way, no existing rainbow table or
corpus contains it, and further generic-wordlist effort has
expected value ~0. Candidates checked: 0. Hits: 0. NOT SOLVED.

## Sources

[1] Vasek et al., *The Bitcoin Brain Drain* (FC 2016; ~300B
candidates, 884 wallets, all but 21 drained, minutes–24h):
https://discovery.ucl.ac.uk/id/eprint/10154816/
[2] Vasek & Castellucci, *Measuring the Use and Abuse of Brain
Wallets* (2017; 3.9 trillion candidates, 2,005 wallets):
https://ryanc.org/measuring_the_use_and_abuse_of_brain_wallets.pdf
[3] Milk Sad Update #16, weak brainwallets (20,397 SHA256×1 BTC
addresses, 75 SHA256×2, Feb 2025 5.26 BTC incident, phrutis /
privatekeys.pw / BitcoinTalk pointers):
https://milksad.info/posts/research-update-16/
[4] Weak-key honeypot / sweeper bots claiming within seconds:
https://www.weex.com/news/detail/bitcoin-poorly-generated-keys-exposed-106-million-to-thieves-fpxulox6kh3yqxb6wyfypq4e
[5] rockyou.txt 14,344,392 lines; RockYou2021 8,459,060,239;
RockYou2024 9,948,575,739 entries:
https://hackerdna.com/blog/rockyou-txt
[6] RockYou2024 usable fraction ~1–1.5B of 9.9B:
https://pasqualepillitteri.it/en/news/9935/rockyou2024-ten-billion-passwords-analysis
[7] Hashcat modes 28501–28506, Bitcoin WIF private key
(P2PKH/P2WPKH/P2SH, compressed/uncompressed; 28503 = P2WPKH
compressed):
https://raw.githubusercontent.com/dijitalxyz/Mindmap/main/hashcat/Hashcat.pdf
[8] Brainflayer 130,000 passphrases/s, 560M per $1 (DEF CON 23,
2015):
https://www.coindesk.com/markets/2015/08/13/new-cracking-tool-exposes-major-flaw-in-bitcoin-brainwallets
[9] Custom hashcat brainwallet module, 7.6M/s on rented RTX 3080s
(2024 puzzle crack):
https://talksintel.ai/cybersecurity/conferences/defcon-33-usa-2025/one-bitcoin-heist-custom-hashcat-module/
[10] GPU brainwallet tools tens of millions/s; scrypt variants tens/s:
https://forgotwalletpassword.com/brain-wallet-password-recovery

Repo-internal: `PUZZLE.md`, `HINTS.md`, agents 025, 038, 039, 071,
073, 091, 097, 100; `agents/ROSTER2.md` batch 17.
