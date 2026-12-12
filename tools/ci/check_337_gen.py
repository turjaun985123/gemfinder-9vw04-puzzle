"""Seat 337 (batch 34): letter-cycle two-block source-order fingerprint.

Question: what tool/text class produces a 14-letter alphabetical block
plus a 12-letter scrambled block, looped as a period-26 stream over
525 pairs starting at T -- spreadsheet fill, script loop, or copied
text? This script prices construction *shapes* only. It constructs no
key candidate, checks no oracle, prints family names and integer
counts only, and never prints a generated permutation.

Controls are mandatory and included: uniform shuffle (the null shape),
first-appearance in random text (copied-text control, uniform by
symmetry), and shuffles of the observed scrambled set (control for
the post-hoc -3 step statistic, priced both as minus3_ge4 and as
max_step_ge4 over every directed step value -- the multiplicity
correction for noticing -3 after the fact).

Hard cap: at most 20,000 generated constructions in total, asserted
(planned 18,716). Pure stdlib. Not run locally (workspace law: CI is
the judge); all numbers are pending the coordinator's CI run.
"""
import os
import random
from collections import Counter

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
ALPHA_BLOCK = "ACDEFGISTUVWYZ"
SCRAMBLED = "ROBMJKHLXQNP"
CAP = 20000
generated = 0


def count(n=1):
    global generated
    generated += n
    assert generated <= CAP, "cap exceeded"


def rotate_to(order, ch):
    i = order.index(ch)
    return order[i:] + order[:i]


def succ_linear(order):
    return sum(1 for a, b in zip(order, order[1:])
               if (ord(a) - 64) % 26 == ord(b) - 65)


def lis_len(order):
    vals = [(ord(c) - 65 - 19) % 26 for c in order]  # T-rotation values
    best = [1] * len(vals)
    for i in range(len(vals)):
        for j in range(i):
            if vals[j] < vals[i] and best[j] + 1 > best[i]:
                best[i] = best[j] + 1
    return max(best)


def two_block14(order):
    """A-rotation is a sorted 14-prefix plus its 12-letter complement."""
    a = rotate_to(order, "A")
    return a[:14] == "".join(sorted(a[:14])) and \
        sorted(a[14:]) == sorted(set(ALPHA) - set(a[:14]))


def step_counts(block):
    return Counter((ord(b) - ord(a)) % 26
                   for a, b in zip(block, block[1:]))


def inversions(block):
    return sum(1 for i in range(len(block)) for j in range(i + 1, len(block))
               if block[i] > block[j])


def metrics(order):
    """Shape metrics on the T-rotated presentation, as in the grid."""
    o = rotate_to(order, "T")
    a = rotate_to(order, "A")
    return {
        "succ_ge9": succ_linear(o) >= 9,
        "lis_ge14": lis_len(o) >= 14,
        "both": succ_linear(o) >= 9 and lis_len(o) >= 14,
        "two_block14": two_block14(o),
        "pos_le5": sum(1 for x, y in zip(o, rotate_to(ALPHA, "T"))
                       if x == y) <= 5,
        "suffix_minus3_ge4": step_counts(a[14:])[23] >= 4,
        "exact": o == CYCLE,
    }


def run_family(name, make, trials, rng):
    keys = ["succ_ge9", "lis_ge14", "both", "two_block14", "pos_le5",
            "suffix_minus3_ge4", "exact"]
    tally = Counter()
    for _ in range(trials):
        count()
        m = metrics(make(rng))
        for k in keys:
            tally[k] += m[k]
    print("family=%s trials=%d %s" % (
        name, trials, " ".join("%s=%d" % (k, tally[k]) for k in keys)))


def main():
    # --- assert the observed structure from the public grid data ---
    here = os.path.dirname(os.path.abspath(__file__))
    grid_path = os.path.join(here, "..", "..", "data", "grid.txt")
    with open(grid_path) as fh:
        text = "".join(fh.read().split())
    letters = "".join(c for c in text if c.isalpha())
    assert len(letters) == 525, "grid letter count"
    assert all(letters[i] == CYCLE[i % 26] for i in range(525)), "period"
    assert rotate_to(CYCLE, "A") == ALPHA_BLOCK + SCRAMBLED, "two blocks"
    assert succ_linear(CYCLE) == 9, "observed successor adjacencies"
    assert lis_len(CYCLE) == 14, "observed LIS"
    assert step_counts(SCRAMBLED)[23] == 4, "observed -3 steps"
    assert inversions(SCRAMBLED) == 28, "observed inversions"
    print("observed letters=525 period=26 succ_linear=9 lis=14 "
          "minus3=4 inversions=28")

    rng = random.Random(337)

    def uniform(r):
        o = list(ALPHA)
        r.shuffle(o)
        return "".join(o)

    def bucket3(r):
        # Spreadsheet stable sort by a coarse rounded-RAND() helper.
        return "".join(sorted(ALPHA, key=lambda c: r.randrange(3)))

    def remove12_shuffle_append(r):
        skip = r.sample(ALPHA, 12)
        kept = [c for c in ALPHA if c not in skip]
        r.shuffle(skip)
        return "".join(kept + skip)

    def missed_scan_append_sorted(r):
        skip = r.sample(ALPHA, 12)
        kept = [c for c in ALPHA if c not in skip]
        return "".join(kept + sorted(skip))

    def subset_in_place12(r):
        o = list(ALPHA)
        slots = sorted(r.sample(range(26), 12))
        vals = [o[i] for i in slots]
        r.shuffle(vals)
        for i, v in zip(slots, vals):
            o[i] = v
        return "".join(o)

    def chunk_text_proxy(r):
        # Human/AI/copied-text proxy: alphabet chunks kept internally
        # ordered, chunks reordered. A proxy shape, not a measured
        # base rate for any named tool.
        chunks, i = [], 0
        while i < 26:
            n = min(r.choice([2, 3, 3, 4, 5]), 26 - i)
            chunks.append(ALPHA[i:i + n])
            i += n
        r.shuffle(chunks)
        return "".join(chunks)

    def first_appearance_random_text(r):
        seen = []
        for _ in range(300):
            c = r.choice(ALPHA)
            if c not in seen:
                seen.append(c)
        return "".join(seen + [c for c in ALPHA if c not in seen])

    for name, make in [
            ("uniform_shuffle_control", uniform),
            ("spreadsheet_sort_rounded_bucket3", bucket3),
            ("script_remove12_shuffle_append", remove12_shuffle_append),
            ("missed_scan_append_sorted12", missed_scan_append_sorted),
            ("script_subset_in_place12", subset_in_place12),
            ("chunk_text_proxy", chunk_text_proxy),
            ("first_appearance_random_text_control",
             first_appearance_random_text)]:
        run_family(name, make, 2000, rng)

    # --- scrambled-order control: price -3 with multiplicity ---
    tally = Counter()
    trials = 4000
    for _ in range(trials):
        count()
        block = list(SCRAMBLED)
        rng.shuffle(block)
        block = "".join(block)
        sc = step_counts(block)
        tally["minus3_ge4"] += sc[23] >= 4
        tally["max_step_ge4"] += max(sc.values()) >= 4
        tally["inversions_le28"] += inversions(block) <= 28
        tally["succ_ge1"] += succ_linear(block) >= 1
        tally["exact"] += block == SCRAMBLED
    print("family=scrambled_order_shuffle_control trials=%d %s" % (
        trials, " ".join("%s=%d" % (k, tally[k]) for k in
                         ["minus3_ge4", "max_step_ge4", "inversions_le28",
                          "succ_ge1", "exact"])))

    # --- deterministic source shapes, exact-match only ---
    # Spreadsheet fill-series / CHAR-MOD rotations of the alphabet.
    exact = 0
    for i in range(26):
        count()
        exact += (ALPHA[i:] + ALPHA[:i]) == CYCLE
    print("family=fill_series_rotations trials=26 exact=%d" % exact)

    # Column transpositions of the sorted scrambled set.
    s = "".join(sorted(SCRAMBLED))
    exact = 0
    trials = 0
    for width in range(2, 7):
        rows = [s[i:i + width] for i in range(0, 12, width)]
        cols = ["".join(row[c] for row in rows if c < len(row))
                for c in range(width)]
        snake = [col if c % 2 == 0 else col[::-1]
                 for c, col in enumerate(cols)]
        for cand in ("".join(cols), "".join(snake)):
            for variant in (cand, cand[::-1]):
                count()
                trials += 1
                exact += variant == SCRAMBLED
    print("family=scrambled_transpositions trials=%d exact=%d"
          % (trials, exact))

    # Arithmetic-progression (constant-step) generation of the block.
    exact = 0
    trials = 0
    for start in range(26):
        for step in range(1, 26):
            count()
            trials += 1
            cand = "".join(ALPHA[(start + k * step) % 26]
                           for k in range(12))
            exact += cand == SCRAMBLED
    print("family=scrambled_arithmetic_progressions trials=%d exact=%d"
          % (trials, exact))

    print("generated_total=%d cap=%d oracle_checked=0 hits=0"
          % (generated, CAP))
    assert generated <= CAP


if __name__ == "__main__":
    main()
