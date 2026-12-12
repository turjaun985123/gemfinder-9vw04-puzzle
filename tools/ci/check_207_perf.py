"""Seat 207 performance-model arithmetic (counts/runtimes only).

Recomputes the owner-PC union-MITM sizing from seats 190/196 and the
batch-20 census result (F=66 tier-1+2, F=169 grand union), and the
runtime table in experiments/batch-21/agent-207.md under labelled
ESTIMATE ops/sec classes. No elliptic-curve arithmetic, no oracle
contact, no candidate strings: pure arithmetic over a small fixed
table (<100 rows, asserted). Not run locally by its author; CI is
the judge.
"""
import math

# Seat 190/196 sizing: per-fragment measure M = 2^45.113, baby table
# m = 2^24, placements p = 2..9 (8). Giant steps = F * 8 * M / m
# = F * 2^24.113.
LOG2_M = 45.113
LOG2_BABY = 24
PLACEMENTS = 8
LOG2_GIANT_PER_F = LOG2_M - LOG2_BABY + math.log2(PLACEMENTS)  # 24.113

# (label, F) -- 66/169 are the measured batch-20 census counts
# (run 48837408523); the rest are the seat-196 pre-registered rows.
F_ROWS = [
    ("F=1", 1),
    ("F=10", 10),
    ("F=66 tier12 measured", 66),
    ("F=169 grand measured", 169),
    ("F=210 seat190 example", 210),
    ("F=1000", 1000),
    ("F=20000 census cap", 20000),
]

# (class, planning ops/sec aggregate on owner PC, low, high)
# ESTIMATES from agent-207.md reasoning/literature anchors, not
# measurements. Planning rate is the single number used in the table.
CLASSES = [
    ("A pure-Python 1 core", 30_000, 10_000, 100_000),
    ("B Python+libsecp FFI 1 core", 100_000, 30_000, 300_000),
    ("C compiled unbatched-inversion 1 core", 200_000, 50_000, 500_000),
    ("D compiled batched 1 core", 2_000_000, 1_000_000, 5_000_000),
    ("E compiled batched 6 cores", 10_000_000, 3_000_000, 30_000_000),
    ("G Vulkan Vega7 hypothetical", 30_000_000, 10_000_000, 100_000_000),
]

# Baby-table size trade-off rows: log2(m) values.
BABY_ROWS = [22, 23, 24, 25, 26]

CAP_ROWS = 100


def giant_steps(f):
    return f * 2.0 ** LOG2_GIANT_PER_F


def fmt_seconds(s):
    if s < 120:
        return f"{s:.0f}s"
    if s < 7200:
        return f"{s / 60:.1f}min"
    if s < 172800:
        return f"{s / 3600:.2f}h"
    return f"{s / 86400:.1f}d"


def main():
    rows = 0
    assert abs(LOG2_GIANT_PER_F - 24.113) < 1e-9
    # Cross-check against batch-20 README sizing lines.
    assert abs((24.113 + math.log2(66)) - 30.157) < 0.001
    assert abs((24.113 + math.log2(169)) - 31.514) < 0.001

    print("seat207 perf model: arithmetic only, oracle_checked=0")
    print(f"baby_entries=2^{LOG2_BABY}={2 ** LOG2_BABY}")
    for label, f in F_ROWS:
        g = giant_steps(f)
        print(f"{label}: giant_steps={g:.4g} log2={math.log2(g):.3f}")
        rows += 1
        for name, planning, low, high in CLASSES:
            assert 0 < low <= planning <= high
            t = g / planning
            t_fast = g / high
            t_slow = g / low
            assert t_fast <= t <= t_slow
            print(f"  {name}: planning={fmt_seconds(t)} "
                  f"range={fmt_seconds(t_fast)}..{fmt_seconds(t_slow)}")
            rows += 1

    # Baby-size trade-off at measured grand-union F=169. Slot memory
    # assumes open addressing at load 1/2, 16 B/slot (64-bit x
    # fingerprint + 32-bit baby index + padding).
    print("baby-size trade-off at F=169:")
    for log2_m in BABY_ROWS:
        m = 2.0 ** log2_m
        g = 169 * PLACEMENTS * 2.0 ** LOG2_M / m
        slot_mib = 2 * m * 16 / 2 ** 20
        print(f"  m=2^{log2_m}: baby={m:.4g} giant={g:.4g} "
              f"log2_giant={math.log2(g):.3f} slots_MiB={slot_mib:.0f} "
              f"classE_planning={fmt_seconds(g / 10_000_000)}")
        rows += 1

    # 64-bit fingerprint false-match expectation, grand union:
    # giant * baby / 2^64, must be << 1.
    false64 = giant_steps(169) * 2.0 ** LOG2_BABY / 2.0 ** 64
    print(f"expected_false_fingerprint_matches_64bit={false64:.4g}")
    assert false64 < 0.01
    rows += 1

    assert rows <= CAP_ROWS, rows
    print(f"rows={rows} cap={CAP_ROWS} oracle_checked=0 hits=0")


if __name__ == "__main__":
    main()
