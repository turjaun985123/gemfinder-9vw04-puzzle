"""Seat 243 (batch 25): retrofit embedding C, grey-map construction.

Question: if the author knew a key/fragment first and built the grid
around it, with the 20 grey (O-pair) digits encoding 20 picks, do the
observed grey-digit properties and the digit-stream fingerprint arise
naturally?  Causal orders simulated:

  digit_first_uniform   author chooses d in 0..9, plants the pick there
  base58_index_mod10    d = Base58 index of key char, mod 10
  base58_ascii_mod10    d = ASCII code of key char, mod 10
  search_digit_distance filler first; d = distance ahead to the next
                        pair whose digit is the wanted digit char,
                        conditioned on distance <= 9 (author retries
                        the filler window); first-try feasibility kept
  search_letter_distance d = cycle distance from O to the wanted letter;
                        feasible only if <= 9 (10 of 26 letters)
  overwrite             fingerprint-ish constrained filler generated,
                        then O digits overwritten with uniform d
  conditioned_forced    constrained filler generated around preset
                        uniform O digits (sequential, no lookahead)
  conditioned_search    same, preset d from the search-distance law
  allowed_set           at O, d chosen uniformly from the 7 digits not
                        in the previous 3 (pick pool <= 7); lag bans
                        preserved by construction

Real anchors (public grid): O/M/G/N digit strings, P distinct/arc,
boundary lag-equality involvements for O vs controls M/G/N.
Counts/means only.  No candidate, key char, scalar or WIF is printed;
0 oracle checks.  Hard cap 20000 generated replicates, asserted.
Pure stdlib.  Not run locally (workspace law: CI is the judge).
"""
import os
import random
from collections import Counter

CAP = 20000
BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
EXPECTED = {
    "O": "10219675314392290314",
    "M": "68731067807659145623",
    "G": "83243758425942567565",
    "N": "89348895941534286895",
}

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
with open(os.path.join(ROOT, "data", "grid.txt")) as fh:
    rows = [line.strip() for line in fh if line.strip()]
assert len(rows) == 21 and all(len(r) == 50 for r in rows), "grid shape"
flat = "".join(rows)
letters = flat[0::2]
digits = [int(c) for c in flat[1::2]]
assert len(letters) == 525 and len(digits) == 525, "pairs"
assert letters == "".join(CYCLE[i % 26] for i in range(525)), "cycle"

POS = {}
for i, ch in enumerate(letters):
    POS.setdefault(ch, []).append(i)
SEQ = {ch: [digits[i] for i in POS[ch]] for ch in POS}
for ch, want in EXPECTED.items():
    assert "".join(str(d) for d in SEQ[ch]) == want, "anchor " + ch
assert set(SEQ["P"]) == {0, 1, 6, 7, 8}, "P arc anchor"
O_POS = POS["O"]
O_SET = set(O_POS)
assert len(O_POS) == 20, "O count"


def seq_stats(seq):
    counts = Counter(seq)
    best6 = 0
    best5 = 0
    for s in range(10):
        best6 = max(best6, sum(counts[(s + k) % 10] for k in range(6)))
        best5 = max(best5, sum(counts[(s + k) % 10] for k in range(5)))
    return {
        "sum": sum(seq),
        "distinct": len(counts),
        "count8": counts[8],
        "count1": counts[1],
        "count9": counts[9],
        "arc0_5": sum(counts[k] for k in range(6)),
        "best6": best6,
        "best5": best5,
    }


def boundary(digs, positions):
    """Lag-1..3 equality involvements and signed steps touching positions."""
    eq = 0
    for i in positions:
        for lag in (1, 2, 3):
            if i - lag >= 0 and digs[i] == digs[i - lag]:
                eq += 1
            if i + lag < len(digs) and digs[i] == digs[i + lag]:
                eq += 1
    plus1 = minus1 = steps = 0
    pos = set(positions)
    for i in range(len(digs) - 1):
        if i in pos or (i + 1) in pos:
            steps += 1
            if digs[i + 1] - digs[i] == 1:
                plus1 += 1
            if digs[i + 1] - digs[i] == -1:
                minus1 += 1
    return eq, plus1, minus1, steps


def global_lag123(digs):
    return sum(
        1
        for lag in (1, 2, 3)
        for i in range(len(digs) - lag)
        if digs[i] == digs[i + lag]
    )


# --- real anchors ------------------------------------------------------
for ch in ("O", "M", "G", "N", "P"):
    st = seq_stats(SEQ[ch])
    eq, p1, m1, steps = boundary(digits, POS[ch])
    print(
        "real letter={} n={} sum={} distinct={} count8={} count1={} "
        "count9={} arc0_5={} best6={} best5={} boundary_eq123={} "
        "boundary_plus1={} boundary_minus1={} boundary_steps={}".format(
            ch, len(SEQ[ch]), st["sum"], st["distinct"], st["count8"],
            st["count1"], st["count9"], st["arc0_5"], st["best6"],
            st["best5"], eq, p1, m1, steps))
print("real global_lag123_eq={} letters_min_distinct={} "
      "letters_max_best6={} letters_distinct_le5={}".format(
          global_lag123(digits),
          min(seq_stats(SEQ[c])["distinct"] for c in SEQ),
          max(seq_stats(SEQ[c])["best6"] for c in SEQ),
          sum(1 for c in SEQ if seq_stats(SEQ[c])["distinct"] <= 5)))

OBS = seq_stats(SEQ["O"])
TOTAL = [0]


class SeqAcc(object):
    """Accumulate how often a simulated 20-digit sequence matches or
    beats each observed grey property (thresholds from the real O)."""

    def __init__(self, name):
        self.name = name
        self.n = 0
        self.sum_le = 0
        self.distinct_ge = 0
        self.no8 = 0
        self.best6_ge = 0
        self.count1_ge = 0
        self.count9_ge = 0
        self.joint = 0
        self.sum_total = 0
        self.distinct_total = 0
        self.best6_total = 0
        self.arc0_5_total = 0

    def add(self, seq):
        st = seq_stats(seq)
        self.n += 1
        self.sum_le += st["sum"] <= OBS["sum"]
        self.distinct_ge += st["distinct"] >= OBS["distinct"]
        self.no8 += st["count8"] == 0
        self.best6_ge += st["best6"] >= OBS["best6"]
        self.count1_ge += st["count1"] >= OBS["count1"]
        self.count9_ge += st["count9"] >= OBS["count9"]
        self.joint += (
            st["sum"] <= OBS["sum"]
            and st["distinct"] >= OBS["distinct"]
            and st["count8"] == 0
            and st["best6"] >= OBS["best6"])
        self.sum_total += st["sum"]
        self.distinct_total += st["distinct"]
        self.best6_total += st["best6"]
        self.arc0_5_total += st["arc0_5"]

    def report(self, extra=""):
        TOTAL[0] += self.n
        print(
            "family={} generated={} mean_sum_x1000={} sum_le_obs={} "
            "mean_distinct_x1000={} distinct_ge_obs={} no8={} "
            "mean_best6_x1000={} best6_ge_obs={} mean_arc0_5_x1000={} "
            "count1_ge_obs={} count9_ge_obs={} joint={}{}".format(
                self.name, self.n,
                self.sum_total * 1000 // self.n, self.sum_le,
                self.distinct_total * 1000 // self.n, self.distinct_ge,
                self.no8,
                self.best6_total * 1000 // self.n, self.best6_ge,
                self.arc0_5_total * 1000 // self.n,
                self.count1_ge, self.count9_ge, self.joint, extra))


def trunc_geom_digit(rng):
    """Distance 0..9 to next wanted digit, conditioned on <= 9.
    Returns (distance, first_try_ok, tries)."""
    tries = 0
    while True:
        tries += 1
        dist = None
        for k in range(10):
            if rng.random() < 0.1:
                dist = k
                break
        if dist is not None:
            return dist, tries == 1, tries


# --- sequence families -------------------------------------------------
rng = random.Random(243001)
acc = SeqAcc("digit_first_uniform")
for _ in range(3000):
    acc.add([rng.randrange(10) for _ in range(20)])
acc.report()

rng = random.Random(243002)
acc = SeqAcc("base58_index_mod10")
for _ in range(2000):
    acc.add([rng.randrange(58) % 10 for _ in range(20)])
acc.report()

rng = random.Random(243003)
acc = SeqAcc("base58_ascii_mod10")
for _ in range(2000):
    acc.add([ord(BASE58[rng.randrange(58)]) % 10 for _ in range(20)])
acc.report()

rng = random.Random(243004)
acc = SeqAcc("search_digit_distance")
first_try_picks = 0
all20_first_try = 0
tries_total = 0
for _ in range(3000):
    seq = []
    ok = 0
    for _ in range(20):
        dist, first_ok, tries = trunc_geom_digit(rng)
        seq.append(dist)
        ok += first_ok
        tries_total += tries
    first_try_picks += ok
    all20_first_try += ok == 20
    acc.add(seq)
acc.report(" first_try_picks={} all20_first_try={} mean_tries_x1000={}"
           .format(first_try_picks, all20_first_try,
                   tries_total * 1000 // (3000 * 20)))

rng = random.Random(243005)
feasible_picks = 0
all20_feasible = 0
feasible_hist = Counter()
o_cycle_idx = CYCLE.index("O")
for _ in range(2000):
    ok = 0
    for _ in range(20):
        want = chr(ord("A") + rng.randrange(26))
        dist = (CYCLE.index(want) - o_cycle_idx) % 26
        ok += dist <= 9
    feasible_picks += ok
    feasible_hist[ok] += 1
    all20_feasible += ok == 20
TOTAL[0] += 2000
print("family=search_letter_distance generated=2000 "
      "mean_feasible_picks_x1000={} all20_feasible={} "
      "feasible_ge15={}".format(
          feasible_picks * 1000 // 2000, all20_feasible,
          sum(v for k, v in feasible_hist.items() if k >= 15)))


# --- stream families ---------------------------------------------------
def gen_constrained(rng, forced=None, allowed_o=False):
    """525 digits, lag-1..3 ban, +1 suppressed, |step| 3/4 favoured.
    forced: dict position->digit preset by the encoding (may violate
    the ban against the previous 3; violations counted).  allowed_o:
    at O positions choose uniformly outside the previous 3."""
    digs = []
    violations = 0
    for i in range(525):
        prev3 = digs[-3:]
        if forced is not None and i in forced:
            d = forced[i]
            if d in prev3:
                violations += 1
        elif allowed_o and i in O_SET:
            d = rng.choice([x for x in range(10) if x not in prev3])
        else:
            choices = []
            weights = []
            for x in range(10):
                if x in prev3:
                    continue
                w = 1.0
                if digs:
                    diff = x - digs[-1]
                    if diff == 1:
                        w = 0.2
                    elif abs(diff) in (3, 4):
                        w = 3.0
                choices.append(x)
                weights.append(w)
            d = rng.choices(choices, weights)[0]
        digs.append(d)
    return digs, violations


class StreamAcc(object):
    def __init__(self, name):
        self.name = name
        self.n = 0
        self.o_eq_total = 0
        self.o_eq_zero = 0
        self.global_zero = 0
        self.global_total = 0
        self.o_plus1_total = 0
        self.ctrl_eq_total = {"M": 0, "G": 0, "N": 0}
        self.violations_total = 0
        self.seq = SeqAcc(name + "_oseq")

    def add(self, digs, violations=0):
        self.n += 1
        eq, p1, _m1, _steps = boundary(digs, O_POS)
        self.o_eq_total += eq
        self.o_eq_zero += eq == 0
        g = global_lag123(digs)
        self.global_total += g
        self.global_zero += g == 0
        self.o_plus1_total += p1
        for ch in ("M", "G", "N"):
            self.ctrl_eq_total[ch] += boundary(digs, POS[ch])[0]
        self.violations_total += violations
        self.seq.add([digs[i] for i in O_POS])

    def report(self):
        TOTAL[0] += self.n
        print(
            "family={} generated={} mean_o_boundary_eq123_x1000={} "
            "o_eq_zero={} mean_global_lag123_x1000={} global_zero={} "
            "mean_o_boundary_plus1_x1000={} mean_ctrl_eq123_x1000="
            "M:{} G:{} N:{} mean_forced_violations_x1000={}".format(
                self.name, self.n,
                self.o_eq_total * 1000 // self.n, self.o_eq_zero,
                self.global_total * 1000 // self.n, self.global_zero,
                self.o_plus1_total * 1000 // self.n,
                self.ctrl_eq_total["M"] * 1000 // self.n,
                self.ctrl_eq_total["G"] * 1000 // self.n,
                self.ctrl_eq_total["N"] * 1000 // self.n,
                self.violations_total * 1000 // self.n))
        # O-sequence stats for this family; not double-counted in cap.
        n = self.seq.n
        print(
            "family={}_oseq generated=0 mean_sum_x1000={} sum_le_obs={} "
            "mean_distinct_x1000={} distinct_ge_obs={} no8={} "
            "best6_ge_obs={} joint={}".format(
                self.name,
                self.seq.sum_total * 1000 // n, self.seq.sum_le,
                self.seq.distinct_total * 1000 // n,
                self.seq.distinct_ge, self.seq.no8,
                self.seq.best6_ge, self.seq.joint))


rng = random.Random(243006)
acc = StreamAcc("overwrite")
for _ in range(3000):
    digs, _v = gen_constrained(rng)
    for i in O_POS:
        digs[i] = rng.randrange(10)
    acc.add(digs)
acc.report()

rng = random.Random(243007)
acc = StreamAcc("conditioned_forced")
for _ in range(2000):
    forced = {i: rng.randrange(10) for i in O_POS}
    digs, viol = gen_constrained(rng, forced=forced)
    acc.add(digs, viol)
acc.report()

rng = random.Random(243008)
acc = StreamAcc("conditioned_search")
for _ in range(1000):
    forced = {i: trunc_geom_digit(rng)[0] for i in O_POS}
    digs, viol = gen_constrained(rng, forced=forced)
    acc.add(digs, viol)
acc.report()

rng = random.Random(243009)
acc = StreamAcc("allowed_set")
for _ in range(2000):
    digs, _v = gen_constrained(rng, allowed_o=True)
    acc.add(digs)
acc.report()

assert TOTAL[0] == CAP, "cap accounting"
print("total_generated={} cap={} oracle_checked=0 hits=0 "
      "relation_hits=0".format(TOTAL[0], CAP))
