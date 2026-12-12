#!/usr/bin/env python3
"""Seat 342: 0/lowercase-vs-Base58 formal classes -- counts only.

Pure stdlib. No candidate constructed or checked, no oracle, no search.
Counts: alphabet/token validity, class cardinalities (swap/case/wildcard/
deletion), substring-placement pairs, analytic control-token counts,
grid case census from data/grid.txt. Cap: every enumeration below is
bounded by CAP; analytic formulas are used where enumeration would exceed it.
Coordinator: add to the batch-35 CI step. Green = the arithmetic and
census assertions in agent-342.md stand as written.
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CAP = 5000
checked = 0

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
TOKEN = "9vw04"


def main():
    global checked
    assert len(B58) == 58 and len(set(B58)) == 58
    for ch in "0OIl":
        assert ch not in B58, ch
    valid = [c in B58 for c in TOKEN]
    assert valid == [True, True, True, False, True], valid
    print("alphabet 58 excluded 0 O I l token_valid_positions 4/5 invalid_index 3")

    # Class cardinalities. Edit-1 substitutions of TOKEN that are Base58-clean:
    # only replacing the '0' can work, and any of the 58 alphabet chars does.
    subs = []
    for i in range(len(TOKEN)):
        for c in B58:
            checked += 1
            s = TOKEN[:i] + c + TOKEN[i + 1:]
            if all(x in B58 for x in s):
                subs.append((i, s))
    assert checked <= CAP, checked
    assert len(subs) == 58 and all(i == 3 for i, _ in subs)
    # Look-alike subset: 0->o valid, 0->O invalid (O excluded).
    assert "9vwo4" in [s for _, s in subs]
    assert "9vwO4" not in [s for _, s in subs] and "O" not in B58
    print("edit1_substitutions_clean 58 all_at_index_3 lookalike_o_valid 1 "
          "lookalike_O_valid 0")

    # Case axis: v/w case combos (4) x o/O (2) = 8; clean iff lowercase o.
    case_forms = []
    for v in "vV":
        for w in "wW":
            for o in "oO":
                s = "9" + v + w + o + "4"
                case_forms.append((s, all(x in B58 for x in s)))
    assert len(case_forms) == 8
    assert sum(1 for _, ok in case_forms if ok) == 4
    # Pure case-fold of the token (keeping 0) is never clean.
    for v in "vV":
        for w in "wW":
            assert not all(x in B58 for x in "9" + v + w + "04")
    print("case_combos 8 clean 4 pure_casefold_with_zero_clean 0")

    # Deletion: only deleting the 0 yields a clean string.
    dels = [TOKEN[:i] + TOKEN[i + 1:] for i in range(len(TOKEN))]
    clean_dels = [d for d in dels if all(x in B58 for x in d)]
    assert clean_dels == ["9vw4"], clean_dels
    # Wildcard at the 0 position: 58 clean completions (= edit-1 class above).
    print("clean_deletions 1 wildcard_completions 58")

    # Non-overlapping ordered placement pairs for a 5-char substring, twice.
    for length, expect in ((52, 946), (51, 903)):
        starts = length - 5 + 1
        pairs = sum(1 for i in range(starts) for j in range(i + 5, starts))
        assert pairs == expect, (length, pairs)
        print("wif_len", length, "starts", starts, "placement_pairs", pairs,
              "random_twice_prob_approx %.3e" % (pairs / 58 ** 10))

    # Control tokens (analytic, no enumeration): shape D-l-l-D-D, lowercase
    # letters, exactly one zero among the 3 digit slots, other digits nonzero,
    # letters Base58-clean (lowercase except l). Every such control has the
    # same unique look-alike repair 0->o, so repair-uniqueness is generic.
    total_shape = 10 * 26 * 26 * 10 * 10
    same_profile = 3 * 9 ** 2 * 25 ** 2
    assert total_shape == 676000 and same_profile == 151875
    print("control_shape_total", total_shape, "same_profile", same_profile,
          "fraction %.4f" % (same_profile / total_shape))

    # Grid case census (counts only).
    with open(os.path.join(ROOT, "data", "grid.txt")) as f:
        rows = [line.strip() for line in f if line.strip()]
    chars = "".join(rows)
    assert len(rows) == 21 and all(len(r) == 50 for r in rows)
    lower = sum(1 for c in chars if c.islower())
    upper = sum(1 for c in chars if c.isupper())
    digits = sum(1 for c in chars if c.isdigit())
    assert lower == 0 and upper + digits == 1050, (lower, upper, digits)
    print("grid_chars 1050 lowercase", lower, "uppercase", upper,
          "digits", digits)

    print("checked", checked, "cap", CAP, "candidates 0 hits 0")


if __name__ == "__main__":
    main()
