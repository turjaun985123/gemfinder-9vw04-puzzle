#!/usr/bin/env python3
"""Seat 237, batch 24: small integer seeds, capped CI scan.

Question: does any common RNG, seeded with a small integer
(0..999) and read through a standard digit extraction, reproduce
the grid's 525-digit stream (reading order) -- in full, or with a
prefix longer than chance allows?

Pre-registered design (agent-237.md):
  * 20 pipelines (RNG x extraction) x 1,000 seeds (0..999,
    ascending) = 20,000 offers = cap exactly, truncated = 0
    (asserted). One offer = one (pipeline, seed) stream compared
    against the real digit stream with early exit at the first
    mismatching digit.
  * Plain extraction only. No postprocessing (rejection bans,
    step kernels, repair): seat 147 showed plain extraction is
    iid-uniform for fingerprint purposes and a full plain match
    has probability ~10^-81 (lag-1-3 ban alone), so the expected
    result is a clean null whose value is exact enumeration of
    the small-seed space plus the prefix-length distribution.
    Postprocessed pipelines are a different cell, not run here.
  * Counts only. Per pipeline and in total this prints offers,
    prefix-length threshold counts (ge_1..ge_8, ge_10),
    max_prefix, mean_prefix and full_matches. No seed, digit
    stream, candidate or key material is ever printed. On a full
    match the scan stops immediately, prints the counts so far
    and a bare FULL_MATCH line, and exits 2; the seed is then
    reproducible privately from the deterministic order (pipeline
    order below, seeds ascending) plus the printed offer counts,
    never from a printed seed.
  * Expected counts under the iid approximation (20,000 offers,
    P(prefix >= k) ~= 10^-k): ge_1 ~= 2000, ge_2 ~= 200,
    ge_3 ~= 20, ge_4 ~= 2, ge_5 ~= 0.2, ge_6 ~= 0.02,
    ge_8 ~= 0.0002. Pipelines sharing a seed are correlated and
    some first outputs are biased at tiny seeds, so these are
    orders of magnitude, not exact tails. Pre-registered reading:
    max_prefix <= 5 is noise; ge_6 >= 1 is mildly surprising and
    recorded, not chased; ge_8 >= 1 or a full match is signal
    and goes to private reproduction, not a parameter sweep.
  * Exactness: Python random is exact stdlib. Numpy legacy is
    MT19937 init_genrand seeding + masked rejection / 53-bit
    double (its RandomState construction, per seat 147). Java,
    MSVC, ANSI-example and Numerical-Recipes LCGs, minstd,
    xorshift32/64*, splitmix64, PCG32 (fixed stream selector
    54, the PCG demo convention; other stream selectors are not
    covered) and mulberry32 (JS snippet semantics) follow their
    published recurrences. glibc TYPE_3 seeding is class-level
    only (seat 147 caveat): its row closes the class as coded,
    not exact srandom compatibility. Seed 0 handling follows
    each recurrence (xorshift/splitmix state forced nonzero
    where 0 is absorbing; minstd maps seed s to s mod (m-1) + 1).
  * Excluded, deliberately: seeds >= 1000 (incl. 1234/2024/
    12345 specials), negative and string seeds, date/time seeds
    (seat 236), family deep-dives (seats 231-233), spreadsheet
    and manual generation (seats 234-235), C#/Go/Rust/PHP/Ruby
    RNGs, and every postprocessing pipeline.

PRNG implementations are adapted from tools/ci/check_147_gen.py
(seat 147, CI-green), plus mulberry32 and the Numerical Recipes
LCG. Stdlib only, deterministic. Not run locally by its author
(workspace law: CI is the judge); the synthetic self-test below
is the contract CI enforces before the scan is trusted.

Usage (CI): python tools/ci/check_237_gen.py [path/to/grid.txt]
"""

import random
import sys
import time
from pathlib import Path

N_DIGITS = 525
CAP = 20000
SEED_LO = 0
SEED_HI = 999                    # inclusive; 1,000 seeds per pipeline
THRESHOLDS = (1, 2, 3, 4, 5, 6, 7, 8, 10)
MASK32 = (1 << 32) - 1
MASK64 = (1 << 64) - 1


# --- PRNGs (adapted from check_147_gen.py, seat 147) ----------------------
# Each exposes next32() and uniform() in [0, 1).

class LCG:
    """32-bit LCG, output = state >> shift, masked (MSVC/ANSI shape)."""

    def __init__(self, seed, a, c, shift, out_mask):
        self.state = seed & MASK32
        self.a = a
        self.c = c
        self.shift = shift
        self.out_mask = out_mask

    def next32(self):
        self.state = (self.a * self.state + self.c) & MASK32
        return (self.state >> self.shift) & self.out_mask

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
    """PCG32, initstate = seed, fixed stream selector 54."""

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


class Mulberry32:
    """mulberry32 JS seeded-PRNG snippet, exact 32-bit semantics."""

    def __init__(self, seed):
        self.state = seed & MASK32

    def next32(self):
        self.state = (self.state + 0x6D2B79F5) & MASK32
        t = self.state
        t = ((t ^ (t >> 15)) * (1 | t)) & MASK32
        t = (((t + (((t ^ (t >> 7)) * (61 | t)) & MASK32)) & MASK32)
             ^ t)
        return (t ^ (t >> 14)) & MASK32

    def uniform(self):
        return self.next32() / float(1 << 32)


FACTORIES = {
    "msvc": lambda s: LCG(s, 214013, 2531011, 16, 0x7FFF),
    "ansi": lambda s: LCG(s, 1103515245, 12345, 16, 0x7FFF),
    # Numerical Recipes LCG as used in JS snippets: full state out,
    # uniform = state / 2^32.
    "lcg_nr": lambda s: LCG(s, 1664525, 1013904223, 0, MASK32),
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
    "mulberry32": Mulberry32,
}

# (pipeline name, factory, extraction) -- order is part of the
# pre-registration; a full match is reproduced from this order.
PIPELINES = (
    ("mt_python_randrange", "mt_python", "python_randrange"),
    ("mt_python_floor10", "mt_python", "floor10"),
    ("mt_genrand_mask_reject", "mt_genrand", "mask_reject"),
    ("mt_genrand_floor10", "mt_genrand", "floor10"),
    ("java_nextint10", "java", "java_nextint10"),
    ("java_floor10", "java", "floor10"),
    ("msvc_mod10", "msvc", "mod10"),
    ("msvc_floor10", "msvc", "floor10"),
    ("ansi_mod10", "ansi", "mod10"),
    ("glibc_mod10", "glibc", "mod10"),
    ("minstd16807_mod10", "minstd16807", "mod10"),
    ("minstd48271_mod10", "minstd48271", "mod10"),
    ("xorshift32_mod10", "xorshift32", "mod10"),
    ("xorshift32_floor10", "xorshift32", "floor10"),
    ("xorshift64star_mod10", "xorshift64star", "mod10"),
    ("splitmix64_mod10", "splitmix64", "mod10"),
    ("pcg32_mod10", "pcg32", "mod10"),
    ("pcg32_floor10", "pcg32", "floor10"),
    ("mulberry32_floor10", "mulberry32", "floor10"),
    ("lcg_nr_floor10", "lcg_nr", "floor10"),
)


def digit_source(factory_name, seed, extraction):
    """Yield digits indefinitely from one seeded PRNG + extraction."""
    gen = FACTORIES[factory_name](seed)
    while True:
        if extraction == "mod10":
            yield gen.next32() % 10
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
        elif extraction == "python_randrange":
            yield gen.randint10()
        else:
            raise ValueError("unknown extraction")


def prefix_len(factory_name, extraction, seed, target):
    """Length of the common prefix with target; early exit."""
    source = digit_source(factory_name, seed, extraction)
    matched = 0
    for want in target:
        if next(source) != want:
            return matched
        matched += 1
    return matched


def self_test():
    """Synthetic contract checks; no grid comparison, no printing
    of any stream. A planted stream must match in full, a stream
    mutated at digit 0 must match 0, and every pipeline must emit
    digits in range."""
    planted_source = digit_source("pcg32", 999, "mod10")
    planted = [next(planted_source) for _ in range(N_DIGITS)]
    assert prefix_len("pcg32", "mod10", 999, planted) == N_DIGITS
    mutated = [(planted[0] + 1) % 10] + planted[1:]
    assert prefix_len("pcg32", "mod10", 999, mutated) == 0
    for _name, factory, extraction in PIPELINES:
        source = digit_source(factory, 7, extraction)
        for _ in range(20):
            assert 0 <= next(source) <= 9, "digit out of range"
    planned = len(PIPELINES) * (SEED_HI - SEED_LO + 1)
    assert planned == CAP, "pre-registered cap accounting"
    print("self_test=ok")


def new_stats():
    return {"offers": 0, "ge": dict.fromkeys(THRESHOLDS, 0),
            "max_prefix": 0, "sum_prefix": 0, "full": 0}


def record(stats, matched):
    stats["offers"] += 1
    stats["sum_prefix"] += matched
    if matched > stats["max_prefix"]:
        stats["max_prefix"] = matched
    for threshold in THRESHOLDS:
        if matched >= threshold:
            stats["ge"][threshold] += 1
    if matched == N_DIGITS:
        stats["full"] += 1


def report(label, stats):
    mean = stats["sum_prefix"] / stats["offers"] if stats["offers"] else 0.0
    ge = " ".join("ge_{}={}".format(t, stats["ge"][t])
                  for t in THRESHOLDS)
    print("{} offers={} {} max_prefix={} mean_prefix={:.4f} "
          "full_matches={}".format(label, stats["offers"], ge,
                                   stats["max_prefix"], mean,
                                   stats["full"]))


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    real = [int(ch) for ch in Path(grid_path).read_text(encoding="utf-8")
            if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    # Parse sanity vs the established fingerprint (seats 076/147):
    # lag-1-3 equality ban and step +1 count. Counts only.
    for lag in (1, 2, 3):
        assert sum(1 for i in range(N_DIGITS - lag)
                   if real[i] == real[i + lag]) == 0, "lag ban parse"
    assert sum(1 for i in range(N_DIGITS - 1)
               if (real[i + 1] - real[i]) % 10 == 1) == 6, "plus1 parse"

    self_test()
    planned = len(PIPELINES) * (SEED_HI - SEED_LO + 1)
    print("agent-237 small-seed RNG scan pipelines={} seeds_per_pipeline={} "
          "planned_offers={} cap={} truncated=0".format(
              len(PIPELINES), SEED_HI - SEED_LO + 1, planned, CAP))
    started = time.monotonic()
    total = new_stats()
    for name, factory, extraction in PIPELINES:
        stats = new_stats()
        for seed in range(SEED_LO, SEED_HI + 1):
            matched = prefix_len(factory, extraction, seed, real)
            record(stats, matched)
            record(total, matched)
            if matched == N_DIGITS:
                report("pipeline=" + name, stats)
                report("total", total)
                print("FULL_MATCH")
                return 2
        report("pipeline=" + name, stats)
    assert total["offers"] == CAP, "offer accounting"
    assert total["full"] == 0, "full-match accounting"
    report("total", total)
    print("total offers={} cap={} truncated=0 checked=0 hits=0 "
          "elapsed_s={:.3f}".format(total["offers"], CAP,
                                    time.monotonic() - started))
    print("done: counts only, no oracle candidates")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
