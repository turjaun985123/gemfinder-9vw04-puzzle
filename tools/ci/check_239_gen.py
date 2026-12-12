"""Seat 239 (batch 24): letter-cycle order provenance.

Target cycle (public, agent 003): TUVWYZROBMJKHLXQNPACDEFGIS.
Question: is that permutation a keyboard order, a frequency order, a
keyword/keyed alphabet, a transposition/affine alphabet, a hash sort,
a first-appearance order, or the output of a seeded shuffle -- or does
its structure instead match a partial/manual construction (an
alphabetical block plus a scrambled block)?

Counts only: family names and integer counters are printed. No
permutation, seed value, candidate, scalar or key material is printed.
An exact provenance match is reported as exact_matches plus
first_exact_ordinal (the 0-based ordinal inside its deterministic
family generation order), from which the coordinator can reproduce it
privately. Exact match here is NOT a key hit; no oracle candidate is
constructed in this seat.

Hard cap: at most 20000 generated permutations in total, asserted.
Pure stdlib. Not run locally (workspace law: CI is the judge).
"""
import hashlib
import math
import os
import random
import sys
from collections import OrderedDict

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CAP = 20000

ROTATIONS = set(CYCLE[i:] + CYCLE[:i] for i in range(26))
REV = CYCLE[::-1]
REV_ROTATIONS = set(REV[i:] + REV[:i] for i in range(26))
T_ROT = ALPHA[19:] + ALPHA[:19]  # TUVWXYZABCDEFGHIJKLMNOPQRS


def rotate_to_t(order):
    i = order.index("T")
    return order[i:] + order[:i]


def succ_adj(order, cyclic=True):
    """Count adjacent pairs (x, next-letter-after-x), wrap Z->A."""
    n = 26 if cyclic else 25
    total = 0
    for i in range(n):
        a = order[i]
        b = order[(i + 1) % 26]
        if (ord(a) - 64) % 26 == ord(b) - 65:
            total += 1
    return total


def longest_run(order):
    """Longest linear run of +1 alphabetical steps, in letters."""
    best = 1
    cur = 1
    for i in range(25):
        if (ord(order[i]) - 64) % 26 == ord(order[i + 1]) - 65:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 1
    return best


def lis_len(order):
    """Longest subsequence increasing in T-rotation alphabetical value."""
    vals = [(ord(c) - 65 - 19) % 26 for c in order]
    best = [1] * 26
    for i in range(26):
        for j in range(i):
            if vals[j] < vals[i] and best[j] + 1 > best[i]:
                best[i] = best[j] + 1
    return max(best)


def pos_matches(order):
    return sum(1 for a, b in zip(order, CYCLE) if a == b)


OBS_SUCC = succ_adj(CYCLE, cyclic=True)
OBS_SUCC_LIN = succ_adj(CYCLE, cyclic=False)
OBS_RUN = longest_run(CYCLE)
OBS_LIS = lis_len(CYCLE)
OBS_POS_ROT = sum(1 for a, b in zip(CYCLE, T_ROT) if a == b)

TOTAL = [0]
EXACT_TOTAL = [0]


def check_perm(order):
    assert len(order) == 26 and sorted(order) == list(ALPHA), "perm"


def run_deterministic(name, orders):
    """orders: iterable of permutations; deduped inside the family."""
    seen = set()
    generated = 0
    exact = 0
    rotation_exact = 0
    reverse_exact = 0
    first_exact = -1
    max_pos = 0
    pos_ge6 = 0
    max_succ = 0
    for order in orders:
        check_perm(order)
        if order in seen:
            continue
        seen.add(order)
        if order == CYCLE:
            exact += 1
            if first_exact < 0:
                first_exact = generated
        if order in ROTATIONS:
            rotation_exact += 1
        if order in REV_ROTATIONS:
            reverse_exact += 1
        p = pos_matches(order)
        if p > max_pos:
            max_pos = p
        if p >= 6:
            pos_ge6 += 1
        s = succ_adj(order)
        if s > max_succ:
            max_succ = s
        generated += 1
    TOTAL[0] += generated
    EXACT_TOTAL[0] += exact
    print("family={} kind=det generated={} exact={} rotation_exact={} "
          "reverse_exact={} first_exact_ordinal={} max_pos={} "
          "pos_ge6={} max_succ={}".format(
              name, generated, exact, rotation_exact, reverse_exact,
              first_exact, max_pos, pos_ge6, max_succ))


def run_trials(name, trials):
    """trials: iterable of permutations from a seed scan or simulation."""
    generated = 0
    exact = 0
    rotation_exact = 0
    first_exact = -1
    max_pos = 0
    pos_ge8 = 0
    pos_rot_ge10 = 0
    succ_sum = 0
    max_succ = 0
    ge_succ = 0
    ge_lis = 0
    ge_both = 0
    ge_run = 0
    for order in trials:
        check_perm(order)
        if order == CYCLE:
            exact += 1
            if first_exact < 0:
                first_exact = generated
        if order in ROTATIONS:
            rotation_exact += 1
        p = pos_matches(order)
        if p > max_pos:
            max_pos = p
        if p >= 8:
            pos_ge8 += 1
        if sum(1 for a, b in zip(order, T_ROT) if a == b) >= 10:
            pos_rot_ge10 += 1
        s = succ_adj(order)
        succ_sum += s
        if s > max_succ:
            max_succ = s
        li = lis_len(order)
        if s >= OBS_SUCC:
            ge_succ += 1
        if li >= OBS_LIS:
            ge_lis += 1
        if s >= OBS_SUCC and li >= OBS_LIS:
            ge_both += 1
        if longest_run(order) >= OBS_RUN:
            ge_run += 1
        generated += 1
    TOTAL[0] += generated
    EXACT_TOTAL[0] += exact
    mean_x1000 = (succ_sum * 1000 // generated) if generated else 0
    print("family={} kind=trial generated={} exact={} "
          "rotation_exact={} first_exact_ordinal={} max_pos={} "
          "pos_ge8={} pos_rot_ge10={} mean_succ_x1000={} "
          "max_succ={} ge_succ={} ge_lis={} ge_both={} "
          "ge_run={}".format(
              name, generated, exact, rotation_exact, first_exact,
              max_pos, pos_ge8, pos_rot_ge10, mean_x1000, max_succ,
              ge_succ, ge_lis, ge_both, ge_run))


def variants(order):
    """As-is, reversed, rotated to T, reversed-then-rotated to T."""
    return [order, order[::-1], rotate_to_t(order),
            rotate_to_t(order[::-1])]


def complete(partial):
    """Append missing alphabet letters, in alphabetical order."""
    rest = [c for c in ALPHA if c not in partial]
    return partial + "".join(rest)


# --- deterministic provenance families ---------------------------------

LAYOUTS = OrderedDict([
    ("qwerty", ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]),
    ("qwertz", ["QWERTZUIOP", "ASDFGHJKL", "YXCVBNM"]),
    ("azerty", ["AZERTYUIOP", "QSDFGHJKLM", "WXCVBN"]),
    ("dvorak", ["PYFGCRL", "AOEUIDHTNS", "QJKXBMWVZ"]),
    ("colemak", ["QWFPGJLUY", "ARSTDHNEIO", "ZXCVBKM"]),
    ("alpha_rows", ["ABCDEFGHIJ", "KLMNOPQRS", "TUVWXYZ"]),
])


def keyboard_orders():
    for rows in LAYOUTS.values():
        row_major = "".join(rows)
        col_major = "".join(
            rows[r][c]
            for c in range(max(len(r) for r in rows))
            for r in range(len(rows)) if c < len(rows[r]))
        snake = "".join(
            row if i % 2 == 0 else row[::-1]
            for i, row in enumerate(rows))
        for base in (row_major, col_major, snake):
            for v in variants(base):
                yield v
    # Phone keypad (T9): keys 2..9, and the same rotated to key 8 (TUV).
    keypad = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for v in variants(keypad):
        yield v
    yield rotate_to_t(keypad)


FREQ_ORDERS = [
    "ETAOINSHRDLUCMFWYPVBGKQJXZ",
    "ETAONRISHDLFCMUGYPWBVKJXZQ",
]

SCRABBLE = {}
for letters, score in [("AEIOULNRST", 1), ("DG", 2), ("BCMP", 3),
                       ("FHVWY", 4), ("K", 5), ("JX", 8), ("QZ", 10)]:
    for c in letters:
        SCRABBLE[c] = score

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
}

NATO = {
    "A": "ALFA", "B": "BRAVO", "C": "CHARLIE", "D": "DELTA",
    "E": "ECHO", "F": "FOXTROT", "G": "GOLF", "H": "HOTEL",
    "I": "INDIA", "J": "JULIETT", "K": "KILO", "L": "LIMA",
    "M": "MIKE", "N": "NOVEMBER", "O": "OSCAR", "P": "PAPA",
    "Q": "QUEBEC", "R": "ROMEO", "S": "SIERRA", "T": "TANGO",
    "U": "UNIFORM", "V": "VICTOR", "W": "WHISKEY", "X": "XRAY",
    "Y": "YANKEE", "Z": "ZULU",
}

NAMES = {
    "A": "A", "B": "BEE", "C": "CEE", "D": "DEE", "E": "E", "F": "EF",
    "G": "GEE", "H": "AITCH", "I": "I", "J": "JAY", "K": "KAY",
    "L": "EL", "M": "EM", "N": "EN", "O": "O", "P": "PEE",
    "Q": "CUE", "R": "AR", "S": "ESS", "T": "TEE", "U": "YOU",
    "V": "VEE", "W": "DOUBLEYOU", "X": "EX", "Y": "WHY", "Z": "ZEE",
}

# Single-letter chemical element symbols, by atomic number.
ELEMENT_Z = {"H": 1, "B": 5, "C": 6, "N": 7, "O": 8, "F": 9, "P": 15,
             "S": 16, "K": 19, "V": 23, "Y": 39, "U": 92, "W": 74,
             "I": 53}

KEYPAD_DIGIT = {}
for digit, letters in [(2, "ABC"), (3, "DEF"), (4, "GHI"), (5, "JKL"),
                       (6, "MNO"), (7, "PQRS"), (8, "TUV"),
                       (9, "WXYZ")]:
    for c in letters:
        KEYPAD_DIGIT[c] = digit


def table_orders():
    bases = list(FREQ_ORDERS)
    bases.append("".join(sorted(ALPHA, key=lambda c: (SCRABBLE[c], c))))
    bases.append("".join(sorted(ALPHA, key=lambda c: (-SCRABBLE[c], c))))
    bases.append("".join(sorted(
        ALPHA, key=lambda c: (len(MORSE[c]), MORSE[c], c))))
    bases.append("".join(sorted(
        ALPHA, key=lambda c: (len(NATO[c]), NATO[c]))))
    bases.append("".join(sorted(
        ALPHA, key=lambda c: (len(NAMES[c]), NAMES[c]))))
    bases.append("".join(sorted(
        ALPHA, key=lambda c: (ELEMENT_Z.get(c, 999), c))))
    bases.append("".join(sorted(
        ALPHA, key=lambda c: (KEYPAD_DIGIT[c], c))))
    for base in bases:
        for v in variants(base):
            yield v


KEYWORDS = ["GEMFINDER", "GEMFINDEROFX", "BITCOIN", "RAINBOW",
            "RAINBOWTABLE", "SHANKS", "DANIELSHANKS", "BRIAN",
            "MIRROR", "BINGO", "PUZZLE", "PRIVATEKEY", "SATOSHI",
            "NAKAMOTO", "BLOCKCHAIN", "WALLET", "SECRET", "TODAY",
            "SPECIAL", "KEY"]


def uniq(word):
    out = []
    for c in word:
        if c in ALPHA and c not in out:
            out.append(c)
    return "".join(out)


def keyword_orders():
    for kw in KEYWORDS:
        head = uniq(kw)
        rest = [c for c in ALPHA if c not in head]
        bases = [head + "".join(rest),
                 "".join(rest) + head,
                 head + "".join(rest[::-1]),
                 "".join(rest[::-1]) + head]
        for base in bases:
            yield base
            yield rotate_to_t(base)


def hash_orders():
    words = ["GEMFINDER", "GEMFINDEROFX", "BITCOIN", "RAINBOW",
             "SHANKS", "BRIAN", "MIRROR", "PUZZLE", "9VW04", ""]
    for kw in words:
        for algo in ("md5", "sha1", "sha256"):
            for swap in (False, True):
                def keyfn(c, kw=kw, algo=algo, swap=swap):
                    text = (c + kw) if swap else (kw + c)
                    h = hashlib.new(algo)
                    h.update(text.encode("ascii"))
                    return h.hexdigest()
                base = "".join(sorted(ALPHA, key=keyfn))
                yield base
                yield rotate_to_t(base)


def transposition_orders():
    for width in range(2, 14):
        for source in (ALPHA, ALPHA[::-1], T_ROT):
            rows = [source[i:i + width]
                    for i in range(0, 26, width)]
            col = "".join(
                rows[r][c]
                for c in range(width)
                for r in range(len(rows)) if c < len(rows[r]))
            snake_rows = [row if i % 2 == 0 else row[::-1]
                          for i, row in enumerate(rows)]
            snake = "".join(
                snake_rows[r][c]
                for c in range(width)
                for r in range(len(snake_rows))
                if c < len(snake_rows[r]))
            for base in (col, snake):
                yield base
                yield rotate_to_t(base)


def affine_orders():
    for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25):
        for b in range(26):
            yield "".join(ALPHA[(a * i + b) % 26] for i in range(26))


TEXTS = [
    "Today I wanted to do something special Ive been in Bitcoin for "
    "many years now And Ive loved it I want to have you all the "
    "chance to win bitcoin best of luck to you all Everything for "
    "the private key can be found within this message Address "
    "showing proof of funds",
    "I love Bitcoin I hope you enjoy my puzzle",
    "GemfinderOfX",
    "Every word is a clue sometimes you just need to look in the "
    "mirror",
    "I dont really like rainbows rainbow table my friend",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
]


def first_appearance_orders():
    for text in TEXTS:
        seen = []
        for c in text.upper():
            if c in ALPHA and c not in seen:
                seen.append(c)
        base = complete("".join(seen))
        for v in variants(base):
            yield v
    # Charset orders, completed with the missing letters.
    charsets = [
        "QPZRYXGFTVDWSJNKHCEMUAL",        # bech32 letters, in order
        "ABCDEFGHJKLMNPQRSTUVWXYZ",       # base58 uppercase (no I, O)
        "ABCDEFGHJKLMNPQRSTUVWXYZIO",
        "IOABCDEFGHJKLMNPQRSTUVWXYZ",
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",     # base32 letters
    ]
    for cs in charsets:
        base = complete(uniq(cs))
        for v in variants(base):
            yield v


# --- seeded shuffle scans (Python random only; JS/numpy are seats
# --- 232/233 territory and are NOT covered here) -----------------------

def seed_shuffle(start, lo, hi):
    for seed in range(lo, hi):
        letters = list(start)
        random.Random(seed).shuffle(letters)
        yield "".join(letters)


def seed_sample(lo, hi):
    for seed in range(lo, hi):
        yield "".join(random.Random(seed).sample(list(ALPHA), 26))


def seed_hash_sort(lo, hi):
    for seed in range(lo, hi):
        def keyfn(c, seed=seed):
            h = hashlib.md5()
            h.update((str(seed) + c).encode("ascii"))
            return h.hexdigest()
        yield "".join(sorted(ALPHA, key=keyfn))


def date_seed_shuffle():
    seeds = [20241200 + d for d in range(1, 32)]
    seeds += [20241221, 21122024, 12212024, 202412210405, 904, 9,
              2024, 1221, 2121]
    for seed in seeds:
        letters = list(ALPHA)
        random.Random(seed).shuffle(letters)
        yield "".join(letters)


# --- construction simulations ------------------------------------------
# Each family: 400 trials from one seeded stream (base seed named in
# the family ordinal), starting from the T-rotation of the alphabet
# unless stated. Metrics are compared with the observed cycle metrics.

TRIALS = 400


def sim_uniform(rng, n):
    for _ in range(n):
        letters = list(ALPHA)
        rng.shuffle(letters)
        yield "".join(letters)


def sim_k_swaps(rng, n, k):
    for _ in range(n):
        letters = list(T_ROT)
        for _ in range(k):
            i = rng.randrange(26)
            j = rng.randrange(26)
            letters[i], letters[j] = letters[j], letters[i]
        yield "".join(letters)


def sim_early_fy(rng, n, m):
    for _ in range(n):
        letters = list(T_ROT)
        for i in range(m):
            j = rng.randrange(i, 26)
            letters[i], letters[j] = letters[j], letters[i]
        yield "".join(letters)


def sim_bucket(rng, n, buckets):
    for _ in range(n):
        letters = list(T_ROT)
        keys = [rng.randrange(buckets) for _ in range(26)]
        order = sorted(range(26), key=lambda i: keys[i])
        yield "".join(letters[i] for i in order)


def sim_riffle(rng, n, rounds):
    for _ in range(n):
        letters = list(T_ROT)
        for _ in range(rounds):
            cut = rng.randint(8, 18)
            left = letters[:cut]
            right = letters[cut:]
            merged = []
            while left and right:
                if rng.random() < len(left) / (len(left) + len(right)):
                    merged.append(left.pop(0))
                else:
                    merged.append(right.pop(0))
            merged.extend(left)
            merged.extend(right)
            letters = merged
        yield "".join(letters)


def sim_remove_block(rng, n, r, shuffle_block):
    """Remove r random letters; reinsert them as one block elsewhere.

    The remaining 26-r letters stay in alphabetical (T-rotation) order
    as one contiguous segment -- the observed cycle's shape.
    """
    for _ in range(n):
        letters = list(T_ROT)
        idx = sorted(rng.sample(range(26), r))
        block = [letters[i] for i in idx]
        rest = [letters[i] for i in range(26) if i not in idx]
        if shuffle_block:
            rng.shuffle(block)
        at = rng.randrange(len(rest) + 1)
        yield "".join(rest[:at] + block + rest[at:])


def sim_subset_in_place(rng, n, r):
    """Shuffle r random letters among their own slots; rest fixed."""
    for _ in range(n):
        letters = list(T_ROT)
        idx = sorted(rng.sample(range(26), r))
        block = [letters[i] for i in idx]
        rng.shuffle(block)
        for pos, i in enumerate(idx):
            letters[i] = block[pos]
        yield "".join(letters)


def sim_naive(rng, n):
    for _ in range(n):
        letters = list(T_ROT)
        for i in range(26):
            j = rng.randrange(26)
            letters[i], letters[j] = letters[j], letters[i]
        yield "".join(letters)


def sim_markov(rng, n, succ_weight):
    """Draw without replacement, favouring the alphabetical successor
    of the previous letter (human/manual generation flavour)."""
    for _ in range(n):
        remaining = list(ALPHA)
        out = ["T"]
        remaining.remove("T")
        while remaining:
            nxt = ALPHA[(ord(out[-1]) - 64) % 26]
            total = 0.0
            weights = []
            for c in remaining:
                w = succ_weight if c == nxt else 1.0
                weights.append(w)
                total += w
            pick = rng.random() * total
            acc = 0.0
            chosen = remaining[-1]
            for c, w in zip(remaining, weights):
                acc += w
                if pick < acc:
                    chosen = c
                    break
            out.append(chosen)
            remaining.remove(chosen)
        yield "".join(out)


def exact_succ_tail():
    """Exact count of linear permutations of 26 with at least
    OBS_SUCC_LIN successor adjacencies (inclusion-exclusion over the
    25 alphabetical bonds). Printed as counts; no float needed."""
    total = math.factorial(26)
    tail = 0
    for k in range(OBS_SUCC_LIN, 26):
        exact_k = 0
        for j in range(0, 26 - k):
            term = (math.comb(25 - k, j) *
                    math.factorial(26 - k - j))
            if j % 2 == 0:
                exact_k += term
            else:
                exact_k -= term
        tail += math.comb(25, k) * exact_k
    return tail, total


def verify_grid():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    letters = []
    with open(path, "r") as fh:
        for line in fh:
            row = line.strip()
            if not row:
                continue
            assert len(row) == 50, "grid row width"
            letters.extend(row[0::2])
    assert len(letters) == 525, "grid letter count"
    for i, c in enumerate(letters):
        assert c == CYCLE[i % 26], "grid letter cycle"
    return len(letters)


def main():
    grid_letters = verify_grid()
    assert sorted(CYCLE) == list(ALPHA), "cycle is a permutation"
    print("observed grid_letters={} succ_cyclic={} succ_linear={} "
          "longest_run={} lis={} pos_vs_T_rotation={}".format(
              grid_letters, OBS_SUCC, OBS_SUCC_LIN, OBS_RUN, OBS_LIS,
              OBS_POS_ROT))
    tail, total = exact_succ_tail()
    print("uniform_null succ_linear_ge_observed_count={} "
          "permutations_total={}".format(tail, total))

    run_deterministic("keyboard_layouts", keyboard_orders())
    run_deterministic("frequency_scrabble_morse_tables", table_orders())
    run_deterministic("keyword_keyed_alphabets", keyword_orders())
    run_deterministic("hash_sort_keyword", hash_orders())
    run_deterministic("transposition_rectangles",
                      transposition_orders())
    run_deterministic("affine_alphabets", affine_orders())
    run_deterministic("first_appearance_and_charsets",
                      first_appearance_orders())

    run_trials("py_shuffle_alpha_seeds_0_3999",
               seed_shuffle(ALPHA, 0, 4000))
    run_trials("py_shuffle_Trot_seeds_0_999",
               seed_shuffle(T_ROT, 0, 1000))
    run_trials("py_sample_alpha_seeds_0_999", seed_sample(0, 1000))
    run_trials("hash_seed_sort_0_999", seed_hash_sort(0, 1000))
    run_trials("py_shuffle_date_seeds", date_seed_shuffle())

    sims = [
        ("sim_uniform_shuffle", lambda rng: sim_uniform(rng, 2000)),
        ("sim_k_swaps_2", lambda rng: sim_k_swaps(rng, TRIALS, 2)),
        ("sim_k_swaps_4", lambda rng: sim_k_swaps(rng, TRIALS, 4)),
        ("sim_k_swaps_6", lambda rng: sim_k_swaps(rng, TRIALS, 6)),
        ("sim_k_swaps_8", lambda rng: sim_k_swaps(rng, TRIALS, 8)),
        ("sim_k_swaps_10", lambda rng: sim_k_swaps(rng, TRIALS, 10)),
        ("sim_early_fy_5", lambda rng: sim_early_fy(rng, TRIALS, 5)),
        ("sim_early_fy_10", lambda rng: sim_early_fy(rng, TRIALS, 10)),
        ("sim_early_fy_15", lambda rng: sim_early_fy(rng, TRIALS, 15)),
        ("sim_bucket_2", lambda rng: sim_bucket(rng, TRIALS, 2)),
        ("sim_bucket_3", lambda rng: sim_bucket(rng, TRIALS, 3)),
        ("sim_bucket_4", lambda rng: sim_bucket(rng, TRIALS, 4)),
        ("sim_riffle_1", lambda rng: sim_riffle(rng, TRIALS, 1)),
        ("sim_riffle_2", lambda rng: sim_riffle(rng, TRIALS, 2)),
        ("sim_riffle_3", lambda rng: sim_riffle(rng, TRIALS, 3)),
        ("sim_remove_block_12_shuffled",
         lambda rng: sim_remove_block(rng, TRIALS, 12, True)),
        ("sim_remove_block_12_ordered",
         lambda rng: sim_remove_block(rng, TRIALS, 12, False)),
        ("sim_remove_block_6_shuffled",
         lambda rng: sim_remove_block(rng, TRIALS, 6, True)),
        ("sim_subset_in_place_12",
         lambda rng: sim_subset_in_place(rng, TRIALS, 12)),
        ("sim_naive_shuffle", lambda rng: sim_naive(rng, TRIALS)),
        ("sim_markov_succ_w5", lambda rng: sim_markov(rng, TRIALS, 5.0)),
        ("sim_markov_succ_w20",
         lambda rng: sim_markov(rng, TRIALS, 20.0)),
    ]
    for idx, (name, gen) in enumerate(sims):
        rng = random.Random(239000 + idx)
        run_trials(name, gen(rng))

    assert TOTAL[0] <= CAP, "cap exceeded"
    print("total generated={} cap={} exact_total={} truncated=0".format(
        TOTAL[0], CAP, EXACT_TOTAL[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
