"""Seat 106, batch 11, Round 2: grey-map cross-product, one slice.

RECUT to canonical semantics. Pre-registration: agents/ROSTER2.md,
batches 11-12. Slice: pool = grid-pairs (525 letter/digit pairs,
reading order), base = 0, granularity = pair (grey O digits chunked
into two-digit values 10,21,96,75,31,43,92,29,03,14; 10 values).
An earlier draft of this seat invented its own axis definitions
before ROSTER2 landed; those are discarded wholesale, were never
run, and nothing from them is carried over.

Canonical semantics, exactly as pre-registered:
  Selection  cursor starts at pool index 0; for each value v,
             advance cursor by v+base (base=0) modulo pool length
             (525), take pool element at cursor (a 2-char pair).
             Extract = 10 pairs = 20 chars.
  Order      take: values as listed; sort: values stably sorted
             ascending before selection.
  Transform  T1 identity; T2 lowercase; T3 lowercase + 0->o;
             T4 swapcase + O->0, applied in that written order
             (swapcase first, then O->0). Applied to the extracted
             string.
  Mirror     M0 extracted as-is; M1 extracted reversed.
             (Per-character transforms commute with reversal, so
             transform/mirror composition order cannot matter.)
  Encoding   E1 sha256(extract); E2 sha256(mask-frame: first 6 of
             extract tiled + '9vw04' + extract tiled/truncated to
             20 + '9vw04' = 36 chars); E3 sha256(sha256(extract)).
             Plus literal-WIF lane whenever an extracted/transformed
             string is 51/52 chars (gate-failed counts reported,
             not oracle-checked; here extract is 20 chars, so the
             lane gate-fails on all 16 strings per family).
  All 48 combos: order 2 x transform 4 x mirror 2 x encoding 3.

Controls, identical pipeline (digit sequence chunked into pairs
exactly like the real source), counts reported separately:
  control_M / control_G / control_N
      digit sequence of that letter's grid pairs, reading order
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list,
      then chunked into pairs like every other source
Controls are additionally processed chunked: the real family runs
first (all 16 strings), then controls run in rounds of 4 strings
per control, round-robin control_M, control_G, control_N,
control_shuffled (4 rounds), so any cap truncation would fall
evenly across controls instead of starving the last one.

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit 0 =
exhausted, hits 0; exit 2 = hit (bare "HIT", reproduced privately
from the deterministic generation order: real's 16 strings in
order take/sort x transform T1-T4 x mirror M0/M1, each string
offered literal-WIF gate first then encodings E1-E3; then the
chunked control rounds in the same within-family string order).
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
CAP = 20000
GREY_DIGITS = "10219675314392290314"
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]
SHUFFLE_SEED = 20261211
BASE = 0
CHUNK = 4  # strings per control per round (16 strings = 4 rounds)

ORDERS = ("take", "sort")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")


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
POOL = [letter + str(digit) for letter, digit in PAIRS]
assert len(POOL) == 525, "pool size"
assert all(len(element) == 2 for element in POOL), "pool element size"


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def chunk_pairs(digits):
    """Pair granularity: 20 digits -> 10 two-digit values."""
    assert len(digits) == 20, "digit count"
    values = [digits[i] * 10 + digits[i + 1]
              for i in range(0, 20, 2)]
    assert len(values) == 10, "value count"
    return values


def select(values):
    """Cursor walk: start 0, advance by v+BASE mod pool, take pair."""
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + BASE) % len(POOL)
        out.append(POOL[cursor])
    return "".join(out)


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


def strings_for(values):
    """The 16 (order, transform, mirror) strings, deterministic
    order. Each is offered through the literal-WIF gate plus
    encodings E1-E3: 16 x 3 = 48 combos. Strings stay in memory
    only and are never printed."""
    assert len(values) == 10, "value count"
    out = []
    for order in ORDERS:
        ordered = values if order == "take" \
            else sorted(values)  # stable ascending
        extracted = select(ordered)
        assert len(extracted) == 20, "extract length"
        for tname in TRANSFORMS:
            shaped = transform(extracted, tname)
            for mirror in MIRRORS:
                out.append(shaped if mirror == "M0" else shaped[::-1])
    assert len(out) == 16, "string count"
    return out


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def offer(h, family, extract):
    """One string: literal-WIF lane if 51/52 chars, then E1-E3."""
    if len(extract) in (51, 52):
        h.check_string(extract, family, lanes=("wif",))
    for encoding in ENCODINGS:
        check_encoding(h, family, extract, encoding)


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert chunk_pairs(grey) == GREY_CHUNKS, "grey chunks"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    # Every source, controls included, is chunked into pairs.
    sources = [
        ("real", chunk_pairs(grey)),
        ("control_M", chunk_pairs(digits_for("M"))),
        ("control_G", chunk_pairs(digits_for("G"))),
        ("control_N", chunk_pairs(digits_for("N"))),
        ("control_shuffled", chunk_pairs(shuffled)),
    ]
    families = [(name, strings_for(values)) for name, values in sources]
    for name, strings in families:
        assert len(strings) * len(ENCODINGS) == 48, "combo count"
        gate_failed = sum(1 for s in strings if len(s) not in (51, 52))
        print("family={} literal_gate_failed={}".format(
            name, gate_failed))

    h = harness.Harness(cap=CAP)
    harness.self_test()
    h._started = time.monotonic()
    try:
        for s in families[0][1]:  # real first: all 16 strings
            offer(h, "real", s)
        controls = families[1:]  # chunked round-robin, 4 x 4
        for start in range(0, 16, CHUNK):
            for name, strings in controls:
                for s in strings[start:start + CHUNK]:
                    offer(h, name, s)
    except harness.HitFound:
        h.report()
        print("HIT")
        return 2
    h.report()
    return 0


if __name__ == "__main__":
    sys.exit(main())
