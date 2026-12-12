"""Seat 246 (batch 25): grid size / crop retro -- is 21x25=525 design?

Question: do the arithmetic relations among 21 rows, 25 pairs/row,
525 pairs, 1050 chars, WIF length 52, mask length 36, cycle 26,
20 grey (O) pairs and the token positions in the 36-char mask show
author design intent, or are they coincidence / derived artefacts?

Method (counts only, no oracle candidate is constructed or checked):
  1. Verify the grid facts from data/grid.txt (dims, letter cycle,
     per-letter counts, grey=O count) and the mask token positions.
  2. Exact-template score: how many post-hoc templates written around
     the actual (21,25) it satisfies. Reported ONLY to show why this
     number is not evidence (templates were selected from the actual).
  3. Schema score (the fair control): a fixed pool of relation
     schemas (expr in a fixed set of external puzzle constants).
     The same pool is scored on control grids from several
     author-choice models; the actual score is priced by its
     percentile in each control distribution. A control grid gets
     credit for satisfying a schema with ANY allowed constant, which
     prices the multiplicity of constants we could have noticed.
  4. Equivalence collapse: with W=25 fixed, enumerate R and show
     which R values satisfy each core relation (525%52=5, 525%26=5,
     grey=20, R=21 date). With R=21 fixed, enumerate W likewise.
     This tests whether the "bundle of relations" is many facts or
     one fact restated.
  5. Density controls: proportion of pair-counts N in ranges that
     satisfy each core relation, and joint counts over factorable
     grids; crop model: visible R uniform, W=25.

Hard cap: at most 20000 enumerated control grids in total, asserted.
Pure stdlib. Not run locally (workspace law: CI is the judge).
Output: counts / permilles only. No candidate, scalar or key material.
"""
import os
from collections import Counter

CAP = 20000
GENERATED = [0]

# External puzzle constants (provenance in agent-246.md): token digit
# 4, token length 5, mask leading stars 6, 2x token length 10,
# between-token stars 20, post day-of-month 21, token offset 25,
# letter cycle 26, second token start 31, mask length 36,
# chars/row if round 50, WIF length 52.
CONSTANTS = {4, 5, 6, 10, 20, 21, 25, 26, 31, 36, 50, 52}
MASK = "******9vw04********************9vw04"
TOKEN = "9vw04"
O_CYCLE_POS = 7  # O is index 7 in TUVWYZROBMJKHLXQNPACDEFGIS


def grey_count(n_pairs):
    """O pairs among first n_pairs, O at cycle positions 7,33,..."""
    if n_pairs <= O_CYCLE_POS:
        return 0
    return (n_pairs - 1 - O_CYCLE_POS) // 26 + 1


def verify_grid():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..")
    with open(os.path.join(root, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "rows"
    assert all(len(r) == 50 for r in rows), "cols"
    chars = "".join(rows)
    assert len(chars) == 1050, "chars"
    letters = chars[0::2]
    digits = chars[1::2]
    assert len(letters) == 525 and len(digits) == 525, "pairs"
    assert letters.isalpha() and letters.isupper(), "letters"
    assert digits.isdigit(), "digits"
    cycle = letters[:26]
    assert cycle == "TUVWYZROBMJKHLXQNPACDEFGIS", "cycle"
    assert all(letters[i] == cycle[i % 26] for i in range(525)), "order"
    counts = Counter(letters)
    assert counts["O"] == 20, "grey O count"
    assert counts["M"] == 20 and counts["N"] == 20, "M N counts"
    assert counts["G"] == 20, "G count"
    assert sorted(counts.values()) == [20] * 21 + [21] * 5, "letter counts"
    assert grey_count(525) == 20, "grey formula"
    # Mask token positions.
    assert len(MASK) == 36, "mask len"
    first = MASK.index(TOKEN)
    second = MASK.index(TOKEN, first + 1)
    assert (first, second) == (6, 31), "token starts"
    assert second - first == 25, "token offset"
    assert second - (first + len(TOKEN)) == 20, "between stars"
    print("grid_verified rows=21 cols=50 pairs=525 chars=1050 "
          "grey_O=20 token_starts=6,31 offset=25 between=20")


def exact_templates(r, w):
    """Templates written around the actual grid. Selection-biased by
    construction; printed only as the invalid-evidence contrast."""
    n = r * w
    chars = 2 * n
    g = grey_count(n)
    return [
        n % 52 == 5, n % 26 == 5, chars % 52 == 10, chars % 26 == 10,
        n % 36 == 21, chars % 36 == 6, w == 25, w == 26 - 1,
        r == 21, g == 20, n // 52 == 10, n // 26 == 20,
        n % 5 == 0, n % 7 == 0, n % 15 == 0, chars % 50 == 0,
        w - r == 4, 2 * w + 2 == 52, 2 * r + 10 == 52, r - 1 == 20,
    ]


def schema_score(r, w):
    """Fixed schema pool; credit if expr hits ANY external constant.
    Same pool for actual and every control grid."""
    n = r * w
    chars = 2 * n
    g = grey_count(n)
    c = CONSTANTS
    schemas = [
        n % 52 in c, n % 26 in c, chars % 52 in c, chars % 26 in c,
        n % 36 in c, chars % 36 in c, w in c, r in c, g in c,
        n // 52 in c, n // 26 in c, chars // 52 in c,
        abs(w - r) in c, r + w in c, 2 * w in c, 2 * r in c,
        any(n % d == 0 for d in c if d > 1),
        any(chars % d == 0 for d in c if d > 1),
        (w + 1) in c or (w - 1) in c, (r + 1) in c or (r - 1) in c,
        n % 10 in c, chars % 100 in c, n % 100 in c,
        (52 - 2 * w) in c, (52 - 2 * r) in c, (36 - r) in c,
        (36 - w) in c, g * 2 in c, n // 36 in c, chars // 36 in c,
    ]
    return sum(schemas), len(schemas)


def price_model(name, grids):
    """Score control grids; report actual score percentile (permille
    of controls scoring >= actual; lower = more extreme)."""
    actual, pool = schema_score(21, 25)
    scores = []
    for (r, w) in grids:
        GENERATED[0] += 1
        assert GENERATED[0] <= CAP, "cap"
        scores.append(schema_score(r, w)[0])
    ge = sum(1 for s in scores if s >= actual)
    mean_x100 = (100 * sum(scores)) // len(scores)
    print("model=%s controls=%d pool=%d actual_score=%d "
          "control_mean_x100=%d control_max=%d ge_actual=%d "
          "ge_permille=%d" % (name, len(scores), pool, actual,
                              mean_x100, max(scores), ge,
                              (1000 * ge) // len(scores)))


def main():
    verify_grid()

    exact = exact_templates(21, 25)
    print("exact_templates_actual=%d/%d (selection-biased, not evidence)"
          % (sum(exact), len(exact)))

    # Author-choice control models.
    price_model("uniform_R10-40_W10-40",
                [(r, w) for r in range(10, 41) for w in range(10, 41)])
    price_model("image_R15-30_W20-30",
                [(r, w) for r in range(15, 31) for w in range(20, 31)])
    price_model("round_width_W20,25,30_R15-30",
                [(r, w) for r in range(15, 31) for w in (20, 25, 30)])
    price_model("W25_fixed_R10-40",
                [(r, 25) for r in range(10, 41)])
    price_model("R21_fixed_W10-40",
                [(21, w) for w in range(10, 41)])
    # Crop model: author grid taller, visible rows a uniform crop
    # point; width still 25. Same enumeration as W25_fixed but the
    # interpretation differs (21 is where the crop fell).
    price_model("crop_visible_R10-40_W25",
                [(r, 25) for r in range(10, 41)])

    # Equivalence collapse, W=25: which R satisfy each core relation?
    for label, pred in [
            ("N%52==5", lambda r: (25 * r) % 52 == 5),
            ("N%26==5", lambda r: (25 * r) % 26 == 5),
            ("grey==20", lambda r: grey_count(25 * r) == 20),
            ("R==21_date", lambda r: r == 21),
            ("all_core", lambda r: (25 * r) % 52 == 5
             and grey_count(25 * r) == 20)]:
        hits = [r for r in range(10, 41) if pred(r)]
        GENERATED[0] += 31
        print("collapse_W25 relation=%s R_hits_in_10-40=%s"
              % (label, ",".join(str(x) for x in hits) or "none"))

    # Equivalence collapse, R=21: which W satisfy each width relation?
    for label, pred in [
            ("W==25_offset", lambda w: w == 25),
            ("W==26-1", lambda w: w == 25),
            ("chars_per_row==50", lambda w: 2 * w == 50),
            ("N%52==5", lambda w: (21 * w) % 52 == 5),
            ("grey==20", lambda w: grey_count(21 * w) == 20)]:
        hits = [w for w in range(10, 41) if pred(w)]
        GENERATED[0] += 31
        print("collapse_R21 relation=%s W_hits_in_10-40=%s"
              % (label, ",".join(str(x) for x in hits) or "none"))

    # Density of pair-counts N satisfying core relations.
    for lo, hi in [(300, 800), (400, 650)]:
        ns = list(range(lo, hi + 1))
        GENERATED[0] += len(ns)
        assert GENERATED[0] <= CAP, "cap"
        print("density N_%d-%d total=%d N%%52==5:%d N%%26==5:%d "
              "grey==20:%d joint_52_and_grey:%d"
              % (lo, hi, len(ns),
                 sum(1 for n in ns if n % 52 == 5),
                 sum(1 for n in ns if n % 26 == 5),
                 sum(1 for n in ns if grey_count(n) == 20),
                 sum(1 for n in ns
                     if n % 52 == 5 and grey_count(n) == 20)))

    # Factorable grids in the uniform box with N=525 exactly: the
    # N-relations do not pin the dimensions.
    fac = [(r, w) for r in range(10, 41) for w in range(10, 41)
           if r * w == 525]
    GENERATED[0] += 31 * 31
    assert GENERATED[0] <= CAP, "cap"
    print("factor_pairs_N525_in_box=%s"
          % ",".join("%dx%d" % p for p in fac))

    # Grey diagonal geometry from W=25=26-1: O positions, one per
    # row except which? (counts/rows only; positions are public grid
    # geometry, no key material.)
    o_rows = sorted(set((7 + 26 * k) // 25 for k in range(20)))
    missing = [r for r in range(21) if r not in o_rows]
    print("grey_rows_covered=%d/21 missing_rows=%s"
          % (len(o_rows), ",".join(str(x) for x in missing)))

    assert GENERATED[0] <= CAP, "cap"
    print("generated=%d cap=%d candidates_checked=0 hits=0 "
          "relation_hits=0" % (GENERATED[0], CAP))
    print("NOT SOLVED (dimension retro only; no oracle candidate)")


if __name__ == "__main__":
    main()
