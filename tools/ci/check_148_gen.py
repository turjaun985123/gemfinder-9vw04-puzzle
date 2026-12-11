#!/usr/bin/env python3
"""Seat 148, batch 15, Round 2: low-discrepancy / deterministic
digit generators vs the real 525-digit fingerprint. Statistics only:
no oracle candidates, no candidate strings or keys printed.

Pre-registered parameter grid (fixed in experiments/batch-15/
agent-148.md before any run; generated streams hard-capped at
20,000, truncated must print 0):

  vdc        van der Corput radical inverse, base in {2,3,5,7,10},
             start n0 in {0,1,2,3,5,10,26,100,525,1000},
             extraction {floor(10x), round(10x) mod 10},
             direction {forward, reversed stream}        =    200
  kronecker  digit = extract(frac(n*alpha + beta)), n = 0..524
             named alpha (10) x beta {0,.1,...,.9} (10)
               x extraction {floor, round} x dir {fwd, rev} =  400
             plus alpha grid m/1000, m = 1..999, beta 0,
               floor, forward                               =  999
  constants  decimal digits after the point of
             {pi, e, sqrt2, sqrt3, phi}, offsets 0..999     = 5000
  beatty     floor(n*alpha + beta) mod 10 (and ceil variant)
             named alpha (5) x beta {0, 0.5, 1} x {floor, ceil} = 30
             plus alpha grid m/100, m = 250..450, beta 0, floor = 201
  walks      d_{i+1} = d_i + step_i (mod 10), d0 in 0..9
             step tuples of period 1..4 over {-4,-3,3,4}
               (4+16+64+256 = 340 tuples) x d0              = 3400
             plus period-2 tuples over all mod-10 steps
               (10x10) x d0                                 = 1000
  total generated                                            11230

Fingerprint per stream (length 525, same definitions as seat 076):
lag-1/2/3 equality counts, mod-10 step counts (+1, -1, share of
steps in {3,4,6,7} mod 10, step L1 vs real), marginal count range,
P-phase (index 17 mod 26) distinct digits and best 5-/6-arc cover.

Hard gates (pre-registered): lag1=lag2=lag3=0; plus1_mod <= 12;
share34 >= real share34 - 0.05; p_distinct <= 5; p_best6arc = 1.0;
count_range <= real count_range + 5; sign balance: signed +3/+4
share and signed -3/-4 share each >= 0.10 (real has both signs;
a one-directional rotation/Beatty stream has exactly one of them
equal to 0, by construction). A family is interesting only
if some stream clears ALL seven gates; best-of-family score is reported
with its parameter label (generator parameters are statistics, not
candidates) so multiplicity is visible.

Score (lower = closer to real, fixed weights):
  (lag1+lag2+lag3)/52 + |plus1-6|/52 + |minus1-28|/52
  + |share34-real|/0.1 + |p_distinct-5|/2 + (1-p_best6arc)/0.2
  + count_range/20 + step_l1/0.5
  + |plus34_share-real|/0.1 + |minus34_share-real|/0.1
Real stream scores count_range/20 only, by construction.

Exact equality of a generated stream with the real digit stream is
counted (count only, stream never printed). Pure stdlib.
Usage (CI): python3 tools/ci/check_148_gen.py [path/to/grid.txt]
"""

import math
import statistics
import sys
from fractions import Fraction
from pathlib import Path

N = 525
CAP = 20000
P_PHASE = 17  # letter P phase in the 26-cycle (seat 076 convention)


def load_digits(path):
    text = Path(path).read_text(encoding="utf-8")
    return [int(ch) for ch in text if ch.isdigit()]


def best_arc_frac(digits, arc):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = max(
        sum(counts[(s + k) % 10] for k in range(arc)) for s in range(10)
    )
    return best / len(digits)


def fingerprint(d, real_step_mod=None):
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    plus34 = 0
    minus34 = 0
    for i in range(len(d) - 1):
        step = d[i + 1] - d[i]
        step_mod[step % 10] += 1
        if step in (3, 4):
            plus34 += 1
        elif step in (-3, -4):
            minus34 += 1
    p_sub = d[P_PHASE::26]
    fp = {
        "lag1": sum(1 for i in range(N - 1) if d[i] == d[i + 1]),
        "lag2": sum(1 for i in range(N - 2) if d[i] == d[i + 2]),
        "lag3": sum(1 for i in range(N - 3) if d[i] == d[i + 3]),
        "plus1": step_mod[1],
        "minus1": step_mod[9],
        "share34": (step_mod[3] + step_mod[4] + step_mod[6]
                    + step_mod[7]) / (N - 1),
        "count_range": max(counts) - min(counts),
        "p_distinct": len(set(p_sub)),
        "p_best5": best_arc_frac(p_sub, 5),
        "p_best6": best_arc_frac(p_sub, 6),
        "plus34_share": plus34 / (N - 1),
        "minus34_share": minus34 / (N - 1),
        "step_mod": step_mod,
        "counts": counts,
    }
    if real_step_mod is None:
        fp["step_l1"] = 0.0
    else:
        fp["step_l1"] = sum(
            abs(step_mod[k] - real_step_mod[k]) for k in range(10)
        ) / (N - 1)
    return fp


def score(fp, real):
    return (
        (fp["lag1"] + fp["lag2"] + fp["lag3"]) / 52.0
        + abs(fp["plus1"] - 6) / 52.0
        + abs(fp["minus1"] - 28) / 52.0
        + abs(fp["share34"] - real["share34"]) / 0.1
        + abs(fp["p_distinct"] - 5) / 2.0
        + (1.0 - fp["p_best6"]) / 0.2
        + fp["count_range"] / 20.0
        + fp["step_l1"] / 0.5
        + abs(fp["plus34_share"] - real["plus34_share"]) / 0.1
        + abs(fp["minus34_share"] - real["minus34_share"]) / 0.1
    )


def gates_ok(fp, real):
    """Tuple of the seven pre-registered hard gates, docstring order."""
    return (
        fp["lag1"] == 0 and fp["lag2"] == 0 and fp["lag3"] == 0,
        fp["plus1"] <= 12,
        fp["share34"] >= real["share34"] - 0.05,
        fp["p_distinct"] <= 5,
        fp["p_best6"] == 1.0,
        fp["count_range"] <= real["count_range"] + 5,
        fp["plus34_share"] >= 0.10 and fp["minus34_share"] >= 0.10,
    )


# --- Generators: each yields (label, stream list of 525 digits) ---

def radical_inverse(n, base):
    x = Fraction(0)
    place = Fraction(1, base)
    while n:
        x += place * (n % base)
        n //= base
        place /= base
    return x


def extract_frac(x, mode):
    """x is a Fraction in [0,1). floor or round extraction to a digit."""
    if mode == "floor":
        return int(x * 10)
    return int(x * 10 + Fraction(1, 2)) % 10


def gen_vdc():
    for base in (2, 3, 5, 7, 10):
        for n0 in (0, 1, 2, 3, 5, 10, 26, 100, 525, 1000):
            xs = [radical_inverse(n0 + i, base) for i in range(N)]
            for mode in ("floor", "round"):
                stream = [extract_frac(x, mode) for x in xs]
                label = "vdc b=%d n0=%d %s" % (base, n0, mode)
                yield label + " fwd", stream
                yield label + " rev", stream[::-1]


NAMED_ALPHA = (
    ("phi-1", (math.sqrt(5) - 1) / 2),
    ("1/phi2", (3 - math.sqrt(5)) / 2),
    ("sqrt2-1", math.sqrt(2) - 1),
    ("sqrt2/2", math.sqrt(2) / 2),
    ("sqrt3-1", math.sqrt(3) - 1),
    ("pi-3", math.pi - 3),
    ("1/pi", 1 / math.pi),
    ("e-2", math.e - 2),
    ("ln2", math.log(2)),
    ("gamma", 0.5772156649015329),
)


def gen_kronecker():
    for name, alpha in NAMED_ALPHA:
        for b10 in range(10):
            beta = b10 / 10.0
            xs = [(i * alpha + beta) % 1.0 for i in range(N)]
            for mode in ("floor", "round"):
                if mode == "floor":
                    stream = [int(x * 10) % 10 for x in xs]
                else:
                    stream = [int(x * 10 + 0.5) % 10 for x in xs]
                label = "kron %s beta=%.1f %s" % (name, beta, mode)
                yield label + " fwd", stream
                yield label + " rev", stream[::-1]
    for m in range(1, 1000):
        # Exact rational rotation alpha = m/1000, beta 0, floor.
        stream = [((i * m) % 1000) // 100 for i in range(N)]
        yield "kron alpha=%d/1000" % m, stream


def _arctan_inv_scaled(q, scale):
    """arctan(1/q) * scale by integer series (Machin)."""
    total = 0
    term = scale // q
    q2 = q * q
    k = 1
    sign = 1
    while term:
        total += sign * (term // (2 * k - 1))
        term //= q2
        k += 1
        sign = -sign
    return total


def constant_digits():
    """First 1600 decimal digits after the point, exact integer math.

    100 guard digits are computed and discarded so series truncation
    cannot contaminate the reported digits.
    """
    keep = 1600
    scale = 10 ** (keep + 100)
    pi_scaled = (16 * _arctan_inv_scaled(5, scale)
                 - 4 * _arctan_inv_scaled(239, scale))
    e_scaled = 0
    term = scale
    k = 0
    while term:
        e_scaled += term
        k += 1
        term //= k
    roots = {
        "sqrt2": math.isqrt(2 * scale * scale),
        "sqrt3": math.isqrt(3 * scale * scale),
        "phi": (scale + math.isqrt(5 * scale * scale)) // 2,
    }
    out = {}
    for name, scaled in [("pi", pi_scaled), ("e", e_scaled)] + \
            sorted(roots.items()):
        frac = scaled % scale
        digits = [int(ch) for ch in str(frac).zfill(keep + 100)]
        out[name] = digits[:keep]
    # Sanity anchors (public constants, not puzzle data).
    assert out["pi"][:6] == [1, 4, 1, 5, 9, 2]
    assert out["e"][:6] == [7, 1, 8, 2, 8, 1]
    assert out["sqrt2"][:6] == [4, 1, 4, 2, 1, 3]
    assert out["sqrt3"][:6] == [7, 3, 2, 0, 5, 0]
    assert out["phi"][:6] == [6, 1, 8, 0, 3, 3]
    return out


def gen_constants():
    for name, digits in sorted(constant_digits().items()):
        for offset in range(1000):
            yield "%s offset=%d" % (name, offset), digits[offset:offset + N]


NAMED_BEATTY = (
    ("phi", (1 + math.sqrt(5)) / 2),
    ("sqrt2", math.sqrt(2)),
    ("sqrt3", math.sqrt(3)),
    ("e", math.e),
    ("pi", math.pi),
)


def gen_beatty():
    for name, alpha in NAMED_BEATTY:
        for beta in (0.0, 0.5, 1.0):
            for mode in ("floor", "ceil"):
                if mode == "floor":
                    stream = [math.floor(i * alpha + beta) % 10
                              for i in range(N)]
                else:
                    stream = [math.ceil(i * alpha + beta) % 10
                              for i in range(N)]
                yield "beatty %s beta=%.1f %s" % (name, beta, mode), stream
    for m in range(250, 451):
        # alpha = m/100 exactly: floor(i*m/100) mod 10.
        stream = [((i * m) // 100) % 10 for i in range(N)]
        yield "beatty alpha=%d/100" % m, stream


def gen_walks():
    alphabet = (-4, -3, 3, 4)
    tuples = [()]
    for _period in range(4):
        tuples = [t + (s,) for t in tuples for s in alphabet]
        for steps in tuples:
            for d0 in range(10):
                stream = [d0]
                for i in range(N - 1):
                    stream.append((stream[-1] + steps[i % len(steps)]) % 10)
                yield "walk steps=%s d0=%d" % (steps, d0), stream
    for a in range(10):
        for b in range(10):
            for d0 in range(10):
                stream = [d0]
                for i in range(N - 1):
                    stream.append((stream[-1] + (a if i % 2 == 0 else b)) % 10)
                yield "walk2 steps=(%d,%d) d0=%d" % (a, b, d0), stream


FAMILIES = (
    ("vdc", gen_vdc),
    ("kronecker", gen_kronecker),
    ("constants", gen_constants),
    ("beatty", gen_beatty),
    ("walks", gen_walks),
)
EXPECTED = {"vdc": 200, "kronecker": 1399, "constants": 5000,
            "beatty": 231, "walks": 4400}


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(
            Path(__file__).resolve().parents[2] / "data" / "grid.txt"
        )
    real_digits = load_digits(grid_path)
    assert len(real_digits) == N, "expected 525 digits"
    real = fingerprint(real_digits)
    # Parse sanity vs seat 076's exact counts.
    assert real["lag1"] == 0 and real["lag2"] == 0 and real["lag3"] == 0
    assert real["plus1"] == 6 and real["minus1"] == 28
    assert real["p_distinct"] == 5 and real["p_best6"] == 1.0

    print("agent-148 low-discrepancy/deterministic generators "
          "vs real fingerprint (statistics only)")
    print("real counts=%s step_mod=%s" % (real["counts"], real["step_mod"]))
    print("real lag1=%d lag2=%d lag3=%d plus1=%d minus1=%d "
          "share34=%.4f count_range=%d p_distinct=%d p_best5=%.3f "
          "p_best6=%.3f score=%.4f"
          % (real["lag1"], real["lag2"], real["lag3"], real["plus1"],
             real["minus1"], real["share34"], real["count_range"],
             real["p_distinct"], real["p_best5"], real["p_best6"],
             score(real, real)))
    print("real plus34_share=%.4f minus34_share=%.4f"
          % (real["plus34_share"], real["minus34_share"]))
    print("gates: lag123=0 | plus1<=12 | share34>=real-0.05 | "
          "p_distinct<=5 | p_best6=1.0 | count_range<=real+5 | "
          "plus34>=0.10 and minus34>=0.10")

    generated = 0
    truncated = 0
    duplicates = 0
    exact_matches = 0
    seen = set()
    real_bytes = bytes(real_digits)
    for family, gen in FAMILIES:
        scores = []
        gate_counts = [0] * 7
        all_gates = 0
        fam_generated = 0
        fam_duplicates = 0
        best_label = None
        best_score = None
        min_lag_sum = None
        min_plus1 = None
        max_share34 = None
        min_p_distinct = None
        for label, stream in gen():
            assert len(stream) == N and all(0 <= d <= 9 for d in stream)
            generated += 1
            fam_generated += 1
            if generated > CAP:
                truncated += 1
                continue
            key = bytes(stream)
            if key == real_bytes:
                exact_matches += 1
            if key in seen:
                duplicates += 1
                fam_duplicates += 1
            else:
                seen.add(key)
            fp = fingerprint(stream, real["step_mod"])
            s = score(fp, real)
            scores.append(s)
            ok = gates_ok(fp, real)
            for j, flag in enumerate(ok):
                gate_counts[j] += 1 if flag else 0
            if all(ok):
                all_gates += 1
            if best_score is None or s < best_score:
                best_score = s
                best_label = label
            lag_sum = fp["lag1"] + fp["lag2"] + fp["lag3"]
            if min_lag_sum is None or lag_sum < min_lag_sum:
                min_lag_sum = lag_sum
            if min_plus1 is None or fp["plus1"] < min_plus1:
                min_plus1 = fp["plus1"]
            if max_share34 is None or fp["share34"] > max_share34:
                max_share34 = fp["share34"]
            if min_p_distinct is None or fp["p_distinct"] < min_p_distinct:
                min_p_distinct = fp["p_distinct"]
        assert fam_generated == EXPECTED[family], (
            "family %s generated %d, pre-registered %d"
            % (family, fam_generated, EXPECTED[family]))
        print("family=%s generated=%d duplicates=%d "
              "score_best=%.4f score_median=%.4f best_label=%s"
              % (family, fam_generated, fam_duplicates, best_score,
                 statistics.median(scores), best_label))
        print("  gates_ok lag123=%d plus1=%d share34=%d p_distinct=%d "
              "p_best6=%d marginal=%d sign_balance=%d all_seven=%d"
              % (gate_counts[0], gate_counts[1], gate_counts[2],
                 gate_counts[3], gate_counts[4], gate_counts[5],
                 gate_counts[6], all_gates))
        print("  extremes min_lag_sum=%d min_plus1=%d max_share34=%.4f "
              "min_p_distinct=%d"
              % (min_lag_sum, min_plus1, max_share34, min_p_distinct))

    print("total generated=%d unique=%d duplicates=%d truncated=%d "
          "cap=%d exact_stream_matches=%d oracle_checked=0 hits=0"
          % (generated, len(seen), duplicates, truncated, CAP,
             exact_matches))
    assert generated == sum(EXPECTED.values()) == 11230
    assert truncated == 0
    print("done: summary statistics only, no candidates, hits 0")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
