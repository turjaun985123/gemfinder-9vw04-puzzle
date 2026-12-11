"""Agent 145 (batch 15): letter-conditioned digit arcs vs two nulls.

Statistics only. No candidates, no oracle, nothing key-shaped.

Question: letter P (cycle phase 17) pairs only with digits {0,1,6,7,8}
(5 distinct in 20 occurrences; every other letter has 8-10). Is the
whole 26-letter arc profile extreme under (A) permutation of the 525
digits across fixed letter positions (preserves digit marginals,
destroys all sequential structure), and (B) step-shuffle surrogates
(preserve the exact multiset of 524 mod-10 steps, hence +1 suppression
and step-0 absence, destroy step order / gap clock / lag structure)?
If both nulls price min-distinct<=5 below ~1%, the arc is not emergent
from marginals or from the step multiset; a phase-specific mechanism
(or a fluke at that price) remains. If (B) is much larger than (A),
emergence from the step process is plausible.

Pre-registered cap: 8000 + 8000 = 16000 simulated sequences <= 20000,
truncated=0. Deterministic seeds. Prints counts/statistics only.
Not run locally by its author (workspace law: CI is the judge); the
asserts pin the census to agent-005 / this seat's reading of
data/grid.txt, so a CI failure there means extraction changed.
"""
import math
import os
import random
import sys

CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
REPS = 8000            # per null; 2*REPS = 16000 <= cap 20000
CAP = 20000

# popcount and minimal covering-arc width for every 10-bit digit mask
POP = [bin(m).count("1") for m in range(1024)]
ARCW = []
for _m in range(1024):
    if _m == 1023:
        ARCW.append(10)
        continue
    best = cur = 0
    for _k in range(20):
        if not (_m >> (_k % 10)) & 1:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    ARCW.append(10 - best)
COS = [math.cos(2 * math.pi * d / 10) for d in range(10)]
SIN = [math.sin(2 * math.pi * d / 10) for d in range(10)]


def load_digits():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    pairs = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                for i in range(0, 50, 2):
                    pairs.append((line[i], int(line[i + 1])))
    assert len(pairs) == 525, "pair count"
    assert all(pairs[i][0] == CYCLE[i % 26] for i in range(525)), "cycle"
    return [d for _letter, d in pairs]


def profile(digits):
    """Arc-profile metrics for one digit sequence over fixed phases."""
    counts = [[0] * 10 for _ in range(26)]
    masks = [0] * 26
    for i, d in enumerate(digits):
        ph = i % 26
        counts[ph][d] += 1
        masks[ph] |= 1 << d
    distinct = [POP[m] for m in masks]
    srt = sorted(distinct)
    min_arc = 10
    max_best5 = max_best6 = max_pair = 0
    max_chi2 = 0.0
    max_r = 0.0
    n_width_le8 = 0
    for ph in range(26):
        c = counts[ph]
        n = 21 if ph < 5 else 20
        w = ARCW[masks[ph]]
        min_arc = min(min_arc, w)
        if w <= 8:
            n_width_le8 += 1
        ext = c + c[:5]
        run5 = sum(ext[:5])
        best5 = run5
        for s in range(1, 10):
            run5 += ext[s + 4] - ext[s - 1]
            if run5 > best5:
                best5 = run5
        run6 = sum(ext[:6])
        best6 = run6
        for s in range(1, 10):
            run6 += ext[s + 5] - ext[s - 1]
            if run6 > best6:
                best6 = run6
        max_best5 = max(max_best5, best5)
        max_best6 = max(max_best6, best6)
        max_pair = max(max_pair, max(c))
        chi2 = 10.0 * sum(x * x for x in c) / n - n
        max_chi2 = max(max_chi2, chi2)
        vx = sum(c[d] * COS[d] for d in range(10)) / n
        vy = sum(c[d] * SIN[d] for d in range(10)) / n
        max_r = max(max_r, math.hypot(vx, vy))
    return {
        "min_distinct": srt[0],
        "second_min_distinct": srt[1],
        "sum_distinct": sum(distinct),
        "n_le5": sum(1 for x in distinct if x <= 5),
        "n_le6": sum(1 for x in distinct if x <= 6),
        "phase17_distinct": distinct[17],
        "min_arc_width": min_arc,
        "n_width_le8": n_width_le8,
        "max_best5": max_best5,
        "max_best6": max_best6,
        "max_pair": max_pair,
        "max_chi2": max_chi2,
        "max_circ_r": max_r,
    }


def census(digits):
    counts = {letter: [0] * 10 for letter in CYCLE}
    for i, d in enumerate(digits):
        counts[CYCLE[i % 26]][d] += 1
    print("census phase letter n distinct missing arc_width best5 best6 "
          "max_pair chi2 mean circ_r")
    for ph, letter in enumerate(CYCLE):
        c = counts[letter]
        n = sum(c)
        mask = sum(1 << d for d in range(10) if c[d])
        missing = "".join(str(d) for d in range(10) if not c[d]) or "-"
        ext = c + c[:5]
        best5 = max(sum(ext[s:s + 5]) for s in range(10))
        best6 = max(sum(ext[s:s + 6]) for s in range(10))
        chi2 = 10.0 * sum(x * x for x in c) / n - n
        mean = sum(d * c[d] for d in range(10)) / n
        vx = sum(c[d] * COS[d] for d in range(10)) / n
        vy = sum(c[d] * SIN[d] for d in range(10)) / n
        print("census {} {} {} {} {} {} {} {} {} {:.1f} {:.2f} {:.3f}".format(
            ph, letter, n, POP[mask], missing, ARCW[mask], best5, best6,
            max(c), chi2, mean, math.hypot(vx, vy)))


# Tail events, thresholds = real values (fixed before running).
EVENTS = [
    ("min_distinct_le5", lambda p: p["min_distinct"] <= 5),
    ("min_distinct_le6", lambda p: p["min_distinct"] <= 6),
    ("gap_min_le5_second_ge8",
     lambda p: p["min_distinct"] <= 5 and p["second_min_distinct"] >= 8),
    ("phase17_distinct_le5", lambda p: p["phase17_distinct"] <= 5),
    ("sum_distinct_le221", lambda p: p["sum_distinct"] <= 221),
    ("min_arc_width_le6", lambda p: p["min_arc_width"] <= 6),
    ("n_width_le8_ge6", lambda p: p["n_width_le8"] >= 6),
    ("max_best5_ge17", lambda p: p["max_best5"] >= 17),
    ("max_best6_ge20", lambda p: p["max_best6"] >= 20),
    ("max_pair_ge7", lambda p: p["max_pair"] >= 7),
    ("max_chi2_ge28", lambda p: p["max_chi2"] >= 28.0),
    ("max_circ_r_ge0585", lambda p: p["max_circ_r"] >= 0.585),
]


def run_null(name, make_sequence, rng):
    tally = {event: 0 for event, _fn in EVENTS}
    sums = {}
    for _rep in range(REPS):
        prof = profile(make_sequence(rng))
        for event, fn in EVENTS:
            if fn(prof):
                tally[event] += 1
        for key in ("min_distinct", "sum_distinct", "max_best5",
                    "max_best6", "n_width_le8"):
            sums[key] = sums.get(key, 0) + prof[key]
    for event, _fn in EVENTS:
        print("null={} event={} count={} reps={} rate={:.5f}".format(
            name, event, tally[event], REPS, tally[event] / REPS))
    for key in sorted(sums):
        print("null={} mean_{}={:.3f}".format(name, key, sums[key] / REPS))


def main():
    digits = load_digits()
    real = profile(digits)
    # Pin the census (agent-005 + this seat). Failure = extraction drift.
    assert real["min_distinct"] == 5 and real["phase17_distinct"] == 5
    assert real["second_min_distinct"] == 8
    assert real["sum_distinct"] == 221
    assert real["min_arc_width"] == 6 and real["n_width_le8"] == 6
    assert real["max_best5"] == 17 and real["max_best6"] == 20
    assert real["max_pair"] == 7
    assert abs(real["max_chi2"] - 28.0) < 0.01
    lag26_eq = sum(1 for i in range(525 - 26) if digits[i] == digits[i + 26])
    assert lag26_eq == 10, "lag26 equality"
    print("real " + " ".join("{}={}".format(k, real[k]) for k in sorted(real)))
    print("real lag26_equality={} of {}".format(lag26_eq, 525 - 26))
    census(digits)

    assert 2 * REPS <= CAP
    rng_a = random.Random(145001)

    def permuted(rng):
        seq = digits[:]
        rng.shuffle(seq)
        return seq

    run_null("permutation", permuted, rng_a)

    steps = [(digits[i + 1] - digits[i]) % 10 for i in range(524)]
    assert steps.count(0) == 0 and steps.count(1) == 6
    rng_b = random.Random(145002)

    def step_shuffled(rng):
        shuffled = steps[:]
        rng.shuffle(shuffled)
        seq = [digits[0]]
        for step in shuffled:
            seq.append((seq[-1] + step) % 10)
        return seq

    run_null("step_shuffle", step_shuffled, rng_b)
    print("total simulated={} cap={} truncated=0 checked=0 hits=0".format(
        2 * REPS, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
