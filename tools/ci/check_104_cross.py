#!/usr/bin/env python3
"""Seat 104, batch 11, Round 2: grey-map cross-product, one slice.

Canonical semantics: agents/ROSTER2.md, "Batches 11-12
pre-registration" (binding). This seat's slice:
  pool        = grid-letters (525 pair-letters, reading order)
  base        = 1
  granularity = pair (map digits chunked into 10 two-digit values;
                grey chunks 10,21,96,75,31,43,92,29,03,14)

Selection: cursor starts at pool index 0; for each value v, advance
cursor by v+base modulo pool length, take the pool element at the
cursor. Extracted string: 10 letters. All 48 combinations:
  order     take (values as listed) | sort (values stably sorted
            ascending before selection)
  mirror    M0 extracted as-is | M1 extracted reversed
  transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 swapcase + O->0 (O replaced by 0 first, then
            swapcase, so the replacement is not undone by casing;
            mirror and transform commute for T1-T4, so their
            relative order cannot change any string)
  encoding  E1 sha256(extract); E2 sha256(mask-frame: first 6 of
            extract tiled + "9vw04" + extract tiled/truncated to
            20 + "9vw04", 36 chars); E3 sha256(sha256(extract))
Plus the literal-WIF lane whenever an extracted/transformed string
is 51/52 chars (harness shape/checksum gate; gate-failed strings
are not oracle-checked). In this slice every extract is 10 chars,
so the lane is implemented but expected to offer 0 scalars.

Controls, identical pipeline, reported as separate families:
control_M / control_G / control_N (that letter's 20 pair-digits,
derived from the grid in-script, chunked in pairs like grey) and
control_shuffled (the 20 grey digits shuffled once with
random.Random(20261211), then chunked in pairs like every source).

CI-only (workspace law: nothing run locally by this seat). Harness
cap 20000; output counts/hits only -- candidate strings, scalars
and keys are never printed. Generation order is deterministic
(family, then order, mirror, transform, encoding as listed above),
so a hit is reproduced privately from the printed counters.
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
GREY_DIGITS = "10219675314392290314"
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]
TOKEN = "9vw04"
BASE = 1
SEED = 20261211
CAP = 20000
ENCODINGS = (("E1", "sha256"), ("E2", None), ("E3", "sha256d"))


def load_pool_and_sources():
    """(525-letter pool, {family name: 20 digits}) from data/grid.txt."""
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    pool = []                       # pair-letters, reading order
    digits_by_letter = {}
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pool.append(letter)
            digits_by_letter.setdefault(letter, []).append(int(digit))
    assert len(pool) == 525, "pool size"
    sources = OrderedDict()
    for name, letter in (("real", "O"), ("control_M", "M"),
                         ("control_G", "G"), ("control_N", "N")):
        digits = digits_by_letter[letter]
        assert len(digits) == 20, "source pair count"
        sources[name] = digits
    assert "".join(str(d) for d in sources["real"]) == GREY_DIGITS, \
        "grey sequence"
    shuffled = list(sources["real"])
    random.Random(SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(sources["real"]), "shuffle perm"
    sources["control_shuffled"] = shuffled
    return pool, sources


POOL, SOURCES = load_pool_and_sources()


def chunks_of(digits):
    """Granularity=pair: 20 digits -> 10 two-digit values, as listed."""
    assert len(digits) == 20, "digit count"
    return [digits[i] * 10 + digits[i + 1] for i in range(0, 20, 2)]


assert chunks_of(SOURCES["real"]) == GREY_CHUNKS, "grey chunks"


def extract(values, order):
    """Cursor selection: start 0, advance by v+base mod 525, take."""
    if order == "sort":
        values = sorted(values)     # stable ascending
    cursor = 0
    letters = []
    for v in values:
        cursor = (cursor + v + BASE) % len(POOL)
        letters.append(POOL[cursor])
    return "".join(letters)


def transform(text, t):
    if t == "T1":
        return text
    if t == "T2":
        return text.lower()
    if t == "T3":
        return text.lower().replace("0", "o")
    if t == "T4":
        return text.replace("O", "0").swapcase()
    raise ValueError("unknown transform")   # our label, safe to print


def tile(text, length):
    reps = (length + len(text) - 1) // len(text)
    return (text * reps)[:length]


def mask_frame(text):
    """E2 preimage: head6 + token + middle20 + token = 36 chars."""
    frame = tile(text, 6) + TOKEN + tile(text, 20) + TOKEN
    assert len(frame) == 36, "frame length"
    return frame


def make_family(values):
    """One source through the identical 48-combination pipeline."""
    def run_family(harness, family_name):
        generated = 0
        for order in ("take", "sort"):
            picked = extract(values, order)
            assert len(picked) == 10, "extract length"
            for mirror in ("M0", "M1"):
                mirrored = picked if mirror == "M0" else picked[::-1]
                for t in ("T1", "T2", "T3", "T4"):
                    text = transform(mirrored, t)
                    if len(text) in (51, 52):
                        # Literal-WIF lane (never fires at length 10).
                        harness.check_string(text, family_name,
                                             lanes=("wif",))
                    for _e, lane in ENCODINGS:
                        if lane is None:        # E2: mask-frame sha256
                            harness.check_string(mask_frame(text),
                                                 family_name,
                                                 lanes=("sha256",))
                        else:                   # E1 sha256 / E3 double
                            harness.check_string(text, family_name,
                                                 lanes=(lane,))
                        generated += 1
        assert generated == 48, "combination count"
    return run_family


def main():
    families = OrderedDict()
    for name, digits in SOURCES.items():
        values = chunks_of(digits)
        # Bind name/values now; the harness calls source(harness).
        families[name] = (lambda n, v: lambda h: make_family(v)(h, n))(
            name, values)
    return Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
