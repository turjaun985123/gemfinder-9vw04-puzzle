"""Seat 271, batch 28: base conversions of the digit stream.

Pre-registration (fixed here and in experiments/batch-28/agent-271.md
before any CI run; a miss closes exactly this enumeration):

Already spent by seat 078 (full/reversed/column-major/row-mirror digit
streams): packing bases {26,27,36,100,256}, decimal (10) and hex (16)
whole-value parses, pad-2/pad-3 parses (= bases 100/1000 and 256),
all reduced mod n. Seat 077 spent colour-stream decimal parses.
This seat therefore does NOT re-offer whole-value mod-n parses in
bases {10,16,26,27,36,100,256,1000}; it offers the conversions those
seats did not:

  Whole-stream pipeline P(s) for a digit list s (length 525 or 20):
    * packing (Horner, digit values 0-9) in every radix 11..64 except
      the spent {16,26,27,36}, reduced mod n        (50 offers)
    * full values in bases {10,16,58,64} reduced mod 2^256 and
      mod (n-1)+1                                    (8 offers)
    * full values in bases {10,16,58,64} split into 256-bit blocks
      (least-significant block first; 525-digit bounds 7/9/13/13,
      colour streams are < 2^256 so this block is skipped there)
    * complement digits (9-d) packed base 10 and base 16 mod n (2)
    * shifted digits (d+1) packed base 11 mod n        (1)
    * alphabet-symbol lanes: base58 symbol values ('1'-'9' -> 0-8)
      with '0' dropped, and with '0' read as symbol 'o' (value 46);
      base64 symbol values (52+d) packed base 64       (3)
    * fraction readings: floor(n * D / 10^L), floor(2^256 * D / 10^L)
      for the decimal value D, and the same pair for the hex value
      H over 16^L                                      (4)
    * output-side conversions (525-digit streams only): D written in
      hex, first/last 64 hex chars as integers (2); D written in
      base58, first/last 52 chars packed as base58 numbers mod n
      (2) plus a literal-WIF gate evaluation of each (offered only
      if the gate passes, <= 2); H written in decimal, first/last
      77 digits as integers (2); H written in base58, first/last
      52 chars packed mod n (2).                       (<= 10)
  Radices 2..9 are excluded by construction: the stream contains
  every digit 0-9, so no literal base-2..9 reading of the string
  exists; packing digit values >= radix is not a base conversion
  of the string and is not offered.

  Windows (525-digit streams, orders fwd/rev/column-major only):
  every stride-1 window, value reduced mod n, of decimal length
  77 (449) and 78 (448), hex length 64 (462), base58-packing
  length 44 (482), base64-packing length 43 (483): 2,324 offers
  per stream. 77 decimal digits is the exact scalar size
  (10^77 < n < 10^78, so reduction is the identity there).

  Row/column streams: 21 rows (25 digits) + 25 columns (21 digits),
  each forward and reversed, packed in bases {10,16,58} mod n:
  276 offers per grid.

  Colour streams: O (grey, real) vs M/G/N/shuffled-O controls,
  each forward and reversed, through P(s) minus blocks/output-side
  (value < 2^256; output strings shorter than the window sizes),
  plus tiled-rotation windows: the 20 digits tiled and read at
  every rotation offset 0..19 as decimal-77, hex-64 and
  base58-packing-44 values mod n (60 offers per direction).

Controls, identical pipeline, counts separate, never merged:
  Tier B (whole stream / windows / rows-cols): real grid vs a
  shuffled grid (digit multiset permuted into the same positions,
  random.Random(271271)); orders fwd, rev, column-major,
  row-mirror, bottom-up for whole-value, first three for windows.
  M/G/N are 20-digit streams and cannot control a 525-digit
  pipeline; they control the colour tier, where lengths match.
  Tier A (colour): O vs M, G, N, shuffled-O
  (random.Random(20261211), the seat-229 convention).

Generated-offer bound, by construction:
  whole 10 streams x <= 120 (50 radix + 8 reductions + <= 42
  blocks + 2 complement + 1 shifted + 3 symbol + 4 fraction +
  <= 10 output-side) = <= 1,200; windows 6 x 2,324 = 13,944;
  rows/cols 2 x 276 = 552; colour 10 directions x 128
  (68 whole-pipeline + 60 tiled-rotation) = 1,280.
  Total <= 16,976, the bound asserted below. Hard cap 20,000
  oracle checks (real + controls), harness-enforced; truncated
  must print 0.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit or
relation hit (bare token; reproduced privately from the
deterministic family order below, never from CI output).
Family order: real whole (fwd, rev, col_major, row_mirror,
bottom_up), control_shuffled whole (same orders), real windows
(fwd, rev, col_major), control_shuffled windows, real rows_cols,
control_shuffled rows_cols, colour_O, control_M, control_G,
control_N, control_shuffled_O. Within a family the offer order is
the order listed in this docstring.
"""
import json
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
N = harness.N
RADICES = [b for b in range(11, 65) if b not in (16, 26, 27, 36)]
FULL_BASES = (10, 16, 58, 64)
ORDERS = ("fwd", "rev", "col_major", "row_mirror", "bottom_up")
WINDOW_ORDERS = ("fwd", "rev", "col_major")
# (kind, window length, offers for a 525-digit stream)
WINDOWS = (("dec", 77, 449), ("dec", 78, 448), ("hex", 64, 462),
           ("pack58", 44, 482), ("pack64", 43, 483))
BOUND = 16976
CAP = 20000
B58 = harness.verify.B58
B58_VALUE = {c: i for i, c in enumerate(B58)}

# Anchors from prior seats, asserted against data/ below.
COLOUR_ANCHORS = {
    "O": "10219675314392290314",
    "M": "68731067807659145623",
    "G": "83243758425942567565",
    "N": "89348895941534286895",
}
DIGIT_FREQ = [52, 51, 61, 58, 54, 53, 55, 53, 45, 43]  # seat 004


def load_grid():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    pairs = []
    digit_rows = []
    for row in rows:
        drow = []
        for i in range(0, 50, 2):
            letter, digit = row[i], row[i + 1]
            assert letter.isalpha() and digit.isdigit(), "pair shape"
            pairs.append((letter, int(digit)))
            drow.append(int(digit))
        assert len(drow) == 25, "digit row length"
        digit_rows.append(drow)
    assert len(pairs) == 525, "pair count"
    flat = [d for drow in digit_rows for d in drow]
    freq = [flat.count(d) for d in range(10)]
    assert freq == DIGIT_FREQ, "digit frequency anchor"
    with open(os.path.join(REPO, "data", "puzzle.json")) as fh:
        meta = json.load(fh)
    assert meta["compressed_pubkey"] == harness.TARGET_PUB, \
        "target pubkey anchor"
    assert meta["grid"]["chars"] == 1050, "grid chars anchor"
    assert meta["grid"]["rows_visible"] == 21, "grid rows anchor"
    assert meta["token"] == "9vw04", "token anchor"
    return pairs, digit_rows


def colour_digits(pairs, letter):
    digits = [d for ltr, d in pairs if ltr == letter]
    assert len(digits) == 20, "colour digit count"
    assert "".join(str(d) for d in digits) == \
        COLOUR_ANCHORS[letter], "colour anchor"
    return digits


def orders_of(digit_rows):
    """The five pre-registered readings of a 21x25 digit grid."""
    fwd = [d for drow in digit_rows for d in drow]
    col_major = [digit_rows[r][c] for c in range(25)
                 for r in range(21)]
    row_mirror = [d for drow in digit_rows for d in reversed(drow)]
    bottom_up = [d for drow in reversed(digit_rows) for d in drow]
    out = OrderedDict([
        ("fwd", fwd),
        ("rev", list(reversed(fwd))),
        ("col_major", col_major),
        ("row_mirror", row_mirror),
        ("bottom_up", bottom_up),
    ])
    for stream in out.values():
        assert len(stream) == 525, "order length"
    return out


def pack_mod(values, base):
    """Horner packing of digit values in `base`, reduced mod n."""
    acc = 0
    for v in values:
        acc = (acc * base + v) % N
    return acc


def pack_full(values, base):
    acc = 0
    for v in values:
        acc = acc * base + v
    return acc


def to_base58(value):
    assert value > 0, "base58 of positive"
    chars = []
    while value:
        value, rem = divmod(value, 58)
        chars.append(B58[rem])
    return "".join(reversed(chars))


def self_test():
    """Synthetic conversion checks; no candidate material."""
    assert len(RADICES) == 50, "radix count"
    assert pack_full([1, 0, 1], 10) == 101, "decimal packing"
    assert pack_full([1, 0, 1], 16) == 257, "hex packing"
    assert pack_mod([9, 9], 10) == 99, "packing mod n"
    assert to_base58(58) == "21", "base58 encode"
    assert B58_VALUE["o"] == 46, "base58 symbol o"
    assert B58_VALUE["1"] == 0 and B58_VALUE["9"] == 8, \
        "base58 digit symbols"
    assert sum(w[2] for w in WINDOWS) == 2324, "window offers"
    for _kind, length, offers in WINDOWS:
        assert offers == 525 - length + 1, "window count formula"
    assert 10 ** 77 < N < 10 ** 78, "77-digit scalar size"
    # 256-bit block decomposition reconstructs a synthetic value.
    value = (1 << 300) + 12345
    blocks = []
    rest = value
    while rest:
        blocks.append(rest & ((1 << 256) - 1))
        rest >>= 256
    assert sum(b << (256 * i) for i, b in enumerate(blocks)) == \
        value, "block reconstruction"
    print("seat271_self_test=ok")


def whole_pipeline(h, family, s, full_length):
    """Pipeline P(s) from the docstring, in the listed order."""
    offers = 0
    for base in RADICES:
        h.check_scalar(pack_mod(s, base), family)
        offers += 1
    full = {base: pack_full(s, base) for base in FULL_BASES}
    for base in FULL_BASES:
        h.check_scalar(full[base] % (1 << 256), family)
        h.check_scalar(full[base] % (N - 1) + 1, family)
        offers += 2
    if full_length:
        for base in FULL_BASES:
            rest = full[base]
            while rest:
                h.check_scalar(rest & ((1 << 256) - 1), family)
                rest >>= 256
                offers += 1
    complement = [9 - d for d in s]
    h.check_scalar(pack_mod(complement, 10), family)
    h.check_scalar(pack_mod(complement, 16), family)
    offers += 2
    h.check_scalar(pack_mod([d + 1 for d in s], 11), family)
    offers += 1
    dropped = [d - 1 for d in s if d != 0]
    h.check_scalar(pack_mod(dropped, 58), family)
    as_o = [46 if d == 0 else d - 1 for d in s]
    h.check_scalar(pack_mod(as_o, 58), family)
    h.check_scalar(pack_mod([52 + d for d in s], 64), family)
    offers += 3
    length = len(s)
    h.check_scalar(N * full[10] // 10 ** length, family)
    h.check_scalar((1 << 256) * full[10] // 10 ** length, family)
    h.check_scalar(N * full[16] // 16 ** length, family)
    h.check_scalar((1 << 256) * full[16] // 16 ** length, family)
    offers += 4
    if full_length:
        dec_hex = format(full[10], "x")
        assert len(dec_hex) > 64, "decimal-to-hex length"
        h.check_scalar(int(dec_hex[:64], 16) % N, family)
        h.check_scalar(int(dec_hex[-64:], 16) % N, family)
        offers += 2
        gate_passed = 0
        for text in (to_base58(full[10]), to_base58(full[16])):
            assert len(text) > 52, "base58 output length"
            for piece in (text[:52], text[-52:]):
                values = [B58_VALUE[c] for c in piece]
                h.check_scalar(pack_mod(values, 58), family)
                offers += 1
        # Literal-WIF gate on the decimal value's base58 head/tail.
        dec_b58 = to_base58(full[10])
        for piece in (dec_b58[:52], dec_b58[-52:]):
            scalar = harness.literal_wif_scalar(piece)
            if scalar is not None:
                gate_passed += 1
                h.check_scalar(scalar, family)
                offers += 1
        hex_dec = str(full[16])
        assert len(hex_dec) > 77, "hex-to-decimal length"
        h.check_scalar(int(hex_dec[:77]) % N, family)
        h.check_scalar(int(hex_dec[-77:]) % N, family)
        offers += 2
        print("family={} literal_gate_passed={}".format(
            family, gate_passed))
    print("family={} whole_offers={}".format(family, offers))
    return offers


def windows_pipeline(h, family, s):
    assert len(s) == 525, "window stream length"
    text = "".join(str(d) for d in s)
    offers = 0
    for kind, length, expected in WINDOWS:
        count = 0
        for start in range(525 - length + 1):
            window = s[start:start + length]
            if kind == "dec":
                value = int(text[start:start + length]) % N
            elif kind == "hex":
                value = int(text[start:start + length], 16) % N
            elif kind == "pack58":
                value = pack_mod(window, 58)
            else:
                value = pack_mod(window, 64)
            h.check_scalar(value, family)
            count += 1
        assert count == expected, "window family count"
        offers += count
    assert offers == 2324, "window offers total"
    print("family={} window_offers={}".format(family, offers))
    return offers


def rows_cols_pipeline(h, family, digit_rows):
    streams = list(digit_rows)
    streams += [[digit_rows[r][c] for r in range(21)]
                for c in range(25)]
    assert len(streams) == 46, "row/col stream count"
    offers = 0
    for stream in streams:
        for directed in (stream, list(reversed(stream))):
            for base in (10, 16, 58):
                h.check_scalar(pack_mod(directed, base), family)
                offers += 1
    assert offers == 276, "rows/cols offers"
    print("family={} rows_cols_offers={}".format(family, offers))
    return offers


def colour_pipeline(h, family, digits):
    assert len(digits) == 20, "colour stream length"
    offers = 0
    for directed in (digits, list(reversed(digits))):
        offers += whole_pipeline(h, family, directed,
                                 full_length=False)
        # Tiled-rotation windows at every rotation offset.
        for rotation in range(20):
            tiled = [directed[(rotation + i) % 20]
                     for i in range(78)]
            text = "".join(str(d) for d in tiled)
            h.check_scalar(int(text[:77]) % N, family)
            h.check_scalar(int(text[:64], 16) % N, family)
            h.check_scalar(pack_mod(tiled[:44], 58), family)
            offers += 3
    print("family={} colour_offers={}".format(family, offers))
    return offers


def main():
    self_test()
    pairs, digit_rows = load_grid()
    colours = {letter: colour_digits(pairs, letter)
               for letter in ("O", "M", "G", "N")}

    flat = [d for drow in digit_rows for d in drow]
    shuffled_flat = list(flat)
    random.Random(271271).shuffle(shuffled_flat)
    assert sorted(shuffled_flat) == sorted(flat), \
        "shuffled grid is a permutation"
    shuffled_rows = [shuffled_flat[r * 25:(r + 1) * 25]
                     for r in range(21)]

    shuffled_o = list(colours["O"])
    random.Random(20261211).shuffle(shuffled_o)
    assert sorted(shuffled_o) == sorted(colours["O"]), \
        "shuffled colour is a permutation"

    real_orders = orders_of(digit_rows)
    shuffled_orders = orders_of(shuffled_rows)

    families = OrderedDict()

    def add(name, fn):
        families[name] = (lambda fn, fam: lambda h: fn(h, fam))(
            fn, name)

    for order in ORDERS:
        stream = real_orders[order]
        add("real_whole_" + order,
            lambda h, fam, s=stream: whole_pipeline(
                h, fam, s, full_length=True))
    for order in ORDERS:
        stream = shuffled_orders[order]
        add("control_shuffled_whole_" + order,
            lambda h, fam, s=stream: whole_pipeline(
                h, fam, s, full_length=True))
    for order in WINDOW_ORDERS:
        stream = real_orders[order]
        add("real_windows_" + order,
            lambda h, fam, s=stream: windows_pipeline(h, fam, s))
    for order in WINDOW_ORDERS:
        stream = shuffled_orders[order]
        add("control_shuffled_windows_" + order,
            lambda h, fam, s=stream: windows_pipeline(h, fam, s))
    add("real_rows_cols",
        lambda h, fam: rows_cols_pipeline(h, fam, digit_rows))
    add("control_shuffled_rows_cols",
        lambda h, fam: rows_cols_pipeline(h, fam, shuffled_rows))
    add("colour_O",
        lambda h, fam: colour_pipeline(h, fam, colours["O"]))
    for letter in ("M", "G", "N"):
        digits = colours[letter]
        add("control_" + letter,
            lambda h, fam, s=digits: colour_pipeline(h, fam, s))
    add("control_shuffled_O",
        lambda h, fam: colour_pipeline(h, fam, shuffled_o))
    assert len(families) == 23, "family count"

    harness_obj = harness.Harness(cap=CAP)
    rc = harness_obj.run(families)
    if rc == 0:
        generated = sum(st["generated"]
                        for st in harness_obj.stats.values())
        truncated = sum(st["truncated"]
                        for st in harness_obj.stats.values())
        print("seat271 generated={} bound={} truncated={}".format(
            generated, BOUND, truncated))
        assert generated <= BOUND, "generated bound"
        assert truncated == 0, "no truncation under cap"
    return rc


if __name__ == "__main__":
    sys.exit(main())
