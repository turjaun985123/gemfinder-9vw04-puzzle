"""Seat 155, batch 16, Round 2: palindromic structures + mirror frame.

Two parts, both counts/hits only in output:

1. Census (no oracle offers). Palindromic and reverse-complement
   substrings of length >= 3 in grid rows, columns and both diagonal
   directions, plus whole-line mirror/complement pair matches.
   Complement is Atbash for letters (A<->Z, a<->z) and 9-d for
   digits; it preserves letter/digit type. The same census runs on
   two fixed-seed (20261211) null grids: a global character shuffle
   and a type-preserving shuffle (letters shuffled among letter
   cells, digits among digit cells), so the real grid is compared
   against a null that keeps its letter/digit alternation. Token,
   mask and grey-digit mirror-pair counts are printed as counts.

2. Mirror-frame grind. The 52-char layout 11+5+20+5+11:
       [head 11][token 5][middle 20][token 5][tail 11]
   Middle: the seven exact-20 identity mechanisms M1-M7 of agent
   130 Tier 1 items 1-7, exactly as seat 134 built them. Head 11
   is source-derived (middle first/last 11, digit-sequence
   first/last 11) so M/G/N/shuffled controls run the identical
   pipeline. Tail is the head under one of four mirror relations:
   identical, reverse, complement, reverse-complement. Token is
   literal or Base58-repaired, in forward/forward mode (the mask
   as written) or forward/reverse mode (the true mirror layout,
   where the second token slot is the reverse of the first).
   Lanes: sha256 and sha256d on every frame, plus a literal-WIF
   gate census on every frame (all frames are 52 chars): prefix,
   Base58 alphabet, then frame+checksum via the oracle. Gate
   failures are counted, never oracle-checked; a gate survivor is
   oracle-checked immediately.

Overlap with seat 134 is measured, not asserted: per family, the
distinct frames built here are intersected (by digest, in memory
only) with seat 134's distinct L=52 frames at all placements and
at placement A=11 specifically (A=11 is this layout's geometry;
seat 134's tail there is a tiled-stream continuation, here it is
a mirror transform of the head). Intersection sizes print as
counts.

Accounting per family: 7 middles x 4 head bases x 4 relations
x 2 token forms x 2 token modes = 448 frames; x 2 hash lanes
= 896 hash offers; 448 gate attempts. Five families (real plus
M/G/N/shuffled controls): 2,240 frames, 4,480 hash offers,
2,240 gate attempts. Even if every gate attempt survived, total
offers would be 6,720 < cap 20,000, so truncated is 0 by
construction.

CI-only (workspace law: no local runs). Candidate strings,
scalars and keys are never printed. Exit code is harness.run:
0 = exhausted, hits 0; 2 = hit (bare "HIT", reproduced privately
from the deterministic generation order: census first, then
family real, control_M, control_G, control_N, control_shuffled;
within a family middle M1-M7, head base in listed order, relation
identical/reverse/complement/reverse-complement, token literal
then repaired, token mode forward-forward then forward-reverse,
hash lane sha256 then sha256d, then the literal-WIF gate).
"""
import hashlib
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
MASK = "******9vw04********************9vw04"
SHUFFLE_SEED = 20261211
NPAIRS = 525
TOKENS = (("literal", "9vw04"), ("repaired", "9vwo4"))
TOKEN_MODES = ("forward_forward", "forward_reverse")
HEAD_BASES = ("middle_first11", "middle_last11",
              "digit_first11", "digit_last11")
RELATIONS = ("identical", "reverse", "complement",
             "reverse_complement")
MIDDLE_NAMES = ("M1_cont_fwd", "M2_restart", "M3_cont_back",
                "M4_next_letter", "M5_offset_plus", "M6_offset_minus",
                "M7_char_skip")
HASH_LANES = ("sha256", "sha256d")
CAP = 20000


def load_grid():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


GRID = load_grid()
PAIRS = []
for _row in GRID:
    for _i in range(0, 50, 2):
        _letter, _digit = _row[_i], _row[_i + 1]
        assert _letter.isalpha() and _digit.isdigit(), "pair shape"
        PAIRS.append((_letter, int(_digit)))
assert len(PAIRS) == NPAIRS, "pair count"
LETTERS = [letter for letter, _digit in PAIRS]
DIGITS = [digit for _letter, digit in PAIRS]
FLAT = "".join(letter + str(digit) for letter, digit in PAIRS)
assert len(FLAT) == 1050, "flat length"


def complement_char(ch):
    if "A" <= ch <= "Z":
        return chr(ord("A") + ord("Z") - ord(ch))
    if "a" <= ch <= "z":
        return chr(ord("a") + ord("z") - ord(ch))
    if ch.isdigit():
        return str(9 - int(ch))
    return ch


def complement(text):
    return "".join(complement_char(ch) for ch in text)


assert complement(complement("AZaz09")) == "AZaz09", \
    "complement involution"
assert all(complement_char(ch) != ch
           for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                     "abcdefghijklmnopqrstuvwxyz0123456789"), \
    "complement has no fixed point on alphanumerics"


# --- Part 1: palindrome / reverse-complement census -------------

def lines_for(grid, direction):
    """All lines of one direction in a 21x50 grid, as strings."""
    if direction == "rows":
        return list(grid)
    if direction == "cols":
        return ["".join(grid[r][c] for r in range(21))
                for c in range(50)]
    lines = []
    if direction == "diag_dr":
        starts = [(r, 0) for r in range(21)] + \
                 [(0, c) for c in range(1, 50)]
        step = (1, 1)
    else:
        assert direction == "diag_dl", "direction name"
        starts = [(r, 49) for r in range(21)] + \
                 [(0, c) for c in range(49)]
        step = (1, -1)
    for r0, c0 in starts:
        chars = []
        r, c = r0, c0
        while 0 <= r < 21 and 0 <= c < 50:
            chars.append(grid[r][c])
            r += step[0]
            c += step[1]
        lines.append("".join(chars))
    return lines


def census_lines(lines):
    """Counts only: palindromic / revcomp substrings of length
    >= 3 (odd/even split, max length), whole-line counts, and
    whole-line mirror/complement pair matches."""
    out = dict(lines=len(lines), substrings=0,
               pal_total=0, pal_odd=0, pal_even=0, pal_max=0,
               revcomp_total=0, revcomp_odd=0, revcomp_even=0,
               revcomp_max=0, whole_pal=0, whole_revcomp=0,
               mirror_pairs=0, mirror_matches=0,
               complement_matches=0)
    for line in lines:
        n = len(line)
        if n >= 2 and line == line[::-1]:
            out["whole_pal"] += 1
        if n >= 2 and line == complement(line[::-1]):
            out["whole_revcomp"] += 1
        for i in range(n // 2):
            out["mirror_pairs"] += 1
            if line[i] == line[n - 1 - i]:
                out["mirror_matches"] += 1
            if line[i] == complement_char(line[n - 1 - i]):
                out["complement_matches"] += 1
        for start in range(n):
            for end in range(start + 3, n + 1):
                sub = line[start:end]
                out["substrings"] += 1
                length = end - start
                if sub == sub[::-1]:
                    out["pal_total"] += 1
                    out["pal_max"] = max(out["pal_max"], length)
                    if length % 2:
                        out["pal_odd"] += 1
                    else:
                        out["pal_even"] += 1
                if sub == complement(sub[::-1]):
                    out["revcomp_total"] += 1
                    out["revcomp_max"] = max(out["revcomp_max"],
                                             length)
                    if length % 2:
                        out["revcomp_odd"] += 1
                    else:
                        out["revcomp_even"] += 1
    assert out["pal_odd"] + out["pal_even"] == out["pal_total"], \
        "palindrome parity partition"
    assert out["revcomp_odd"] + out["revcomp_even"] == \
        out["revcomp_total"], "revcomp parity partition"
    return out


def shuffled_grids():
    """Global shuffle and type-preserving shuffle, same seed."""
    flat = list(FLAT)
    random.Random(SHUFFLE_SEED).shuffle(flat)
    global_grid = ["".join(flat[r * 50:(r + 1) * 50])
                   for r in range(21)]

    rng = random.Random(SHUFFLE_SEED)
    letters = [ch for ch in FLAT if ch.isalpha()]
    digits = [ch for ch in FLAT if ch.isdigit()]
    rng.shuffle(letters)
    rng.shuffle(digits)
    typed = []
    li = di = 0
    for ch in FLAT:
        if ch.isalpha():
            typed.append(letters[li])
            li += 1
        else:
            typed.append(digits[di])
            di += 1
    assert li == len(letters) and di == len(digits), "typed shuffle"
    typed_grid = ["".join(typed[r * 50:(r + 1) * 50])
                  for r in range(21)]
    return global_grid, typed_grid


def mirror_pair_counts(text):
    """(pairs, mirror matches, complement matches) for a string."""
    n = len(text)
    mirror = sum(1 for i in range(n // 2)
                 if text[i] == text[n - 1 - i])
    comp = sum(1 for i in range(n // 2)
               if text[i] == complement_char(text[n - 1 - i]))
    return n // 2, mirror, comp


def run_census():
    assert len(MASK) == 36, "mask length"
    assert MASK[6:11] == "9vw04" and MASK[31:36] == "9vw04", \
        "mask token slots"
    for name, text in (("grey_digits", GREY_DIGITS),
                       ("token_literal", "9vw04"),
                       ("token_repaired", "9vwo4"),
                       ("mask36", MASK),
                       ("layout52_forward_forward",
                        "*" * 11 + "9vw04" + "*" * 20
                        + "9vw04" + "*" * 11),
                       ("layout52_forward_reverse",
                        "*" * 11 + "9vw04" + "*" * 20
                        + "40wv9" + "*" * 11)):
        pairs, mirror, comp = mirror_pair_counts(text)
        print("symmetry={} length={} mirror_pairs={} "
              "mirror_matches={} complement_matches={}".format(
                  name, len(text), pairs, mirror, comp))

    global_grid, typed_grid = shuffled_grids()
    for grid_name, grid in (("real", GRID),
                            ("shuffle_global", global_grid),
                            ("shuffle_typed", typed_grid)):
        for direction in ("rows", "cols", "diag_dr", "diag_dl"):
            c = census_lines(lines_for(grid, direction))
            print("census_grid={} direction={} lines={} "
                  "substrings={} pal_total={} pal_odd={} "
                  "pal_even={} pal_max={} revcomp_total={} "
                  "revcomp_odd={} revcomp_even={} revcomp_max={} "
                  "whole_pal={} whole_revcomp={} mirror_pairs={} "
                  "mirror_matches={} complement_matches={}".format(
                      grid_name, direction, c["lines"],
                      c["substrings"], c["pal_total"], c["pal_odd"],
                      c["pal_even"], c["pal_max"],
                      c["revcomp_total"], c["revcomp_odd"],
                      c["revcomp_even"], c["revcomp_max"],
                      c["whole_pal"], c["whole_revcomp"],
                      c["mirror_pairs"], c["mirror_matches"],
                      c["complement_matches"]))


# --- Part 2: mirror-frame grind ---------------------------------
# Middles M1-M7 and source handling follow seat 134 exactly
# (agent 130 Tier 1 items 1-7, exact-20, identity middle).

def anchors_for(letter):
    return [i for i, ltr in enumerate(LETTERS) if ltr == letter]


def digits_for(letter):
    digits = [DIGITS[i] for i in anchors_for(letter)]
    assert len(digits) == 20, "digit count"
    return digits


def next_matching(digits, direction, take_offset):
    pointer = 0 if direction > 0 else NPAIRS - 1
    out = []
    for digit in digits:
        while DIGITS[pointer] != digit:
            pointer = (pointer + direction) % NPAIRS
        out.append(LETTERS[(pointer + take_offset) % NPAIRS])
        pointer = (pointer + direction) % NPAIRS
    return "".join(out)


def middles_for(letter, digits):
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


def head_for(base, middle, digit_text):
    if base == "middle_first11":
        return middle[:11]
    if base == "middle_last11":
        return middle[9:]
    if base == "digit_first11":
        return digit_text[:11]
    assert base == "digit_last11", "head base name"
    return digit_text[9:]


def tail_for(relation, head):
    if relation == "identical":
        return head
    if relation == "reverse":
        return head[::-1]
    if relation == "complement":
        return complement(head)
    assert relation == "reverse_complement", "relation name"
    return complement(head[::-1])


def build_frame(middle, digit_text, base, relation, token, mode):
    head = head_for(base, middle, digit_text)
    tail = tail_for(relation, head)
    token2 = token if mode == "forward_forward" else token[::-1]
    frame = head + token + middle + token2 + tail
    assert len(head) == 11 and len(tail) == 11, "outer length"
    assert len(frame) == 52, "frame length"
    return frame


def tile_to(stream, length):
    if length == 0:
        return ""
    reps = (length + len(stream) - 1) // len(stream)
    return (stream * reps)[:length]


def seat134_digests(middles, digit_text):
    """Digests of seat 134's L=52 frames (all placements, and the
    A=11 subset), for the overlap intersection. Digests only;
    frame strings are never printed or stored beyond this loop."""
    all52 = set()
    a11 = set()
    for middle in middles:
        for head_len in range(23):
            tail_len = 52 - 30 - head_len
            for filler in ("middle_tile", "digit_tile"):
                stream = middle if filler == "middle_tile" \
                    else digit_text
                filler_text = tile_to(stream, head_len + tail_len)
                for _token_name, token in TOKENS:
                    frame = (filler_text[:head_len] + token + middle
                             + token + filler_text[head_len:])
                    assert len(frame) == 52, "134 frame length"
                    digest = hashlib.sha256(
                        frame.encode()).digest()
                    all52.add(digest)
                    if head_len == 11:
                        a11.add(digest)
    return all52, a11


def gate_census(frame, census):
    """Stage-count one 52-char frame; return its scalar iff it
    survives prefix, alphabet and frame+checksum gates, else
    None. Oracle errors are swallowed whole: their messages can
    name a candidate character, and no fragment may print."""
    census["attempts"] += 1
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
    census["gatepass"] += 1
    return scalar


def new_census():
    return dict(attempts=0, prefix_fail_total=0,
                alphabet_fail_total=0, seq_prefix_fail=0,
                seq_alphabet_fail=0, checksum_or_frame_fail=0,
                gatepass=0)


def family_runner(letter, digits):
    middles = middles_for(letter, digits)
    digit_text = "".join(str(d) for d in digits)
    assert len(digit_text) == 20, "digit text length"

    def run(h, family):
        census = {token_name: new_census()
                  for token_name, _token in TOKENS}
        our_digests = set()
        frames = 0
        hash_offers = 0
        gate_attempts = 0
        for middle in middles:
            for base in HEAD_BASES:
                for relation in RELATIONS:
                    for token_name, token in TOKENS:
                        for mode in TOKEN_MODES:
                            frame = build_frame(
                                middle, digit_text, base, relation,
                                token, mode)
                            frames += 1
                            our_digests.add(hashlib.sha256(
                                frame.encode()).digest())
                            h.check_string(frame, family,
                                           lanes=HASH_LANES)
                            hash_offers += len(HASH_LANES)
                            gate_attempts += 1
                            scalar = gate_census(
                                frame, census[token_name])
                            if scalar is not None:
                                h.check_scalar(scalar, family)
        assert frames == 448, "frame count"
        assert hash_offers == 896, "hash offer count"
        assert gate_attempts == 448, "gate attempt count"

        all52, a11 = seat134_digests(middles, digit_text)
        middle_pal = sum(1 for m in middles if m == m[::-1])
        middle_revcomp = sum(
            1 for m in middles if m == complement(m[::-1]))
        middle_mirror = sum(mirror_pair_counts(m)[1]
                            for m in middles)
        middle_comp = sum(mirror_pair_counts(m)[2]
                          for m in middles)
        print("family={} frames={} distinct_frames={} "
              "overlap134_L52_distinct={} "
              "overlap134_A11_distinct={} middle_palindromes={} "
              "middle_revcomp={} middle_mirror_matches={} "
              "middle_complement_matches={} "
              "middle_mirror_pairs={}".format(
                  family, frames, len(our_digests),
                  len(our_digests & all52), len(our_digests & a11),
                  middle_pal, middle_revcomp, middle_mirror,
                  middle_comp, 7 * 10))
        for token_name, _token in TOKENS:
            c = census[token_name]
            assert c["attempts"] == 224, "census attempts"
            assert (c["seq_prefix_fail"] + c["seq_alphabet_fail"]
                    + c["checksum_or_frame_fail"]
                    + c["gatepass"]) == c["attempts"], \
                "census partition"
            print("family={} gate_length=52 token={} attempts={} "
                  "prefix_fail_total={} alphabet_fail_total={} "
                  "seq_prefix_fail={} seq_alphabet_fail={} "
                  "checksum_or_frame_fail={} gatepass={}".format(
                      family, token_name, c["attempts"],
                      c["prefix_fail_total"],
                      c["alphabet_fail_total"],
                      c["seq_prefix_fail"], c["seq_alphabet_fail"],
                      c["checksum_or_frame_fail"], c["gatepass"]))

    return run


def main():
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, \
        "grey digits"
    assert anchors_for("O") == [7 + 26 * k for k in range(20)], \
        "O anchor positions"

    run_census()

    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), \
        "shuffled is a permutation"

    sources = OrderedDict([
        ("real", ("O", grey)),
        ("control_M", ("M", digits_for("M"))),
        ("control_G", ("G", digits_for("G"))),
        ("control_N", ("N", digits_for("N"))),
        ("control_shuffled", ("O", shuffled)),
    ])
    runners = {name: family_runner(letter, digits)
               for name, (letter, digits) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
