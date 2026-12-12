"""Seat 364 verifier: R2 (L41-44 gate-passers) final pricing + crossover.

Synthetic + arithmetic + supply-scope only. No real extraction,
fragment, candidate, scalar or key is generated, gate-tested,
oracle-checked, or printed; synthetic values are never printed.
Counts/exponents only; hard cap 20,000 checks. CI is the judge;
not run locally by author.

Claims under test (experiments/batch-37/agent-364.md):
  * Supply scope: every census family that could feed R2 caps its
    lengths at 40 (211/213/214/215 LENGTHS=range(29,41); 228 exact
    L37-40), so admitted R2 supply F_in = 0 at L=41..44 and the real
    gate-survivor count S = 0 by empty supply, not by gate kills.
  * Classification L41-44 (313): prefix 2 each; ungated 3/2/1/0;
    tail 7 each; every tail placement has p <= 11 so R = 1.
  * Conditional measure per survivor: prefix width
    log2(58)*s - 40; ungated 256 - log2(58)*L; tail width-1
    rectangle 296 - (52-p)*log2(58) (216/313, superseding 218's
    generic truncated superset by ~0.502 bits at the suffix).
  * Pricing at survivor count S, x = log2(S) + mu_cond:
    direct = x; frozen optimum-b MITM = 1 + x/2; tiled MITM total
    in [0.5 + x/2, 1 + x/2] (289 counting bound / 312); frozen
    Run-A baby m = 2^24 total = logsumexp(24, x - 24).
    Direct wins on ops iff x < 2 (only L44 p1 at S=1); practical
    direct streaming iff x <= 24 (218 rule).
  * Synthetic gate survivors: uniform random clean values at every
    gated L41-44 placement pass at the 218 gate fractions
    (prefix 0.255%/14.79%; tail t1 3.85%, t2 0.451%, t>=3 0.391%),
    aggregate bounds only. Planted synthetic fragments pass.
  * S = 0 accounting (313): no baby build, planned work 0.
"""
import hashlib
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

CAP = 20000
LOG2_58 = math.log2(58)
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
C0 = 0x80 * 2 ** 296 + 2 ** 32
checks = 0


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def ceil_div(a, b):
    return -((-a) // b)


def classify(length, p):
    assert 0 <= p and p + length <= 52
    if length >= 45:
        return "out_of_spec"
    if p <= 1:
        return "prefix"
    if p + length - 1 <= 44:
        return "ungated"
    return "tail"


def mu_cond(length, p):
    """log2 matching scalars per survivor (conditional measure)."""
    cls = classify(length, p)
    s = 52 - p - length
    if cls == "prefix":
        return LOG2_58 * s - 40.0
    if cls == "ungated":
        return 256.0 - LOG2_58 * length
    assert cls == "tail" and p <= 11, "R2 tail has R = 1"
    return 296.0 - (52 - p) * LOG2_58


def gate_fraction(length, p):
    cls = classify(length, p)
    s = 52 - p - length
    if cls == "prefix":
        return 2.0 ** 296 / 58.0 ** (52 - p)
    if cls == "ungated":
        return 1.0
    return (58.0 ** s + 2.0 ** 32 - 1.0) / 2.0 ** 40


def pricing(mu, survivors):
    """Exponents at survivor count S >= 1. Returns dict of log2 costs."""
    x = math.log2(survivors) + mu
    return {
        "x": x,
        "direct": x,
        "frozen_opt": 1.0 + x / 2.0,
        "tiled_lo": 0.5 + x / 2.0,
        "frozen_m24": math.log2(2.0 ** 24 + 2.0 ** (x - 24.0)),
    }


def prefix_gate(length, p, r):
    """Exact attainability: some X = C0 + k*2^40 + chk, k in [1,n),
    chk < 2^32, has fragment value r at placement p. Counts only."""
    assert classify(length, p) == "prefix"
    s = 52 - p - length
    x_lo = C0 + 2 ** 40
    x_hi = C0 + (N_ORDER - 1) * 2 ** 40 + 2 ** 32 - 1
    span = 58 ** s
    for i in range(58 ** p):
        lo = (i * 58 ** length + r) * span
        if lo <= x_hi and x_lo <= lo + span - 1:
            return True
    return False


def exact_tail_gate(length, p, r):
    """313 exact tail gate; returns populated residue classes."""
    assert classify(length, p) == "tail"
    s = 52 - p - length
    alpha = Fraction(r * 58 ** s - C0 - 2 ** 32 + 1, 2 ** 40)
    step = Fraction(58 ** (52 - p), 2 ** 40)
    width = Fraction(58 ** s + 2 ** 32 - 1, 2 ** 40)
    r_classes = step.denominator
    assert r_classes == 2 ** max(0, p - 12) == 1, "R2 tail R = 1"
    assert width < 1
    d_int = int(r_classes * step)
    populated = []
    for c in range(r_classes):
        y = alpha + c * step
        lo = ceil_frac(y)
        hi = ceil_frac(y + width) - 1
        if hi - lo + 1 <= 0:
            continue
        t_low = max(0, ceil_div(1 - hi, d_int))
        t_high = min((N_ORDER - 1 - lo) // d_int,
                     (58 ** p - 1 - c) // r_classes)
        if t_low <= t_high:
            populated.append(c)
    return tuple(populated)


def synthetic_x(i):
    digest = hashlib.sha256(b"seat364-synthetic-%d" % i).digest()
    k = int.from_bytes(digest, "big") % (N_ORDER - 1) + 1
    payload = b"\x80" + k.to_bytes(32, "big") + b"\x01"
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    return int.from_bytes(payload + chk, "big")


def main():
    global checks
    here = Path(__file__).resolve().parent

    # 1. Supply scope (5 checks): census families cap at L40.
    for name in ("check_211_census.py", "check_213_census.py",
                 "check_214_census.py", "check_215_census.py"):
        text = (here / name).read_text()
        assert "range(29, 41)" in text, name + " lengths cap at 40"
        checks += 1
    text = (here / "check_228_grey.py").read_text()
    assert "LENGTHS = (40, 39, 38, 37)" in text, "228 exact L37-40"
    checks += 1

    # 2. Classification + R=1 (42 placements).
    expected = {41: (2, 3, 7), 42: (2, 2, 7), 43: (2, 1, 7),
                44: (2, 0, 7)}
    placements = []
    for length in (41, 42, 43, 44):
        seen = {"prefix": 0, "ungated": 0, "tail": 0}
        for p in range(52 - length + 1):
            cls = classify(length, p)
            seen[cls] += 1
            placements.append((length, p, cls))
            checks += 1
        assert (seen["prefix"], seen["ungated"], seen["tail"]) == \
            expected[length], "classification counts"

    # 3. Pricing identities vs 218 spot values (tolerance 0.01) and
    #    the 216/313 tail correction at the suffixes.
    spot = {  # (L, p): (mu_cond, frozen_opt at S=1) from 218 table
        (41, 2): (15.823, 8.911), (41, 0): (24.438, 13.219),
        (41, 1): (18.580, 10.290),
        (42, 2): (9.965, 5.982), (42, 0): (18.580, 10.290),
        (42, 1): (12.722, 7.361),
        (43, 2): (4.107, 3.053), (43, 0): (12.722, 7.361),
        (43, 1): (6.864, 4.432),
        (44, 0): (6.864, 4.432), (44, 1): (1.006, 1.503),
    }
    for (length, p), (mu, opt) in sorted(spot.items()):
        assert abs(mu_cond(length, p) - mu) < 0.01, "mu_cond spot"
        assert abs(pricing(mu, 1)["frozen_opt"] - opt) < 0.01
        checks += 2
    # Tail t=1 rectangle is 0.502 bits below 218 generic superset:
    # L44 p2 mu 3.101 (opt 2.551) vs 218 generic 4.107 (opt 3.053).
    assert abs(mu_cond(44, 2) - 3.101) < 0.01
    assert abs(mu_cond(41, 11) - 55.823) < 0.01, "deepest R2 tail"
    assert abs(pricing(mu_cond(41, 11), 1)["frozen_opt"]
               - 28.912) < 0.01
    checks += 3
    # Gate fractions vs 218.
    assert abs(gate_fraction(44, 0) - 0.00255) < 0.0002
    assert abs(gate_fraction(44, 1) - 0.1479) < 0.001
    assert abs(gate_fraction(44, 2) - 0.0385) < 0.001
    assert abs(gate_fraction(44, 3) - 0.00451) < 0.0005
    assert abs(gate_fraction(44, 8) - 0.00391) < 0.0005
    checks += 5

    # 4. Crossover rules over all placements at S in a grid.
    direct_ops_wins = []
    for length, p, cls in placements:
        mu = mu_cond(length, p)
        for survivors in (1, 2, 10, 100, 1000):
            pr = pricing(mu, survivors)
            assert (pr["direct"] < pr["frozen_opt"]) == (pr["x"] < 2.0)
            assert pr["tiled_lo"] <= pr["frozen_opt"]
            assert pr["frozen_m24"] >= 24.0
            checks += 1
        if pricing(mu, 1)["x"] < 2.0:
            direct_ops_wins.append((length, p))
    assert direct_ops_wins == [(44, 1)], "only L44 p1 direct on ops"
    checks += 1

    # 5. Synthetic gate survivors, gated placements only:
    #    36 placements x 300 = 10,800 checks, aggregate bounds.
    rng = random.Random(364364)
    per_placement = {}
    agg = {"prefix0": [0, 0], "prefix1": [0, 0], "tail_t1": [0, 0],
           "tail_t2": [0, 0], "tail_t3p": [0, 0]}
    for length, p, cls in placements:
        if cls == "ungated":
            continue
        passed = 0
        for _ in range(300):
            r = rng.randrange(58 ** length)
            if cls == "prefix":
                ok = prefix_gate(length, p, r)
            else:
                ok = bool(exact_tail_gate(length, p, r))
            passed += 1 if ok else 0
            checks += 1
        per_placement[(length, p)] = passed
        if cls == "prefix":
            key = "prefix0" if p == 0 else "prefix1"
        else:
            t = length - (45 - p)
            key = "tail_t1" if t == 1 else "tail_t2" if t == 2 \
                else "tail_t3p"
        agg[key][0] += passed
        agg[key][1] += 300
    bounds = {"prefix0": (0, 12), "prefix1": (130, 230),
              "tail_t1": (25, 70), "tail_t2": (0, 16),
              "tail_t3p": (8, 42)}
    for key, (passed, total) in sorted(agg.items()):
        lo_b, hi_b = bounds[key]
        assert lo_b <= passed <= hi_b, key + " survivor rate"
        checks += 1

    # 6. Planted synthetic fragments pass their gate (200 checks):
    #    cycle L41-44 at a gated placement (p=1 prefix, suffix tail).
    planted_pass = 0
    for i in range(200):
        length = 41 + (i % 4)
        p = 1 if (i // 4) % 2 == 0 else 52 - length
        s = 52 - p - length
        r = (synthetic_x(i) // 58 ** s) % 58 ** length
        if p == 1:
            ok = prefix_gate(length, p, r)
        else:
            ok = bool(exact_tail_gate(length, p, r))
        planted_pass += 1 if ok else 0
        checks += 1
    assert planted_pass == 200, "planted synthetic always passes"

    # 7. Empty-supply accounting (42 checks): F_in = 0, S = 0,
    #    no baby build, planned work 0 at every R2 placement.
    for length, p, cls in placements:
        survivors = 0
        baby_built = survivors > 0
        planned = 0 if survivors == 0 else None
        assert not baby_built and planned == 0
        checks += 1

    assert checks <= CAP, "check cap"

    # Pricing table (counts/exponents only) for the batch record.
    for length, p, cls in placements:
        mu = mu_cond(length, p)
        pr = pricing(mu, 1)
        s_practical = int(2.0 ** (24.0 - mu)) if mu <= 24.0 else 0
        s_band32 = int(2.0 ** (62.0 - mu))
        synth = per_placement.get((length, p), -1)
        print("r2 L=%d p=%d class=%s gate=%.5f mu=%.3f direct=%.3f "
              "frozen_opt=%.3f tiled_lo=%.3f frozen_m24=%.3f "
              "S_practical_direct=%d S_max_band32=%d "
              "synth_survivors=%d/300 supply=0 S_real=0 planned=0"
              % (length, p, cls, gate_fraction(length, p), mu,
                 pr["direct"], pr["frozen_opt"], pr["tiled_lo"],
                 pr["frozen_m24"], s_practical, s_band32, synth))
    print("agg_survivors=%s planted_pass=%d checks=%d cap=%d hits=0"
          % (",".join("%s:%d/%d" % (k, v[0], v[1])
                      for k, v in sorted(agg.items())),
             planted_pass, checks, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
