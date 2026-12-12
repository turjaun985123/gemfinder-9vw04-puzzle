"""Seat 211 census: grey extracts at lengths 29-40, F_clean recount.

Counts-only census of extract strings already declared by prior
seat scripts, at every length 29..40, extending seat 196's
length-36-only census (tier12 F_clean=66, grand F_clean=169, real;
controls equal or higher). No new semantics are invented and no
oracle is contacted: each prior seat script's own main() is run
with its harness class replaced by a capture stub, exactly as in
check_196_synth.py, so the declared configs generate the strings.

Scope (semantic groups, by declaring seat):
  cross  seats 101-120 (batches 11-12 cursor cross-product)
  scan   seats 121-129 (batch 13 scan/selection semantics)
  mask   seats 131-136, 139 (batch 14 mask frames/middles)
Excluded, labelled not hidden: mirror seats 151-159 (seat 214's
partition), post-text/token-frame extracts (seat 215), pre-harness
seats 074/075/092/093 (their families were partitioned into and
superseded by seats 101-129; they have no capture-stub interface),
and rainbow/generator/shanks/MITM scripts (not grey-extract
semantics). Controls M/G/N/shuffled are captured where the
declaring seat offers them and reported separately, never merged;
seat 212 owns the dedicated control census.

Tiers:
  A exact    strings offered by a declaring seat at length 29..40
             exactly as offered (all transforms/mirrors/lanes as
             offered; lane duplicates deduped).
  B prefix   length-L prefixes (29 <= L <= 40, L < len) of distinct
             captured strings of length 36..64. Nested-prefix
             length semantics are declared by seats 121/122/125/129
             (lengths are prefixes of one longer extract), so a
             prefix at an undeclared length is the same declared
             semantics read at that length, not a new config.
             Tiling a 20-char extract up to 29..40 is NOT
             generalised here: it enters only where a seat itself
             offered the tiled length (tier A/B as captured).

F_clean(L) = distinct strings of length L whose characters are
all Base58 -- the only charset gate for an interior WIF fragment
(seat 190). Reported per tier x group x source x length, per
tier x source x length (union over groups), and combined A+B per
source x length. This sizes later fragment pricing (seats
216/217); a clean passer is not signal, controls are the
attribution baseline, as pre-registered in agent-211.md.

Cap: 20,000 distinct census objects total (tier, source, length,
string), admitted in pre-declared order: tier A before B; within
a tier real, control_M, control_G, control_N, control_shuffled;
then length 29..40. Distinct objects beyond the cap are counted
as truncated per tier/source/length and printed; F_clean values
are over admitted objects, with distinct_generated alongside so
any truncation is visible. Counts only: no candidate string,
scalar or key is printed or put in an assertion message.
Candidates oracle-checked: 0. Not run locally by its author;
CI is the judge.
"""
import contextlib
import importlib.util
import io
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000
LENGTHS = tuple(range(29, 41))
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
GREY_DIGITS = "10219675314392290314"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)


def is_clean(s):
    return all(c in B58_SET for c in s)


def load_seat(filename):
    path = os.path.join(HERE, filename)
    name = "seat_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Capture:
    """Harness stub: records offered strings, checks nothing."""

    def __init__(self):
        self.offers = []          # (family, string)
        self.scalar_offers = 0
        self.seen = set()         # some seats seed dedupe state
        self.stats = OrderedDict()

    def check_string(self, s, family, lanes=("sha256",)):
        self.offers.append((family, s))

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
    """Replacement harness class; the instance is the capture."""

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
    # Alphabet / grey self-tests on synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 alphabet size"
    assert len(GREY_DIGITS) == 20 and GREY_DIGITS.isdigit(), "grey digits"
    assert is_clean("1" * 36), "synthetic clean string"
    assert not is_clean("0" * 36), "zero is not base58"
    assert not is_clean("O" * 36), "capital O is not base58"

    # distinct[(tier, group, source, length)] -> OrderedDict of strings
    distinct = {}
    offers = {}        # (group, source) -> captured offer count
    scalar_offers = 0
    unknown_families = {}

    def bucket(tier, group, source, length):
        key = (tier, group, source, length)
        if key not in distinct:
            distinct[key] = OrderedDict()
        return distinct[key]

    for group, seats, suffix in GROUPS:
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            # Dedupe captured strings per source before deriving
            # prefixes, so lane/transform repeats cost nothing.
            per_source = dict((src, OrderedDict()) for src in SOURCES)
            for family, s in capture.offers:
                if family not in SOURCES:
                    unknown_families[family] = \
                        unknown_families.get(family, 0) + 1
                    continue
                offers[(group, family)] = \
                    offers.get((group, family), 0) + 1
                per_source[family][s] = None
            for source in SOURCES:
                for s in per_source[source]:
                    if len(s) in LENGTHS:
                        bucket("A", group, source, len(s))[s] = None
                    if 36 <= len(s) <= 64:
                        for length in LENGTHS:
                            if length < len(s):
                                bucket("B", group, source,
                                       length)[s[:length]] = None
            print("capture group={} seat={} offers={} "
                  "scalar_offers_ignored={}".format(
                      group, seat, len(capture.offers),
                      capture.scalar_offers))
    for family in sorted(unknown_families):
        print("unknown_family family={} offers={}".format(
            family, unknown_families[family]))
    print("excluded group=mirror seats=151-159 reason=seat214_partition")
    print("excluded group=post_text reason=seat215_partition")
    print("excluded seats=074,075,092,093 "
          "reason=pre_harness_superseded_by_101_129")

    # Unions per (tier, source, length) over groups.
    union = {}
    for tier in ("A", "B"):
        for source in SOURCES:
            for length in LENGTHS:
                merged = OrderedDict()
                for group, _seats, _suffix in GROUPS:
                    for s in distinct.get((tier, group, source, length),
                                          ()):
                        merged[s] = None
                union[(tier, source, length)] = merged

    # Cap admission over union objects, pre-declared order.
    admitted = dict((key, set()) for key in union)
    truncated = dict((key, 0) for key in union)
    admitted_total = 0
    for tier in ("A", "B"):
        for source in SOURCES:
            for length in LENGTHS:
                key = (tier, source, length)
                for s in union[key]:
                    if admitted_total < CAP:
                        admitted[key].add(s)
                        admitted_total += 1
                    else:
                        truncated[key] += 1
    truncated_total = sum(truncated.values())

    def clean_count(strings):
        return sum(1 for s in strings if is_clean(s))

    # Per group rows (non-empty only).
    for tier in ("A", "B"):
        for group, _seats, _suffix in GROUPS:
            for source in SOURCES:
                for length in LENGTHS:
                    strings = distinct.get((tier, group, source, length))
                    if not strings:
                        continue
                    censused = [s for s in strings
                                if s in admitted[(tier, source, length)]]
                    f_clean = clean_count(censused)
                    rate = (f_clean / len(censused)) if censused else 0.0
                    print("group_row tier={} group={} source={} "
                          "length={} distinct_generated={} "
                          "distinct_censused={} F_clean={} "
                          "clean_rate={:.4f}".format(
                              tier, group, source, length, len(strings),
                              len(censused), f_clean, rate))

    # Headline recount: union per tier/source/length, all lengths.
    for tier in ("A", "B"):
        for source in SOURCES:
            for length in LENGTHS:
                key = (tier, source, length)
                censused = admitted[key]
                print("union tier={} source={} length={} "
                      "distinct_generated={} distinct_censused={} "
                      "F_clean={} truncated={}".format(
                          tier, source, length, len(union[key]),
                          len(censused), clean_count(censused),
                          truncated[key]))

    # Combined A+B per source/length (admitted objects only).
    for source in SOURCES:
        for length in LENGTHS:
            combined = admitted[("A", source, length)] | \
                admitted[("B", source, length)]
            generated = set(union[("A", source, length)]) | \
                set(union[("B", source, length)])
            print("combined_AB source={} length={} "
                  "distinct_generated={} distinct_censused={} "
                  "F_clean={}".format(
                      source, length, len(generated), len(combined),
                      clean_count(combined)))

    for group, _seats, _suffix in GROUPS:
        for source in SOURCES:
            print("offers group={} source={} offers={}".format(
                group, source, offers.get((group, source), 0)))
    print("total census_objects_admitted={} cap={} truncated={} "
          "scalar_offers_ignored={} oracle_checked=0".format(
              admitted_total, CAP, truncated_total, scalar_offers))
    return 0


if __name__ == "__main__":
    sys.exit(main())
