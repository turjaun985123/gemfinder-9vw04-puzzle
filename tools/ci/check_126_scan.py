"""Seat 126, batch 13, Round 2: bucket/order semantics over special pairs.

Pre-registration: agents/ROSTER2.md batch 13, agent 126 --
"Bucket/order semantics: stable sort by digit over special pairs,
first-appearance, descending". Coverage audit (agent-126.md):
agent 053 stable-sorted 20-element sets only, no oracle; agent 066
spec D (bucket reading) was run by agent 074 as pool all/coloured,
bucket order ascending + source first-appearance, letters only,
lengths 20/36/40/51/52, sha256 lane only. This seat therefore checks
only the lanes that audit leaves new: the 80 special (coloured
M/G/N/O) pairs bucketed by digit, descending and
reverse-first-appearance orders, reversed-within-bucket and
round-robin traversals, digit/pair bucket contents, full-length
(80/160-char) extracts, and encodings E1-E3 (ROSTER2 batches 11-12
definitions). The one overlap with 074 -- E1 (sha256) of letters-only
bucket-major ascending / first-appearance prefixes of length
20/36/51/52 for sources O/M/G/N -- is excluded in code and counted,
not re-offered.

Canonical semantics, fixed here before any run:
  Pool       the 80 special pairs (letter in M/G/N/O) of
             data/grid.txt, reading order; each letter asserted to
             occur exactly 20 times. Buckets = pairs grouped by
             digit 0-9, reading order inside a bucket.
  Order      O1 ascending 0..9 (stable sort by digit);
             O2 descending 9..0, ties still reading order
             (desc-stable, agent 053's distinction);
             O3 first-appearance order of the source digit
             sequence, unseen digits appended ascending (agent
             074's convention; grey gives 1,0,2,9,6,7,5,3,4,8);
             O4 reverse of O3 (unseen digit first).
  Traversal  V1 bucket-major (whole bucket, then next);
             V2 bucket-major with each bucket reversed (ties in
             reverse reading order; note O2+V2 is the whole-stream
             reverse of O1+V1 for letter/digit contents, and
             O4+V2 likewise for O3+V1, so no separate mirror axis);
             V3 round-robin across buckets in order (i-th pair of
             each bucket, exhausted buckets skipped).
  Contents   C1 letters (80 chars); C2 digits (80); C3 pairs
             letter+digit (160); C4 pairs digit+letter (160).
             C2+V2 is provably identical to C2+V1 (every element of
             a digit bucket is the same digit), so those streams
             are skipped and counted, not offered as duplicates.
  Lengths    prefixes 20 / 36 / 51 / 52 / full (80 or 160). 20 =
             mask middle, 36 = mask length, 51/52 = WIF lengths,
             full = the natural bucket stream (new vs 074's cap
             of 52). Lengths of one stream are nested prefixes,
             not independent mechanisms.
  Encoding   E1 sha256(extract); E2 sha256(mask-frame: first 6 of
             extract tiled + '9vw04' + extract tiled/truncated to
             20 + '9vw04' = 36 chars); E3 sha256(sha256(extract)).
             E2 depends only on the first 20 chars, so it is
             offered once per stream (on the full extract), not
             once per length. E1/E3 are offered per length, minus
             the 074-overlap exclusion above. Plus the literal-WIF
             lane on 51/52-char prefixes, gate-failed counts
             reported, not oracle-checked. No transform (T2-T4),
             mirror, or decimal-scalar lane in this seat.

Controls, identical pipeline where the source defines the order:
real (grey O digits), control_M, control_G, control_N (that
letter's pair digits, reading order) and control_shuffled
(random.Random(20261211).shuffle of the grey digit list, asserted
a permutation). O1/O2 are source-independent, so they run under
real only; running them under controls would regenerate identical
strings (agent 074's family-D duplicates). O3/O4 run under all
five sources. Control counts are reported separately, never
merged into candidate totals.

Expected accounting (asserted in-script): streams run real 44,
each control 22 (132 total; C2+V2 skipped real 4, controls 2
each); encoding offers real 476, control_M/G/N 238 each,
control_shuffled 242 (1,432 total); E1 exclusions for 074 overlap
real 8, control_M/G/N 4 each, shuffled 0; literal-WIF gate
attempts real 88, controls 44 each (264 total, gate failures
expected to be all of them). Hard cap 20,000 oracle checks
(real+controls), harness-enforced, so truncated must be 0.
Duplicates beyond the excluded identities are possible only if
two sources share a first-appearance order; the harness counts
them and they are not a signal.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family order O1-O4 (controls O3-O4
only) x traversal V1-V3 x contents C1-C4, skipping C2+V2; within
a stream lengths 20/36/51/52/full, each literal-WIF gate (51/52
only) then E1 (unless excluded) then E3, then E2 once).
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
GREY_FIRST_APPEARANCE = [1, 0, 2, 9, 6, 7, 5, 3, 4, 8]
SHUFFLE_SEED = 20261211
SPECIAL_LETTERS = "MGNO"

ORDERS = ("O1", "O2", "O3", "O4")
CONTROL_ORDERS = ("O3", "O4")
TRAVERSALS = ("V1", "V2", "V3")
CONTENTS = ("C1", "C2", "C3", "C4")
LENGTHS = (20, 36, 51, 52, None)  # None = full stream
ENCODINGS_PER_LENGTH = ("E1", "E3")  # E2 once per stream

EXPECTED_STREAMS = {"real": 44, "control_M": 22, "control_G": 22,
                    "control_N": 22, "control_shuffled": 22}
EXPECTED_SKIPPED = {"real": 4, "control_M": 2, "control_G": 2,
                    "control_N": 2, "control_shuffled": 2}
EXPECTED_OFFERS = {"real": 476, "control_M": 238, "control_G": 238,
                   "control_N": 238, "control_shuffled": 242}
EXPECTED_EXCLUDED = {"real": 8, "control_M": 4, "control_G": 4,
                     "control_N": 4, "control_shuffled": 0}


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == 525, "pair count"
    return pairs


PAIRS = load_pairs()
SPECIAL = [(letter, digit) for letter, digit in PAIRS
           if letter in SPECIAL_LETTERS]
assert len(SPECIAL) == 80, "special pair count"
for _letter in SPECIAL_LETTERS:
    assert sum(1 for ltr, _d in SPECIAL if ltr == _letter) == 20, \
        "special letter count"
BUCKETS = dict((digit, [(letter, d) for letter, d in SPECIAL
                         if d == digit]) for digit in range(10))
assert sum(len(bucket) for bucket in BUCKETS.values()) == 80, \
    "bucket sizes"


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def first_appearance(digits):
    """Digits in first-appearance order, unseen appended ascending."""
    order = []
    for digit in digits:
        if digit not in order:
            order.append(digit)
    for digit in range(10):
        if digit not in order:
            order.append(digit)
    assert sorted(order) == list(range(10)), "bucket order is 0-9"
    return order


def bucket_order(name, digits):
    if name == "O1":
        return list(range(10))
    if name == "O2":
        return list(range(9, -1, -1))
    if name == "O3":
        return first_appearance(digits)
    if name == "O4":
        return first_appearance(digits)[::-1]
    raise ValueError("unknown order")  # name is ours, safe


def traverse(order, variant):
    """The 80 special pairs in bucket order under one traversal."""
    if variant == "V1":
        out = [pair for digit in order for pair in BUCKETS[digit]]
    elif variant == "V2":
        out = [pair for digit in order
               for pair in BUCKETS[digit][::-1]]
    elif variant == "V3":
        out = []
        depth = max(len(BUCKETS[digit]) for digit in order)
        for i in range(depth):
            for digit in order:
                if i < len(BUCKETS[digit]):
                    out.append(BUCKETS[digit][i])
    else:
        raise ValueError("unknown traversal")  # name is ours, safe
    assert len(out) == 80 and sorted(out) == sorted(SPECIAL), \
        "traversal is a permutation of the special pairs"
    return out


def contents(pairs, name):
    if name == "C1":
        text = "".join(letter for letter, _d in pairs)
    elif name == "C2":
        text = "".join(str(digit) for _l, digit in pairs)
    elif name == "C3":
        text = "".join(letter + str(digit) for letter, digit in pairs)
    elif name == "C4":
        text = "".join(str(digit) + letter for letter, digit in pairs)
    else:
        raise ValueError("unknown contents")  # name is ours, safe
    assert len(text) == (80 if name in ("C1", "C2") else 160), \
        "contents length"
    return text


def tile_to(s, length):
    reps = (length + len(s) - 1) // len(s)
    return (s * reps)[:length]


def mask_frame(extract):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extract, 6) + "9vw04" + tile_to(extract, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def e1_already_covered(source, order, traversal, content, length):
    """True iff agent 074 already sha256-checked this exact string.

    074 family D: coloured pool, letters only, bucket-major,
    ascending (source-independent) and source first-appearance
    orders for sources O/M/G/N, lengths 20/36/40/51/52. The
    shuffled source and the full length were not covered.
    """
    if content != "C1" or traversal != "V1" or length is None:
        return False
    if order == "O1":
        return True
    if order == "O3" and source != "control_shuffled":
        return True
    return False


def family_runner(source, digits):
    """Callable(harness) running this source's bucket/order matrix."""
    assert len(digits) == 20, "source digit count"
    orders = ORDERS if source == "real" else CONTROL_ORDERS

    def run(h, family):
        streams = 0
        skipped_identical = 0
        offers = 0
        excluded = 0
        literal_gate_failed = 0
        literal_offers = 0
        for order_name in orders:
            order = bucket_order(order_name, digits)
            for traversal in TRAVERSALS:
                pairs = traverse(order, traversal)
                for content in CONTENTS:
                    if content == "C2" and traversal == "V2":
                        # Identical to C2+V1: a digit bucket holds
                        # one repeated digit, reversal changes
                        # nothing. Counted, not offered.
                        skipped_identical += 1
                        continue
                    streams += 1
                    full = contents(pairs, content)
                    for length in LENGTHS:
                        extract = full if length is None \
                            else full[:length]
                        assert len(extract) == \
                            (len(full) if length is None else length), \
                            "extract length"
                        # Literal-WIF lane, gated on 51/52 chars.
                        if len(extract) in (51, 52):
                            if harness.literal_wif_scalar(
                                    extract) is None:
                                literal_gate_failed += 1
                            else:
                                literal_offers += 1
                                h.check_string(extract, family,
                                               lanes=("wif",))
                        for encoding in ENCODINGS_PER_LENGTH:
                            if encoding == "E1" and \
                                    e1_already_covered(
                                        source, order_name, traversal,
                                        content, length):
                                excluded += 1
                                continue
                            offers += 1
                            check_encoding(h, family, extract,
                                           encoding)
                    # E2 once per stream: the mask frame depends
                    # only on the first 20 chars.
                    offers += 1
                    check_encoding(h, family, full, "E2")
        assert streams == EXPECTED_STREAMS[source], "stream count"
        assert skipped_identical == EXPECTED_SKIPPED[source], \
            "skipped identical count"
        assert offers == EXPECTED_OFFERS[source], "offer count"
        assert excluded == EXPECTED_EXCLUDED[source], \
            "074-overlap exclusion count"
        print("family={} streams={} skipped_identical={} "
              "e1_excluded_074={} literal_gate_failed={} "
              "literal_offers={} encoding_offers={}".format(
                  family, streams, skipped_identical, excluded,
                  literal_gate_failed, literal_offers, offers))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert first_appearance(grey) == GREY_FIRST_APPEARANCE, \
        "grey first-appearance order"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", grey),
        ("control_M", digits_for("M")),
        ("control_G", digits_for("G")),
        ("control_N", digits_for("N")),
        ("control_shuffled", shuffled),
    ])
    runners = dict((name, family_runner(name, digits))
                   for name, digits in sources.items())

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
