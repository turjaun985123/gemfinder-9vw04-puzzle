#!/usr/bin/env python3
"""Seat 171, batch 18, Round 2: Tonelli-Shanks sqrt lanes (CI only).

Pre-registration: agents/ROSTER2.md batch 18, agent 171; full
formalisation in experiments/batch-18/agent-171.md.

WHY THIS IS A CLOSURE LANE, NOT A SOLVE PATH. The author named
Daniel Shanks and himself disambiguated: "creator of 'baby step
giant step' and trust me that's very important here" (2025-01-13).
Tonelli-Shanks (sqrt mod a prime) is a different Shanks result.
Worse, the most obvious lane is vacuous: for the target point
P = (x, y) on y^2 = x^3 + 7 (mod p), sqrt(x^3+7) mod p = +/-y by
definition of the curve. Choosing the root with odd parity (the
compressed prefix is 03) recovers exactly the public y that anyone
decompressing the published pubkey gets. It contains no information
about the private scalar d with P = d*G: field sqrt in F_p and the
elliptic-curve discrete logarithm are unrelated operations, and no
map from y (or sqrt(x)) to d is known or implied. Any lane claiming
sqrt(x) or sqrt(x^3+7) "gives d" is an error. Those roots are still
offered once as scalars below, purely so the cell is closed by the
oracle rather than by assertion.

GATES FIRST. Every sqrt is preceded by a Legendre-symbol residue
test mod the chosen prime (p = field prime, n = group order, both
prime): a is a quadratic residue iff a^((m-1)/2) = 1 (mod m).
Non-residues produce NO candidate and are counted as gate failures;
about half of random values should fail each gate, which is itself
the control expectation. Roots are verified r^2 = a (mod m) before
any scalar is offered. p = 3 (mod 4) so the p-lane root is the
closed form a^((p+1)/4); n = 1 (mod 4) so the n-lane needs the
general Tonelli-Shanks algorithm implemented below.

SOURCES / VARIANTS (pre-registered, deterministic order):
  Family pubkey_public (no control; all values public):
    a in {x, x^3+7 mod p} x modulus in {p, n}: 4 gate tests.
    (sqrt(x^3+7) mod p is y, see above; the other three are
    arbitrary field elements used as scalars.)
  Families real / control_M / control_G / control_N /
  control_shuffled (identical pipeline, counts separate):
    digits D = that letter's 20 pair digits, reading order
    (real = O/grey, asserted equal to 10219675314392290314;
    shuffled = random.Random(20261211) shuffle of the grey digits,
    the programme's standing control seed).
    Extracts (5, the programme's best-extract forms):
      digits20, pairs40 (letter+digit pairs; shuffled uses O),
      nextmatch20, cursor20 (seat 074/161 semantics),
      mask36 = nextmatch20[:6] + token + nextmatch20 + token.
    Values per extract (5): sha256, sha256d, sha1, md5 (digest as
    big-endian integer), utf8be (raw bytes as integer).
    Per value: sqrt mod p and sqrt mod n (level 1), then sqrt of
    each level-1 root again mod the same modulus (level 2).
  Family grid_integers (no control; whole-grid material):
    values (46): each of 21 rows' digit stream as decimal integer
    and row pairs as utf8be integer; whole-grid digit stream as
    decimal integer; whole-grid pairs as utf8be integer; token as
    base36 integer; grey digits as decimal integer.
    Per value: sqrt mod p and mod n, levels 1-2 as above.
  Family public_strings (no control):
    strings: token, prize address, compressed pubkey hex, mask
    example. Values: the same 5 lanes as extracts. sqrt mod p/n,
    levels 1-2.

SCALAR VARIANTS per root r mod m (ordered, locally deduped):
  r mod n, (-r) mod n, (m-r) mod n. (For m = n the last duplicates
  the second; for m = p it is the complementary root reduced.)
  Zero / out-of-range results are counted invalid by the harness.

COUNT BOUND (asserted): gate tests <= pubkey 4
  + extracts 5 sources*5 extracts*5 values*2 moduli*2 levels = 500
  + grid 46*2*2 = 184 + public 4*5*2*2 = 160  =>  <= 848.
  Scalar offers <= 3 per passed gate <= 2,544 <= cap 20,000, so
  truncated must be 0. Gate pass/fail counts are printed per family
  (counts only) so the ~1/2 residue rate is auditable against the
  controls: a real-source gate rate far from controls would be the
  only signal this lane could ever produce short of a hit, and it
  would still not be a key.

CI-only (workspace law: no local runs). Output is counts/hits only;
roots, scalars, hashes, extracts and keys are never printed. Exit
code is harness.run(...): 0 = exhausted, hits 0; 2 = hit (bare
"HIT", reproduced privately from the deterministic order above:
families pubkey_public, real, control_M, control_G, control_N,
control_shuffled, grid_integers, public_strings; within a family
the source/extract/value/modulus/level order stated above).
"""
import hashlib
import os
import random
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

P, N = harness.P, harness.N
TARGET_X = harness.TARGET_X
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")
GREY_DIGITS = "10219675314392290314"
TOKEN = "9vw04"
CAP = 20000
MODULI = (("p", P), ("n", N))
VALUE_LANES = ("sha256", "sha256d", "sha1", "md5", "utf8be")
GATE_TESTS = [0]
GATE_BOUND = 848


# --- Tonelli-Shanks, gates first ------------------------------------

def legendre(a, m):
    """0 if a=0, 1 if residue, m-1 if non-residue (m prime)."""
    return pow(a % m, (m - 1) // 2, m)


def tonelli_shanks(a, m):
    """Root r with r^2 = a (mod prime m), or None if non-residue.

    Gate first: the Legendre test decides existence before any
    root extraction. General algorithm (needed for n = 1 mod 4);
    the m = 3 (mod 4) closed form is the p-lane special case.
    """
    a %= m
    if a == 0:
        return 0
    if legendre(a, m) != 1:
        return None
    if m % 4 == 3:
        r = pow(a, (m + 1) // 4, m)
    else:
        q, s = m - 1, 0
        while q % 2 == 0:
            q //= 2
            s += 1
        z = 2
        while legendre(z, m) != m - 1:
            z += 1
        c = pow(z, q, m)
        r = pow(a, (q + 1) // 2, m)
        t = pow(a, q, m)
        mm = s
        while t != 1:
            i, t2 = 1, t * t % m
            while t2 != 1:
                t2 = t2 * t2 % m
                i += 1
                assert i < mm, "tonelli loop bound"
            b = pow(c, 1 << (mm - i - 1), m)
            r = r * b % m
            c = b * b % m
            t = t * c % m
            mm = i
    assert r * r % m == a, "root verification"
    return r


def self_test():
    """Small-prime known answers + the pubkey decompression fact.

    sqrt(2) mod 7 in {3,4}; 3 is a non-residue mod 7 (squares
    1,2,4). sqrt(2) mod 17 in {6,11} (17 = 1 mod 4: exercises the
    general loop). sqrt(x^3+7) mod p, odd root chosen, is the
    public y: asserted on-curve and odd, never printed.
    """
    r = tonelli_shanks(2, 7)
    assert r in (3, 4) and r * r % 7 == 2, "sqrt2 mod7"
    assert tonelli_shanks(3, 7) is None, "non-residue mod7"
    r = tonelli_shanks(2, 17)
    assert r in (6, 11) and r * r % 17 == 2, "sqrt2 mod17"
    assert tonelli_shanks(3, 17) is None, "non-residue mod17"
    assert tonelli_shanks(0, P) == 0, "sqrt0"
    rhs = (pow(TARGET_X, 3, P) + 7) % P
    y = tonelli_shanks(rhs, P)
    assert y is not None, "rhs must be a residue: point is on curve"
    if y % 2 == 0:
        y = P - y
    assert y % 2 == 1, "compressed prefix 03 means odd y"
    assert y * y % P == rhs, "y on curve"
    print("tonelli_self_test=ok")


# --- Grid / extracts -------------------------------------------------

def load_rows():
    with open(os.path.join(REPO, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), \
        "grid shape"
    return rows


ROWS = load_rows()
PAIRS = [(row[i], int(row[i + 1]))
         for row in ROWS for i in range(0, 50, 2)]
assert len(PAIRS) == 525, "pair count"
GRID_LETTERS = [letter for letter, _d in PAIRS]


def digits_for(letter):
    digits = [d for ltr, d in PAIRS if ltr == letter]
    assert len(digits) == 20, "digit count"
    return digits


def extract_nextmatch(digits):
    picked, ptr = [], 0
    for k in range(20):
        d = digits[k % len(digits)]
        for step in range(525):
            idx = (ptr + step) % 525
            if PAIRS[idx][1] == d:
                break
        else:
            raise AssertionError("next-match search bound")
        picked.append(PAIRS[idx][0])
        ptr = (idx + 1) % 525
    return "".join(picked)


def extract_cursor(digits):
    picked, cursor = [], 0
    for k in range(20):
        cursor = (cursor + digits[k % len(digits)] + 1) % 525
        picked.append(GRID_LETTERS[cursor])
    return "".join(picked)


def extracts_for(letter, digits):
    """Ordered best-extract strings for one source. Never printed."""
    nxt = extract_nextmatch(digits)
    out = OrderedDict([
        ("digits20", "".join(str(d) for d in digits)),
        ("pairs40", "".join(letter + str(d) for d in digits)),
        ("nextmatch20", nxt),
        ("cursor20", extract_cursor(digits)),
        ("mask36", nxt[:6] + TOKEN + nxt + TOKEN),
    ])
    assert len(out["mask36"]) == 36, "mask36 length"
    return out


def value_of(text, lane):
    """Integer value of an extract/string under one lane."""
    if lane == "utf8be":
        return int.from_bytes(text.encode(), "big")
    return harness.derive(text, lane)


# --- Gate + offer machinery ------------------------------------------

def offer_root(h, family, root, modulus, counters):
    """Offer the 3 declared scalar variants of one verified root."""
    seen = []
    for cand in (root % N, (-root) % N, (modulus - root) % N):
        if cand not in seen:
            seen.append(cand)
    counters["offers"] += len(seen)
    h.check_scalars(seen, family)


def gate_and_offer(h, family, value, modulus, counters, levels=2):
    """Legendre gate, then root scalars; recurse one sqrt level.

    Level 2 is sqrt(root) mod the same modulus, gated identically:
    it exists only if the level-1 root is itself a residue.
    """
    GATE_TESTS[0] += 1
    assert GATE_TESTS[0] <= GATE_BOUND, "gate bound"
    counters["gate_tests"] += 1
    root = tonelli_shanks(value, modulus)
    if root is None:
        counters["gate_no"] += 1
        return
    counters["gate_ok"] += 1
    offer_root(h, family, root, modulus, counters)
    if levels > 1:
        gate_and_offer(h, family, root, modulus, counters,
                       levels - 1)


def run_values(h, family, values, counters, levels=2):
    for value in values:
        for _name, modulus in MODULI:
            gate_and_offer(h, family, value, modulus, counters,
                           levels)


def report_counters(family, counters):
    print("gates family={} gate_tests={} gate_ok={} "
          "gate_no={} offers={}".format(
              family, counters["gate_tests"], counters["gate_ok"],
              counters["gate_no"], counters["offers"]))


def new_counters():
    return {"gate_tests": 0, "gate_ok": 0, "gate_no": 0,
            "offers": 0}


# --- Families ----------------------------------------------------------

def pubkey_runner(h):
    counters = new_counters()
    rhs = (pow(TARGET_X, 3, P) + 7) % P
    # sqrt(rhs) mod p is y (public decompression), offered once for
    # closure; sqrt(x) is an arbitrary field element. Level 1 only:
    # iterating sqrt on y would be a new invented lane, not closure.
    run_values(h, "pubkey_public", [TARGET_X, rhs], counters,
               levels=1)
    assert counters["gate_tests"] == 4, "pubkey gate count"
    report_counters("pubkey_public", counters)


def source_runner(family, letter, digits):
    def run(h):
        counters = new_counters()
        for _name, text in extracts_for(letter, digits).items():
            values = [value_of(text, lane) for lane in VALUE_LANES]
            run_values(h, family, values, counters)
        report_counters(family, counters)
    return run


def grid_values():
    values = []
    for row in ROWS:
        values.append(int("".join(row[i + 1]
                                  for i in range(0, 50, 2))))
        values.append(int.from_bytes(row.encode(), "big"))
    all_digits = "".join(str(d) for _l, d in PAIRS)
    values.append(int(all_digits))
    values.append(int.from_bytes("".join(ROWS).encode(), "big"))
    values.append(int(TOKEN, 36))
    values.append(int(GREY_DIGITS))
    assert len(values) == 46, "grid value count"
    return values


def grid_runner(h):
    counters = new_counters()
    run_values(h, "grid_integers", grid_values(), counters)
    report_counters("grid_integers", counters)


def public_runner(h):
    counters = new_counters()
    strings = [TOKEN,
               "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
               harness.TARGET_PUB,
               "******9vw04********************9vw04"]
    for text in strings:
        values = [value_of(text, lane) for lane in VALUE_LANES]
        run_values(h, "public_strings", values, counters)
    report_counters("public_strings", counters)


def main():
    self_test()
    grey = digits_for("O")
    assert "".join(str(d) for d in grey) == GREY_DIGITS, "grey digits"
    shuffled = list(grey)
    random.Random(20261211).shuffle(shuffled)
    families = OrderedDict([
        ("pubkey_public", pubkey_runner),
        ("real", source_runner("real", "O", grey)),
        ("control_M", source_runner("control_M", "M",
                                    digits_for("M"))),
        ("control_G", source_runner("control_G", "G",
                                    digits_for("G"))),
        ("control_N", source_runner("control_N", "N",
                                    digits_for("N"))),
        ("control_shuffled", source_runner("control_shuffled", "O",
                                           shuffled)),
        ("grid_integers", grid_runner),
        ("public_strings", public_runner),
    ])
    rc = harness.Harness(cap=CAP).run(families)
    print("gate_tests_total={} gate_bound={}".format(
        GATE_TESTS[0], GATE_BOUND))
    return rc


if __name__ == "__main__":
    sys.exit(main())
