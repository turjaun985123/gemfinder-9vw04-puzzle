"""Seat 225, batch 23: before-match neighbour take (agent-195 cell 5).

Pre-registration: experiments/batch-20/agent-195.md section 1A item 5
("Before-match neighbour take: letter/pair immediately preceding each
match, completing seat 123's after-match cell"), originally agent-130
section 3 item 4. This is the exact mirror of check_123_scan.py: same
fixed scan, same lengths / transforms / mirrors / encodings / controls,
only the take semantics move from after the match to before it.

Fixed scan semantics (identical to seat 123, not varied here):
continuous forward scan over the 525 grid pairs in reading order,
pointer starts at pair 0, wraps modulo 525; the source digit sequence
(20 digits) cycles; each pick advances the pointer to the next pair
whose digit equals the next source digit.

Take semantics varied (the seat's axis), per matched pair at index idx,
preceding pair prev = (idx - 1) % 525 (wrapping, so a match at pair 0
takes pair 524):
  prev_letter_a  take the letter of the preceding pair;
                 pointer resumes after the MATCH (ptr = idx + 1).
  prev_letter_b  take the letter of the preceding pair;
                 pointer resumes after the TAKEN pair (ptr = idx),
                 so the matched pair itself may be re-scanned (and
                 re-matched, if the next sought digit repeats it).
  prev_pair_a    take letter+digit of the preceding pair
                 (ceil(length/2) picks, truncated to length, as in
                 074/123); pointer resumes after the match.
  prev_pair_b    take letter+digit of the preceding pair;
                 pointer resumes after the taken pair (ptr = idx).
The a/b split mirrors 123's next_a/next_b resume ambiguity: finger
resumes where the match was, or where the copied material was. For a
before-match take the b rule is the one that can re-match the same
pair; that repetition is the declared semantics, not a bug.

Honest degeneracy note: grid letters run in one fixed 26-cycle, so
the preceding pair's letter is a fixed letterwise predecessor (in
grid-cycle order, not alphabet order) of the matched pair's letter.
prev_letter_* extracts are therefore a fixed substitution of the
take-matched-letter extracts of seats 074/121 (with the b rule also
changing the pick sequence); their novelty is the encoding of that
substituted string, not new picks. prev_pair_* additionally carries
the preceding pair's digit, which no earlier take recorded.

Lengths 20/36/40/52, transforms / mirrors / encodings exactly as
check_123 (ROSTER2 batches 11-12 canonical):
  T1 identity; T2 lowercase; T3 lowercase + 0->o;
  T4 O->0 first, then swapcase.
  M0 as extracted; M1 reversed.
  E1 sha256(extract); E2 sha256(mask-frame: first 6 of extract tiled
  + '9vw04' + extract tiled/truncated to 20 + '9vw04' = 36 chars);
  E3 sha256(sha256(extract)).
  Plus literal-WIF lane at length 52 (gate-failed counts printed for
  the other lengths; a 52-char string failing WIF shape/checksum is
  offered to the harness wif lane and derives no scalar).

Spent-cell audit (why this is not claimed wholly new): check_092
(seat 092, batch 10) already ran scan(READING, GREY, length,
take_offset=-1) -- prev_letter_a for the real grey source only, no
controls -- at length 20 under transforms {identity, lowercase,
reversed, repair, token affixes} x hashes {sha256, sha256d,
blake2s}, in its 36-char frame lane (24 fixed head sources x token /
repaired token), and at length 52 under {identity, lowercase,
reversed, repair} x sha256 plus the literal-WIF gate. The exact
combinations that coincide with this seat's cross are EXCLUDED
in-script: real / prev_letter_a / length 20 / (T1,M0),(T2,M0),
(T1,M1) x E1,E3 (6 offers); real / prev_letter_a / length 52 / same
transform-mirror pairs x E1 (3 offers) and the (T1,M0) literal offer
(1). Everything else is new relative to 092: prev_pair_* and both
b resume rules entirely, lengths 36/40, T3/T4 and the remaining
transform/mirror pairs, E2 with the extract-derived head (092's
heads were a fixed list; a coincidental equality of the extract's
first 6 chars with one of those 24 heads would make that single E2
offer a cross-seat duplicate -- noted, not excluded, as it cannot be
settled without running the extract), and all four controls (092 ran
no controls). Seat 153's char-level preceding-char take is a
different cell (the char before a matched digit char is the matched
pair's own letter), as is seat 156's take_before on reversed
post/address pools; neither is re-run here.

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N: that letter's 20 pair digits,
  reading order, as the sought-digit sequence.
  control_shuffled: random.Random(20261211).shuffle of the grey
  digit list, as the sought-digit sequence.

Accounting: per family 4 takes x 4 lengths x 4 transforms x 2 mirrors
x 3 encodings = 384 encoding offers, minus 9 excluded 092 duplicates
for real (375); controls 384 each; total 1,911 encoding offers.
Literal lane: 4 takes x 8 transform/mirror = 32 length-52 offers per
family (31 for real after the 092 exclusion), 96 gate failures per
family at lengths 20/36/40. Duplicates within the seat are expected
(e.g. E2 frames coincide across lengths >= 20 because the frame uses
only the extract's first 6 and first 20 chars; T1/T2/T4 collide on
extracts with no O/0) and are harness-counted, not a signal.

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT" or
"RELATION_HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family take prev_letter_a/prev_letter_b/
prev_pair_a/prev_pair_b x length 20/36/40/52 x transform T1-T4 x
mirror M0/M1, literal-WIF offer then encoding E1-E3, skipping the
excluded 092 combinations).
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
TAKES = ("prev_letter_a", "prev_letter_b",
         "prev_pair_a", "prev_pair_b")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
# Transform/mirror pairs seat 092 already hashed for prev_letter_a
# (identity / lowercase / reversed; its repair and token-affix forms
# are not in this seat's cross).
SPENT_TM = frozenset((("T1", "M0"), ("T2", "M0"), ("T1", "M1")))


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
    exactly `length` chars (pair takes: ceil(length/2) picks joined,
    truncated to length, as in check_074/123).
    """
    assert len(digits) == 20, "digit count"
    assert take in TAKES, "take name"
    need = (length + 1) // 2 if take.startswith("prev_pair") else length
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
        prev = (idx - 1) % 525
        if take.startswith("prev_pair"):
            out.append(PAIRS[prev][0] + str(PAIRS[prev][1]))
        else:
            out.append(PAIRS[prev][0])
        # a: resume after the match; b: resume after the taken pair,
        # i.e. at the match, which may therefore be re-scanned.
        ptr = (idx + 1) % 525 if take.endswith("_a") else idx
    extract = "".join(out)[:length]
    assert len(extract) == length, "extract length"
    if take.startswith("prev_pair"):
        # Alternating letter/digit shape survives truncation.
        assert all(c.isalpha() if i % 2 == 0 else c.isdigit()
                   for i, c in enumerate(extract)), "pair shape"
    else:
        assert extract.isalpha(), "letter shape"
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


def is_092_duplicate(family, take, length, tname, mirror, encoding):
    """Exact combination already offered by check_092 take_offset=-1.

    encoding None means the literal-WIF offer. Only the real grey
    source, prev_letter_a, lengths 20/52 were spent there.
    """
    if family != "real" or take != "prev_letter_a":
        return False
    if (tname, mirror) not in SPENT_TM:
        return False
    if length == 20:
        return encoding in ("E1", "E3")
    if length == 52:
        if encoding is None:
            return (tname, mirror) == ("T1", "M0")
        return encoding == "E1"
    return False


def family_runner(digits):
    """Callable(harness) running all take/length/T/mirror/E combos."""

    def run(h, family):
        combos = 0
        excluded_092 = 0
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
                            if is_092_duplicate(family, take, length,
                                                tname, mirror, None):
                                excluded_092 += 1
                            else:
                                literal_offered += 1
                                h.check_string(extract, family,
                                               lanes=("wif",))
                        else:
                            literal_gate_failed += 1
                        for encoding in ENCODINGS:
                            if is_092_duplicate(family, take, length,
                                                tname, mirror,
                                                encoding):
                                excluded_092 += 1
                                continue
                            combos += 1
                            check_encoding(h, family, extract,
                                           encoding)
        expected_excluded = 10 if family == "real" else 0
        assert excluded_092 == expected_excluded, \
            "092 exclusion count"
        assert combos == 384 - (9 if family == "real" else 0), \
            "combo count"
        assert literal_gate_failed == 96, "literal gate count"
        assert literal_offered == \
            32 - (1 if family == "real" else 0), \
            "literal offered count"
        print("family={} literal_offered={} literal_gate_failed={} "
              "excluded_092={}".format(family, literal_offered,
                                       literal_gate_failed,
                                       excluded_092))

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
