#!/usr/bin/env python3
"""Seat 247, batch 25: retrofit hand-tweak repair vs the real digits.

Question: under a key-first retrofit, the 525 digits are filler the
author generated naively and then hand-tweaked to avoid repeats/steps.
Which tweak family -- swap, bump +3/+4, redraw -- can jointly produce
the real fingerprint (lag1-3 equality 0/0/0, mod step +1 = 6,
-1 = 28, +-3/+-4 step count share34 = 328/524 = 62.6%)?

This differs from seat 238 (sequential constrained generation) and
seat 231 (Python idioms): here a complete iid-uniform filler stream
exists first and is repaired post hoc. Repair locality (sequential
scan with recheck vs one parallel pass with no recheck), repair
direction (forward bump vs symmetric redraw/swap), violation set
(repeat-only vs repeat+small-step vs repeat+plus1-only vs linear
|diff|<=1), and imperfect/asymmetric noticing are the variables.
Per agents 194/240 this is provenance only: no seed search, no
oracle candidates, no key material, counts/statistics only.

Models (20 x 1000 = 20,000 streams = cap):
  sequential scan, repair current digit until violation clears:
    seq_R_redraw / seq_R_addbump34 / seq_R_setprev34 / seq_R_swapfuture
    seq_abs1_redraw / seq_abs1_addbump3 / seq_abs1_addbump34 /
    seq_abs1_setprev34 / seq_abs1_swapfuture
    seq_plus1_redraw / seq_plus1_addbump34 / seq_plus1_setprev34
    seq_linabs1_addbump34
    seq_abs1_addbump34_mirror   (bump -3/-4; mirror control)
  one parallel pass, flags from the original stream, repair once,
  no recheck (outgoing steps are disturbed and never revisited):
    par_R_addbump34_once / par_abs1_redraw_once /
    par_abs1_addbump34_once / par_abs1_swapany_once
  sequential, asymmetric noticing (FITTED notice rates: repeat 1.0,
  +1 step 0.9, -1 step 0.5; +-1 counts are sanity-only there, the
  held-out test is share34 + lag bans):
    notice_asym_addbump34 / notice_asym_setprev34

Violation sets: R = digit equal to any of previous 3. abs1 = R or
mod step in {9,1}. plus1 = R or mod step 1. linabs1 = R or linear
|digit-prev| <= 1 (9->0 and 0->9 are not small steps to the eye).
Repairs: redraw = uniform new digit; addbump34 = digit += 3 or 4
(mod 10), repeated until clear; setprev34 = digit := prev+3 or
prev+4 (mod 10); swapfuture = swap with a uniformly chosen later
position, repeated until clear; swapany = swap with any other
position once.

Pre-registered reading (agent-247.md): joint_match = lag1=lag2=
lag3=0 AND plus1 in [0,12] AND minus1 in [20,36] AND share34 in
[308,348]. A family "can produce" the fingerprint iff joint_match
fraction >= 0.01 with <=1 core extreme flag (real percentile
<=0.005 or >=0.995 among replicates; core = lag1,lag2,lag3,plus1,
minus1,share34; fitted notice models exempt plus1/minus1).
joint_match > 0 but < 0.01 = borderline. joint_match = 0 or >=3
core extremes = rejected as sole tweak process. Tweaked-position
count is reported as author-effort plausibility, not a fit metric.

Deterministic seeds 247001..247020. Stdlib only. Simulated streams
are summarised in memory and never printed. Not run locally by its
author (workspace law: CI is the judge).
"""
import os
import random
import sys
from collections import Counter
from operator import eq

N = 525
REPS = 1000
CAP = 20000
# (name, mode, violation, repair)  mode: seq / par / notice
MODELS = (
    ("seq_R_redraw", "seq", "R", "redraw"),
    ("seq_R_addbump34", "seq", "R", "addbump34"),
    ("seq_R_setprev34", "seq", "R", "setprev34"),
    ("seq_R_swapfuture", "seq", "R", "swapfuture"),
    ("seq_abs1_redraw", "seq", "abs1", "redraw"),
    ("seq_abs1_addbump3", "seq", "abs1", "addbump3"),
    ("seq_abs1_addbump34", "seq", "abs1", "addbump34"),
    ("seq_abs1_setprev34", "seq", "abs1", "setprev34"),
    ("seq_abs1_swapfuture", "seq", "abs1", "swapfuture"),
    ("seq_plus1_redraw", "seq", "plus1", "redraw"),
    ("seq_plus1_addbump34", "seq", "plus1", "addbump34"),
    ("seq_plus1_setprev34", "seq", "plus1", "setprev34"),
    ("seq_linabs1_addbump34", "seq", "linabs1", "addbump34"),
    ("seq_abs1_addbump34_mirror", "seq", "abs1", "addbump34_mirror"),
    ("par_R_addbump34_once", "par", "R", "addbump34"),
    ("par_abs1_redraw_once", "par", "abs1", "redraw"),
    ("par_abs1_addbump34_once", "par", "abs1", "addbump34"),
    ("par_abs1_swapany_once", "par", "abs1", "swapany"),
    ("notice_asym_addbump34", "notice", "abs1", "addbump34"),
    ("notice_asym_setprev34", "notice", "abs1", "setprev34"),
)
assert REPS * len(MODELS) <= CAP, "pre-registered cap exceeded"
FITTED = {"notice_asym_addbump34", "notice_asym_setprev34"}
METRICS = ("lag1", "lag2", "lag3", "plus1", "minus1", "share34",
           "plus1_wrap", "minus1_wrap", "marginal_range", "tweaked")
CORE = ("lag1", "lag2", "lag3", "plus1", "minus1", "share34")


class Truncated(Exception):
    """A repair loop exceeded its attempt budget for one stream."""


def load_digits():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "data", "grid.txt")
    digits = []
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
    for row in rows:
        digits.extend(int(row[i]) for i in range(1, 50, 2))
    assert len(digits) == N, "digit count"
    return digits


def metrics(d, tweaked):
    out = {}
    for lag in (1, 2, 3):
        out["lag%d" % lag] = sum(map(eq, d[lag:], d[:-lag]))
    steps = Counter((d[i] - d[i - 1]) % 10 for i in range(1, N))
    out["plus1"] = steps[1]
    out["minus1"] = steps[9]
    out["share34"] = steps[3] + steps[4] + steps[6] + steps[7]
    out["plus1_wrap"] = sum(1 for i in range(1, N)
                            if d[i - 1] == 9 and d[i] == 0)
    out["minus1_wrap"] = sum(1 for i in range(1, N)
                             if d[i - 1] == 0 and d[i] == 9)
    counts = Counter(d)
    out["marginal_range"] = max(counts.values()) - min(
        counts.get(k, 0) for k in range(10))
    out["tweaked"] = tweaked
    return out


def violation_kind(d, i, kind):
    """Return 'repeat' / 'plus1' / 'minus1' / 'small' or None.

    Priority repeat > plus1 > minus1 > small, for notice rates.
    'small' is a linear |diff|<=1 step that is not a mod +-1 step
    (only possible via the 9<->0 wrap being excluded, so in practice
    linabs1 small steps are exactly mod +-1 linear steps; the wrap
    steps are not violations under linabs1 at all).
    """
    for lag in (1, 2, 3):
        if i - lag >= 0 and d[i] == d[i - lag]:
            return "repeat"
    if i == 0:
        return None
    step = (d[i] - d[i - 1]) % 10
    if kind == "abs1" and step in (1, 9):
        return "plus1" if step == 1 else "minus1"
    if kind == "plus1" and step == 1:
        return "plus1"
    if kind == "linabs1" and abs(d[i] - d[i - 1]) <= 1:
        return "plus1" if d[i] > d[i - 1] else "minus1"
    return None


def repair_once(rng, d, i, repair):
    if repair == "redraw":
        d[i] = rng.randrange(10)
    elif repair == "addbump3":
        d[i] = (d[i] + 3) % 10
    elif repair == "addbump34":
        d[i] = (d[i] + rng.choice((3, 4))) % 10
    elif repair == "addbump34_mirror":
        d[i] = (d[i] - rng.choice((3, 4))) % 10
    elif repair == "setprev34":
        if i == 0:
            d[i] = rng.randrange(10)
        else:
            d[i] = (d[i - 1] + rng.choice((3, 4))) % 10
    elif repair == "swapfuture":
        if i >= N - 1:
            raise Truncated()
        j = rng.randrange(i + 1, N)
        d[i], d[j] = d[j], d[i]
    elif repair == "swapany":
        j = rng.randrange(N - 1)
        if j >= i:
            j += 1
        d[i], d[j] = d[j], d[i]
    else:
        raise AssertionError(repair)


def gen_stream(rng, mode, kind, repair):
    d = [rng.randrange(10) for _ in range(N)]
    tweaked = 0
    if mode == "par":
        flags = [i for i in range(N)
                 if violation_kind(d, i, kind) is not None]
        for i in flags:
            repair_once(rng, d, i, repair)
        tweaked = len(flags)
        return d, tweaked
    notice_p = {"repeat": 1.0, "plus1": 0.9, "minus1": 0.5,
                "small": 0.5}
    for i in range(N):
        vk = violation_kind(d, i, kind)
        if vk is None:
            continue
        if mode == "notice" and rng.random() >= notice_p[vk]:
            continue  # author never noticed this one; it stays
        tweaked += 1
        attempts = 0
        while violation_kind(d, i, kind) is not None:
            attempts += 1
            if attempts > 200:
                raise Truncated()
            # setprev34 can oscillate between prev+3/prev+4 when both
            # collide with lag2/3; fall back to an add-bump then.
            if repair == "setprev34" and attempts > 12:
                d[i] = (d[i] + 3) % 10
            else:
                repair_once(rng, d, i, repair)
    return d, tweaked


def joint_match(m):
    return (m["lag1"] == 0 and m["lag2"] == 0 and m["lag3"] == 0
            and 0 <= m["plus1"] <= 12 and 20 <= m["minus1"] <= 36
            and 308 <= m["share34"] <= 348)


def main():
    real = load_digits()
    real_m = metrics(real, 0)
    assert real_m["lag1"] == real_m["lag2"] == real_m["lag3"] == 0
    assert real_m["plus1"] == 6 and real_m["minus1"] == 28
    assert real_m["share34"] == 328
    for name in METRICS:
        if name != "tweaked":
            print("real metric=%s value=%d" % (name, real_m[name]))

    total_streams = 0
    total_truncated = 0
    for idx, (model, mode, kind, repair) in enumerate(MODELS):
        rng = random.Random(247001 + idx)
        below = Counter()
        equal = Counter()
        sums = Counter()
        done = truncated = joint = 0
        for _ in range(REPS):
            try:
                stream, tweaked = gen_stream(rng, mode, kind, repair)
            except Truncated:
                truncated += 1
                continue
            assert len(stream) == N
            m = metrics(stream, tweaked)
            done += 1
            if joint_match(m):
                joint += 1
            for name in METRICS:
                sums[name] += m[name]
                if name == "tweaked":
                    continue
                if m[name] < real_m[name]:
                    below[name] += 1
                elif m[name] == real_m[name]:
                    equal[name] += 1
        total_streams += done
        total_truncated += truncated
        core = tuple(c for c in CORE
                     if not (model in FITTED and c in ("plus1", "minus1")))
        core_extreme = []
        for name in METRICS:
            if name == "tweaked":
                print("model=%s metric=tweaked sim_mean_x100=%d reps=%d"
                      % (model, round(100 * sums[name] / done)
                         if done else 0, done))
                continue
            pct = (below[name] + 0.5 * equal[name]) / done if done else 0.0
            extreme = bool(done) and (pct <= 0.005 or pct >= 0.995)
            if extreme and name in core:
                core_extreme.append(name)
            print("model=%s metric=%s real=%d sim_mean_x100=%d below=%d "
                  "equal=%d reps=%d extreme=%d core=%d"
                  % (model, name, real_m[name],
                     round(100 * sums[name] / done) if done else 0,
                     below[name], equal[name], done,
                     1 if extreme else 0, 1 if name in core else 0))
        joint_frac = joint / done if done else 0.0
        if truncated:
            verdict = "inconclusive_truncated"
        elif joint_frac >= 0.01 and len(core_extreme) <= 1:
            verdict = "can_produce"
        elif joint > 0 and len(core_extreme) < 3:
            verdict = "borderline"
        else:
            verdict = "rejected_as_sole_tweak_process"
        print("summary model=%s streams=%d truncated=%d joint=%d "
              "joint_frac_x10000=%d core_extreme_count=%d "
              "core_extreme=%s verdict=%s"
              % (model, done, truncated, joint,
                 round(10000 * joint_frac), len(core_extreme),
                 ",".join(core_extreme) or "none", verdict))
    print("candidates_checked=0 hits=0 streams=%d truncated=%d cap=%d"
          % (total_streams, total_truncated, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
