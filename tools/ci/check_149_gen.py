#!/usr/bin/env python3
"""Agent 149: encrypted/encoded-payload hypothesis for the digit stream.

Statistics only. No oracle candidates, no candidate strings printed.
Question: could the 525 grid digits (row-major, letters stripped) be
(a) ciphertext / hash / random bytes rendered as decimal digits, or
(b) encoded plaintext (ASCII-decimal, A1Z26, base-conversion forms)?

Natural ciphertext renderings are iid uniform digits (rejection
sampling, proper base conversion) or nearly so (naive byte%10 /
nibble%10, small known biases). Encoded plaintext has block
constraints (fixed-width forms) or strongly non-uniform digit
statistics (variable-length forms). Both families are simulated at
the real length n=525 and every metric of the real stream is scored
against the same-n null distribution, so plugin-entropy bias at
order 2-3 (contexts 100 / 1000 vs n=525) cancels in the comparison.

Pre-registered cap: <=20,000 simulated streams total, truncated=0
(asserted). Replicates: iid 3000, permutation-of-real 3000,
byte_mod10 1500, nibble_mod10 1500, ascii3_zeropad 1500,
ascii_variable 1500, a1z26_2digit 1500 = 13,500.
Fixed seeds. Stdlib only.

Usage (CI):  python tools/ci/check_149_gen.py [path/to/grid.txt]
"""

import bz2
import math
import random
import statistics
import sys
import zlib
from collections import Counter
from pathlib import Path

N = 525
CAP = 20000
BASE_SEED = 149149
P_PHASE = 17  # letter P in the 26-cycle, 0-based (agent 076)

METRICS = (
    "marginal_chi2",
    "h0_bits",
    "h_cond1_bits",
    "h_cond2_bits",
    "h_cond3_bits",
    "h_step_mod_bits",
    "step_chi2",
    "plus1_mod",
    "share34_mod",
    "lag_eq_1",
    "lag_eq_2",
    "lag_eq_3",
    "autocorr1",
    "distinct_bigram",
    "distinct_trigram",
    "distinct_4gram",
    "collide_4gram",
    "lz78_phrases",
    "zlib_len",
    "bz2_len",
    "p_distinct",
    "p_best5arc_frac",
    "frac_3block_ascii",
    "frac_2block_a1z26",
    "frac_2block_b58idx",
)


def load_digits(path):
    text = Path(path).read_text(encoding="utf-8")
    return [int(ch) for ch in text if ch.isdigit()]


def entropy_from_counter(counter, total):
    h = 0.0
    for c in counter.values():
        p = c / total
        h -= p * math.log2(p)
    return h


def cond_entropy(d, order):
    """Plugin H(next | previous `order` digits), bits. Biased low at
    order>=2 for n=525; used only against same-n simulated nulls."""
    joint = Counter()
    context = Counter()
    for i in range(order, len(d)):
        ctx = tuple(d[i - order:i])
        joint[(ctx, d[i])] += 1
        context[ctx] += 1
    total = len(d) - order
    return entropy_from_counter(joint, total) - \
        entropy_from_counter(context, total)


def lz78_phrases(d):
    seen = set()
    phrases = 0
    i = 0
    n = len(d)
    while i < n:
        j = i + 1
        while j <= n and tuple(d[i:j]) in seen:
            j += 1
        seen.add(tuple(d[i:j]))
        phrases += 1
        i = j
    return phrases


def best_arc_frac(digits, arc=5):
    counts = [0] * 10
    for x in digits:
        counts[x] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits)


def metrics(d):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    exp = n / 10.0
    marginal_chi2 = sum((c - exp) ** 2 / exp for c in counts)

    steps = [(d[i + 1] - d[i]) % 10 for i in range(n - 1)]
    step_counts = [0] * 10
    for s in steps:
        step_counts[s] += 1
    sexp = len(steps) / 10.0
    step_chi2 = sum((c - sexp) ** 2 / sexp for c in step_counts)

    mean = sum(d) / n
    var = sum((x - mean) ** 2 for x in d) / n
    cov1 = sum((d[i] - mean) * (d[i + 1] - mean)
               for i in range(n - 1)) / (n - 1)
    autocorr1 = cov1 / var if var > 0 else 0.0

    def distinct(k):
        return len(set(tuple(d[i:i + k]) for i in range(n - k + 1)))

    grams4 = Counter(tuple(d[i:i + 4]) for i in range(n - 3))
    collide4 = sum(c * (c - 1) // 2 for c in grams4.values())

    raw = "".join(str(x) for x in d).encode("ascii")

    blocks3 = [d[i] * 100 + d[i + 1] * 10 + d[i + 2]
               for i in range(0, n - 2, 3)]
    blocks2 = [d[i] * 10 + d[i + 1] for i in range(0, n - 1, 2)]
    p_digits = d[P_PHASE::26]

    return {
        "marginal_chi2": marginal_chi2,
        "h0_bits": entropy_from_counter(Counter(d), n),
        "h_cond1_bits": cond_entropy(d, 1),
        "h_cond2_bits": cond_entropy(d, 2),
        "h_cond3_bits": cond_entropy(d, 3),
        "h_step_mod_bits": entropy_from_counter(Counter(steps),
                                                len(steps)),
        "step_chi2": step_chi2,
        "plus1_mod": step_counts[1],
        "share34_mod": (step_counts[3] + step_counts[4] +
                        step_counts[6] + step_counts[7]) / len(steps),
        "lag_eq_1": sum(1 for i in range(n - 1) if d[i] == d[i + 1]),
        "lag_eq_2": sum(1 for i in range(n - 2) if d[i] == d[i + 2]),
        "lag_eq_3": sum(1 for i in range(n - 3) if d[i] == d[i + 3]),
        "autocorr1": autocorr1,
        "distinct_bigram": distinct(2),
        "distinct_trigram": distinct(3),
        "distinct_4gram": len(grams4),
        "collide_4gram": collide4,
        "lz78_phrases": lz78_phrases(d),
        "zlib_len": len(zlib.compress(raw, 9)),
        "bz2_len": len(bz2.compress(raw, 9)),
        "p_distinct": len(set(p_digits)),
        "p_best5arc_frac": best_arc_frac(p_digits),
        "frac_3block_ascii": sum(1 for b in blocks3
                                 if 32 <= b <= 126) / len(blocks3),
        "frac_2block_a1z26": sum(1 for b in blocks2
                                 if 1 <= b <= 26) / len(blocks2),
        "frac_2block_b58idx": sum(1 for b in blocks2
                                  if b <= 57) / len(blocks2),
    }


# --- Generators: (rng, real_digits) -> list[int] of length N ---

def gen_iid(rng, real):
    return [rng.randrange(10) for _ in range(N)]


def gen_permutation(rng, real):
    out = list(real)
    rng.shuffle(out)
    return out


def gen_byte_mod10(rng, real):
    # Naive ciphertext rendering: uniform byte mod 10.
    # Bias: digits 0-5 get 26/256, digits 6-9 get 25/256.
    return [rng.randrange(256) % 10 for _ in range(N)]


def gen_nibble_mod10(rng, real):
    # Naive hex-nibble rendering: uniform nibble mod 10.
    # Bias: digits 0-5 get 2/16, digits 6-9 get 1/16.
    return [rng.randrange(16) % 10 for _ in range(N)]


def gen_ascii3(rng, real):
    # Encoded plaintext: uniform printable ASCII, zero-padded 3-digit
    # decimal codes concatenated, truncated to N digits.
    out = []
    while len(out) < N:
        code = rng.randrange(32, 127)
        out.extend((code // 100, (code // 10) % 10, code % 10))
    return out[:N]


def gen_ascii_variable(rng, real):
    # Encoded plaintext: uniform printable ASCII, unpadded decimal
    # codes concatenated (2-3 digits each), truncated to N.
    out = []
    while len(out) < N:
        out.extend(int(ch) for ch in str(rng.randrange(32, 127)))
    return out[:N]


def gen_a1z26(rng, real):
    # Encoded plaintext: uniform letters as zero-padded 01-26.
    out = []
    while len(out) < N:
        code = rng.randrange(1, 27)
        out.extend((code // 10, code % 10))
    return out[:N]


MODELS = (
    ("iid_uniform", gen_iid, 3000),
    ("permutation_of_real", gen_permutation, 3000),
    ("byte_mod10", gen_byte_mod10, 1500),
    ("nibble_mod10", gen_nibble_mod10, 1500),
    ("ascii3_zeropad", gen_ascii3, 1500),
    ("ascii_variable", gen_ascii_variable, 1500),
    ("a1z26_2digit", gen_a1z26, 1500),
)


def block_validity_table(d):
    """Deterministic fixed-width encoding feasibility, every offset.
    Counts only; decoded content is never printed."""
    print("fixed-width block validity (valid/total per offset):")
    specs = (
        ("ascii3_032_126", 3, lambda b: 32 <= b <= 126),
        ("byte_dec_000_255", 3, lambda b: b <= 255),
        ("a1z26_01_26", 2, lambda b: 1 <= b <= 26),
        ("base58idx_00_57", 2, lambda b: b <= 57),
        ("ascii2_32_99", 2, lambda b: 32 <= b <= 99),
    )
    for name, width, ok in specs:
        for offset in range(width):
            blocks = []
            i = offset
            while i + width <= len(d):
                value = 0
                for k in range(width):
                    value = value * 10 + d[i + k]
                blocks.append(value)
                i += width
            valid = sum(1 for b in blocks if ok(b))
            print("  %-16s offset=%d valid=%d/%d frac=%.4f"
                  % (name, offset, valid, len(blocks),
                     valid / len(blocks)))


def analytic(real_m):
    """Closed-form contradiction / capacity accounting."""
    print("analytic (iid-uniform ciphertext-digit model):")
    # Exact count of length-525 digit strings with no equal digits at
    # lags 1-3: first three all distinct (10*9*8), each later digit
    # excludes the previous three distinct values (7 choices).
    log10_p_lag123 = (math.log10(10 * 9 * 8) + 522 * math.log10(7)
                      - 525)
    print("  log10 P(no equal digits at lags 1,2,3) = %.2f"
          % log10_p_lag123)
    # +1 mod-10 step count: Binomial(524, 0.1), observed from metrics.
    k = int(real_m["plus1_mod"])
    tail = sum(math.comb(524, j) * 0.1 ** j * 0.9 ** (524 - j)
               for j in range(k + 1))
    print("  plus1_mod observed=%d expected=%.1f "
          "log10 P(X<=observed) = %.2f"
          % (k, 524 * 0.1, math.log10(tail)))
    print("  expected equal-digit count per lag 1-3: ~%.1f, observed 0"
          % (524 * 0.1))
    print("capacity accounting (bits):")
    print("  unconstrained 525 digits: %.1f" % (525 * math.log2(10)))
    print("  lag1-3-ban constrained:   %.1f "
          "(log2(720) + 522*log2(7); rate %.4f bits/digit)"
          % (math.log2(720) + 522 * math.log2(7),
             (math.log2(720) + 522 * math.log2(7)) / 525))
    print("  P-phase 5-of-10 restriction, 20 positions: "
          "%.1f bits if independent" % (20 * math.log2(2)))
    print("  256-bit payload fits either capacity; capacity is not "
          "the objection, distributional shape is")


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(
            Path(__file__).resolve().parents[2] / "data" / "grid.txt"
        )
    real = load_digits(grid_path)
    assert len(real) == N, "expected 525 digits, got %d" % len(real)

    total_sims = sum(reps for _, _, reps in MODELS)
    assert total_sims <= CAP, "pre-registered cap exceeded"
    truncated = 0

    real_m = metrics(real)
    # Parse sanity vs agent-076 exact fingerprint.
    assert real_m["lag_eq_1"] == 0
    assert real_m["lag_eq_2"] == 0
    assert real_m["lag_eq_3"] == 0
    assert real_m["plus1_mod"] == 6
    assert real_m["p_distinct"] == 5

    print("agent-149 encrypted/encoded-payload entropy+structure tests")
    print("stream_length=%d simulated_streams=%d cap=%d truncated=%d"
          % (N, total_sims, CAP, truncated))
    print("real metrics:")
    for name in METRICS:
        print("  %-22s %.4f" % (name, real_m[name]))
    print()
    block_validity_table(real)
    print()
    analytic(real_m)
    print()
    print("pctile_le = fraction of simulated streams with metric "
          "<= real; *** = pctile <=0.005 or >=0.995")

    for index, (name, gen, reps) in enumerate(MODELS):
        rng = random.Random(BASE_SEED + index)
        samples = {metric: [] for metric in METRICS}
        for _ in range(reps):
            stream = gen(rng, real)
            assert len(stream) == N
            m = metrics(stream)
            for metric in METRICS:
                samples[metric].append(m[metric])
        print()
        print("== %s (reps=%d seed=%d) ==" % (name, reps,
                                              BASE_SEED + index))
        extreme = []
        for metric in METRICS:
            values = samples[metric]
            mean = statistics.fmean(values)
            sd = statistics.pstdev(values)
            pctile = sum(1 for v in values
                         if v <= real_m[metric]) / len(values)
            flag = ""
            if pctile <= 0.005 or pctile >= 0.995:
                flag = " ***"
                extreme.append(metric)
            print("  %-22s real=%10.4f mean=%10.4f sd=%8.4f "
                  "pctile_le=%.4f%s"
                  % (metric, real_m[metric], mean, sd, pctile, flag))
        print("  extreme-tail metrics (%d): %s"
              % (len(extreme), ", ".join(extreme) if extreme else "none"))

    print()
    print("done: statistics only, oracle_checked=0 hits=0 "
          "simulated=%d truncated=%d" % (total_sims, truncated))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
