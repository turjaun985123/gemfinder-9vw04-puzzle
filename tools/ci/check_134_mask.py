"""Seat 134, batch 14, Round 2: mask-frame lengths and placements.

Question: the author mask is 6 + token(5) + middle(20) + token(5)
= 36 chars, but a WIF is 51/52 chars and 40 is the pair-take
length. Holding a 20-char middle fixed, does WHERE the
token/middle/token block sits inside a frame of length
36/40/51/52 matter? Frame anatomy, for every length L:

    [filler A][token 5][middle 20][token 5][filler B]
    A + B = L - 30,  A = 0..L-30   (every placement, no sampling)

Placements: L=36 -> A=0..6 (7, canonical mask is A=6, B=0);
L=40 -> A=0..10 (11); L=51 -> A=0..21 (22); L=52 -> A=0..22 (23).
Total 63 placements per middle/filler/token combination. The
middle's offset in the frame is A+5.

Middles: seven exact-20, identity (untransformed) mechanisms from
agent 130's Tier 1 (items 1-7), each run for the real grey source
and, identically, for M/G/N and fixed-seed shuffled-grey controls:
  M1 next-matching continuous forward, take letter
  M2 next-matching restart-per-anchor (exclusive), take letter
  M3 next-matching continuous backward, take letter
  M4 next-matching continuous forward, take next pair's letter
  M5 per-anchor offset +(d+1), take letter
  M6 per-anchor offset +(d-1), take letter
  M7 char-level skip-d after the anchor digit, take next char
No tiled/truncated middle, no transform: agent 130's exact-20 and
identity-middle admission rules. Wider middle sources belong to
seats 131-133; passphrase spellings to seat 135.

Filler: the A+B filler chars are one tiled stream split around
the block (head = stream[:A], tail = stream[A:A+B]), under two
rules: middle-tile (stream = the middle itself; at L=36, A=6 this
is exactly the batches 11-12 E2 frame) and digit-tile (stream =
the source digit sequence). Head-slot rules beyond these two are
seat 132's axis, not multiplied here.

Token: literal 9vw04 and Base58-repaired 9vwo4, both slots alike.

Hash lanes: sha256 and sha256d (harness lanes) on every frame.
Literal-WIF gate census on every 51/52 frame: sequential gates
prefix (51 -> '5', 52 -> 'K'/'L'), Base58 alphabet, then
frame+checksum via the oracle; prefix/alphabet failures also
counted independently so a prefix failure cannot mask the
structural alphabet failure of the literal token (it contains
'0', which Base58 excludes). Gate failures are counted, never
oracle-checked; a gate pass is oracle-checked immediately.

Accounting per source family: 7 middles x 63 placements x 2
fillers x 2 tokens = 1,764 frames; x 2 hash lanes = 3,528 hash
offers; literal-gate attempts 7 x 45 placements (51/52) x 2 x 2
= 1,260. Five families (real + 4 controls): 17,640 hash offers
plus 6,300 gate attempts under the 20,000 hard cap (gate passes,
expected ~0, are the only offers beyond the 17,640; headroom
2,360). Truncated must be 0. The canonical L=36/A=6/middle-tile
frames deliberately overlap seat 092 / E2 as reference anchors;
harness duplicates measure within-seat collapse, and that subset
is not claimed as new coverage.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, scalars and keys are never printed.
Exit code is harness.run(...): 0 = exhausted, hits 0; 2 = hit
(bare "HIT", reproduced privately from the deterministic
generation order: family real, control_M, control_G, control_N,
control_shuffled; within a family middle M1-M7, length
36/40/51/52, placement A ascending, filler middle-tile then
digit-tile, token literal then repaired, hash lane sha256 then
sha256d, then the literal-WIF gate for lengths 51/52).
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
NPAIRS = 525
LENGTHS = (36, 40, 51, 52)
TOKENS = (("literal", "9vw04"), ("repaired", "9vwo4"))
FILLERS = ("middle_tile", "digit_tile")
MIDDLE_NAMES = ("M1_cont_fwd", "M2_restart", "M3_cont_back",
                "M4_next_letter", "M5_offset_plus", "M6_offset_minus",
                "M7_char_skip")
HASH_LANES = ("sha256", "sha256d")
CAP = 20000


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
    assert len(pairs) == NPAIRS, "pair count"
    return pairs


PAIRS = load_pairs()
LETTERS = [letter for letter, _digit in PAIRS]
DIGITS = [digit for _letter, digit in PAIRS]
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == 1050, "flat length"
assert set(DIGITS) == set(range(10)), "every digit occurs in grid"


def anchors_for(letter):
    return [i for i, ltr in enumerate(LETTERS) if ltr == letter]


def digits_for(letter):
    digits = [DIGITS[i] for i in anchors_for(letter)]
    assert len(digits) == 20, "digit count"
    return digits


def next_matching(digits, direction, take_offset):
    """20 picks: seek each digit in turn, pointer past the match.

    take_offset 0 takes the match's letter, +1 the next pair's
    letter (pointer still moves past the match, not the taken
    pair). Direction +1 starts at pair 0, -1 at pair 524; all
    movement wraps mod 525 and the digit sequence is used once,
    in order (20 digits, 20 picks).
    """
    pointer = 0 if direction > 0 else NPAIRS - 1
    out = []
    for digit in digits:
        while DIGITS[pointer] != digit:
            pointer = (pointer + direction) % NPAIRS
        out.append(LETTERS[(pointer + take_offset) % NPAIRS])
        pointer = (pointer + direction) % NPAIRS
    return "".join(out)


def middles_for(letter, digits):
    """The seven exact-20 middles, in M1-M7 order."""
    anchors = anchors_for(letter)
    assert len(anchors) == 20, "anchor count"
    assert len(digits) == 20, "digit count"

    restart = []
    for anchor, digit in zip(anchors, digits):
        pointer = (anchor + 1) % NPAIRS
        while DIGITS[pointer] != digit:
            pointer = (pointer + 1) % NPAIRS
        restart.append(LETTERS[pointer])

    middles = [
        next_matching(digits, 1, 0),                    # M1
        "".join(restart),                               # M2
        next_matching(digits, -1, 0),                   # M3
        next_matching(digits, 1, 1),                    # M4
        "".join(LETTERS[(a + d + 1) % NPAIRS]           # M5
                for a, d in zip(anchors, digits)),
        "".join(LETTERS[(a + d - 1) % NPAIRS]           # M6
                for a, d in zip(anchors, digits)),
        "".join(FLAT[(2 * a + 2 + d) % 1050]            # M7
                for a, d in zip(anchors, digits)),
    ]
    assert len(middles) == len(MIDDLE_NAMES), "middle count"
    assert all(len(m) == 20 for m in middles), "middle length"
    return middles


def tile_to(stream, length):
    if length == 0:
        return ""
    reps = (length + len(stream) - 1) // len(stream)
    return (stream * reps)[:length]


def build_frame(middle, digit_text, length, head_len, filler, token):
    """[filler A][token][middle 20][token][filler B], A+B=L-30."""
    tail_len = length - 30 - head_len
    assert head_len >= 0 and tail_len >= 0, "placement range"
    stream = middle if filler == "middle_tile" else digit_text
    filler_text = tile_to(stream, head_len + tail_len)
    frame = (filler_text[:head_len] + token + middle + token
             + filler_text[head_len:])
    assert len(frame) == length, "frame length"
    return frame


def gate_census(frame, census):
    """Stage-count one 51/52 frame; return its scalar iff it
    passes prefix, alphabet and frame+checksum gates, else None.
    Oracle errors are swallowed whole: their messages can name a
    candidate character, and no fragment may print."""
    census["attempts"] += 1
    if len(frame) == 51:
        prefix_ok = frame[0] == "5"
    else:
        prefix_ok = frame[0] in "KL"
    alphabet_ok = all(c in harness.verify.B58 for c in frame)
    if not prefix_ok:
        census["prefix_fail_total"] += 1
    if not alphabet_ok:
        census["alphabet_fail_total"] += 1
    if not prefix_ok:
        census["seq_prefix_fail"] += 1
        return None
    if not alphabet_ok:
        census["seq_alphabet_fail"] += 1
        return None
    try:
        scalar = harness.verify.wif_to_priv(frame)
    except Exception:
        census["checksum_or_frame_fail"] += 1
        return None
    census["gate_pass"] += 1
    return scalar


def new_census():
    return dict(attempts=0, prefix_fail_total=0, alphabet_fail_total=0,
                seq_prefix_fail=0, seq_alphabet_fail=0,
                checksum_or_frame_fail=0, gate_pass=0)


def family_runner(letter, digits):
    """Callable(harness) running every placement for one source."""
    middles = middles_for(letter, digits)
    digit_text = "".join(str(d) for d in digits)
    assert len(digit_text) == 20, "digit text length"

    def run(h, family):
        census = {}
        for length in LENGTHS:
            if length in (51, 52):
                for token_name, _token in TOKENS:
                    census[(length, token_name)] = new_census()
        frames = 0
        hash_offers = 0
        gate_attempts = 0
        for middle in middles:
            for length in LENGTHS:
                for head_len in range(length - 30 + 1):
                    for filler in FILLERS:
                        for token_name, token in TOKENS:
                            frame = build_frame(
                                middle, digit_text, length, head_len,
                                filler, token)
                            frames += 1
                            h.check_string(frame, family,
                                           lanes=HASH_LANES)
                            hash_offers += len(HASH_LANES)
                            if length in (51, 52):
                                gate_attempts += 1
                                scalar = gate_census(
                                    frame, census[(length, token_name)])
                                if scalar is not None:
                                    h.check_scalar(scalar, family)
        assert frames == 1764, "frame count"
        assert hash_offers == 3528, "hash offer count"
        assert gate_attempts == 1260, "gate attempt count"
        for length in (51, 52):
            for token_name, _token in TOKENS:
                c = census[(length, token_name)]
                assert c["attempts"] == 7 * (length - 29) * 2, \
                    "census attempts"
                assert (c["seq_prefix_fail"] + c["seq_alphabet_fail"]
                        + c["checksum_or_frame_fail"]
                        + c["gate_pass"]) == c["attempts"], \
                    "census partition"
                print("family={} gate_length={} token={} attempts={} "
                      "prefix_fail_total={} alphabet_fail_total={} "
                      "seq_prefix_fail={} seq_alphabet_fail={} "
                      "checksum_or_frame_fail={} gate_pass={}".format(
                          family, length, token_name, c["attempts"],
                          c["prefix_fail_total"],
                          c["alphabet_fail_total"],
                          c["seq_prefix_fail"], c["seq_alphabet_fail"],
                          c["checksum_or_frame_fail"], c["gate_pass"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    assert anchors_for("O") == [7 + 26 * k for k in range(20)], \
        "O anchor positions"
    placements = sum(length - 29 for length in LENGTHS)
    assert placements == 63, "placement count"

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is a permutation"

    sources = OrderedDict([
        ("real", ("O", grey)),
        ("control_M", ("M", digits_for("M"))),
        ("control_G", ("G", digits_for("G"))),
        ("control_N", ("N", digits_for("N"))),
        ("control_shuffled", ("O", shuffled)),
    ])
    runners = {name: family_runner(letter, digits)
               for name, (letter, digits) in sources.items()}

    # harness.run passes only the harness to each callable; bind the
    # family name per source, preserving insertion (generation) order.
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
