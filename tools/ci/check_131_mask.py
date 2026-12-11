#!/usr/bin/env python3
"""Seat 131, batch 14, Round 2: mask-middle hash variants.

Pre-registration: agents/ROSTER2.md batch 14 agent 131 (20-char
middle from best grey extractions in 36-char frame, hash variants
sha256/sha512/ripemd160-combos, cap 20k), with the binding input
list frozen by experiments/batch-13/agent-130.md section 4: the 24
numbered middle sources, exact-20 admission (natural 20, or a
declared first-20 marked dagger there; tiled extracts excluded),
identity middle only (T1; transforms/reversal are seat 135), dedupe
against seat 092's already-checked frame constructions, paired
M/G/N/shuffled controls reported separately, cap truncates by tier
(never raised).

Frame (canonical E2, ROSTER2 batches 11-12): first 6 chars of the
middle + '9vw04' + middle (20) + '9vw04' = 36 chars. Head-slot
variants are seat 132, placements seat 134; neither is touched here.

Hash lanes over the frame bytes, scalar = big-endian digest integer
(20-byte ripemd160 digests are 160-bit scalars, no padding invented):
  sha256, sha256d,
  sha512_trunc_head (first 32 bytes), sha512_trunc_tail (last 32),
  sha512_256,
  ripemd160, hash160 = ripemd160(sha256(frame)),
  sha256_ripemd160 = sha256(ripemd160(frame)),
  ripemd160_sha512 = ripemd160(sha512(frame)).
The sha256 lane is the baseline: for many middles it repeats the
batch 11-13 E2 check and/or a seat-092 frame; it is retained so the
dedupe accounting is measured in CI, not asserted. Novelty is the
other eight lanes. RIPEMD160 via hashlib if it passes the published
'abc' vector, else the pure-Python fallback verified against
published vectors (same construction as check_080_hash160.py);
the source used is printed (a name, not candidate material).

Middle sources 1-24 (agent-130 section 4, tier order; variants
inside a numbered source are the originating seat's own variants,
listed here so the enumeration is exact):
  1  next-matching cont-fwd, take letter (074 A / 121)
  2  next-matching restart-per-anchor exclusive, take letter (074 A)
  3  next-matching cont-back from pair 524, take letter (074 A)
  4  cont-fwd take next letter after match, both pointer rules of
     seat 123 (next_a: pointer past match; next_b: past taken pair)
  5  per-anchor offset +(d+1), take letter (074 B)
  6  per-anchor offset +(d-1), take letter (074 B)
  7  char-level skip d chars after anchor digit, take next char
     (074 B)
  8  per-anchor local window within row (25 pairs), take letter,
     seat 127 index rules idx0/idx1/end0/end1
  9  per-anchor local window within 26-cycle block, take letter,
     same 4 index rules (127 block_cycle)
 10  per-anchor local window within the anchor letter's colour
     class, take letter, same 4 index rules (127 colour windows;
     real/shuffled anchors are grey, M/G blue, N lavender)
 11  two-digit chunk as offset from anchor, take pair (128 flat
     offsets: first/second anchor of the chunk x plus/minus x
     strict/mod = 8; strict variants failing the range gate are
     dropped and counted, never repaired)
 12  two-digit chunk as absolute pair index, take pair (128 abs_v;
     chunk values 3..96 are in range, no rescue rule needed)
 13  cursor-advance digit-granularity extracts, pools grid-letters
     / post-text-alnum / alphabet-cycle x base 0/1 x take-order /
     sorted-order = 12 (batches 11-12 canonical semantics)
 14  next-matching cont-fwd from each anchor as start (pointer at
     the anchor, fixed digit sequence), take letter, 20 sources
     before dedupe (129 class A canonical form)
 15  take-d runs next d chars after anchor pair, first 20 (074 C)
 16  take-d runs next d pairs after anchor, first 20 (074 C)
 17  take-d runs first d chars of anchor's row, first 20 (074 C)
 18  bucket reading first-appearance order, all pairs, take
     letter, first 20 (074 D)
 19  bucket reading first-appearance order, coloured pairs, take
     letter, first 20 (074 D)
 20  bucket/order over special (coloured) pairs, descending digit
     order and reversed-first-appearance order, take letter,
     first 20 (126 O2/O4; ascending O1 excluded per agent-130 as
     a control, and source 19 already covers first-appearance)
 21  skip-count across pools, letter-take: pools grid-letters /
     post-text-alnum / alphabet-cycle x seat 124 skip modes
     skip_dminus1_clamp / skip_dminus1_wrap / skip_d /
     skip_dplus1 = 12 (the agent-130 cap; cursor-advance state,
     distinct from 074 B per-anchor offsets, so no 074-identical
     source is double-admitted)
 22  next-matching cont-fwd, take digit of match (123; equals the
     source digit sequence by construction, weakest admission)
 23  no-wrap / wrap-once scan extracts, take letter: wrap NW/W1 x
     digit cycling once/cycle (125); admitted only where the
     maximal extract reaches 20 picks, middle = its first 20;
     shorter variants are dropped and counted as length results
 24  token-position starts (129 class B: V/W anchors, mask token
     offsets, first 9/0/4 digit positions; forward, fixed
     sequence) and mirror starts (129 class C: flat/row/column
     mirror of each anchor; backward, fixed sequence), take
     letter, deduped against source 14 by the within-family
     middle dedupe below.

Controls, identical pipeline, counts separate, never merged:
control_M / control_G / control_N use that letter's anchors and
digit sequence; control_shuffled uses O anchors with the grey
digits shuffled by random.Random(20261211) (ROSTER2 convention).

Dedupe: (a) middles deduped within each family in generation
order before hashing (duplicates counted, not re-offered);
(b) seat 092's frame36 constructions are reconstructed exactly
(36 unique picks x 24 leading-six sources x token/hash combos,
per check_092_gen1.py) and their scalars seed the harness seen
set, so any offer repeating a 092-checked scalar is counted as a
duplicate and not EC-checked again; the seed count and the count
of unique middles that coincide with a 092 pick are printed
(counts only). Cross-family scalar duplicates are counted by the
harness as usual.

Accounting bound: at most 192 middles generated per family
(1+1+1+2+1+1+1+4+4+4+8+1+12+20+1+1+1+1+1+2+12+1+4+107) x 5
families x 9 hash lanes = 8,640 offers, under the 20,000 cap, so
no tier truncation is needed; the harness cap still binds.

CI-only (workspace law: no local runs). Output is counts/hits
only; candidate strings, middles, frames, scalars and keys are
never printed. Exit code is harness.run(...): 0 = exhausted,
hits 0; 2 = hit (bare "HIT", reproduced privately from the
deterministic order: family real, control_M, control_G,
control_N, control_shuffled; within a family source 1-24 in the
variant order above, middles deduped in generation order, hash
lanes in the order listed in this docstring).
"""
import hashlib
import os
import random
import struct
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
SHUFFLE_SEED = 20261211
CAP = 20000
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
SPECIAL = "MGNO"
TOKEN = "9vw04"
TOKEN_REPAIRED = "9vwo4"
# Post pool exactly as asserted in check_109_cross.py / used in 124.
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
FLAT = "".join(ROWS)
PAIR_STRINGS = [letter + str(digit) for letter, digit in PAIRS]
assert len(POST_POOL) == 267, "post pool size"


def source_data(letter):
    """(digits, anchor pair indices) for one letter, reading order."""
    anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == letter]
    digits = [PAIRS[i][1] for i in anchors]
    assert len(anchors) == 20 and len(digits) == 20, "source size"
    return digits, anchors


# --- RIPEMD-160: hashlib, else pure-Python fallback (seat 080) ---
_MASK = 0xFFFFFFFF
_R = ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
      [7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8],
      [3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12],
      [1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2],
      [4, 0, 5, 9, 7, 12, 2, 10, 14, 1, 3, 8, 11, 6, 15, 13])
_RP = ([5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12],
       [6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2],
       [15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13],
       [8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14],
       [12, 15, 10, 4, 1, 5, 8, 7, 6, 2, 13, 14, 0, 3, 9, 11])
_S = ([11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8],
      [7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12],
      [11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5],
      [11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12],
      [9, 15, 5, 11, 6, 8, 13, 12, 5, 12, 13, 14, 11, 8, 5, 6])
_SP = ([8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6],
       [9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11],
       [9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5],
       [15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8],
       [8, 5, 12, 9, 12, 5, 14, 6, 8, 13, 6, 5, 15, 13, 11, 11])
_K = [0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xA953FD4E]
_KP = [0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x7A6D76E9, 0x00000000]


def _rol(x, n):
    return ((x << n) | (x >> (32 - n))) & _MASK


def _f(j, x, y, z):
    if j == 0:
        return x ^ y ^ z
    if j == 1:
        return (x & y) | (~x & z)
    if j == 2:
        return (x | ~y) ^ z
    if j == 3:
        return (x & z) | (y & ~z)
    return x ^ (y | ~z)


def _ripemd160_pure(data):
    msg = bytearray(data)
    bitlen = (len(data) * 8) & 0xFFFFFFFFFFFFFFFF
    msg.append(0x80)
    while len(msg) % 64 != 56:
        msg.append(0)
    msg += struct.pack("<Q", bitlen)
    h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
    for off in range(0, len(msg), 64):
        x = list(struct.unpack("<16I", bytes(msg[off:off + 64])))
        a, b, c, d, e = h
        ap, bp, cp, dp, ep = h
        for j in range(5):
            for i in range(16):
                t = (_rol((a + _f(j, b, c, d) + x[_R[j][i]] + _K[j])
                          & _MASK, _S[j][i]) + e) & _MASK
                a, e, d, c, b = e, d, _rol(c, 10), b, t
                tp = (_rol((ap + _f(4 - j, bp, cp, dp)
                            + x[_RP[j][i]] + _KP[j]) & _MASK,
                           _SP[j][i]) + ep) & _MASK
                ap, ep, dp, cp, bp = ep, dp, _rol(cp, 10), bp, tp
        t = (h[1] + c + dp) & _MASK
        h[1] = (h[2] + d + ep) & _MASK
        h[2] = (h[3] + e + ap) & _MASK
        h[3] = (h[4] + a + bp) & _MASK
        h[4] = (h[0] + b + cp) & _MASK
        h[0] = t
    return struct.pack("<5I", *h)


_VECTORS = {
    b"": "9c1185a5c5e9fc54612808977ee8f548b2258d31",
    b"abc": "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc",
    b"a": "0bdc9d2d256b3ee9daae347be6f4dc835a467ffe",
}


def _pick_ripemd160():
    try:
        h = hashlib.new("ripemd160", b"abc")
        if h.hexdigest() == _VECTORS[b"abc"]:
            return (lambda d: hashlib.new("ripemd160", d).digest(),
                    "hashlib")
    except Exception:
        pass
    if all(_ripemd160_pure(k).hex() == v for k, v in _VECTORS.items()):
        return _ripemd160_pure, "pure-python-fallback"
    raise AssertionError("ripemd160 unavailable, fallback failed")


RIPEMD160, RIPEMD_SOURCE = _pick_ripemd160()

HASH_LANES = ("sha256", "sha256d", "sha512_trunc_head",
              "sha512_trunc_tail", "sha512_256", "ripemd160",
              "hash160", "sha256_ripemd160", "ripemd160_sha512")


def hash_scalar(frame_bytes, lane):
    """One named hash lane over frame bytes -> scalar int."""
    if lane == "sha256":
        digest = hashlib.sha256(frame_bytes).digest()
    elif lane == "sha256d":
        digest = hashlib.sha256(
            hashlib.sha256(frame_bytes).digest()).digest()
    elif lane == "sha512_trunc_head":
        digest = hashlib.sha512(frame_bytes).digest()[:32]
    elif lane == "sha512_trunc_tail":
        digest = hashlib.sha512(frame_bytes).digest()[-32:]
    elif lane == "sha512_256":
        digest = hashlib.new("sha512_256", frame_bytes).digest()
    elif lane == "ripemd160":
        digest = RIPEMD160(frame_bytes)
    elif lane == "hash160":
        digest = RIPEMD160(hashlib.sha256(frame_bytes).digest())
    elif lane == "sha256_ripemd160":
        digest = hashlib.sha256(RIPEMD160(frame_bytes)).digest()
    elif lane == "ripemd160_sha512":
        digest = RIPEMD160(hashlib.sha512(frame_bytes).digest())
    else:
        raise ValueError("unknown lane")  # lane name is ours, safe
    assert len(digest) in (20, 32), "digest length"
    return int.from_bytes(digest, "big")


def mask_frame(middle):
    """36 chars: head6 (first 6 of middle) + token + middle + token."""
    assert len(middle) == 20, "middle length"
    frame = middle[:6] + TOKEN + middle + TOKEN
    assert len(frame) == 36, "frame length"
    return frame


# --- middle source primitives -------------------------------------

def scan_letter(digits, start, direction):
    """Next-matching scan, take letter, 20 picks, wrap mod 525."""
    out = []
    ptr = start % 525
    for k in range(20):
        d = digits[k % len(digits)]
        for step in range(525):
            idx = (ptr + direction * step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        out.append(PAIRS[idx][0])
        ptr = (idx + direction) % 525
    return "".join(out)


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
    COLOUR_WINDOWS[_name] = [
        PAIR_STRINGS[flat] for flat, (letter, _d)
        in enumerate(PAIRS) if colour_of(letter) == _name]
assert [len(COLOUR_WINDOWS[n])
        for n in ("white", "blue", "lavender", "grey")] == \
    [445, 40, 20, 20], "colour window sizes"


def window_position(rule, digit, length):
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


def first_appearance(digits):
    order = []
    for d in digits:
        if d not in order:
            order.append(d)
    for d in range(10):
        if d not in order:
            order.append(d)
    assert sorted(order) == list(range(10)), "bucket order is 0-9"
    return order


def bucket_middle(digits, pool_name, order):
    if pool_name == "all":
        members = PAIRS
    else:  # coloured / special
        members = [p for p in PAIRS if p[0] in SPECIAL]
    base = "".join(p[0] for d in order for p in members if p[1] == d)
    assert len(base) >= 20, "bucket pool yields 20"
    return base[:20]


def cursor_middle(pool, digits, base, order_name):
    values = digits if order_name == "take" else sorted(digits)
    cursor = 0
    out = []
    for v in values:
        cursor = (cursor + v + base) % len(pool)
        out.append(pool[cursor])
    result = "".join(out)
    assert len(result) == 20, "cursor extract length"
    return result


def skip_middle(pool, digits, mode):
    pos = 0
    out = []
    for k in range(20):
        d = digits[k % len(digits)]
        if mode == "skip_dminus1_clamp":
            skip = max(d - 1, 0)
        elif mode == "skip_dminus1_wrap":
            skip = d - 1
        elif mode == "skip_d":
            skip = d
        elif mode == "skip_dplus1":
            skip = d + 1
        else:
            raise ValueError("unknown skip mode")  # name is ours
        idx = (pos + skip) % len(pool)
        out.append(pool[idx])
        pos = (idx + 1) % len(pool)
    return "".join(out)


def nowrap_middle(digits, wrap, cycling):
    """125 maximal scan; first 20 picks, or None if it stops short."""
    ptr = 0
    wraps_used = 0
    out = []
    while True:
        if cycling == "once" and len(out) == len(digits):
            break
        sought = digits[len(out) % len(digits)]
        idx = None
        for i in range(ptr, 525):
            if PAIRS[i][1] == sought:
                idx = i
                break
        if idx is None:
            if wrap == "W1" and wraps_used == 0:
                wraps_used = 1
                ptr = 0
                continue
            break
        out.append(PAIRS[idx][0])
        ptr = idx + 1
        if len(out) == 20:
            break
    if len(out) < 20:
        return None
    return "".join(out)


def middles_for(digits, anchors, letter):
    """(generated list with None for dropped, in source order 1-24).

    None entries are admission drops (strict range gate, short
    extract); they are counted by the caller, never repaired.
    """
    assert len(digits) == 20 and len(anchors) == 20, "source size"
    out = []
    # 1 cont-fwd letter; 2 restart-per-anchor; 3 cont-back.
    out.append(scan_letter(digits, 0, 1))
    restart = []
    for k in range(20):
        d = digits[k]
        start = anchors[k]
        for step in range(1, 526):
            idx = (start + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("digit absent from grid")
        restart.append(PAIRS[idx][0])
    out.append("".join(restart))
    out.append(scan_letter(digits, 524, -1))
    # 4 next letter after match, next_a then next_b (seat 123).
    for advance in (1, 2):
        picks = []
        ptr = 0
        for k in range(20):
            d = digits[k]
            for step in range(525):
                idx = (ptr + step) % 525
                if PAIRS[idx][1] == d:
                    break
            else:
                raise AssertionError("digit absent from grid")
            picks.append(PAIRS[(idx + 1) % 525][0])
            ptr = (idx + advance) % 525
        out.append("".join(picks))
    # 5 offset +(d+1); 6 offset +(d-1); take letter.
    for delta in (1, -1):
        out.append("".join(
            PAIRS[(a + d + delta) % 525][0]
            for a, d in zip(anchors, digits)))
    # 7 char-level skip d after anchor digit, take next char.
    out.append("".join(FLAT[(2 * a + 2 + d) % 1050]
                       for a, d in zip(anchors, digits)))
    # 8 row window; 9 cycle-block window; 10 colour-class window.
    # Each x index rules idx0/idx1/end0/end1, take letter (127).
    for window_name in ("row", "block", "colour"):
        for rule in ("idx0", "idx1", "end0", "end1"):
            picks = []
            for a, d in zip(anchors, digits):
                if window_name == "row":
                    start = (a // 25) * 25
                    window = PAIR_STRINGS[start:start + 25]
                elif window_name == "block":
                    start = (a // 26) * 26
                    # Anchors are special letters, absent from the
                    # final partial block (flats 520-524), so the
                    # full 26-block always lies inside the grid.
                    assert start + 26 <= 525, "cycle block in grid"
                    window = PAIR_STRINGS[start:start + 26]
                else:
                    window = COLOUR_WINDOWS[colour_of(letter)]
                element = window[window_position(rule, d, len(window))]
                picks.append(element[0])
            out.append("".join(picks))
    # 11 chunk offset from anchor, take pair (128 flat offsets).
    chunks = [10 * digits[i] + digits[i + 1] for i in range(0, 20, 2)]
    for slot in (0, 1):
        for sign in (1, -1):
            for wrap in ("strict", "mod"):
                indices = [anchors[2 * i + slot] + sign * chunks[i]
                           for i in range(10)]
                if wrap == "mod":
                    indices = [x % 525 for x in indices]
                if any(not 0 <= x < 525 for x in indices):
                    out.append(None)
                else:
                    out.append("".join(PAIR_STRINGS[x]
                                       for x in indices))
    # 12 chunk as absolute pair index, take pair (128 abs_v).
    assert all(0 <= v < 525 for v in chunks), "chunk index range"
    out.append("".join(PAIR_STRINGS[v] for v in chunks))
    # 13 cursor-advance: 3 pools x base 0/1 x take/sorted.
    pools = ("".join(ltr for ltr, _d in PAIRS), POST_POOL, CYCLE)
    for pool in pools:
        for base in (0, 1):
            for order_name in ("take", "sort"):
                out.append(cursor_middle(pool, digits, base,
                                         order_name))
    # 14 each anchor as start, forward, fixed sequence.
    for a in anchors:
        out.append(scan_letter(digits, a, 1))
    # 15/16/17 take-d runs, declared first-20 (074 C).
    c1, c2, c3 = [], [], []
    for a, d in zip(anchors, digits):
        c1.append("".join(FLAT[(2 * a + 2 + j) % 1050]
                          for j in range(d)))
        c2.append("".join(PAIR_STRINGS[(a + 1 + j) % 525]
                          for j in range(d)))
        c3.append(ROWS[a // 25][:d])
    for base_text in ("".join(c1), "".join(c2), "".join(c3)):
        out.append(base_text[:20] if len(base_text) >= 20 else None)
    # 18 bucket all / 19 bucket coloured, first-appearance order.
    order = first_appearance(digits)
    out.append(bucket_middle(digits, "all", order))
    out.append(bucket_middle(digits, "coloured", order))
    # 20 special bucket descending, then reversed first-appearance.
    out.append(bucket_middle(digits, "coloured",
                             list(range(9, -1, -1))))
    out.append(bucket_middle(digits, "coloured", order[::-1]))
    # 21 skip-count across pools x 4 skip modes (124 letter-take).
    for pool in pools:
        for mode in ("skip_dminus1_clamp", "skip_dminus1_wrap",
                     "skip_d", "skip_dplus1"):
            out.append(skip_middle(pool, digits, mode))
    # 22 cont-fwd take digit (= source sequence, by construction).
    out.append("".join(str(d) for d in digits))
    # 23 no-wrap / wrap-once x once/cycle (125), drop if short.
    for wrap in ("NW", "W1"):
        for cycling in ("once", "cycle"):
            out.append(nowrap_middle(digits, wrap, cycling))
    # 24 token-position starts (forward) + mirror starts (backward).
    v_anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == "V"]
    w_anchors = [i for i, (ltr, _d) in enumerate(PAIRS) if ltr == "W"]
    assert len(v_anchors) == 21 and len(w_anchors) == 21, \
        "token anchors"
    first_digit_pos = [next(i for i, (_l, d) in enumerate(PAIRS)
                            if d == t) for t in (9, 0, 4)]
    token_starts = v_anchors + w_anchors + [6, 31] + first_digit_pos
    assert len(token_starts) == 47, "token start count"
    for pos in token_starts:
        out.append(scan_letter(digits, pos, 1))
    for a in anchors:
        row, col = divmod(a, 25)
        for pos in (524 - a, row * 25 + (24 - col),
                    (20 - row) * 25 + col):
            out.append(scan_letter(digits, pos, -1))
    assert len(out) == 192, "middles generated per family"
    for middle in out:
        assert middle is None or len(middle) == 20, \
            "exact-20 admission"
    return out


# --- seat 092 frame reconstruction (dedupe seed, counts only) ------

def seat092_picks_and_scalars():
    """Reconstruct check_092_gen1.py frame36 exactly.

    Returns (unique pick set, set of frame36 scalars already
    EC-checked by seat 092). Generation logic copied from that
    script; nothing here is printed except counts by the caller.
    """
    grey, grey_idx = source_data("O")
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    pair_letters = "".join(ltr for ltr, _d in PAIRS)
    pair_digits = "".join(str(d) for _l, d in PAIRS)
    reading = list(range(525))
    colmajor = [r * 25 + c for c in range(25) for r in range(21)]
    rowmirror = [r * 25 + (24 - c) for r in range(21)
                 for c in range(25)]

    def scan(traversal, digits, length, pointer="advance",
             take_offset=0, start_pos=0, eligible=None):
        pos = start_pos
        result = []
        for k in range(length):
            d = digits[k % len(digits)]
            found = None
            for step in range(525):
                idx = traversal[(pos + step) % 525]
                if PAIRS[idx][1] == d and \
                        (eligible is None or eligible(PAIRS[idx][0])):
                    found = (pos + step) % 525
                    break
            if found is None:
                return None
            result.append(
                PAIRS[traversal[(found + take_offset) % 525]][0])
            if pointer == "advance":
                pos = (found + 1) % 525
            elif pointer == "inclusive":
                pos = found
            else:
                pos = 0
        return "".join(result)

    scan_picks = [
        scan(colmajor, grey, 20),
        scan(rowmirror, grey, 20),
        scan(reading, grey[::-1], 20),
        scan(reading, grey, 20, pointer="inclusive"),
        scan(reading, grey, 20, pointer="restart"),
        scan(reading, grey, 20, take_offset=1),
        scan(reading, grey, 20, take_offset=-1),
        scan(reading, grey, 20, start_pos=grey_idx[0]),
        scan(reading, grey, 20,
             eligible=lambda c: c not in SPECIAL),
        scan(reading, grey, 20, eligible=lambda c: c in SPECIAL),
    ]
    chunks = [grey[i] * 10 + grey[i + 1] for i in range(0, 20, 2)]
    chunk_letters = "".join(PAIRS[c][0] for c in chunks)
    scan_picks.append(chunk_letters + chunk_letters[::-1])

    e_picks = []
    for letters in (alpha[:20], CYCLE[:20]):
        result = []
        for letter, d in zip(letters, grey):
            occ = [i for i, (c, _d) in enumerate(PAIRS) if c == letter]
            result.append(str(PAIRS[occ[(d if d else 10) - 1]][1]))
        e_picks.append("".join(result))
    for strip in (alpha, CYCLE):
        for start in "AOT":
            for step in (0, 1):
                pos = strip.index(start)
                result = []
                for d in grey:
                    pos = (pos + d + step) % 26
                    result.append(strip[pos])
                e_picks.append("".join(result))

    bcd_picks = []
    for offset in (1, -1):
        bcd_picks.append("".join(
            PAIRS[(i + d + offset) % 525][0]
            for i, d in zip(grey_idx, grey)))
        bcd_picks.append("".join(
            str(PAIRS[(i + d + offset) % 525][1])
            for i, d in zip(grey_idx, grey)))
    c1, c2, c3 = [], [], []
    for i, d in zip(grey_idx, grey):
        c1.append("".join(FLAT[(2 * i + 2 + j) % 1050]
                          for j in range(d)))
        c2.append("".join(PAIR_STRINGS[(i + 1 + j) % 525]
                          for j in range(d)))
        c3.append(ROWS[i // 25][:d])
    bcd_picks += [("".join(c1))[:20], ("".join(c2))[:20],
                  ("".join(c3))[:20]]
    order = first_appearance(grey)
    for bucket_ord in (list(range(10)), order):
        rank = {d: i for i, d in enumerate(bucket_ord)}
        for pool in (reading,
                     [i for i in reading if PAIRS[i][0] in SPECIAL]):
            bcd_picks.append("".join(
                PAIRS[i][0] for i in
                sorted(pool, key=lambda i: (rank[PAIRS[i][1]], i)))[:20])

    all_picks = [p for p in scan_picks + e_picks + bcd_picks
                 if p is not None]
    assert all(len(p) == 20 for p in all_picks), "092 pick length"
    unique_picks = list(dict.fromkeys(all_picks))
    # Agent-130 recorded 36 unique picks, frame36 checked 3,456.
    assert len(unique_picks) == 36, "092 unique pick count"

    o_concat = ["".join(PAIR_STRINGS[i] for i in grey_idx[:3]),
                "".join(PAIR_STRINGS[i] for i in grey_idx[-3:])]
    grey_text = "".join(str(d) for d in grey)
    six_sources = (
        ["mirror", "Mirror", "MIRROR", "shanks", "Shanks", "SHANKS",
         "puzzle", "wallet"]
        + [FLAT[:6], FLAT[-6:], pair_letters[:6], pair_digits[:6],
           pair_letters[-6:], pair_digits[-6:]] + o_concat
        + [grey_text[:6], grey_text[-6:], grey_text[::-1][:6],
           "******", "9vw049", "49vw04", " 9vw04", "9vw04 "]
    )
    assert len(six_sources) == 24 and \
        all(len(s) == 6 for s in six_sources), "092 six sources"
    unique_six = list(dict.fromkeys(six_sources))

    hashes = {
        "sha256": lambda b: hashlib.sha256(b).digest(),
        "sha256d": lambda b: hashlib.sha256(
            hashlib.sha256(b).digest()).digest(),
        "blake2s": lambda b: hashlib.blake2s(
            b, digest_size=32).digest(),
    }
    combos = [(TOKEN, "sha256"), (TOKEN, "sha256d"),
              (TOKEN, "blake2s"), (TOKEN_REPAIRED, "sha256")]
    scalars = set()
    for pick in unique_picks:
        for six in unique_six:
            for token, hash_name in combos:
                preimage = "{}{}{}{}".format(six, token, pick, token)
                assert len(preimage) == 36, "092 frame length"
                digest = hashes[hash_name](preimage.encode())
                scalars.add(int.from_bytes(digest, "big"))
    assert len(scalars) <= 36 * 24 * 4, "092 scalar bound"
    return set(unique_picks), scalars


def family_runner(digits, anchors, letter, picks092):
    generated = middles_for(digits, anchors, letter)
    dropped = sum(1 for m in generated if m is None)
    unique = list(dict.fromkeys(m for m in generated if m is not None))
    in_092 = sum(1 for m in unique if m in picks092)

    def run(h, family):
        print("family={} middles_generated={} middles_dropped={} "
              "middles_unique={} middles_duplicates={} "
              "middles_in_092_picks={} hash_lanes={} offers={}"
              .format(family, len(generated), dropped, len(unique),
                      len(generated) - dropped - len(unique), in_092,
                      len(HASH_LANES), len(unique) * len(HASH_LANES)))
        for middle in unique:
            frame_bytes = mask_frame(middle).encode()
            for lane in HASH_LANES:
                h.check_scalar(hash_scalar(frame_bytes, lane), family)

    return run


def main():
    grey, grey_anchors = source_data("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(SHUFFLE_SEED).shuffle(shuffled)
    assert sorted(shuffled) == sorted(grey), "shuffled is permutation"

    picks092, scalars092 = seat092_picks_and_scalars()
    print("ripemd160={} dedupe_seed_092_scalars={} "
          "dedupe_092_unique_picks={}".format(
              RIPEMD_SOURCE, len(scalars092), len(picks092)))

    sources = OrderedDict([
        ("real", (grey, grey_anchors, "O")),
        ("control_M", source_data("M") + ("M",)),
        ("control_G", source_data("G") + ("G",)),
        ("control_N", source_data("N") + ("N",)),
        ("control_shuffled", (shuffled, grey_anchors, "O")),
    ])
    runners = {name: family_runner(digits, anchors, letter, picks092)
               for name, (digits, anchors, letter) in sources.items()}
    families = OrderedDict(
        (name, (lambda runner, fam: lambda h: runner(h, fam))(
            runners[name], name))
        for name in sources)

    h = harness.Harness(cap=CAP)
    # Dedupe vs seat 092: its frame36 scalars count as already seen,
    # so repeats are reported as duplicates, never re-checked. They
    # do not consume this seat's cap (checked_total untouched).
    h.seen.update(scalars092)
    return h.run(families)


if __name__ == "__main__":
    sys.exit(main())
