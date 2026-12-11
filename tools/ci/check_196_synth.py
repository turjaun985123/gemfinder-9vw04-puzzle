"""Seat 196 census: Base58-clean 36-char objects for the seat-190 lane.

Executes step 1 of agent 190 section 2 in CI: a counts-only
Base58-clean census of (tier 1) all batch-13 declared 36-char
extracts, seats 121-129, and (tier 2) batch-14 repaired-token mask
frames head6 + 9vwo4 + middle20 + 9vwo4 with canonical
head6 = middle[:6], over the union of middles implemented by seats
131-136 and 139 (agent 130 admitted middles; seat 139's
24-mechanism subset is the floor, not the ceiling), plus (tier 3,
labelled extension) seat 132 head-rule repaired frames and seat 134
length-36 repaired placement frames. Real, control_M, control_G,
control_N and control_shuffled are censused separately, never
merged. F = distinct Base58-clean count is the only gate for
interior fragment placement p = 2..9 (agent 190 section 1).

Reconstruction, no re-derivation: batch-13 objects are captured by
running each seat script's own main() with its harness class
replaced by a capture stub, so the exact declared configs,
transforms, mirrors, lengths and source constructions generate the
strings and nothing is oracle-checked. A captured 36-char string
offered only through the sha256 lane with the literal token in both
frame slots is the seat's E2 mask frame, not a direct extract; it
is counted separately (it contains the digit zero, so it can never
be Base58-clean) and excluded from the extract census. Direct
36-char extracts also reach the capture through their sha256d /
decimal lanes where a seat has them, so the 074-overlap exclusions
of single encoding lanes do not remove any declared extract.
Batch-14 middles come from each seat module's own middles function
fed by that module's own source construction; seats 137, 138 and
140 are analysis/synthesis with no middle-generating script.

Counts only: no candidate string, scalar or key is printed, logged
or put in an assertion message. Candidates oracle-checked: 0.
Cap: 20,000 distinct census objects total (real + controls),
admitted in pre-declared tier order (tier 1, then 2, then 3;
within a tier real, M, G, N, shuffled); distinct objects beyond
the cap are counted as truncated and printed. Not run locally by
its author; CI is the judge.
"""
import contextlib
import importlib.util
import io
import math
import os
import random
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
SOURCE_LETTER = {"real": "O", "control_M": "M", "control_G": "G",
                 "control_N": "N", "control_shuffled": "O"}
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
TOKEN_LITERAL = "9vw04"
TOKEN_REPAIRED = "9vwo4"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

B13_SEATS = (121, 122, 123, 124, 125, 126, 127, 128, 129)
B14_CANONICAL_SEATS = (131, 132, 133, 134, 135, 136, 139)


def is_clean(s):
    return len(s) == 36 and all(c in B58_SET for c in s)


def load_seat(filename):
    path = os.path.join(HERE, filename)
    name = "seat_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --- Batch 13: capture each seat's own generation -------------------

class Capture:
    """Harness stub: records offered strings, checks nothing."""

    def __init__(self):
        self.offers = []          # (family, string, lanes tuple)
        self.scalar_offers = 0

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


class CaptureRun:
    """Replacement harness class: run families into a Capture."""

    last_capture = None

    def __init__(self, cap=CAP):
        self.cap = cap
        self.seen = set()

    def run(self, families):
        capture = Capture()
        for _name, runner in families.items():
            runner(capture)
        CaptureRun.last_capture = capture
        return 0


def capture_batch13_seat(seat):
    module = load_seat("check_{}_scan.py".format(seat))
    original = module.harness.Harness
    module.harness.Harness = CaptureRun
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = module.main()
    finally:
        module.harness.Harness = original
    assert rc == 0, "seat main return code"
    capture = CaptureRun.last_capture
    assert capture is not None, "capture present"

    per_source = dict((src, OrderedDict()) for src in SOURCES)
    e2_per_source = dict((src, OrderedDict()) for src in SOURCES)
    offers = dict((src, 0) for src in SOURCES)
    e2_offers = dict((src, 0) for src in SOURCES)
    for family, s, lanes in capture.offers:
        assert family in SOURCES, "declared source family"
        if len(s) != 36:
            continue
        literal_frame = (s[6:11] == TOKEN_LITERAL
                         and s[31:36] == TOKEN_LITERAL)
        if literal_frame and lanes == ("sha256",):
            e2_offers[family] += 1
            e2_per_source[family][s] = None
        else:
            offers[family] += 1
            per_source[family][s] = None
    return per_source, offers, e2_per_source, e2_offers, \
        capture.scalar_offers


# --- Batch 14: middles from each seat's own generator ---------------

def shuffled_digits(grey_digits):
    digits = list(grey_digits)
    random.Random(SHUFFLE_SEED).shuffle(digits)
    assert sorted(digits) == sorted(grey_digits), "shuffle permutation"
    return digits


def check_grey(digits):
    assert "".join(str(d) for d in digits) == GREY_DIGITS, \
        "grey digits reconstruction"


def middles_131(module, source):
    letter = SOURCE_LETTER[source]
    digits, anchors = module.source_data(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    return module.middles_for(digits, anchors, letter), digits


def middles_132(module, source):
    letter = SOURCE_LETTER[source]
    digits, anchors, colour = module.source_for(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    named = module.middles_for(digits, anchors, colour)
    return [middle for _name, middle in named], digits


def middles_133(module, source):
    letter = SOURCE_LETTER[source]
    digits = module.digits_for(letter)
    anchors = module.anchors_for(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    named, _dropped_names = module.middles_for(digits, anchors)
    return [middle for _name, middle in named], digits


def middles_134(module, source):
    letter = SOURCE_LETTER[source]
    digits = module.digits_for(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    return module.middles_for(letter, digits), digits


def middles_135(module, source):
    letter = SOURCE_LETTER[source]
    digits, anchors = module.source_data(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    return module.middles_of(digits, anchors), digits


def middles_136(module, source):
    letter = SOURCE_LETTER[source]
    digits = module.digits_for(letter)
    anchors = module.anchors_for(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    named = module.middles_for(digits, anchors)
    return list(named.values()), digits


def middles_139(module, source):
    letter = SOURCE_LETTER[source]
    digits, anchors = module.source_data(letter)
    if source == "real":
        check_grey(digits)
    if source == "control_shuffled":
        digits = shuffled_digits(digits)
    middles = [mech(digits, anchors)
               for mech in module.MECHANISMS.values()]
    return middles, digits


MIDDLE_ADAPTERS = {
    131: middles_131,
    132: middles_132,
    133: middles_133,
    134: middles_134,
    135: middles_135,
    136: middles_136,
    139: middles_139,
}


def canonical_frame(middle):
    frame = middle[:6] + TOKEN_REPAIRED + middle + TOKEN_REPAIRED
    assert len(frame) == 36, "canonical frame length"
    return frame


def admitted_middles(middles):
    """(exact-20 middles in generation order, dropped count)."""
    kept = []
    dropped = 0
    for middle in middles:
        if middle is None:
            dropped += 1
            continue
        assert len(middle) == 20, "exact-20 middle admission"
        kept.append(middle)
    return kept, dropped


# --- Census bookkeeping ----------------------------------------------

class Subsource:
    def __init__(self, tier, label):
        self.tier = tier
        self.label = label
        self.per_source = dict((src, OrderedDict()) for src in SOURCES)
        self.offers = dict((src, 0) for src in SOURCES)
        self.dropped = dict((src, 0) for src in SOURCES)

    def add(self, source, s):
        assert len(s) == 36, "census object length"
        self.offers[source] += 1
        self.per_source[source][s] = None


def union_strings(subsources, tiers, source):
    out = OrderedDict()
    for tier in tiers:
        for sub in subsources:
            if sub.tier != tier:
                continue
            for s in sub.per_source[source]:
                out[s] = None
    return out


def clean_count(strings):
    return sum(1 for s in strings if is_clean(s))


def main():
    # Alphabet self-test on our own synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 alphabet size"
    assert is_clean("1" * 36), "synthetic clean string"
    assert not is_clean("0" * 36), "zero is not base58"
    assert not is_clean("O" * 36), "capital O is not base58"
    assert is_clean(canonical_frame("1" * 20)), \
        "synthetic repaired frame clean"
    assert not is_clean("1" * 6 + TOKEN_LITERAL + "1" * 20
                        + TOKEN_LITERAL), "literal frame never clean"

    subsources = []

    # Tier 1: batch-13 declared 36-char extracts, seats 121-129.
    for seat in B13_SEATS:
        per_source, offers, e2_per_source, e2_offers, scalar_offers = \
            capture_batch13_seat(seat)
        sub = Subsource(1, "b13_seat{}".format(seat))
        sub.per_source = per_source
        sub.offers = offers
        subsources.append(sub)
        for source in SOURCES:
            e2_distinct = len(e2_per_source[source])
            e2_clean = clean_count(e2_per_source[source])
            assert e2_clean == 0, "literal E2 frame clean count"
            print("e2_literal_frames seat={} source={} offers36={} "
                  "distinct={} F_clean={}".format(
                      seat, source, e2_offers[source], e2_distinct,
                      e2_clean))
        print("capture seat={} scalar_offers_ignored={}".format(
            seat, scalar_offers))

    # Tier 2: batch-14 canonical repaired frames over union middles.
    b14_modules = {}
    b14_middles = {}   # (seat, source) -> (kept middles, digits)
    for seat in B14_CANONICAL_SEATS:
        module = load_seat("check_{}_mask.py".format(seat))
        b14_modules[seat] = module
        sub = Subsource(2, "b14_seat{}_canonical".format(seat))
        for source in SOURCES:
            middles, digits = MIDDLE_ADAPTERS[seat](module, source)
            kept, dropped = admitted_middles(middles)
            b14_middles[(seat, source)] = (kept, digits)
            sub.dropped[source] = dropped
            for middle in kept:
                sub.add(source, canonical_frame(middle))
        subsources.append(sub)
    for seat in (137, 138, 140):
        print("reconstruction seat={} status="
              "analysis_or_synthesis_no_middle_script".format(seat))

    # Tier 3 extension: seat 132 head-rule repaired frames.
    module132 = b14_modules[132]
    sub = Subsource(3, "b14_seat132_heads_ext")
    for source in SOURCES:
        kept, digits = b14_middles[(132, source)]
        for middle in kept:
            heads = module132.heads_for(digits, middle, TOKEN_REPAIRED)
            for _head_name, head in heads:
                frame = head + TOKEN_REPAIRED + middle + TOKEN_REPAIRED
                sub.add(source, frame)
    subsources.append(sub)

    # Tier 3 extension: seat 134 length-36 repaired placements.
    module134 = b14_modules[134]
    sub = Subsource(3, "b14_seat134_placements_ext")
    for source in SOURCES:
        kept, digits = b14_middles[(134, source)]
        digit_text = "".join(str(d) for d in digits)
        for middle in kept:
            for head_len in range(36 - 30 + 1):
                for filler in module134.FILLERS:
                    frame = module134.build_frame(
                        middle, digit_text, 36, head_len, filler,
                        TOKEN_REPAIRED)
                    sub.add(source, frame)
    subsources.append(sub)

    # Cap admission: distinct objects, pre-declared tier order.
    admitted = dict((src, set()) for src in SOURCES)
    truncated = dict((src, set()) for src in SOURCES)
    admitted_total = 0
    for tier in (1, 2, 3):
        for source in SOURCES:
            for sub in subsources:
                if sub.tier != tier:
                    continue
                for s in sub.per_source[source]:
                    if s in admitted[source] \
                            or s in truncated[source]:
                        continue
                    if admitted_total < CAP:
                        admitted[source].add(s)
                        admitted_total += 1
                    else:
                        truncated[source].add(s)
    truncated_total = sum(len(truncated[src]) for src in SOURCES)

    # Per-subsource census (censused = admitted under the cap).
    for sub in subsources:
        for source in SOURCES:
            distinct = sub.per_source[source]
            censused = [s for s in distinct if s in admitted[source]]
            f_clean = clean_count(censused)
            rate = (f_clean / len(censused)) if censused else 0.0
            print("subsource={} tier={} source={} offers36={} "
                  "dropped_middles={} distinct_generated={} "
                  "distinct_censused={} F_clean={} "
                  "clean_rate={:.4f}".format(
                      sub.label, sub.tier, source, sub.offers[source],
                      sub.dropped[source], len(distinct), len(censused),
                      f_clean, rate))

    # Per-tier and grand unions per source; controls never merged.
    f_by_source = {}
    for source in SOURCES:
        for tiers, label in (((1,), "tier1_b13_extracts"),
                             ((2,), "tier2_b14_canonical"),
                             ((3,), "tier3_extensions"),
                             ((1, 2), "tier12_190_literal"),
                             ((1, 2, 3), "grand_union")):
            union = union_strings(subsources, tiers, source)
            censused = [s for s in union if s in admitted[source]]
            f_clean = clean_count(censused)
            if label == "grand_union":
                f_by_source[source] = f_clean
            if label == "tier12_190_literal":
                f_tier12 = f_clean
            print("union={} source={} distinct_generated={} "
                  "distinct_censused={} F_clean={}".format(
                      label, source, len(union), len(censused), f_clean))
        if source == "real":
            f_real_tier12 = f_tier12

    # Owner-PC union MITM sizing as a function of measured real F
    # (agent 190 section 2 step 3): shared baby table 2^24 entries,
    # giant steps F * M / 2^24 per placement, M = 2^45.113, over
    # 8 placements p = 2..9. Sizing only; no search runs here.
    log2_m36 = 256.0 - 36.0 * math.log2(58.0)
    for label, f_clean in (("tier12_190_literal", f_real_tier12),
                           ("grand_union", f_by_source["real"])):
        if f_clean == 0:
            print("mitm_sizing scope={} F_real=0 lane=closed "
                  "baby_table_exp=24 placements=8".format(label))
        else:
            giant_exp = math.log2(f_clean) + log2_m36 - 24.0
            print("mitm_sizing scope={} F_real={} baby_table_exp=24 "
                  "log2_measure={:.3f} giant_steps_exp_per_placement="
                  "{:.3f} giant_steps_exp_8_placements={:.3f}".format(
                      label, f_clean, log2_m36, giant_exp,
                      giant_exp + 3.0))

    print("total census_objects_admitted={} cap={} truncated={} "
          "oracle_checked=0".format(admitted_total, CAP,
                                    truncated_total))
    for source in SOURCES:
        print("source_total source={} admitted={} truncated={} "
              "F_clean={}".format(source, len(admitted[source]),
                                  len(truncated[source]),
                                  f_by_source[source]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
