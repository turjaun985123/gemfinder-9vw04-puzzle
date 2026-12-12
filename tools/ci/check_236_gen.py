"""Seat 236, batch 24: date/time seed-space around 2024-12-21.

Pre-registration: experiments/batch-24/agent-236.md. Two distinct
hypotheses sharing one seed space, never merged:

  Lane S (stream): a common RNG seeded at/near the 2024-12-21
    04:05 UTC post generated the grid digit stream (525 digits,
    reading order). Each trial scores the exact prefix match
    against the real digits; counts of prefix>=6/8/10 and ==525
    are printed per family. A full 525 match is decisive for that
    generator+seed; it is not by itself the key.
  Lane K (key): a common RNG seeded at/near the post generated
    32 bytes of key material directly (weak-RNG wallet class).
    Scalars go through harness.Harness(cap=20000); counts/hits
    only, bare HIT / RELATION_HIT token on a hit.

Controls: the identical pipeline on the same calendar/clock
window one year earlier (2023-12-20/21), counts separate.

Seed sets per source (real 2024 / control 2023), exact counts
asserted in code before any grind:
  minute   epoch seconds, Dec 20 00:00 UTC .. Dec 21 04:05 UTC
           step 60                         -> 1686 seeds
  second   epoch seconds, Dec 21 03:05:00 .. 04:05:00 UTC
           step 1 (stream lane only)       -> 3601 seeds
  calendar Dec 1..31 x {YYYYMMDD, DDMMYYYY, MMDDYYYY, YYMMDD,
           epoch midnight, epoch noon} = 186, plus hourly
           YYYYMMDDHHMM / YYYYMMDDHHMMSS for Dec 20 00:00 ..
           Dec 21 04:00 = 58, plus 12 post-time forms = 256
  string   Dec 14..21 x 7 date/datetime string formats, Python
           random.seed(str) only           -> 56 seeds
  java_ms  minute instants as epoch milliseconds, java48 only
           (System.currentTimeMillis seed) -> 1686 seeds

RNGs (stdlib / from-spec reimplementations, known-answer
self-tests below): py_mt (random.Random), mt_genrand
(MT19937 init_genrand, PHP mt_srand class), java48
(java.util.Random), glibc (srand/rand TYPE_3), msvc,
ansi_lcg (ISO C example LCG), minstd48271, xorshift32,
splitmix64, pcg32 (initstate=seed, initseq=54).
Digit modes per RNG: py_mt {randrange10, float10};
java48 {nextint10, double10}; word RNGs {mod10, scale10}
where mod10 = word % 10 and scale10 = word*10 // word_range.
Rules: none (plain stream) and lag3 (redraw while the digit
equals any of the previous 3 accepted digits; the real stream
has no equal digits at lags 1-3, agent-045). Lag1-only is not
run: it predicts ~52 equal pairs at each of lags 2 and 3,
already contradicted by the fingerprint.

Stream trials per source: base seeds (1686+3601+256=5543) x
10 RNGs x 2 modes x 2 rules = 221720, plus string 56x4=224,
plus java_ms 1686x4=6744, total 228688; both sources 457376.
Trial index within a family is the seed ordinal in the order
minute, second, calendar, then string (py_mt) or java_ms
(java48), so a reported best trial reproduces privately.

Oracle offers: real (1686+256) seeds x 5 byte modes
{py_bits, py_bytes, mt_be, java_bytes, splitmix_be} = 9710,
plus string 56x2=112, plus java_ms 1686 = 11508. Control
(1686+256) x 3 modes {py_bits, mt_be, java_bytes} = 5826,
plus string 56, plus java_ms 1686 = 7568. Grand total offers
19076 <= cap 20000 (dedupe/invalid only reduce EC checks).
Raw scalars are offered unreduced; harness counts out-of-range
as invalid. Byte modes: py_bits = getrandbits(256);
py_bytes = randbytes(32) as big-endian int; mt_be = 8 MT
words big-endian; java_bytes = nextBytes(32) byte string as
big-endian int; splitmix_be = 4 splitmix64 words big-endian.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, seeds of any hit, scalars and keys
are never printed. Exit codes: 0 = exhausted, no full stream
match, oracle hits 0; 2 = oracle hit/relation hit (harness);
3 = full 525-digit stream match without an oracle hit.
"""
import os
import random
import sys
from collections import OrderedDict
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF
RULES = ("none", "lag3")
MAX_DRAWS = 10000
STREAM_TRIALS_TOTAL = 457376
ORACLE_OFFERS_TOTAL = 19076
MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November",
          "December"]


def load_digits():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    digits = []
    for row in rows:
        for i in range(0, 50, 2):
            assert row[i].isalpha() and row[i + 1].isdigit(), \
                "pair shape"
            digits.append(int(row[i + 1]))
    assert len(digits) == 525, "digit count"
    assert digits[:11] == [9, 3, 8, 2, 0, 5, 4, 1, 9, 6, 2], \
        "digit prefix"
    for lag in (1, 2, 3):  # agent-045 fingerprint sanity
        assert all(digits[i] != digits[i - lag]
                   for i in range(lag, 525)), "lag equality"
    return digits


TARGET = load_digits()


# --- RNGs ---------------------------------------------------------------

class MTGenrand:
    """MT19937 with init_genrand seeding (not Python seeding)."""
    RANGE = 1 << 32

    def __init__(self, seed):
        mt = [0] * 624
        mt[0] = seed & MASK32
        for i in range(1, 624):
            prev = mt[i - 1]
            mt[i] = (1812433253 * (prev ^ (prev >> 30)) + i) \
                & MASK32
        self.mt = mt
        self.index = 624

    def _twist(self):
        mt = self.mt
        for i in range(624):
            y = (mt[i] & 0x80000000) \
                | (mt[(i + 1) % 624] & 0x7FFFFFFF)
            mt[i] = mt[(i + 397) % 624] ^ (y >> 1)
            if y & 1:
                mt[i] ^= 0x9908B0DF
        self.index = 0

    def word(self):
        if self.index >= 624:
            self._twist()
        y = self.mt[self.index]
        self.index += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x9D2C5680
        y ^= (y << 15) & 0xEFC60000
        y ^= y >> 18
        return y & MASK32


class Java48:
    """java.util.Random (48-bit LCG, specified algorithm)."""

    def __init__(self, seed):
        self.state = (seed ^ 0x5DEECE66D) & ((1 << 48) - 1)

    def next_bits(self, bits):
        self.state = (self.state * 0x5DEECE66D + 0xB) \
            & ((1 << 48) - 1)
        return self.state >> (48 - bits)

    def next32(self):
        return self.next_bits(32)

    def digit(self, mode):
        if mode == "nextint10":
            while True:
                bits = self.next_bits(31)
                val = bits % 10
                # Java signed-overflow rejection condition.
                if bits - val + 9 < (1 << 31):
                    return val
        if mode == "double10":
            value = ((self.next_bits(26) << 27)
                     + self.next_bits(27)) / 9007199254740992.0
            return int(value * 10)
        raise ValueError("unknown mode")  # mode name is ours


class PyMT:
    """Python random.Random; seed may be int or str."""

    def __init__(self, seed):
        self.rng = random.Random(seed)

    def digit(self, mode):
        if mode == "randrange10":
            return self.rng.randrange(10)
        if mode == "float10":
            return int(self.rng.random() * 10)
        raise ValueError("unknown mode")


class Glibc:
    """glibc srand/rand (TYPE_3 additive feedback)."""
    RANGE = 1 << 31

    def __init__(self, seed):
        s = seed & MASK32
        if s == 0:
            s = 1
        signed = s - (1 << 32) if s >= (1 << 31) else s
        state = [signed]
        for _i in range(1, 31):
            state.append((16807 * state[-1]) % 2147483647)
        self.state = state
        self.f = 3
        self.r = 0
        for _i in range(310):  # glibc discards 10*31 outputs
            self.word()

    def word(self):
        self.state[self.f] = (self.state[self.f]
                              + self.state[self.r]) & MASK32
        result = (self.state[self.f] >> 1) & 0x7FFFFFFF
        self.f = (self.f + 1) % 31
        self.r = (self.r + 1) % 31
        return result


class Msvc:
    RANGE = 1 << 15

    def __init__(self, seed):
        self.state = seed & MASK32

    def word(self):
        self.state = (214013 * self.state + 2531011) & MASK32
        return (self.state >> 16) & 0x7FFF


class AnsiLcg:
    """ISO C standard example LCG (rand() illustration)."""
    RANGE = 1 << 15

    def __init__(self, seed):
        self.state = seed & MASK32

    def word(self):
        self.state = (1103515245 * self.state + 12345) & MASK32
        return (self.state >> 16) & 0x7FFF


class Minstd:
    RANGE = 2147483647

    def __init__(self, seed):
        self.state = seed % 2147483647
        if self.state == 0:
            self.state = 1

    def word(self):
        self.state = (48271 * self.state) % 2147483647
        return self.state


class Xorshift32:
    RANGE = 1 << 32

    def __init__(self, seed):
        self.state = seed & MASK32
        if self.state == 0:
            self.state = 0x9E3779B9

    def word(self):
        x = self.state
        x ^= (x << 13) & MASK32
        x ^= x >> 17
        x ^= (x << 5) & MASK32
        self.state = x & MASK32
        return self.state


class Splitmix64:
    RANGE = 1 << 64

    def __init__(self, seed):
        self.state = seed & MASK64

    def word(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return z ^ (z >> 31)


class Pcg32:
    """PCG32, pcg32_srandom(initstate=seed, initseq=54)."""
    RANGE = 1 << 32

    def __init__(self, seed):
        self.state = 0
        self.inc = (54 << 1) | 1
        self._advance()
        self.state = (self.state + (seed & MASK64)) & MASK64
        self._advance()

    def _advance(self):
        self.state = (self.state * 6364136223846793005
                      + self.inc) & MASK64

    def word(self):
        old = self.state
        self._advance()
        xorshifted = (((old >> 18) ^ old) >> 27) & MASK32
        rot = old >> 59
        return ((xorshifted >> rot)
                | (xorshifted << ((-rot) & 31))) & MASK32


# name -> (kind, factory, modes); kind word shares one word
# stream across modes/rules, py/java reseed per mode.
RNGS = OrderedDict([
    ("py_mt", ("py", PyMT, ("randrange10", "float10"))),
    ("mt_genrand", ("word", MTGenrand, ("mod10", "scale10"))),
    ("java48", ("java", Java48, ("nextint10", "double10"))),
    ("glibc", ("word", Glibc, ("mod10", "scale10"))),
    ("msvc", ("word", Msvc, ("mod10", "scale10"))),
    ("ansi_lcg", ("word", AnsiLcg, ("mod10", "scale10"))),
    ("minstd48271", ("word", Minstd, ("mod10", "scale10"))),
    ("xorshift32", ("word", Xorshift32, ("mod10", "scale10"))),
    ("splitmix64", ("word", Splitmix64, ("mod10", "scale10"))),
    ("pcg32", ("word", Pcg32, ("mod10", "scale10"))),
])


# --- Seed sets ----------------------------------------------------------

def epoch(dt):
    return int(dt.timestamp())


def build_seed_sets(year):
    utc = timezone.utc
    start = datetime(year, 12, 20, tzinfo=utc)
    post = datetime(year, 12, 21, 4, 5, tzinfo=utc)
    minute = list(range(epoch(start), epoch(post) + 1, 60))
    second = list(range(epoch(post) - 3600, epoch(post) + 1))
    calendar = []
    for day in range(1, 32):
        calendar.append(year * 10000 + 1200 + day)       # YYYYMMDD
        calendar.append(day * 1000000 + 120000 + year)   # DDMMYYYY
        calendar.append(12000000 + day * 10000 + year)   # MMDDYYYY
        calendar.append((year % 100) * 10000 + 1200 + day)
        calendar.append(epoch(datetime(year, 12, day, tzinfo=utc)))
        calendar.append(epoch(datetime(year, 12, day, 12,
                                       tzinfo=utc)))
    for h in range(29):  # Dec 20 00:00 .. Dec 21 04:00 hourly
        dt = start + timedelta(hours=h)
        calendar.append(int(dt.strftime("%Y%m%d%H%M")))
        calendar.append(int(dt.strftime("%Y%m%d%H%M%S")))
    calendar.extend([
        405, 40500,                          # HHMM, HHMMSS
        year * 100000000 + 12210405,         # YYYYMMDDHHMM post
        year * 10000000000 + 1221040500,     # YYYYMMDDHHMMSS
        211200000000 + year * 10000 + 405,   # DDMMYYYYHHMM
        122100000000 + year * 10000 + 405,   # MMDDYYYYHHMM
        epoch(post), epoch(post) * 1000, epoch(post) * 1000000,
        year, 1221, 2112,
    ])
    strings = []
    for day in range(14, 22):
        strings.append("%04d-12-%02d" % (year, day))
        strings.append("%04d12%02d" % (year, day))
        strings.append("%02d/12/%04d" % (day, year))
        strings.append("12/%02d/%04d" % (day, year))
        strings.append("%d December %04d" % (day, year))
        strings.append("%04d-12-%02dT04:05:00Z" % (year, day))
        strings.append("%04d-12-%02d 04:05:00" % (year, day))
    sets = OrderedDict([
        ("minute", minute),
        ("second", second),
        ("calendar", calendar),
        ("string", strings),
        ("java_ms", [s * 1000 for s in minute]),
    ])
    assert len(minute) == 1686, "minute count"
    assert len(second) == 3601, "second count"
    assert len(calendar) == 256, "calendar count"
    assert len(strings) == 56, "string count"
    assert len(sets["java_ms"]) == 1686, "java_ms count"
    assert len(set(calendar)) == 255  # Dec12 DDMM=MMDD duplicate, kept as designed count
    assert len(set(strings)) == 56, "string distinct"
    return sets


# --- Stream lane --------------------------------------------------------

class Combo:
    """One (mode, rule) prefix-match state fed raw digits."""

    def __init__(self, rule):
        self.rule = rule
        self.prefix = 0
        self.prev = []
        self.resolved = False
        self.truncated = False

    def feed(self, digit):
        if self.resolved:
            return
        if self.rule == "lag3" and digit in self.prev[-3:]:
            return  # redraw: neither match nor mismatch
        if digit == TARGET[self.prefix]:
            self.prefix += 1
            self.prev.append(digit)
            if self.prefix == len(TARGET):
                self.resolved = True
        else:
            self.resolved = True


def evaluate(factory, kind, modes, seed):
    """Return {(mode, rule): Combo} for one seed, early exit."""
    combos = {(mode, rule): Combo(rule)
              for mode in modes for rule in RULES}
    if kind == "word":
        rng = factory(seed)
        draws = 0
        while draws < MAX_DRAWS and not all(
                c.resolved for c in combos.values()):
            word = rng.word()
            draws += 1
            digits = {"mod10": word % 10,
                      "scale10": word * 10 // rng.RANGE}
            for mode in modes:
                for rule in RULES:
                    combos[(mode, rule)].feed(digits[mode])
    else:  # py / java: modes consume the RNG differently
        for mode in modes:
            rng = factory(seed)
            draws = 0
            pair = [combos[(mode, rule)] for rule in RULES]
            while draws < MAX_DRAWS and not all(
                    c.resolved for c in pair):
                digit = rng.digit(mode)
                draws += 1
                for combo in pair:
                    combo.feed(digit)
    for combo in combos.values():
        if not combo.resolved:
            combo.truncated = True
    return combos


def run_stream(source, seed_sets, stats):
    for set_name, seeds in seed_sets.items():
        if set_name == "string":
            applicable = ["py_mt"]
        elif set_name == "java_ms":
            applicable = ["java48"]
        else:
            applicable = list(RNGS)
        for seed in seeds:
            for name in applicable:
                kind, factory, modes = RNGS[name]
                combos = evaluate(factory, kind, modes, seed)
                for mode in modes:
                    for rule in RULES:
                        combo = combos[(mode, rule)]
                        key = (source, name, mode, rule)
                        st = stats.setdefault(key, {
                            "trials": 0, "ge6": 0, "ge8": 0,
                            "ge10": 0, "full": 0, "max_prefix": -1,
                            "best_trial": -1, "truncated": 0})
                        trial = st["trials"]
                        st["trials"] += 1
                        if combo.prefix >= 6:
                            st["ge6"] += 1
                        if combo.prefix >= 8:
                            st["ge8"] += 1
                        if combo.prefix >= 10:
                            st["ge10"] += 1
                        if combo.prefix == len(TARGET):
                            st["full"] += 1
                        if combo.truncated:
                            st["truncated"] += 1
                        if combo.prefix > st["max_prefix"]:
                            st["max_prefix"] = combo.prefix
                            st["best_trial"] = trial


# --- Key lane -----------------------------------------------------------

def scalar_py_bits(seed):
    return random.Random(seed).getrandbits(256)


def scalar_py_bytes(seed):
    return int.from_bytes(random.Random(seed).randbytes(32), "big")


def scalar_mt_be(seed):
    rng = MTGenrand(seed)
    value = 0
    for _i in range(8):
        value = (value << 32) | rng.word()
    return value


def scalar_java_bytes(seed):
    rng = Java48(seed)
    value = 0
    for _chunk in range(8):  # nextBytes: LE bytes per int chunk
        word = rng.next32()
        for j in range(4):
            value = (value << 8) | ((word >> (8 * j)) & 0xFF)
    return value


def scalar_splitmix_be(seed):
    rng = Splitmix64(seed)
    value = 0
    for _i in range(4):
        value = (value << 64) | rng.word()
    return value


SCALAR_FNS = OrderedDict([
    ("py_bits", scalar_py_bits),
    ("py_bytes", scalar_py_bytes),
    ("mt_be", scalar_mt_be),
    ("java_bytes", scalar_java_bytes),
    ("splitmix_be", scalar_splitmix_be),
])


def oracle_runner(seed_sets, main_modes, string_modes, family):
    def run(h):
        for seed in seed_sets["minute"] + seed_sets["calendar"]:
            for mode in main_modes:
                h.check_scalar(SCALAR_FNS[mode](seed), family)
        for seed in seed_sets["string"]:
            for mode in string_modes:
                h.check_scalar(SCALAR_FNS[mode](seed), family)
        for seed in seed_sets["java_ms"]:
            h.check_scalar(scalar_java_bytes(seed), family)
    return run


# --- Self-test ----------------------------------------------------------

def self_test():
    # Known-answer vectors; a wrong reimplementation goes red
    # here instead of silently reporting a false closure.
    assert random.Random(0).random() == 0.8444218515250481
    mt = MTGenrand(5489)
    assert mt.word() == 3499211612, "mt vector 1"
    assert mt.word() == 581869302, "mt vector 2"
    assert Java48(0).next32() == 3139482720, "java vector"
    assert Glibc(1).word() == 1804289383, "glibc vector"
    assert Msvc(1).word() == 41, "msvc vector"
    assert Xorshift32(1).word() == 270369, "xorshift vector"
    assert Splitmix64(0).word() == 0xE220A8397B1DCDAF, \
        "splitmix vector"
    assert Minstd(1).word() == 48271, "minstd vector"
    assert Pcg32(42).word() == 0xA15C02B7, "pcg vector"
    assert 0 <= AnsiLcg(1).word() < 32768, "ansi range"
    for name, (kind, factory, modes) in RNGS.items():
        combos = evaluate(factory, kind, modes, 12345)
        assert len(combos) == 4, "combo count"
        for combo in combos.values():
            assert 0 <= combo.prefix <= len(TARGET), "prefix range"
    # Combo logic on synthetic digits (target starts 9,3,8,...).
    plain = Combo("none")
    for d in (9, 3, 0):
        plain.feed(d)
    assert plain.prefix == 2 and plain.resolved, "combo none"
    lag3 = Combo("lag3")
    for d in (9, 9, 3, 8, 2):
        lag3.feed(d)
    assert lag3.prefix == 4 and not lag3.resolved, "combo lag3"
    for mode, fn in SCALAR_FNS.items():
        value = fn(12345)
        assert value == fn(12345), "scalar deterministic"
        assert 0 <= value < (1 << 256), "scalar range"
    print("self_test_236=ok")


def main():
    self_test()
    real = build_seed_sets(2024)
    control = build_seed_sets(2023)
    assert epoch(datetime(2024, 12, 21, 4, 5,
                          tzinfo=timezone.utc)) == 1734753900, \
        "post epoch"

    stats = OrderedDict()
    run_stream("real", real, stats)
    run_stream("control", control, stats)
    total_trials = 0
    total_full = 0
    total_ge10 = 0
    for (source, name, mode, rule), st in stats.items():
        print("stream source={} rng={} mode={} rule={} "
              "trials={} ge6={} ge8={} ge10={} full={} "
              "max_prefix={} best_trial={} truncated={}".format(
                  source, name, mode, rule, st["trials"],
                  st["ge6"], st["ge8"], st["ge10"], st["full"],
                  st["max_prefix"], st["best_trial"],
                  st["truncated"]))
        total_trials += st["trials"]
        total_full += st["full"]
        total_ge10 += st["ge10"]
    print("stream_total trials={} ge10={} full={}".format(
        total_trials, total_ge10, total_full))
    assert total_trials == STREAM_TRIALS_TOTAL, "stream trials"

    real_modes = list(SCALAR_FNS)
    control_modes = ["py_bits", "mt_be", "java_bytes"]
    offers = (len(real["minute"]) + len(real["calendar"])) \
        * len(real_modes) + len(real["string"]) * 2 \
        + len(real["java_ms"]) \
        + (len(control["minute"]) + len(control["calendar"])) \
        * len(control_modes) + len(control["string"]) \
        + len(control["java_ms"])
    assert offers == ORACLE_OFFERS_TOTAL, "oracle offers"
    assert offers <= 20000, "oracle cap"

    families = OrderedDict([
        ("real_oracle", oracle_runner(
            real, real_modes, ["py_bits", "py_bytes"],
            "real_oracle")),
        ("control_oracle", oracle_runner(
            control, control_modes, ["py_bits"],
            "control_oracle")),
    ])
    code = harness.Harness(cap=20000).run(families)
    if total_full > 0:
        print("STREAM_FULL_MATCH")
        if code == 0:
            return 3
    return code


if __name__ == "__main__":
    sys.exit(main())
