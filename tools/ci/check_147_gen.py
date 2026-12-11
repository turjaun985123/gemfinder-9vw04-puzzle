#!/usr/bin/env python3
"""Agent 147 (batch 15): PRNG candidates vs the digit fingerprint.

Statistics only. No oracle candidates, no seed brute-force against the
grid, no candidate/key/seed-that-hits printing. Simulated streams are
scored only by fingerprint metrics (lag equality, step counts, P-arc).

Pipelines:
  A. Plain PRNG digit extraction (LCG glibc/MSVC/ANSI/Java/minstd,
     xorshift32/64*, splitmix64, PCG32, MT19937 via Python random and
     via numpy-legacy-style init_genrand + masked rejection) under
     extraction modes: mod10, floor(uniform*10), randint rejection,
     hex-nibble filter / nibble mod10, byte mod10, decimal digits.
  B. PRNG + postprocessing (rejection bans, step kernel, shuffle-bag,
     rank-in-window, repair, letter-arc, balanced window, walk).
  C. First-output-per-seed with sequential seeds (srand(i) pattern).
  D. Seed+first-draw timing bench (seeds are NOT compared to the grid;
     order-of-magnitude seed-search costing only).

Pre-registered cap: total offers = simulated streams + bench trials
<= 20,000, truncated = 0 (asserted). Stdlib only, deterministic seeds.

Usage (CI): python tools/ci/check_147_gen.py [path/to/grid.txt]
"""

import random
import statistics
import sys
import time
from pathlib import Path

N_DIGITS = 525
CAP = 20000
P_PHASE = 17
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
MASK32 = (1 << 32) - 1
MASK64 = (1 << 64) - 1

METRICS = (
    "count_range", "step0_mod", "plus1_mod", "minus1_mod",
    "share34_mod", "mean_abs_step", "lag_eq_1", "lag_eq_2",
    "lag_eq_3", "p_distinct", "p_best5arc_frac",
    "mean_phase_distinct",
)


# --- fingerprint -----------------------------------------------------------

def best_arc_frac(digits, arc=5):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits)


def fingerprint(d):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    abs_total = 0
    for i in range(n - 1):
        s = d[i + 1] - d[i]
        step_mod[s % 10] += 1
        abs_total += abs(s)
    phase_distinct = [len(set(d[ph::26])) for ph in range(26)]
    return {
        "count_range": max(counts) - min(counts),
        "step0_mod": step_mod[0],
        "plus1_mod": step_mod[1],
        "minus1_mod": step_mod[9],
        "share34_mod": (step_mod[3] + step_mod[4] + step_mod[6]
                        + step_mod[7]) / (n - 1),
        "mean_abs_step": abs_total / (n - 1),
        "lag_eq_1": sum(1 for i in range(n - 1) if d[i] == d[i + 1]),
        "lag_eq_2": sum(1 for i in range(n - 2) if d[i] == d[i + 2]),
        "lag_eq_3": sum(1 for i in range(n - 3) if d[i] == d[i + 3]),
        "p_distinct": phase_distinct[P_PHASE],
        "p_best5arc_frac": best_arc_frac(d[P_PHASE::26]),
        "mean_phase_distinct": sum(phase_distinct) / 26.0,
        "_step_mod": step_mod,
        "_counts": counts,
    }


# --- PRNGs -----------------------------------------------------------------
# Each exposes next32() and uniform() in [0, 1). Class-level fingerprint
# behaviour is the subject; exact seed compatibility matters only where
# noted (Python random is exact via stdlib; numpy-legacy MT seeding is
# init_genrand, its randint uses masked rejection; glibc TYPE_3 seeding
# follows the recalled srandom construction and is class-level only).

class LCG:
    """32-bit LCG, output = high bits (MSVC / ANSI C example shape)."""

    def __init__(self, seed, a, c, shift, out_mask):
        self.state = seed & MASK32
        self.a = a
        self.c = c
        self.shift = shift
        self.out_mask = out_mask

    def advance_state(self):
        self.state = (self.a * self.state + self.c) & MASK32
        return self.state

    def next32(self):
        return (self.advance_state() >> self.shift) & self.out_mask

    def uniform(self):
        return self.next32() / (self.out_mask + 1.0)


class JavaRandom:
    def __init__(self, seed):
        self.state = (seed ^ 0x5DEECE66D) & ((1 << 48) - 1)

    def next_bits(self, bits):
        self.state = (self.state * 25214903917 + 11) & ((1 << 48) - 1)
        return self.state >> (48 - bits)

    def next32(self):
        return self.next_bits(32)

    def uniform(self):
        return ((self.next_bits(26) << 27) + self.next_bits(27)) \
            / float(1 << 53)

    def next_int10(self):
        while True:
            bits = self.next_bits(31)
            val = bits % 10
            if bits - val + 9 < (1 << 31):
                return val


class Minstd:
    def __init__(self, seed, a):
        self.modulus = 2147483647
        self.a = a
        self.state = seed % (self.modulus - 1) + 1

    def next32(self):
        self.state = (self.a * self.state) % self.modulus
        return self.state

    def uniform(self):
        return self.next32() / float(self.modulus)


class GlibcType3:
    """glibc random() additive TYPE_3 shape (class-level seeding)."""

    def __init__(self, seed):
        self.state = [0] * 31
        self.state[0] = seed if seed != 0 else 1
        for i in range(1, 31):
            self.state[i] = (16807 * self.state[i - 1]) % 2147483647
        self.front = 3
        self.rear = 0
        for _ in range(310):
            self.next32()

    def next32(self):
        self.state[self.front] = (self.state[self.front]
                                  + self.state[self.rear]) & MASK32
        out = (self.state[self.front] >> 1) & 0x7FFFFFFF
        self.front = (self.front + 1) % 31
        self.rear = (self.rear + 1) % 31
        return out

    def uniform(self):
        return self.next32() / float(1 << 31)


class Xorshift32:
    def __init__(self, seed):
        self.state = (seed & MASK32) or 1

    def next32(self):
        x = self.state
        x ^= (x << 13) & MASK32
        x ^= x >> 17
        x ^= (x << 5) & MASK32
        self.state = x & MASK32
        return self.state

    def uniform(self):
        return self.next32() / float(1 << 32)


class Xorshift64Star:
    def __init__(self, seed):
        self.state = (seed & MASK64) or 1

    def next64(self):
        x = self.state
        x ^= x >> 12
        x ^= (x << 25) & MASK64
        x ^= x >> 27
        self.state = x & MASK64
        return (x * 2685821657736338717) & MASK64

    def next32(self):
        return self.next64() >> 32

    def uniform(self):
        return (self.next64() >> 11) / float(1 << 53)


class SplitMix64:
    def __init__(self, seed):
        self.state = seed & MASK64

    def next64(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return z ^ (z >> 31)

    def next32(self):
        return self.next64() >> 32

    def uniform(self):
        return (self.next64() >> 11) / float(1 << 53)


class PCG32:
    def __init__(self, seed):
        self.state = 0
        self.inc = ((54 << 1) | 1) & MASK64
        self.next32()
        self.state = (self.state + seed) & MASK64
        self.next32()

    def next32(self):
        old = self.state
        self.state = (old * 6364136223846793005 + self.inc) & MASK64
        xorshifted = (((old >> 18) ^ old) >> 27) & MASK32
        rot = old >> 59
        return ((xorshifted >> rot)
                | (xorshifted << ((-rot) & 31))) & MASK32

    def uniform(self):
        return self.next32() / float(1 << 32)


class MTGenrand:
    """MT19937 with init_genrand seeding (numpy legacy RandomState)."""

    def __init__(self, seed):
        self.mt = [0] * 624
        self.mt[0] = seed & MASK32
        for i in range(1, 624):
            prev = self.mt[i - 1]
            self.mt[i] = (1812433253 * (prev ^ (prev >> 30)) + i) & MASK32
        self.index = 624

    def _twist(self):
        mt = self.mt
        for i in range(624):
            y = (mt[i] & 0x80000000) | (mt[(i + 1) % 624] & 0x7FFFFFFF)
            mt[i] = mt[(i + 397) % 624] ^ (y >> 1)
            if y & 1:
                mt[i] ^= 0x9908B0DF
        self.index = 0

    def next32(self):
        if self.index >= 624:
            self._twist()
        y = self.mt[self.index]
        self.index += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000
        y ^= y >> 18
        return y & MASK32

    def uniform(self):
        a = self.next32() >> 5
        b = self.next32() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0


class PythonRandom:
    """Exact stdlib random.Random (MT19937, init_by_array seeding)."""

    def __init__(self, seed):
        self.rng = random.Random(seed)

    def next32(self):
        return self.rng.getrandbits(32)

    def uniform(self):
        return self.rng.random()

    def randint10(self):
        return self.rng.randrange(10)


FACTORIES = {
    "msvc": lambda s: LCG(s, 214013, 2531011, 16, 0x7FFF),
    "ansi": lambda s: LCG(s, 1103515245, 12345, 16, 0x7FFF),
    "glibc": GlibcType3,
    "java": JavaRandom,
    "minstd16807": lambda s: Minstd(s, 16807),
    "minstd48271": lambda s: Minstd(s, 48271),
    "xorshift32": Xorshift32,
    "xorshift64star": Xorshift64Star,
    "splitmix64": SplitMix64,
    "pcg32": PCG32,
    "mt_genrand": MTGenrand,
    "mt_python": PythonRandom,
}


# --- digit extraction ------------------------------------------------------

def digit_source(factory_name, seed, extraction):
    """Yield digits indefinitely from one seeded PRNG + extraction."""
    gen = FACTORIES[factory_name](seed)
    while True:
        if extraction == "mod10":
            yield gen.next32() % 10
        elif extraction == "state_mod10":
            yield gen.advance_state() % 10
        elif extraction == "floor10":
            yield int(gen.uniform() * 10)
        elif extraction == "mask_reject":
            while True:
                v = gen.next32() & 15
                if v < 10:
                    yield v
                    break
        elif extraction == "java_nextint10":
            yield gen.next_int10()
        elif extraction == "java_mod10_abs":
            v = gen.next32()
            if v >= (1 << 31):
                v -= (1 << 32)
            yield abs(v) % 10
        elif extraction == "python_randrange":
            yield gen.randint10()
        elif extraction == "nibble_filter":
            v = gen.next32()
            for shift in (28, 24, 20, 16, 12, 8, 4, 0):
                nib = (v >> shift) & 15
                if nib < 10:
                    yield nib
        elif extraction == "nibble_mod10":
            v = gen.next32()
            for shift in (28, 24, 20, 16, 12, 8, 4, 0):
                yield ((v >> shift) & 15) % 10
        elif extraction == "byte_mod10":
            v = gen.next32()
            for shift in (24, 16, 8, 0):
                yield ((v >> shift) & 255) % 10
        elif extraction == "decimal3_padded":
            v = gen.next32() % 1000
            yield v // 100
            yield (v // 10) % 10
            yield v % 10
        elif extraction == "decimal_str_raw":
            for ch in str(gen.next32()):
                yield int(ch)
        else:
            raise ValueError("unknown extraction")


def take(source, n=N_DIGITS):
    return [next(source) for _ in range(n)]


# --- postprocessing pipelines ----------------------------------------------

# Hand-shaped step weights (capability demo, NOT fitted by optimisation;
# shaped from the published fingerprint summary, so step metrics are
# circular for this pipeline -- the test is lag/P-arc transfer).
STEP_WEIGHTS = [0, 1, 4, 16, 16, 6, 16, 16, 4, 5]  # steps 0..9 mod 10
STEP_TOTAL = sum(STEP_WEIGHTS)


def randbelow(gen, n):
    mask = n - 1
    mask |= mask >> 1
    mask |= mask >> 2
    mask |= mask >> 4
    mask |= mask >> 8
    mask |= mask >> 16
    while True:
        v = gen.next32() & mask
        if v < n:
            return v


def postproc_stream(name, seed):
    if name == "step_kernel_mt_python_lag23":
        gen = PythonRandom(seed)
        uniform = gen.uniform
        source = None
    else:
        gen = PCG32(seed)
        uniform = gen.uniform
        source = digit_source("pcg32", seed, "mod10")

    if name in ("reject_lag1", "reject_lag123",
                "reject_ban_prev_plus1_lag23", "reject_ban_near_sym"):
        out = []
        while len(out) < N_DIGITS:
            d = next(source)
            banned = set()
            if out:
                banned.add(out[-1])
            if name != "reject_lag1":
                if len(out) >= 2:
                    banned.add(out[-2])
                if len(out) >= 3:
                    banned.add(out[-3])
            if name == "reject_ban_prev_plus1_lag23" and out:
                banned.add((out[-1] + 1) % 10)
            if name == "reject_ban_near_sym" and out:
                banned.add((out[-1] + 1) % 10)
                banned.add((out[-1] - 1) % 10)
            if d not in banned:
                out.append(d)
        return out

    if name in ("step_kernel", "step_kernel_lag23",
                "step_kernel_mt_python_lag23"):
        out = [randbelow(gen, 10) if name != "step_kernel_mt_python_lag23"
               else gen.randint10()]
        while len(out) < N_DIGITS:
            r = uniform() * STEP_TOTAL
            step = 9
            acc = 0.0
            for s in range(10):
                acc += STEP_WEIGHTS[s]
                if r < acc:
                    step = s
                    break
            d = (out[-1] + step) % 10
            if name != "step_kernel":
                if len(out) >= 2 and d == out[-2]:
                    continue
                if len(out) >= 3 and d == out[-3]:
                    continue
            out.append(d)
        return out

    if name in ("shuffle_bag10", "shuffle_bag20"):
        copies = 1 if name == "shuffle_bag10" else 2
        out = []
        while len(out) < N_DIGITS:
            bag = list(range(10)) * copies
            for i in range(len(bag) - 1, 0, -1):
                j = randbelow(gen, i + 1)
                bag[i], bag[j] = bag[j], bag[i]
            out.extend(bag)
        return out[:N_DIGITS]

    if name in ("rank_window10", "rank_window20"):
        width = 10 if name == "rank_window10" else 20
        out = []
        while len(out) < N_DIGITS:
            vals = [uniform() for _ in range(width)]
            order = sorted(range(width), key=lambda i: vals[i])
            block = [0] * width
            for rank, idx in enumerate(order):
                block[idx] = rank // (width // 10)
            out.extend(block)
        return out[:N_DIGITS]

    if name == "repair_add3_lag123":
        out = take(source)
        for i in range(N_DIGITS):
            while out[i] in out[max(0, i - 3):i]:
                out[i] = (out[i] + 3) % 10
        return out

    if name == "letter_arc5":
        out = []
        for i in range(N_DIGITS):
            start = ((i % 26) * 3 + 6) % 10
            out.append((start + randbelow(gen, 5)) % 10)
        return out

    if name == "cumulative_walk_uniform_step":
        out = [next(source)]
        while len(out) < N_DIGITS:
            out.append((out[-1] + next(source)) % 10)
        return out

    if name == "balanced_window10":
        out = []
        while len(out) < N_DIGITS:
            counts = [0] * 10
            for x in out[-10:]:
                counts[x] += 1
            low = min(counts)
            tied = [x for x in range(10) if counts[x] == low]
            out.append(tied[randbelow(gen, len(tied))])
        return out

    raise ValueError("unknown postproc pipeline")


PLAIN_PIPELINES = (
    ("msvc_rand_mod10", "msvc", "mod10"),
    ("msvc_state_mod10", "msvc", "state_mod10"),
    ("ansi_rand_mod10", "ansi", "mod10"),
    ("glibc_mod10", "glibc", "mod10"),
    ("glibc_floor10", "glibc", "floor10"),
    ("java_nextint10", "java", "java_nextint10"),
    ("java_floor10", "java", "floor10"),
    ("java_nextint_mod10_abs", "java", "java_mod10_abs"),
    ("minstd16807_mod10", "minstd16807", "mod10"),
    ("minstd48271_floor10", "minstd48271", "floor10"),
    ("xorshift32_mod10", "xorshift32", "mod10"),
    ("xorshift32_floor10", "xorshift32", "floor10"),
    ("xorshift64star_mod10", "xorshift64star", "mod10"),
    ("splitmix64_mod10", "splitmix64", "mod10"),
    ("splitmix64_floor10", "splitmix64", "floor10"),
    ("pcg32_mod10", "pcg32", "mod10"),
    ("pcg32_mask_reject", "pcg32", "mask_reject"),
    ("mt_python_randrange", "mt_python", "python_randrange"),
    ("mt_python_floor10", "mt_python", "floor10"),
    ("mt_numpy_mask_reject", "mt_genrand", "mask_reject"),
    ("mt_numpy_floor10", "mt_genrand", "floor10"),
    ("pcg32_nibble_filter", "pcg32", "nibble_filter"),
    ("pcg32_nibble_mod10", "pcg32", "nibble_mod10"),
    ("pcg32_byte_mod10", "pcg32", "byte_mod10"),
    ("pcg32_decimal3_padded", "pcg32", "decimal3_padded"),
    ("pcg32_decimal_str_raw", "pcg32", "decimal_str_raw"),
)

POSTPROC_PIPELINES = (
    "reject_lag1",
    "reject_lag123",
    "reject_ban_prev_plus1_lag23",
    "reject_ban_near_sym",
    "step_kernel",
    "step_kernel_lag23",
    "step_kernel_mt_python_lag23",
    "shuffle_bag10",
    "shuffle_bag20",
    "rank_window10",
    "rank_window20",
    "repair_add3_lag123",
    "letter_arc5",
    "cumulative_walk_uniform_step",
    "balanced_window10",
)

# (name, factory, extraction, replicates, letter_seed_variant)
FIRST_OUTPUT_PIPELINES = (
    ("first_msvc_mod10", "msvc", "mod10", 100, False),
    ("first_java_nextint10", "java", "java_nextint10", 100, False),
    ("first_minstd16807_mod10", "minstd16807", "mod10", 100, False),
    ("first_xorshift32_mod10", "xorshift32", "mod10", 100, False),
    ("first_splitmix64_mod10", "splitmix64", "mod10", 100, False),
    ("first_pcg32_mod10", "pcg32", "mod10", 100, False),
    ("first_glibc_mod10", "glibc", "mod10", 20, False),
    ("first_mt_python_randrange", "mt_python", "python_randrange",
     20, False),
    ("first_msvc_letter_seed", "msvc", "mod10", 100, True),
)

PLAIN_REPS = 250
POSTPROC_REPS = 400
BENCH_FACTORIES = ("msvc", "ansi", "glibc", "java", "minstd16807",
                   "xorshift32", "pcg32", "splitmix64", "mt_genrand",
                   "mt_python")
BENCH_TRIALS = 450


def score_pipeline(name, streams, real_fp):
    samples = {m: [] for m in METRICS}
    joint_lag = 0
    joint_plus1 = 0
    joint_p = 0
    joint_all = 0
    for d in streams:
        fp = fingerprint(d)
        for m in METRICS:
            samples[m].append(fp[m])
        lag_ok = fp["lag_eq_1"] == 0 and fp["lag_eq_2"] == 0 \
            and fp["lag_eq_3"] == 0
        plus1_ok = fp["plus1_mod"] <= real_fp["plus1_mod"]
        p_ok = fp["p_distinct"] <= real_fp["p_distinct"]
        joint_lag += 1 if lag_ok else 0
        joint_plus1 += 1 if plus1_ok else 0
        joint_p += 1 if p_ok else 0
        joint_all += 1 if (lag_ok and plus1_ok and p_ok) else 0
    reps = len(streams)
    extreme = []
    for m in METRICS:
        pct = sum(1 for v in samples[m] if v <= real_fp[m]) / reps
        if pct <= 0.005 or pct >= 0.995:
            extreme.append(m)
    print("pipeline=%s reps=%d mean_lag1=%.2f mean_lag2=%.2f "
          "mean_lag3=%.2f mean_plus1=%.2f mean_minus1=%.2f "
          "mean_share34=%.3f mean_p_distinct=%.2f "
          "mean_phase_distinct=%.2f frac_lag123_zero=%.4f "
          "frac_plus1_le_real=%.4f frac_p_le_real=%.4f "
          "frac_all_three=%.4f extreme_metrics=%d %s"
          % (name, reps,
             statistics.fmean(samples["lag_eq_1"]),
             statistics.fmean(samples["lag_eq_2"]),
             statistics.fmean(samples["lag_eq_3"]),
             statistics.fmean(samples["plus1_mod"]),
             statistics.fmean(samples["minus1_mod"]),
             statistics.fmean(samples["share34_mod"]),
             statistics.fmean(samples["p_distinct"]),
             statistics.fmean(samples["mean_phase_distinct"]),
             joint_lag / reps, joint_plus1 / reps, joint_p / reps,
             joint_all / reps, len(extreme), ",".join(extreme)))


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
    # Parse sanity vs agent-076 exact counts.
    assert real_fp["step0_mod"] == 0
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5

    planned_streams = (len(PLAIN_PIPELINES) * PLAIN_REPS
                       + len(POSTPROC_PIPELINES) * POSTPROC_REPS
                       + sum(p[3] for p in FIRST_OUTPUT_PIPELINES))
    planned_bench = len(BENCH_FACTORIES) * BENCH_TRIALS
    planned_total = planned_streams + planned_bench
    assert planned_total <= CAP, "pre-registered cap exceeded"
    print("agent-147 PRNG pipeline simulation vs real fingerprint")
    print("planned_streams=%d planned_bench_trials=%d planned_total=%d "
          "cap=%d truncated=0" % (planned_streams, planned_bench,
                                  planned_total, CAP))
    print("real counts=%s step_mod=%s" % (real_fp["_counts"],
                                          real_fp["_step_mod"]))
    for m in METRICS:
        print("real %s=%s" % (m, real_fp[m]))

    streams_done = 0
    print("== plain PRNG extraction ==")
    for idx, (name, factory, extraction) in enumerate(PLAIN_PIPELINES):
        streams = [take(digit_source(factory, 147000 + idx * 10000 + rep,
                                     extraction))
                   for rep in range(PLAIN_REPS)]
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== PRNG + postprocessing ==")
    for idx, name in enumerate(POSTPROC_PIPELINES):
        streams = [postproc_stream(name, 247000 + idx * 10000 + rep)
                   for rep in range(POSTPROC_REPS)]
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== first-output-per-seed, sequential seeds ==")
    for idx, (name, factory, extraction, reps, letter_seed) \
            in enumerate(FIRST_OUTPUT_PIPELINES):
        streams = []
        for rep in range(reps):
            base = 1000003 + idx * 100000 + rep * 10007
            digits = []
            for i in range(N_DIGITS):
                if letter_seed:
                    seed = base + ord(CYCLE[i % 26]) * 1000 + i // 26
                else:
                    seed = base + i
                digits.append(next(digit_source(factory, seed,
                                                extraction)))
            streams.append(digits)
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== seed+first-draw bench (not compared to grid) ==")
    bench_done = 0
    for name in BENCH_FACTORIES:
        factory = FACTORIES[name]
        acc = 0
        start = time.perf_counter()
        for s in range(BENCH_TRIALS):
            acc += factory(12345 + s).next32() % 10
        elapsed = time.perf_counter() - start
        bench_done += BENCH_TRIALS
        rate = BENCH_TRIALS / elapsed if elapsed > 0 else 0.0
        hours_2_32 = (float(1 << 32) / rate / 3600.0) if rate > 0 else 0.0
        print("bench=%s trials=%d elapsed_s=%.4f seeds_per_s=%.1f "
              "python_hours_for_2pow32=%.2f checksum_mod10=%d"
              % (name, BENCH_TRIALS, elapsed, rate, hours_2_32, acc % 10))

    total = streams_done + bench_done
    assert total == planned_total
    assert total <= CAP
    print("total streams=%d bench_trials=%d offers=%d cap=%d "
          "truncated=0 checked=0 hits=0"
          % (streams_done, bench_done, total, CAP))
    print("done: statistics only, no oracle candidates")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
