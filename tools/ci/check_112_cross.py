#!/usr/bin/env python3
"""Seat 112, batch 12, Round 2: grey-map cross-product, one slice.

Canonical semantics: agents/ROSTER2.md, "Batches 11-12
pre-registration". Slice for this seat:
  pool        = post-text-alnum (267 chars, as check_110)
  base        = 1
  granularity = pair

POOL DEFINITION (binding, from the seat brief; same for the
post-text-alnum seats): alphanumeric chars only, in order, of the
full original post text as blockquoted in PUZZLE.md (paragraph +
"Address showing proof of funds 9vw04" + prize address;
punctuation/emoji stripped, the 0.02 / 2,000.00 digits kept). The
pool is hardcoded below as one segment per post word/number/address
(case preserved as posted) so the transcription is auditable word by
word against PUZZLE.md; joining the segments gives the 267-char pool,
whose elements are single characters. Identical to check_110's pool;
only base differs (1 here, 0 there).

Canonical pipeline (ROSTER2, exact):
  Map sequence S: pair granularity = the 20 source digits chunked
    into 10 two-digit values (grey: 10,21,96,75,31,43,92,29,03,14).
  Order: take-order = values as listed; sort-order = values stably
    sorted ascending before selection.
  Selection: cursor starts at pool index 0; for each value v, advance
    cursor by v + base (base = 1 here) modulo pool length, take the
    pool element at the cursor. 10 values -> 10-char extract.
  Transform (applied to the extracted string):
    T1 identity; T2 lowercase; T3 lowercase + 0->o;
    T4 O->0 first, then swapcase (coordinator ruling 2026-12-11,
    uniform across seats; order matters -- swapcase first would
    turn 'o' into 'O' and then wrongly map it to '0').
  Mirror: M0 extracted as-is; M1 extracted reversed.
  Encoding (scalar lane, on the transformed/mirrored string):
    E1 sha256(string);
    E2 sha256(mask-frame: first 6 chars of the string tiled +
       "9vw04" + string tiled/truncated to 20 + "9vw04" = 36 chars);
    E3 sha256(sha256(string)) double-hash.
  Plus the literal-WIF lane whenever a transformed/mirrored string
  is 51/52 chars (here extracts are 10 chars, so none is eligible;
  the eligible count is printed, gate failures are not oracle-checked).
  Axes: order 2 x transform 4 x mirror 2 x encoding 3 = 48 combos.

Controls, identical pipeline, counts reported separately and never
merged into candidate totals: M, G and N digit sequences (that
letter's grid pairs, reading order, chunked in pairs like the grey)
and one shuffled grey sequence (grey digits shuffled with
random.Random(20261211), then chunked in pairs).

Harness: tools/ci/harness.py, cap 20,000 oracle checks (real +
controls), counts/hits only. Candidate strings, scalars and keys are
never printed; a hit prints counters plus a bare HIT and exits 2,
reproduced privately from the deterministic generation order
(source, then order/transform/mirror/encoding as listed above).
Not run locally (CI is the judge); coordinator wires CI.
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

# Binding pool, hardcoded one segment per post word/number/address,
# alnum only, case as posted, in post order: paragraph, then
# Address/showing/proof/of/funds/9vw04, then the prize address.
# "002" is 0.02 and "200000" is 2,000.00 with punctuation stripped
# and digits kept; "Ive" is "I've" with the apostrophe gone.
# Identical to check_110_cross.py (same pool, base differs only).
POOL_SEGMENTS = (
    "Today", "I", "wanted", "to", "do", "something", "special",
    "Ive", "been", "in", "Bitcoin", "for", "many", "years", "now",
    "And", "Ive", "loved", "it", "I", "want", "to", "have", "you",
    "all", "the", "chance", "to", "win", "002", "bitcoin", "200000",
    "best", "of", "luck", "to", "you", "all", "Everything", "for",
    "the", "private", "key", "can", "be", "found", "within", "this",
    "message", "Address", "showing", "proof", "of", "funds", "9vw04",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
)
POOL = "".join(POOL_SEGMENTS)
assert len(POOL) == 267 and POOL.isalnum(), "pool shape"
assert POOL.endswith(TOKEN
                     + "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"), \
    "pool tail (token + prize address)"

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


def load_sources():
    """Ordered {family: 10 chunk values}: grey, M/G/N controls and
    the seed-20261211 shuffled-grey control, all chunked in pairs.
    Digit sequences come from data/grid.txt; grey is asserted."""
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    seqs = dict((letter, []) for letter in "MGNO")
    for row in rows:
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            if letter in seqs:
                seqs[letter].append(int(digit))
    assert all(len(v) == 20 for v in seqs.values()), "colour counts"
    assert "".join(str(d) for d in seqs["O"]) == GREY, "grey sequence"
    assert chunk_pairs(seqs["O"]) == GREY_CHUNKS, "grey chunks"
    shuffled = list(seqs["O"])
    random.Random(SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(seqs["O"]), "shuffle multiset"
    return OrderedDict([
        ("grey", chunk_pairs(seqs["O"])),
        ("control_M", chunk_pairs(seqs["M"])),
        ("control_G", chunk_pairs(seqs["G"])),
        ("control_N", chunk_pairs(seqs["N"])),
        ("control_shuffled", chunk_pairs(shuffled)),
    ])


def extract(values, order):
    """Canonical selection: cursor starts at pool index 0; for each
    value v (as listed, or stably sorted ascending for sort-order),
    advance cursor by v + BASE modulo pool length and take the pool
    element at the cursor."""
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
        # O->0 FIRST, then swapcase (ROSTER2 coordinator ruling).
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
            assert len(core) == 10, "extract length"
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
    sources = load_sources()
    families = OrderedDict(
        (name, run_source(values, name))
        for name, values in sources.items())
    # Counts only: 5 sources x 48 combos = 240 encoding offers
    # (48 real + 192 control, reported per family, never merged),
    # far under the 20,000 cap; truncation cannot engage.
    print("pool_len={} sources={} combos_per_source=48 "
          "encoding_offers=240 cap=20000".format(
              len(POOL), len(sources)))
    rc = Harness(cap=20000).run(families)
    print("literal_eligible={}".format(literal_eligible[0]))
    return rc


if __name__ == "__main__":
    sys.exit(main())
