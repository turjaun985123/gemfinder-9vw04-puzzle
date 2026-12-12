"""Seat 257 (batch 26): token-first simulation.

Question: author picks ``9vw04`` first, then builds key/grid around
it.  Routes priced / simulated, counts only, oracle candidates 0:

  1. Grind a WIF containing the repaired token ``9vwo4`` (seat 242
     prices, reprinted analytically for comparison).
  2. CONSTRUCT a WIF around the token (the route 242 did not price):
     splice ``9vwo4`` into a valid synthetic WIF template at chosen
     slots, decode the template as a Base58 integer, solve for the
     scalar k with N = (0x80<<296) + (k<<40) + (1<<32) + checksum,
     rebuild a proper WIF, and count how often the token survives.
     The checksum/rounding perturbation is < 2^40, i.e. below the
     58^7 place, so digits ending at or before slot ~43 should
     survive ~always and a suffix token (slots 47-51) ~never.
     Placements: mask slots (6 and 31), late (41), suffix (47).
  3. 36-char mask as a literal Base58 scalar template: build the WIF
     of that scalar and count token survival (expected ~0).
  4. Grid built around the token: constructive ban-stream forcing
     digits 9,0,4 twice (lag fingerprint), vs selection-after-the-
     fact in an unforced ban stream (subsequence availability).
  5. Real-grid measures: cycle breaks, lag repeats, V/W slots,
     VW adjacencies, digit counts for 9/0/4.

No template, WIF, scalar or grid is printed; labels and counts only.
No pubkey/address derivation, no comparison to the target.
Hard cap 20,000 generated objects, asserted. Pure stdlib.
Not run locally (workspace law: CI is the judge).
"""
import hashlib
import math
import os
import random
import sys
from collections import Counter

CAP = 20000
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_INDEX = {c: i for i, c in enumerate(B58)}
TOKEN_LITERAL = "9vw04"
TOKEN = "9vwo4"                    # unique case-preserving repair
MASK = "******9vw04********************9vw04"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CURVE_ORDER = int(
    "FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141",
    16)

N_MASK_SPLICE = 6000               # tokens at slots 6 and 31
N_LATE_SPLICE = 2000               # token at slot 41 (ends 45)
N_SUFFIX_SPLICE = 2000             # token at slot 47 (ends 51)
N_MASK36 = 2000                    # 36-char template as scalar
N_GRID_CONSTRUCT = 3000
N_GRID_SELECT = 3000
GENERATED = (N_MASK_SPLICE + N_LATE_SPLICE + N_SUFFIX_SPLICE
             + N_MASK36 + N_GRID_CONSTRUCT + N_GRID_SELECT)

EMBED_POS = [40 + 52 * i for i in range(6)]
EMBED_VAL = [9, 0, 4, 9, 0, 4]    # token digits, twice


def log2(x):
    return math.log(x) / math.log(2.0)


def price(label, p):
    if p <= 0.0:
        print("price {} p=0 expected_trials=inf bits=inf".format(label))
    else:
        print("price {} log10_p={:.3f} expected_trials={:.4g} "
              "bits={:.2f}".format(label, math.log10(p), 1.0 / p,
                                    -log2(p)))


def analytic():
    assert len(MASK) == 36 and MASK[6:11] == TOKEN_LITERAL
    assert MASK[31:36] == TOKEN_LITERAL
    assert "0" not in B58_INDEX and "o" in B58_INDEX
    assert all(c in B58_INDEX for c in TOKEN)
    pairs52 = sum(48 - d for d in range(5, 48))
    assert pairs52 == 946
    # Grind prices (seat 242) -- the token-first author who only
    # knows grinding pays these.
    price("grind_literal_anywhere", 0.0)
    price("grind_repaired_once_anywhere52", 48 * 58.0 ** -5)
    price("grind_repaired_twice_anywhere52", pairs52 * 58.0 ** -10)
    price("grind_repaired_twice_mask_slots", 58.0 ** -10)
    price("grind_suffix_token_given_first_constructed", 58.0 ** -5)
    # Construction price: one template solve, retry only on a carry
    # propagating into the token (probability ~2^40 / 58^16 for a
    # token ending at slot 35).  Solutions count: density 58^-10
    # over 2^256 scalars.
    print("construct perturbation_bits=40 place58_7_bits={:.2f} "
          "place58_6_bits={:.2f} carry_into_slot35_log10p={:.2f} "
          "solutions_log2={:.1f}".format(
              7 * log2(58.0), 6 * log2(58.0),
              math.log10(2.0 ** 40 / 58.0 ** 16),
              256.0 - 10 * log2(58.0)))
    # Mask placements inside a 52-char WIF and the construction zone
    # (token end slot <= 43 is above the perturbation places).
    for label, offset in (("mask_at_head", 0), ("mask_centred", 8),
                          ("mask_suffix_aligned", 16)):
        first, second = 6 + offset, 31 + offset
        print("mask_fit {} first_slot={} second_slot={} "
              "second_end={} constructible={}".format(
                  label, first, second, second + 4,
                  1 if second + 4 <= 43 else 0))
    # VW adjacency in a random letter permutation: 25!/26! = 1/26.
    print("cycle_vw_adjacency_random_perm_p={:.4f}".format(1.0 / 26.0))


def b58_encode(raw):
    n = int.from_bytes(raw, "big")
    out = []
    while n > 0:
        n, r = divmod(n, 58)
        out.append(B58[r])
    pad = 0
    for b in raw:
        if b == 0:
            pad += 1
        else:
            break
    return B58[0] * pad + "".join(reversed(out))


def b58_decode(text):
    n = 0
    for c in text:
        n = n * 58 + B58_INDEX[c]
    return n


def wif_of_scalar(k):
    payload = b"\x80" + k.to_bytes(32, "big") + b"\x01"
    checksum = hashlib.sha256(
        hashlib.sha256(payload).digest()).digest()[:4]
    return b58_encode(payload + checksum)


def scalar_of_template(template):
    """Solve k from a 52-char template integer, ignoring its tail.

    N = (0x80<<296) + (k<<40) + (1<<32) + checksum, checksum < 2^32,
    so floor division recovers a k whose true WIF integer differs
    from the template integer by less than 2^40 in magnitude.
    """
    n = b58_decode(template)
    return (n - (0x80 << 296) - (1 << 32)) >> 40


def splice_trial(rng, slots):
    """Random valid WIF -> splice TOKEN at slots -> solve -> rebuild.

    Returns dict of counts, or None if the solved scalar is out of
    range (counted by the caller, never printed)."""
    while True:
        k = rng.getrandbits(256)
        if 1 <= k < CURVE_ORDER:
            break
    template = list(wif_of_scalar(k))
    assert len(template) == 52, "synthetic wif length"
    for slot in slots:
        template[slot:slot + 5] = list(TOKEN)
    template = "".join(template)
    k2 = scalar_of_template(template)
    if not 1 <= k2 < CURVE_ORDER:
        return None
    rebuilt = wif_of_scalar(k2)
    if len(rebuilt) != 52:
        return None
    diffs = [i for i in range(52) if rebuilt[i] != template[i]]
    return {
        "preserved": [1 if rebuilt[s:s + 5] == TOKEN else 0
                      for s in slots],
        "slot_chars": [[1 if rebuilt[s + j] == TOKEN[j] else 0
                        for j in range(5)] for s in slots],
        "diff_count": len(diffs),
        "diff_min_slot": min(diffs) if diffs else 52,
        "diff_in_first36": sum(1 for i in diffs if i < 36),
    }


def splice_family(label, n, slots, seed):
    rng = random.Random(seed)
    invalid = 0
    preserved = [0] * len(slots)
    slot_chars = [[0] * 5 for _ in slots]
    diff_total = 0
    diff_min_hist = Counter()
    diff_first36 = 0
    valid = 0
    for _ in range(n):
        trial = splice_trial(rng, slots)
        if trial is None:
            invalid += 1
            continue
        valid += 1
        for i in range(len(slots)):
            preserved[i] += trial["preserved"][i]
            for j in range(5):
                slot_chars[i][j] += trial["slot_chars"][i][j]
        diff_total += trial["diff_count"]
        diff_min_hist[trial["diff_min_slot"]] += 1
        diff_first36 += trial["diff_in_first36"]
    print("{} n={} valid={} invalid={} preserved={} "
          "diff_mean={:.3f} diff_in_first36_total={}".format(
              label, n, valid, invalid,
              ",".join(str(p) for p in preserved),
              diff_total / valid if valid else 0.0, diff_first36))
    for i, slot in enumerate(slots):
        print("{} slot={} char_preserved={}".format(
            label, slot, ",".join(str(c) for c in slot_chars[i])))
    early = sum(c for s, c in diff_min_hist.items() if s < 44)
    print("{} diff_min_slot_lt44={} diff_min_slot_ge44={}".format(
        label, early, valid - early))


def mask36_family():
    """36-char mask template (random filler) read as a scalar."""
    rng = random.Random(25736)
    anywhere = 0
    at_mask_slots = 0
    len52 = 0
    for _ in range(N_MASK36):
        template = [rng.choice(B58) for _ in range(36)]
        template[6:11] = list(TOKEN)
        template[31:36] = list(TOKEN)
        k = b58_decode("".join(template))
        assert 1 <= k < CURVE_ORDER, "36-char value is a scalar"
        wif = wif_of_scalar(k)
        if len(wif) == 52:
            len52 += 1
        if TOKEN in wif:
            anywhere += 1
        if wif[6:11] == TOKEN or wif[31:36] == TOKEN:
            at_mask_slots += 1
    print("mask36_as_scalar n={} wif_len52={} token_anywhere={} "
          "token_at_mask_slot={} expected_anywhere={:.4f}".format(
              N_MASK36, len52, anywhere, at_mask_slots,
              N_MASK36 * 48 * 58.0 ** -5))


def lag_repeats(digits):
    return sum(1 for lag in (1, 2, 3)
               for i in range(len(digits) - lag)
               if digits[i] == digits[i + lag])


def ban_stream(rng, n=525, forced=None):
    forced = forced or {}
    digits = []
    for i in range(n):
        if i in forced:
            digits.append(forced[i])
            continue
        banned = set(digits[-3:])
        for ahead in (1, 2, 3):
            if i + ahead in forced:
                banned.add(forced[i + ahead])
        choices = [d for d in range(10) if d not in banned]
        assert choices, "ban choices nonempty"
        digits.append(rng.choice(choices))
    return digits


def grid_families():
    rng = random.Random(257525)
    forced = dict(zip(EMBED_POS, EMBED_VAL))
    lag_zero = 0
    count904 = [0, 0, 0]
    for _ in range(N_GRID_CONSTRUCT):
        digits = ban_stream(rng, forced=forced)
        assert all(digits[p] == v for p, v in forced.items()), \
            "embedding present by construction"
        if lag_repeats(digits) == 0:
            lag_zero += 1
        counts = Counter(digits)
        for i, d in enumerate((9, 0, 4)):
            count904[i] += counts.get(d, 0)
    print("grid_construct n={} lag_zero={} count9_mean={:.2f} "
          "count0_mean={:.2f} count4_mean={:.2f}".format(
              N_GRID_CONSTRUCT, lag_zero,
              count904[0] / N_GRID_CONSTRUCT,
              count904[1] / N_GRID_CONSTRUCT,
              count904[2] / N_GRID_CONSTRUCT))

    # Selection after the fact: in an unforced ban stream, can slots
    # be chosen (in order) reading 9,0,4,9,0,4?  Greedy subsequence.
    selectable = 0
    min_avail_total = 0
    for _ in range(N_GRID_SELECT):
        digits = ban_stream(rng)
        counts = Counter(digits)
        min_avail_total += min(counts.get(d, 0) for d in (9, 0, 4))
        need = list(EMBED_VAL)
        for d in digits:
            if need and d == need[0]:
                need.pop(0)
        if not need:
            selectable += 1
    print("grid_select n={} subsequence_selectable={} "
          "min_digit_avail_mean={:.2f}".format(
              N_GRID_SELECT, selectable,
              min_avail_total / N_GRID_SELECT))


def real_grid():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows)
    text = "".join(rows)
    letters = [text[i] for i in range(0, 1050, 2)]
    digits = [int(text[i]) for i in range(1, 1050, 2)]
    assert len(letters) == 525 and len(digits) == 525
    cycle_breaks = sum(
        1 for i in range(524)
        if CYCLE[(CYCLE.index(letters[i]) + 1) % 26] != letters[i + 1])
    vw_adjacent = sum(1 for a, b in zip(letters, letters[1:])
                      if a == "V" and b == "W")
    dcounts = Counter(digits)
    need = list(EMBED_VAL)
    for d in digits:
        if need and d == need[0]:
            need.pop(0)
    print("real_grid cycle_breaks={} lag123_repeats={} "
          "V_slots={} W_slots={} VW_adjacent={} "
          "digit9={} digit0={} digit4={} "
          "digit_subsequence_904904_remaining={}".format(
              cycle_breaks, lag_repeats(digits),
              letters.count("V"), letters.count("W"), vw_adjacent,
              dcounts.get(9, 0), dcounts.get(0, 0),
              dcounts.get(4, 0), len(need)))


def main():
    assert GENERATED <= CAP, "cap"
    print("seat257 generated={} cap={} oracle_checked=0 hits=0".format(
        GENERATED, CAP))
    analytic()
    real_grid()
    splice_family("splice_mask_slots", N_MASK_SPLICE, [6, 31],
                  25720261212)
    splice_family("splice_late41", N_LATE_SPLICE, [41], 25741)
    splice_family("splice_suffix47", N_SUFFIX_SPLICE, [47], 25747)
    mask36_family()
    grid_families()
    print("seat257 done generated={} oracle_checked=0 hits=0".format(
        GENERATED))
    return 0


if __name__ == "__main__":
    sys.exit(main())
