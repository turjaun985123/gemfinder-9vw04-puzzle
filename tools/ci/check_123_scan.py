"""Seat 123, batch 13, Round 2: next-matching-digit scan, take semantics.

Pre-registration: agents/ROSTER2.md batch 13, agent 123 ("take pair /
take digit / take next-letter-after-match semantics"), building on
agent-066 family A (the leading hand rule) and auditing check_074
coverage so only new lanes are offered.

Fixed scan semantics (direction/start axes belong to seats 121/122/129
and are NOT varied here): continuous forward scan over the 525 grid
pairs in reading order, pointer starts at pair 0, wraps modulo 525;
the source digit sequence (20 digits) cycles; each pick advances the
pointer to the next pair whose digit equals the next source digit.

Take semantics varied (the seat's axis), per matched pair at index idx:
  pair         take letter+digit of the matched pair
               (ceil(length/2) picks, truncated to length, as in 074)
  digit        take the matched pair's digit. DEGENERATE by
               construction: the matched digit equals the sought
               digit, so the extract is exactly the source digit
               sequence cycled/truncated to length. Included because
               074 family A never offered it and it is cheap; a hit
               here would be a digit-sequence passphrase hit, not
               evidence for the scan.
  next_a       take the letter of the pair after the match
               (PAIRS[idx+1]); pointer resumes after the MATCH
               (ptr = idx+1), so the taken pair may be re-scanned.
  next_b       take the letter of the pair after the match;
               pointer resumes after the TAKEN pair (ptr = idx+2).
  For pair/digit the pointer resumes after the match (ptr = idx+1),
  exactly as check_074 family A cont-fwd.

Lengths 20/36/40/52 (batch-13 seat-121 lengths; 51 is not in this
batch's roster line and is left to synthesis seat 130 if wanted).

New-lanes-only audit vs check_074: 074 family A cont-fwd already
offered, for grey/M/G/N sources, take=pair at lengths 20/36/40/51/52
through sha256 (== T1/M0/E1 here) plus the literal-WIF lane at 51/52.
Those exact combinations are EXCLUDED here (4 lengths x 1 combo x
4 sources = 16 encoding offers, and the pair/T1/M0 length-52 literal
offer for those 4 sources). Everything else is new relative to 074:
take=digit/next_a/next_b entirely, and for take=pair all of
T2-T4, M1, E2, E3 and their combinations. The shuffled control was
not in 074 at all, so nothing is excluded for it. (Digit-take
extracts may coincide with digit-sequence strings hashed by earlier
brainwallet seats; that cross-seat overlap is noted, not excluded,
because the lane as a scan semantics is what this seat registers.)

Transform / mirror / encoding (ROSTER2 batches 11-12 canonical):
  T1 identity; T2 lowercase; T3 lowercase + 0->o;
  T4 O->0 first, then swapcase.
  M0 as extracted; M1 reversed.
  E1 sha256(extract); E2 sha256(mask-frame: first 6 of extract tiled
  + '9vw04' + extract tiled/truncated to 20 + '9vw04' = 36 chars);
  E3 sha256(sha256(extract)).
  Plus literal-WIF lane at length 52 (gate-failed counts printed for
  the other lengths; a 52-char string failing WIF shape/checksum is
  offered to the harness wif lane and derives no scalar).

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N: that letter's 20 pair digits,
  reading order, as the sought-digit sequence.
  control_shuffled: random.Random(20261211).shuffle of the grey
  digit list, as the sought-digit sequence.

Accounting: per family 4 takes x 4 lengths x 4 transforms x 2 mirrors
x 3 encodings = 384 encoding offers, minus 4 excluded 074 duplicates
for real/control_M/control_G/control_N (380), shuffled 384; total
1904 encoding offers. Literal lane: 4 takes x 8 transform/mirror =
32 length-52 offers per family (31 after the 074 exclusion where it
applies), 96 gate failures per family at lengths 20/36/40.
Duplicates within the seat are expected (e.g. T1=T2=T4 on digit-only
extracts) and are harness-counted, not a signal.

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family take pair/digit/next_a/next_b x length 20/36/40/52
x transform T1-T4 x mirror M0/M1, literal-WIF offer then encoding
E1-E3, skipping the excluded 074 combinations).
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
SHUFFLE_SEED = 20261211
LENGTHS = (20, 36, 40, 52)
TAKES = ("pair", "digit", "next_a", "next_b")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
# Sources already covered by check_074 family A cont-fwd take=pair.
SOURCES_IN_074 = frozenset(("real", "control_M", "control_G",
                            "control_N"))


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


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def scan(digits, take, length):
    """Continuous forward next-matching-digit scan; see module doc.

    digits: 20 sought digits, cycled. Returns the extract string of
    exactly `length` chars (pair take: ceil(length/2) picks joined,
    truncated to length, as in check_074).
    """
    assert len(digits) == 20, "digit count"
    need = (length + 1) // 2 if take == "pair" else length
    out = []
    ptr = 0
    for k in range(need):
        sought = digits[k % len(digits)]
        idx = None
        for step in range(525):
            cand = (ptr + step) % 525
            if PAIRS[cand][1] == sought:
                idx = cand
                break
        assert idx is not None, "sought digit absent from grid"
        if take == "pair":
            out.append(PAIRS[idx][0] + str(PAIRS[idx][1]))
            ptr = (idx + 1) % 525
        elif take == "digit":
            out.append(str(PAIRS[idx][1]))
            ptr = (idx + 1) % 525
        elif take == "next_a":
            out.append(PAIRS[(idx + 1) % 525][0])
            ptr = (idx + 1) % 525
        elif take == "next_b":
            out.append(PAIRS[(idx + 1) % 525][0])
            ptr = (idx + 2) % 525
        else:
            raise ValueError("unknown take")  # name is ours, safe
    extract = "".join(out)[:length]
    assert len(extract) == length, "extract length"
    if take == "digit":
        # Degeneracy guard: matched digit == sought digit, always.
        cycled = "".join(str(digits[k % len(digits)])
                         for k in range(length))
        assert extract == cycled, "digit take degeneracy"
    return extract


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T3":
        return s.lower().replace("0", "o")
    if name == "T4":
        return s.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # name is ours, safe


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


def is_074_duplicate(family, take, tname, mirror, encoding):
    """Exact combination already offered by check_074 family A.

    encoding None means the literal-WIF offer.
    """
    return (family in SOURCES_IN_074 and take == "pair"
            and tname == "T1" and mirror == "M0"
            and encoding in (None, "E1"))


def family_runner(digits):
    """Callable(harness) running all take/length/T/mirror/E combos."""

    def run(h, family):
        combos = 0
        excluded_074 = 0
        literal_offered = 0
        literal_gate_failed = 0
        for take in TAKES:
            for length in LENGTHS:
                extracted = scan(digits, take, length)
                for tname in TRANSFORMS:
                    shaped = transform(extracted, tname)
                    for mirror in MIRRORS:
                        extract = shaped if mirror == "M0" \
                            else shaped[::-1]
                        # Literal-WIF lane, gated on 52 chars here.
                        if len(extract) == 52:
                            if is_074_duplicate(family, take, tname,
                                                mirror, None):
                                excluded_074 += 1
                            else:
                                literal_offered += 1
                                h.check_string(extract, family,
                                               lanes=("wif",))
                        else:
                            literal_gate_failed += 1
                        for encoding in ENCODINGS:
                            if is_074_duplicate(family, take, tname,
                                                mirror, encoding):
                                excluded_074 += 1
                                continue
                            combos += 1
                            check_encoding(h, family, extract,
                                           encoding)
        expected_excluded = 5 if family in SOURCES_IN_074 else 0
        assert excluded_074 == expected_excluded, "074 exclusion count"
        assert combos == 384 - (4 if family in SOURCES_IN_074 else 0), \
            "combo count"
        assert literal_gate_failed == 96, "literal gate count"
        assert literal_offered == \
            32 - (1 if family in SOURCES_IN_074 else 0), \
            "literal offered count"
        print("family={} literal_offered={} literal_gate_failed={} "
              "excluded_074={}".format(family, literal_offered,
                                       literal_gate_failed,
                                       excluded_074))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", grey),
        ("control_M", digits_for("M")),
        ("control_G", digits_for("G")),
        ("control_N", digits_for("N")),
        ("control_shuffled", shuffled),
    ])
    runners = {name: family_runner(digits)
               for name, digits in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
