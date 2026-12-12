"""Seat 213 census: batch-13 scan extracts as fragments, lengths 29-40.

Counts only. No oracle contact, no candidate string printed, logged
or put in an assertion message. Candidates oracle-checked: 0.
Cap: 20,000 distinct census objects (union over seats, per source;
real + controls), truncated counted and printed. Not run locally
by its author; CI is the judge, coordinator wires it.

Reconstruction, no re-derivation (seat 196 method): each batch-13
seat script 121-129 is run with its harness class replaced by a
capture stub, so its exact declared configs generate the strings
and nothing is oracle-checked. Sources are the seats' own families:
real, control_M, control_G, control_N, control_shuffled, censused
separately and never merged. A captured 36-char string offered only
through the sha256 lane with the literal token in both frame slots
is that seat's E2 mask frame, not a direct extract: counted
separately and excluded (seat 215 / mask-frame territory; it also
contains the digit zero, so it can never be Base58-clean).

Fragment derivation, stated plainly: per seat and source, distinct
captured extracts of length >= 29 are reduced to maximal bases (a
captured string that is a strict prefix of another captured string
from the same seat/source is subsumed by it, since nested declared
lengths such as 20/36/40 are prefixes of the 52 extract). Each
maximal base contributes its prefixes of every length 29..40 that
it reaches; a base shorter than 40 contributes only up to its own
length (no continuation is invented). This is therefore a
prefix-expansion census of the declared scan families, not a claim
that every length 29-40 was a declared config: prefixes of mirrored
captures are reverse-of-suffix forms, included and labelled as
such by this derivation, and length-dependent constructions are
represented only through the prefixes of what was actually
offered. Seat 128 declares only 10/20-char extracts, so it
contributes zero bases by construction; seat 127 (20/40) reaches
length 40 through its 40-char extracts.

F_clean(L) = distinct Base58-clean fragments of length L. For an
interior WIF fragment Base58-cleanliness is the only gate (seat
190, via agent 196); F_clean sizes a later MITM and is not signal,
since controls are expected to pass at a similar rate. Lengths are
nested, not independent: a clean length-L prefix has clean shorter
prefixes, and per base only the longest clean length is needed for
a fragment search (the shorter-prefix search is a superset at
higher cost), so a max-clean-length histogram over union maximal
bases is printed alongside the per-length counts.

Cap admission order, pre-declared: length 40 down to 29 (longer
fragments are the cheaper, more valuable MITM inputs), within a
length round-robin over sources in real/M/G/N/shuffled order,
within a source first-seen (seat 121-129 generation) order.
Distinct objects beyond the cap are truncated, counted per source
and length; F_clean over a truncated cell is a lower bound and
must not be compared across cells until truncated = 0 is seen.
"""
import contextlib
import importlib.util
import io
import math
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
TOKEN_LITERAL = "9vw04"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
B13_SEATS = (121, 122, 123, 124, 125, 126, 127, 128, 129)
LENGTHS = tuple(range(29, 41))


def is_clean(s):
    return all(c in B58_SET for c in s)


def load_seat(filename):
    path = os.path.join(HERE, filename)
    name = "seat_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --- Capture each seat's own generation (seat 196 stub) -------------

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


def capture_seat(seat):
    """Distinct direct extracts per source, E2 frames separate."""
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

    extracts = dict((src, OrderedDict()) for src in SOURCES)
    e2_frames = dict((src, OrderedDict()) for src in SOURCES)
    offers = dict((src, 0) for src in SOURCES)
    for family, s, lanes in capture.offers:
        assert family in SOURCES, "declared source family"
        offers[family] += 1
        literal_frame = (len(s) == 36 and s[6:11] == TOKEN_LITERAL
                         and s[31:36] == TOKEN_LITERAL)
        if literal_frame and lanes == ("sha256",):
            e2_frames[family][s] = None
        else:
            extracts[family][s] = None
    return extracts, e2_frames, offers, capture.scalar_offers


def maximal_bases(strings):
    """Length >= 29 strings not a strict prefix of another, in order."""
    pool = [s for s in strings if len(s) >= LENGTHS[0]]
    # Distinct strings with a given strict prefix form the block
    # immediately after it in sorted order, so checking the sorted
    # successor decides maximality.
    ordered = sorted(pool)
    subsumed = set()
    for idx, s in enumerate(ordered[:-1]):
        nxt = ordered[idx + 1]
        if len(nxt) > len(s) and nxt.startswith(s):
            subsumed.add(s)
    return [s for s in pool if s not in subsumed]


def fragments_of(bases):
    """Per length, distinct prefixes in first-seen order."""
    per_length = dict((length, OrderedDict()) for length in LENGTHS)
    for base in bases:
        for length in LENGTHS:
            if length <= len(base):
                per_length[length][base[:length]] = None
    return per_length


def clean_count(strings):
    return sum(1 for s in strings if is_clean(s))


def main():
    # Alphabet self-test on synthetic strings only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 alphabet size"
    assert is_clean("1" * 40), "synthetic clean string"
    assert not is_clean("0" * 29), "zero is not base58"
    assert not is_clean("O" * 29), "capital O is not base58"
    assert not is_clean("I" * 29), "capital I is not base58"
    assert not is_clean("l" * 29), "lowercase L is not base58"

    # Per seat/source fragments; union per source/length first-seen.
    seat_fragments = {}   # (seat, source) -> {length: OrderedDict}
    union = dict((src, dict((length, OrderedDict())
                             for length in LENGTHS))
                 for src in SOURCES)
    union_bases = dict((src, OrderedDict()) for src in SOURCES)

    for seat in B13_SEATS:
        extracts, e2_frames, offers, scalar_offers = capture_seat(seat)
        for source in SOURCES:
            bases = maximal_bases(extracts[source])
            per_length = fragments_of(bases)
            seat_fragments[(seat, source)] = per_length
            for base in bases:
                union_bases[source][base] = None
            for length in LENGTHS:
                for frag in per_length[length]:
                    union[source][length][frag] = None
            e2_clean = clean_count(e2_frames[source])
            assert e2_clean == 0, "literal E2 frame clean count"
            print("capture seat={} source={} offers={} "
                  "distinct_extracts={} bases_ge29_maximal={} "
                  "e2_literal_frames_distinct={} e2_F_clean={}".format(
                      seat, source, offers[source],
                      len(extracts[source]), len(bases),
                      len(e2_frames[source]), e2_clean))
        print("capture seat={} scalar_offers_ignored={}".format(
            seat, scalar_offers))

    # Cap admission on union objects: length 40..29, round-robin
    # over sources, first-seen within a source.
    admitted = dict((src, dict((length, set()) for length in LENGTHS))
                    for src in SOURCES)
    admitted_total = 0
    for length in reversed(LENGTHS):
        queues = [list(union[src][length]) for src in SOURCES]
        depth = max((len(q) for q in queues), default=0)
        for idx in range(depth):
            for pos, source in enumerate(SOURCES):
                if idx >= len(queues[pos]):
                    continue
                if admitted_total < CAP:
                    admitted[source][length].add(queues[pos][idx])
                    admitted_total += 1
    truncated_total = 0

    # Per seat/source/length census (censused = admitted in union).
    for seat in B13_SEATS:
        for source in SOURCES:
            for length in LENGTHS:
                distinct = seat_fragments[(seat, source)][length]
                censused = [s for s in distinct
                            if s in admitted[source][length]]
                print("seat={} source={} length={} "
                      "distinct_generated={} distinct_censused={} "
                      "F_clean={}".format(
                          seat, source, length, len(distinct),
                          len(censused), clean_count(censused)))

    # Union per source/length: the headline F_clean(L) table.
    for source in SOURCES:
        source_generated = 0
        source_censused = 0
        source_clean = 0
        for length in LENGTHS:
            distinct = union[source][length]
            censused = admitted[source][length]
            truncated = len(distinct) - len(censused)
            truncated_total += truncated
            f_clean = clean_count(censused)
            rate = (f_clean / len(censused)) if censused else 0.0
            # Fragment measure exponent if this length is searched:
            # log2(2^256 / 58^L); sizing context only, no search here.
            log2_measure = 256.0 - length * math.log2(58.0)
            print("union source={} length={} distinct_generated={} "
                  "distinct_censused={} truncated={} F_clean={} "
                  "clean_rate={:.4f} log2_measure={:.3f}".format(
                      source, length, len(distinct), len(censused),
                      truncated, f_clean, rate, log2_measure))
            source_generated += len(distinct)
            source_censused += len(censused)
            source_clean += f_clean
        print("union_total source={} lengths=29-40 "
              "distinct_generated={} distinct_censused={} "
              "F_clean_sum_over_lengths={}".format(
                  source, source_generated, source_censused,
                  source_clean))

    # Max clean length per union maximal base (nested-length
    # correction): the longest clean prefix length in 29..40, or
    # "none". A base reaching 40 clean dominates its own shorter
    # prefixes for search purposes; counts only.
    for source in SOURCES:
        bases = maximal_bases(union_bases[source])
        histogram = dict((length, 0) for length in LENGTHS)
        histogram_none = 0
        for base in bases:
            best = None
            for length in LENGTHS:
                if length <= len(base) and is_clean(base[:length]):
                    best = length
            if best is None:
                histogram_none += 1
            else:
                histogram[best] += 1
        cells = " ".join(
            "maxclean{}={}".format(length, histogram[length])
            for length in LENGTHS)
        print("union_bases source={} maximal_bases={} "
              "maxclean_none={} {}".format(
                  source, len(bases), histogram_none, cells))

    print("total census_objects_admitted={} cap={} truncated={} "
          "oracle_checked=0".format(admitted_total, CAP,
                                    truncated_total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
