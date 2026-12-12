#!/usr/bin/env python3
"""Agent 256 (batch 26): hint-generation simulation, puzzle-first.

Question: if this puzzle were puzzle-first solvable (author designed
a fixed intended extraction, derived/funded the key from it, and
knows the exact solve path), what hints would that author give over
26 posts / ~2 years, and how does the observed hint set compare?

Observed profile (HINTS.md, asserted by keyword below): 7 named
themes all present -- rainbow, Shanks/BSGS, mirror, grey-map,
spelling, Brian/no-software, grind -- with ZERO parameter-bearing
hints (no hash/charset for a rainbow table, no interval for BSGS,
no mirror axis, no grey-map start/order example, no spelling
target, no grind bound) and >=2 standing contradictions (Brian vs
BSGS/rainbow/grind; '0 as is in the WIF' vs Base58; 36-char mask vs
51/52-char WIF).

Controls: repo sources/ contains ONLY this author's posts (27/27
gemfinderofx-*.md, counted and printed below); there is no
other-puzzle hint set in the repo to use as an empirical control.
Controls are therefore SYNTHETIC author archetypes, labelled as
such, with judgement emission probabilities frozen here before the
CI run. The simulation propagates those judgements; it does not
convert them into measurements. Hints were known when the numbers
were frozen, so this is structured judgement + sensitivity, not a
blind prediction.

Two layers:
  1. Per-hint likelihood ratios LR = P(observed form | P-solvable)
     / P(observed form | N), N = operational null (flawed-fixed +
     improvising/metering, seat 249's partition). 'Observed form'
     includes the zero-parameter / contradiction features, not just
     theme presence. Hints are cluster-correlated (compute:
     rainbow/Shanks/grind; extraction: mirror/grey-map; meta:
     spelling/Brian), so the headline total applies a correlation
     discount; the undiscounted sum is printed too.
  2. Archetype hint-set simulation: P_open (solvable, hints meant
     to converge), P_metering (solvable, author deliberately
     withholds parameters), N_flawed, N_improv, silent_control
     (minimal-hint other-puzzle archetype). Each replicate draws a
     hint profile (themes present, parameters given, contradiction
     pairs standing) and is scored against the observed profile.

Pre-registered verdict rule (fixed before CI):
  discounted log10 LR >= +1  -> hints support puzzle-first solvable
  discounted log10 LR <= -1  -> hints strain puzzle-first solvable
  otherwise                  -> hints favour one side weakly /
                                do not discriminate decisively
Archetype profile-close rates are reported as a coherence check on
layer 1, with the metering-share sensitivity printed; they do not
override the layer-1 rule.

Cap: 8,000 judgement-error draws + 5 archetypes x 2,000 hint sets
= 18,000 sims <= 20,000, asserted. Oracle checks: 0. Hits: 0 by
design. No candidate is constructed, checked, or printed.

Usage (CI): python tools/ci/check_256_puz.py
"""

import math
import random
import statistics
from pathlib import Path

CAP = 20000
JUDGEMENT_DRAWS = 8000
ARCH_REPS = 2000
DISCOUNT = 0.6            # headline correlation discount (seat 249 used 0.5)
DISCOUNT_GRID = (0.5, 0.6, 0.75, 1.0)

# --- layer 1: per-hint LR table (frozen judgement probabilities) ----------
# (hint, cluster, p_observed_form_given_P, p_observed_form_given_N)
HINTS = [
    # Repeated + escalated to explicit 'rainbow table' + chain diagram,
    # yet no hash, charset, or chain parameter in ~2 years, and first
    # phrased as dislike. A solvable author whose path needs a rainbow
    # table must eventually say what is hashed, or the hint cannot
    # converge; a theme/metering author repeats the meme for free.
    ("rainbow", "compute", 0.25, 0.45),
    # BSGS named 'very important' with no interval, bound, or partial
    # scalar -- the one parameter BSGS cannot run without -- in a
    # puzzle also claimed to need no software.
    ("shanks_bsgs", "compute", 0.10, 0.35),
    # 'Look in the mirror': cheap, testable, exactly the vague-but-
    # actionable pointer a solvable author gives for a reversal step;
    # also an easy vague hint under N. Weakly P.
    ("mirror", "extraction", 0.40, 0.30),
    # Volunteered semantic correction ('not shift instructions -- a
    # map... which characters to take, and in what order'): the most
    # mechanism-bearing hint. Favours fixed intent; N keeps real mass
    # via flawed-fixed. Capped: very late, image-only, no example.
    ("grey_map", "extraction", 0.35, 0.18),
    # 'The spelling is incorrect on purpose': a solvable author flags
    # deliberate anomalies so solvers treat them as signal; under N it
    # is also a convenient standing excuse for errors. Weakly P.
    ("spelling", "meta", 0.35, 0.25),
    # 'Just your Brian', no software -- while also hinting rainbow
    # table, BSGS, and grind. A solvable author can hold at most one
    # of {by-eye path, compute path} literally; N improvises both.
    ("brian_no_software", "meta", 0.12, 0.40),
    # 'Grind' with no search-space bound. A solvable brute-force step
    # needs a bound to be fair/finite; unbounded grind is metering
    # language under N.
    ("grind", "compute", 0.20, 0.40),
]

# --- layer 2: synthetic author archetypes (controls) ----------------------
# theme order matches HINTS. param_p = P(parameter given | theme present).
# contra_p = P(each of 3 named contradiction pairs ends up standing).
ARCHETYPES = [
    # name, theme_probs, param_p, contra_p
    ("P_open",     [0.80, 0.50, 0.60, 0.70, 0.50, 0.40, 0.50], 0.55, 0.15),
    ("P_metering", [0.85, 0.55, 0.60, 0.65, 0.50, 0.45, 0.60], 0.08, 0.25),
    ("N_flawed",   [0.70, 0.40, 0.50, 0.60, 0.40, 0.45, 0.50], 0.15, 0.45),
    ("N_improv",   [0.75, 0.45, 0.45, 0.30, 0.35, 0.50, 0.55], 0.03, 0.60),
    ("silent_control", [0.05] * 7, 0.10, 0.05),
]
# Composite weights: P = metering share m (sensitivity printed);
# N = flawed 0.625 / improv 0.375 (seat 191 ~50/~30 within N).
N_FLAWED_W = 0.625
METERING_GRID = (0.0, 0.3, 0.5, 0.8)


def profile_close(themes, params, contras):
    """Observed-profile match: >=6/7 themes, 0 parameters, >=2 contras."""
    return themes >= 6 and params == 0 and contras >= 2


def main():
    root = Path(__file__).resolve().parents[2]

    # Ground the observed profile in the repo artefact.
    hints_text = (root / "HINTS.md").read_text(encoding="utf-8").lower()
    for kw in ("rainbow", "shanks", "mirror", "grey", "spelling",
               "brian", "grind"):
        assert kw in hints_text, "observed theme missing from HINTS.md"
    source_files = sorted((root / "sources").glob("*.md"))
    own_files = [p for p in source_files
                 if p.name.startswith("gemfinderofx-")]
    print("agent-256 hint-generation simulation (puzzle-first)")
    print("sources_md=%d gemfinderofx_md=%d other_puzzle_controls=%d"
          % (len(source_files), len(own_files),
             len(source_files) - len(own_files)))
    print("observed themes=7/7 parameters=0 contradictions>=2 "
          "posts=26 records=31")

    planned = JUDGEMENT_DRAWS + len(ARCHETYPES) * ARCH_REPS
    assert planned <= CAP, "pre-registered cap exceeded"
    print("planned_sims=%d cap=%d truncated=0" % (planned, CAP))

    # Layer 1: per-hint LR.
    log_lrs = []
    clusters = {}
    for name, cluster, p_p, p_n in HINTS:
        assert 0.0 < p_p < 1.0 and 0.0 < p_n < 1.0
        llr = math.log10(p_p / p_n)
        log_lrs.append(llr)
        clusters[cluster] = clusters.get(cluster, 0.0) + llr
        print("hint=%s cluster=%s p_P=%.2f p_N=%.2f log10LR=%+.3f"
              % (name, cluster, p_p, p_n, llr))
    total = sum(log_lrs)
    for cluster in sorted(clusters):
        print("cluster=%s log10LR=%+.3f" % (cluster, clusters[cluster]))
    print("log10LR_total_undiscounted=%+.3f" % total)
    for d in DISCOUNT_GRID:
        print("log10LR_discount_%.2f=%+.3f" % (d, d * total))
    headline = DISCOUNT * total
    print("log10LR_headline_discount_%.2f=%+.3f LR=%.2f"
          % (DISCOUNT, headline, 10 ** headline))

    # Judgement-error propagation: per-hint sd 0.20 log10, shared
    # author-model bias sd 0.10 (errors correlate within hypothesis).
    rng = random.Random(256000)
    totals = []
    for _ in range(JUDGEMENT_DRAWS):
        bias = rng.gauss(0.0, 0.10)
        drawn = sum(llr + bias + rng.gauss(0.0, 0.20) for llr in log_lrs)
        totals.append(DISCOUNT * drawn)
    totals.sort()
    p_pos = sum(1 for t in totals if t > 0) / JUDGEMENT_DRAWS
    p_strain = sum(1 for t in totals if t <= -1.0) / JUDGEMENT_DRAWS
    p_support = sum(1 for t in totals if t >= 1.0) / JUDGEMENT_DRAWS
    print("judgement_draws=%d median=%+.3f p10=%+.3f p90=%+.3f "
          "P_LR_favours_P=%.3f P_strain_le_-1=%.3f P_support_ge_+1=%.3f"
          % (JUDGEMENT_DRAWS, statistics.median(totals),
             totals[JUDGEMENT_DRAWS // 10],
             totals[9 * JUDGEMENT_DRAWS // 10],
             p_pos, p_strain, p_support))

    # Layer 2: archetype hint-set simulation.
    close_rates = {}
    for idx, (name, theme_probs, param_p, contra_p) in \
            enumerate(ARCHETYPES):
        rng = random.Random(256100 + idx * 100003)
        themes_seen, params_seen, contras_seen = [], [], []
        close = 0
        themes6_noparams = 0
        for _ in range(ARCH_REPS):
            themes = params = 0
            for tp in theme_probs:
                if rng.random() < tp:
                    themes += 1
                    if rng.random() < param_p:
                        params += 1
            contras = sum(1 for _ in range(3)
                          if rng.random() < contra_p)
            themes_seen.append(themes)
            params_seen.append(params)
            contras_seen.append(contras)
            close += 1 if profile_close(themes, params, contras) else 0
            themes6_noparams += 1 if (themes >= 6
                                      and params == 0) else 0
        close_rates[name] = close / ARCH_REPS
        print("archetype=%s reps=%d mean_themes=%.2f mean_params=%.2f "
              "mean_contradictions=%.2f rate_themes6_noparams=%.4f "
              "rate_profile_close=%.4f"
              % (name, ARCH_REPS, statistics.fmean(themes_seen),
                 statistics.fmean(params_seen),
                 statistics.fmean(contras_seen),
                 themes6_noparams / ARCH_REPS, close_rates[name]))

    # Composite profile-close LR under metering-share sensitivity.
    n_close = (N_FLAWED_W * close_rates["N_flawed"]
               + (1 - N_FLAWED_W) * close_rates["N_improv"])
    print("composite_N_profile_close=%.4f" % n_close)
    for m in METERING_GRID:
        p_close = ((1 - m) * close_rates["P_open"]
                   + m * close_rates["P_metering"])
        ratio = (p_close / n_close) if n_close > 0 else float("nan")
        print("metering_share=%.1f composite_P_profile_close=%.4f "
              "profile_LR_P_over_N=%.3f" % (m, p_close, ratio))

    if headline >= 1.0:
        verdict = "hints SUPPORT puzzle-first solvable"
    elif headline <= -1.0:
        verdict = "hints STRAIN puzzle-first solvable"
    elif headline < 0:
        verdict = ("hints favour N weakly; puzzle-first solvable "
                   "strained but not decisively")
    else:
        verdict = ("hints favour P weakly; not decisive support")
    print("verdict_rule: discounted log10LR >=+1 support, <=-1 strain")
    print("verdict=%s" % verdict)
    print("sims_done=%d cap=%d truncated=0 oracle_checks=0 hits=0"
          % (planned, CAP))


if __name__ == "__main__":
    main()
