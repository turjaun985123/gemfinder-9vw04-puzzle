"""Seat 228: residual cell 8 (agent-195) -- fragment encoding, L37-40.

Exact-declared-length census + feasible direct tests + MITM ranking
input update. Counts only: no fragment, candidate, scalar or key is
printed, logged, or put in an assertion message. Not run locally by
its author; CI is the judge, coordinator wires it.

Scope: grey extracts already declared by prior seat scripts --
cross seats 101-120, scan seats 121-129, mask seats 131-136/139
(seat 211's partition) -- captured by running each declaring seat's
own main() with its harness class replaced by a capture stub (seat
196/211 method), now also recording the declared oracle lanes per
offer. Only strings offered at exactly length 37, 38, 39 or 40 are
censused: this is the declared-length slice of seat 220's R1 tier.
Prefix-derived lengths (seat 211 tier B) are NOT promoted to
declared status here; mirror (214) and post-text/token-frame (215)
rows keep their batch-22 census and are unchanged by this seat.
Controls M/G/N/shuffled run the identical pipeline, reported
separately, never merged, never searched as fragments.

Tests, in order:
  1. Census: distinct exact-length strings and F_clean (distinct
     Base58-clean) per group/source/length and unioned, cap 20,000
     distinct census objects admitted real-first, length 40..37,
     then controls; truncated printed per cell (agent-220 D2).
  2. Direct oracle lanes where feasible: the complementary hash
     lanes (sha256, sha256d) that the declaring seats did NOT
     already apply to that exact string, oracle-checked through
     the programme harness under a 20,000-check cap, real first.
     A string offered only through the literal-WIF lane at length
     37-40 was never hash-checked at its declared length (the WIF
     lane is a no-op below 51 chars); a string already offered
     through both hash lanes contributes no new direct check and
     is counted as such. Direct completion enumeration of a
     fragment is NOT feasible under the cap at any length here
     (cheapest case L=40 interior is 2^21.681 candidates per
     fragment-placement, agent 218) and is priced, not run.
  3. Attainability gates: for every admitted Base58-clean string,
     every gated placement (prefix p=0,1 and checksum tail
     p=46-L..52-L, agent 218) is gate-tested exactly in integer
     arithmetic over the free-checksum superset
     X = C0 + k*2^40 + chk, 1 <= k < N, 0 <= chk < 2^32.
     Gate failure is a certain kill of that (fragment, placement)
     at zero search cost; gate pass is not signal (controls pass
     at the same rates) and only sizes the MITM append row.
     Interior placements p=2..45-L are attainable for every clean
     string by proof (agents 205/218) and counted, not tested.
  4. MITM ranking update rows (real source): per length, F_clean,
     ungated placements, giant exponent at baby cap b=26 and
     balanced total exponent (agent 220 section 1), gate-passer
     counts per gated placement, direct-completion exponent and
     its infeasibility under the cap, and subsumption counts
     (clean exact strings that are prefixes of longer clean exact
     strings from the same source -- dominated rows, agent 220 D6).
"""
import contextlib
import importlib.util
import io
import math
import os
import sys
import time
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness  # noqa: E402

CAP = 20000
LENGTHS = (40, 39, 38, 37)          # ranking / admission order
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
B58_VAL = dict((c, i) for i, c in enumerate(B58))
LOG2_58 = math.log2(58.0)
C0 = 0x80 * 2 ** 296 + 2 ** 32      # X = C0 + k*2^40 + chk (205)
DIRECT_LANES = ("sha256", "sha256d")

GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)


def is_clean(s):
    return all(c in B58_SET for c in s)


def b58_value(s):
    v = 0
    for c in s:
        v = v * 58 + B58_VAL[c]
    return v


def ceil_div(a, b):
    return -((-a) // b)


# --- Exact attainability gate over the free-checksum superset -------
# Fragment value v, length L, placement p in a total-char Base58
# string; X = c0 + k*2^a + chk, 1 <= k <= kmax, 0 <= chk < 2^b.
# Real parameters: total=52, a=40, b=32, c0=C0, kmax=N-1.
# For leading-part index i, X in [i*M+A, i*M+B] with M=58^(total-p),
# A=v*58^s, B=A+58^s-1, s=total-p-L, gives a k-interval
# [ceil(n_i/2^a), floor((n_i+58^s+2^b-2)/2^a)],
# n_i = i*M + A - c0 - 2^b + 1.  Successive i shift the interval by
# M/2^a; the fractional part has period R = 2^max(0, a-(total-p))
# (58 = 2*29), so within a residue class mod R the interval count
# is invariant and endpoints shift by the integer class step
# R*M/2^a.  A class therefore passes iff its count is >= 1 and some
# class interval overlaps [1, kmax]; when the class step is
# <= kmax (asserted for the real parameters) that overlap exists
# iff the first class interval starts at or below kmax and the
# last ends at or above 1 -- otherwise consecutive intervals would
# have to jump over the whole k range.  Small i-ranges are simply
# enumerated.  Gate failure under this superset (checksum free)
# is a certain kill; gate pass claims only possible attainability.

def gate_pass(length, p, v, total=52, a=40, b=32, c0=C0,
              kmax=harness.N - 1):
    s = total - p - length
    assert s >= 0 and 0 <= v < 58 ** length, "gate geometry"
    m = 58 ** (total - p)
    lo_x = v * 58 ** s
    hi_x = lo_x + 58 ** s - 1
    x_min = c0 + (1 << a)                       # k=1, chk=0
    x_max = c0 + kmax * (1 << a) + (1 << b) - 1
    i_min = max(0, ceil_div(x_min - hi_x, m))
    i_max = (x_max - lo_x) // m
    if i_max < i_min:
        return False

    def k_interval(i):
        n = i * m + lo_x - c0 - (1 << b) + 1
        return (ceil_div(n, 1 << a),
                (n + 58 ** s + (1 << b) - 2) // (1 << a))

    def interval_passes(i):
        klo, khi = k_interval(i)
        return klo <= khi and khi >= 1 and klo <= kmax

    if i_max - i_min <= 128:
        return any(interval_passes(i) for i in range(i_min, i_max + 1))
    r_classes = 1 << max(0, a - (total - p))
    class_step = r_classes * m // (1 << a)
    assert r_classes * m % (1 << a) == 0, "class step integer"
    assert class_step <= kmax, "class step within k range"
    for c in range(r_classes):
        first = i_min + ((c - i_min) % r_classes)
        if first > i_max:
            continue
        last = first + ((i_max - first) // r_classes) * r_classes
        klo_first, khi_first = k_interval(first)
        if khi_first - klo_first + 1 < 1:
            continue                            # count 0 in this class
        _klo_last, khi_last = k_interval(last)
        if klo_first <= kmax and khi_last >= 1:
            return True
    return False


def placements(length):
    """(interior, gated) placement lists, agent 218 geometry."""
    interior = list(range(2, 46 - length))
    gated = [p for p in range(0, 53 - length) if p not in interior]
    return interior, gated


def self_test():
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 alphabet"
    assert is_clean("1" * 40) and not is_clean("0" * 40), "clean gate"
    assert b58_value("1") == 0 and b58_value("21") == 58, "b58 value"
    expected_interior = {37: 7, 38: 6, 39: 5, 40: 4}
    for length in LENGTHS:
        interior, gated = placements(length)
        assert len(interior) == expected_interior[length], "interior"
        assert len(gated) == 9, "gated count"
        assert interior == list(range(2, 46 - length)), "interior set"
        # Direct completion infeasible under the cap even for one
        # fragment at one interior placement (agent 218 mu values).
        mu = 256.0 - LOG2_58 * length
        assert mu > math.log2(CAP), "direct completion over cap"
    # Synthetic real-parameter gate: a fragment cut from a synthetic
    # WIF value must pass every gated placement at every length.
    k_syn = 0x1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF1234567890ABCD
    x_syn = C0 + k_syn * 2 ** 40 + 0xDEADBEEF
    digits = []
    x = x_syn
    while x:
        x, rem = divmod(x, 58)
        digits.append(B58[rem])
    wif_syn = "".join(reversed(digits)).rjust(52, "1")
    assert len(wif_syn) == 52, "synthetic wif length"
    for length in LENGTHS:
        _interior, gated = placements(length)
        for p in gated:
            v = b58_value(wif_syn[p:p + length])
            assert gate_pass(length, p, v), "synthetic fragment gate"
    # Small-analogue brute force: gate_pass must match exhaustive
    # existence over k and chk for sampled fragment values.
    total, a, b, c0, kmax = 6, 4, 3, 123456789, 2000
    for length in (3, 4):
        for p in range(0, total - length + 1):
            s = total - p - length
            attainable = set()
            for k in range(1, kmax + 1):
                for chk in range(1 << b):
                    x = c0 + k * (1 << a) + chk
                    attainable.add((x // 58 ** s) % 58 ** length)
            probes = set(range(0, 58 ** length, 997)) | attainable
            for v in probes:
                got = gate_pass(length, p, v, total=total, a=a, b=b,
                                c0=c0, kmax=kmax)
                assert got == (v in attainable), "gate brute analogue"
    print("gate_self_test=ok")


# --- Capture of declaring seats (seat 211 stub + declared lanes) ----

def load_seat(filename):
    path = os.path.join(HERE, filename)
    name = "seat_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Capture:
    """Harness stub: records offered strings and lanes, checks none."""

    def __init__(self):
        self.offers = []          # (family, string, lanes tuple)
        self.scalar_offers = 0
        self.seen = set()
        self.stats = OrderedDict()

    def check_string(self, s, family, lanes=("sha256",)):
        self.offers.append((family, s, tuple(lanes)))

    def check_strings(self, strings, family, lanes=("sha256",)):
        for s in strings:
            self.check_string(s, family, lanes=lanes)

    def check_scalar(self, scalar, family):
        self.scalar_offers += 1

    def check_scalars(self, scalars, family):
        for _scalar in scalars:
            self.scalar_offers += 1

    def scan_range(self, lo, hi, family, dedupe=True):
        raise AssertionError("unexpected scan_range in census capture")

    def report(self):
        return None

    def run(self, families):
        if hasattr(families, "items"):
            runners = list(families.values())
        else:
            runners = [runner for _name, runner in families]
        for runner in runners:
            runner(self)
        return 0


class CaptureRun(Capture):
    last_capture = None

    def __init__(self, cap=CAP):
        Capture.__init__(self)
        self.cap = cap
        CaptureRun.last_capture = self


def capture_seat(filename):
    module = load_seat(filename)
    patched = []
    harness_mod = getattr(module, "harness", None)
    if harness_mod is not None and hasattr(harness_mod, "Harness"):
        patched.append((harness_mod, "Harness", harness_mod.Harness))
        harness_mod.Harness = CaptureRun
        if hasattr(harness_mod, "self_test"):
            patched.append((harness_mod, "self_test",
                            harness_mod.self_test))
            harness_mod.self_test = lambda: None
    if hasattr(module, "Harness"):
        patched.append((module, "Harness", module.Harness))
        module.Harness = CaptureRun
    CaptureRun.last_capture = None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = module.main()
    finally:
        for obj, attr, original in reversed(patched):
            setattr(obj, attr, original)
    assert rc in (0, None), "seat main return code"
    capture = CaptureRun.last_capture
    assert capture is not None, "capture present"
    return capture


def main():
    self_test()

    # distinct[(group, source, length)] -> OrderedDict of strings
    # declared_lanes[(source, string)] -> set of lanes already applied
    distinct = {}
    declared_lanes = {}
    offers = {}
    scalar_offers = 0
    unknown_families = {}

    def bucket(group, source, length):
        key = (group, source, length)
        if key not in distinct:
            distinct[key] = OrderedDict()
        return distinct[key]

    for group, seats, suffix in GROUPS:
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            for family, s, lanes in capture.offers:
                if family not in SOURCES:
                    unknown_families[family] = \
                        unknown_families.get(family, 0) + 1
                    continue
                if len(s) not in LENGTHS:
                    continue
                offers[(group, family, len(s))] = \
                    offers.get((group, family, len(s)), 0) + 1
                bucket(group, family, len(s))[s] = None
                declared_lanes.setdefault((family, s), set()).update(lanes)
            print("capture group={} seat={} offers={} "
                  "scalar_offers_ignored={}".format(
                      group, seat, len(capture.offers),
                      capture.scalar_offers))
    for family in sorted(unknown_families):
        print("unknown_family family={} offers={}".format(
            family, unknown_families[family]))
    print("excluded group=mirror reason=seat214_partition_unchanged")
    print("excluded group=post_text_token_frame "
          "reason=seat215_partition_unchanged")
    print("excluded tier=prefix_derived "
          "reason=not_declared_length_seat211_tierB")

    # Unions per (source, length) over groups, first-seen order.
    union = {}
    for source in SOURCES:
        for length in LENGTHS:
            merged = OrderedDict()
            for group, _seats, _suffix in GROUPS:
                for s in distinct.get((group, source, length), ()):
                    merged[s] = None
            union[(source, length)] = merged

    # Cap admission: real first, length 40..37, then controls.
    admitted = {}            # (source, length) -> OrderedDict
    truncated = {}
    admission_order = []     # (source, length, string)
    for source in SOURCES:
        for length in LENGTHS:
            key = (source, length)
            admitted[key] = OrderedDict()
            truncated[key] = 0
            for s in union[key]:
                if len(admission_order) < CAP:
                    admitted[key][s] = None
                    admission_order.append((source, length, s))
                else:
                    truncated[key] += 1

    def clean_strings(source, length):
        return [s for s in admitted[(source, length)] if is_clean(s)]

    # Census rows: per group, then union headline for every cell.
    for group, _seats, _suffix in GROUPS:
        for source in SOURCES:
            for length in LENGTHS:
                strings = distinct.get((group, source, length))
                if not strings:
                    continue
                censused = [s for s in strings
                            if s in admitted[(source, length)]]
                f_clean = sum(1 for s in censused if is_clean(s))
                rate = (f_clean / len(censused)) if censused else 0.0
                print("group_row group={} source={} length={} "
                      "offers={} distinct_generated={} "
                      "distinct_censused={} F_clean={} "
                      "clean_rate={:.4f}".format(
                          group, source, length,
                          offers.get((group, source, length), 0),
                          len(strings), len(censused), f_clean, rate))
    for source in SOURCES:
        for length in LENGTHS:
            key = (source, length)
            censused = admitted[key]
            f_clean = len(clean_strings(source, length))
            rate = (f_clean / len(censused)) if censused else 0.0
            print("union source={} length={} distinct_generated={} "
                  "distinct_censused={} F_clean={} clean_rate={:.4f} "
                  "truncated={}".format(
                      source, length, len(union[key]), len(censused),
                      f_clean, rate, truncated[key]))

    # Declared-lane coverage over admitted distinct strings.
    for source in SOURCES:
        for length in LENGTHS:
            counts = dict((lane, 0) for lane in
                          ("sha256", "sha256d", "wif", "other",
                           "both_hash", "no_hash"))
            for s in admitted[(source, length)]:
                lanes = declared_lanes.get((source, s), set())
                for lane in ("sha256", "sha256d", "wif"):
                    if lane in lanes:
                        counts[lane] += 1
                if lanes - {"sha256", "sha256d", "wif"}:
                    counts["other"] += 1
                if {"sha256", "sha256d"} <= lanes:
                    counts["both_hash"] += 1
                if not ({"sha256", "sha256d"} & lanes):
                    counts["no_hash"] += 1
            print("declared_lanes source={} length={} sha256={} "
                  "sha256d={} wif={} other={} both_hash={} "
                  "no_hash={}".format(
                      source, length, counts["sha256"],
                      counts["sha256d"], counts["wif"], counts["other"],
                      counts["both_hash"], counts["no_hash"]))

    # Direct oracle lanes: complementary hash lanes only, cap-bound.
    harness.self_test()
    h = harness.Harness(cap=CAP)
    h._started = time.monotonic()
    direct_offered = 0
    try:
        for source, length, s in admission_order:
            lanes = declared_lanes.get((source, s), set())
            for lane in DIRECT_LANES:
                if lane in lanes:
                    continue
                direct_offered += 1
                h.check_string(
                    s, "direct_{}_L{}_{}".format(source, length, lane),
                    lanes=(lane,))
    except harness.HitFound as exc:
        h.report()
        print("direct_offered={}".format(direct_offered))
        print("HIT" if exc.kind == "hit" else "RELATION_HIT")
        return 2
    h.report()
    print("direct_offered={} direct_cap={}".format(direct_offered, CAP))

    # Attainability gates over admitted clean strings, all sources.
    gate_passers = {}        # (source, length, p) -> count
    for source in SOURCES:
        for length in LENGTHS:
            interior, gated = placements(length)
            clean = clean_strings(source, length)
            for p in gated:
                passed = sum(1 for s in clean
                             if gate_pass(length, p, b58_value(s)))
                gate_passers[(source, length, p)] = passed
                regime = "prefix" if p <= 1 else "tail"
                print("gate source={} length={} placement={} "
                      "regime={} F_clean={} gate_pass={} "
                      "gate_fail={}".format(
                          source, length, p, regime, len(clean),
                          passed, len(clean) - passed))
            print("gate_interior source={} length={} placements={} "
                  "F_clean={} gate_pass={} method=proof".format(
                      source, length, len(interior), len(clean),
                      len(clean) * len(interior)))

    # Subsumption: clean exact strings dominated by a longer clean
    # exact string from the same source (prefix relation, D6).
    for source in SOURCES:
        longer_prefixes = set()
        for length in LENGTHS:
            clean = clean_strings(source, length)
            dominated = sum(1 for s in clean if s in longer_prefixes)
            print("subsumption source={} length={} F_clean={} "
                  "prefix_of_longer_clean={} undominated={}".format(
                      source, length, len(clean), dominated,
                      len(clean) - dominated))
            for s in clean:
                for shorter in LENGTHS:
                    if shorter < length:
                        longer_prefixes.add(s[:shorter])

    # MITM ranking update rows, real source (agent 220 section 1/4).
    # R0 frozen Run A is untouched; these rows refine R1's grey
    # exact-declared slice, length 40 first, gated appends priced
    # by their measured gate-passer counts.
    for length in LENGTHS:
        interior, gated = placements(length)
        f_clean = len(clean_strings("real", length))
        mu = 256.0 - LOG2_58 * length
        if f_clean > 0:
            log_f = math.log2(f_clean)
            log_p = math.log2(len(interior))
            giant_b26 = log_f + log_p + mu - 26.0
            b_bal = min(26.0, max(0.0, 0.5 * (log_f + log_p + mu)))
            total = math.log2(2.0 ** (log_p + b_bal) +
                              2.0 ** (log_f + log_p + mu - b_bal))
            direct_exp = log_f + log_p + mu
        else:
            giant_b26 = total = direct_exp = float("-inf")
        gated_pass_total = sum(gate_passers[("real", length, p)]
                               for p in gated)
        print("ranking tier=R1_exact_grey length={} F_clean={} "
              "ungated_placements={} mu={:.3f} giant_b26={:.3f} "
              "balanced_total={:.3f} gated_placements={} "
              "gated_gate_passers={} direct_completion_exp={:.3f} "
              "direct_feasible_under_cap=0 truncated={}".format(
                  length, f_clean, len(interior), mu, giant_b26,
                  total, len(gated), gated_pass_total, direct_exp,
                  truncated[("real", length)]))

    print("total census_objects_admitted={} cap={} truncated={} "
          "scalar_offers_ignored={}".format(
              len(admission_order), CAP, sum(truncated.values()),
              scalar_offers))
    return 0


if __name__ == "__main__":
    sys.exit(main())
