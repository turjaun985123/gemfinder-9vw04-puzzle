#!/usr/bin/env python3
"""Seat 108, batch 11, Round 2: grey-map cross-product, one slice.

Canonical semantics: agents/ROSTER2.md, "Batches 11-12
pre-registration". Slice for this seat:
  pool        = grid-pairs(525)
  base        = 1
  granularity = pair

Pool: the 525 (letter, digit) pairs of data/grid.txt in reading
order; each pool element is the 2-char pair string, so 10 picks give
a 20-char extract.

Canonical pipeline (ROSTER2, exact):
  Map sequence S: pair granularity = the 20 source digits chunked
    into 10 two-digit values (grey: 10,21,96,75,31,43,92,29,03,14).
  Order: take-order = values as listed; sort-order = values stably
    sorted ascending before selection.
  Selection: cursor starts at pool index 0; for each value v, advance
    cursor by v + base (base = 1 here) modulo pool length (525),
    take the pool element at the cursor.
  Transform (applied to the extracted string):
    T1 identity; T2 lowercase; T3 lowercase + 0->o;
    T4 swapcase + O->0 (O replaced by 0, then swapcase, so the
    O->0 clause is effective on this uppercase-letter pool).
  Mirror: M0 extracted as-is; M1 extracted reversed.
  Encoding (scalar lane, on the transformed/mirrored string):
    E1 sha256(string);
    E2 sha256(mask-frame: first 6 chars of the string tiled +
       "9vw04" + string tiled/truncated to 20 + "9vw04" = 36 chars);
    E3 sha256(sha256(string)) double-hash.
  Plus the literal-WIF lane whenever a transformed/mirrored string
  is 51/52 chars (here extracts are 20 chars, so none is eligible;
  the eligible count is printed, gate failures are not
  oracle-checked).
  Axes: order 2 x transform 4 x mirror 2 x encoding 3 = 48 combos.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: M, G and N digit sequences (that
letter's grid pairs, reading order, chunked in pairs like the grey)
and one shuffled grey sequence (grey digits shuffled with
random.Random(20261211), then chunked in pairs).

Harness: tools/ci/harness.py, cap 20,000 oracle checks (real +
controls), counts/hits only. Candidate strings, scalars and keys
are never printed; a hit prints counters plus a bare HIT and
exits 2, reproduced privately from the deterministic generation
order (source, then order/transform/mirror/encoding as listed
above). Not run locally (CI is the judge); coordinator wires CI.
"""
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY = "10219675314392290314"
GREY_CHUNKS = [10, 21, 96, 75, 31, 43, 92, 29, 3, 14]  # ROSTER2
SEED = 20261211
BASE = 1
TOKEN = "9vw04"

ORDERS = ("take", "sort")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
assert len(ORDERS) * len(TRANSFORMS) * len(MIRRORS) \
    * len(ENCODINGS) == 48, "combo count"

literal_eligible = [0]  # counts only; strings are never printed


def chunk_pairs(digits):
    """Pair granularity: 20 digits -> 10 two-digit values, in order."""
    assert len(digits) == 20, "digit count"
    return [10 * digits[i] + digits[i + 1] for i in range(0, 20, 2)]


def load_pool_and_sources():
    """(525-pair pool, ordered {family: 10 chunk values}).

    Pool elements are 2-char pair strings in reading order. Sources:
    grey, M/G/N controls and the seed-20261211 shuffled-grey
    control, all chunked in pairs. Digit sequences come from
    data/grid.txt; grey is asserted against ROSTER2.
    """
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pool = []
    seqs = dict((letter, []) for letter in "MGNO")
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pool.append(letter + digit)
            if letter in seqs:
                seqs[letter].append(int(digit))
    assert len(pool) == 525, "pool size"
    assert all(len(v) == 20 for v in seqs.values()), "colour counts"
    assert "".join(str(d) for d in seqs["O"]) == GREY, "grey sequence"
    assert chunk_pairs(seqs["O"]) == GREY_CHUNKS, "grey chunks"
    shuffled = list(seqs["O"])
    random.Random(SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(seqs["O"]), "shuffle multiset"
    sources = OrderedDict([
        ("grey", chunk_pairs(seqs["O"])),
        ("control_M", chunk_pairs(seqs["M"])),
        ("control_G", chunk_pairs(seqs["G"])),
        ("control_N", chunk_pairs(seqs["N"])),
        ("control_shuffled", chunk_pairs(shuffled)),
    ])
    return pool, sources


POOL, SOURCES = load_pool_and_sources()


def extract(values, order):
    """Canonical selection: cursor starts at pool index 0; for each
    value v (as listed, or stably sorted ascending for sort-order),
    advance cursor by v + BASE modulo pool length and take the pool
    element (2 chars) at the cursor. 10 picks -> 20-char extract."""
    seq = list(values) if order == "take" else sorted(values)
    cursor = 0
    out = []
    for v in seq:
        cursor = (cursor + v + BASE) % len(POOL)
        out.append(POOL[cursor])
    return "".join(out)


def transform(text, name):
    if name == "T1":
        return text
    if name == "T2":
        return text.lower()
    if name == "T3":
        return text.lower().replace("0", "o")
    if name == "T4":
        # O->0 first, then swapcase: on this uppercase-letter pool
        # swapcase-first would turn O into o and the O->0 clause
        # could never fire.
        return text.replace("O", "0").swapcase()
    raise ValueError("unknown transform")  # our label, safe


def tile(text, length):
    """Text tiled (repeated) and truncated to exactly length chars."""
    assert text, "tile source"
    return (text * (length // len(text) + 1))[:length]


def mask_frame(text):
    """E2 frame: first 6 of the string tiled + token + string
    tiled/truncated to 20 + token = 36 chars."""
    frame = tile(text, 6) + TOKEN + tile(text, 20) + TOKEN
    assert len(frame) == 36, "frame length"
    return frame


def run_source(values, family):
    """Callable(harness): all 48 combos for one source, plus the
    literal-WIF lane on any 51/52-char transformed/mirrored string
    (offered once per such string, before its encoding lanes)."""
    def run(harness):
        combos = 0
        for order in ORDERS:
            core = extract(values, order)
            assert len(core) == 20, "extract length"
            for tname in TRANSFORMS:
                shaped = transform(core, tname)
                for mirror in MIRRORS:
                    text = shaped if mirror == "M0" else shaped[::-1]
                    if len(text) in (51, 52):
                        literal_eligible[0] += 1
                        harness.check_string(text, family,
                                             lanes=("wif",))
                    for encoding in ENCODINGS:
                        combos += 1
                        if encoding == "E1":
                            harness.check_string(
                                text, family, lanes=("sha256",))
                        elif encoding == "E2":
                            harness.check_string(
                                mask_frame(text), family,
                                lanes=("sha256",))
                        else:  # E3
                            harness.check_string(
                                text, family, lanes=("sha256d",))
        assert combos == 48, "combos per source"
    return run


def main():
    families = OrderedDict(
        (name, run_source(values, name))
        for name, values in SOURCES.items())
    # Counts only: 5 sources x 48 combos = 240 encoding offers
    # (48 real + 192 control, reported per family, never merged),
    # far under the 20,000 cap; truncation cannot engage.
    print("pool_len={} sources={} combos_per_source=48 "
          "encoding_offers=240 cap=20000".format(
              len(POOL), len(families)))
    rc = Harness(cap=20000).run(families)
    print("literal_eligible={}".format(literal_eligible[0]))
    return rc


if __name__ == "__main__":
    sys.exit(main())
