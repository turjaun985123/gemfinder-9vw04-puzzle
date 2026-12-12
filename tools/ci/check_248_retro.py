"""Seat 248 (batch 25): letter cycle under retrofit vs manual skip.

Observed two-block cycle (agent 239, re-asserted here from
data/grid.txt): rotated to A it is ACDEFGISTUVWYZ + ROBMJKHLXQNP,
a 14-letter alphabetical block plus the other 12 letters scrambled;
grid order starts at T, so the scrambled block sits between Z and A.

Question: did the author construct that cycle retrofit-style from
the key (WIF alphabet / key characters determining which block a
letter lands in), or manually (write the alphabet skipping 12
letters, append the skipped 12 shuffled, rotate the grid to T)?
Which model predicts the 14/12 split, the block boundary at Z|A,
and the grid start T?

Method: simulate each construction on synthetic character strings.
Synthetic WIF-like strings are a character-level model only
(compressed: first char K/L, then 51 uniform Base58 chars;
uncompressed: first char 5, then 50). They are NOT key candidates:
nothing is oracle-checked, nothing derived from them is printed
except integer counters, and no string is printed. Base58Check
value-range/checksum effects on character frequencies are ignored;
the membership impossibilities tested here (I in the alphabetical
block, O in the scrambled block, K/L both scrambled) hold for
every real WIF regardless of that approximation.

Counts only: family/property names and integer counters.
Hard cap: at most 20000 generated constructions in total
(planned 18000 simulated + deterministic set tests), asserted.
Pure stdlib. Not run locally (workspace law: CI is the judge).
"""
import math
import os
import random
import sys
from collections import OrderedDict

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CYCLE = "TUVWYZROBMJKHLXQNPACDEFGIS"
ALPHA_BLOCK = "ACDEFGISTUVWYZ"          # alphabetical block, 14
SCRAMBLED = "ROBMJKHLXQNP"              # scrambled block, 12, cycle order
BASE58 = ("123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
          "abcdefghijkmnopqrstuvwxyz")
CAP = 20000
TRIALS = 2000

TOTAL = [0]


def inversions(order):
    vals = [ord(c) - 65 for c in order]
    return sum(1 for i in range(len(vals))
               for j in range(i + 1, len(vals)) if vals[i] > vals[j])


def minus3_adj(order):
    return sum(1 for a, b in zip(order, order[1:])
               if ord(a) - ord(b) == 3)


def succ_adj(order):
    return sum(1 for a, b in zip(order, order[1:])
               if ord(b) - ord(a) == 1)


FREQ_ORDER = "ETAOINSHRDLUCMFWYPVBGKQJXZ"
FREQ_RANK = {c: i + 1 for i, c in enumerate(FREQ_ORDER)}
SCRABBLE = {}
for _letters, _score in [("AEIOULNRST", 1), ("DG", 2), ("BCMP", 3),
                         ("FHVWY", 4), ("K", 5), ("JX", 8),
                         ("QZ", 10)]:
    for _c in _letters:
        SCRABBLE[_c] = _score


def verify_observed():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "grid.txt")
    letters = []
    with open(path, "r") as fh:
        for line in fh:
            row = line.strip()
            if not row:
                continue
            assert len(row) == 50, "grid row width"
            letters.extend(row[0::2])
    assert len(letters) == 525, "grid letter count"
    for i, c in enumerate(letters):
        assert c == CYCLE[i % 26], "grid letter cycle"
    rotated = CYCLE[CYCLE.index("A"):] + CYCLE[:CYCLE.index("A")]
    assert rotated == ALPHA_BLOCK + SCRAMBLED, "two-block split"
    assert "".join(sorted(ALPHA_BLOCK)) == ALPHA_BLOCK, "alpha sorted"
    assert sorted(ALPHA_BLOCK + SCRAMBLED) == list(ALPHA), "partition"
    # Hand-derived facts the verdict rests on; asserted, not assumed.
    assert "I" in ALPHA_BLOCK and "O" in SCRAMBLED, "I/O split"
    assert "K" in SCRAMBLED and "L" in SCRAMBLED, "K/L scrambled"
    assert "I" not in BASE58 and "O" not in BASE58, "base58 excludes"
    assert len(BASE58) == 58 and len(set(BASE58)) == 58, "base58"
    assert inversions(SCRAMBLED) == 28, "scrambled inversions"
    assert minus3_adj(SCRAMBLED) == 4, "scrambled -3 steps"
    assert succ_adj(SCRAMBLED) == 1, "scrambled successor steps"
    assert sum(FREQ_RANK[c] for c in SCRAMBLED) == 184, "freq sum"
    assert sum(SCRABBLE[c] for c in SCRAMBLED) == 48, "scrabble sum"
    print("observed grid_letters={} alpha_block={} scrambled={} "
          "scrambled_inversions={} scrambled_minus3={} "
          "scrambled_succ={} scrambled_freq_rank_sum={} "
          "scrambled_scrabble_sum={}".format(
              len(letters), len(ALPHA_BLOCK), len(SCRAMBLED),
              inversions(SCRAMBLED), minus3_adj(SCRAMBLED),
              succ_adj(SCRAMBLED),
              sum(FREQ_RANK[c] for c in SCRAMBLED),
              sum(SCRABBLE[c] for c in SCRAMBLED)))


# --- construction models ------------------------------------------------
# Each yields (alpha_order, scrambled_order, cycle_order,
# construction_start). alpha_order is the alphabetical block in
# cycle order; scrambled_order the scrambled block in cycle order;
# cycle_order the full 26-cycle as constructed (before any grid
# rotation to T); construction_start its first letter.

def synth_wif(rng, compressed):
    if compressed:
        return rng.choice("KL") + "".join(
            rng.choice(BASE58) for _ in range(51))
    return "5" + "".join(rng.choice(BASE58) for _ in range(50))


def present_upper(text):
    return set(c for c in text if c in ALPHA)


def first_appearance_upper(text):
    out = []
    for c in text:
        if c in ALPHA and c not in out:
            out.append(c)
    return out


def sorted_complement(subset):
    return "".join(c for c in ALPHA if c not in subset)


def model_retro_present_alpha(rng, compressed, casefold):
    """Alphabetical block = distinct (case-folded) letters present
    in the WIF, sorted; scrambled block = the rest, shuffled."""
    for _ in range(TRIALS):
        text = synth_wif(rng, compressed)
        if casefold:
            text = text.upper()
        present = present_upper(text)
        alpha = "".join(sorted(present))
        scrambled = list(sorted_complement(present))
        rng.shuffle(scrambled)
        scrambled = "".join(scrambled)
        cycle = alpha + scrambled
        yield alpha, scrambled, cycle, cycle[0]


def model_retro_first_appearance(rng, casefold):
    """Scrambled block = distinct letters in first-appearance
    order in the (case-folded) WIF; alphabetical block = the rest
    in alphabetical order. Construction starts with the scrambled
    block, so its first letter is the first distinct letter."""
    for _ in range(TRIALS):
        text = synth_wif(rng, True)
        if casefold:
            text = text.upper()
        scrambled = "".join(first_appearance_upper(text))
        alpha = sorted_complement(set(scrambled))
        cycle = alpha + scrambled  # same cycle, A-origin rotation
        yield alpha, scrambled, cycle, scrambled[0]


def model_manual_skip(rng, start_letter):
    """Write the alphabet from start_letter, skipping 12 random
    letters; append the skipped 12 shuffled. start_letter='A' is
    the A-origin model, 'T' the T-origin model."""
    base = ALPHA[ALPHA.index(start_letter):] + \
        ALPHA[:ALPHA.index(start_letter)]
    for _ in range(TRIALS):
        skip = set(rng.sample(list(ALPHA), 12))
        kept = "".join(c for c in base if c not in skip)
        scrambled = list(skip)
        rng.shuffle(scrambled)
        scrambled = "".join(scrambled)
        cycle = kept + scrambled
        # Report the alphabetical block in A-origin order for the
        # set metrics; cycle keeps the constructed order.
        yield "".join(sorted(kept)), scrambled, cycle, cycle[0]


def model_manual_missed(rng):
    """A-origin alphabet writing where each letter is independently
    missed with probability 1/2; missed letters appended shuffled.
    Skip count is not fixed at 12: this prices the size split."""
    for _ in range(TRIALS):
        skip = set(c for c in ALPHA if rng.random() < 0.5)
        alpha = sorted_complement(skip)
        scrambled = list(skip)
        rng.shuffle(scrambled)
        scrambled = "".join(scrambled)
        cycle = alpha + scrambled
        start = cycle[0] if cycle else "?"
        yield alpha, scrambled, cycle, start


def model_order_shuffle(rng):
    """Order-only null: shuffle the observed scrambled set itself.
    Set metrics are exact by construction and mean nothing; only
    the order metrics (minus3, inversions, successor) are read."""
    for _ in range(TRIALS):
        scrambled = list(SCRAMBLED)
        rng.shuffle(scrambled)
        scrambled = "".join(scrambled)
        cycle = ALPHA_BLOCK + scrambled
        yield ALPHA_BLOCK, scrambled, cycle, cycle[0]


def run_family(name, constructions):
    generated = 0
    alpha_size_sum = 0
    alpha_eq14 = 0
    both_eq_14_12 = 0
    alpha_has_i = 0
    scrambled_has_o = 0
    alpha_has_k_or_l = 0
    scrambled_has_both_kl = 0
    exact_alpha_set = 0
    overlap_sum = 0
    overlap_ge12 = 0
    max_overlap = 0
    boundary_z_block_a = 0
    alpha_starts_a_ends_z = 0
    start_t = 0
    first_scrambled_r = 0
    first_scrambled_k_or_l = 0
    minus3_ge4 = 0
    minus3_sum = 0
    inversions_le28 = 0
    for alpha, scrambled, cycle, start in constructions:
        assert sorted(alpha + scrambled) == list(ALPHA), "partition"
        assert len(cycle) == 26, "cycle length"
        alpha_set = set(alpha)
        scrambled_set = set(scrambled)
        alpha_size_sum += len(alpha)
        if len(alpha) == 14:
            alpha_eq14 += 1
        if len(alpha) == 14 and len(scrambled) == 12:
            both_eq_14_12 += 1
        if "I" in alpha_set:
            alpha_has_i += 1
        if "O" in scrambled_set:
            scrambled_has_o += 1
        if alpha_set & set("KL"):
            alpha_has_k_or_l += 1
        if set("KL") <= scrambled_set:
            scrambled_has_both_kl += 1
        if alpha_set == set(ALPHA_BLOCK):
            exact_alpha_set += 1
        overlap = len(alpha_set & set(ALPHA_BLOCK))
        overlap_sum += overlap
        if overlap >= 12:
            overlap_ge12 += 1
        if overlap > max_overlap:
            max_overlap = overlap
        # Observed boundary: scrambled block immediately after Z
        # and immediately before A in the cycle.
        if scrambled:
            at = cycle.index(scrambled[0]) if len(scrambled) == 12 \
                else -1
            # Block contiguity is by construction in every model;
            # locate the block as the constructed segment instead:
            block_at = len(cycle) - len(scrambled)
            if cycle[block_at:block_at + len(scrambled)] == scrambled:
                before = cycle[block_at - 1]
                after = cycle[0]
                if before == "Z" and after == "A":
                    boundary_z_block_a += 1
            del at
        if alpha.startswith("A") and alpha.endswith("Z"):
            alpha_starts_a_ends_z += 1
        if start == "T":
            start_t += 1
        if scrambled.startswith("R"):
            first_scrambled_r += 1
        if scrambled[:1] in ("K", "L"):
            first_scrambled_k_or_l += 1
        m3 = minus3_adj(scrambled)
        minus3_sum += m3
        if m3 >= 4:
            minus3_ge4 += 1
        if inversions(scrambled) <= 28:
            inversions_le28 += 1
        generated += 1
    TOTAL[0] += generated
    print("family={} generated={} alpha_size_mean_x1000={} "
          "alpha_eq14={} both_14_12={} alpha_has_I={} "
          "scrambled_has_O={} alpha_has_K_or_L={} "
          "scrambled_both_KL={} exact_alpha_set={} "
          "overlap_mean_x1000={} overlap_ge12={} max_overlap={} "
          "boundary_Z_block_A={} alpha_A_to_Z={} start_T={} "
          "first_scrambled_R={} first_scrambled_KL={} "
          "minus3_mean_x1000={} minus3_ge4={} "
          "inversions_le28={}".format(
              name, generated,
              alpha_size_sum * 1000 // generated,
              alpha_eq14, both_eq_14_12, alpha_has_i,
              scrambled_has_o, alpha_has_k_or_l,
              scrambled_has_both_kl, exact_alpha_set,
              overlap_sum * 1000 // generated, overlap_ge12,
              max_overlap, boundary_z_block_a,
              alpha_starts_a_ends_z, start_t, first_scrambled_r,
              first_scrambled_k_or_l,
              minus3_sum * 1000 // generated, minus3_ge4,
              inversions_le28))


# --- deterministic set-property tests -----------------------------------
# For each property set, overlap with the observed scrambled block
# vs the exact hypergeometric null for a uniform random 12-subset
# of 26. Tails are integer counts over C(26,12) subsets.

def hypergeom_tails(population_hits, observed_in_scrambled):
    total = math.comb(26, 12)
    tail_ge = 0
    tail_le = 0
    for k in range(0, 13):
        if k > population_hits or 12 - k > 26 - population_hits:
            continue
        ways = (math.comb(population_hits, k) *
                math.comb(26 - population_hits, 12 - k))
        if k >= observed_in_scrambled:
            tail_ge += ways
        if k <= observed_in_scrambled:
            tail_le += ways
    return tail_ge, tail_le, total


PROPERTIES = OrderedDict([
    ("base58_forbidden_IO", set("IO")),
    ("vowels", set("AEIOU")),
    ("coloured_GMNO", set("GMNO")),
    ("qwerty_right_hand", set("YUIOPHJKLNM")),
    ("qwerty_top_row", set("QWERTYUIOP")),
    ("freq_top13", set(FREQ_ORDER[:13])),
    ("scrabble_ge4", set(c for c in ALPHA if SCRABBLE[c] >= 4)),
    ("prime_position", set("BCEGKMQSW")),
    ("even_position", set("BDFHJLNPRTVXZ")),
    ("token_letters_VW", set("VW")),
])


def run_properties():
    for name, prop in PROPERTIES.items():
        in_scrambled = len(prop & set(SCRAMBLED))
        in_alpha = len(prop & set(ALPHA_BLOCK))
        tail_ge, tail_le, total = hypergeom_tails(
            len(prop), in_scrambled)
        TOTAL[0] += 1
        print("property={} size={} in_scrambled={} in_alpha={} "
              "tail_ge_count={} tail_le_count={} "
              "subsets_total={}".format(
                  name, len(prop), in_scrambled, in_alpha,
                  tail_ge, tail_le, total))


# Deterministic public source sets: overlap counts only.
SOURCES = OrderedDict([
    ("base58_uppercase", set("ABCDEFGHJKLMNPQRSTUVWXYZ")),
    ("bech32_letters", set("QPZRYXGFTVDWSJNKHCEMUAL")),
    ("hex_letters", set("ABCDEF")),
    ("address_letters",
     set(c.upper() for c in
         "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
         if c.isalpha())),
    ("today_letters", set("TODAY")),
    ("token_letters", set("VW")),
])


def run_sources():
    for name, source in SOURCES.items():
        TOTAL[0] += 1
        print("source={} size={} overlap_alpha={} "
              "overlap_scrambled={} alpha_subset={} "
              "scrambled_subset={}".format(
                  name, len(source),
                  len(source & set(ALPHA_BLOCK)),
                  len(source & set(SCRAMBLED)),
                  1 if set(ALPHA_BLOCK) <= source else 0,
                  1 if set(SCRAMBLED) <= source else 0))


def main():
    verify_observed()
    families = [
        ("retro_upper_present_alpha",
         lambda rng: model_retro_present_alpha(rng, True, False)),
        ("retro_upper_present_alpha_uncompressed",
         lambda rng: model_retro_present_alpha(rng, False, False)),
        ("retro_upper_first_appearance",
         lambda rng: model_retro_first_appearance(rng, False)),
        ("retro_casefold_present_alpha",
         lambda rng: model_retro_present_alpha(rng, True, True)),
        ("retro_casefold_first_appearance",
         lambda rng: model_retro_first_appearance(rng, True)),
        ("manual_A_skip12_append_shuffled",
         lambda rng: model_manual_skip(rng, "A")),
        ("manual_T_skip12_append_shuffled",
         lambda rng: model_manual_skip(rng, "T")),
        ("manual_A_missed_p50_append_shuffled",
         model_manual_missed),
        ("order_shuffle_observed_scrambled",
         model_order_shuffle),
    ]
    for idx, (name, gen) in enumerate(families):
        run_family(name, gen(random.Random(248000 + idx)))
    run_properties()
    run_sources()
    assert TOTAL[0] <= CAP, "cap exceeded"
    print("total generated={} cap={} oracle_checked=0 "
          "truncated=0".format(TOTAL[0], CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
