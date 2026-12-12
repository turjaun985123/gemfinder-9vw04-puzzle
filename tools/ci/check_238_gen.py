#!/usr/bin/env python3
"""Seat 238, batch 24: no-equal-lag generative models, head-to-head.

Question: if every candidate mechanism is forced to satisfy the hard
digit constraint (no equal digits at lags 1-3), which mechanism family
-- rejection, shuffle-bag, or Markov -- also reproduces the held-out
structure of the real 525-digit stream, and which are rejected on
structure they were not fitted/built to match?

This is a joint re-test, not a rerun of batch 15: seats 142-144 tested
each family separately with different variants/metrics/replicates.
Here all six variants share one metric suite, one replicate count,
one stream length, and the same hard lag-1..3 constraint, so the
families are directly comparable. The length-7 repeat-pair count and
max lag-29 equality run from agent-194 section 3 are included as
held-out metrics. Agent-188's distance-based rejection shape is one
variant. Per agent-194 this is provenance only: no seed search, no
oracle candidates, no key material.

Models (all length 525, all ban a digit equal to any of previous 3):
  rejection_k3        uniform among digits not in previous 3
                      (sequential form of whole-stream rejection,
                      agent-142 label-symmetry argument)
  rejection_dist2     uniform among digits not in previous 3 with
                      linear |d - prev| >= 2 (agent-188 code shape;
                      the 9->0 wrap is allowed, breaking +1/-1)
  shuffle_bag10_rej   blocks are permutations of 0..9, reshuffled
                      until block+boundary lag-1..3 ban holds;
                      final block truncated to the 5 digits needed
  shuffle_bag25_greedy 21 row-sized blocks; bag = 2 copies of each
                      digit + 1 extra copy of 5 uniformly chosen
                      digits; draw a remaining copy uniformly among
                      copies not in previous 3; dead end restarts
                      the block (restarts counted)
  markov_step_ban     iid mod-10 steps fitted to the real step
                      histogram (alpha=0.5), renormalised over steps
                      whose digit is not in previous 3
  markov_order1_ban   order-1 digit transition matrix fitted to the
                      real stream (alpha=0.5), renormalised over
                      digits not in previous 3

Circularity discipline: lag1/lag2/lag3 are 0 by construction in every
model (sanity only). Step metrics (plus1/minus1/share34) are fitted
for the two Markov models (sanity only there) and are core evidence
only for the four unfitted models. Core held-out metrics for every
model: lag4/9/10/19/26/28/29 equality counts, marginal range,
repeat-gap mean / gap-9-10 count / max gap, mean distinct digits in
sliding 10-windows, P-phase (index 17 mod 26) distinct count,
min distinct over all 26 letter phases, length-7 repeat-pair count,
max run of consecutive lag-29 equalities.

Pre-registered reading (agent-238.md): a model survives iff it has 0
core extreme flags (real percentile <=0.005 or >=0.995 in its sim
distribution); 1-2 core flags = borderline/inconclusive (correlated
metrics, uncorrected multiplicity); >=3 = rejected as sole mechanism.
Survival identifies nothing and authorises no seed search (194).

Cap: 6 models x 2000 replicates = 12,000 simulated streams <= 20,000.
Counts/statistics only: simulated streams are summarised in memory
and never printed; candidates_checked=0, hits=0 by construction.
Deterministic seeds 238001..238006. Stdlib only. Not run locally by
its author (workspace law: CI is the judge).
"""
import os
import random
import sys
from collections import Counter
from operator import eq

N = 525
REPS = 2000
CAP = 20000
MODELS = ("rejection_k3", "rejection_dist2", "shuffle_bag10_rej",
          "shuffle_bag25_greedy", "markov_step_ban", "markov_order1_ban")
FITTED = {"markov_step_ban", "markov_order1_ban"}
assert REPS * len(MODELS) <= CAP, "pre-registered cap exceeded"

LAGS = (1, 2, 3, 4, 9, 10, 19, 26, 28, 29)
METRICS = tuple("lag%d" % lag for lag in LAGS) + (
    "plus1", "minus1", "share34", "marginal_range",
    "gap_mean", "gap_9_10", "gap_max", "win10_distinct",
    "p_distinct", "min_phase_distinct", "len7_pairs", "lag29_run")
BASE_CORE = ("lag4", "lag9", "lag10", "lag19", "lag26", "lag28",
             "lag29", "marginal_range", "gap_mean", "gap_9_10",
             "gap_max", "win10_distinct", "p_distinct",
             "min_phase_distinct", "len7_pairs", "lag29_run")
STEP_METRICS = ("plus1", "minus1", "share34")


class Truncated(Exception):
    """A generator exceeded its attempt/restart budget for one stream."""


def load_digits():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "grid.txt")
    digits = []
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    for row in rows:
        digits.extend(int(row[i]) for i in range(1, 50, 2))
    assert len(digits) == N, "digit count"
    return bytes(digits)


def metrics(d):
    """Fingerprint of one 525-digit stream (bytes of ints 0..9)."""
    out = {}
    for lag in LAGS:
        out["lag%d" % lag] = sum(map(eq, d[lag:], d[:-lag]))
    steps = Counter((d[i] - d[i - 1]) % 10 for i in range(1, N))
    out["plus1"] = steps[1]
    out["minus1"] = steps[9]
    out["share34"] = steps[3] + steps[4] + steps[6] + steps[7]
    counts = Counter(d)
    out["marginal_range"] = max(counts.values()) - min(
        counts.get(k, 0) for k in range(10))
    last = [-1] * 10
    gaps = []
    for i, v in enumerate(d):
        if last[v] >= 0:
            gaps.append(i - last[v])
        last[v] = i
    out["gap_mean"] = sum(gaps) / len(gaps)
    out["gap_9_10"] = sum(1 for g in gaps if g in (9, 10))
    out["gap_max"] = max(gaps)
    win = Counter(d[:10])
    distinct_sum = len(win)
    for i in range(10, N):
        win[d[i]] += 1
        win[d[i - 10]] -= 1
        if win[d[i - 10]] == 0:
            del win[d[i - 10]]
        distinct_sum += len(win)
    out["win10_distinct"] = distinct_sum / (N - 9)
    phases = [set() for _ in range(26)]
    for i, v in enumerate(d):
        phases[i % 26].add(v)
    out["p_distinct"] = len(phases[17])
    out["min_phase_distinct"] = min(len(s) for s in phases)
    seen = Counter()
    pairs = 0
    for i in range(N - 6):
        key = d[i:i + 7]
        pairs += seen[key]
        seen[key] += 1
    out["len7_pairs"] = pairs
    run = best = 0
    for i in range(29, N):
        run = run + 1 if d[i] == d[i - 29] else 0
        if run > best:
            best = run
    out["lag29_run"] = best
    return out


# --- generators: each returns (bytes, attempts_or_restarts) ---

def gen_rejection(rng, dist2):
    out = bytearray()
    while len(out) < N:
        prev3 = out[-3:]
        if dist2 and out:
            allowed = [v for v in range(10)
                       if v not in prev3 and abs(v - out[-1]) >= 2]
        else:
            allowed = [v for v in range(10) if v not in prev3]
        out.append(rng.choice(allowed))
    return bytes(out), 0


def gen_bag10(rng):
    out = bytearray()
    attempts = 0
    while len(out) < N:
        while True:
            attempts += 1
            if attempts > 100000:
                raise Truncated()
            perm = list(range(10))
            rng.shuffle(perm)
            tail = list(out[-3:])
            combined = tail + perm
            ok = all(combined[i] != combined[i - lag]
                     for i in range(len(tail), len(combined))
                     for lag in (1, 2, 3) if i - lag >= 0)
            if ok:
                break
        out.extend(perm[:N - len(out)])
    return bytes(out), attempts


def gen_bag25(rng):
    out = bytearray()
    restarts = 0
    while len(out) < N:
        for _ in range(1000):
            extras = set(rng.sample(range(10), 5))
            bag = [v for v in range(10)
                   for _ in range(2 + (1 if v in extras else 0))]
            block = bytearray()
            while len(block) < 25:
                prev3 = (out + block)[-3:]
                allowed = [v for v in bag if v not in prev3]
                if not allowed:
                    break
                v = rng.choice(allowed)
                bag.remove(v)
                block.append(v)
            if len(block) == 25:
                out.extend(block)
                break
            restarts += 1
        else:
            raise Truncated()
    return bytes(out), restarts


def gen_markov_step(rng, step_weights):
    out = bytearray([rng.randrange(10)])
    while len(out) < N:
        prev3 = out[-3:]
        steps = [s for s in range(10) if (out[-1] + s) % 10 not in prev3]
        weights = [step_weights[s] for s in steps]
        out.append((out[-1] + rng.choices(steps, weights)[0]) % 10)
    return bytes(out), 0


def gen_markov_order1(rng, trans_weights):
    out = bytearray([rng.randrange(10)])
    while len(out) < N:
        prev3 = out[-3:]
        allowed = [v for v in range(10) if v not in prev3]
        weights = [trans_weights[out[-1]][v] for v in allowed]
        out.append(rng.choices(allowed, weights)[0])
    return bytes(out), 0


def main():
    real = load_digits()
    real_m = metrics(real)
    # Anchors pinning extraction to agent-150/194 published counts.
    assert real_m["lag1"] == real_m["lag2"] == real_m["lag3"] == 0
    assert real_m["plus1"] == 6 and real_m["minus1"] == 28
    assert real_m["share34"] == 328
    assert (real_m["lag9"], real_m["lag10"], real_m["lag19"],
            real_m["lag28"], real_m["lag29"]) == (89, 92, 99, 104, 105)
    assert real_m["p_distinct"] == 5
    for name in METRICS:
        print("real metric=%s value_x100=%d"
              % (name, round(100 * real_m[name])))

    step_counts = Counter((real[i] - real[i - 1]) % 10
                          for i in range(1, N))
    step_weights = [step_counts[s] + 0.5 for s in range(10)]
    trans = [[0.5] * 10 for _ in range(10)]
    for i in range(1, N):
        trans[real[i - 1]][real[i]] += 1.0

    generators = {
        "rejection_k3": lambda rng: gen_rejection(rng, False),
        "rejection_dist2": lambda rng: gen_rejection(rng, True),
        "shuffle_bag10_rej": gen_bag10,
        "shuffle_bag25_greedy": gen_bag25,
        "markov_step_ban": lambda rng: gen_markov_step(rng, step_weights),
        "markov_order1_ban": lambda rng: gen_markov_order1(rng, trans),
    }

    total_streams = 0
    total_truncated = 0
    for idx, model in enumerate(MODELS):
        rng = random.Random(238001 + idx)
        below = Counter()
        equal = Counter()
        sums = Counter()
        done = truncated = work = 0
        for _ in range(REPS):
            try:
                stream, used = generators[model](rng)
            except Truncated:
                truncated += 1
                continue
            work += used
            assert len(stream) == N
            m = metrics(stream)
            # Hard constraint must hold by construction in every model.
            assert m["lag1"] == m["lag2"] == m["lag3"] == 0, model
            done += 1
            for name in METRICS:
                sums[name] += m[name]
                if m[name] < real_m[name]:
                    below[name] += 1
                elif m[name] == real_m[name]:
                    equal[name] += 1
        total_streams += done
        total_truncated += truncated
        core = BASE_CORE + (() if model in FITTED else STEP_METRICS)
        core_extreme = []
        sanity_extreme = []
        for name in METRICS:
            pct = (below[name] + 0.5 * equal[name]) / done if done else 0.0
            extreme = bool(done) and (pct <= 0.005 or pct >= 0.995)
            if extreme and name in core:
                core_extreme.append(name)
            elif extreme:
                sanity_extreme.append(name)
            print("model=%s metric=%s real_x100=%d sim_mean_x100=%d "
                  "below=%d equal=%d reps=%d extreme=%d core=%d"
                  % (model, name, round(100 * real_m[name]),
                     round(100 * sums[name] / done) if done else 0,
                     below[name], equal[name], done,
                     1 if extreme else 0, 1 if name in core else 0))
        if truncated:
            verdict = "inconclusive_truncated"
        elif len(core_extreme) == 0:
            verdict = "survives"
        elif len(core_extreme) <= 2:
            verdict = "borderline"
        else:
            verdict = "rejected_as_sole_mechanism"
        print("summary model=%s streams=%d truncated=%d work_count=%d "
              "core_extreme_count=%d core_extreme=%s "
              "sanity_extreme_count=%d sanity_extreme=%s verdict=%s"
              % (model, done, truncated, work, len(core_extreme),
                 ",".join(core_extreme) or "none",
                 len(sanity_extreme),
                 ",".join(sanity_extreme) or "none", verdict))
    print("candidates_checked=0 hits=0 streams=%d truncated=%d cap=%d"
          % (total_streams, total_truncated, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
