#!/usr/bin/env python3
"""Seat 285, batch 29: kangaroo distinguished-point plan (CI only).

Synthetic only, per experiments/batch-29/agent-285.md. No target
arithmetic: planted scalars live in synthetic intervals [a, a+W)
with W = 2^18 and 2^22, recovered through the exact design the
seat specifies for a conditional real run -- tame/wild herds,
32 geometric jump sizes normalised to mean sqrt(W)/2 with gcd 1,
jump selection from low 5 bits of affine x, distinguished points
from top d bits of affine x, lockstep walkers with Montgomery
batch inversion, trail-cap reseeding, negation-aware collision
algebra. Also asserts the owner-PC pricing table arithmetic
(seat 207 rates, c in [1.15, 2.0], budget multiplier f = 2.303)
and the BSGS crossover algebra.

Output is counts only: trials, recovered, steps, DPs, reseeds,
pricing rows. Planted scalars, points and distances are never
printed. Not run locally by its author (workspace law: CI is the
judge). Exit 0 = all synthetic trials recovered + pricing asserts
hold; anything else propagates and turns CI red.
"""
import hashlib
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))
import verify  # noqa: E402  (public curve params P, N, G only)

P, N, G = verify.P, verify.N, verify.G


# --- Jacobian EC (a=0), mixed addition with affine points ----------
def jac_double(pt):
    if pt is None or pt[1] == 0:
        return None
    x, y, z = pt
    a = x * x % P
    b = y * y % P
    c = b * b % P
    d = 2 * ((x + b) * (x + b) - a - c) % P
    e = 3 * a % P
    f = e * e % P
    x3 = (f - 2 * d) % P
    y3 = (e * (d - x3) - 8 * c) % P
    z3 = 2 * y * z % P
    return (x3, y3, z3)


def jac_add_affine(pt, aff):
    """Jacobian point + affine point (mixed addition)."""
    if pt is None:
        return (aff[0], aff[1], 1)
    x, y, z = pt
    zz = z * z % P
    u2 = aff[0] * zz % P
    s2 = aff[1] * z % P * zz % P
    h = (u2 - x) % P
    r = 2 * (s2 - y) % P
    if h == 0:
        return jac_double(pt) if r == 0 else None
    hh = h * h % P
    i = 4 * hh % P
    j = h * i % P
    v = x * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * y * j) % P
    z3 = 2 * z * h % P
    return (x3, y3, z3)


def mul_g(k):
    pt = None
    for bit in bin(k % N)[2:]:
        pt = jac_double(pt)
        if bit == "1":
            pt = jac_add_affine(pt, G)
    return pt


def affine(pt):
    x, y, z = pt
    zi = pow(z, P - 2, P)
    zi2 = zi * zi % P
    return (x * zi2 % P, y * zi2 % P * zi % P)


def batch_invert(values):
    """Montgomery's trick: one inversion for the whole batch."""
    prefix = []
    acc = 1
    for v in values:
        acc = acc * v % P
        prefix.append(acc)
    inv = pow(acc, P - 2, P)
    out = [0] * len(values)
    for i in range(len(values) - 1, -1, -1):
        prev = prefix[i - 1] if i else 1
        out[i] = inv * prev % P
        inv = inv * values[i] % P
    return out


# EC / batch-inversion self-tests (synthetic small values only).
assert affine(mul_g(1)) == G, "mul_g(1)"
_five = affine(mul_g(5))
_split = affine(jac_add_affine(mul_g(2), affine(mul_g(3))))
assert _five == _split, "mul_g split consistency"
for _v, _iv in zip((2, 3, 5, 7, 12345),
                   batch_invert([2, 3, 5, 7, 12345])):
    assert _v * _iv % P == 1, "batch inversion"


# --- Jump design ----------------------------------------------------
def jump_sizes(width):
    """32 geometric sizes, mean sqrt(W)/2, gcd 1 (seat 285 sec.2)."""
    mu = math.isqrt(width) / 2.0
    factors = [2.0 ** ((i - 16) / 4.0) for i in range(32)]
    mean_factor = sum(factors) / len(factors)
    sizes = [max(1, round(mu * f / mean_factor)) for f in factors]
    g = 0
    for s in sizes:
        g = math.gcd(g, s)
    if g > 1:
        sizes[0] += 1
        g = 0
        for s in sizes:
            g = math.gcd(g, s)
    assert g == 1, "jump gcd must be 1 or trails never merge"
    mean = sum(sizes) / len(sizes)
    assert 0.9 * mu <= mean <= 1.1 * mu, "jump mean near sqrt(W)/2"
    return sizes


# --- Synthetic kangaroo ---------------------------------------------
def run_trial(width, seed):
    """Plant k in [a, a+W), recover k-a via tame/wild DP collision.

    Returns counts only. The planted scalar never leaves this frame.
    """
    digest = hashlib.sha256(b"285-synth-%d-%d" % (width, seed)).digest()
    planted = int.from_bytes(digest, "big") % width
    offset_a = (seed + 1) * 10 ** 12 + 12345
    # Solver view: Q = (a + planted)G, Q' = Q - aG, solve in [0, W).
    q_jac = mul_g(offset_a + planted)
    neg_a = affine(mul_g(offset_a))
    q_prime = jac_add_affine(q_jac, (neg_a[0], (-neg_a[1]) % P))
    q_prime_aff = affine(q_prime)
    assert q_prime_aff == affine(mul_g(planted)), "T1 shift"

    sizes = jump_sizes(width)
    jump_pts = [affine(mul_g(s)) for s in sizes]
    d_bits = max(4, width.bit_length() // 2 - 6)
    dp_shift = 256 - d_bits
    n_tame = n_wild = 24
    sqrt_w = math.isqrt(width)
    step_cap = 128 * sqrt_w
    trail_step_cap = 20 * (1 << d_bits)
    trail_dist_cap = 4 * width

    # Walker: [herd, jac_pt, start_or_offset, distance, trail_steps]
    walkers = []
    for i in range(n_tame):
        start = (i * width // n_tame + width // (2 * n_tame)) % width
        assert start > 0, "tame start nonzero"
        walkers.append(["tame", mul_g(start), start, 0, 0])
    for j in range(n_wild):
        u = j * 7 + 1
        pt = jac_add_affine(q_prime, affine(mul_g(u)))
        walkers.append(["wild", pt, u, 0, 0])

    def reseed(w, counter):
        if w[0] == "tame":
            w[2] = (w[2] + width // 3 + 12345 + counter) % width
            if w[2] == 0:
                w[2] = 1
            w[1] = mul_g(w[2])
        else:
            w[2] = (w[2] + 997 + counter) % sqrt_w + 1
            w[1] = jac_add_affine(q_prime, affine(mul_g(w[2])))
        w[3] = 0
        w[4] = 0

    dps = {}  # affine x -> (herd, start_or_offset + distance)
    total_steps = 0
    reseeds = 0
    relation_collisions = 0
    recovered = False

    while total_steps < step_cap and not recovered:
        for w in walkers:
            if w[1] is None:  # landed on infinity: reseed, counted
                reseeds += 1
                reseed(w, reseeds)
        # Batch-invert all walker Z coordinates, get affine x list.
        zs = [w[1][2] for w in walkers]
        zis = batch_invert(zs)
        xs = [w[1][0] * zi % P * zi % P
              for w, zi in zip(walkers, zis)]

        for w, x in zip(walkers, xs):
            if x >> dp_shift:
                continue  # not distinguished
            total = w[2] + w[3]
            prior = dps.get(x)
            if prior is None:
                dps[x] = (w[0], total)
                continue
            if prior[0] == w[0]:
                reseeds += 1
                reseed(w, reseeds)
                continue
            tame_total = total if w[0] == "tame" else prior[1]
            wild_total = total if w[0] == "wild" else prior[1]
            # Same x: either equal points or negated points.
            for cand, is_relation in (
                    (tame_total - wild_total, False),
                    ((-tame_total - wild_total) % N, True)):
                if 0 <= cand < width and \
                        affine(mul_g(cand)) == q_prime_aff:
                    assert cand == planted, "recovered == planted"
                    recovered = True
                    relation_collisions += 1 if is_relation else 0
                    break
            if recovered:
                break
            # Unresolvable DP match: reseed and continue.
            reseeds += 1
            reseed(w, reseeds)
        if recovered:
            break

        for w, x in zip(walkers, xs):
            idx = x & 31  # low 5 bits; DP uses top d bits (disjoint)
            w[1] = jac_add_affine(w[1], jump_pts[idx])
            w[3] += sizes[idx]
            w[4] += 1
            total_steps += 1
            if w[4] > trail_step_cap or w[3] > trail_dist_cap:
                reseeds += 1
                reseed(w, reseeds)

    return {
        "recovered": 1 if recovered else 0,
        "steps": total_steps,
        "dps": len(dps),
        "reseeds": reseeds,
        "relation_collisions": relation_collisions,
        "sqrt_w": sqrt_w,
    }


def synthetic():
    for width_log2, trials in ((18, 8), (22, 8)):
        width = 1 << width_log2
        results = [run_trial(width, seed) for seed in range(trials)]
        recovered = sum(r["recovered"] for r in results)
        steps = [r["steps"] for r in results]
        sqrt_w = results[0]["sqrt_w"]
        mean_ratio = sum(steps) / len(steps) / sqrt_w
        print("synth width_log2=%d trials=%d recovered=%d "
              "steps_total=%d steps_max=%d mean_ratio_x1000=%d "
              "dps_total=%d reseeds=%d relation_collisions=%d"
              % (width_log2, trials, recovered, sum(steps),
                 max(steps), round(mean_ratio * 1000),
                 sum(r["dps"] for r in results),
                 sum(r["reseeds"] for r in results),
                 sum(r["relation_collisions"] for r in results)))
        assert recovered == trials, "all synthetic trials recover"
        assert max(steps) <= 128 * sqrt_w, "step cap respected"
        # Broad band: design c in [1.15, 2] at scale; small-width
        # herd seeding overhead absorbed, broken jump/DP algebra
        # (ratio >> 8 or non-recovery) still caught.
        assert 0.3 <= mean_ratio <= 8.0, "mean steps/sqrt(W) band"


# --- Owner-PC pricing arithmetic (seat 285 sec.3-4) -----------------
def pricing():
    rate_e = 10_000_000       # seat 207 class E planning, steps/s
    rate_d = 2_000_000        # seat 207 class D, 1 core
    budget_f = 2.303          # heuristic ~90% budget multiplier
    rows = []
    for width_log2 in (64, 72, 80, 84, 88, 96):
        ops_c2 = 2.0 * 2.0 ** (width_log2 / 2.0)
        mean_days = ops_c2 / rate_e / 86400.0
        d_bits = width_log2 // 2 - 20
        dps = ops_c2 / 2.0 ** d_bits
        table_mib = dps * 32 / 2.0 ** 20
        rows.append((width_log2, mean_days, d_bits, dps, table_mib))
        print("price width_log2=%d ops_log2=%.1f mean_days_x100=%d "
              "budget_days_x100=%d d=%d dps_log2=%.1f table_mib=%d"
              % (width_log2, math.log2(ops_c2),
                 round(mean_days * 100),
                 round(mean_days * budget_f * 100), d_bits,
                 math.log2(dps), round(table_mib)))
        assert abs(math.log2(dps) - 21.0) < 0.01, "DP target 2^21"
        assert 32 <= table_mib <= 128, "DP table ~64 MiB"
        # Overshoot negligible: mean trail <= sqrt(W)/32.
        assert (1 << d_bits) * 32 <= 2.0 ** (width_log2 / 2.0), \
            "DP overshoot bound"
    by_width = {r[0]: r for r in rows}
    assert 2.0 <= by_width[80][1] <= 3.0, "2^80 mean days class E"
    assert 8.0 <= by_width[84][1] <= 12.0, "2^84 mean days"
    assert 35.0 <= by_width[88][1] <= 48.0, "2^88 mean days"
    # Sensitivity anchors from the seat text.
    assert abs(by_width[80][1] * rate_e / rate_d - 12.7) < 1.0, \
        "2^80 single-core days"
    assert abs(by_width[80][1] * 1.15 / 2.0 - 1.5) < 0.3, \
        "2^80 c=1.15 mean days"
    # Monotone: +8 width bits = x16 work.
    assert abs(by_width[88][1] / by_width[80][1] - 16.0) < 0.01, \
        "width scaling"
    # BSGS crossover W = 4 m^2 (seat 285 sec.4).
    for m_log2, cross_log2 in ((24, 50), (26, 54), (28, 58)):
        assert 2 * m_log2 + 2 == cross_log2, "BSGS crossover"
    # Capped BSGS at W=2^80, m=2^26: 2^54 giant steps, decades.
    giant_years = 2.0 ** 54 / rate_e / 86400.0 / 365.25
    assert 40.0 <= giant_years <= 80.0, "capped BSGS years at 2^80"
    print("price bsgs_crossover_m26_log2=54 "
          "capped_bsgs_2pow80_years=%d" % round(giant_years))


def main():
    synthetic()
    pricing()
    print("seat285 synthetic_only=1 target_checked=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
