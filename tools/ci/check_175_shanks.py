"""Seat 175, batch 18, Round 2: two-level (baby/giant) grey map.

Roster line (agents/ROSTER2.md, batch 18): "Baby-step = small grey
steps, giant-step = chunk steps: two-level map semantics".
Author hooks, stated without inflation: Daniel Shanks /
baby-step giant-step is "very important here" (2025-01-13), and the
2026-12-11 grey sentence says the grey numbers are a map telling
"which characters to take, and in what order" (not shift
instructions). This seat formalises the map as a two-level address
only. It is not BSGS: there is no group equation, no collision
condition, and no interval; idx = block*size + within is a
mixed-radix addressing convention, and the chunk v = 10a+b reuses
the same two digits that supply the baby level, so the second
level adds no information, only a different addressing rule.

Inputs, fixed before any run:
  Digits   20 digits of the source letter's grid pairs, reading
           order. Real source is grey O: 10219675314392290314.
  Chunks   10 chunks (a, b, v=10a+b) from consecutive digit pairs
           (real v: 10,21,96,75,31,43,92,29,03,14). Every variant
           makes exactly 2 picks per chunk = 20 picks, so letter /
           digit extracts are 20 chars and pair extracts 40 chars;
           length closes with no tiling or truncation of picks.
  Grid     525 letter+digit pairs, flat index 0..524 reading order.

Block geometries (partition of the flat pair pool; last 5 pairs
unreachable under cycle/tens, declared, not repaired):
  row    size 25, 21 blocks, covers 525 (the grid rows)
  cycle  size 26, 20 blocks, covers 520 (26-letter cycle blocks)
  tens   size 10, 52 blocks, covers 520 (decimal place value;
         a baby digit 0..9 exactly fills one block)

Directions:
  GF  giant-first: the chunk selects the block, each digit then
      selects within that block (2 baby picks per giant step).
  SW  swapped: each digit selects a block, the chunk then selects
      within each of those blocks (2 giant picks, one per digit).

Families (variant = 0/1, defined per family; no other variants):
  HA  hierarchical absolute, stateless, reset every chunk.
      GF: block = v mod nblocks; offsets (a+variant) mod size,
          (b+variant) mod size.
      SW: blocks a mod nblocks, b mod nblocks;
          offset (v+variant) mod size in both.
  HC  hierarchical cursor, stateful (block_cursor, within_cursor)
      starting at (0, 0); carries between levels are DISCARDED
      (each coordinate wraps in its own modulus), which is the
      defining difference from the spent flat cursor walk.
      GF: per chunk block_cursor += v+variant (mod nblocks),
          then per digit within_cursor += digit+variant
          (mod size); pick after each baby step.
      SW: per chunk within_cursor += v+variant (mod size),
          then per digit block_cursor += digit+variant
          (mod nblocks); pick after each digit step.
  HS  hierarchical scan.
      GF: block = v mod nblocks; per digit d, scan forward inside
          that block only, wrapping within the block, from offset
          0 (variant 0) or offset d mod size (variant 1), for the
          first pair whose digit equals d. Strict-all gate: if
          any of the 20 picks has no match inside its block, the
          whole extract is gate-failed, counted, never repaired
          by scanning into the next block (that would be the
          spent next-matching scan of seat 074 / batch 13).
      SW: blocks a mod nblocks, b mod nblocks; chunk as skip
          count within block, offset (v+variant) mod size.

Declared overlap / spent cells, EXCLUDED from offers (counted as
excluded_spent, 3 take cells per source):
  HA-SW-tens-variant0 and HS-SW-tens-variant0 are exactly chunk-
  absolute: block a, offset v mod 10 = b, flat index 10a+b = v,
  which seat 128 already oracle-checked (abs_v, all takes).
  Everything else is distinct as a construction from spent work:
  chunk-absolute / coordinate / anchor-offset (seat 128: single
  level, idx from v or anchor+v, never block-then-within); flat
  cursor-advance over five pools (seats 101-120: one cumulative
  cursor, carry propagates; HA resets per chunk and HC discards
  inter-level carry); per-anchor local window (seat 127: block is
  the anchor's row/block/colour class, here the block is chosen
  by the chunk/digit value, anchors play no role); next-matching
  scan (seat 074 / batch 13: HS-GF never leaves the chosen block
  and gate-fails instead of continuing). Individual picks may
  still coincide with spent picks by chance; novelty is claimed
  per construction, and the harness dedupes identical scalars.

Shaping/encoding, canonical ROSTER2 batches 11-12 semantics:
  Take      letter / digit / pair from each picked pair.
  Transform T1 identity; T2 lowercase; T3 lowercase + 0->o;
            T4 O->0 first, then swapcase.
  Mirror    M0 as-is; M1 reversed.
  Encoding  E1 sha256(extract); E2 sha256(mask-frame: extract
            tiled/truncated to 6 + '9vw04' + extract tiled/
            truncated to 20 + '9vw04' = 36 chars);
            E3 sha256(sha256(extract)).
  Literal-WIF lane gated on 51/52 chars: extracts are 20/40 chars,
  so it gate-fails on every shaped string; counts printed.

Accounting, asserted before any check: gross cells per source =
3 families x 3 geometries x 2 directions x 2 variants x 3 takes
= 108 extracts; minus 6 excluded spent = at most 102 valid
extracts (HS-GF gate failures only reduce this); x 4 transforms
x 2 mirrors x 3 encodings = at most 2,448 offers per source;
5 sources = at most 12,240 offers, under the hard cap of 20,000
oracle checks (real+controls), harness-enforced. Truncated must
therefore be 0; any truncated counter is a bug, stop and report,
never raise the cap.

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N
      that letter's 20 digits, chunked the same way
  control_shuffled
      random.Random(20261211).shuffle of the grey digit list,
      then chunked (breaks the original chunk pairing on purpose)

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family HA/HC/HS, then row/cycle/tens,
then GF/SW, then variant 0/1, then take letter/digit/pair, then
transform T1-T4, mirror M0/M1, literal-WIF gate, encoding E1-E3).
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
CAP = 20000

FAMILIES = ("HA", "HC", "HS")
GEOMETRIES = (("row", 25, 21), ("cycle", 26, 20), ("tens", 10, 52))
DIRECTIONS = ("GF", "SW")
VARIANTS = (0, 1)
TAKES = ("letter", "digit", "pair")
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")

GROSS_EXTRACTS = 108          # 3 x 3 x 2 x 2 x 3, per source
EXCLUDED_SPENT = 6            # HA/HS x SW x tens x variant0 x 3 takes
MAX_VALID_EXTRACTS = 102
MAX_OFFERS_PER_SOURCE = 2448  # 102 x 4 x 2 x 3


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
for _name, _size, _nblocks in GEOMETRIES:
    assert _size * _nblocks <= len(PAIRS), "geometry coverage"
assert GEOMETRIES[0][1] * GEOMETRIES[0][2] == 525, "row coverage"


def digits_for(letter):
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def chunk_list(digits):
    assert len(digits) == 20, "digit count"
    return [(digits[i], digits[i + 1],
             10 * digits[i] + digits[i + 1])
            for i in range(0, 20, 2)]


def is_spent(family, geometry, direction, variant):
    """The two chunk-absolute identities declared in the docstring."""
    return (family in ("HA", "HS") and direction == "SW"
            and geometry == "tens" and variant == 0)


def pick_indices(digits, family, size, nblocks, direction, variant):
    """20 flat pair indices, or None on an HS-GF strict gate fail."""
    chunks = chunk_list(digits)
    picks = []
    if family == "HA":
        for a, b, v in chunks:
            if direction == "GF":
                block = v % nblocks
                picks.append(block * size + (a + variant) % size)
                picks.append(block * size + (b + variant) % size)
            else:
                offset = (v + variant) % size
                picks.append((a % nblocks) * size + offset)
                picks.append((b % nblocks) * size + offset)
    elif family == "HC":
        block_cursor = 0
        within_cursor = 0
        for a, b, v in chunks:
            if direction == "GF":
                block_cursor = (block_cursor + v + variant) % nblocks
                for d in (a, b):
                    within_cursor = (within_cursor + d
                                     + variant) % size
                    picks.append(block_cursor * size + within_cursor)
            else:
                within_cursor = (within_cursor + v + variant) % size
                for d in (a, b):
                    block_cursor = (block_cursor + d
                                    + variant) % nblocks
                    picks.append(block_cursor * size + within_cursor)
    elif family == "HS":
        for a, b, v in chunks:
            if direction == "GF":
                block = v % nblocks
                for d in (a, b):
                    start = 0 if variant == 0 else d % size
                    found = None
                    for step in range(size):
                        offset = (start + step) % size
                        idx = block * size + offset
                        if PAIRS[idx][1] == d:
                            found = idx
                            break
                    if found is None:
                        return None
                    picks.append(found)
            else:
                offset = (v + variant) % size
                picks.append((a % nblocks) * size + offset)
                picks.append((b % nblocks) * size + offset)
    else:
        raise ValueError("unknown family")  # name is ours, safe
    assert len(picks) == 20, "pick count"
    assert all(0 <= idx < len(PAIRS) for idx in picks), "pick range"
    return picks


def extract_for(picks, take):
    if take == "letter":
        out = "".join(PAIRS[idx][0] for idx in picks)
    elif take == "digit":
        out = "".join(str(PAIRS[idx][1]) for idx in picks)
    elif take == "pair":
        out = "".join(PAIRS[idx][0] + str(PAIRS[idx][1])
                      for idx in picks)
    else:
        raise ValueError("unknown take")  # name is ours, safe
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


def family_runner(digits):
    """Callable(harness, family) running every pre-registered cell."""
    assert len(digits) == 20, "digit count"

    def run(h, family):
        gross = 0
        excluded_spent = 0
        gate_failed = 0
        valid_extracts = 0
        literal_gate_failed = 0
        offered = 0
        for fam in FAMILIES:
            for geometry, size, nblocks in GEOMETRIES:
                for direction in DIRECTIONS:
                    for variant in VARIANTS:
                        spent = is_spent(fam, geometry, direction,
                                         variant)
                        picks = None
                        if not spent:
                            picks = pick_indices(
                                digits, fam, size, nblocks,
                                direction, variant)
                        for take in TAKES:
                            gross += 1
                            if spent:
                                excluded_spent += 1
                                continue
                            if picks is None:
                                gate_failed += 1
                                continue
                            extracted = extract_for(picks, take)
                            valid_extracts += 1
                            for tname in TRANSFORMS:
                                shaped = transform(extracted, tname)
                                for mirror in MIRRORS:
                                    extract = shaped \
                                        if mirror == "M0" \
                                        else shaped[::-1]
                                    if len(extract) in (51, 52):
                                        h.check_string(
                                            extract, family,
                                            lanes=("wif",))
                                    else:
                                        literal_gate_failed += 1
                                    for encoding in ENCODINGS:
                                        offered += 1
                                        check_encoding(
                                            h, family, extract,
                                            encoding)
        assert gross == GROSS_EXTRACTS, "gross accounting"
        assert excluded_spent == EXCLUDED_SPENT, "spent accounting"
        assert valid_extracts + gate_failed + excluded_spent \
            == gross, "extract accounting"
        assert valid_extracts <= MAX_VALID_EXTRACTS, "valid bound"
        assert offered == valid_extracts * 4 * 2 * 3, \
            "offered accounting"
        assert offered <= MAX_OFFERS_PER_SOURCE, "offer bound"
        assert literal_gate_failed == valid_extracts * 4 * 2, \
            "literal gate accounting"
        print("family={} gross_extracts={} excluded_spent={} "
              "gate_failed={} valid_extracts={} "
              "literal_gate_failed={} offered={}".format(
                  family, gross, excluded_spent, gate_failed,
                  valid_extracts, literal_gate_failed, offered))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert [v for _a, _b, v in chunk_list(grey)] == GREY_CHUNKS, \
        "grey chunks"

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
    # Pre-registered accounting bound, before any oracle check:
    # 5 sources x 2,448 offers = 12,240 < cap 20,000, so the
    # harness truncated counter must stay 0.
    assert len(sources) * MAX_OFFERS_PER_SOURCE == 12240 < CAP, \
        "cap bound"

    runners = {name: family_runner(digits)
               for name, digits in sources.items()}
    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
