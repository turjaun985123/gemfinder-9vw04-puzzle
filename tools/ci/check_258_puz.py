#!/usr/bin/env python3
"""Seat 258, batch 26: wallet biography -- reuse-old vs fresh puzzle wallet.

Question: the prize address was funded 2021-01-05, spent from
2021-10-20, re-funded 2021-11-03, trimmed 2024-11-28, and posted as a
puzzle 2024-12-21 (PUZZLE.md; tx3 via agent-087). How strongly does
that biography discriminate (a) author reusing an old savings wallet
as the prize vs (b) a fresh purpose-built puzzle wallet, which
observables carry the discrimination, and what is the honest price
(likelihood ratio) once author-type mixtures are accounted for?

Method, fixed in agent-258.md before any run:
  * A fresh wallet created for the 2024 post is falsified
    deterministically by the 2021 transactions, so it is not
    simulated. The simulated fresh hypothesis is the steelman: a
    purpose-built puzzle wallet created by 2021-01 and held for a
    future puzzle, in disciplined and sloppy (used-as-savings)
    variants. The old hypothesis is simulated in single-address and
    HD-default handling variants.
  * The observed biography is grouped into 5 blocks (early use,
    single-address handling, non-round amounts, prize trim, long
    dormancy) to avoid counting correlated observables separately.
    Block match probabilities per model are judgement inputs stated
    in agent-258.md, NOT measured base rates; the simulation
    propagates them, with a per-replicate latent author trait
    (sloppiness / single-address habit) inducing within-author
    correlation across blocks, plus uniform jitter on each block
    probability.
  * Headline price is the mixture likelihood ratio: old = 50/50
    single-address/HD, fresh = (1-w) disciplined + w sloppy, for
    w in {0.1, 0.3, 0.5}. The naive product of per-block LRs is
    printed alongside to show how much independence assumptions
    overstate the evidence.

No candidate is constructed, checked, or printed. Counts/rates only.
Cap: 4 models x 4,000 replicates = 16,000 draws <= 20,000.
Deterministic seed 258001. Stdlib only. Not run locally by its author
(workspace law: CI is the judge).
"""
import random
import sys
from datetime import date

CAP = 20000
REPS = 4000

# Observed biography blocks (agent-258.md section 2):
#   B1 early_use      spend in funding year + later receive (top-up)
#   B2 single_address receive-reuse after spend + inferred self-change
#   B3 nonround       funding and top-up amounts non-round in sats
#   B4 prize_trim     round payout <=60d before post, final balance a
#                     small excess over the round prize, >=2 UTXOs
#   B5 dormancy       >1,000-day gap before the last pre-post spend
BLOCKS = ("B1_early_use", "B2_single_address", "B3_nonround",
          "B4_prize_trim", "B5_dormancy")

# Judgement block-match probabilities, conditional on the address
# existing and being funded by 2021-01-05 and on the author posting
# it as the prize in 2024. Rationale per cell: agent-258.md section 3.
BASE = {
    "old_single": (0.35, 0.45, 0.85, 0.30, 0.40),
    "old_hd":     (0.35, 0.05, 0.85, 0.20, 0.40),
    "fresh_disc": (0.02, 0.05, 0.25, 0.05, 0.90),
    "fresh_sloppy": (0.20, 0.30, 0.60, 0.15, 0.50),
}
# Latent-trait slopes: how much a sloppier / more single-address
# author (trait 0..1) shifts each block probability. Same sign on
# B1-B4 induces the correlation that makes one sloppy fresh author
# explain the whole biography at once.
SLOPE = {
    "old_single": (0.20, 0.30, 0.10, 0.10, -0.10),
    "old_hd":     (0.20, 0.04, 0.10, 0.10, -0.10),
    "fresh_disc": (0.04, 0.08, 0.20, 0.06, -0.10),
    "fresh_sloppy": (0.20, 0.30, 0.20, 0.10, -0.20),
}
JITTER = 0.05  # uniform +/- on each block probability, per replicate


def clip(p):
    return min(0.999, max(0.001, p))


def joint_analytic(model):
    out = 1.0
    for p in BASE[model]:
        out *= p
    return out


def simulate(rng, model):
    """Returns (block match counts, joint count, score histogram)."""
    block_counts = [0] * len(BLOCKS)
    joint = 0
    hist = [0] * (len(BLOCKS) + 1)
    for _ in range(REPS):
        trait = rng.random()
        score = 0
        for i in range(len(BLOCKS)):
            p = clip(BASE[model][i]
                     + SLOPE[model][i] * (trait - 0.5)
                     + rng.uniform(-JITTER, JITTER))
            if rng.random() < p:
                block_counts[i] += 1
                score += 1
        hist[score] += 1
        if score == len(BLOCKS):
            joint += 1
    assert sum(hist) == REPS
    assert joint == hist[len(BLOCKS)]
    for c in block_counts:
        assert joint <= c <= REPS
    return block_counts, joint, hist


def auc(hist_a, hist_b):
    """P(score_a > score_b) + 0.5 * P(tie), from histograms."""
    total = sum(hist_a) * sum(hist_b)
    wins = 0.0
    for sa, ca in enumerate(hist_a):
        for sb, cb in enumerate(hist_b):
            if sa > sb:
                wins += ca * cb
            elif sa == sb:
                wins += 0.5 * ca * cb
    return wins / total


def main():
    # --- deterministic biography arithmetic (PUZZLE.md, agent-087) ---
    funded = date(2021, 1, 5)
    spend1 = date(2021, 10, 20)
    topup = date(2021, 11, 3)
    trim = date(2024, 11, 28)
    post = date(2024, 12, 21)
    assert (post - funded).days == 1446
    assert (spend1 - funded).days == 288
    assert (topup - spend1).days == 14
    assert (trim - spend1).days == 1135
    assert (post - trim).days == 23
    # Sats: funding, top-up UTXO, trim payout, surviving UTXOs.
    assert 1928356 + 92404 == 2020760
    assert 2020760 - 2000000 == 20760          # excess over 0.02 BTC
    assert 2547616 % 100000 == 47616           # funding non-round
    assert 1928356 % 100000 == 28356           # top-up non-round
    assert 420000 % 10000 == 0                 # trim payout round
    assert 92404 + 420000 + 2856 == 2547616 - 2032356  # agent-087 chain
    print("biography age_days=%d spend1_after_days=%d topup_after_spend_days=%d"
          " dormancy_days=%d trim_before_post_days=%d excess_sats=%d"
          % ((post - funded).days, (spend1 - funded).days,
             (topup - spend1).days, (trim - spend1).days,
             (post - trim).days, 20760))

    # --- analytic joints and mixture price (hand-checked in md) ---
    joints = {m: joint_analytic(m) for m in BASE}
    assert abs(joints["old_single"] - 0.016065) < 1e-9
    assert abs(joints["old_hd"] - 0.00119) < 1e-9
    assert abs(joints["fresh_disc"] - 0.00001125) < 1e-12
    assert abs(joints["fresh_sloppy"] - 0.0027) < 1e-12
    old_mix = 0.5 * joints["old_single"] + 0.5 * joints["old_hd"]
    for w in (0.1, 0.3, 0.5):
        fresh_mix = (1.0 - w) * joints["fresh_disc"] + w * joints["fresh_sloppy"]
        print("analytic w_sloppy_x10=%d old_mix_joint_x1e6=%d"
              " fresh_mix_joint_x1e6=%d lr_x10=%d"
              % (round(10 * w), round(1e6 * old_mix),
                 round(1e6 * fresh_mix), round(10 * old_mix / fresh_mix)))
    lr_mid = old_mix / (0.7 * joints["fresh_disc"]
                        + 0.3 * joints["fresh_sloppy"])
    assert 9.0 < lr_mid < 12.0, lr_mid

    # Per-block LRs of the mixtures vs their naive product: the gap
    # between the product and the joint LR is the correlation price.
    naive = 1.0
    for i, name in enumerate(BLOCKS):
        p_old = 0.5 * BASE["old_single"][i] + 0.5 * BASE["old_hd"][i]
        p_fresh = 0.7 * BASE["fresh_disc"][i] + 0.3 * BASE["fresh_sloppy"][i]
        naive *= p_old / p_fresh
        print("block_lr %s p_old_x1000=%d p_fresh_x1000=%d lr_x100=%d"
              % (name, round(1000 * p_old), round(1000 * p_fresh),
                 round(100 * p_old / p_fresh)))
    print("naive_block_lr_product_x10=%d joint_mixture_lr_x10=%d"
          " overstatement_x100=%d"
          % (round(10 * naive), round(10 * lr_mid),
             round(100 * naive / lr_mid)))
    assert naive > 2.5 * lr_mid  # independence overstates, by design

    # --- Monte Carlo with latent trait + jitter ---
    rng = random.Random(258001)
    draws = 0
    hists = {}
    for model in ("old_single", "old_hd", "fresh_disc", "fresh_sloppy"):
        draws += REPS
        assert draws <= CAP, "pre-registered cap exceeded"
        block_counts, joint, hist = simulate(rng, model)
        hists[model] = hist
        print("sim %s reps=%d joint_x1e6=%d score_ge4_x1000=%d blocks_x1000=%s"
              % (model, REPS, round(1e6 * joint / REPS),
                 round(1000 * (hist[4] + hist[5]) / REPS),
                 ",".join(str(round(1000 * c / REPS))
                          for c in block_counts)))
    # Pooled old (single+HD) vs pooled fresh at w=0.3, approximated by
    # histogram mixing weights 0.5/0.5 and 0.7/0.3 via scaled counts.
    def mix_hist(h1, h2, w1):
        return [w1 * a + (1.0 - w1) * b for a, b in zip(h1, h2)]

    old_hist = mix_hist(hists["old_single"], hists["old_hd"], 0.5)
    fresh_hist = mix_hist(hists["fresh_disc"], hists["fresh_sloppy"], 0.7)
    print("auc_score old_mix_vs_fresh_mix_x1000=%d"
          " old_single_vs_fresh_disc_x1000=%d"
          " old_single_vs_fresh_sloppy_x1000=%d"
          % (round(1000 * auc(old_hist, fresh_hist)),
             round(1000 * auc(hists["old_single"], hists["fresh_disc"])),
             round(1000 * auc(hists["old_single"],
                              hists["fresh_sloppy"]))))

    print("candidates_checked=0 hits=0 draws=%d cap=%d" % (draws, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
