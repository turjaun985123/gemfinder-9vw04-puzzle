"""Seat 242 (batch 25): retrofit embedding B -- token forced twice.

Question: if the author had forced the token ``9vw04`` twice (the
2025-01-02 mask ``******9vw04********************9vw04``) into a
synthetic WIF / WIF-derived grid, what would it have cost, by which
route, and what fingerprint would each route leave versus the real
grid?  Routes priced:

  1. grind a WIF (vanity search over random keys) until it contains
     the token -- literal, ``0 -> o`` repaired, case variants;
     once / twice; anywhere / mask positions / mask spacing;
     substring reading vs each-of-5-chars-twice count reading;
  2. edit a grid after generation (literal overwrite, letter-slot
     forcing, digit-slot forcing) -- fingerprint breaks created;
  3. construct the grid around the embedding (lookahead generator)
     -- fingerprint cost when the author builds, not edits.

Analytic probabilities are exact for a uniform Base58 string
(interior WIF positions are near-uniform; the synthetic-WIF sample
below validates the 58^-k scaling empirically at k = 1, 2, 3 where
counts are observable, and the k = 5, 10 prices are the analytic
extrapolation -- a 20,000 cap cannot observe a 1e-7 event).

Counts only: labels and numbers are printed.  No synthetic WIF,
scalar, grid, candidate or key material is printed.  Oracle
candidates checked: 0 (synthetic keys are never compared with the
target; no pubkey/address is derived).  Hard cap: 20,000 generated
objects total, asserted.  Pure stdlib.  Not run locally (workspace
law: CI is the judge).
"""
import hashlib
import math
import os
import random
import sys
from collections import Counter

CAP = 20000
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
TOKEN_LITERAL = "9vw04"
TOKEN_REPAIRED = "9vwo4"          # unique case-preserving Base58 repair
MASK = "******9vw04********************9vw04"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
CURVE_ORDER = int(
    "FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141",
    16)

N_WIF = 6000
N_BAN_EDIT = 2000
N_IID_EDIT = 1000
N_CONSTRUCT = 1000
N_LETTER_EDIT = 2000
GENERATED = N_WIF + N_BAN_EDIT + N_IID_EDIT + N_CONSTRUCT + N_LETTER_EDIT

# Digit-slot embedding used for the edit/construct simulations: ten
# specified digit values (token twice, letters mapped v->1, w->2;
# only the equality pattern matters for fingerprint cost), at
# extraction positions spaced far apart, as a grey-map-style
# extraction would pick them.
EMBED_POS = [40 + 52 * i for i in range(10)]
EMBED_VAL = [9, 1, 2, 0, 4, 9, 1, 2, 0, 4]


def log2(x):
    return math.log(x) / math.log(2.0)


def price(label, p):
    """Print one analytic price: probability and expected trials."""
    if p <= 0.0:
        print("price {} p=0 expected_trials=inf bits=inf".format(label))
    else:
        print("price {} log10_p={:.3f} expected_trials={:.4g} "
              "bits={:.2f}".format(label, math.log10(p), 1.0 / p,
                                    -log2(p)))


def count_probability(n, mode):
    """P(each of 5 specified chars meets `mode`) in a uniform
    Base58 string of length n.  mode: 'exactly2' or 'atleast2'.
    Float DP over capped counts (3^5 states); exact to float
    precision for the uniform-string model."""
    # state: tuple of 5 counts capped at 2 -> probability
    states = {(0, 0, 0, 0, 0): 1.0}
    for _ in range(n):
        nxt = {}
        for state, prob in states.items():
            # one of the 53 non-specified chars
            nxt[state] = nxt.get(state, 0.0) + prob * 53.0 / 58.0
            for i in range(5):
                lst = list(state)
                lst[i] = min(2, lst[i] + 1)
                key = tuple(lst)
                nxt[key] = nxt.get(key, 0.0) + prob / 58.0
        states = nxt
    if mode == "exactly2":
        # capped DP cannot distinguish 2 from >2; use closed form
        # n! / (2!^5 (n-10)!) * 53^(n-10) / 58^n instead.
        logp = (math.lgamma(n + 1) - 5 * math.log(2.0)
                - math.lgamma(n - 9) + (n - 10) * math.log(53.0)
                - n * math.log(58.0))
        return math.exp(logp)
    return states.get((2, 2, 2, 2, 2), 0.0)


def analytic_prices():
    assert len(MASK) == 36, "mask length"
    assert MASK[6:11] == TOKEN_LITERAL, "mask first token slot"
    assert MASK[31:36] == TOKEN_LITERAL, "mask second token slot"
    assert "0" not in B58_SET and "O" not in B58_SET, "base58 exclusions"
    assert "o" in B58_SET, "lowercase o is base58"
    assert not all(c in B58_SET for c in TOKEN_LITERAL), "literal invalid"
    assert all(c in B58_SET for c in TOKEN_REPAIRED), "repaired valid"
    # Case variants that stay in Base58: v/V, w/W, o only (0 and O
    # are both excluded) -> 4 spellings.
    variants = ["9" + a + b + "o4" for a in "vV" for b in "wW"]
    assert len(variants) == 4, "variant count"
    assert all(all(c in B58_SET for c in v) for v in variants), \
        "variants valid"

    p5 = 58.0 ** -5        # one specified 5-char substring, one slot
    p10 = 58.0 ** -10      # two specified slots
    # Non-overlapping start pairs in a 52-char WIF (starts 0..47,
    # |i-j| >= 5): 43 + 42 + ... + 1 = 946.  Token has no
    # self-overlap, so overlapping double occurrences are impossible
    # and the union bound is tight at this scale.
    pairs52 = sum(48 - d for d in range(5, 48))
    assert pairs52 == 946, "window pair count"
    print("analytic windows52={} pairs52={} log2_58={:.4f}".format(
        48, pairs52, log2(58.0)))

    price("literal_twice_anywhere", 0.0)
    price("literal_once_anywhere", 0.0)
    price("repaired_once_specified_slot", p5)
    price("repaired_once_anywhere52", 48 * p5)
    price("repaired_once_anywhere51", 47 * p5)
    price("repaired_once_anywhere36", 32 * p5)
    price("repaired_twice_mask_slots36", p10)
    price("repaired_twice_mask_spacing25_in52", 23 * p10)
    price("repaired_twice_anywhere52", pairs52 * p10)
    price("casevariant_once_anywhere52", 4 * 48 * p5)
    price("casevariant_twice_anywhere52", 16 * pairs52 * p10)
    for n in (36, 51, 52):
        price("each5_exactly_twice_len{}".format(n),
              count_probability(n, "exactly2"))
        price("each5_atleast_twice_len{}".format(n),
              count_probability(n, "atleast2"))
    # Grid-side grind equivalents: specified digit values.
    price("grid_10_specified_digits", 10.0 ** -10)
    price("grid_6_specified_digits_token_digits_twice", 10.0 ** -6)


def base58_encode(raw):
    n = int.from_bytes(raw, "big")
    out = []
    while n > 0:
        n, r = divmod(n, 58)
        out.append(B58[r])
    pad = 0
    for b in raw:
        if b == 0:
            pad += 1
        else:
            break
    return B58[0] * pad + "".join(reversed(out))


def synthetic_wif(rng):
    while True:
        scalar = rng.getrandbits(256)
        if 1 <= scalar < CURVE_ORDER:
            break
    payload = b"\x80" + scalar.to_bytes(32, "big") + b"\x01"
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    return base58_encode(payload + checksum)


def occurrences(text, needle):
    count = 0
    start = 0
    while True:
        idx = text.find(needle, start)
        if idx < 0:
            return count
        count += 1
        start = idx + 1


def wif_sample():
    rng = random.Random(24220261212)
    first_char = Counter()
    char_freq = Counter()
    substr = Counter()
    each_exactly2 = 0
    each_atleast2 = 0
    mask_slot_hits = 0
    len_ok = 0
    for _ in range(N_WIF):
        wif = synthetic_wif(rng)
        if len(wif) == 52 and wif[0] in "KL":
            len_ok += 1
        first_char[wif[0]] += 1
        counts = Counter(wif)
        for c in TOKEN_REPAIRED:
            char_freq[c] += counts.get(c, 0)
        if all(counts.get(c, 0) == 2 for c in TOKEN_REPAIRED):
            each_exactly2 += 1
        if all(counts.get(c, 0) >= 2 for c in TOKEN_REPAIRED):
            each_atleast2 += 1
        for needle in ("v", "vw", "vwo", TOKEN_REPAIRED):
            substr[needle] += occurrences(wif, needle)
        if wif[6:11] == TOKEN_REPAIRED and wif[31:36] == TOKEN_REPAIRED:
            mask_slot_hits += 1
    print("wif_sample n={} len52_KL={} first_K={} first_L={} "
          "first_other={}".format(
              N_WIF, len_ok, first_char.get("K", 0),
              first_char.get("L", 0),
              N_WIF - first_char.get("K", 0) - first_char.get("L", 0)))
    for c in TOKEN_REPAIRED:
        print("wif_charfreq char={} count={} expected={:.1f}".format(
            c, char_freq[c], N_WIF * 52.0 / 58.0))
    # Empirical 58^-k validation at observable k.
    for needle, windows in (("v", 52), ("vw", 51), ("vwo", 50),
                            (TOKEN_REPAIRED, 48)):
        expected = N_WIF * windows * 58.0 ** -len(needle)
        print("wif_substr len={} observed={} expected={:.3f}".format(
            len(needle), substr[needle], expected))
    print("wif_each5 exactly2_observed={} exactly2_expected={:.3f} "
          "atleast2_observed={} atleast2_expected={:.3f} "
          "mask_slot_double_hits={}".format(
              each_exactly2,
              N_WIF * count_probability(52, "exactly2"),
              each_atleast2,
              N_WIF * count_probability(52, "atleast2"),
              mask_slot_hits))


def lag_repeats(digits):
    total = 0
    per_lag = []
    for lag in (1, 2, 3):
        c = sum(1 for i in range(len(digits) - lag)
                if digits[i] == digits[i + lag])
        per_lag.append(c)
        total += c
    return total, per_lag


def step_counts(digits):
    plus = sum(1 for a, b in zip(digits, digits[1:]) if b - a == 1)
    minus = sum(1 for a, b in zip(digits, digits[1:]) if b - a == -1)
    return plus, minus


def ban_stream(rng, n=525):
    """Rejection sampler with lag-1..3 repeat ban (real-grid core
    fingerprint, seat 240): next digit uniform among digits not in
    the previous three."""
    digits = []
    while len(digits) < n:
        banned = set(digits[-3:])
        choices = [d for d in range(10) if d not in banned]
        digits.append(rng.choice(choices))
    return digits


def iid_stream(rng, n=525):
    return [rng.randrange(10) for _ in range(n)]


def edit_trial(digits):
    """Force EMBED_VAL at EMBED_POS post hoc; return fingerprint
    deltas."""
    before_lag, _ = lag_repeats(digits)
    before_plus, before_minus = step_counts(digits)
    edited = list(digits)
    edits = 0
    for pos, val in zip(EMBED_POS, EMBED_VAL):
        if edited[pos] != val:
            edits += 1
            edited[pos] = val
    after_lag, _ = lag_repeats(edited)
    after_plus, after_minus = step_counts(edited)
    counts = Counter(edited)
    return {
        "edits": edits,
        "lag_before": before_lag,
        "lag_after": after_lag,
        "lag_created": after_lag - before_lag,
        "plus_delta": after_plus - before_plus,
        "minus_delta": after_minus - before_minus,
        "count9": counts.get(9, 0),
        "count0": counts.get(0, 0),
        "count4": counts.get(4, 0),
    }


def summarise(label, trials):
    n = len(trials)
    edits = [t["edits"] for t in trials]
    created = [t["lag_created"] for t in trials]
    print("{} n={} edits_mean={:.3f} edits_min={} edits_max={} "
          "lag_created_mean={:.3f} lag_created_zero={} "
          "lag_after_zero={} plus_delta_mean={:.3f} "
          "minus_delta_mean={:.3f} count9_mean={:.2f} "
          "count0_mean={:.2f} count4_mean={:.2f}".format(
              label, n, sum(edits) / n, min(edits), max(edits),
              sum(created) / n,
              sum(1 for c in created if c == 0),
              sum(1 for t in trials if t["lag_after"] == 0),
              sum(t["plus_delta"] for t in trials) / n,
              sum(t["minus_delta"] for t in trials) / n,
              sum(t["count9"] for t in trials) / n,
              sum(t["count0"] for t in trials) / n,
              sum(t["count4"] for t in trials) / n))


def construct_stream(rng, n=525):
    """Build a ban stream around the forced embedding: lookahead
    excludes a forced value from the three positions before it, so
    the lag ban holds by construction.  No restarts."""
    forced = dict(zip(EMBED_POS, EMBED_VAL))
    digits = []
    for i in range(n):
        if i in forced:
            digits.append(forced[i])
            continue
        banned = set(digits[-3:])
        for ahead in (1, 2, 3):
            if i + ahead in forced:
                banned.add(forced[i + ahead])
        choices = [d for d in range(10) if d not in banned]
        assert choices, "constructive choices nonempty"
        digits.append(rng.choice(choices))
    return digits


def grid_simulations():
    rng = random.Random(242525)
    ban_trials = [edit_trial(ban_stream(rng)) for _ in range(N_BAN_EDIT)]
    summarise("edit_ban_stream", ban_trials)
    iid_trials = [edit_trial(iid_stream(rng)) for _ in range(N_IID_EDIT)]
    summarise("edit_iid_stream", iid_trials)

    construct = []
    for _ in range(N_CONSTRUCT):
        digits = construct_stream(rng)
        assert all(digits[p] == v for p, v in zip(EMBED_POS, EMBED_VAL)), \
            "embedding present by construction"
        construct.append(edit_trial(digits))
    # edit_trial on an already-embedded stream must need 0 edits;
    # its lag_after is the constructive fingerprint.
    summarise("construct_ban_stream", construct)

    # Letter-slot forcing: cycle stream of 525 letters starting at T;
    # force V, W, V, W at four random slots.  Each mismatch breaks
    # both adjacent cycle transitions (prev->forced and
    # forced->next are each correct iff forced == original).
    letters = [CYCLE[i % 26] for i in range(525)]
    mismatches = []
    breaks = []
    for _ in range(N_LETTER_EDIT):
        slots = rng.sample(range(1, 524), 4)
        mm = 0
        for slot, want in zip(slots, "VWVW"):
            if letters[slot] != want:
                mm += 1
        mismatches.append(mm)
        breaks.append(2 * mm)
    print("edit_letter_slots n={} mismatch_mean={:.3f} "
          "cycle_breaks_mean={:.3f} zero_break_trials={} "
          "available_V_slots={} available_W_slots={}".format(
              N_LETTER_EDIT, sum(mismatches) / N_LETTER_EDIT,
              sum(breaks) / N_LETTER_EDIT,
              sum(1 for b in breaks if b == 0),
              letters.count("V"), letters.count("W")))


def real_grid():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    with open(path) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    assert len(rows) == 21, "real rows"
    assert all(len(r) == 50 for r in rows), "real cols"
    text = "".join(rows)
    assert len(text) == 1050, "real chars"
    letters = [text[i] for i in range(0, 1050, 2)]
    digits = [int(text[i]) for i in range(1, 1050, 2)]
    assert len(letters) == 525 and len(digits) == 525, "pair split"
    alternation_breaks = sum(
        1 for i, c in enumerate(text)
        if c.isdigit() != (i % 2 == 1))
    lowercase = sum(1 for c in text if c.islower())
    cycle_breaks = sum(
        1 for i in range(524)
        if CYCLE[(CYCLE.index(letters[i]) + 1) % 26] != letters[i + 1])
    start_ok = 1 if letters[0] == "T" else 0
    lag_total, per_lag = lag_repeats(digits)
    plus, minus = step_counts(digits)
    dcounts = Counter(digits)
    print("real_grid alternation_breaks={} lowercase={} "
          "cycle_breaks={} starts_T={} lag123_repeats={} "
          "lag1={} lag2={} lag3={} step_plus1={} step_minus1={}".format(
              alternation_breaks, lowercase, cycle_breaks, start_ok,
              lag_total, per_lag[0], per_lag[1], per_lag[2],
              plus, minus))
    print("real_grid digit_counts={}".format(
        ",".join(str(dcounts.get(d, 0)) for d in range(10))))
    print("real_grid letter_slots V={} W={} O={} "
          "digit_substr_904={} text_substr_9VW04={} "
          "text_substr_9VWO4={}".format(
              letters.count("V"), letters.count("W"),
              letters.count("O"),
              occurrences("".join(str(d) for d in digits), "904"),
              occurrences(text, "9VW04"),
              occurrences(text, "9VWO4")))
    # Literal-overwrite fingerprint, deterministic: token pattern
    # D L L D D against grid parity, either starting parity.
    pattern = [c.isdigit() for c in TOKEN_LITERAL]
    for start_parity in (0, 1):
        mism = sum(1 for j, is_d in enumerate(pattern)
                   if is_d != ((start_parity + j) % 2 == 1))
        print("literal_overwrite start_parity={} parity_mismatches={} "
              "lowercase_per_token=2".format(start_parity, mism))


def main():
    assert GENERATED <= CAP, "cap"
    print("seat242 generated={} cap={} oracle_checked=0 hits=0".format(
        GENERATED, CAP))
    analytic_prices()
    real_grid()
    wif_sample()
    grid_simulations()
    print("seat242 done generated={} oracle_checked=0 hits=0".format(
        GENERATED))
    return 0


if __name__ == "__main__":
    sys.exit(main())
