"""Seat 120, batch 12, Round 2: grey-map cross-product, one slice.

Pre-registration: agents/ROSTER2.md, batches 11-12 canonical
semantics. Slice: pool = digit-stream(525) (the digit of each of
the 525 grid pairs, reading order, one digit char per element),
base = 1, granularity = pair (grey O digits chunked into two-digit
values 10,21,96,75,31,43,92,29,03,14; 10 values).

Canonical semantics, exactly as pre-registered:
  Selection  cursor starts at pool index 0; for each value v,
             advance cursor by v+base (base=1) modulo pool length,
             take pool element at cursor. Extract = 10 digit chars.
  Order      take: values as listed; sort: values stably sorted
             ascending before selection.
  Transform  T1 identity; T2 lowercase; T3 lowercase + 0->o;
             T4 O->0 first, then swapcase (coordinator ruling
             2026-12-11, uniform across seats).
             (Applied to extracted string. On this digit-only
             extract T1, T2 and T4 coincide, and T3 differs only
             where a '0' occurs; all 48 combos are still offered
             exactly as pre-registered, and any resulting harness
             duplicates are expected, not a signal.)
  Mirror     M0 extracted as-is; M1 extracted reversed.
             (Per-character transforms commute with reversal, so
             transform/mirror composition order cannot matter.)
  Encoding   E1 sha256(extract); E2 sha256(mask-frame: first 6 of
             extract tiled + '9vw04' + extract tiled/truncated to
             20 + '9vw04' = 36 chars); E3 sha256(sha256(extract)).
             Plus literal-WIF lane whenever an extracted/transformed
             string is 51/52 chars (gate-failed counts reported,
             not oracle-checked; here extract is 10 chars, so the
             lane gate-fails on all 16 strings per family).
  All 48 combos: order 2 x transform 4 x mirror 2 x encoding 3.

Controls, identical pipeline, chunked in pairs, counts reported
separately:
  control_M / control_G / control_N
      digit sequence of that letter's grid pairs, reading order,
      chunked into two-digit values
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list,
      then chunked into two-digit values

Hard cap 20,000 oracle checks (real+controls), harness-enforced.
CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code
is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family order take/sort x transform T1-T4 x mirror M0/M1
x encoding E1-E3, literal-WIF gate per transformed string).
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
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]
SHUFFLE_SEED = 20261211
BASE = 1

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
# Digit-stream pool: each pair's digit char, reading order.
POOL = "".join(str(digit) for _letter, digit in PAIRS)
assert len(POOL) == 525 and POOL.isdigit(), "pool size/shape"


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def chunk_pairs(digits):
    """Two-digit chunks: [d0, d1, d2, d3, ...] -> [10*d0+d1, ...]."""
    assert len(digits) == 20, "digit count"
    return [10 * digits[i] + digits[i + 1]
            for i in range(0, len(digits), 2)]


def select(values):
    """Cursor walk: start 0, advance by v+BASE mod pool, take."""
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


def check_encoding(h, family, extract, encoding):
    if encoding == "E1":
        h.check_string(extract, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(extract), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(extract, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def family_runner(values):
    """Callable(harness) running all 48 combos for one value source."""
    assert len(values) == 10, "value count"

    def run(h, family):
        combos = 0
        literal_gate_failed = 0
        for order in ORDERS:
            ordered = values if order == "take" \
                else sorted(values)  # stable ascending
            extracted = select(ordered)
            assert len(extracted) == 10 and extracted.isdigit(), \
                "extract length/shape"
            for tname in TRANSFORMS:
                shaped = transform(extracted, tname)
                for mirror in MIRRORS:
                    extract = shaped if mirror == "M0" else shaped[::-1]
                    # Literal-WIF lane, gated on 51/52 chars.
                    if len(extract) in (51, 52):
                        h.check_string(extract, family, lanes=("wif",))
                    else:
                        literal_gate_failed += 1
                    for encoding in ENCODINGS:
                        combos += 1
                        check_encoding(h, family, extract, encoding)
        assert combos == 48, "combo count"
        print("family={} literal_gate_failed={}".format(
            family, literal_gate_failed))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert chunk_pairs(grey) == GREY_CHUNKS, "grey chunks"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", chunk_pairs(grey)),
        ("control_M", chunk_pairs(digits_for("M"))),
        ("control_G", chunk_pairs(digits_for("G"))),
        ("control_N", chunk_pairs(digits_for("N"))),
        ("control_shuffled", chunk_pairs(shuffled)),
    ])
    runners = {name: family_runner(values)
               for name, values in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
