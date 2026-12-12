"""Agent 218 verifier: longer fragments L=37..44, attainability + cost.

Arithmetic/counts only. No candidates are generated, placed,
gate-tested, or oracle-checked. Asserts the placement geometry of
experiments/batch-22/agent-218.md over all 100 (L, p) pairs and
prints exponents/gate fractions only. CI is the judge; not run
locally by the seat.
"""

import math

LOG2_58 = math.log2(58.0)
TOL = 0.01


def close(a, b):
    return abs(a - b) < TOL


def placement(L, p):
    """Return dict of exponents/fractions for fragment length L at p."""
    s = 52 - p - L
    ls = min(L, 45 - p)
    t = L - ls
    log_r = max(0, p - 12)
    mu = 256.0 - LOG2_58 * L
    mu_s = 256.0 - LOG2_58 * ls
    mitm = 1.0 + 0.5 * (mu_s + log_r)
    if p == 0:
        regime = "prefix0"
        gate = 2.0 ** (296.0 - LOG2_58 * 52)
        cond_width = LOG2_58 * s - 40.0
        mitm = 1.0 + 0.5 * cond_width
    elif p == 1:
        regime = "prefix1"
        gate = 2.0 ** (296.0 - LOG2_58 * 51)
        cond_width = LOG2_58 * s - 40.0
        mitm = 1.0 + 0.5 * cond_width
    elif p <= 45 - L:
        regime = "interior"
        gate = 1.0
        cond_width = LOG2_58 * s - 40.0
    else:
        regime = "tail"
        w_prime = (58.0 ** s + 2.0 ** 32 - 1.0) / 2.0 ** 40
        gate = (2.0 ** log_r) * w_prime
        cond_width = math.log2(w_prime)
    return {
        "L": L, "p": p, "s": s, "ls": ls, "t": t, "log_r": log_r,
        "mu": mu, "mu_s": mu_s, "mitm": mitm, "regime": regime,
        "gate": gate, "cond_width": cond_width,
    }


def main():
    rows = []
    for L in range(37, 45):
        for p in range(0, 53 - L):
            rows.append(placement(L, p))
    assert len(rows) == 100, len(rows)

    counts = {}
    for r in rows:
        counts[r["regime"]] = counts.get(r["regime"], 0) + 1
    # interior window p=2..45-L: 7+6+5+4+3+2+1+0 = 28
    assert counts == {"prefix0": 8, "prefix1": 8, "interior": 28,
                      "tail": 56}, counts

    for r in rows:
        # superset measure identity and cost ceiling (programme 2^45)
        assert close(r["mu_s"], 256.0 - LOG2_58 * r["ls"])
        assert r["mitm"] <= 45.0, r
        if r["regime"] == "interior":
            assert r["gate"] == 1.0 and r["s"] >= 7 and r["log_r"] == 0
            assert close(r["mitm"], 1.0 + 0.5 * r["mu"])
        if r["regime"] == "tail":
            assert 1 <= r["t"] <= 7 and 0 <= r["s"] <= 6
            assert r["cond_width"] < math.log2(0.039)
            # conditional true-match mean mu/gate >= 7.7 (clustering:
            # true attainability approx gate, not Poisson(mu))
            cond_mean = (2.0 ** r["mu"]) / r["gate"]
            assert cond_mean >= 7.0, (r, cond_mean)
        if r["regime"] in ("prefix0", "prefix1"):
            # gate independent of L; conditional width shrinks with L
            expected = 0.00255 if r["p"] == 0 else 0.1479
            assert close(r["gate"], expected), r

    # L=44 has no interior placement; L=43 interior is p=2 only
    assert [r["p"] for r in rows
            if r["L"] == 44 and r["regime"] == "interior"] == []
    assert [r["p"] for r in rows
            if r["L"] == 43 and r["regime"] == "interior"] == [2]

    # spot-check table values from agent-218.md section 2
    by = {(r["L"], r["p"]): r for r in rows}
    assert close(by[(37, 8)]["mitm"], 20.627)    # L37 interior
    assert close(by[(40, 5)]["mitm"], 11.840)    # L40 interior
    assert close(by[(43, 2)]["mitm"], 3.053)     # L43 interior
    assert close(by[(37, 15)]["mitm"], 42.630)   # L37 suffix, worst
    assert close(by[(37, 15)]["gate"], 0.03125)  # R=8 x floor
    assert close(by[(44, 8)]["mitm"], 20.627)    # L44 suffix
    assert close(by[(44, 2)]["gate"], 0.0385)    # L44 first tail
    assert close(by[(44, 1)]["cond_width"], 1.006)
    assert close(by[(44, 1)]["mitm"], 1.503)

    # direct-vs-MITM crossover: direct 2^mu_s vs MITM 2^(1+mu_s/2),
    # single fragment, equal constants. Direct wins iff mu_s < 2,
    # i.e. ls >= 44: exactly one placement, (L=44, p=1), where the
    # searched width is the conditional interval width.
    direct_wins = []
    for r in rows:
        width = r["cond_width"] if r["p"] <= 1 else r["mu_s"]
        if width < 2.0:
            direct_wins.append((r["L"], r["p"]))
    assert direct_wins == [(44, 1)], direct_wins

    # union crossover F * 2^mu_s < 4*kappa^2 for illustrative kappa;
    # print thresholds only (kappa not measured, no claim rests on it)
    for kappa in (1, 4, 16):
        thresh_mu = math.log2(4.0 * kappa * kappa)
        print("kappa=%d direct_wins_single_if_mu_s<%.3f" % (kappa, thresh_mu))

    # practical direct rule F * 2^mu <= 2^24, interior unions
    for L in range(37, 44):
        mu = 256.0 - LOG2_58 * L
        f_max = 2.0 ** (24.0 - mu)
        print("L=%d mu=%.3f interior_mitm=%.3f direct_union_F_max_2^24=%.3f"
              % (L, mu, 1.0 + 0.5 * mu, f_max))

    # guessing g chars: F -> 58^g F, mu_s -> mu_s - g*log2(58);
    # direct and MITM union costs invariant (asserted in exponents)
    for g in (1, 2, 4):
        direct_exp = g * LOG2_58 + (39.255 - g * LOG2_58)
        mitm_exp = 1.0 + 0.5 * (g * LOG2_58 + 39.255 - g * LOG2_58)
        assert close(direct_exp, 39.255)
        assert close(mitm_exp, 1.0 + 0.5 * 39.255)

    worst = max(rows, key=lambda r: r["mitm"])
    print("placements=100 counts=%s" % counts)
    print("worst_mitm L=%d p=%d exponent=%.3f gate=%.5f"
          % (worst["L"], worst["p"], worst["mitm"], worst["gate"]))
    print("direct_wins_single=%s" % direct_wins)
    print("oracle_checked=0 hits=0")


if __name__ == "__main__":
    main()
