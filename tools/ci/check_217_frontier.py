"""Seat 217 shorter-fragment (24-28 char) MITM cost-frontier verifier.

Arithmetic counts only. No real extraction, fragment, candidate,
scalar or key is generated, checked against the target, or printed.
Hard cap 20,000 arithmetic checks. CI is the judge; this script was
not run locally by its author.

Claims under test (experiments/batch-22/agent-217.md):
  1. Scalar-zone fragment measure log2 M = 256 - L*log2(58); optimum
     MITM (agent 204, R-free) is ~2*sqrt(F*M) per placement with a
     sqrt(F*M)-entry baby table, so L=24..28 single-fragment optima
     are 2^58.704 .. 2^46.988 ops behind 2^57.704 .. 2^45.988-entry
     tables.
  2. With a memory-capped baby table m, giant steps are F*P*M/m
     (P placements); for every L in 24..28, m <= 2^30 and total
     budget <= 2^45, the feasible fragment count F_max is << 1:
     not even one fragment at one placement is feasible.
  3. Census expectation from the measured 36-char clean rates
     (batch-20 README: tier12 66/746, grand 169/1586): under an
     iid per-char cleanliness model fitted to those rates, a fixed
     24-28 char window of the same extracts is clean with
     probability ~15-22%, so a shorter-fragment census is expected
     to return F in the hundreds, never F=0 -- and larger F only
     raises total MITM cost.
"""
import math

CAP = 20000
LOG2_58 = math.log2(58)
checks = 0


def check(cond):
    global checks
    checks += 1
    assert checks <= CAP
    assert cond


def log2_measure(length):
    return 256.0 - length * LOG2_58


def main():
    # 1. Measure / optimum table, L = 24..28 (29 and 36 as anchors).
    expected = {
        36: (45.113, 23.556),
        29: (86.119, 44.059),
        28: (91.977, 46.988),
        27: (97.835, 49.917),
        26: (103.692, 52.846),
        25: (109.550, 55.775),
        24: (115.408, 58.704),
    }
    for length, (want_m, want_opt) in sorted(expected.items()):
        log_m = log2_measure(length)
        opt = 1.0 + log_m / 2.0
        check(abs(log_m - want_m) < 0.01)
        check(abs(opt - want_opt) < 0.01)
        # Each char removed multiplies M by 58, optimum ops by sqrt(58).
        check(abs((log2_measure(length - 1) - log_m) - LOG2_58) < 1e-9)
        print("L=%d log2M=%.3f optimum_ops=2^%.3f table=2^%.3f"
              % (length, log_m, opt, log_m / 2.0))

    # Scalar-zone ungated placements p=2..45-L (agents 190/205).
    for length in range(24, 29):
        placements = 44 - length
        check(placements == (45 - length) - 2 + 1)
        print("L=%d ungated_placements=%d" % (length, placements))

    # 2. Memory-capped frontier: giant exponent per fragment-placement
    #    is log2M - log2(m); F_max exponent at budget B (giant-dominated)
    #    is log2(B) + log2(m) - log2(P) - log2M.
    for log_m_baby in (24, 27, 30):
        for length in range(24, 29):
            giant = log2_measure(length) - log_m_baby
            check(giant > 45.0)  # one fragment, one placement, alone
            print("baby=2^%d L=%d giant_per_fragment_placement=2^%.3f"
                  % (log_m_baby, length, giant))
    # Best case in scope: L=28, m=2^30, budget 2^45, P=1.
    log_f_max = 45 + 30 - log2_measure(28)
    check(log_f_max < -16.0)
    print("best_case_log2_F_max=%.3f (F_max << 1)" % log_f_max)
    # Even budget 2^50 with a 2^33-entry (256 GiB at 32 B/entry) table:
    log_f_max2 = 50 + 33 - log2_measure(28)
    check(log_f_max2 < -8.0)
    print("stretched_log2_F_max=%.3f (F_max << 1)" % log_f_max2)

    # Runtime of the (table-free) optimum at an illustrative aggregate
    # rate of 2^23 ops/s: L=28 is already ~2^23.988 s (~194 days).
    for length in range(24, 29):
        log_seconds = 1.0 + log2_measure(length) / 2.0 - 23.0
        print("L=%d optimum_runtime_at_2^23_ops_s=2^%.3f_s"
              % (length, log_seconds))
    check(abs((1.0 + log2_measure(28) / 2.0 - 23.0) - 23.988) < 0.01)

    # Minimum feasible length under named scenarios (giant-dominated):
    # log2M <= log2(m) + log2(budget) - log2(F*P).
    scenarios = [
        # (label, log2 m, log2 budget, F, P, expected L_min)
        ("seat196_design", 24, 32, 66, 8, 36),
        ("big_table_day_week", 27, 40, 100, 16, 35),
        ("server_table_2^45_F100", 30, 45, 100, 16, 33),
        ("server_table_2^45_single", 30, 45, 1, 1, 31),
    ]
    for label, log_m_baby, log_budget, frags, places, want in scenarios:
        capacity = log_m_baby + log_budget - math.log2(frags * places)
        l_min = math.ceil((256.0 - capacity) / LOG2_58)
        check(l_min == want)
        print("scenario=%s L_min=%d" % (label, l_min))
    # Unconstrained-memory optimum at budget 2^45: L>=29 (agent 204),
    # but behind a 2^43.059-entry table.
    check(math.ceil((256.0 - 88.0) / LOG2_58) == 29)

    # 3. Census expectation: iid per-char model fitted to measured
    #    36-char clean rates (batch-20 README).
    for label, clean, total in (("tier12", 66, 746),
                                ("grand", 169, 1586)):
        rate36 = clean / total
        q = rate36 ** (1.0 / 36.0)
        check(0.93 < q < 0.95)
        for length in (28, 24):
            p_clean = q ** length
            # Fixed-window clean probability must exceed the 36 rate
            # (a clean 36 implies every window clean) and, in-model,
            # land in the 15-22% band.
            check(rate36 < p_clean < 0.25)
            expected_f = total * p_clean
            check(expected_f > 100.0)
            print("census=%s L=%d p_clean=%.3f expected_F_fixed_window=%.0f"
                  % (label, length, p_clean, expected_f))
            # All-windows offers multiply by (37-L); distinct <= offers.
            windows = 37 - length
            print("census=%s L=%d windows=%d expected_clean_offers=%.0f"
                  % (label, length, windows, expected_f * windows))

    print("checks=%d cap=%d candidates=0 hits=0" % (checks, CAP))


if __name__ == "__main__":
    main()
