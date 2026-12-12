#!/usr/bin/env python3
"""Agent 267 (batch 27): author-pattern / metering-vs-flawed LR.

Public sources only; no author contact; no candidate constructed,
checked, or printed. Oracle checks: 0. Hits: 0 by design.

Question: given (a) no other catalogued GemfinderOfX puzzle and no
solved one to calibrate within-author, and (b) external solved/flawed
comparator hint styles, what is LR(metering-solvable / flawed) for
the observed 26-post hint behaviour in HINTS.md?

Metering (M): author knows a fixed recoverable path and deliberately
withholds parameters to prolong the hunt; hints are true pointers.
Flawed (F): flawed-fixed / improvising author, no recoverable fixed
extraction as intended; hints are theme/confabulation, contradictions
stand. F is a subset of seat 249/259's N; M is a subset of fixed-
solvable. This seat decomposes that contrast; it is NOT new evidence
to multiply into seat 259 (same hints, re-partitioned).

Comparator coding (hand-picked, selection-biased, used only to define
"bounded metering", never as a base rate):
  Hunting Time (solved): finite 12 clues, weekly then accelerated,
    labelled FINAL CLUE, entropy accounting, solution published.
  Genesis (solved): hints sold in OP_RETURN for eight weeks --
    explicit, time-bounded metering schedule.
  Movie Enigma (solved): extraction rules parameterised up front
    (34 frames, 10 intruders, 24 words) despite a checksum flaw.
  Hidden in Plain Sight (flawed, closed unsolved): parameter-ish
    hints, one corrected (+1 -> -1), author eased it, admitted
    first-time/brute-force design error, closed in ~3 months.

Feature probabilities below are frozen judgement, propagated with
error; the script does not convert judgement into measurement.
Verdict rule fixed before CI: discounted log10 LR(M/F) <= -1 ->
flawed strongly favoured; -1 < x < 0 -> flawed favoured, metering
not excluded; x >= 0 -> metering at least as likely.
Cap: 8,000 judgement-error draws <= 20,000, asserted.
Usage (CI): python tools/ci/check_267_pub.py
"""

import math
import random
from pathlib import Path

# (feature, p(feature|M), p(feature|F))
FEATURES = [
    ("no_other_catalogued_or_solved_author_puzzle", 0.70, 0.85),
    ("no_finite_schedule_inventory_or_endpoint_2yr", 0.25, 0.65),
    ("zero_parameters_for_named_compute_mechanisms", 0.55, 0.75),
    ("contradictions_hedged_not_corrected", 0.30, 0.60),
    ("mechanism_bearing_corrections_grey_mirror_spelling", 0.45, 0.35),
    ("persistence_100pct_rebrand_endorsed_directory", 0.60, 0.45),
    ("closeness_claims_without_method_or_step", 0.40, 0.55),
]
DISCOUNTS = (0.5, 0.6, 0.75, 1.0)
HEADLINE = 0.6
DRAWS = 8000
assert DRAWS <= 20000


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    hints = (root / "HINTS.md").read_text(encoding="utf-8")
    for needle in ("rainbows", "Daniel shanks", "mirror", "grey numbers",
                   "so so close", "100% possible"):
        assert needle.lower() in hints.lower(), needle
    sources = sorted((root / "sources").glob("gemfinderofx-*.md"))
    print(f"author source files in repo: {len(sources)} (all 9vw04)")

    logs = []
    for name, pm, pf in FEATURES:
        assert 0.0 < pm < 1.0 and 0.0 < pf < 1.0
        lr = math.log10(pm / pf)
        logs.append(lr)
        print(f"{name}: pM={pm:.2f} pF={pf:.2f} log10LR={lr:+.4f}")
    raw = sum(logs)
    print(f"raw log10 LR(M/F) = {raw:+.4f}")
    for d in DISCOUNTS:
        print(f"discount {d:.2f}: log10LR={raw*d:+.4f} LR={10**(raw*d):.3f}")
    headline = raw * HEADLINE
    lr = 10 ** headline
    print(f"headline LR(M/F) = {lr:.3f}  (F favoured {1/lr:.1f}:1)")
    print(f"equal-prior posterior P(M|M or F) = {lr/(1+lr):.3f}")

    rng = random.Random(267)
    draws = []
    for _ in range(DRAWS):
        shared = rng.gauss(0.0, 0.10)
        total = sum(x + rng.gauss(0.0, 0.18) for x in logs) + shared
        draws.append(total * HEADLINE)
    draws.sort()
    def q(p):
        return draws[min(DRAWS - 1, int(p * DRAWS))]
    print(f"judgement-error draws={DRAWS} median={q(0.5):+.3f} "
          f"p10={q(0.10):+.3f} p90={q(0.90):+.3f}")
    print(f"P(log10LR>0)={sum(x > 0 for x in draws)/DRAWS:.3f} "
          f"P(log10LR<=-1)={sum(x <= -1 for x in draws)/DRAWS:.3f}")

    # Illustrative only: seat 259 masses P=5.5 / N=88.1, assuming half
    # of P is metering and half of N is flawed-fixed. Assumptions, not
    # findings; do not fold back into 259.
    prior_odds = (5.5 / 2) / (88.1 / 2)
    print(f"illustrative prior odds M:F from 259 halves = {prior_odds:.4f}; "
          f"posterior odds = {prior_odds*lr:.4f}")

    if headline <= -1:
        verdict = "FLAWED STRONGLY FAVOURED"
    elif headline < 0:
        verdict = "FLAWED FAVOURED, METERING NOT EXCLUDED"
    else:
        verdict = "METERING AT LEAST AS LIKELY"
    print(f"VERDICT: {verdict}")
    print("oracle candidates checked: 0; hits: 0; NOT SOLVED")


if __name__ == "__main__":
    main()
