"""Seat 374: counts reconciliation, batches 01-37 (seats 1-370).

Pure stdlib. Parses ONLY the batch README files
(experiments/batch-NN/README.md) for published candidate counts and
reconciles the per-batch gross oracle-lane sum against the stated
cumulative 660,133 (batch-30 README ledger line, seat 292) plus
batches 31-37 at zero. Counts only: no README line, candidate,
fragment, scalar, passphrase or WIF is ever printed; output is
batch numbers, lane labels and integers. No oracle query, no
enumeration, no author contact. Not run locally by its author;
CI is the judge (CI-only law).

What this proves if green: the published per-batch gross counts
sum exactly to the stated cumulative, under the lane definitions
each README used. What it does NOT prove: any unique-candidate
total. Cross-seat/cross-batch overlap is unquantified in the
record (see agent-374.md), so gross is workload, never coverage.
Discrepancies are printed as named D-lines, not smoothed: the
script asserts the reconciled (seat-breakdown) figure and reports
the headline delta beside it.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
CAP = 1000000  # sanity cap on any single parsed count


def num(text):
    value = int(text.replace(",", ""))
    assert 0 <= value <= CAP, value
    return value


def readme(batch):
    path = os.path.join(ROOT, "experiments",
                        "batch-%02d" % batch, "README.md")
    with open(path, encoding="utf-8") as handle:
        # Collapse line wraps so wrapped count phrases match.
        return re.sub(r"\s+", " ", handle.read())


def grab(batch, pattern, groups=1):
    match = re.search(pattern, readme(batch))
    assert match, ("batch", batch, "pattern-missing")
    return [num(match.group(i + 1)) for i in range(groups)]


# Per-batch gross oracle-lane count, parsed from that batch's README.
# Zero batches assert their published zero phrase; non-zero batches
# parse the exact published figure(s). Excluded lanes (control-only
# in round 1, relations, synthetic, sims, census, structural) are
# parsed separately below and never added to gross.
ZERO_PATTERNS = {
    1: r"Candidates checked: 0", 2: r"Candidates checked: 0",
    3: r"Candidates checked: 0", 4: r"Candidates checked: 0",
    5: r"Candidates checked: 0", 6: r"Candidates checked: 0",
    7: r"Candidates checked: 0",
    9: r"Candidates checked in this batch: 0",
    15: r"0 oracle candidates",
    20: r"oracle_checked 0",
    21: r"Real candidates checked 0",
    22: r"oracle-checked 0",
    25: r"Oracle 0, hits 0",
    27: r"Oracle 0 hits 0",
    30: r"Candidates 0, hits 0",
    31: r"Candidates 0, hits 0",
    32: r"Real candidates checked 0",
    33: r"Candidates checked 0", 34: r"Candidates checked 0",
    35: r"Candidates checked 0", 36: r"Candidates checked 0",
    37: r"Candidates checked 0",
}


def gross(batch):
    """Return (gross, real, control, unsplit) for one batch.

    real/control are the known-split figures as published (batch 16
    split is approximate in its README, flagged D4); unsplit is the
    remainder with no published real/control split. Round 1 counts
    its headline as real with the seat-074 caveat (D2/D5).
    """
    if batch in ZERO_PATTERNS:
        assert re.search(ZERO_PATTERNS[batch], readme(batch)), batch
        return (0, 0, 0, 0)
    if batch == 8:
        total = grab(8, r"Batch 08 oracle-checked total: "
                        r"[\d,]+ \+ [\d,]+ = \*\*([\d,]+)\*\*")[0]
        return (total, total, 0, 0)
    if batch == 10:
        a = grab(10, r"total generated [\d,]+, checked ([\d,]+)")[0]
        b = grab(10, r"unique/checked ([\d,]+)")[0]
        return (a + b, a + b, 0, 0)
    if batch in (11, 13, 14):
        real, control = grab(
            batch, r"real checked ([\d,]+), controls ([\d,]+)", 2)
        return (real + control, real, control, 0)
    if batch == 12:
        real, control = grab(12, r"real ([\d,]+), controls ([\d,]+)", 2)
        return (real + control, real, control, 0)
    if batch == 16:
        total, real, control = grab(
            16, r"total checked ([\d,]+) \(real ~([\d,]+) gross, "
                r"controls ~([\d,]+)\)", 3)
        assert real + control == total, (real, control, total)
        return (total, real, control, 0)
    if batch == 17:
        total = grab(17, r"oracle checked ([\d,]+)")[0]
        return (total, 0, 0, total)
    if batch == 18:
        a, b = grab(18, r"Oracle checked 171:([\d,]+), 175:([\d,]+)", 2)
        return (a + b, a + b, 0, 0)
    if batch == 19:
        real, control, a, b, c = grab(
            19, r"181 real ([\d,]+) \+ control ([\d,]+); "
                r"182 total ([\d,]+); 183 checked ([\d,]+); "
                r"184 checked ([\d,]+)", 5)
        unsplit = a + b + c
        return (real + control + unsplit, real, control, unsplit)
    if batch == 23:
        total = grab(23, r"checked ([\d,]+), duplicates")[0]
        return (total, 0, 0, total)
    if batch == 24:
        total, real, control = grab(
            24, r"Oracle checked ([\d,]+) \(236 date seeds, "
                r"real ([\d,]+)\+control ([\d,]+)\)", 3)
        assert real + control == total, (real, control, total)
        return (total, real, control, 0)
    if batch == 26:
        total = grab(26, r"Oracle checked ([\d,]+) hits 0")[0]
        return (total, 0, 0, total)
    if batch == 28:
        total = grab(28, r"Checked ([\d,]+) \(271:")[0]
        seats = grab(28, r"271:([\d,]+) 272:([\d,]+) 273:([\d,]+) "
                         r"274:0\+PIL_MISSING pixel leg 275:([\d,]+)"
                         r"\+struct[\d,]+ signals0 276:([\d,]+) "
                         r"277:([\d,]+) 278:([\d,]+)", 7)
        assert sum(seats) == total, (seats, total)
        return (total, 0, 0, total)
    if batch == 29:
        seats = grab(29, r"\(281:([\d,]+) 284:([\d,]+) "
                         r"286:([\d,]+) 288:([\d,]+)\)", 4)
        total = sum(seats)
        return (total, 0, 0, total)
    raise AssertionError(("unhandled-batch", batch))


def main():
    rows = {}
    for batch in range(1, 38):
        rows[batch] = gross(batch)
        g, real, control, unsplit = rows[batch]
        assert g == real + control + unsplit, (batch, rows[batch])
        print("batch %02d gross=%d real=%d control=%d unsplit=%d"
              % (batch, g, real, control, unsplit))

    stated = grab(30, r"ledger gross ([\d,]+) workload")[0]
    sum_01_30 = sum(rows[b][0] for b in range(1, 31))
    sum_31_37 = sum(rows[b][0] for b in range(31, 38))
    sum_01_37 = sum_01_30 + sum_31_37
    real = sum(rows[b][1] for b in range(1, 38))
    control = sum(rows[b][2] for b in range(1, 38))
    unsplit = sum(rows[b][3] for b in range(1, 38))
    print("stated_cumulative_batch30=%d" % stated)
    print("gross_batches_01_30=%d gross_batches_31_37=%d "
          "gross_batches_01_37=%d" % (sum_01_30, sum_31_37, sum_01_37))
    print("known_real=%d known_control=%d unsplit=%d"
          % (real, control, unsplit))
    assert stated == 660133, stated
    assert sum_01_30 == stated, (sum_01_30, stated)
    assert sum_31_37 == 0, sum_31_37
    assert sum_01_37 == stated, (sum_01_37, stated)
    assert (real, control, unsplit) == (337826, 90930, 231377), \
        (real, control, unsplit)
    assert real + control + unsplit == sum_01_37

    # Round subtotals as carried by seats 097 / 192 / 292.
    round1 = sum(rows[b][0] for b in range(1, 11))
    round2 = sum(rows[b][0] for b in range(11, 21))
    late = sum(rows[b][0] for b in range(21, 30))
    print("round1_01_10=%d round2_11_20=%d batches21_29=%d"
          % (round1, round2, late))
    assert (round1, round2, late) == (275629, 207557, 176947), \
        (round1, round2, late)

    # Excluded lanes: parsed, printed, never added to gross.
    excl = {}
    excl["b08_shuffled_control"] = grab(
        8, r"\(\+([\d,]+) shuffled control")[0]
    excl["b08_hash160_relations"] = grab(
        8, r"\+([\d,]+) HASH160 checks\)")[0]
    rel18 = grab(18, r"relations 178:([\d,]+), 179:([\d,]+)", 2)
    excl["b18_relations"] = sum(rel18)
    excl["b19_synthetic"] = grab(19, r"190 synthetic ([\d,]+)")[0]
    syn21 = grab(21, r"201:([\d,]+), 202:([\d,]+), 203:([\d,]+), "
                     r"204:([\d,]+), 205:([\d,]+), 206:([\d,]+), "
                     r"207:0 oracle, 208:([\d,]+)", 7)
    excl["b21_synthetic"] = sum(syn21)
    gen23, dup23 = grab(23, r"generated ([\d,]+), checked [\d,]+, "
                            r"duplicates ([\d,]+)", 2)
    excl["b23_duplicates"] = dup23
    assert gen23 == rows[23][0] + dup23, (gen23, dup23)
    excl["b28_structural"] = grab(28, r"\+struct([\d,]+) signals")[0]
    excl["b29_point"] = grab(29, r"~[\d,]+\+([\d,]+) point")[0]
    syn29 = grab(29, r"synthetic 282:([\d,]+) 283:([\d,]+) "
                     r"287:([\d,]+) 289:([\d,]+)", 4)
    excl["b29_synthetic"] = sum(syn29)
    excl["b32_synthetic"] = grab(
        32, r"total ([\d,]+), all hits=0, real candidates 0")[0]
    for key in sorted(excl):
        print("excluded %s=%d" % (key, excl[key]))
    assert excl["b18_relations"] == 34783, excl
    assert excl["b21_synthetic"] == 70231, excl
    assert excl["b29_synthetic"] == 31164, excl

    # Within-script dedupe artefacts named in the READMEs:
    # generated -> unique/checked, duplicates removed pre-check.
    dedupe = {}
    g, u = grab(8, r"071 brainwallet: generated ([\d,]+), "
                   r"unique ([\d,]+)", 2)
    dedupe["seat071"] = g - u
    g, u = grab(8, r"073 trivial: generated ([\d,]+), "
                   r"unique ([\d,]+)", 2)
    dedupe["seat073"] = g - u
    g, u = grab(8, r"078 positions: generated ([\d,]+), "
                   r"unique/checked ([\d,]+)", 2)
    dedupe["seat078"] = g - u
    g, c = grab(10, r"total generated ([\d,]+), checked ([\d,]+)", 2)
    dedupe["seat092"] = g - c
    g, ex, dup, u = grab(10, r"093 gen2: generated ([\d,]+), "
                             r"excluded_071 ([\d,]+), duplicates "
                             r"([\d,]+), unique/checked ([\d,]+)", 4)
    assert g - ex - dup == u, (g, ex, dup, u)
    dedupe["seat093_duplicates"] = dup
    dedupe["seat093_excluded_071"] = ex
    dedupe["batch23_duplicates"] = dup23
    for key in sorted(dedupe):
        print("dedupe_removed %s=%d" % (key, dedupe[key]))
    print("dedupe_removed_total_named=%d" % sum(dedupe.values()))

    # Discrepancies: printed, not smoothed, not asserted away.
    headline29 = grab(29, r"Oracle checked ~([\d,]+)\+")[0]
    print("D1 batch29 headline=%d seat_sum=%d delta=%d "
          "point_inside_headline=unstated"
          % (headline29, rows[29][0], headline29 - rows[29][0]))
    g74, c74 = grab(8, r"074 grey-map A.D \+ controls: generated "
                       r"([\d,]+), checked ([\d,]+)", 2)
    print("D2 seat074 generated=%d checked=%d delta=%d "
          "controls_inside_headline=disputed" % (g74, c74, c74 - g74))
    offers26 = grab(26, r"slice <=([\d,]+) offers")[0]
    print("D3 batch26 offers_le=%d checked=%d delta_le=%d"
          % (offers26, rows[26][0], offers26 - rows[26][0]))
    print("D4 batch16 real_control_split=approximate_tilde "
          "known_split_totals_inherit_approx=1")
    print("D5 lane_definition_shift round1_control_excluded=%d "
          "later_control_included_in_gross=1"
          % excl["b08_shuffled_control"])
    print("D6 truncated batch22_census_cap=1 "
          "batch24_unstated=1 batch26_unstated=1")
    print("D7 cross_seat_overlap_unquantified=1 "
          "unique_candidate_total=none")
    print("candidates_checked_this_seat=0 hits=0")
    print("VERDICT gross_reconciles=1 unique_total_exists=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
