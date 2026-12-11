#!/usr/bin/env python3
"""Seat 173: BSGS interval arithmetic from a grey extraction (CI only).

Stats/arithmetic only. No candidate is generated, placed, completed, or
oracle-checked; the synthetic integers below are algebra self-tests with
no relation to the target key. Candidates checked: 0 by construction.

Verifies the exponent tables in experiments/batch-18/agent-173.md:
  1. WIF fragment geometry (prefix width, measure, union B/W) for
     L = 20/29/30/36/40, log2(58) exact.
  2. Suffix congruence: a known L-char WIF suffix fixes X mod 58^L;
     mod 2^L pins the checksum (exactly, for L >= 32, subject to a
     2^(32-L) range gate), mod 29^L pins k modulo 29^L, i.e. an
     arithmetic progression with t-range 2^(256 - L*log2(29)).
     Self-tested on synthetic X values, counts only.
  3. High/low/middle-bits and grey-digit numeric routes; thresholds
     for search width <= 2^90 (prefix 30 chars, measure 29 chars,
     high/low 166 bits, suffix 35 chars).
  4. Unknown-extraction union accounting: F candidates multiply the
     search width by F (missing bits grow by log2 F).
"""
import math

A = math.log2(58)          # 5.857981
B29 = math.log2(29)        # 4.857981
GREY = 10219675314392290314
TARGET = 90.0              # feasible search-width exponent (agent 046)


def close(x, y, tol=0.002):
    assert abs(x - y) < tol, f"{x} != {y}"


def prefix_width(L):
    """Conditional scalar interval width exponent, attainable L-prefix."""
    return (52 - L) * A - 40


def measure(L):
    """Expected matching-scalar count exponent for an L-char fragment."""
    return 256 - L * A


def union_BW(p, L):
    """(log2 interval count, log2 interval width) at placement p."""
    return 296 - (52 - p) * A, (52 - p - L) * A - 40


def suffix_search(L):
    """(log2 t-range incl. checksum multiplicity, BSGS cost exponent)."""
    s = 256 - L * B29 + max(0, 32 - L)
    return s, 1 + s / 2


def main():
    print(f"log2(58)={A:.6f} log2(29)={B29:.6f} log2(grey)={math.log2(GREY):.3f}")

    # 1. Fragment geometry / thresholds.
    for L in (20, 29, 30, 36, 40):
        print(f"L={L} prefixW=2^{prefix_width(L):.3f} "
              f"measure=2^{measure(L):.3f} "
              f"missing_prefix={max(0.0, prefix_width(L) - TARGET):.3f} "
              f"missing_measure={max(0.0, measure(L) - TARGET):.3f}")
    close(prefix_width(36), 53.728)
    close(prefix_width(20), 147.455)
    close(measure(20), 138.840)
    assert prefix_width(29) > TARGET >= prefix_width(30)   # 30 prefix chars
    assert measure(28) > TARGET >= measure(29)             # 29 by measure
    # Crossover B = W at p = (104 - L - 336/A)/2.
    for L, p_star in ((20, 13.321), (36, 5.321), (40, 3.321)):
        close((104 - L - 336 / A) / 2, p_star)
        b, w = union_BW(p_star, L)
        close(b, w, tol=0.01)
    b, w = union_BW(16, 20)
    close(b, 85.113); close(w, 53.728)                     # centred 20
    b, w = union_BW(9, 36)
    close(b, 44.107); close(w, 1.006)                      # latest scalar 36

    # 2. Suffix congruence, exponents + synthetic algebra self-test.
    for L in (20, 32, 34, 35, 36, 40):
        s, cost = suffix_search(L)
        print(f"suffix L={L} search=2^{s:.3f} bsgs_cost=2^{cost:.3f} "
              f"chk_gate=2^{min(0, 32 - L)} measure=2^{measure(L):.3f}")
    close(suffix_search(36)[0], 81.113)
    close(suffix_search(36)[1], 41.556)
    close(suffix_search(20)[0], 170.840)
    assert suffix_search(34)[0] > TARGET >= suffix_search(35)[0]  # 35 suffix
    # Synthetic: X = 0x80*2^296 + k*2^40 + 2^32 + chk, chk < 2^32.
    # Suffix L=36 must recover chk exactly and k mod 29^36.
    tested = 0
    for k in (1, 12345, 2**200 + 987654321, 2**255 - 123456789):
        for chk in (0, 1, 2**31 + 7, 2**32 - 1):
            x = 0x80 * 2**296 + k * 2**40 + 2**32 + chk
            r = x % 58**36
            chk_rec = (r - 2**32) % 2**36
            assert chk_rec == chk, "checksum recovery failed"
            # k*2^40 = r - 0x80*2^296 - 2^32 - chk (mod 29^36)
            rhs = (r - 0x80 * 2**296 - 2**32 - chk) % 29**36
            k_rec = rhs * pow(2**40, -1, 29**36) % 29**36
            assert k_rec == k % 29**36, "residue recovery failed"
            tested += 1
    print(f"suffix algebra self-test: {tested} synthetic cases OK")
    # L=20: checksum pinned only mod 2^20 -> 2^12 possibilities.
    assert 32 - 20 == 12

    # 3. High/low bits and numeric grey routes.
    assert 256 - 166 == 90                                 # 166 bits needed
    for name, bits in (("20 letters", 20 * math.log2(26)),
                       ("20 base58", 20 * A),
                       ("20 digits", 20 * math.log2(10)),
                       ("36 base58", 36 * A),
                       ("grey value", math.log2(GREY))):
        print(f"{name}: bits={bits:.3f} residual=2^{256 - bits:.3f} "
              f"missing={max(0.0, 256 - bits - TARGET):.3f}")
    close(20 * A, 117.160)
    close(math.log2(GREY), 63.148)
    close(58 * math.log2(10), 192.672)                     # decimal-prefix width
    close(math.log2(4392290314 - 1021967531), 31.650)      # grey halves span

    # 4. Unknown extraction: union over F candidates.
    for f in (1, 10, 210, 1000):
        width = prefix_width(36) + math.log2(f)
        print(f"36-prefix union F={f} width=2^{width:.3f} "
              f"cost=2^{1 + width / 2:.3f}")
    close(prefix_width(36) + math.log2(210), 61.442)
    # Expected gate passers, seat 138 pair-pattern estimate, restated.
    close(210 * (24 / 26) ** 18 * (9 / 10) ** 18 * (1 / 24) * (5 / 9),
          0.17, tol=0.02)
    # Suffix-36 analogue (uniform assumption): charset x checksum gate.
    close((24 / 26) ** 18 * (9 / 10) ** 18 / 16, 0.00222, tol=0.0002)

    print("candidates_checked=0 hits=0")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
