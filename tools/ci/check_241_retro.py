#!/usr/bin/env python3
"""Agent 241 (batch 25): key-first retrofit embedding A simulation.

Synthetic only. Each replicate draws a random 32-byte secret, builds
its compressed WIF in memory (Base58Check, 52 chars), embeds it into
a 525-digit grid by one of the pre-registered embedding-A variants,
fills the remaining digits by that variant's filler rule, and scores
only aggregate fingerprint metrics. The synthetic WIF, secret, grid
digits and slot positions are never printed, stored or checked
against any oracle. Output is variant names and counts/rates only.

Embedding A (this seat's operationalisation, fixed before any run):
the author has the WIF first and builds the grid around it by a
simple method. The letter cycle is fixed, so key information can
only enter through (a) digit values at key slots or (b) the choice
of key slots. Channel (b) with iid filler digits is distributionally
identical to the no-key iid control, so it is covered by that
control. Channel (a) variants:
  mod10  : 52 key slots, digit = Base58 index of WIF char mod 10
           (lossy; a lower bound on key-slot influence, not a
           decodable scheme on its own)
  pair   : 104 key slots, two decimal digits of the Base58 index
           00-57 per WIF char (the simple invertible scheme)
Slot layouts: random sample, step-10 arithmetic progression,
contiguous block, coloured-phase positions only (M/G/N/O phases,
the grey-map-like pick). Filler rules: iid uniform; lag-1..3
rejection (filler avoids previous 3 placed digits, key slots
forced); lag-1..3 with lookahead to a key slot within 3 ahead;
lag-1..3 plus +1 ban; balanced-row quotas; shuffle-bag of 10;
and one explicitly fitted positive control (lag ban + +1 ban +
|step| 3/4 preference) which is labelled fitted and can never
count as a prediction of embedding A.

Pre-registered pass bands (real values in brackets):
  lag123_zero      lag_eq_1 = lag_eq_2 = lag_eq_3 = 0        [0,0,0]
  asym_band        plus1_mod <= 12 and 18 <= minus1_mod <= 38
                   and plus1/(plus1+minus1) <= 0.25          [6, 28]
  share34_band     share34_mod >= 0.57                        [328/524]
  p_band           p_distinct <= 5                            [5]
  balanced_band    balanced_rows >= 12                        [15/21]
A variant PREDICTS the fingerprint only if every marginal band
rate >= 0.05 AND the joint all-five rate >= 0.01. Anything less is
"does not predict" (compatibility under extra fitted filler rules
is reported separately and is not prediction).

Cap: 15 variants x 1100 replicates = 16,500 sims <= 20,000,
asserted before running. Oracle checks: 0. Hits: 0 by design.

Usage (CI): python tools/ci/check_241_retro.py [path/to/grid.txt]
"""

import hashlib
import random
import statistics
import sys
from pathlib import Path

N_DIGITS = 525
CAP = 20000
REPS = 1100
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
P_PHASE = CYCLE.index("P")          # 17
COLOURED_PHASES = frozenset(CYCLE.index(c) for c in "MGNO")
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

# Pre-registered thresholds (see docstring; do not tune after a run).
MARGINAL_MIN = 0.05
JOINT_MIN = 0.01


# --- synthetic WIF (never printed) -----------------------------------------

def synthetic_wif_indices(rng):
    """Base58 indices of a random compressed WIF, as a list of 52 ints."""
    secret = bytes(rng.getrandbits(8) for _ in range(32))
    payload = b"\x80" + secret + b"\x01"
    check = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    raw = payload + check
    n = int.from_bytes(raw, "big")
    chars = []
    while n:
        n, r = divmod(n, 58)
        chars.append(r)
    chars.reverse()
    leading = len(raw) - len(raw.lstrip(b"\x00"))
    indices = [0] * leading + chars
    assert len(indices) == 52, "compressed WIF must be 52 chars"
    return indices


# --- fingerprint (definitions identical to seat 233) ------------------------

def fingerprint(d):
    n = len(d)
    step_mod = [0] * 10
    for i in range(n - 1):
        step_mod[(d[i + 1] - d[i]) % 10] += 1
    balanced = 0
    for r in range(21):
        row = d[r * 25:(r + 1) * 25]
        rc = [row.count(v) for v in range(10)]
        if min(rc) >= 2 and max(rc) <= 3:
            balanced += 1
    return {
        "lag_eq_1": sum(1 for i in range(n - 1) if d[i] == d[i + 1]),
        "lag_eq_2": sum(1 for i in range(n - 2) if d[i] == d[i + 2]),
        "lag_eq_3": sum(1 for i in range(n - 3) if d[i] == d[i + 3]),
        "plus1_mod": step_mod[1],
        "minus1_mod": step_mod[9],
        "share34_count": step_mod[3] + step_mod[4] + step_mod[6]
        + step_mod[7],
        "share34_mod": (step_mod[3] + step_mod[4] + step_mod[6]
                        + step_mod[7]) / (n - 1),
        "p_distinct": len(set(d[P_PHASE::26])),
        "balanced_rows": balanced,
    }


def bands(fp):
    denom = fp["plus1_mod"] + fp["minus1_mod"]
    return {
        "lag123_zero": (fp["lag_eq_1"] == 0 and fp["lag_eq_2"] == 0
                        and fp["lag_eq_3"] == 0),
        "asym_band": (fp["plus1_mod"] <= 12
                      and 18 <= fp["minus1_mod"] <= 38
                      and denom > 0
                      and fp["plus1_mod"] / denom <= 0.25),
        "share34_band": fp["share34_mod"] >= 0.57,
        "p_band": fp["p_distinct"] <= 5,
        "balanced_band": fp["balanced_rows"] >= 12,
    }


# --- slot layouts ------------------------------------------------------------

def slots_random(rng, k):
    return sorted(rng.sample(range(N_DIGITS), k))


def slots_step10(rng, k):
    assert k == 52
    offset = rng.randrange(10)
    return [offset + 10 * i for i in range(52)]


def slots_contiguous(rng, k):
    start = rng.randrange(N_DIGITS - k + 1)
    return list(range(start, start + k))


def slots_coloured(rng, k):
    pool = [i for i in range(N_DIGITS) if i % 26 in COLOURED_PHASES]
    assert len(pool) >= k
    return sorted(rng.sample(pool, k))


# --- filler rules -------------------------------------------------------------
# Each takes (rng, key) where key is a dict slot->digit, returns 525 digits.

def fill_iid(rng, key):
    return [key[i] if i in key else rng.randrange(10)
            for i in range(N_DIGITS)]


def _sequential(rng, key, lookahead=False, ban_plus1=False,
                prefer34=False):
    d = [None] * N_DIGITS
    for i in range(N_DIGITS):
        if i in key:
            d[i] = key[i]
            continue
        banned = set()
        for lag in (1, 2, 3):
            if i - lag >= 0:
                banned.add(d[i - lag])
            if lookahead and i + lag in key:
                banned.add(key[i + lag])
        if ban_plus1 and i > 0:
            banned.add((d[i - 1] + 1) % 10)
        allowed = [v for v in range(10) if v not in banned]
        assert allowed, "filler constraints unsatisfiable"
        if prefer34 and i > 0:
            weights = [4 if abs(v - d[i - 1]) in (3, 4) else 1
                       for v in allowed]
            d[i] = rng.choices(allowed, weights=weights)[0]
        else:
            d[i] = rng.choice(allowed)
    return d


def fill_lag123(rng, key):
    return _sequential(rng, key)


def fill_lag123_lookahead(rng, key):
    return _sequential(rng, key, lookahead=True)


def fill_lag123_plus1ban(rng, key):
    return _sequential(rng, key, lookahead=True, ban_plus1=True)


def fill_fitted_distance(rng, key):
    # Positive control only: fitted to the fingerprint by construction.
    return _sequential(rng, key, lookahead=True, ban_plus1=True,
                       prefer34=True)


def fill_balanced_rows(rng, key):
    d = [None] * N_DIGITS
    for r in range(21):
        lo, hi = r * 25, (r + 1) * 25
        target = [2] * 10
        for v in rng.sample(range(10), 5):
            target[v] = 3
        key_count = [0] * 10
        filler_slots = []
        for i in range(lo, hi):
            if i in key:
                d[i] = key[i]
                key_count[key[i]] += 1
            else:
                filler_slots.append(i)
        quota = [max(0, target[v] - key_count[v]) for v in range(10)]
        while sum(quota) > len(filler_slots):
            v = max(range(10), key=lambda x: quota[x])
            quota[v] -= 1
        while sum(quota) < len(filler_slots):
            v = min(range(10), key=lambda x: quota[x] + key_count[x])
            quota[v] += 1
        bag = []
        for v in range(10):
            bag.extend([v] * quota[v])
        rng.shuffle(bag)
        for i, v in zip(filler_slots, bag):
            d[i] = v
    return d


def fill_shuffle_bag(rng, key):
    bag = []
    d = []
    for i in range(N_DIGITS):
        if i in key:
            d.append(key[i])
            continue
        if not bag:
            bag = list(range(10))
            rng.shuffle(bag)
        d.append(bag.pop())
    return d


# --- variants ------------------------------------------------------------------
# (name, encoding, layout, filler, fitted?)  encoding None = no-key control.

VARIANTS = [
    ("control_iid_nokey", None, None, fill_iid, False),
    ("control_lag123_nokey", None, None, fill_lag123, False),
    ("A_mod10_random_iid", "mod10", slots_random, fill_iid, False),
    ("A_mod10_step10_iid", "mod10", slots_step10, fill_iid, False),
    ("A_mod10_contiguous_iid", "mod10", slots_contiguous, fill_iid,
     False),
    ("A_mod10_coloured_iid", "mod10", slots_coloured, fill_iid, False),
    ("A_pair104_random_iid", "pair", slots_random, fill_iid, False),
    ("A_pair104_contiguous_iid", "pair", slots_contiguous, fill_iid,
     False),
    ("A_mod10_random_lag123", "mod10", slots_random, fill_lag123,
     False),
    ("A_pair104_random_lag123", "pair", slots_random, fill_lag123,
     False),
    ("A_mod10_random_lag123_lookahead", "mod10", slots_random,
     fill_lag123_lookahead, False),
    ("A_mod10_random_lag123_plus1ban", "mod10", slots_random,
     fill_lag123_plus1ban, False),
    ("A_mod10_random_balancedrows", "mod10", slots_random,
     fill_balanced_rows, False),
    ("A_mod10_random_shufflebag", "mod10", slots_random,
     fill_shuffle_bag, False),
    ("A_mod10_random_fitted_distance", "mod10", slots_random,
     fill_fitted_distance, True),
]

BAND_NAMES = ("lag123_zero", "asym_band", "share34_band", "p_band",
              "balanced_band")
MEAN_NAMES = ("lag_eq_1", "lag_eq_2", "lag_eq_3", "plus1_mod",
              "minus1_mod", "share34_mod", "p_distinct",
              "balanced_rows")


def build_grid(rng, encoding, layout, filler):
    if encoding is None:
        return filler(rng, {})
    indices = synthetic_wif_indices(rng)
    if encoding == "mod10":
        values = [v % 10 for v in indices]
    else:  # pair: decimal tens/ones of each Base58 index, in WIF order
        values = []
        for v in indices:
            values.append(v // 10)
            values.append(v % 10)
    slots = layout(rng, len(values))
    assert len(slots) == len(values)
    key = dict(zip(slots, values))
    return filler(rng, key)


def main(argv):
    grid_path = (argv[1] if len(argv) > 1 else
                 str(Path(__file__).resolve().parents[2]
                     / "data" / "grid.txt"))
    real = [int(ch) for ch in Path(grid_path).read_text(encoding="utf-8")
            if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    real_fp = fingerprint(real)
    # Real fingerprint, as recorded by seats 141/147/233.
    assert (real_fp["lag_eq_1"], real_fp["lag_eq_2"],
            real_fp["lag_eq_3"]) == (0, 0, 0)
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["share34_count"] == 328
    assert real_fp["p_distinct"] == 5
    assert real_fp["balanced_rows"] == 15
    assert all(bands(real_fp).values()), "real grid must pass all bands"

    planned = len(VARIANTS) * REPS
    assert planned <= CAP, "pre-registered cap exceeded"
    print("agent-241 key-first retrofit embedding A simulation")
    print("variants=%d reps_each=%d planned_sims=%d cap=%d truncated=0"
          % (len(VARIANTS), REPS, planned, CAP))
    print("real lag123=0,0,0 plus1=6 minus1=28 share34_count=328 "
          "p_distinct=5 balanced_rows=15")
    print("thresholds marginal_min=%.2f joint_min=%.2f"
          % (MARGINAL_MIN, JOINT_MIN))

    sims_done = 0
    predicts = []
    for idx, (name, encoding, layout, filler, fitted) in \
            enumerate(VARIANTS):
        rng = random.Random(241000 + idx * 100003)
        means = {m: [] for m in MEAN_NAMES}
        band_hits = {b: 0 for b in BAND_NAMES}
        joint = 0
        for _ in range(REPS):
            d = build_grid(rng, encoding, layout, filler)
            assert len(d) == N_DIGITS
            fp = fingerprint(d)
            for m in MEAN_NAMES:
                means[m].append(fp[m])
            b = bands(fp)
            for bn in BAND_NAMES:
                band_hits[bn] += 1 if b[bn] else 0
            joint += 1 if all(b.values()) else 0
            sims_done += 1
        rates = {bn: band_hits[bn] / REPS for bn in BAND_NAMES}
        joint_rate = joint / REPS
        verdict = (all(r >= MARGINAL_MIN for r in rates.values())
                   and joint_rate >= JOINT_MIN)
        if verdict and not fitted:
            predicts.append(name)
        print("variant=%s fitted=%d reps=%d "
              "mean_lag1=%.2f mean_lag2=%.2f mean_lag3=%.2f "
              "mean_plus1=%.2f mean_minus1=%.2f mean_share34=%.3f "
              "mean_p_distinct=%.2f mean_balanced_rows=%.2f "
              "rate_lag123_zero=%.4f rate_asym=%.4f rate_share34=%.4f "
              "rate_p=%.4f rate_balanced=%.4f joint_all5=%.4f "
              "predicts=%d"
              % (name, 1 if fitted else 0, REPS,
                 statistics.fmean(means["lag_eq_1"]),
                 statistics.fmean(means["lag_eq_2"]),
                 statistics.fmean(means["lag_eq_3"]),
                 statistics.fmean(means["plus1_mod"]),
                 statistics.fmean(means["minus1_mod"]),
                 statistics.fmean(means["share34_mod"]),
                 statistics.fmean(means["p_distinct"]),
                 statistics.fmean(means["balanced_rows"]),
                 rates["lag123_zero"], rates["asym_band"],
                 rates["share34_band"], rates["p_band"],
                 rates["balanced_band"], joint_rate,
                 1 if verdict else 0))

    print("sims_done=%d cap=%d truncated=0 oracle_checks=0 hits=0"
          % (sims_done, CAP))
    print("nonfitted_variants_predicting=%d %s"
          % (len(predicts), ",".join(predicts) if predicts else "none"))
    print("verdict_rule: embedding A predicts the fingerprint only if "
          "a non-fitted variant predicts=1; a fitted-only pass is "
          "compatibility under extra filler rules, not prediction")


if __name__ == "__main__":
    main(sys.argv)
