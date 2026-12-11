"""Seat 127, batch 13, Round 2: per-O local-window selection.

Roster line (agents/ROSTER2.md, batch 13): "Per-O local window
selection: digit indexes within row / within 26-cycle block / within
colour class". Agent 066 framing: a find/count/take rule a human does
with a finger; here each grey O pair's digit d is an ABSOLUTE index
inside a local window (not an offset from the O, not a cumulative
cursor walk -- those are agents 052 and batches 11-12 respectively).

Windows (per anchor pair, in anchor reading order; 20 anchors):
  row_pair          the 25 pairs of the anchor's grid row
  row_char          the 50 characters of the anchor's grid row
  block_cycle       the cycle-aligned 26-pair block containing the
                    anchor: pairs [26*t, 26*t+25], one full letter
                    cycle TUVWYZROBMJKHLXQNPACDEFGIS
  block_anchor_fwd  26 pairs starting at the anchor, wrapping mod 525
                    (index d here equals the +d offset pair, agent
                    052's family; included so the block alignment
                    axis is closed, overlap labelled, not hidden)
  block_anchor_back 26 pairs ending at the anchor, wrapping mod 525
  colour_white      all 445 white/pink pairs, reading order
  colour_blue       all 40 blue pairs (M, G)
  colour_lavender   all 20 lavender pairs (N)
  colour_grey       all 20 grey pairs (O) -- the anchor's own class
                    for the real family; own-class lanes for the
                    M/G/N controls are colour_blue/colour_lavender
  colour_special    all 80 non-white pairs (M, G, N, O)
Colour windows are global lists: the anchor supplies only its digit.
Row/block windows are anchor-local. Colour is a pure function of
letter (agent 008), so class membership needs no image data.

Index rules (window length L, anchor digit d, position taken):
  idx0  d                  0-based from window start
  idx1  d-1, with 0 -> 9   1-based, 0=10 rescue (flagged: agent 066
                           demotes rules needing a zero rescue)
  end0  L-1-d              0-based from window end (mirror reading)
  end1  L-d, with 0 -> L-10  1-based from end, 0=10 rescue
Take rules: letter / digit / pair from the selected pair (extract
20 or 40 chars); char only for row_char (20 chars).

Shaping/encoding, canonical ROSTER2 batches 11-12 semantics:
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(extract); E2 sha256(mask-frame: extract tiled/
            truncated to 6 + '9vw04' + extract tiled/truncated to
            20 + '9vw04' = 36 chars); E3 sha256(sha256(extract)).
  Literal-WIF lane whenever a shaped string is 51/52 chars; here
  extracts are 20/40 chars, so the lane gate-fails on every shaped
  string and that count is printed per family.

Accounting per family (asserted in-script): window/take specs 28
(row_pair 3 + row_char 1 + 3 block windows x 3 + 5 colour windows
x 3) x 4 index rules = 112 extracts; x T1-T4 x M0/M1 = 896 shaped
strings; x E1-E3 = 2,688 encoding offers; 896 literal-WIF gate
failures, 0 literal offers. Five families = 13,440 offers, under
the hard cap of 20,000 oracle checks (real+controls), so truncated
must be 0. Duplicates are expected (degenerate lanes: colour_grey
and colour_lavender letter extracts are constant, colour_blue
letters are M/G only, block_cycle letter is cycle[d]-family) and
are deduped by the harness; they are not a signal.

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N
      anchors = that letter's 20 pairs, digits as in the grid;
      row/block windows follow those anchors
  control_shuffled
      anchors = the 20 O pairs, digits = grey digit list shuffled
      with random.Random(20261211) (asserted a permutation);
      separates digit order from O window geometry

CI-only (workspace law: no local runs). Output is counts/hits only;
candidate strings, scalars and keys are never printed. Exit code is
harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare "HIT",
reproduced privately from the deterministic generation order:
family real, control_M, control_G, control_N, control_shuffled;
within a family window spec in the order listed above, then index
rule idx0/idx1/end0/end1, take letter/digit/pair (char for
row_char), transform T1-T4, mirror M0/M1, encoding E1-E3, with the
literal-WIF gate evaluated per shaped string before its encodings).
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
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"

INDEX_RULES = ("idx0", "idx1", "end0", "end1")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")
PAIR_TAKES = ("letter", "digit", "pair")
WINDOW_SPECS = (
    ("row_pair", PAIR_TAKES),
    ("row_char", ("char",)),
    ("block_cycle", PAIR_TAKES),
    ("block_anchor_fwd", PAIR_TAKES),
    ("block_anchor_back", PAIR_TAKES),
    ("colour_white", PAIR_TAKES),
    ("colour_blue", PAIR_TAKES),
    ("colour_lavender", PAIR_TAKES),
    ("colour_grey", PAIR_TAKES),
    ("colour_special", PAIR_TAKES),
)
EXPECTED_EXTRACTS = 112        # 28 window/take specs x 4 index rules
EXPECTED_SHAPED = 896          # x 4 transforms x 2 mirrors
EXPECTED_OFFERS = 2688         # x 3 encodings


def load_grid():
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
    assert len(CYCLE) == 26 and len(set(CYCLE)) == 26, "cycle shape"
    for flat, (letter, _digit) in enumerate(pairs):
        assert letter == CYCLE[flat % 26], "letter cycle"
    return rows, pairs


ROWS, PAIRS = load_grid()
PAIR_STRINGS = [letter + str(digit) for letter, digit in PAIRS]


def colour_of(letter):
    if letter in "MG":
        return "blue"
    if letter == "N":
        return "lavender"
    if letter == "O":
        return "grey"
    return "white"


COLOUR_WINDOWS = {}
for _name in ("white", "blue", "lavender", "grey"):
    COLOUR_WINDOWS["colour_" + _name] = [
        PAIR_STRINGS[flat] for flat, (letter, _digit)
        in enumerate(PAIRS) if colour_of(letter) == _name]
COLOUR_WINDOWS["colour_special"] = [
    PAIR_STRINGS[flat] for flat, (letter, _digit)
    in enumerate(PAIRS) if colour_of(letter) != "white"]
assert len(COLOUR_WINDOWS["colour_white"]) == 445, "white count"
assert len(COLOUR_WINDOWS["colour_blue"]) == 40, "blue count"
assert len(COLOUR_WINDOWS["colour_lavender"]) == 20, "lavender count"
assert len(COLOUR_WINDOWS["colour_grey"]) == 20, "grey count"
assert len(COLOUR_WINDOWS["colour_special"]) == 80, "special count"


def anchors_for(letter):
    """(flat index, digit) for one letter's pairs, reading order."""
    anchors = [(flat, digit) for flat, (ltr, digit)
               in enumerate(PAIRS) if ltr == letter]
    assert len(anchors) == 20, "anchor count"
    return anchors


def window_for(name, flat):
    """Window element list for one anchor: 2-char pair strings, or
    1-char strings for row_char."""
    if name in COLOUR_WINDOWS:
        return COLOUR_WINDOWS[name]
    if name == "row_pair":
        start = (flat // 25) * 25
        return PAIR_STRINGS[start:start + 25]
    if name == "row_char":
        return list(ROWS[flat // 25])
    if name == "block_cycle":
        start = (flat // 26) * 26
        assert start + 26 <= len(PAIRS), "cycle block in grid"
        return PAIR_STRINGS[start:start + 26]
    if name == "block_anchor_fwd":
        return [PAIR_STRINGS[(flat + i) % len(PAIRS)]
                for i in range(26)]
    if name == "block_anchor_back":
        return [PAIR_STRINGS[(flat - 25 + i) % len(PAIRS)]
                for i in range(26)]
    raise ValueError("unknown window")  # name is ours, safe


def position(rule, digit, length):
    if rule == "idx0":
        pos = digit
    elif rule == "idx1":
        pos = digit - 1 if digit > 0 else 9
    elif rule == "end0":
        pos = length - 1 - digit
    elif rule == "end1":
        pos = length - digit if digit > 0 else length - 10
    else:
        raise ValueError("unknown index rule")  # name is ours, safe
    assert 0 <= pos < length, "position in window"
    return pos


def extract(anchors, window_name, rule, take):
    pieces = []
    for flat, digit in anchors:
        window = window_for(window_name, flat)
        element = window[position(rule, digit, len(window))]
        if take == "letter":
            pieces.append(element[0])
        elif take == "digit":
            pieces.append(element[1])
        elif take in ("pair", "char"):
            pieces.append(element)
        else:
            raise ValueError("unknown take")  # name is ours, safe
    out = "".join(pieces)
    assert len(out) in (20, 40), "extract length"
    return out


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


def mask_frame(extracted):
    """36 chars: head6 + '9vw04' + middle20 + '9vw04'."""
    frame = tile_to(extracted, 6) + "9vw04" \
        + tile_to(extracted, 20) + "9vw04"
    assert len(frame) == 36, "mask frame length"
    return frame


def check_encoding(h, family, shaped, encoding):
    if encoding == "E1":
        h.check_string(shaped, family, lanes=("sha256",))
    elif encoding == "E2":
        h.check_string(mask_frame(shaped), family,
                       lanes=("sha256",))
    elif encoding == "E3":
        h.check_string(shaped, family, lanes=("sha256d",))
    else:
        raise ValueError("unknown encoding")  # name is ours, safe


def family_runner(anchors):
    """Callable(harness) running every variant for one anchor source."""
    assert len(anchors) == 20, "anchor count"

    def run(h, family):
        extracts = 0
        shaped_count = 0
        offers = 0
        literal_gate_failed = 0
        for window_name, takes in WINDOW_SPECS:
            for rule in INDEX_RULES:
                for take in takes:
                    raw = extract(anchors, window_name, rule, take)
                    extracts += 1
                    for tname in TRANSFORMS:
                        shaped = transform(raw, tname)
                        for mirror in MIRRORS:
                            final = shaped if mirror == "M0" \
                                else shaped[::-1]
                            shaped_count += 1
                            # Literal-WIF lane, gated on 51/52.
                            if len(final) in (51, 52):
                                h.check_string(final, family,
                                               lanes=("wif",))
                            else:
                                literal_gate_failed += 1
                            for encoding in ENCODINGS:
                                offers += 1
                                check_encoding(h, family, final,
                                               encoding)
        assert extracts == EXPECTED_EXTRACTS, "extract count"
        assert shaped_count == EXPECTED_SHAPED, "shaped count"
        assert offers == EXPECTED_OFFERS, "offer count"
        print("family={} extracts={} shaped={} offers={} "
              "literal_gate_failed={}".format(
                  family, extracts, shaped_count, offers,
                  literal_gate_failed))

    return run


def main():
    grey_anchors = anchors_for("O")
    grey = [digit for _flat, digit in grey_anchors]
    assert "".join(str(d) for d in grey) == GREY_DIGITS, \
        "grey digits"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), \
        "shuffled is a permutation"
    shuffled_anchors = [(flat, shuffled[i])
                        for i, (flat, _digit)
                        in enumerate(grey_anchors)]

    sources = OrderedDict([
        ("real", grey_anchors),
        ("control_M", anchors_for("M")),
        ("control_G", anchors_for("G")),
        ("control_N", anchors_for("N")),
        ("control_shuffled", shuffled_anchors),
    ])
    runners = {name: family_runner(anchors)
               for name, anchors in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
