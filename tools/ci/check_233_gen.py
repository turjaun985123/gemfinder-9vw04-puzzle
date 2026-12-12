#!/usr/bin/env python3
"""Agent 233 (batch 24): numpy PCG / legacy RandomState fingerprint sim.

Statistics only. No oracle candidates, no seed search against the grid,
no stream/candidate/seed-that-hits printing. Simulated 525-digit
streams are scored only by fingerprint metrics vs the real grid
(lag equality, step counts, P-phase arc, balanced rows), counts only.

This seat is numpy-API-exact, unlike seat 147's generic PCG32 /
init_genrand class sim: real np.random.Generator over PCG64 (the
default_rng bit generator), PCG64DXSM, MT19937, Philox and SFC64;
real legacy np.random.RandomState; bounded-integer dtypes, float32
vs float64 random, choice/bytes/standard_normal extraction, array
shape/order idioms (21x25 C/F ravel, 25x21 transpose), numpy
constrained idioms (permutation tile, permuted balanced rows, global
balanced permutation, argsort ranks, vectorized simultaneous
resample / add-3 repair), transforms (cumsum/diff mod 10, sorted
rows, marginal-shaped choice p), and first-output-per-seed for
default_rng / RandomState (int and array seed) / MT19937 bit
generator / SeedSequence.spawn children.

Requires numpy >= 1.21 (PCG64DXSM, Generator.permuted). Coordinator:
pip install numpy in this seat's CI step. If numpy is absent the
script prints NUMPY_MISSING and exits 2 -- no verdict, never a
silent pass.

Pre-registered cap: planned offers = simulated streams + bench
trials = 21*300 + 13*400 + 6*50 + 4*1000 = 15,800 <= 20,000,
truncated = 0 (asserted in-script before any simulation).

Usage (CI): python tools/ci/check_233_gen.py [path/to/grid.txt]
"""

import statistics
import sys
import time
from pathlib import Path

try:
    import numpy as np
except ImportError:
    print("NUMPY_MISSING: no verdict (coordinator: pip install numpy)")
    sys.exit(2)

N_DIGITS = 525
CAP = 20000
P_PHASE = 17  # index of P in cycle TUVWYZROBMJKHLXQNPACDEFGIS
REAL_MARGINALS = [52, 51, 61, 58, 54, 53, 55, 53, 45, 43]

METRICS = (
    "count_range", "step0_mod", "plus1_mod", "minus1_mod",
    "share34_mod", "mean_abs_step", "lag_eq_1", "lag_eq_2",
    "lag_eq_3", "lag_eq_25", "p_distinct", "p_best5arc_frac",
    "mean_phase_distinct", "balanced_rows",
)


# --- fingerprint -----------------------------------------------------------

def best_arc_frac(digits, arc=5):
    counts = [0] * 10
    for d in digits:
        counts[d] += 1
    best = 0
    for start in range(10):
        total = sum(counts[(start + k) % 10] for k in range(arc))
        if total > best:
            best = total
    return best / len(digits)


def fingerprint(d):
    n = len(d)
    counts = [0] * 10
    for x in d:
        counts[x] += 1
    step_mod = [0] * 10
    abs_total = 0
    for i in range(n - 1):
        s = d[i + 1] - d[i]
        step_mod[s % 10] += 1
        abs_total += abs(s)
    phase_distinct = [len(set(d[ph::26])) for ph in range(26)]
    balanced = 0
    for r in range(21):
        row = d[r * 25:(r + 1) * 25]
        rc = [row.count(v) for v in range(10)]
        if min(rc) >= 2 and max(rc) <= 3:
            balanced += 1
    return {
        "count_range": max(counts) - min(counts),
        "step0_mod": step_mod[0],
        "plus1_mod": step_mod[1],
        "minus1_mod": step_mod[9],
        "share34_mod": (step_mod[3] + step_mod[4] + step_mod[6]
                        + step_mod[7]) / (n - 1),
        "mean_abs_step": abs_total / (n - 1),
        "lag_eq_1": sum(1 for i in range(n - 1) if d[i] == d[i + 1]),
        "lag_eq_2": sum(1 for i in range(n - 2) if d[i] == d[i + 2]),
        "lag_eq_3": sum(1 for i in range(n - 3) if d[i] == d[i + 3]),
        "lag_eq_25": sum(1 for i in range(n - 25) if d[i] == d[i + 25]),
        "p_distinct": len(set(d[P_PHASE::26])),
        "p_best5arc_frac": best_arc_frac(d[P_PHASE::26]),
        "mean_phase_distinct": statistics.fmean(phase_distinct),
        "balanced_rows": balanced,
        "_counts": counts,
        "_step_mod": step_mod,
    }


# --- numpy pipelines: seed -> list of 525 ints -----------------------------
# Groups A-D plain/shape (300 reps), E-F transform/constrained
# (400 reps), G first-output-per-seed (50 reps, seed is the base).

def _gen(seed):
    return np.random.default_rng(seed)


def _rs(seed):
    return np.random.RandomState(seed)


def _ints(arr):
    return np.asarray(arr).astype(int).ravel().tolist()


PLAIN = [
    # A. Generator / PCG64 (default_rng), extraction + dtype axes
    ("pcg64_integers_i64",
     lambda s: _ints(_gen(s).integers(0, 10, size=N_DIGITS,
                                      dtype=np.int64))),
    ("pcg64_integers_i32",
     lambda s: _ints(_gen(s).integers(0, 10, size=N_DIGITS,
                                      dtype=np.int32))),
    ("pcg64_integers_u8",
     lambda s: _ints(_gen(s).integers(0, 10, size=N_DIGITS,
                                      dtype=np.uint8))),
    ("pcg64_random_f64_floor10",
     lambda s: _ints(np.floor(_gen(s).random(N_DIGITS) * 10))),
    ("pcg64_random_f32_floor10",
     lambda s: _ints(np.floor(
         _gen(s).random(N_DIGITS, dtype=np.float32) * 10))),
    ("pcg64_choice10_replace",
     lambda s: _ints(_gen(s).choice(10, size=N_DIGITS, replace=True))),
    ("pcg64_bytes_mod10",
     lambda s: _ints(np.frombuffer(_gen(s).bytes(N_DIGITS),
                                   dtype=np.uint8) % 10)),
    # B. Other numpy BitGenerators behind Generator.integers
    ("pcg64dxsm_integers",
     lambda s: _ints(np.random.Generator(
         np.random.PCG64DXSM(s)).integers(0, 10, size=N_DIGITS))),
    ("mt19937_bitgen_integers",
     lambda s: _ints(np.random.Generator(
         np.random.MT19937(s)).integers(0, 10, size=N_DIGITS))),
    ("philox_integers",
     lambda s: _ints(np.random.Generator(
         np.random.Philox(s)).integers(0, 10, size=N_DIGITS))),
    ("sfc64_integers",
     lambda s: _ints(np.random.Generator(
         np.random.SFC64(s)).integers(0, 10, size=N_DIGITS))),
    # C. Legacy RandomState (MT19937, pre-Generator API)
    ("rs_randint_i64",
     lambda s: _ints(_rs(s).randint(0, 10, size=N_DIGITS))),
    ("rs_randint_i32",
     lambda s: _ints(_rs(s).randint(0, 10, size=N_DIGITS,
                                    dtype=np.int32))),
    ("rs_random_sample_floor10",
     lambda s: _ints(np.floor(_rs(s).random_sample(N_DIGITS) * 10))),
    ("rs_choice10_replace",
     lambda s: _ints(_rs(s).choice(10, size=N_DIGITS, replace=True))),
    ("rs_bytes_mod10",
     lambda s: _ints(np.frombuffer(_rs(s).bytes(N_DIGITS),
                                   dtype=np.uint8) % 10)),
    ("rs_randint_1_11_mod10",
     lambda s: _ints(_rs(s).randint(1, 11, size=N_DIGITS) % 10)),
    # D. Array shape / order idioms (author generates a grid array)
    ("pcg64_shape21x25_ravelC",
     lambda s: _ints(_gen(s).integers(0, 10, size=(21, 25)))),
    ("pcg64_shape21x25_ravelF",
     lambda s: _ints(_gen(s).integers(
         0, 10, size=(21, 25)).ravel(order="F"))),
    ("pcg64_shape25x21_transpose",
     lambda s: _ints(_gen(s).integers(0, 10, size=(25, 21)).T)),
    ("rs_shape21x25_ravelF",
     lambda s: _ints(_rs(s).randint(
         0, 10, size=(21, 25)).ravel(order="F"))),
]


def _normal_clip(draw):
    return _ints(np.clip(np.floor(draw * 2.0 + 5.0), 0, 9))


def _perm_tile(rng_like, is_rs):
    parts = []
    total = 0
    while total < N_DIGITS:
        parts.append(rng_like.permutation(10))
        total += 10
    return _ints(np.concatenate(parts)[:N_DIGITS])


def _balanced_rows(seed):
    base = np.tile(np.arange(10), 3)[:25]
    arr = np.tile(base, (21, 1))
    return _ints(_gen(seed).permuted(arr, axis=1))


def _global_balanced(seed):
    counts = [53] * 5 + [52] * 5
    return _ints(_gen(seed).permutation(
        np.repeat(np.arange(10), counts)))


def _vec_resample_lag123(seed):
    rng = _gen(seed)
    d = rng.integers(0, 10, size=N_DIGITS)
    for _ in range(100):
        mask = np.zeros(N_DIGITS, dtype=bool)
        for lag in (1, 2, 3):
            mask[lag:] |= d[lag:] == d[:-lag]
        if not mask.any():
            break
        d[mask] = rng.integers(0, 10, size=int(mask.sum()))
    return _ints(d)


def _vec_add3_repair(seed):
    rng = _gen(seed)
    d = rng.integers(0, 10, size=N_DIGITS)
    for _ in range(100):
        mask = np.zeros(N_DIGITS, dtype=bool)
        for lag in (1, 2, 3):
            mask[lag:] |= d[lag:] == d[:-lag]
        if not mask.any():
            break
        d[mask] = (d[mask] + 3) % 10
    return _ints(d)


TRANSFORM_CONSTRAINED = [
    # E. Transforms of a plain numpy draw
    ("pcg64_standard_normal_clip",
     lambda s: _normal_clip(_gen(s).standard_normal(N_DIGITS))),
    ("rs_standard_normal_clip",
     lambda s: _normal_clip(_rs(s).standard_normal(N_DIGITS))),
    ("pcg64_cumsum_mod10",
     lambda s: _ints(np.cumsum(
         _gen(s).integers(0, 10, size=N_DIGITS)) % 10)),
    ("pcg64_diff_mod10",
     lambda s: _ints(np.diff(
         _gen(s).integers(0, 10, size=N_DIGITS + 1)) % 10)),
    ("pcg64_choice_p_real_marginals",
     lambda s: _ints(_gen(s).choice(
         10, size=N_DIGITS,
         p=np.array(REAL_MARGINALS, dtype=float) / N_DIGITS))),
    ("pcg64_sort_rows",
     lambda s: _ints(np.sort(
         _gen(s).integers(0, 10, size=(21, 25)), axis=1))),
    # F. Numpy constrained idioms (label-symmetric by construction)
    ("pcg64_permutation_tile10",
     lambda s: _perm_tile(_gen(s), False)),
    ("rs_permutation_tile10",
     lambda s: _perm_tile(_rs(s), True)),
    ("pcg64_permuted_balanced_rows", _balanced_rows),
    ("pcg64_global_balanced_permutation", _global_balanced),
    ("pcg64_argsort_rank10",
     lambda s: _ints(np.argsort(
         _gen(s).random((53, 10)), axis=1).ravel()[:N_DIGITS])),
    ("pcg64_vec_resample_lag123", _vec_resample_lag123),
    ("pcg64_vec_add3_repair", _vec_add3_repair),
]


def _first_default_rng_integers(base):
    return [int(np.random.default_rng(base + i).integers(10))
            for i in range(N_DIGITS)]


def _first_default_rng_random(base):
    return [int(np.random.default_rng(base + i).random() * 10)
            for i in range(N_DIGITS)]


def _first_rs_randint(base):
    return [int(np.random.RandomState(base + i).randint(10))
            for i in range(N_DIGITS)]


def _first_rs_array_randint(base):
    return [int(np.random.RandomState([base, i]).randint(10))
            for i in range(N_DIGITS)]


def _first_mt19937_bitgen(base):
    return [int(np.random.Generator(
        np.random.MT19937(base + i)).integers(10))
        for i in range(N_DIGITS)]


def _first_spawn_pcg64(base):
    children = np.random.SeedSequence(base).spawn(N_DIGITS)
    return [int(np.random.Generator(np.random.PCG64(c)).integers(10))
            for c in children]


FIRST_OUTPUT = [
    ("first_default_rng_integers", _first_default_rng_integers),
    ("first_default_rng_random_floor10", _first_default_rng_random),
    ("first_randomstate_randint", _first_rs_randint),
    ("first_randomstate_array_randint", _first_rs_array_randint),
    ("first_mt19937_bitgen_integers", _first_mt19937_bitgen),
    ("first_seedsequence_spawn_pcg64", _first_spawn_pcg64),
]

PLAIN_REPS = 300
TC_REPS = 400
FIRST_REPS = 50
BENCH_TRIALS = 1000
BENCH = (
    ("bench_default_rng_first_digit",
     lambda s: int(np.random.default_rng(s).integers(10))),
    ("bench_pcg64dxsm_first_digit",
     lambda s: int(np.random.Generator(
         np.random.PCG64DXSM(s)).integers(10))),
    ("bench_mt19937_bitgen_first_digit",
     lambda s: int(np.random.Generator(
         np.random.MT19937(s)).integers(10))),
    ("bench_randomstate_first_digit",
     lambda s: int(np.random.RandomState(s).randint(10))),
)


def score_pipeline(name, streams, real_fp):
    samples = {m: [] for m in METRICS}
    joint_lag = joint_plus1 = joint_p = joint_all = 0
    for d in streams:
        assert len(d) == N_DIGITS
        assert all(0 <= x <= 9 for x in d)
        fp = fingerprint(d)
        for m in METRICS:
            samples[m].append(fp[m])
        lag_ok = (fp["lag_eq_1"] == 0 and fp["lag_eq_2"] == 0
                  and fp["lag_eq_3"] == 0)
        plus1_ok = fp["plus1_mod"] <= real_fp["plus1_mod"]
        p_ok = fp["p_distinct"] <= real_fp["p_distinct"]
        joint_lag += 1 if lag_ok else 0
        joint_plus1 += 1 if plus1_ok else 0
        joint_p += 1 if p_ok else 0
        joint_all += 1 if (lag_ok and plus1_ok and p_ok) else 0
    reps = len(streams)
    extreme = []
    for m in METRICS:
        pct = sum(1 for v in samples[m] if v <= real_fp[m]) / reps
        if pct <= 0.005 or pct >= 0.995:
            extreme.append(m)
    print("pipeline=%s reps=%d mean_lag1=%.2f mean_lag2=%.2f "
          "mean_lag3=%.2f mean_lag25=%.2f mean_plus1=%.2f "
          "mean_minus1=%.2f mean_share34=%.3f mean_p_distinct=%.2f "
          "mean_phase_distinct=%.2f mean_balanced_rows=%.2f "
          "frac_lag123_zero=%.4f frac_plus1_le_real=%.4f "
          "frac_p_le_real=%.4f frac_all_three=%.4f "
          "extreme_metrics=%d %s"
          % (name, reps,
             statistics.fmean(samples["lag_eq_1"]),
             statistics.fmean(samples["lag_eq_2"]),
             statistics.fmean(samples["lag_eq_3"]),
             statistics.fmean(samples["lag_eq_25"]),
             statistics.fmean(samples["plus1_mod"]),
             statistics.fmean(samples["minus1_mod"]),
             statistics.fmean(samples["share34_mod"]),
             statistics.fmean(samples["p_distinct"]),
             statistics.fmean(samples["mean_phase_distinct"]),
             statistics.fmean(samples["balanced_rows"]),
             joint_lag / reps, joint_plus1 / reps, joint_p / reps,
             joint_all / reps, len(extreme), ",".join(extreme)))


def main(argv):
    if len(argv) > 1:
        grid_path = argv[1]
    else:
        grid_path = str(Path(__file__).resolve().parents[2]
                        / "data" / "grid.txt")
    real = [int(ch) for ch in Path(grid_path).read_text(encoding="utf-8")
            if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    real_fp = fingerprint(real)
    # Parse sanity vs agents 045/141/147 exact counts.
    assert real_fp["_counts"] == REAL_MARGINALS
    assert real_fp["step0_mod"] == 0
    assert real_fp["plus1_mod"] == 6
    assert real_fp["minus1_mod"] == 28
    assert real_fp["lag_eq_1"] == 0
    assert real_fp["lag_eq_2"] == 0
    assert real_fp["lag_eq_3"] == 0
    assert real_fp["p_distinct"] == 5
    assert real_fp["balanced_rows"] == 15

    planned_streams = (len(PLAIN) * PLAIN_REPS
                       + len(TRANSFORM_CONSTRAINED) * TC_REPS
                       + len(FIRST_OUTPUT) * FIRST_REPS)
    planned_bench = len(BENCH) * BENCH_TRIALS
    planned_total = planned_streams + planned_bench
    assert planned_total <= CAP, "pre-registered cap exceeded"
    print("agent-233 numpy PCG/legacy RandomState fingerprint sim")
    print("numpy_version=%s pipelines=%d planned_streams=%d "
          "planned_bench_trials=%d planned_total=%d cap=%d truncated=0"
          % (np.__version__,
             len(PLAIN) + len(TRANSFORM_CONSTRAINED) + len(FIRST_OUTPUT),
             planned_streams, planned_bench, planned_total, CAP))
    print("real counts=%s step_mod=%s"
          % (real_fp["_counts"], real_fp["_step_mod"]))
    for m in METRICS:
        print("real %s=%s" % (m, real_fp[m]))

    streams_done = 0
    print("== A-D plain numpy extraction / bit generators / legacy / "
          "shape-order ==")
    for idx, (name, fn) in enumerate(PLAIN):
        streams = [fn(233000 + idx * 10000 + rep)
                   for rep in range(PLAIN_REPS)]
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== E-F transforms / numpy constrained idioms ==")
    for idx, (name, fn) in enumerate(TRANSFORM_CONSTRAINED):
        streams = [fn(433000 + idx * 10000 + rep)
                   for rep in range(TC_REPS)]
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== G first-output-per-seed, sequential numpy seeds ==")
    for idx, (name, fn) in enumerate(FIRST_OUTPUT):
        streams = [fn(233000000 + idx * 1000000 + rep * 10007)
                   for rep in range(FIRST_REPS)]
        streams_done += len(streams)
        score_pipeline(name, streams, real_fp)

    print("== seed+first-digit bench (not compared to grid) ==")
    bench_done = 0
    for idx, (name, fn) in enumerate(BENCH):
        acc = 0
        start = time.perf_counter()
        for s in range(BENCH_TRIALS):
            acc += fn(633000 + idx * 100000 + s)
        elapsed = time.perf_counter() - start
        bench_done += BENCH_TRIALS
        print("bench=%s trials=%d digit_sum=%d ms_per_trial=%.4f"
              % (name, BENCH_TRIALS, acc,
                 elapsed * 1000.0 / BENCH_TRIALS))

    print("streams_done=%d bench_done=%d total_done=%d cap=%d "
          "truncated=0 oracle_checks=0 hits=0"
          % (streams_done, bench_done, streams_done + bench_done, CAP))


if __name__ == "__main__":
    main(sys.argv)
