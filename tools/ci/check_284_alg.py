#!/usr/bin/env python3
"""Seat 284, batch 29: BSGS interval derivation attempt B (CI only).

Distinct from attempt A by source of constraint: NO WIF characters,
NO grid/fragment extract. The only constraint source tried here is
public numeric metadata -- wallet dates, satoshi amounts, grid
dimensions, token digits, mask length -- read as if it bounded the
scalar k in a contiguous interval (k = timestamp, k near an amount,
k = a small metadata number). Plus the arithmetic that prices every
such interval against BSGS feasibility (seat 174: width <= 2^90
trivial, 2^100 GO if evidenced, >= 2^110 negative EV).

Pre-registered in experiments/batch-29/agent-284.md. Counts/hits
only via the harness; anchor values are public metadata and are
still never printed. Cap 20,000. Not run locally by its author
(workspace law: CI is the judge). Exit 0 = exhausted hits 0;
2 = bare HIT / RELATION_HIT from the harness.
"""
import math
import os
import sys
from collections import OrderedDict
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

CAP = 20000
RADIUS = 150
CONTROL_SHIFT = 1000003
# Public record only (PUZZLE.md / data/puzzle.json): first funding,
# two spends, original post. Generation must precede first funding.
DATES = [(2021, 1, 5), (2021, 10, 20), (2024, 11, 28),
         (2024, 12, 21)]
GENESIS = (2009, 1, 3)


def ts_s(date):
    return int(datetime(*date, tzinfo=timezone.utc).timestamp())


def arithmetic():
    """Price every metadata-derived interval width. Counts only."""
    checks = 0
    width_s = ts_s(DATES[0]) - ts_s(GENESIS)
    assert 28.0 < math.log2(width_s) < 29.0, "timestamp-s width bits"
    assert 38.0 < math.log2(width_s * 1000) < 39.0, "timestamp-ms bits"
    checks += 2
    # BSGS feasibility needs width <= 2^100, i.e. >= 156 bits of
    # narrowing from a 256-bit scalar. Generous fiction: treat the
    # timestamp window, the largest amount (< 2^22 sats) and every
    # dimension/token/mask number (<= 2^16 combined, generously) as
    # independent exact constraints on k. Still far short.
    generous_bits = math.log2(width_s) + 22.0 + 16.0
    assert generous_bits < 70.0, "metadata info budget"
    assert 256.0 - 100.0 - generous_bits > 86.0, "shortfall > 86 bits"
    checks += 2
    # Combinatorial-rank variant: k = rank of an m-subset of the 525
    # grid pairs gives interval [0, C(525, m)). A 36-char extract
    # needs m >= 36 selections; price that and the feasibility edge.
    assert math.comb(525, 36) > 2 ** 110, "C(525,36) infeasible width"
    threshold = max(m for m in range(1, 60)
                    if math.comb(525, m) <= 2 ** 100)
    assert 14 <= threshold <= 18, "subset-rank feasibility threshold"
    assert threshold < 36, "feasible subset smaller than any extract"
    checks += 3
    print("arith_checks=%d timestamp_width_bits=%.2f "
          "generous_metadata_bits=%.2f subset_rank_threshold_m=%d"
          % (checks, math.log2(width_s), generous_bits, threshold))
    return checks


def anchors():
    """27 public-metadata anchor values (never printed)."""
    amounts = [2020760, 1928356, 92404, 2547616]      # sats, PUZZLE.md
    dims = [21, 50, 1050, 525, 26, 5, 36, 52]         # grid/mask/WIF
    token = [904, 9, 4]                               # token digits
    yyyymmdd = [y * 10000 + m * 100 + d for y, m, d in DATES]
    stamps = []
    for date in DATES:
        stamps.append(ts_s(date))
        stamps.append(ts_s(date) * 1000)              # ms form
    out = amounts + dims + token + yyyymmdd + stamps
    assert len(out) == 27, "anchor count"
    return out


def interval_family(shift):
    for anchor in anchors():
        for delta in range(-RADIUS, RADIUS + 1):
            yield anchor + shift + delta


def main():
    arithmetic()
    offers = len(anchors()) * (2 * RADIUS + 1)
    assert 2 * offers <= CAP, "planned offers within cap"
    print("anchors=%d radius=%d offers_per_family=%d cap=%d"
          % (len(anchors()), RADIUS, offers, CAP))
    families = OrderedDict([
        ("metadata_interval_real", interval_family(0)),
        ("metadata_interval_control_shifted",
         interval_family(CONTROL_SHIFT)),
    ])
    return harness.Harness(cap=CAP).run(families)


if __name__ == "__main__":
    sys.exit(main())
