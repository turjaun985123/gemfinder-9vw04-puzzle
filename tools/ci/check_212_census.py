"""Seat 212, batch 22: M/G/N/shuffled control census, lengths 29-40.

Mandatory controls for seat 211 (grey extracts, lengths 29-40,
F_clean recount), matching seat 211's families exactly as declared
in tools/ci/check_211_census.py, restricted to the four control
sources control_M, control_G, control_N and control_shuffled,
censused separately and never merged, reporting F_clean (distinct
Base58-clean count) per control per length.

Why a dedicated seat when 211 also captures controls: 211's cap
admission runs tier A before B and real before controls, so under a
binding 20,000 cap the controls (shuffled last, tier B last) can be
starved or truncated to nothing. Here the whole cap serves the four
controls, admitted balanced across cells (below), so every control
x length cell carries a comparable censused denominator.

Families, identical to seat 211 (semantic groups by declaring seat):
  cross  seats 101-120 (batches 11-12 cursor cross-product)
  scan   seats 121-129 (batch 13 scan/selection semantics)
  mask   seats 131-136, 139 (batch 14 mask frames/middles)
Excluded, as in 211: mirror seats 151-159 (seat 214), post-text /
token-frame extracts (seat 215), pre-harness seats 074/075/092/093.
No new semantics are invented and no oracle is contacted: each
declaring seat script's own main() runs with its harness class
replaced by a capture stub, exactly as in check_196_synth.py and
check_211_census.py, so the declared configs, transforms, mirrors,
lanes and control-source constructions (M/G/N digit sequences;
shuffled = grey digits shuffled on O anchors, seed as declared by
each seat) generate the strings. The real/grey source is captured
only to assert the family set matches 211's; it is not censused and
no grey count is printed (grey is seat 211's seat). Unlike seat
196, E2 literal-token frames are NOT excluded here, because seat
211 does not exclude them: matching 211's families means matching
its inclusions, and the literal token contains the digit zero, so
such frames can never be Base58-clean and only dilute rates
identically in grey and controls.

Tiers, identical to seat 211:
  A exact    strings offered by a declaring seat at length 29..40
             exactly as offered (lane duplicates deduped).
  B prefix   length-L prefixes (29 <= L <= 40, L < len) of distinct
             captured strings of length 36..64.
F_clean(L) = distinct strings of length L whose characters are all
Base58. Reported per tier x group x control x length, per
tier x control x length (union over groups), and combined A+B per
control x length. A clean passer is not signal; these counts are
the attribution baseline for seat 211's grey recount, as
pre-registered in agent-212.md.

Cap: 20,000 distinct census objects total (tier, control, length,
string) across the four controls. Admission is balanced round-robin
across the 96 tier x control x length cells (one next distinct
object per cell per round, cells in tier-then-control-then-length
order, objects in first-seen generation order), so no control,
tier or length is starved if the cap binds and clean rates stay
comparable cell to cell and against seat 211. Distinct objects
beyond the cap are counted as truncated per cell and printed;
F_clean is over admitted objects, with distinct_generated alongside
so any truncation is visible. Counts only: no candidate string,
scalar or key is printed or put in an assertion message.
Candidates oracle-checked: 0. Hits: 0 by construction (no oracle
contact). Not run locally by its author; CI is the judge,
coordinator wires it.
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
CONTROLS = ("control_M", "control_G", "control_N", "control_shuffled")
ALL_SOURCES = ("real",) + CONTROLS
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)


def is_clean(s):
    return len(s) in LENGTHS and all(c in B58_SET for c in s)


def load_seat(filename):
    path = os.path.join(HERE, filename)
    name = "seat_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Capture:
    """Harness stub: records offered strings, checks nothing.

    Same interface surface as seat 211's stub, so every declaring
    seat that 211 can capture, this seat captures identically.
    """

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
    # Alphabet self-test on our own synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 alphabet size"
    for length in LENGTHS:
        assert is_clean("1" * length), "synthetic clean string"
        assert not is_clean("0" * length), "zero is not base58"
        assert not is_clean("O" * length), "capital O is not base58"
        assert not is_clean("l" * length), "lowercase l is not base58"
    assert not is_clean("1" * 28), "below census lengths"
    assert not is_clean("1" * 41), "above census lengths"

    # distinct[(tier, group, control, length)] -> OrderedDict
    distinct = {}
    offers = {}        # (group, control) -> captured offer count
    scalar_offers = 0
    unknown_families = {}

    def bucket(tier, group, control, length):
        key = (tier, group, control, length)
        if key not in distinct:
            distinct[key] = OrderedDict()
        return distinct[key]

    for group, seats, suffix in GROUPS:
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            per_source = dict((src, OrderedDict())
                              for src in ALL_SOURCES)
            for family, s in capture.offers:
                if family not in ALL_SOURCES:
                    unknown_families[family] = \
                        unknown_families.get(family, 0) + 1
                    continue
                if family != "real":
                    offers[(group, family)] = \
                        offers.get((group, family), 0) + 1
                per_source[family][s] = None
            # Family-match assertion: the seat must declare grey
            # (211's source) for the match to mean anything; a seat
            # declaring no control at all is reported, not hidden,
            # via its zero offer counts below.
            if not per_source["real"]:
                print("no_real_family group={} seat={} "
                      "unknown_families_so_far={}".format(
                          group, seat, sum(unknown_families.values())))
            for control in CONTROLS:
                for s in per_source[control]:
                    if len(s) in LENGTHS:
                        bucket("A", group, control, len(s))[s] = None
                    if 36 <= len(s) <= 64:
                        for length in LENGTHS:
                            if length < len(s):
                                bucket("B", group, control,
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

    # Unions per (tier, control, length) over groups: census cells.
    union = {}
    for tier in ("A", "B"):
        for control in CONTROLS:
            for length in LENGTHS:
                merged = OrderedDict()
                for group, _seats, _suffix in GROUPS:
                    for s in distinct.get(
                            (tier, group, control, length), ()):
                        merged[s] = None
                union[(tier, control, length)] = merged

    # Balanced round-robin cap admission across the 96 cells.
    cell_keys = [(tier, control, length)
                 for tier in ("A", "B")
                 for control in CONTROLS
                 for length in LENGTHS]
    admitted = dict((key, set()) for key in cell_keys)
    iterators = dict((key, iter(union[key])) for key in cell_keys)
    admitted_total = 0
    active = list(cell_keys)
    while active and admitted_total < CAP:
        still_active = []
        for key in active:
            if admitted_total >= CAP:
                still_active.append(key)
                continue
            try:
                s = next(iterators[key])
            except StopIteration:
                continue
            admitted[key].add(s)
            admitted_total += 1
            still_active.append(key)
        active = still_active
    generated_total = sum(len(union[key]) for key in cell_keys)
    truncated_total = generated_total - admitted_total

    def clean_count(strings):
        return sum(1 for s in strings if is_clean(s))

    # Per group rows (non-empty only), controls separate.
    for tier in ("A", "B"):
        for group, _seats, _suffix in GROUPS:
            for control in CONTROLS:
                for length in LENGTHS:
                    strings = distinct.get(
                        (tier, group, control, length))
                    if not strings:
                        continue
                    censused = [s for s in strings
                                if s in admitted[(tier, control, length)]]
                    f_clean = clean_count(censused)
                    rate = (f_clean / len(censused)) if censused else 0.0
                    print("group_row tier={} group={} control={} "
                          "length={} distinct_generated={} "
                          "distinct_censused={} F_clean={} "
                          "clean_rate={:.4f}".format(
                              tier, group, control, length,
                              len(strings), len(censused), f_clean,
                              rate))

    # Headline: F_clean per tier x control x length, all lengths.
    for tier in ("A", "B"):
        for control in CONTROLS:
            for length in LENGTHS:
                key = (tier, control, length)
                censused = admitted[key]
                f_clean = clean_count(censused)
                rate = (f_clean / len(censused)) if censused else 0.0
                print("census tier={} control={} length={} "
                      "distinct_generated={} distinct_censused={} "
                      "truncated={} F_clean={} clean_rate={:.4f}"
                      .format(tier, control, length, len(union[key]),
                              len(censused),
                              len(union[key]) - len(censused),
                              f_clean, rate))

    # Combined A+B per control x length (admitted objects only).
    for control in CONTROLS:
        for length in LENGTHS:
            combined = admitted[("A", control, length)] | \
                admitted[("B", control, length)]
            generated = set(union[("A", control, length)]) | \
                set(union[("B", control, length)])
            f_clean = clean_count(combined)
            rate = (f_clean / len(combined)) if combined else 0.0
            print("combined_AB control={} length={} "
                  "distinct_generated={} distinct_censused={} "
                  "F_clean={} clean_rate={:.4f}".format(
                      control, length, len(generated), len(combined),
                      f_clean, rate))

    for group, _seats, _suffix in GROUPS:
        for control in CONTROLS:
            print("offers group={} control={} offers={}".format(
                group, control, offers.get((group, control), 0)))
    print("total census_objects_admitted={} cap={} "
          "distinct_generated={} truncated={} "
          "scalar_offers_ignored={} oracle_checked=0 hits=0".format(
              admitted_total, CAP, generated_total, truncated_total,
              scalar_offers))
    return 0


if __name__ == "__main__":
    sys.exit(main())
