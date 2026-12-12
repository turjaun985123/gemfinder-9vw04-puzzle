"""Seat 438: counts reconciliation, batches 01-43 (seats 1-430).

Pure stdlib. Reuses seat 374's README parser for batches 01-37
(tools/ci/check_374_counts.py, same directory) and extends it to
batches 38-43, which each publish zero oracle candidates. Also
censuses the seat files themselves (agent-001..agent-430, each in
its own batch directory) and parses the post-370 relation lane
(seats 371/414/415/416) as an excluded lane, never added to the
oracle gross. Counts only: no README line, candidate, fragment,
scalar, passphrase or WIF is ever printed; output is batch/seat
numbers, lane labels and integers. No oracle query, no
enumeration, no author contact. Not run locally by its author;
CI is the judge (CI-only law).

What this proves if green: published per-batch gross oracle-lane
counts for seats 1-430 still sum to 660,133 (batches 38-43 add
zero), the seat-file census is exactly 1-430 with no gap or
duplicate, and the relation-lane arithmetic partitions exactly.
What it does NOT prove: any unique-candidate total. Cross-seat
overlap remains unquantified (seat 374 D7), so gross is workload,
never coverage. Discrepancies print as named D-lines; D1 (batch-29
headline) is reported in whichever state seat 436 leaves it --
corrected or still carrying the 1,000 gap -- and neither state
fails this script, because seat 438 must not go red for seat
436's fix landing first.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_374_counts as base  # noqa: E402

ROOT = base.ROOT

# Batches 38-43: published zero-oracle phrases, same discipline as
# seat 374's ZERO_PATTERNS. Relation/synthetic/design counts in
# these batches are other lanes, parsed separately below.
ZERO_PATTERNS_38_43 = {
    38: r"Candidates checked 0, hits 0",
    39: r"Candidates checked 0, hits 0",
    40: r"Candidates checked 0, hits 0",
    41: r"Candidates checked 0, hits 0",
    42: r"Candidates 0, hits 0",
    43: r"Candidates checked 0, hits 0",
}

# Batches whose README carries no "cumulative N" phrase (D10);
# their seat files are still censused below.
NO_CUMULATIVE_PHRASE = (8, 9, 10)


def gross_38_43(batch):
    assert re.search(ZERO_PATTERNS_38_43[batch],
                     base.readme(batch)), batch
    return (0, 0, 0, 0)


def seat_census():
    """Every seat 1-430 has exactly one agent file, in its batch."""
    found = []
    for batch in range(1, 44):
        folder = os.path.join(ROOT, "experiments",
                              "batch-%02d" % batch)
        for name in sorted(os.listdir(folder)):
            match = re.fullmatch(r"agent-(\d+)\.md", name)
            if match:
                seat = int(match.group(1))
                assert (seat - 1) // 10 + 1 == batch, (seat, batch)
                found.append(seat)
    assert len(found) == len(set(found)), "duplicate seat file"
    assert sorted(found) == list(range(1, 431)), \
        ("seat census gap", len(found))
    return len(found)


def cumulative_phrases():
    """README cumulative counts agree with batch*10 where stated."""
    stated = {}
    for batch in range(1, 44):
        match = re.search(r"[Cc]umulative (\d+)",
                          base.readme(batch))
        if match:
            stated[batch] = base.num(match.group(1))
            assert stated[batch] == batch * 10, \
                (batch, stated[batch])
    missing = [b for b in range(1, 44) if b not in stated]
    assert missing == list(NO_CUMULATIVE_PHRASE), missing
    return stated, missing


def main():
    rows = {}
    for batch in range(1, 38):
        rows[batch] = base.gross(batch)
    for batch in range(38, 44):
        rows[batch] = gross_38_43(batch)
    for batch in range(1, 44):
        g, real, control, unsplit = rows[batch]
        assert g == real + control + unsplit, (batch, rows[batch])
        if batch >= 38 or g:
            print("batch %02d gross=%d real=%d control=%d "
                  "unsplit=%d" % (batch, g, real, control, unsplit))

    sum_01_37 = sum(rows[b][0] for b in range(1, 38))
    sum_38_43 = sum(rows[b][0] for b in range(38, 44))
    real = sum(rows[b][1] for b in range(1, 44))
    control = sum(rows[b][2] for b in range(1, 44))
    unsplit = sum(rows[b][3] for b in range(1, 44))
    print("gross_batches_01_37=%d gross_batches_38_43=%d "
          "gross_seats_1_430=%d"
          % (sum_01_37, sum_38_43, sum_01_37 + sum_38_43))
    print("known_real=%d known_control=%d unsplit=%d"
          % (real, control, unsplit))
    assert sum_01_37 == 660133, sum_01_37
    assert sum_38_43 == 0, sum_38_43
    assert (real, control, unsplit) == (337826, 90930, 231377), \
        (real, control, unsplit)
    assert real + control + unsplit == 660133

    seats = seat_census()
    stated, missing = cumulative_phrases()
    print("seat_files_censused=%d seat_range=1-430 gaps=0 "
          "duplicates=0" % seats)
    print("cumulative_phrase_batches=%d missing_batches=%s "
          "final_stated=%d"
          % (len(stated), ",".join(str(b) for b in missing),
             stated[43]))
    assert seats == 430 and stated[43] == 430

    # Excluded lane, post-370: S1 nonce relations. Real box cells
    # partition exactly (414: 2 + 415: 8,194 = 8,196 = 4 x 2,049);
    # control relations repeat that box over synthetic pairs, so
    # their sum is workload over pairs, never unique relations,
    # and never oracle candidates.
    box = base.grab(42, r"real_relations_tested ([\d,]+)")[0]
    residual = base.grab(42, r"residual list = ([\d,]+)")[0]
    ctrl371 = base.grab(38, r"controls ([\d,]+) relations")[0]
    ctrl414 = base.grab(42, r"controls ([\d,]+)\.")[0]
    ctrl415 = base.grab(42, r"controls ([\d,]+) design")[0]
    ctrl416 = base.grab(42, r"([\d,]+) relations synthetic")[0]
    assert box == 4 * 2049 == 8196, box
    assert residual + 2 == box, (residual, box)
    assert ctrl371 == 3 * box, ctrl371
    assert ctrl416 == 29 * box, ctrl416
    assert ctrl415 == 6 * residual, ctrl415
    print("excluded relation_real_box=%d partition_414_415=2+%d"
          % (box, residual))
    print("excluded relation_controls seat371=%d seat414=%d "
          "seat415_design=%d seat416=%d gross_sum=%d "
          "unique_relations=not_this_sum"
          % (ctrl371, ctrl414, ctrl415, ctrl416,
             ctrl371 + ctrl414 + ctrl415 + ctrl416))
    print("D8 relation_control_evidence seat371=ci_asserted "
          "seat416=ci_pinned seat414_415=design_counts_only_"
          "in_batch42_readme")

    # D1, either state seat 436 leaves it in (see docstring).
    headline29 = base.grab(29, r"Oracle checked ~?([\d,]+)")[0]
    delta29 = headline29 - rows[29][0]
    assert delta29 in (0, 1000), (headline29, rows[29][0])
    print("D1 batch29 headline=%d seat_sum=%d delta=%d state=%s"
          % (headline29, rows[29][0], delta29,
             "corrected" if delta29 == 0 else "carried_open"))

    # D9: root README status line vs the 430-seat census.
    with open(os.path.join(ROOT, "README.md"),
              encoding="utf-8") as handle:
        root_text = re.sub(r"\s+", " ", handle.read())
    match = re.search(r"(\d+) agents ran \(batches 01-(\d+)\)",
                      root_text)
    assert match, "root-readme status pattern missing"
    root_agents = base.num(match.group(1))
    print("D9 root_readme_agents=%d census_agents=430 delta=%d"
          % (root_agents, 430 - root_agents))

    print("D2 seat074_controls_inside_round1_real=disputed")
    print("D3 batch26_offers_vs_checked_gap_le=4")
    print("D4 batch16_split=approximate_tilde")
    print("D5 lane_definition_shift=1")
    print("D6 truncated_refrain=lane_qualified_only")
    print("D7 cross_seat_overlap_unquantified=1 "
          "unique_candidate_total=none")
    print("D10 cumulative_phrase_missing_batches=8,9,10")
    print("candidates_checked_this_seat=0 hits=0")
    print("VERDICT gross_reconciles_1_430=1 "
          "unique_total_exists=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
