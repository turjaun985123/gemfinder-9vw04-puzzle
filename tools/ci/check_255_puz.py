#!/usr/bin/env python3
"""Seat 255, batch 26: manual / by-eye construction simulation.

Question: could the author have typed the 525 digits by hand, choosing
each digit while avoiding repeats / small steps against the digits
already visible -- and at what effort and with how many tuned knobs?
This differs from seat 247 (retrofit: an iid stream exists first and is
hand-tweaked) and seat 238 (constrained generation rules): here there
is no pre-existing stream. A candidate digit is proposed mentally,
checked against the previous digits, and either typed or rejected and
re-picked. Rejection renormalises the accepted distribution, so the
asymmetric notice rates fitted by 247 for retrofit (repeat 1.0,
+1 step 0.9, -1 step 0.5) do not transfer unchanged; this seat prices
that transfer, the re-pick flavour mix that 247 found bracketing
share34 (add-bump low, set-to-prev+3/+4 high), the memory window, and
manual fingerprints 247/238 did not test: row-boundary blindness
(25 pairs/row, agent-235 pair-element layout), fatigue over the
sitting, and centre-biased human digit proposals.

Real fingerprint (asserted): lag1-3 equality 0/0/0, mod step +1 = 6,
-1 = 28, +-3/+-4 steps share34 = 328/524, lag9/10/19/28/29 equality
89/92/99/104/105 (agent-238 anchors). The lag28/29 repeat clock is
the held-out leg: no purely local typing rule should produce it.

Models (20 x 1000 = 20,000 streams = cap):
  perfect typing: type_R_redraw (repeat-only ban),
    type_abs1_redraw (repeat + |step|=1 ban)
  asymmetric notice (1.0/0.9/0.5, imported from 247, FITTED there)
    x re-pick flavour: redraw / addbump34 / setprev34 /
    mix q=0.25,0.50,0.75 (q = P(setprev), else addbump) / jump34
    (re-pick step uniform in {3,4,6,7})
  knob pricing around notice+mix50: minus-notice 0.3 / 0.7,
    plus-notice 0.7 / 1.0, repeat-notice 0.98, memory window
    k=1 / k=5 / whole-row, row-boundary notice x0.25,
    centre-biased proposals, fatigue (notice decays over position)

Typing process per position: propose candidate (uniform, or centre
weights); classify violation vs typed history (repeat within window
> +1 step > -1 step); if none, type it; if violation, notice it with
the model's rate -- noticed: reject and re-pick (effort counted),
unnoticed: type it anyway. After 12 consecutive rejects at one
position the re-pick falls back to a fresh redraw (human gives up on
the flavour; prevents setprev oscillation deadlock), counted.

Effort metrics (sim only): proposals, repicks, comparisons
(window checks per proposal), unnoticed violations typed, fallbacks.
Fingerprint metrics: lags 1,2,3,4,9,10,19,25,26,28,29, plus1,
minus1, share34, wrap counts, marginal_range, boundary_small
(steps 0/+-1 at row starts, /20) vs within_small (/504),
late_minus_early_small (fatigue signature).

Pre-registered reading (agent-255.md): joint_local = lag1=lag2=
lag3=0 AND plus1 in [0,12] AND minus1 in [20,36] AND share34 in
[308,348] (247's rule). joint_full = joint_local AND lag28>=85 AND
lag29>=85. can_produce_full iff joint_full >= 1% with <=1 core
extreme (real percentile <=0.005 or >=0.995; core = lag1,lag2,lag3,
plus1,minus1,share34,lag28,lag29; notice models exempt plus1/
minus1, fitted in 247). can_produce_local_only iff joint_local
>= 1% but not full. Else borderline (joint_local > 0) or rejected.
Knob price = which q / notice settings reach joint_local >= 1% and
the effort they cost. Provenance only: counts/statistics, no oracle
candidates, no key material. Deterministic seeds 255001..255020.
Stdlib only. Not run locally by its author (CI is the judge).
"""
import os
import random
import sys
from collections import Counter
from operator import eq

N = 525
ROW = 25
REPS = 1000
CAP = 20000
CENTRE = (0.70, 0.85, 1.00, 1.10, 1.15, 1.15, 1.10, 1.00, 0.85, 0.70)
# name, viol, notice(repeat,plus,minus), flavour, q, window,
# boundary_scale, centre_proposal, fatigue
# window: int k, or "row" (repeat check vs earlier digits in this row)
MODELS = (
    ("type_R_redraw", "R", (1.0, 1.0, 1.0), "redraw", 0.0, 3, 1.0, False, False),
    ("type_abs1_redraw", "abs1", (1.0, 1.0, 1.0), "redraw", 0.0, 3, 1.0, False, False),
    ("notice_redraw", "abs1", (1.0, 0.9, 0.5), "redraw", 0.0, 3, 1.0, False, False),
    ("notice_addbump34", "abs1", (1.0, 0.9, 0.5), "addbump", 0.0, 3, 1.0, False, False),
    ("notice_setprev34", "abs1", (1.0, 0.9, 0.5), "setprev", 1.0, 3, 1.0, False, False),
    ("notice_mix25", "abs1", (1.0, 0.9, 0.5), "mix", 0.25, 3, 1.0, False, False),
    ("notice_mix50", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix75", "abs1", (1.0, 0.9, 0.5), "mix", 0.75, 3, 1.0, False, False),
    ("notice_jump34", "abs1", (1.0, 0.9, 0.5), "jump34", 0.0, 3, 1.0, False, False),
    ("notice_mix50_minus03", "abs1", (1.0, 0.9, 0.3), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix50_minus07", "abs1", (1.0, 0.9, 0.7), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix50_plus07", "abs1", (1.0, 0.7, 0.5), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix50_plus10", "abs1", (1.0, 1.0, 0.5), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix50_repeat098", "abs1", (0.98, 0.9, 0.5), "mix", 0.50, 3, 1.0, False, False),
    ("notice_mix50_k1", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 1, 1.0, False, False),
    ("notice_mix50_k5", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 5, 1.0, False, False),
    ("notice_mix50_rowwindow", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, "row", 1.0, False, False),
    ("notice_mix50_rowblind", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 3, 0.25, False, False),
    ("notice_mix50_centre", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 3, 1.0, True, False),
    ("notice_mix50_fatigue", "abs1", (1.0, 0.9, 0.5), "mix", 0.50, 3, 1.0, False, True),
)
assert REPS * len(MODELS) <= CAP, "pre-registered cap exceeded"
FITTED = {m[0] for m in MODELS if m[0].startswith("notice")}
LAGS = (1, 2, 3, 4, 9, 10, 19, 25, 26, 28, 29)
METRICS = (tuple("lag%d" % k for k in LAGS) +
           ("plus1", "minus1", "share34", "plus1_wrap", "minus1_wrap",
            "marginal_range", "boundary_small", "within_small",
            "late_minus_early_small"))
EFFORT = ("proposals", "repicks", "comparisons", "unnoticed", "fallbacks")
CORE = ("lag1", "lag2", "lag3", "plus1", "minus1", "share34",
        "lag28", "lag29")


class Truncated(Exception):
    """A typing loop exceeded its attempt budget for one stream."""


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


def metrics(d):
    out = {}
    for lag in LAGS:
        out["lag%d" % lag] = sum(map(eq, d[lag:], d[:-lag]))
    steps = [(d[i] - d[i - 1]) % 10 for i in range(1, N)]
    counts = Counter(steps)
    out["plus1"] = counts[1]
    out["minus1"] = counts[9]
    out["share34"] = counts[3] + counts[4] + counts[6] + counts[7]
    out["plus1_wrap"] = sum(1 for i in range(1, N)
                            if d[i - 1] == 9 and d[i] == 0)
    out["minus1_wrap"] = sum(1 for i in range(1, N)
                             if d[i - 1] == 0 and d[i] == 9)
    marg = Counter(d)
    out["marginal_range"] = (max(marg.values())
                             - min(marg.get(k, 0) for k in range(10)))
    out["boundary_small"] = sum(
        1 for i in range(ROW, N, ROW) if (d[i] - d[i - 1]) % 10 in (0, 1, 9))
    out["within_small"] = sum(
        1 for i in range(1, N) if i % ROW and (d[i] - d[i - 1]) % 10 in (0, 1, 9))
    early = sum(1 for i in range(1, N // 2 + 1)
                if (d[i] - d[i - 1]) % 10 in (0, 1, 9))
    late = sum(1 for i in range(N // 2 + 1, N)
               if (d[i] - d[i - 1]) % 10 in (0, 1, 9))
    out["late_minus_early_small"] = late - early
    return out


def propose(rng, centre):
    if not centre:
        return rng.randrange(10)
    x = rng.random() * sum(CENTRE)
    acc = 0.0
    for digit, w in enumerate(CENTRE):
        acc += w
        if x < acc:
            return digit
    return 9


def violation(d, i, cand, viol, window):
    """'repeat' / 'plus1' / 'minus1' / None for candidate at position i."""
    if window == "row":
        back = i % ROW
    else:
        back = min(window, i)
    for lag in range(1, back + 1):
        if cand == d[i - lag]:
            return "repeat"
    if viol == "abs1" and i > 0:
        step = (cand - d[i - 1]) % 10
        if step == 1:
            return "plus1"
        if step == 9:
            return "minus1"
    return None


def repick(rng, d, i, rejected, flavour, q, centre):
    if flavour == "redraw" or i == 0:
        return propose(rng, centre)
    if flavour == "addbump":
        return (rejected + rng.choice((3, 4))) % 10
    if flavour == "setprev":
        return (d[i - 1] + rng.choice((3, 4))) % 10
    if flavour == "mix":
        if rng.random() < q:
            return (d[i - 1] + rng.choice((3, 4))) % 10
        return (rejected + rng.choice((3, 4))) % 10
    if flavour == "jump34":
        return (d[i - 1] + rng.choice((3, 4, 6, 7))) % 10
    raise AssertionError(flavour)


def notice_rate(base, kind, i, boundary_scale, fatigue):
    rate = {"repeat": base[0], "plus1": base[1], "minus1": base[2]}[kind]
    if fatigue:
        t = i / (N - 1)
        end = {"repeat": 0.92, "plus1": 0.60, "minus1": 0.25}[kind]
        rate = rate + (end - rate) * t
    if i > 0 and i % ROW == 0:
        rate *= boundary_scale
    return rate


def gen_stream(rng, spec):
    (_, viol, base, flavour, q, window, bscale, centre, fatigue) = spec
    d = []
    effort = Counter()
    for i in range(N):
        cand = propose(rng, centre)
        rejects = 0
        while True:
            effort["proposals"] += 1
            back = (i % ROW) if window == "row" else min(window, i)
            effort["comparisons"] += back + (1 if i > 0 else 0)
            kind = violation(d, i, cand, viol, window)
            if kind is None:
                break
            if rng.random() >= notice_rate(base, kind, i, bscale, fatigue):
                effort["unnoticed"] += 1
                break  # typed anyway: author never noticed it
            effort["repicks"] += 1
            rejects += 1
            if rejects > 200:
                raise Truncated()
            if rejects > 12:
                effort["fallbacks"] += 1
                cand = propose(rng, centre)
            else:
                cand = repick(rng, d, i, cand, flavour, q, centre)
        d.append(cand)
    assert len(d) == N
    return d, effort


def joint_local(m):
    return (m["lag1"] == 0 and m["lag2"] == 0 and m["lag3"] == 0
            and 0 <= m["plus1"] <= 12 and 20 <= m["minus1"] <= 36
            and 308 <= m["share34"] <= 348)


def joint_full(m):
    return joint_local(m) and m["lag28"] >= 85 and m["lag29"] >= 85


def main():
    real = load_digits()
    real_m = metrics(real)
    assert real_m["lag1"] == real_m["lag2"] == real_m["lag3"] == 0
    assert real_m["plus1"] == 6 and real_m["minus1"] == 28
    assert real_m["share34"] == 328
    assert (real_m["lag9"], real_m["lag10"], real_m["lag19"],
            real_m["lag28"], real_m["lag29"]) == (89, 92, 99, 104, 105)
    for name in METRICS:
        print("real metric=%s value=%d" % (name, real_m[name]))

    total_streams = 0
    total_truncated = 0
    for idx, spec in enumerate(MODELS):
        model = spec[0]
        rng = random.Random(255001 + idx)
        below = Counter()
        equal = Counter()
        sums = Counter()
        done = truncated = joint = jointf = 0
        for _ in range(REPS):
            try:
                stream, effort = gen_stream(rng, spec)
            except Truncated:
                truncated += 1
                continue
            m = metrics(stream)
            done += 1
            if joint_local(m):
                joint += 1
            if joint_full(m):
                jointf += 1
            for name in METRICS:
                sums[name] += m[name]
                if m[name] < real_m[name]:
                    below[name] += 1
                elif m[name] == real_m[name]:
                    equal[name] += 1
            for name in EFFORT:
                sums[name] += effort[name]
        total_streams += done
        total_truncated += truncated
        core = tuple(c for c in CORE
                     if not (model in FITTED and c in ("plus1", "minus1")))
        core_extreme = []
        for name in METRICS:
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
        for name in EFFORT:
            print("model=%s effort=%s sim_mean_x100=%d reps=%d"
                  % (model, name,
                     round(100 * sums[name] / done) if done else 0, done))
        joint_frac = joint / done if done else 0.0
        jointf_frac = jointf / done if done else 0.0
        if truncated:
            verdict = "inconclusive_truncated"
        elif jointf_frac >= 0.01 and len(core_extreme) <= 1:
            verdict = "can_produce_full"
        elif joint_frac >= 0.01:
            verdict = "can_produce_local_only"
        elif joint > 0 and len(core_extreme) < 3:
            verdict = "borderline"
        else:
            verdict = "rejected_as_sole_manual_process"
        print("summary model=%s streams=%d truncated=%d joint_local=%d "
              "joint_local_frac_x10000=%d joint_full=%d "
              "joint_full_frac_x10000=%d core_extreme_count=%d "
              "core_extreme=%s verdict=%s"
              % (model, done, truncated, joint,
                 round(10000 * joint_frac), jointf,
                 round(10000 * jointf_frac), len(core_extreme),
                 ",".join(core_extreme) or "none", verdict))
    print("candidates_checked=0 hits=0 streams=%d truncated=%d cap=%d"
          % (total_streams, total_truncated, CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
