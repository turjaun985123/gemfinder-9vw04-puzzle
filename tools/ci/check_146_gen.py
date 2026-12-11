"""Seat 146: human-typing / manual-generation fingerprint simulation.

Statistics only. No oracle candidates are generated or checked
(checked=0, hits=0 by construction); simulated digit streams are
summarised in memory and never printed. Pre-registered cap: at most
20,000 simulated sequences; this script runs 6 models x 1,000
replicates = 6,000 sequences of length 525, truncated=0.

Models (fixed before running; see experiments/batch-15/agent-146.md
for the literature basis and predictions):
  human_soft        repetition penalty + counting (+1) bonus +
                    adjacency bonus + low/high side-switch bonus +
                    cycling (recency) weight + mild centre preference
  human_edited      human_soft + hard ban on previous 3 digits
                    (a human who checks/edits, not raw typing)
  numpad_walk       transition weight exp(-1.2 * key distance) on a
                    PC numpad layout, repetition penalty
  phone_walk        same kernel on a phone keypad layout
  toprow_walk       same kernel on the 1-2-...-9-0 top row, plus a
                    left/right hand-alternation bonus
  numpad_far_edited anti-adjacency (king-neighbour keys nearly banned)
                    + hard ban on previous 3 digits; post-hoc control

Output: real fingerprint, deterministic keyboard-neighbour step
censuses, and per model/metric the sim mean and the percentile of the
real value in the sim distribution. Counts/statistics only.
"""
import math
import os
import random
from collections import Counter

REPS = 1000
LENGTH = 525
CAP = 20000
MODELS = ("human_soft", "human_edited", "numpad_walk", "phone_walk",
          "toprow_walk", "numpad_far_edited")
assert REPS * len(MODELS) <= CAP, "pre-registered cap exceeded"


def load_digits():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "grid.txt")
    digits = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            assert len(line) == 50, "grid row shape"
            digits.extend(int(ch) for ch in line[1::2])
    assert len(digits) == LENGTH, "digit count"
    return digits


def metrics(seq):
    steps_mod = Counter((seq[i + 1] - seq[i]) % 10
                        for i in range(len(seq) - 1))
    counts = Counter(seq)
    chi2 = sum((counts.get(d, 0) - LENGTH / 10.0) ** 2
               / (LENGTH / 10.0) for d in range(10))
    trigrams = Counter(tuple(seq[i:i + 3]) for i in range(len(seq) - 2))
    return {
        "lag1_eq": sum(1 for i in range(len(seq) - 1)
                       if seq[i] == seq[i + 1]),
        "lag2_eq": sum(1 for i in range(len(seq) - 2)
                       if seq[i] == seq[i + 2]),
        "lag3_eq": sum(1 for i in range(len(seq) - 3)
                       if seq[i] == seq[i + 3]),
        "plus1_mod": steps_mod.get(1, 0),
        "minus1_mod": steps_mod.get(9, 0),
        "pm34_share": (steps_mod.get(3, 0) + steps_mod.get(7, 0)
                       + steps_mod.get(4, 0) + steps_mod.get(6, 0))
                      / float(len(seq) - 1),
        "step5": steps_mod.get(5, 0),
        "mean_abs_step": sum(abs(seq[i + 1] - seq[i])
                             for i in range(len(seq) - 1))
                         / float(len(seq) - 1),
        "count_range": max(counts.get(d, 0) for d in range(10))
                       - min(counts.get(d, 0) for d in range(10)),
        "marginal_chi2": chi2,
        "max_trigram": max(trigrams.values()),
        "distinct_5grams": len(set(tuple(seq[i:i + 5])
                                   for i in range(len(seq) - 4))),
    }


# --- keyboard layouts: digit -> (x, y) ---
NUMPAD = {7: (0, 2), 8: (1, 2), 9: (2, 2), 4: (0, 1), 5: (1, 1),
          6: (2, 1), 1: (0, 0), 2: (1, 0), 3: (2, 0), 0: (0.5, -1)}
PHONE = {1: (0, 2), 2: (1, 2), 3: (2, 2), 4: (0, 1), 5: (1, 1),
         6: (2, 1), 7: (0, 0), 8: (1, 0), 9: (2, 0), 0: (1, -1)}
TOPROW = {d: ((d if d else 10), 0) for d in range(10)}


def neighbour_census(layout):
    """Ordered king-neighbour pairs by signed step (geometry only)."""
    census = Counter()
    for a in range(10):
        for b in range(10):
            if a == b:
                continue
            dx = abs(layout[a][0] - layout[b][0])
            dy = abs(layout[a][1] - layout[b][1])
            if dx <= 1 and dy <= 1:
                census[b - a] += 1
    return census


def pick(rng, weights):
    total = sum(weights)
    assert total > 0, "empty transition weights"
    r = rng.random() * total
    acc = 0.0
    for d, w in enumerate(weights):
        acc += w
        if r < acc:
            return d
    return 9


def gen_human(rng, edited):
    seq = [rng.randrange(10)]
    last_seen = {seq[0]: 0}
    for i in range(1, LENGTH):
        prev = seq[-1]
        weights = []
        for d in range(10):
            if edited and d in seq[-3:]:
                weights.append(0.0)
                continue
            w = 1.0
            if d == prev:
                w *= 0.12                      # repetition avoidance
            if prev < 9 and d == prev + 1:
                w *= 1.9                       # counting intrusion
            elif prev == 9 and d == 0:
                w *= 1.2                       # weak wrap counting
            elif abs(d - prev) == 1:
                w *= 1.35                      # adjacent-pair tendency
            if (prev < 5) != (d < 5):
                w *= 1.45                      # side-switching
            gap = i - last_seen[d] if d in last_seen else 12
            w *= 0.75 + 0.06 * min(gap, 12)    # cycling / gambler
            w *= 1.0 + 0.25 * math.exp(-((d - 4.5) ** 2) / 8.0)
            weights.append(w)                  # mild centre preference
        nxt = pick(rng, weights)
        seq.append(nxt)
        last_seen[nxt] = i
    return seq


def gen_walk(rng, layout, hand_bonus=False):
    # Static per-previous-digit transition weights.
    table = []
    for prev in range(10):
        weights = []
        for d in range(10):
            dx = layout[d][0] - layout[prev][0]
            dy = layout[d][1] - layout[prev][1]
            w = math.exp(-1.2 * math.hypot(dx, dy))
            if d == prev:
                w *= 0.2
            if hand_bonus and (1 <= prev <= 5) != (1 <= d <= 5):
                w *= 1.6                       # hand alternation
            weights.append(w)
        table.append(weights)
    seq = [rng.randrange(10)]
    for _ in range(1, LENGTH):
        seq.append(pick(rng, table[seq[-1]]))
    return seq


def gen_far(rng):
    seq = [rng.randrange(10)]
    for _ in range(1, LENGTH):
        prev = seq[-1]
        weights = []
        for d in range(10):
            if d in seq[-3:]:
                weights.append(0.0)
                continue
            dx = abs(NUMPAD[d][0] - NUMPAD[prev][0])
            dy = abs(NUMPAD[d][1] - NUMPAD[prev][1])
            weights.append(0.05 if (dx <= 1 and dy <= 1) else 1.0)
        seq.append(pick(rng, weights))
    return seq


def generate(model, rng):
    if model == "human_soft":
        return gen_human(rng, edited=False)
    if model == "human_edited":
        return gen_human(rng, edited=True)
    if model == "numpad_walk":
        return gen_walk(rng, NUMPAD)
    if model == "phone_walk":
        return gen_walk(rng, PHONE)
    if model == "toprow_walk":
        return gen_walk(rng, TOPROW, hand_bonus=True)
    if model == "numpad_far_edited":
        return gen_far(rng)
    raise ValueError("unknown model")


def main():
    real = load_digits()
    real_m = metrics(real)
    # Pin the extraction to the established fingerprint (agents
    # 004/045/076); a failure here means parsing changed.
    assert real_m["lag1_eq"] == 0, "lag1 fingerprint"
    assert real_m["lag2_eq"] == 0, "lag2 fingerprint"
    assert real_m["lag3_eq"] == 0, "lag3 fingerprint"
    assert real_m["plus1_mod"] == 6, "plus1 fingerprint"
    assert real_m["minus1_mod"] == 28, "minus1 fingerprint"
    print("real " + " ".join(
        "{}={:.4g}".format(k, real_m[k]) for k in sorted(real_m)))
    for name, layout in (("numpad", NUMPAD), ("phone", PHONE),
                         ("toprow", TOPROW)):
        census = neighbour_census(layout)
        print("neighbours_{} ".format(name) + " ".join(
            "step{:+d}={}".format(s, census[s]) for s in sorted(census)))
    total_seqs = 0
    for idx, model in enumerate(MODELS):
        rng = random.Random(146000 + idx)
        sim = {k: [] for k in real_m}
        for _ in range(REPS):
            m = metrics(generate(model, rng))
            total_seqs += 1
            for k in sim:
                sim[k].append(m[k])
        for k in sorted(real_m):
            vals = sim[k]
            pct = sum(1 for v in vals if v <= real_m[k]) / float(REPS)
            flag = " ***" if pct <= 0.005 or pct >= 0.995 else ""
            print("model={} metric={} real={:.4g} sim_mean={:.4g} "
                  "pct_real={:.3f}{}".format(
                      model, k, real_m[k],
                      sum(vals) / float(REPS), pct, flag))
    print("total simulated_sequences={} truncated=0 checked=0 hits=0 "
          "cap={}".format(total_seqs, CAP))


if __name__ == "__main__":
    main()
