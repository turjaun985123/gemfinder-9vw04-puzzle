# Agent 258 — Wallet biography: reusing an old wallet vs a fresh puzzle wallet

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Simulation only:
`tools/ci/check_258_puz.py`, 4 author models × 4,000 replicates =
16,000 draws ≤ 20,000 cap (asserted in-script), plus deterministic
analytic likelihood ratios. **Not run locally** (workspace law); every
number below is recorded biography, hand-derived analytic expectation,
or a pre-registered reading rule for the CI output. Sources:
`PUZZLE.md`, `data/puzzle.json`, agent-087 (4-tx history), agent-189
(generation routes), agent-249 (synthesis this seat feeds).

## Verdict up front

**The author reused an old wallet; he did not create a fresh puzzle
wallet — but the honest price is a likelihood ratio of order 10¹, not
10³.** A wallet created fresh for the 2024-12-21 post is falsified
deterministically: the address was funded 2021-01-05, 1,446 days
earlier. The only live fresh hypothesis is the steelman — a
purpose-built puzzle wallet created by Jan 2021 and held ~4 years for
a future puzzle. Against that, the observed biography (early spend +
top-up, receive-reuse + inferred self-change, non-round amounts, a
round 420,000-sat trim 23 days before the post landing 20,760 sats
above the advertised 0.02 BTC in 2 UTXOs) carries an analytic mixture
LR of **≈10.5× for reuse-old** (range 6.4×–30.8× as the prior weight
on a sloppy, savings-using fresh author varies 0.5→0.1; §4). The
naive product of per-observable LRs is ≈36× and a disciplined-fresh-only
comparison gives >1,000×; both overstate, because one latent author
trait — "uses the prize address as ordinary savings" — explains the
whole biography at once under the fresh hypothesis. That trait's
prior weight, not any single observable, is what the evidence is
actually pricing.

Crucially, biography discriminates **segregation intent**, not secret
origin (§6): it moves key-first-vs-puzzle-first by only a small
factor, consistent with agent-249's modest E1 block. Do not spend
candidate cap on the back of this seat.

## 1. The biography (address-first)

Address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` (P2WPKH,
compressed pubkey exposed by the spends). Recorded history
(`PUZZLE.md`; tx3 and the amount chain via agent-087's snippet record,
not yet in `PUZZLE.md`):

| Date | Event | Amount |
|---|---|---|
| 2021-01-05 | funded | 2,547,616 sats (non-round) |
| 2021-10-20 | spend 1 (288 d later), pubkey exposed | −2,032,356 sats |
| 2021-11-03 | receive-reuse top-up, 14 d after spend 1 | +1,928,356 sats (non-round; surviving UTXO A) |
| 2024-11-28 | spend 2 after 1,135 d dormancy; round payout | −420,000 sats; change 92,404 sats inferred back to same address (UTXO B) |
| 2024-12-21 | puzzle post, 23 d after spend 2 | balance 2,020,760 sats = 2,000,000 + 20,760 (1.038% excess), 2 UTXOs, unmoved since |

Caveats carried through the pricing: self-change is arithmetic
inference conditional on the 4-tx record being complete (agent-087
§2); co-spends, counterparties, funding sources, fees, RBF, output
ordering and signatures are **not archived**. No raw transaction was
fetched by this seat.

## 2. Observables, grouped into blocks

Correlated observables are grouped so they are not counted several
times — the standard failure mode of biography arguments:

- **B1 early use**: a spend within the funding year *and* a later
  receive. A segregated prize wallet has no reason for either.
- **B2 single-address handling**: receive-reuse after a spend *and*
  inferred self-change. Default HD behaviour is the opposite (fresh
  receive, fresh change); this block mostly identifies wallet
  handling, and only secondarily age.
- **B3 non-round amounts**: funding and top-up both non-round in sats
  (residues 47,616 and 28,356 mod 100,000). A purpose-funded prize is
  naturally a round BTC amount; a fiat-denominated purchase is the
  fresh-side escape hatch, priced in §3.
- **B4 prize trim**: a round payout ≤60 d before the post, final
  balance a *small* excess over the advertised round prize, split
  across ≥2 UTXOs. This is the signature of adjusting a pre-existing
  balance down to prize size rather than funding a prize exactly.
  Note the trim left the 1,928,356-sat UTXO untouched and spent the
  older residue — manual coin selection or accident, either way not
  a fresh-wallet funding pattern.
- **B5 dormancy**: >1,000-day gap before the last pre-post spend.
  Included deliberately as a block that favours the *fresh* side: a
  held prize wallet is dormant by design, a savings wallet only
  sometimes. Any pricing omitting B5 is advocacy, not analysis.

Non-discriminating observables, excluded: P2WPKH/compressed format
(era-typical under both), generic pubkey with no vanity pattern,
survival un-swept since 2021 (discriminates weak-vs-strong secret,
not old-vs-fresh), the ~$2,000 prize size, and "been in Bitcoin for
many years" in the post (weakly consistent with both, and author
statements have a documented falsehood rate — agent-189 §3).

## 3. Models simulated

All probabilities are conditional on the address existing, funded by
2021-01-05, and posted as the prize in 2024 — so address age itself
is not double-counted against the steelman fresh hypothesis (it has
already done its deterministic work against fresh-2024). Block-match
probabilities are **judgement inputs, not measured base rates**; the
simulation propagates them with a per-replicate latent author trait
(sloppiness / single-address habit, shifting B1–B4 together) and
±0.05 uniform jitter, so within-author correlation is represented
rather than assumed away.

| Model | B1 | B2 | B3 | B4 | B5 | Reading |
|---|---|---|---|---|---|---|
| `old_single` | .35 | .45 | .85 | .30 | .40 | Old savings, single-key/imported-WIF handling |
| `old_hd` | .35 | .05 | .85 | .20 | .40 | Old savings, default HD handling |
| `fresh_disc` | .02 | .05 | .25 | .05 | .90 | Purpose wallet, segregated, held for puzzle |
| `fresh_sloppy` | .20 | .30 | .60 | .15 | .50 | Purpose wallet, but used as savings meanwhile |

Cell rationale, briefly: B1 for old is only .35 because many savings
addresses sit untouched — the observed early spend + top-up is
informative precisely because it is not automatic. B3 for
`fresh_disc` is .25, not ~0, because a 2021 author funding a prize
by buying a fiat amount of BTC lands non-round. B4 for old is .30
because a reusing author might instead top up, sweep the excess
elsewhere, or post the unadjusted balance; the observed trim-to-just-
above-round is one of several reuse endings. `fresh_sloppy` is the
load-bearing steelman: an author who built a puzzle wallet in 2021
but then treated it as savings for four years. Its prior weight `w`
in the fresh mixture is the single most important unknown in this
seat, so it is swept, not fixed.

## 4. Price (analytic; CI Monte Carlo to confirm the mechanics)

Joint all-five-block match probabilities from the table:
`old_single` 0.016065, `old_hd` 0.00119, `fresh_disc` 0.00001125,
`fresh_sloppy` 0.0027. With old = 50/50 single/HD (joint 0.0086275):

| Fresh mixture | Fresh joint | LR reuse-old : fresh |
|---|---|---|
| w_sloppy = 0.1 | 0.000280 | **30.8×** |
| w_sloppy = 0.3 | 0.000818 | **10.5×** |
| w_sloppy = 0.5 | 0.001356 | **6.4×** |

Per-block LRs at w = 0.3 (old mixture vs fresh mixture): B1 4.7×,
B2 2.0×, B3 2.4×, B4 3.1×, B5 0.51×. Their naive product is ≈36×,
overstating the joint mixture LR by ≈3.4× — the correlation price.
Quoting the product, or comparing against `fresh_disc` alone
(LR > 700× even after the old-side HD mixture), would be the
overconfidence agent-249's discount exists to prevent.

Pre-registered reading of the CI Monte Carlo: it validates mechanics,
not the judgement inputs. Expected pattern — joint-match rate ordered
`old_single` > `fresh_sloppy` > `old_hd` > `fresh_disc`, score≥4
rates in the same order, and AUC(old mixture vs fresh mixture)
materially above 0.5 but well below the `old_single`-vs-`fresh_disc`
AUC. If CI contradicts the ordering, the script's latent-trait
implementation is wrong and this seat's numbers are void until fixed;
the analytic table stands or falls with §3's judgement cells either
way. No CI number may be quoted as a measured base rate.

Sensitivity honesty: the LR is roughly inversely proportional to
`w_sloppy` and to B1/B4 under `fresh_sloppy`. A reader who believes
a 2021 puzzle-builder would almost certainly segregate the prize
(w ≈ 0.05) gets LR ≈ 60×; a reader who thinks most authors would
raid the wallet (w ≈ 0.7) gets ≈ 4.5×. The biography cannot settle
that prior — only the discriminators in §5 can shrink it.

## 5. Observables that would discriminate further, priced

Ranked by expected discrimination per unit cost. All require the raw
transactions (agent-087's outstanding fetch) or the author; none was
available to this seat, and none is a candidate grind.

1. **Change/co-spend structure of spend 1 and spend 2** (inputs,
   outputs, change address/script). Confirmed single-input +
   self-change on both cements single-address handling and kills
   `old_hd` and disciplined-HD-fresh jointly; a co-spend with other
   addresses proves an actively used multi-address wallet (reuse-old
   near-certain, LR ≫ 10× on this observable alone); fresh-address
   change revives HD handling and weakens B2's inference chain.
   Highest value: it also settles the ECDSA nonce-reuse check
   (agent-087 §5) in the same fetch.
2. **Destination of the 420,000-sat trim payout.** A self-transfer to
   another author address (later co-spent with known author funds,
   or itself dormant) reads as prize-size adjustment of savings; an
   external payment (exchange deposit, merchant) reads as ordinary
   spending that coincidentally preceded the post — weakening B4,
   the second-strongest block.
3. **Funding sources of tx1/tx3.** Exchange-withdrawal batching vs
   consolidation from an older author wallet distinguishes "bought
   and parked" (fresh-compatible) from "moved within savings"
   (reuse-old). Tx3's source additionally tests whether the top-up
   was the author re-funding his own exposed address.
4. **Software fingerprint consistency** (version, locktime, RBF
   signalling, fee-rate style, output ordering) across 2021 and
   2024 spends. Same fingerprint supports one long-held setup;
   different fingerprints support re-import of a kept WIF in 2024 —
   still reuse-old, but it would date the *grid-building* key
   handling and slightly favour retrofit construction.
5. **Author, one question** (agent-189 §5.1): did the key/token exist
   before the 2024 grid, or was the wallet made for the puzzle?
   Decisive if answered plainly; author statements to date do not
   justify pricing an answer at face value without corroboration.

## 6. What this does and does not imply for solving

Wallet age and secret origin are different axes:

|  | Random / HD secret | Structured passphrase secret |
|---|---|---|
| **Reused old wallet** (favoured here) | Key-first retrofit: grid encodes a pre-existing WIF; token post-hoc | Brainwallet-as-savings from ≤2021; grid encodes passphrase; token may be designed-in |
| **Fresh purpose wallet** (disfavoured) | Segregated random key, grid still retrofitted in 2024 | Puzzle-first: token/mask literal by construction |

Biography loads almost entirely on the rows. It therefore supports
agent-249's E1 direction (key-first over puzzle-first) only through
the row–column correlation one is willing to assume — a factor of
~2–4, not the headline ~10×. Practical consequences: (a) post-text-
derived passphrase families tied to 2024 wording remain doubly
disfavoured (secret predates the post under every surviving cell);
(b) the extraction target is either a full pre-existing WIF or a
pre-2021 passphrase frame, exactly agent-189's fork — this seat does
not narrow it further; (c) `9vw04` as post-hoc selection from, or
invention around, an existing key gains plausibility, but the
designed-in reading survives in the brainwallet-as-savings cell.

## 7. Limits

Judgement probabilities, not population base rates — there is no
reference class of "2021 puzzle wallets" to measure. Self-change and
tx3 rest on a snippet record, not archived raw transactions; if the
4-tx record is incomplete, B2 and B4 both weaken and the LR falls
toward the low end of the range. The models condition on the author
posting this address, so selection effects (authors whose old wallet
balance was nowhere near a round prize presumably do not post it) are
only partially captured by B4's modest old-side probability.

## Verdict

**NOT SOLVED; biography priced.** Fresh-2024 is falsified by the
2021 funding. Against the steelman fresh-2021 purpose wallet,
reuse of an old savings wallet is favoured by **LR ≈ 10.5×**
(6.4×–30.8× across the sloppy-author prior), driven by early use
(B1) and the prize trim (B4), partially offset by dormancy (B5),
with naive independence overstating the case ≈3.4×. The cheapest
decisive next observable is the raw spend transactions'
change/co-spend structure (§5.1, already owed from agent-087) —
archive bookkeeping for the coordinator, not a grind, and not this
seat's to fetch.
