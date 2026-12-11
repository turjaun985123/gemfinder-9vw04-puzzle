"""Seat 124, batch 13, Round 2: skip-k-then-take continuous scan.

Roster: agents/ROSTER2.md batch 13, agent 124: "Scan where grey
digit = count to skip then take (skip-d, skip-d+1, skip-d-1)
across pools". Prior art audited before writing (see
experiments/batch-13/agent-124.md): agent-066 family B as run by
check_074_greymap.py was PER-ANCHOR only -- flat +(d+1) and
+(d-1) from each source letter's own pair, row-strict +(d+1),
and char-level skip-d after the anchor digit, taking
letter/digit/pair, base tiled/truncated to 20/36/40/51/52,
lanes literal-WIF-else-sha256 plus decimal for digit takes,
sources O/M/G/N, no shuffled control, no transforms/mirror/
mask/double-hash. None of those exact strings is regenerated
here: this seat is the CONTINUOUS-cursor form across pools,
which 074 never ran.

Semantics (fixed here, before any run):
  Cursor   pos = pool index 0, the next unread element. For each
           digit d of the source sequence, cycling: skip k
           elements starting at pos, take the next element,
           pos moves to just past the taken element (all modulo
           pool length). Keep scanning (digits cycle) until the
           extract reaches the target char length; pair elements
           may overshoot by one char and are truncated. Lengths
           are reached by continuation, never by tiling.
  Skip     four modes, because d-1 is ambiguous at d=0:
             skip_dminus1_clamp  k = max(d-1, 0)  (skip none)
             skip_dminus1_wrap   k = d-1, so d=0 takes the
                                 element just before pos
             skip_d              k = d
             skip_dplus1         k = d+1
           (Index arithmetic, unclamped: taken index i is
           sum(k_0..k_i)+i, so skip_dminus1/skip_d/skip_dplus1
           sit exactly one pool position before the batches
           11-12 cursor extracts at base 0/1/2 respectively --
           near neighbours of the cross-product, not duplicates
           of it; skip_dplus1's step size was never in 11-12.)
  Pools    the five batches 11-12 pools, same definitions:
             letters   grid pair letters, reading order (525)
             pairs     grid pairs as 2-char elements (525)
             post      post-text-alnum (267, as seat 109)
             alphabet  alphabet-cycle TUVWYZROBMJKHLXQNPACDEFGIS
                       (26, as seat 113; continuous form here is
                       also agent-066's cumulative cycle skip)
             digits    grid pair digits, reading order (525)
  Lengths  20 / 36 / 40 / 52 chars.
  Shaping  canonical ROSTER2 transforms T1 identity, T2
           lowercase, T3 lowercase + 0->o, T4 O->0 then
           swapcase; mirror M0 as-is, M1 reversed.
  Lanes    per shaped extract, in order: literal-WIF (only
           length 52 here; gate failures counted and printed,
           not oracle-checked), decimal scalar (only if the
           shaped extract is all digits), then encodings
           E1 sha256(extract), E2 sha256(mask-frame: first 6
           of extract tiled + '9vw04' + extract tiled/
           truncated to 20 + '9vw04'), E3 sha256(sha256(x)).

Controls, identical pipeline, counts reported separately:
  control_M / control_G / control_N: that letter's pair digits,
  reading order. control_shuffled: random.Random(20261211)
  shuffle of the grey digit list (074 had no shuffled control).

Counts: per source 5 pools x 4 skip modes x 4 lengths x 4
transforms x 2 mirrors = 640 shaped extracts, 1920 encoding
offers, 160 literal offers (length 52), 480 literal gate
failures, decimal offers only from all-digit extracts (digit
pool, at most 128). Total offers <= 11,040 across 5 sources,
under the hard cap of 20,000 oracle checks (real+controls),
harness-enforced; truncated must be 0. Duplicates are expected
(T1=T2=T4 on digit extracts; E2 of a longer M0 extract repeats
E2 of its 20-char prefix) and are deduped by the harness, not
a signal.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family pool letters/pairs/post/
alphabet/digits x skip mode as listed x length 20/36/40/52 x
transform T1-T4 x mirror M0/M1 x lane literal/decimal/E1/E2/E3).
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

SKIP_MODES = ("skip_dminus1_clamp", "skip_dminus1_wrap",
              "skip_d", "skip_dplus1")
LENGTHS = (20, 36, 40, 52)
TRANSFORMS = ("T1", "T2", "T3", "T4")
MIRRORS = ("M0", "M1")
ENCODINGS = ("E1", "E2", "E3")

# Post pool: alnum chars of the original post text, exactly as
# defined and asserted in check_109_cross.py (public post text).
POST_POOL = (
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
ALPHABET_POOL = "TUVWYZROBMJKHLXQNPACDEFGIS"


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
POOLS = OrderedDict([
    ("letters", [letter for letter, _digit in PAIRS]),
    ("pairs", [letter + str(digit) for letter, digit in PAIRS]),
    ("post", list(POST_POOL)),
    ("alphabet", list(ALPHABET_POOL)),
    ("digits", [str(digit) for _letter, digit in PAIRS]),
])
assert [len(p) for p in POOLS.values()] == [525, 525, 267, 26, 525], \
    "pool sizes"
assert sorted(ALPHABET_POOL) == \
    list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), "alphabet pool permutation"


def digits_for(letter):
    """Digit sequence of one letter's pairs, reading order."""
    digits = [digit for ltr, digit in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def skip_count(mode, d):
    if mode == "skip_dminus1_clamp":
        return max(d - 1, 0)
    if mode == "skip_dminus1_wrap":
        return d - 1
    if mode == "skip_d":
        return d
    if mode == "skip_dplus1":
        return d + 1
    raise ValueError("unknown skip mode")  # mode is ours, safe


def scan(pool, digits, mode, length):
    """Continuous skip-k-then-take; digits cycle, cursor wraps."""
    pos = 0
    out = []
    chars = 0
    pick = 0
    while chars < length:
        k = skip_count(mode, digits[pick % len(digits)])
        idx = (pos + k) % len(pool)
        out.append(pool[idx])
        chars += len(pool[idx])
        pos = (idx + 1) % len(pool)
        pick += 1
    return "".join(out)[:length]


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
    """Callable(harness, family) running the full scan pipeline."""
    assert len(digits) == 20, "digit count"

    def run(h, family):
        shaped = 0
        encoding_offers = 0
        literal_offers = 0
        literal_gate_failed = 0
        decimal_offers = 0
        for pool in POOLS.values():
            for mode in SKIP_MODES:
                for length in LENGTHS:
                    extracted = scan(pool, digits, mode, length)
                    assert len(extracted) == length, "extract length"
                    for tname in TRANSFORMS:
                        text = transform(extracted, tname)
                        for mirror in MIRRORS:
                            extract = text if mirror == "M0" \
                                else text[::-1]
                            shaped += 1
                            if len(extract) in (51, 52):
                                literal_offers += 1
                                h.check_string(extract, family,
                                               lanes=("wif",))
                            else:
                                literal_gate_failed += 1
                            if extract.isdigit():
                                decimal_offers += 1
                                h.check_string(extract, family,
                                               lanes=("decimal",))
                            for encoding in ENCODINGS:
                                encoding_offers += 1
                                check_encoding(h, family, extract,
                                               encoding)
        assert shaped == 640, "shaped count"
        assert encoding_offers == 1920, "encoding offer count"
        assert literal_offers == 160, "literal offer count"
        assert literal_gate_failed == 480, "literal gate count"
        print("family={} literal_gate_failed={} decimal_offers={}"
              .format(family, literal_gate_failed, decimal_offers))

    return run


def main():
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
    runners = {name: family_runner(digits)
               for name, digits in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=20000).run(families)


if __name__ == "__main__":
    sys.exit(main())
