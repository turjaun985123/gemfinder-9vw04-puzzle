"""Seat 109, batch 11, Round 2: grey-map cross-product, one slice.

Pre-registration: agents/ROSTER2.md, batches 11-12 canonical
semantics. Slice: pool = post-text-alnum (267 chars, see below),
base = 0, granularity = digit (grey O digits, 20 values).
Recut to canonical semantics; supersedes this seat's earlier
non-canonical axes, which are not run.

Pool definition (as before, binding): alphanumeric characters
only, in order, of the full original post text exactly as
blockquoted in PUZZLE.md (paragraph + 'Address showing proof of
funds 9vw04' + prize address; punctuation/emoji/arrow stripped,
digits of 0.02 and 2000.00 kept). The pool is hardcoded below
(public post text) and asserted in CI to equal the alnum
projection of the hardcoded raw post text; length 267
(paragraph 194 + Address...9vw04 31 + prize address 42).

Canonical semantics, exactly as pre-registered:
  Selection  cursor starts at pool index 0; for each value v,
             advance cursor by v+base (base=0) modulo pool length,
             take pool element at cursor. Extract = 20 chars.
  Order      take: values as listed; sort: values stably sorted
             ascending before selection.
  Transform  T1 identity; T2 lowercase; T3 lowercase + 0->o;
             T4 swapcase + O->0. (Applied to extracted string.)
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

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N
      digit sequence of that letter's grid pairs, reading order
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list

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
SHUFFLE_SEED = 20261211
BASE = 0

# Raw original post text exactly as blockquoted in PUZZLE.md
# (public text; line breaks collapsed to single spaces, which the
# alnum projection strips anyway).
RAW_POST = (
    "Today I wanted to do something special. I've been in Bitcoin "
    "for many years now. And I've loved it. I want to have you all "
    "the chance to win 0.02 bitcoin \u2248 $2,000.00 best of luck "
    "to you all. Everything for the private key can be found "
    "within this message. Address\u2b07\ufe0f showing proof of "
    "funds. 9vw04 bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
)

# POOL (binding definition in the module docstring): alnum chars
# only, in order, of RAW_POST. 267 chars: paragraph 194 +
# Address...9vw04 31 + prize address 42.
POOL = (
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


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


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
    assert len(values) == 20, "value count"

    def run(h, family):
        combos = 0
        literal_gate_failed = 0
        for order in ORDERS:
            ordered = values if order == "take" \
                else sorted(values)  # stable ascending
            extracted = select(ordered)
            assert len(extracted) == 20, "extract length"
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
    # Pool integrity: hardcoded pool == alnum projection of the
    # hardcoded raw post (binding definition, module docstring).
    assert "".join(c for c in RAW_POST if c.isalnum()) == POOL, \
        "pool projection"
    assert len(POOL) == 267 and POOL.isalnum(), "pool shape"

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
