#!/usr/bin/env python3
"""Agent 251 (batch 26): puzzle-first passphrase -> grid simulation A.

Synthetic only. Each replicate invents a structured passphrase (word
lengths 3-8, English-frequency letters; never a real/hint phrase),
expands it deterministically to 525 digits by one pre-registered
rule, and scores only aggregate fingerprint metrics. Passphrases,
digit grids and derived material are never printed, stored, or
checked against any oracle. Output is variant names and counts/rates.

Puzzle-first operationalisation: author writes a phrase first, then
expands it to fill the 525 pairs (letters are the fixed cycle, so
only digits can carry the phrase). Expansion families a plausible
author might use, fixed before any run:
  repeat_*      phrase letters repeated, digit = letter value mod 10
                (sentence length, or fixed lengths 5 / 36 sourced
                from the token / 36-char mask example; 13 / 26 are
                period-alignment PROBES, labelled fitted, excluded
                from "predicts" -- chosen because 26-step P-phase
                sampling collapses under those periods)
  repeat_shift_* each repeat pass shifted +1, or digit shifted by
                absolute position (author avoiding plain repeats)
  cycle_add/sub phrase value combined with the fixed letter-cycle
                value at that position, mod 10
  hash_*        SHA-256(phrase || counter) byte / decimal / hex
                digit stream
  prng/lcg      PRNG seeded from the phrase hash
  control_iid   no-phrase iid digits (the null every hash-like
                expansion should resemble)

Note: under every rule above, phrase *semantics* cannot affect the
digits except through length and letter-frequency profile. That is
itself part of the test: a structured passphrase buys structure
only where the expansion preserves it (repeat/cycle rules).

Frozen fingerprint bands (seat 241 definitions, real in brackets;
script asserts the real values against data/grid.txt first):
  lag123_zero   lag_eq_1 = lag_eq_2 = lag_eq_3 = 0     [0,0,0]
  asym_band     plus1 <= 12, 18 <= minus1 <= 38,
                plus1/(plus1+minus1) <= 0.25            [6, 28]
  share34_band  share34_mod >= 0.57                     [328/524]
  p_band        p_distinct <= 5                         [5]
  balanced_band balanced_rows >= 12                     [15/21]
A non-probe variant PREDICTS only if every marginal band rate
>= 0.05 AND joint all-five rate >= 0.01 (same bar as seat 241,
per agent-250 rule P2 symmetric accounting).

Cap: 16 variants x 1000 replicates = 16,000 sims <= 20,000,
asserted before running. Oracle checks: 0. Hits: 0 by design.

Usage (CI): python tools/ci/check_251_puz.py [path/to/grid.txt]
"""

import hashlib
import random
import sys
from pathlib import Path

N_DIGITS = 525
CAP = 20000
REPS = 1000
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
P_PHASE = CYCLE.index("P")          # 17
MARGINAL_MIN = 0.05
JOINT_MIN = 0.01
# English letter frequencies (per mille, a..z) for synthetic phrases.
FREQ = [82, 15, 28, 43, 127, 22, 20, 61, 70, 2, 8, 40, 24,
        67, 75, 19, 1, 60, 63, 91, 28, 10, 24, 2, 20, 1]


# --- synthetic structured passphrase (never printed) ------------------------

def make_phrase(rng, exact_len=None):
    """Letter values 0-25. Structured: 4-7 words of 3-8 letters,
    or exactly exact_len letters when a length is being probed."""
    if exact_len is not None:
        return rng.choices(range(26), weights=FREQ, k=exact_len)
    vals = []
    for _ in range(rng.randint(4, 7)):
        vals += rng.choices(range(26), weights=FREQ,
                             k=rng.randint(3, 8))
    return vals


def phrase_bytes(vals):
    return bytes(97 + v for v in vals)


# --- expansions: passphrase values -> 525 digits ----------------------------

def exp_repeat(vals):
    L = len(vals)
    return [vals[i % L] % 10 for i in range(N_DIGITS)]


def exp_repeat_ord(vals):
    # ord('a'+v) mod 10 == (v + 7) mod 10: a constant shift of repeat.
    L = len(vals)
    return [(vals[i % L] + 7) % 10 for i in range(N_DIGITS)]


def exp_repeat_shift_pass(vals):
    L = len(vals)
    return [(vals[i % L] + i // L) % 10 for i in range(N_DIGITS)]


def exp_repeat_shift_pos(vals):
    L = len(vals)
    return [(vals[i % L] + i) % 10 for i in range(N_DIGITS)]


def exp_cycle(vals, sign):
    L = len(vals)
    cyc = [ord(c) - 65 for c in CYCLE]
    return [(vals[i % L] + sign * cyc[i % 26]) % 10
            for i in range(N_DIGITS)]


def _hash_blocks(vals):
    seed = phrase_bytes(vals)
    counter = 0
    while True:
        yield hashlib.sha256(seed + counter.to_bytes(4, "big")).digest()
        counter += 1


def exp_hash_bytes(vals):
    out = []
    for block in _hash_blocks(vals):
        out += [b % 10 for b in block]
        if len(out) >= N_DIGITS:
            return out[:N_DIGITS]


def exp_hash_decimal(vals):
    out = []
    for block in _hash_blocks(vals):
        out += [int(ch) for ch in str(int.from_bytes(block, "big"))]
        if len(out) >= N_DIGITS:
            return out[:N_DIGITS]


def exp_hash_hex(vals):
    out = []
    for block in _hash_blocks(vals):
        out += [int(ch, 16) % 10 for ch in block.hex()]
        if len(out) >= N_DIGITS:
            return out[:N_DIGITS]


def exp_prng(vals):
    seed = int.from_bytes(hashlib.sha256(phrase_bytes(vals)).digest(),
                          "big")
    rng = random.Random(seed)
    return [rng.randrange(10) for _ in range(N_DIGITS)]


def exp_lcg(vals):
    state = int.from_bytes(
        hashlib.sha256(phrase_bytes(vals)).digest()[:8], "big")
    out = []
    for _ in range(N_DIGITS):
        state = (6364136223846793005 * state
                 + 1442695040888963407) % (1 << 64)
        out.append((state >> 33) % 10)
    return out


# (name, fitted_probe, builder(rng) -> digits)
VARIANTS = [
    ("control_iid", False,
     lambda rng: [rng.randrange(10) for _ in range(N_DIGITS)]),
    ("repeat_sentence", False,
     lambda rng: exp_repeat(make_phrase(rng))),
    ("repeat_sentence_ord", False,
     lambda rng: exp_repeat_ord(make_phrase(rng))),
    ("repeat_len5_token", False,
     lambda rng: exp_repeat(make_phrase(rng, 5))),
    ("repeat_len36_mask", False,
     lambda rng: exp_repeat(make_phrase(rng, 36))),
    ("repeat_len13_probe", True,
     lambda rng: exp_repeat(make_phrase(rng, 13))),
    ("repeat_len26_probe", True,
     lambda rng: exp_repeat(make_phrase(rng, 26))),
    ("repeat_shift_pass", False,
     lambda rng: exp_repeat_shift_pass(make_phrase(rng))),
    ("repeat_shift_pos", False,
     lambda rng: exp_repeat_shift_pos(make_phrase(rng))),
    ("cycle_add", False,
     lambda rng: exp_cycle(make_phrase(rng), +1)),
    ("cycle_sub", False,
     lambda rng: exp_cycle(make_phrase(rng), -1)),
    ("hash_bytes_mod10", False,
     lambda rng: exp_hash_bytes(make_phrase(rng))),
    ("hash_decimal", False,
     lambda rng: exp_hash_decimal(make_phrase(rng))),
    ("hash_hex_mod10", False,
     lambda rng: exp_hash_hex(make_phrase(rng))),
    ("prng_seeded", False,
     lambda rng: exp_prng(make_phrase(rng))),
    ("lcg_seeded", False,
     lambda rng: exp_lcg(make_phrase(rng))),
]


# --- fingerprint (definitions identical to seats 233/241) -------------------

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


BAND_NAMES = ["lag123_zero", "asym_band", "share34_band",
              "p_band", "balanced_band"]


def main(argv):
    grid_path = Path(argv[1]) if len(argv) > 1 else Path("data/grid.txt")
    text = grid_path.read_text()
    real = [int(ch) for ch in text if ch.isdigit()]
    assert len(real) == N_DIGITS, "expected 525 digits"
    real_fp = fingerprint(real)
    # Frozen real fingerprint (seats 141/147/233/241). Failure voids run.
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
    print("agent-251 puzzle-first passphrase->grid simulation A")
    print("variants=%d reps_each=%d planned_sims=%d cap=%d truncated=0"
          % (len(VARIANTS), REPS, planned, CAP))
    print("real lag123=0,0,0 plus1=6 minus1=28 share34_count=328 "
          "p_distinct=5 balanced_rows=15")
    print("thresholds marginal_min=%.2f joint_min=%.2f"
          % (MARGINAL_MIN, JOINT_MIN))

    predicting = []
    sims_done = 0
    for vi, (name, fitted, builder) in enumerate(VARIANTS):
        rng = random.Random(251000 + vi)
        band_hits = dict.fromkeys(BAND_NAMES, 0)
        joint = 0
        sums = dict.fromkeys(
            ["lag_eq_1", "lag_eq_2", "lag_eq_3", "plus1_mod",
             "minus1_mod", "share34_count", "p_distinct",
             "balanced_rows"], 0.0)
        for _ in range(REPS):
            d = builder(rng)
            assert len(d) == N_DIGITS
            assert all(0 <= x <= 9 for x in d)
            fp = fingerprint(d)
            b = bands(fp)
            for k in BAND_NAMES:
                band_hits[k] += b[k]
            joint += all(b.values())
            for k in sums:
                sums[k] += fp[k]
            sims_done += 1
        rates = {k: band_hits[k] / REPS for k in BAND_NAMES}
        joint_rate = joint / REPS
        predicts = (not fitted
                    and all(r >= MARGINAL_MIN for r in rates.values())
                    and joint_rate >= JOINT_MIN)
        if predicts:
            predicting.append(name)
        print(
            "variant=%s fitted=%d reps=%d "
            "mean_lag123=%.1f,%.1f,%.1f mean_plus1=%.1f "
            "mean_minus1=%.1f mean_share34=%.1f mean_p=%.2f "
            "mean_balanced=%.2f "
            "rate_lag123=%.3f rate_asym=%.3f rate_share34=%.3f "
            "rate_p=%.3f rate_balanced=%.3f joint_rate=%.3f "
            "predicts=%d"
            % (name, fitted, REPS,
               sums["lag_eq_1"] / REPS, sums["lag_eq_2"] / REPS,
               sums["lag_eq_3"] / REPS, sums["plus1_mod"] / REPS,
               sums["minus1_mod"] / REPS, sums["share34_count"] / REPS,
               sums["p_distinct"] / REPS, sums["balanced_rows"] / REPS,
               rates["lag123_zero"], rates["asym_band"],
               rates["share34_band"], rates["p_band"],
               rates["balanced_band"], joint_rate, predicts))

    print("sims_done=%d cap=%d truncated=0 oracle_checks=0 hits=0"
          % (sims_done, CAP))
    print("nonfitted_variants_predicting=%d %s"
          % (len(predicting), ",".join(predicting) or "-"))
    print("verdict_rule: passphrase expansion A predicts the "
          "fingerprint only if a non-probe variant has every "
          "marginal band rate >= 0.05 and joint rate >= 0.01; "
          "period probes (len13/len26) can never count")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
