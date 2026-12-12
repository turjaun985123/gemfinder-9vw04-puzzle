"""Seat 226, batch 23: word-level pool (agent-195 cell 6).

Cell: "grey digit indexes words (or lines/sentences) of the post
text -- take the d-th word, its first letter, or the d-th
character of successive words. The post-text pool was only ever
alnum-character granularity (109/110/124)." This seat runs the
words and lines forms; sentence units are not run (see
experiments/batch-23/agent-226.md, Limits).

Units (original post only, as in PUZZLE.md / seat 109):
  words  56 whitespace words of the post, in order. The symbol
         token between "bitcoin" and the dollar amount and the
         arrow on "Address" are dropped (neither is a word);
         every kept unit has a non-empty alnum projection, and
         the projections concatenate to seat 109/124's 267-char
         post pool (asserted). Apostrophes are ASCII, as in 109.
  lines  the 3 transcript lines (paragraph / Address line /
         address line); alnum lengths 194 / 31 / 42 (asserted).

Selection of a unit by each digit d of the source sequence
(20 digits, cycling; cursor/successive state continues across
cycles, never resets):
  absolute_zero   unit index d (mod unit count)
  absolute_one    unit index d-1 (mod unit count; d=0 wraps to
                  the last unit)
  absolute_ten    unit index (d or 10)-1 (mod unit count;
                  0 read as the tenth unit)
  cursor_zero     cursor starts at unit 0, advances by d
                  (mod unit count), take that unit
  cursor_one      cursor advances by d+1, take that unit
  successive      step i takes unit i (mod unit count); the
                  digit does not select, it only picks the
                  character (below). Successive is run only
                  with the d-th-character takes: successive
                  whole-unit / first-letter extracts are
                  digit-independent, identical for real and
                  every control by construction, so they are
                  not a grey-map test and are excluded.

Take from the selected unit (characters counted over the unit's
alnum projection, so punctuation never occupies a position):
  whole   the whole alnum projection, concatenated
  first   first alphabetic character; a unit with no letter
          (the two numeric words) yields its first alnum
          character instead -- a stated closure rule, so every
          step yields exactly one character. Strict
          first-letter-with-skip is not run.
  dth_zero  character at index d
  dth_one   character at index d-1
  For absolute/cursor selection the d-th index wraps modulo
  the unit length (sole overflow rule there). For successive
  selection -- the core "d-th character of successive words"
  form, where short words make overflow unavoidable -- all
  three overflow rules run: wrap (index mod length), clamp
  (index clamped into range; d=0 under dth_one gives the first
  character), skip (step yields nothing when the index is out
  of range; scanning continues until the length is reached).

Phrase form (words pool only): the 20 units selected by one
pass of absolute/cursor selection, alnum projections joined
with single spaces -- the passphrase reading of "take words".
Successive phrase is digit-independent and excluded, as above.

Lengths: stream extracts are built by continuation (digits
cycle) to 20 / 36 / 52 chars, truncated at the length; whole
units may overshoot and are truncated. Phrase extracts are
exactly 20 words, no length axis.
Shaping: T1 identity, T2 lowercase, T3 lowercase + 0->o;
mirror M0 as-is, M1 reversed. T4 (swapcase + O->0) is a
grid-extract repair with no basis on already-mixed-case post
text and is not run.
Lanes per shaped extract, in order: literal-WIF when the
shaped length is 51/52 (gate failures counted and printed,
not oracle-checked), then E1 sha256(extract), E2 sha256 of
the mask frame (first 6 of extract tiled + '9vw04' + extract
tiled/truncated to 20 + '9vw04'), E3 sha256(sha256(extract)).

Controls, identical pipeline, counts reported separately:
control_M / control_G / control_N (that letter's pair digits,
reading order) and control_shuffled (random.Random(20261211)
shuffle of the grey digit list, as in seats 109/124).

Counts per source: stream configs = pools 2 x selections 5 x
takes 4 (= 40) + successive pools 2 x d-th bases 2 x overflow
rules 3 (= 12) = 52; x 3 lengths = 156 extracts. Phrase
configs = 5 selections = 5 extracts. Base extracts 161;
x 3 transforms x 2 mirrors = 966 shaped; encoding offers
966 x 3 = 2,898. Literal offers are at most the 312 shaped
length-52 stream extracts plus the 30 shaped phrase extracts
(if a phrase lands at 51/52 chars), so generated offers per
source are at most 3,240 and at most 16,200 across the 5
sources -- under the hard cap of 20,000 oracle checks
(real+controls), harness-enforced, with truncated = 0 by
construction. Duplicates are expected (line-pool modulo
degeneracies, whole-line prefixes, overflow rules coinciding
on long lines) and are deduped by the harness, not a signal.

CI-only (workspace law: no local runs; not run by its author).
Output is counts/hits only; candidate strings, scalars and
keys are never printed. Exit code is harness.run(...): 0 =
exhausted, hits 0; 2 = hit (bare hit line, reproduced
privately from the deterministic generation order: family
real, control_M, control_G, control_N, control_shuffled;
within a family stream configs in pool/selection/take order
then successive configs in pool/take/overflow order, each x
length 20/36/52, then phrase configs in selection order;
each extract x transform T1-T3 x mirror M0/M1 x lane
literal/E1/E2/E3).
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

SELECTIONS = ("absolute_zero", "absolute_one", "absolute_ten",
              "cursor_zero", "cursor_one")
TAKES = ("whole", "first", "dth_zero", "dth_one")
DTH_TAKES = ("dth_zero", "dth_one")
OVERFLOWS = ("wrap", "clamp", "skip")
LENGTHS = (20, 36, 52)
TRANSFORMS = ("T1", "T2", "T3")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
MAX_STEPS = 5000

# Post pool of seats 109/124 (public post text), for the
# concatenation assertions below.
POST_POOL = (
    "TodayIwantedtodosomethingspecial"
    "IvebeeninBitcoinformanyyearsnow"
    "AndIvelovedit"
    "Iwanttohaveyouallthechancetowin"
    "002bitcoin200000"
    "bestoflucktoyouall"
    "Everythingfortheprivatekeycanbefoundwithinthismessage"
    "Addressshowingproofoffunds9vw04"
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
)
assert len(POST_POOL) == 267, "post pool length"

# Whitespace words of the original post, grouped by sentence
# (7 + 8 + 4 + 10 + 9 + 11 + 6 + 1 = 56). The approx symbol
# token and the arrow on "Address" are dropped; see docstring.
WORDS = (
    "Today", "I", "wanted", "to", "do", "something", "special.",
    "I've", "been", "in", "Bitcoin", "for", "many", "years",
    "now.",
    "And", "I've", "loved", "it.",
    "I", "want", "to", "have", "you", "all", "the", "chance",
    "to", "win",
    "0.02", "bitcoin", "$2,000.00", "best", "of", "luck", "to",
    "you", "all.",
    "Everything", "for", "the", "private", "key", "can", "be",
    "found", "within", "this", "message.",
    "Address", "showing", "proof", "of", "funds.", "9vw04",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
)

LINES = (
    "Today I wanted to do something special. I've been in "
    "Bitcoin for many years now. And I've loved it. I want to "
    "have you all the chance to win 0.02 bitcoin "
    "\u2248 $2,000.00 best of luck to you all. Everything for "
    "the private key can be found within this message.",
    "Address showing proof of funds. 9vw04",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
)


def alnum(text):
    return "".join(c for c in text if c.isalnum())


assert len(WORDS) == 56, "word count"
assert all(alnum(w) for w in WORDS), "word alnum non-empty"
assert "".join(alnum(w) for w in WORDS) == POST_POOL, \
    "words concatenate to post pool"
assert [len(alnum(line)) for line in LINES] == [194, 31, 42], \
    "line alnum lengths"
assert "".join(alnum(line) for line in LINES) == POST_POOL, \
    "lines concatenate to post pool"

UNITS = OrderedDict([("words", WORDS), ("lines", LINES)])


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


def take_chunk(unit, d, take, overflow):
    """String one step yields; empty only under skip overflow."""
    text = alnum(unit)
    assert text, "unit alnum non-empty"
    if take == "whole":
        return text
    if take == "first":
        for c in text:
            if c.isalpha():
                return c
        return text[0]
    if take in DTH_TAKES:
        index = d if take == "dth_zero" else d - 1
        if overflow == "wrap":
            return text[index % len(text)]
        if overflow == "clamp":
            return text[min(max(index, 0), len(text) - 1)]
        if overflow == "skip":
            return text[index] if 0 <= index < len(text) else ""
        raise ValueError("unknown overflow")  # name is ours, safe
    raise ValueError("unknown take")  # name is ours, safe


def selected_index(selection, d, step, cursor, count):
    """(unit index, new cursor) for one step."""
    if selection == "absolute_zero":
        return d % count, cursor
    if selection == "absolute_one":
        return (d - 1) % count, cursor
    if selection == "absolute_ten":
        return ((d or 10) - 1) % count, cursor
    if selection == "cursor_zero":
        cursor = (cursor + d) % count
        return cursor, cursor
    if selection == "cursor_one":
        cursor = (cursor + d + 1) % count
        return cursor, cursor
    if selection == "successive":
        return step % count, cursor
    raise ValueError("unknown selection")  # name is ours, safe


def stream_extract(units, digits, selection, take, overflow,
                   length):
    """Continue cycling digits until the extract reaches length."""
    cursor = 0
    out = []
    chars = 0
    step = 0
    while chars < length:
        assert step < MAX_STEPS, "extract step guard"
        d = digits[step % len(digits)]
        index, cursor = selected_index(selection, d, step,
                                       cursor, len(units))
        chunk = take_chunk(units[index], d, take, overflow)
        if chunk:
            out.append(chunk)
            chars += len(chunk)
        step += 1
    return "".join(out)[:length]


def phrase_extract(units, digits, selection):
    """One digit pass: 20 selected units, space-joined alnum."""
    cursor = 0
    chosen = []
    for step, d in enumerate(digits):
        index, cursor = selected_index(selection, d, step,
                                       cursor, len(units))
        chosen.append(alnum(units[index]))
    assert len(chosen) == 20, "phrase word count"
    return " ".join(chosen)


def transform(s, name):
    if name == "T1":
        return s
    if name == "T2":
        return s.lower()
    if name == "T3":
        return s.lower().replace("0", "o")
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
        h.check_string(mask_frame(extract), family,
                       lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def base_extracts(digits):
    """All 161 base extracts of one source, in generation order."""
    extracts = []
    for units in UNITS.values():
        for selection in SELECTIONS:
            for take in TAKES:
                for length in LENGTHS:
                    extracts.append(stream_extract(
                        units, digits, selection, take, "wrap",
                        length))
    for units in UNITS.values():
        for take in DTH_TAKES:
            for overflow in OVERFLOWS:
                for length in LENGTHS:
                    extracts.append(stream_extract(
                        units, digits, "successive", take,
                        overflow, length))
    for selection in SELECTIONS:
        extracts.append(phrase_extract(WORDS, digits, selection))
    assert len(extracts) == 161, "base extract count"
    assert all(len(e) == length
               for e, length in zip(
                   extracts[:156],
                   [length for _ in range(52)
                    for length in LENGTHS])), "stream lengths"
    return extracts


def family_runner(digits):
    """Callable(harness, family) running the full pipeline."""
    assert len(digits) == 20, "digit count"
    assert any(d > 0 for d in digits), "source has a nonzero digit"

    def run(h, family):
        shaped = 0
        encoding_offers = 0
        literal_offers = 0
        literal_gate_failed = 0
        for extracted in base_extracts(digits):
            for tname in TRANSFORMS:
                text = transform(extracted, tname)
                for mirror in MIRRORS:
                    extract = text if mirror == "M0" \
                        else text[::-1]
                    shaped += 1
                    if len(extract) in (51, 52):
                        literal_offers += 1
                        h.check_string(extract, family,
                                       lanes=("wif",))
                    else:
                        literal_gate_failed += 1
                    for encoding in ENCODINGS:
                        encoding_offers += 1
                        check_encoding(h, family, extract,
                                       encoding)
        assert shaped == 966, "shaped count"
        assert encoding_offers == 2898, "encoding offer count"
        assert literal_offers + literal_gate_failed == shaped, \
            "literal accounting"
        assert literal_offers >= 312, "length-52 literal offers"
        print("family={} shaped={} literal_offers={} "
              "literal_gate_failed={}".format(
                  family, shaped, literal_offers,
                  literal_gate_failed))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, \
        "grey digits"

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
    runners = {name: family_runner(digits)
               for name, digits in sources.items()}

    # harness.run passes only the harness to each callable; bind
    # the family name per source, preserving insertion order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
