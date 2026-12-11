#!/usr/bin/env python3
"""Seat 179: BSGS negated/related points, x-only census (CI only).

Pre-registered, cap 20,000 relation checks, counts only. Not run
locally by its author (workspace law: CI is the judge).

No memorised GLV constants are trusted: beta (cube root of 1 mod p)
and lambda (cube root of 1 mod n) are derived, and the pairing
lambda*P = (beta*x, y) is asserted on the target point itself.

Lanes (relation = one scalar identity tested via an x-orbit match):
  B: s = 1..2500, x(sG) in {x, beta*x, beta^2*x}
     <=> d = +/- lambda^k * s for some k in 0..2.  15,000 relations.
     Also: y-parity census of sG, and orbit-x collision census
     (a collision <=> lambda^k*s = +/- s' for small s, s').
  C: t = 1..750, x(P - tG) in {x, beta*x, beta^2*x}
     <=> (1 -/+ lambda^k) * d = t for some k.  4,500 relations.
Total 19,500 relation checks <= cap 20,000. Point checks 3,250.

A relation hit is a solve in disguise (d follows by one negation /
lambda power / small offset), so it is reported as a bare count and
exit 2, never with the s/t that produced it. Expected hits ~0:
19,500 / 2^256. The value is machinery proof, not search progress.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import verify  # noqa: E402

P, N, G = verify.P, verify.N, verify.G
TARGET_PUB = verify.TARGET_PUB
CAP = 20000
S_MAX = 2500
T_MAX = 750


def mul(k, pt):
    r, a = None, pt
    while k:
        if k & 1:
            r = verify._add(r, a)
        a = verify._add(a, a)
        k >>= 1
    return r


def cube_root_of_unity(modulus):
    assert (modulus - 1) % 3 == 0, "no cube roots of unity"
    g = 2
    while True:
        r = pow(g, (modulus - 1) // 3, modulus)
        if r != 1:
            assert pow(r, 3, modulus) == 1
            return r
        g += 1


def main():
    # Target point from the published compressed pubkey (prefix 03).
    assert TARGET_PUB.startswith("03"), "target prefix changed"
    x = int(TARGET_PUB[2:], 16)
    y2 = (pow(x, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)  # p % 4 == 3
    assert y * y % P == y2, "target x not on curve"
    if y % 2 == 0:
        y = P - y  # odd root: prefix 03; -P has even y, prefix 02
    assert y % 2 == 1
    pt = (x, y)

    # Derive GLV endomorphism and assert it on the target point.
    beta0 = cube_root_of_unity(P)
    lam0 = cube_root_of_unity(N)
    pairings = [(i, j) for i in (1, 2) for j in (1, 2)
                if mul(pow(lam0, j, N), pt) == (pow(beta0, i, P) * x % P, y)]
    assert len(pairings) == 2, "GLV pairing not found exactly twice"
    i, j = pairings[0]
    beta, lam = pow(beta0, i, P), pow(lam0, j, N)
    assert mul(lam, pt) == (beta * x % P, y), "lambda*P != phi(P)"
    assert mul(pow(lam, 2, N), pt) == (pow(beta, 2, P) * x % P, y)

    # Orbit {+/- lambda^k P}: 6 distinct points, 3 x values;
    # lambda^k P keeps y (prefix 03), negatives flip it (prefix 02).
    orbit_x = {x, beta * x % P, pow(beta, 2, P) * x % P}
    orbit_pts = {(ox, y) for ox in orbit_x} | {(ox, P - y) for ox in orbit_x}
    assert len(orbit_x) == 3 and len(orbit_pts) == 6, "orbit degenerate"
    print("identity_checks=ok orbit_points=6 orbit_x=3 "
          "prefix_lambda=03 prefix_negated=02")

    hits = 0
    relations = 0

    # Lane B: d = +/- lambda^k * s, s small; parity + collision census.
    seen_orbit_x = set()
    collisions = 0
    odd_y = 0
    s_pt = None
    for _s in range(1, S_MAX + 1):
        s_pt = verify._add(s_pt, G)
        relations += 6
        if s_pt[1] % 2 == 1:
            odd_y += 1
        if s_pt[0] in orbit_x:
            hits += 1
        for ox in (s_pt[0], beta * s_pt[0] % P,
                   pow(beta, 2, P) * s_pt[0] % P):
            if ox in seen_orbit_x:
                collisions += 1
            seen_orbit_x.add(ox)
    print(f"lane_b point_checks={S_MAX} relations={6 * S_MAX} "
          f"odd_y={odd_y} orbit_x_seen={len(seen_orbit_x)} "
          f"orbit_collisions={collisions}")

    # Lane C: (1 -/+ lambda^k) * d = t, t small (P + small relations).
    neg_g = (G[0], P - G[1])
    q = pt
    for _t in range(1, T_MAX + 1):
        q = verify._add(q, neg_g)
        relations += 6
        if q is None or q[0] in orbit_x:
            hits += 1
    print(f"lane_c point_checks={T_MAX} relations={6 * T_MAX}")

    assert relations <= CAP, "cap exceeded"
    print(f"checked_relations={relations} cap={CAP} hits={hits}")
    if hits:
        print("RELATION_HIT")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
