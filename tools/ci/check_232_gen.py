#!/usr/bin/env python3
"""Agent 232 (batch 24): JS Math.random / V8 xorshift128+ vs fingerprint.

Statistics only. No oracle candidates, no seed/state search against the
grid, no simulated stream or candidate printing. Simulated 525-digit
streams are scored only by fingerprint metrics (counts/means/flags).

Pipelines (all driven by a xorshift128+ core; see agent-232.md):
  A. Plain JS extraction: floor(r*10) under V8 low-52-bit double
     construction, top-53-bit construction, and canonical
     xorshift128+ shifts; Math.round(r*9); r.toString() decimal-digit
     concatenation (Python repr approximation); floor(r*1000) padded
     3-digit chunks.
  B. JS shuffle idioms on digit bags: Fisher-Yates bag-10,
     sort(()=>Math.random()-0.5) bag-10 under insertion sort, binary
     insertion sort, and Python TimSort (approximation of the V8
     TimSort class, not exact V8), sort-comparator bag-20, and
     random-key sort bag-10 (uniform-permutation control).
  C. JS constrained picks: reroll while in previous 3; allowed-list
     filter |d-prev|>=2 (with/without previous-3 ban) and >=3;
     reroll banning prev+1 (asymmetric author-bug shape);
     distance-weighted pick with previous-3 ban.

Pre-registered cap: 18 pipelines x 1000 replicates = 18,000 offers
<= cap 20,000, truncated = 0 (asserted). Stdlib only, deterministic
simulation seeds (not compared to the grid; Math.random itself is
unseedable, so there is no seed space to search).

Usage (CI): python tools/ci/check_232_gen.py [path/to/grid.txt]
"""

import functools
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
CAP = 20000
REPS = 1000
P_PHASE = 17
MASK64 = (1 << 64) - 1
MASK52 = (1 << 52) - 1

METRICS = (
    "count_range", "count0", "count9",
    "plus1_mod", "minus1_mod", "plus1_signed", "minus1_signed",
    "share34_mod", "mean_abs_step",
    "lag_eq_1", "lag_eq_2", "lag_eq_3",
    "lag_eq_9", "lag_eq_10", "lag_eq_19", "lag_eq_28", "lag_eq_29",
    "gap_max", "window10_spread_max", "block_pos9_minus_pos0",
    "p_distinct", "mean_phase_distinct",
)
# Core metrics per agent-150 section 6 (transfer reading; metrics a
# pipeline bans/fixes by construction still print, but agent-232.md
# pre-registers that they earn that pipeline no credit).
CORE = (
    "count_range", "plus1_mod", "minus1_mod", "share34_mod",
    "lag_eq_1", "lag_eq_2", "lag_eq_3", "gap_max",
    "window10_spread_max", "p_distinct",
)


# --- fingerprint -----------------------------------------------------------

def fingerprint(d):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    plus1_signed = 0
    minus1_signed = 0
    abs_total = 0
    for i in range(n - 1):
        s = d[i + 1] - d[i]
        step_mod[s % 10] += 1
        abs_total += abs(s)
        if s == 1:
            plus1_signed += 1
        elif s == -1:
            minus1_signed += 1

    def lag_eq(lag):
        return sum(1 for i in range(n - lag) if d[i] == d[i + lag])

    last = {}
    gap_max = 0
    for i, x in enumerate(d):
        if x in last:
            gap_max = max(gap_max, i - last[x])
        last[x] = i
    window_spread = 0
    for i in range(n - 9):
        wc = [0] * 10
        for x in d[i:i + 10]:
            wc[x] += 1
        window_spread = max(window_spread, max(wc) - min(wc))
    phase_distinct = [len(set(d[ph::26])) for ph in range(26)]
    return {
        "count_range": max(counts) - min(counts),
        "count0": counts[0],
        "count9": counts[9],
        "plus1_mod": step_mod[1],
        "minus1_mod": step_mod[9],
        "plus1_signed": plus1_signed,
        "minus1_signed": minus1_signed,
        "share34_mod": (step_mod[3] + step_mod[4] + step_mod[6]
                        + step_mod[7]) / (n - 1),
        "mean_abs_step": abs_total / (n - 1),
        "lag_eq_1": lag_eq(1),
        "lag_eq_2": lag_eq(2),
        "lag_eq_3": lag_eq(3),
        "lag_eq_9": lag_eq(9),
        "lag_eq_10": lag_eq(10),
        "lag_eq_19": lag_eq(19),
        "lag_eq_28": lag_eq(28),
        "lag_eq_29": lag_eq(29),
        "gap_max": gap_max,
        "window10_spread_max": window_spread,
        "block_pos9_minus_pos0": (statistics.fmean(d[9::10])
                                  - statistics.fmean(d[0::10])),
        "p_distinct": phase_distinct[P_PHASE],
        "mean_phase_distinct": sum(phase_distinct) / 26.0,
        "_counts": counts,
        "_step_mod": step_mod,
    }


# --- xorshift128+ cores ------------------------------------------------------
# V8 form (publicly documented shape; state naming / output timing
# variants are fingerprint-equivalent and agent-232.md says so):
#   s1 = state0; s0 = state1; state0 = s0
#   s1 ^= s1 << 23; s1 ^= s1 >> 17; s1 ^= s0; s1 ^= s0 >> 26
#   state1 = s1; double from low 52 bits of (state0 + state1).
# Canonical xorshift128+ (Vigna shifts 23/18/5, output = s0 + s1
# before the update, top-53-bit double) is the contrast pipeline.

def _splitmix64(state):
    state = (state + 0x9E3779B97F4A7C15) & MASK64
    z = state
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
    return state, z ^ (z >> 31)


class Xorshift128Plus:
    """mode: 'v8_low52' | 'v8_top53' | 'canonical_top53'."""

    def __init__(self, seed, mode="v8_low52"):
        self.mode = mode
        state = seed & MASK64
        state, self.state0 = _splitmix64(state)
        state, self.state1 = _splitmix64(state)
        if self.state0 == 0 and self.state1 == 0:
            self.state1 = 1

    def _next_sum(self):
        if self.mode == "canonical_top53":
            s1 = self.state0
            s0 = self.state1
            result = (s0 + s1) & MASK64
            s1 ^= (s1 << 23) & MASK64
            self.state0 = (s1 ^ s0 ^ (s1 >> 18) ^ (s0 >> 5)) & MASK64
            self.state1 = s0
            return result
        s1 = self.state0
        s0 = self.state1
        self.state0 = s0
        s1 ^= (s1 << 23) & MASK64
        s1 ^= s1 >> 17
        s1 ^= s0
        s1 ^= s0 >> 26
        self.state1 = s1 & MASK64
        return (self.state0 + self.state1) & MASK64

    def random(self):
        """Math.random() analogue: uniform double in [0, 1)."""
        total = self._next_sum()
        if self.mode == "v8_low52":
            return (total & MASK52) / float(1 << 52)
        return (total >> 11) / float(1 << 53)


# --- pipelines ---------------------------------------------------------------
# Each takes an Xorshift128Plus and returns exactly 525 digits.

def _floor10(rng):
    return int(rng.random() * 10)


def pipe_floor10(rng):
    return [_floor10(rng) for _ in range(N_DIGITS)]


def pipe_round9(rng):
    # Math.round(r * 9): JS rounds half up; r in [0,1) so int(x+0.5).
    return [int(rng.random() * 9 + 0.5) for _ in range(N_DIGITS)]


def pipe_tostring_digits(rng):
    # r.toString().slice(2) concatenated. Python repr is also a
    # shortest round-trip decimal; exponent-form thresholds differ
    # from JS, so this is a class approximation (agent-232.md).
    out = []
    while len(out) < N_DIGITS:
        text = repr(rng.random())
        if "e" in text or "E" in text:
            mantissa = text.lower().split("e")[0]
            digits = [int(ch) for ch in mantissa if ch.isdigit()]
        elif text.startswith("0."):
            digits = [int(ch) for ch in text[2:] if ch.isdigit()]
        else:
            digits = [int(ch) for ch in text if ch.isdigit()]
        out.extend(digits)
    return out[:N_DIGITS]


def pipe_floor1000_pad3(rng):
    out = []
    while len(out) < N_DIGITS:
        v = int(rng.random() * 1000)
        out.extend((v // 100, (v // 10) % 10, v % 10))
    return out[:N_DIGITS]


def _bag_stream(rng, bag, shuffle):
    out = []
    while len(out) < N_DIGITS:
        block = list(bag)
        shuffle(rng, block)
        out.extend(block)
    return out[:N_DIGITS]


def _fisher_yates(rng, a):
    for i in range(len(a) - 1, 0, -1):
        j = int(rng.random() * (i + 1))
        a[i], a[j] = a[j], a[i]


def _sort_cmp_insertion(rng, a):
    # arr.sort(() => Math.random() - 0.5) under linear insertion sort
    # (small-array engine class). Comparator re-rolled every call.
    for i in range(1, len(a)):
        j = i
        while j > 0 and rng.random() < 0.5:
            a[j], a[j - 1] = a[j - 1], a[j]
            j -= 1


def _sort_cmp_binary_insertion(rng, a):
    # Same comparator under binary insertion sort (TimSort minrun
    # class for length-10 arrays). Comparator re-rolled every call.
    for i in range(1, len(a)):
        key = a[i]
        lo, hi = 0, i
        while lo < hi:
            mid = (lo + hi) // 2
            if rng.random() < 0.5:  # cmp(a[mid], key) < 0
                lo = mid + 1
            else:
                hi = mid
        del a[i]
        a.insert(lo, key)


def _sort_cmp_timsort(rng, a):
    # Python TimSort with a random comparator: approximation of the
    # V8 TimSort class, NOT exact V8 (run detection / galloping /
    # minrun details differ). Comparator re-rolled every call.
    def cmp(_x, _y):
        return -1 if rng.random() < 0.5 else 1
    a[:] = sorted(a, key=functools.cmp_to_key(cmp))


def _random_key_sort(rng, a):
    keyed = [(rng.random(), x) for x in a]
    keyed.sort(key=lambda pair: pair[0])
    a[:] = [x for _k, x in keyed]


def pipe_fisher_yates_bag10(rng):
    return _bag_stream(rng, range(10), _fisher_yates)


def pipe_sort_cmp_insertion_bag10(rng):
    return _bag_stream(rng, range(10), _sort_cmp_insertion)


def pipe_sort_cmp_binary_insertion_bag10(rng):
    return _bag_stream(rng, range(10), _sort_cmp_binary_insertion)


def pipe_sort_cmp_timsort_bag10(rng):
    return _bag_stream(rng, range(10), _sort_cmp_timsort)


def pipe_sort_cmp_insertion_bag20(rng):
    return _bag_stream(rng, list(range(10)) * 2, _sort_cmp_insertion)


def pipe_random_key_sort_bag10(rng):
    return _bag_stream(rng, range(10), _random_key_sort)


def pipe_reroll_prev3(rng):
    out = []
    while len(out) < N_DIGITS:
        d = _floor10(rng)
        if d not in out[-3:]:
            out.append(d)
    return out


def _allowed_pick(rng, out, min_dist, ban_prev3):
    if not out:
        return _floor10(rng)
    prev = out[-1]
    allowed = [d for d in range(10)
               if abs(d - prev) >= min_dist
               and not (ban_prev3 and d in out[-3:])]
    return allowed[int(rng.random() * len(allowed))]


def pipe_allowed_dist_ge2_prev3(rng):
    out = []
    while len(out) < N_DIGITS:
        out.append(_allowed_pick(rng, out, 2, True))
    return out


def pipe_allowed_dist_ge3_prev3(rng):
    out = []
    while len(out) < N_DIGITS:
        out.append(_allowed_pick(rng, out, 3, True))
    return out


def pipe_allowed_dist_ge2_prev_only(rng):
    out = []
    while len(out) < N_DIGITS:
        out.append(_allowed_pick(rng, out, 2, False))
    return out


def pipe_reroll_ban_prev_plus1_prev23(rng):
    # Asymmetric author-bug shape: ban prev and prev+1 (forgetting
    # prev-1), plus equality with prev-2 / prev-3. Mod-10 prev+1, so
    # the 9->0 wrap is banned too.
    out = []
    while len(out) < N_DIGITS:
        d = _floor10(rng)
        if out and d in (out[-1], (out[-1] + 1) % 10):
            continue
        if len(out) >= 2 and d == out[-2]:
            continue
        if len(out) >= 3 and d == out[-3]:
            continue
        out.append(d)
    return out


def pipe_distance_weighted_prev3(rng):
    # Roulette pick with weight = |d - prev|, previous-3 banned.
    out = [_floor10(rng)]
    while len(out) < N_DIGITS:
        prev = out[-1]
        weights = [0 if d in out[-3:] else abs(d - prev)
                   for d in range(10)]
        total = sum(weights)
        r = rng.random() * total
        acc = 0
        chosen = 9
        for d in range(10):
            acc += weights[d]
            if r < acc:
                chosen = d
                break
        out.append(chosen)
    return out


# (name, core mode, pipeline function)
PIPELINES = (
    ("v8_floor10", "v8_low52", pipe_floor10),
    ("v8_top53_floor10", "v8_top53", pipe_floor10),
    ("canonical128plus_floor10", "canonical_top53", pipe_floor10),
    ("v8_round9", "v8_low52", pipe_round9),
    ("v8_tostring_digits", "v8_low52", pipe_tostring_digits),
    ("v8_floor1000_pad3", "v8_low52", pipe_floor1000_pad3),
    ("fisher_yates_bag10", "v8_low52", pipe_fisher_yates_bag10),
    ("sort_cmp_insertion_bag10", "v8_low52",
     pipe_sort_cmp_insertion_bag10),
    ("sort_cmp_binary_insertion_bag10", "v8_low52",
     pipe_sort_cmp_binary_insertion_bag10),
    ("sort_cmp_timsort_bag10", "v8_low52", pipe_sort_cmp_timsort_bag10),
    ("sort_cmp_insertion_bag20", "v8_low52",
     pipe_sort_cmp_insertion_bag20),
    ("random_key_sort_bag10", "v8_low52", pipe_random_key_sort_bag10),
    ("reroll_prev3", "v8_low52", pipe_reroll_prev3),
    ("allowed_dist_ge2_prev3", "v8_low52", pipe_allowed_dist_ge2_prev3),
    ("allowed_dist_ge3_prev3", "v8_low52", pipe_allowed_dist_ge3_prev3),
    ("allowed_dist_ge2_prev_only", "v8_low52",
     pipe_allowed_dist_ge2_prev_only),
    ("reroll_ban_prev_plus1_prev23", "v8_low52",
     pipe_reroll_ban_prev_plus1_prev23),
    ("distance_weighted_prev3", "v8_low52",
     pipe_distance_weighted_prev3),
)


def score_pipeline(name, streams, real_fp):
    samples = {m: [] for m in METRICS}
    joint_lag = 0
    joint_f2f3 = 0
    joint_p = 0
    for d in streams:
        fp = fingerprint(d)
        for m in METRICS:
            samples[m].append(fp[m])
        lag_ok = (fp["lag_eq_1"] == 0 and fp["lag_eq_2"] == 0
                  and fp["lag_eq_3"] == 0)
        f2f3_ok = (lag_ok
                   and fp["plus1_mod"] <= real_fp["plus1_mod"]
                   and fp["share34_mod"] >= real_fp["share34_mod"])
        joint_lag += 1 if lag_ok else 0
        joint_f2f3 += 1 if f2f3_ok else 0
        joint_p += 1 if fp["p_distinct"] <= real_fp["p_distinct"] else 0
    reps = len(streams)
    extreme = []
    core_extreme = []
    for m in METRICS:
        pct = sum(1 for v in samples[m] if v <= real_fp[m]) / reps
        if pct <= 0.005 or pct >= 0.995:
            extreme.append(m)
            if m in CORE:
                core_extreme.append(m)
    print("pipeline=%s reps=%d mean_count_range=%.2f mean_count0=%.2f "
          "mean_count9=%.2f mean_plus1=%.2f mean_minus1=%.2f "
          "mean_plus1_signed=%.2f mean_minus1_signed=%.2f "
          "mean_share34=%.3f mean_lag1=%.2f mean_lag2=%.2f "
          "mean_lag3=%.2f mean_lag9=%.2f mean_lag28=%.2f "
          "mean_lag29=%.2f mean_gap_max=%.2f mean_window10_spread=%.2f "
          "mean_block_pos9_minus_pos0=%.3f mean_p_distinct=%.2f "
          "mean_phase_distinct=%.2f frac_lag123_zero=%.4f "
          "frac_f2f3_joint=%.4f frac_p_le_real=%.4f "
          "core_extreme=%d total_extreme=%d core_flags=%s"
          % (name, reps,
             statistics.fmean(samples["count_range"]),
             statistics.fmean(samples["count0"]),
             statistics.fmean(samples["count9"]),
             statistics.fmean(samples["plus1_mod"]),
             statistics.fmean(samples["minus1_mod"]),
             statistics.fmean(samples["plus1_signed"]),
             statistics.fmean(samples["minus1_signed"]),
             statistics.fmean(samples["share34_mod"]),
             statistics.fmean(samples["lag_eq_1"]),
             statistics.fmean(samples["lag_eq_2"]),
             statistics.fmean(samples["lag_eq_3"]),
             statistics.fmean(samples["lag_eq_9"]),
             statistics.fmean(samples["lag_eq_28"]),
             statistics.fmean(samples["lag_eq_29"]),
             statistics.fmean(samples["gap_max"]),
             statistics.fmean(samples["window10_spread_max"]),
             statistics.fmean(samples["block_pos9_minus_pos0"]),
             statistics.fmean(samples["p_distinct"]),
             statistics.fmean(samples["mean_phase_distinct"]),
             joint_lag / reps, joint_f2f3 / reps, joint_p / reps,
             len(core_extreme), len(extreme),
             ",".join(core_extreme) if core_extreme else "none"))


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    real = [int(ch) for ch in Path(grid_path).read_text(encoding="utf-8")
            if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    real_fp = fingerprint(real)
    # Parse sanity vs agent-147/150 exact counts.
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["plus1_signed"] == 5
    assert real_fp["minus1_signed"] == 26
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5
    assert real_fp["count_range"] == 18

    planned = len(PIPELINES) * REPS
    assert planned <= CAP, "pre-registered cap exceeded"
    print("agent-232 JS Math.random / V8 xorshift128+ simulation "
          "vs real fingerprint")
    print("planned_pipelines=%d reps_each=%d planned_offers=%d "
          "cap=%d truncated=0" % (len(PIPELINES), REPS, planned, CAP))
    print("real counts=%s step_mod=%s" % (real_fp["_counts"],
                                          real_fp["_step_mod"]))
    for m in METRICS:
        print("real %s=%s" % (m, real_fp[m]))

    done = 0
    for idx, (name, mode, pipe) in enumerate(PIPELINES):
        streams = []
        for rep in range(REPS):
            rng = Xorshift128Plus(232000 + idx * 10000 + rep, mode)
            stream = pipe(rng)
            assert len(stream) == N_DIGITS
            assert all(0 <= d <= 9 for d in stream)
            streams.append(stream)
        done += len(streams)
        score_pipeline(name, streams, real_fp)

    assert done == planned
    assert done <= CAP
    print("total streams=%d offers=%d cap=%d truncated=0 "
          "checked=0 hits=0" % (done, done, CAP))
    print("done: statistics only, no oracle candidates")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
