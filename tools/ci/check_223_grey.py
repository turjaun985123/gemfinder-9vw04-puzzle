"""Seat 223, batch 23: source-sequence variants (agent-195 cell 3).

Pre-registration: experiments/batch-23/agent-223.md. Cell 3 of
agent-195 section 1A: the digit order itself was only ever reading
order, sorted, or shuffled-control. This seat varies ONLY the source
sequence (driver) and feeds each variant through canonical extraction
verbatim; pool, semantics, transforms, encodings are unchanged, so a
null closes these source orders under canonical extraction and
nothing else.

Driver variants (9), applied identically to real and controls:
  Anchor-order (digit drivers, length 20; anchors = the source
  letter's 20 grid positions, digit = that pair's digit):
    col_major        anchors sorted by (col, row)
    mirror_h         anchors sorted by flipH position (row, 24-col)
    mirror_v         anchors sorted by flipV position (20-row, col)
    partner_next     stable sort by letter of following pair
                     (flat reading order, wrapping past pair 524)
    partner_mirror_h stable sort by letter at flipH mirror position
    partner_mirror_v stable sort by letter at flipV mirror position
    ("sorted by partner letter" in 195 is underdetermined -- an O
    pair's own partner is a digit -- so the three readings above are
    declared and run; ascending only, reading-order tiebreak.)
  Two-digit chunks (value drivers 0..99, from the reading-order
  digit sequence d[0..19], cyclic):
    chunk_offset     (d1d2),(d3d4),...,(d19 d0)      10 values
    chunk_overlap    (d_i d_{i+1 mod 20}), i=0..19   20 values
    chunk_reversed   aligned chunks, digits swapped  10 values
  Reading-order driver itself is EXCLUDED (spent: batches 11-12
  cursor, seat 121 scan). Rot180/reversed anchor order is excluded:
  it equals the reversed digit sequence, which is 195 cell 2, not
  this seat. Aligned (unoffset, unreversed) chunks are excluded as
  the chunk baseline already covered by seat 128's granularity.

Canonical extraction (verbatim from seats 121/214):
  Digit drivers: pair cursor base 0/1 take-letter (advance by
  value+base mod 525 from index 0, take letter, driver cycling)
  and continuous forward next-matching-digit scan take-letter
  (pointer from pair 0, wrap, pointer past match). 52 picks each.
  Chunk drivers: pair cursor base 0/1 take-letter (52 picks) and
  take-pair (26 picks = 52 chars). No scan: a chunk value is not a
  digit, and reducing it mod 10 would invent a rule.
  Lengths 20/36/40/52 as prefixes of the 52-char extract.
  Transforms T1 identity; T2 lowercase; T3 lowercase + 0->o;
  T4 O->0 then swapcase. Mirrors M0 as-is, M1 reversed.
  Encodings E1 sha256(shaped); E2 sha256(mask-frame head6 tiled +
  '9vw04' + middle20 tiled + '9vw04'); E3 sha256d(shaped).
  Plus literal-WIF gate at length 52 (gate failures counted, never
  oracle-checked) and token gates counted per shaped string
  (full/repaired token, 'vw' bigram, v-and-w; counts only, never
  used to suppress a check).

Controls, identical pipeline, separate families, never merged:
  control_M/G/N: that letter's anchors/digits under the same variant.
  control_shuffled: the variant's own driver sequence shuffled with
  random.Random(20261211) -- same multiset, order destroyed. (For
  anchor variants the shuffle is post-variant, since shuffling
  anchors pre-sort would be undone by the sort itself.)
Family = source x variant (45 families), generation order source
(real, M, G, N, shuffled) x variant (declared order above) x stream
(cursor_b0, cursor_b1, scan / pair_b0, pair_b1) x length x transform
x mirror x encoding, then literal gate per shaped string at 52.
A hit is reproduced privately from that order + printed counters.

Accounting: digit variant = 3 streams, chunk variant = 4 streams;
per stream 32 shaped strings, 96 encoding offers, 8 literal-gate
evaluations. Per source 6*288 + 3*384 = 2880 encoding offers;
5 sources = 14,400 offers, hard cap 20,000 oracle checks
(real+controls, harness-enforced; offers alone are under cap, so
no truncation is possible and controls cannot be starved).
Degeneracies (T3==T2 on letter-only extracts, E2 frame depending
only on first 20 chars, a variant sequence coinciding with reading
order or another variant) are counted -- duplicates by the harness,
sequence coincidences by the audit counters printed per family --
never treated as signal and never suppressed.

CI-only (workspace law: no local runs). Output counts/hits only;
candidate strings, driver sequences, scalars and keys never print.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit or
relation hit (bare token printed by the harness).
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
ROWS, COLS = 21, 25
LENGTHS = (20, 36, 40, 52)
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
ANCHOR_VARIANTS = ("col_major", "mirror_h", "mirror_v",
                   "partner_next", "partner_mirror_h",
                   "partner_mirror_v")
CHUNK_VARIANTS = ("chunk_offset", "chunk_overlap", "chunk_reversed")
VARIANTS = ANCHOR_VARIANTS + CHUNK_VARIANTS
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
SOURCE_LETTER = {"real": "O", "control_M": "M",
                 "control_G": "G", "control_N": "N"}


def load_pairs():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == ROWS and all(len(r) == 2 * COLS for r in rows), \
        "grid shape"
    pairs = []
    for row in rows:
        for i in range(0, 2 * COLS, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
    assert len(pairs) == ROWS * COLS, "pair count"
    return pairs


PAIRS = load_pairs()


def anchors_for(letter, pairs=PAIRS):
    """(row, col, digit) for one letter's pairs, reading order."""
    anchors = [(idx // COLS, idx % COLS, digit)
               for idx, (ltr, digit) in enumerate(pairs)
               if ltr == letter]
    assert len(anchors) == 20, "anchor count"
    return anchors


def partner_letter(anchor, variant, pairs=PAIRS):
    row, col, _digit = anchor
    if variant == "partner_next":
        idx = (row * COLS + col + 1) % (ROWS * COLS)
    elif variant == "partner_mirror_h":
        idx = row * COLS + (COLS - 1 - col)
    elif variant == "partner_mirror_v":
        idx = (ROWS - 1 - row) * COLS + col
    else:
        raise ValueError("unknown partner variant")  # ours, safe
    return pairs[idx][0]


def anchor_driver(letter, variant, pairs=PAIRS):
    """Digit sequence of letter's anchors under an ordering variant."""
    anchors = anchors_for(letter, pairs)
    if variant == "col_major":
        ordered = sorted(anchors, key=lambda a: (a[1], a[0]))
    elif variant == "mirror_h":
        ordered = sorted(anchors,
                         key=lambda a: (a[0], COLS - 1 - a[1]))
    elif variant == "mirror_v":
        ordered = sorted(anchors,
                         key=lambda a: (ROWS - 1 - a[0], a[1]))
    elif variant in ("partner_next", "partner_mirror_h",
                     "partner_mirror_v"):
        # Python sort is stable: reading order breaks letter ties.
        ordered = sorted(
            anchors,
            key=lambda a: partner_letter(a, variant, pairs))
    else:
        raise ValueError("unknown anchor variant")  # ours, safe
    digits = [digit for _row, _col, digit in ordered]
    assert sorted(digits) == sorted(d for _r, _c, d in anchors), \
        "anchor variant is a permutation"
    return digits


def chunk_driver(digits, variant):
    """Two-digit chunk values from a 20-digit sequence, cyclic."""
    assert len(digits) == 20, "chunk source length"
    if variant == "chunk_offset":
        values = [10 * digits[i] + digits[(i + 1) % 20]
                  for i in range(1, 20, 2)]
    elif variant == "chunk_overlap":
        values = [10 * digits[i] + digits[(i + 1) % 20]
                  for i in range(20)]
    elif variant == "chunk_reversed":
        values = [10 * digits[i + 1] + digits[i]
                  for i in range(0, 20, 2)]
    else:
        raise ValueError("unknown chunk variant")  # ours, safe
    assert all(0 <= v <= 99 for v in values), "chunk value range"
    return values


def driver_for(source, variant):
    """Driver sequence for one source x variant family.

    Shuffled shuffles the real variant's driver (post-variant), so
    its multiset matches real exactly and only order is destroyed.
    """
    if variant in ANCHOR_VARIANTS:
        base = anchor_driver("O", variant) \
            if source == "control_shuffled" else \
            anchor_driver(SOURCE_LETTER[source], variant)
    else:
        letter = "O" if source == "control_shuffled" \
            else SOURCE_LETTER[source]
        reading = [digit for _r, _c, digit in anchors_for(letter)]
        base = chunk_driver(reading, variant)
    if source == "control_shuffled":
        shuffled = list(base)
        random.Random(SHUFFLE_SEED).shuffle(shuffled)
        assert sorted(shuffled) == sorted(base), \
            "shuffled is a permutation"
        return shuffled
    return base


def cursor_extract(values, base, take_pair, pairs=PAIRS):
    """Canonical cursor: advance by value+base mod 525, take."""
    picks = 26 if take_pair else 52
    cursor = 0
    out = []
    for i in range(picks):
        cursor = (cursor + values[i % len(values)] + base) \
            % len(pairs)
        letter, digit = pairs[cursor]
        out.append(letter + str(digit) if take_pair else letter)
    extract = "".join(out)
    assert len(extract) == 52, "cursor extract length"
    return extract


def scan_extract(digits, pairs=PAIRS):
    """Canonical continuous forward next-matching scan, take letter."""
    out = []
    ptr = 0
    for k in range(52):
        d = digits[k % len(digits)]
        for step in range(len(pairs)):
            idx = (ptr + step) % len(pairs)
            if pairs[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(pairs[idx][0])
        ptr = (idx + 1) % len(pairs)
    extract = "".join(out)
    assert len(extract) == 52 and extract.isupper(), "scan shape"
    return extract


def streams_for(variant, values):
    """Ordered (stream name, 52-char extract) for one driver."""
    if variant in ANCHOR_VARIANTS:
        return OrderedDict([
            ("cursor_b0", cursor_extract(values, 0, False)),
            ("cursor_b1", cursor_extract(values, 1, False)),
            ("scan", scan_extract(values)),
        ])
    return OrderedDict([
        ("cursor_b0", cursor_extract(values, 0, False)),
        ("cursor_b1", cursor_extract(values, 1, False)),
        ("pair_b0", cursor_extract(values, 0, True)),
        ("pair_b1", cursor_extract(values, 1, True)),
    ])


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


def mask_frame(shaped):
    frame = tile_to(shaped, 6) + "9vw04" + tile_to(shaped, 20) \
        + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, shaped, encoding):
    if encoding == "E1":
        h.check_string(shaped, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(shaped), family, lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(shaped, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def synthetic_self_test():
    """Pin variant geometry on toy data; verdict only, no values."""
    # Chunk forms on a known digit list.
    toy = list(range(10)) + list(range(10))
    assert chunk_driver(toy, "chunk_offset")[:3] == [12, 34, 56]
    assert chunk_driver(toy, "chunk_offset")[-1] == 90
    assert chunk_driver(toy, "chunk_overlap")[:3] == [1, 12, 23]
    assert chunk_driver(toy, "chunk_overlap")[-1] == 90
    assert chunk_driver(toy, "chunk_reversed")[:3] == [10, 32, 54]
    # Anchor ordering: column-major must group by column first.
    anchors = anchors_for("O")
    col_order = sorted(anchors, key=lambda a: (a[1], a[0]))
    assert [a[1] for a in col_order] == \
        sorted(a[1] for a in anchors), "col-major grouping"
    assert anchor_driver("O", "col_major") == \
        [d for _r, _c, d in col_order], "col-major digits"
    # Mirror orders are permutations distinct in construction from
    # reading order (equality of digits, if any, is audited below,
    # not asserted away).
    for variant in ANCHOR_VARIANTS:
        assert len(anchor_driver("O", variant)) == 20, "driver len"
    print("seat223_self_test=ok")


def family_runner(source, variant, audit):
    values = driver_for(source, variant)
    streams = streams_for(variant, values)
    expected_streams = 3 if variant in ANCHOR_VARIANTS else 4
    assert len(streams) == expected_streams, "stream count"

    def run(h, family):
        shaped_count = 0
        encoding_offers = 0
        literal_gate_failed = 0
        literal_gate_passed = 0
        token_full = 0
        token_bigram = 0
        token_v_and_w = 0
        for _stream, extract in streams.items():
            for length in LENGTHS:
                prefix = extract[:length]
                for tname in TRANSFORMS:
                    shaped0 = transform(prefix, tname)
                    for mirror in MIRRORS:
                        shaped = shaped0 if mirror == "M0" \
                            else shaped0[::-1]
                        shaped_count += 1
                        lowered = shaped.lower()
                        if "9vw04" in lowered or "9vwo4" in lowered:
                            token_full += 1
                        if "vw" in lowered:
                            token_bigram += 1
                        if "v" in lowered and "w" in lowered:
                            token_v_and_w += 1
                        for encoding in ENCODINGS:
                            encoding_offers += 1
                            check_encoding(h, family, shaped,
                                           encoding)
                        if length == 52:
                            if harness.literal_wif_scalar(shaped) \
                                    is None:
                                literal_gate_failed += 1
                            else:
                                literal_gate_passed += 1
                                h.check_string(shaped, family,
                                               lanes=("wif",))
        assert shaped_count == expected_streams * 32, "shaped count"
        assert encoding_offers == expected_streams * 96, "offer count"
        assert literal_gate_failed + literal_gate_passed == \
            expected_streams * 8, "literal gate count"
        print("family={} shaped={} encoding_offers={} "
              "literal_gate_failed={} literal_gate_passed={} "
              "token_full_gate={} token_bigram_gate={} "
              "token_v_and_w_gate={} seq_equals_reading={} "
              "seq_equals_earlier_variant={}".format(
                  family, shaped_count, encoding_offers,
                  literal_gate_failed, literal_gate_passed,
                  token_full, token_bigram, token_v_and_w,
                  audit[0], audit[1]))

    return run


def main():
    grey = [digit for _r, _c, digit in anchors_for("O")]
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    synthetic_self_test()

    # Audit (counts only): per source, does a variant driver coincide
    # with the reading-order / aligned-chunk baseline, or with an
    # earlier variant of the same source? Coincidence means that
    # family's extracts repeat spent/earlier work; it is reported,
    # not suppressed, so counters stay comparable across sources.
    families = OrderedDict()
    for source in SOURCES:
        letter = "O" if source == "control_shuffled" \
            else SOURCE_LETTER[source]
        reading = [digit for _r, _c, digit in anchors_for(letter)]
        aligned = [10 * reading[i] + reading[i + 1]
                   for i in range(0, 20, 2)]
        seen_drivers = []
        for variant in VARIANTS:
            values = driver_for(source, variant)
            baseline = reading if variant in ANCHOR_VARIANTS \
                else aligned
            equals_reading = 1 if values == baseline else 0
            equals_earlier = 1 if values in seen_drivers else 0
            seen_drivers.append(values)
            family = "{}__{}".format(source, variant)
            runner = family_runner(
                source, variant, (equals_reading, equals_earlier))
            families[family] = (
                lambda runner, fam: lambda h: runner(h, fam))(
                    runner, family)
    assert len(families) == 45, "family count"

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
