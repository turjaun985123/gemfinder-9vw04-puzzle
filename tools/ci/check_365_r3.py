"""Seat 365: R3 (L35 subset) admission at measured F_unique.

Counts-only CI script, pure stdlib, cap 20,000 distinct census
objects, no fragment/candidate/scalar string printed, logged, or
put in an assertion message. Oracle-checked: 0. Not run locally by
its author; CI is the judge, coordinator wires it.

What it measures (agent-220 R3, agent-319 Run C pricing): the
deduplicated Base58-clean length-35 fragment count F_unique over
the declared batch-22 census families, with M/G/N/shuffled
controls on the identical pipeline (never merged, never admitted
to search), and the rank-ordered subset admission against the
agent-220 budget bands (total exponent <= 32 same-session,
32-35 deliberate long session, > 35 subset-or-defer), with the
deferred remainder printed explicitly for every band variant.
Admission here is a count and a cut composition, not a search
authorisation: Run C remains a separate owner decision after
Run A/B verdicts (agents 220 S6, 319 S5/S6).

Family partition (disjoint generation paths, so multiplicity
counts independent families per agent-220 D5; the union is the
same set as seat 211 union seat 214 union seat 215 at L=35 --
seat 213's scan family is the scan group inside seat 211 and is
captured once, labelled scan, never double-counted):

  grey       seats 101-120 cross + 131-136/139 mask (211 groups)
  post_token seat 215 post-text windows + token frames
  scan       seats 121-129 scan semantics (211 group / 213)
  mirror     seat 214 dihedral reading streams

Rank order (agent-220 R3, literal): family prior
grey > post_token > scan > mirror (best family producing the
fragment), then multiplicity across the four families descending,
then the D4 control-excess flag of the best family, then
first-seen generation order. A sensitivity variant
(multiplicity-first) is counted alongside; it changes no verdict
unless the coordinator declares it. D4 flag: binomial upper tail
of the family real clean count at the pooled same-family control
clean rate, Bonferroni over the 4 family cells at L=35, flag iff
corrected p < 0.001 (agent-220 D4). A flag reorders only; no
flag demotes or removes nothing.

L35 derivation per family, exactly as declared by its seat:
grey/scan tier A exact length-35 offers plus tier B length-35
prefixes of distinct captured strings of length 36..64 (seat
211); mirror length-35 prefixes of the shaped 40-char streams
(seat 214); post_token length-35 windows under both transforms
plus repaired-token frames of total length 35 (seat 215).
Literal-token frames (never Base58-clean) are excluded from the
census and counted separately, as in seats 196/213/215.
Post_token controls are shuffled / word_shuffled only (seat 215
construction); M/G/N do not exist for that family and are
reported absent, not zero-filled into any pooled rate.

Cap: 20,000 distinct (source, string) objects at L=35, admitted
round-robin across sources in declared source order (real,
control_M, control_G, control_N, control_shuffled,
control_word_shuffled), first-seen order within a source, so a
binding cap spreads truncation instead of starving controls
(seat 212 lesson). Objects beyond the cap are counted as
truncated per source and printed; if truncated > 0 every
F_unique below is a lower bound and no closure claim may quote
it (agent-220 D2). Deferred (admitted clean real fragments above
a band cap, unsearched, not closed) and truncated (never
censused) are different counts and are never summed.

Pricing (agents 220 S1, 319 S1): ungated placements p = 2..10,
P_eff = 9, baby b = 26, log2 M(35) = 256 - 5.858*35 = 50.97,
giant exponent G = log2 F + log2 9 + 50.97 - 26
                 = log2 F + 28.1399...
Band caps are exact floors of that formula, printed with G at
cap and cap+1. Tiled variant subtracts the agent-289/319
negation-tiling 0.91 bits, conditional on re-freeze + re-proof;
it is reported, not assumed.
"""
import importlib.util
import math
import os
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000
LENGTH = 35
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled", "control_word_shuffled")
CONTROLS = SOURCES[1:]
FAMILIES = ("grey", "post_token", "scan", "mirror")  # prior order
TOKEN_LITERAL = "9vw04"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

# Agent-220/319 pricing constants for R3.
PLACEMENTS = 9                # ungated p = 2..10
BABY_LOG2 = 26
LOG2_M = 256.0 - 5.858 * LENGTH          # 50.97
G_OFFSET = math.log2(PLACEMENTS) + LOG2_M - BABY_LOG2
TILING_BITS = 0.91            # agent-289 via 319, conditional
BANDS = (("frozen_le32", 32.0, 0.0),
         ("frozen_le35", 35.0, 0.0),
         ("tiled_le32", 32.0, TILING_BITS),
         ("tiled_le35", 35.0, TILING_BITS))


def is_clean(s):
    return len(s) == LENGTH and all(c in B58_SET for c in s)


def load_module(filename, name):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def band_cap(band_exponent, tiling_bits):
    """Largest F with G(F) <= band, exact floor of the formula."""
    return int(math.floor(2.0 ** (band_exponent - G_OFFSET
                                   + tiling_bits)))


def giant_exponent(f_count, tiling_bits=0.0):
    if f_count <= 0:
        return None
    return math.log2(f_count) + G_OFFSET - tiling_bits


def binomial_upper_tail(n, k, rate):
    """P(X >= k) for X ~ Binomial(n, rate), exact sum in log space."""
    if k <= 0:
        return 1.0
    if n <= 0 or rate <= 0.0:
        return 0.0
    if rate >= 1.0:
        return 1.0
    log_rate = math.log(rate)
    log_rest = math.log1p(-rate)
    total = 0.0
    for i in range(k, n + 1):
        log_term = (math.lgamma(n + 1) - math.lgamma(i + 1)
                    - math.lgamma(n - i + 1)
                    + i * log_rate + (n - i) * log_rest)
        total += math.exp(log_term)
    return min(total, 1.0)


class Census:
    """Distinct L35 objects per source with family attribution."""

    def __init__(self):
        # objects[source]: OrderedDict string -> set of families,
        # in first-seen generation order (family prior order).
        self.objects = dict((src, OrderedDict()) for src in SOURCES)
        # tier[(family, source)]: [exact35 set, prefix35 set]
        self.tier = {}
        self.offers = Counter()       # (family, source) -> offers
        self.literal_excluded = Counter()  # (family, source)
        self.scalar_offers_ignored = 0
        self.unknown_family_offers = 0

    def offer(self, family, source, s, tier=None):
        assert len(s) == LENGTH, "census object length"
        self.offers[(family, source)] += 1
        fams = self.objects[source].get(s)
        if fams is None:
            self.objects[source][s] = set([family])
        else:
            fams.add(family)
        if tier is not None:
            cell = self.tier.setdefault((family, source),
                                        [set(), set()])
            cell[0 if tier == "A" else 1].add(s)


def collect_grey_scan(census, seat211):
    """Seats 101-120 + mask = grey; seats 121-129 = scan (211)."""
    group_family = {"cross": "grey", "mask": "grey", "scan": "scan"}
    for group, seats, suffix in seat211.GROUPS:
        family = group_family[group]
        for seat in seats:
            capture = seat211.capture_seat(
                "check_{}{}".format(seat, suffix))
            census.scalar_offers_ignored += capture.scalar_offers
            per_source = dict((src, OrderedDict())
                              for src in SOURCES[:5])
            for fam, s in capture.offers:
                if fam not in per_source:
                    census.unknown_family_offers += 1
                    continue
                per_source[fam][s] = None
            for source in SOURCES[:5]:
                for s in per_source[source]:
                    if (len(s) == 36 and s[6:11] == TOKEN_LITERAL
                            and s[31:36] == TOKEN_LITERAL):
                        census.literal_excluded[(family, source)] += 1
                        continue
                    if len(s) == LENGTH:
                        census.offer(family, source, s, tier="A")
                    elif 36 <= len(s) <= 64:
                        census.offer(family, source, s[:LENGTH],
                                     tier="B")


def collect_mirror(census, seat214):
    pair_rows, char_rows = seat214.load_grid()
    readings = OrderedDict()
    for name in seat214.TRANSFORMS:
        readings[name] = (
            seat214.flatten(seat214.transform(pair_rows, name)),
            seat214.flatten(seat214.transform(char_rows, name)))
    for source in seat214.SOURCES:
        digits = seat214.source_digits(
            seat214.flatten(pair_rows), source)
        for name in seat214.TRANSFORMS:
            flat_pairs, flat_chars = readings[name]
            for _grid, _method, stream in seat214.streams_for(
                    flat_pairs, flat_chars, digits):
                for shaping in seat214.SHAPINGS:
                    shaped = seat214.shape(stream, shaping)
                    census.offer("mirror", source,
                                 shaped[:LENGTH])


def collect_post_token(census, seat215):
    pools = seat215.build_pools()
    starts = seat215.word_starts(seat215.WORDS)
    assert len(starts) == 54, "word-boundary start count"
    middle_len = LENGTH - 16
    for variant in ("identity", "lower_0o"):
        for source in seat215.SOURCES:
            pool = pools[source]
            for offset in range(len(pool) - LENGTH + 1):
                window = pool[offset:offset + LENGTH]
                census.offer("post_token", source,
                             seat215.transform(variant, window))
    for source in seat215.SOURCES:
        pool = pools[source]
        for start in starts:
            middle = pool[start:start + middle_len]
            assert len(middle) == middle_len, "middle available"
            frame = (middle[:6] + seat215.TOKEN_REPAIRED + middle
                     + seat215.TOKEN_REPAIRED)
            census.offer("post_token", source, frame)
            census.literal_excluded[("post_token", source)] += 1


def admit_under_cap(census):
    """Round-robin admission across sources; returns admitted sets."""
    queues = dict((src, list(census.objects[src])) for src in SOURCES)
    admitted = dict((src, set()) for src in SOURCES)
    truncated = dict((src, 0) for src in SOURCES)
    admitted_total = 0
    positions = dict((src, 0) for src in SOURCES)
    active = [src for src in SOURCES if queues[src]]
    while active and admitted_total < CAP:
        still_active = []
        for src in active:
            if admitted_total >= CAP:
                still_active.append(src)
                continue
            s = queues[src][positions[src]]
            positions[src] += 1
            admitted[src].add(s)
            admitted_total += 1
            if positions[src] < len(queues[src]):
                still_active.append(src)
        active = still_active
    for src in SOURCES:
        truncated[src] = len(queues[src]) - len(admitted[src])
    return admitted, truncated, admitted_total


def main():
    # Self-tests on synthetic data only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * LENGTH), "synthetic clean"
    assert not is_clean("0" * LENGTH), "zero not base58"
    assert not is_clean("1" * (LENGTH - 1)), "length gate"
    assert band_cap(35.0, 0.0) == 116, "frozen le35 cap (319)"
    assert band_cap(32.0, 0.0) == 14, "frozen le32 cap exact"
    assert band_cap(35.0, TILING_BITS) == 218, "tiled le35 cap"
    assert band_cap(32.0, TILING_BITS) == 27, "tiled le32 cap exact"
    assert abs(giant_exponent(116) - 35.0) < 0.01, "G at band cap"
    assert abs(binomial_upper_tail(10, 10, 0.5)
               - 0.5 ** 10) < 1e-12, "binomial tail corner"
    assert binomial_upper_tail(10, 0, 0.5) == 1.0, "binomial tail k0"

    seat211 = load_module("check_211_census.py", "seat_211_census")
    seat214 = load_module("check_214_census.py", "seat_214_census")
    seat215 = load_module("check_215_census.py", "seat_215_census")

    census = Census()
    # Generation in family-prior order: first-seen order is the
    # declared deterministic tiebreak inside equal rank keys.
    collect_grey_scan(census, seat211)   # grey, then scan offers
    collect_post_token(census, seat215)
    collect_mirror(census, seat214)
    # Note: grey/scan offers interleave by seat group inside
    # collect_grey_scan (cross, scan, mask in seat-211 group
    # order); first-seen order is that declared order, stated
    # here so the tiebreak is reproducible, not hidden.

    admitted, truncated, admitted_total = admit_under_cap(census)
    truncated_total = sum(truncated.values())

    def admitted_family(source, family, clean_only=False):
        out = set()
        for s in admitted[source]:
            if family in census.objects[source][s]:
                if not clean_only or is_clean(s):
                    out.add(s)
        return out

    def clean_set(source):
        return set(s for s in admitted[source] if is_clean(s))

    # Per family x source rows; absent control cells named absent.
    family_stats = {}   # (family, source) -> (distinct, F_clean)
    for family in FAMILIES:
        for source in SOURCES:
            generated = set(
                s for s, fams in census.objects[source].items()
                if family in fams)
            if not generated and census.offers[(family, source)] == 0:
                print("family_row family={} source={} absent=1 "
                      "offers=0".format(family, source))
                continue
            censused = admitted_family(source, family)
            f_clean = sum(1 for s in censused if is_clean(s))
            family_stats[(family, source)] = (len(censused), f_clean)
            rate = (f_clean / len(censused)) if censused else 0.0
            print("family_row family={} source={} offers={} "
                  "distinct_generated={} distinct_censused={} "
                  "F_clean={} clean_rate={:.4f} "
                  "literal_excluded={}".format(
                      family, source,
                      census.offers[(family, source)],
                      len(generated), len(censused), f_clean, rate,
                      census.literal_excluded[(family, source)]))

    # Grey/scan tier split (exact 35 vs prefix of 36..64), real.
    for family in ("grey", "scan"):
        for source in SOURCES[:5]:
            exact, prefix = census.tier.get((family, source),
                                            [set(), set()])
            exact_c = set(s for s in exact
                          if s in admitted[source])
            prefix_c = set(s for s in prefix
                           if s in admitted[source])
            print("tier_row family={} source={} "
                  "A_exact_distinct={} A_exact_F_clean={} "
                  "B_prefix_distinct={} B_prefix_F_clean={} "
                  "AB_overlap_F_clean={}".format(
                      family, source, len(exact_c),
                      sum(1 for s in exact_c if is_clean(s)),
                      len(prefix_c),
                      sum(1 for s in prefix_c if is_clean(s)),
                      sum(1 for s in exact_c & prefix_c
                          if is_clean(s))))

    # Headline: deduped F_unique per source (controls separate).
    f_unique = {}
    for source in SOURCES:
        generated = len(census.objects[source])
        f_unique[source] = len(clean_set(source))
        rate = (f_unique[source] / len(admitted[source])
                if admitted[source] else 0.0)
        print("union source={} distinct_generated={} "
              "distinct_censused={} F_unique={} clean_rate={:.4f} "
              "truncated={}".format(
                  source, generated, len(admitted[source]),
                  f_unique[source], rate, truncated[source]))

    # Family overlap matrix + novel contribution, real clean only.
    real_clean_fams = {}
    for family in FAMILIES:
        real_clean_fams[family] = admitted_family(
            "real", family, clean_only=True)
    print("family_order={}".format(",".join(FAMILIES)))
    for family in FAMILIES:
        row = [len(real_clean_fams[family] & real_clean_fams[other])
               for other in FAMILIES]
        print("overlap_matrix source=real kind=F_clean row={} "
              "values={}".format(
                  family, ",".join(str(v) for v in row)))
    cumulative = set()
    for family in FAMILIES:
        novel = len(real_clean_fams[family] - cumulative)
        cumulative |= real_clean_fams[family]
        print("novel family={} novel_F_clean={} "
              "cumulative_F_unique={}".format(
                  family, novel, len(cumulative)))
    assert len(cumulative) == f_unique["real"], \
        "novel contributions sum to F_unique"

    # Multiplicity histogram over real clean fragments.
    multiplicity = {}
    for s in clean_set("real"):
        multiplicity[s] = len(census.objects["real"][s])
    hist = Counter(multiplicity.values())
    print("multiplicity_hist source=real kind=F_clean "
          "m1={} m2={} m3={} m4={}".format(
              hist.get(1, 0), hist.get(2, 0), hist.get(3, 0),
              hist.get(4, 0)))

    # D4 control-excess per family (reordering signal only).
    d4_flag = {}
    for family in FAMILIES:
        real_distinct, real_f = family_stats.get(
            (family, "real"), (0, 0))
        ctrl_distinct = 0
        ctrl_f = 0
        ctrl_sources = []
        for source in CONTROLS:
            if (family, source) in family_stats:
                d, f = family_stats[(family, source)]
                ctrl_distinct += d
                ctrl_f += f
                ctrl_sources.append(source)
        if real_distinct == 0 or ctrl_distinct == 0:
            d4_flag[family] = False
            print("d4 family={} flag=0 reason=no_denominator "
                  "control_sources={}".format(
                      family, ",".join(ctrl_sources) or "none"))
            continue
        pooled_rate = ctrl_f / ctrl_distinct
        expected = real_distinct * pooled_rate
        p_value = binomial_upper_tail(real_distinct, real_f,
                                      pooled_rate)
        p_bonf = min(p_value * len(FAMILIES), 1.0)
        d4_flag[family] = p_bonf < 0.001
        print("d4 family={} real_distinct={} real_F_clean={} "
              "control_distinct={} control_F_clean={} "
              "pooled_control_rate={:.4f} expected={:.2f} "
              "excess={:.2f} p_upper={:.3g} p_bonferroni4={:.3g} "
              "flag={} control_sources={}".format(
                  family, real_distinct, real_f, ctrl_distinct,
                  ctrl_f, pooled_rate, expected, real_f - expected,
                  p_value, p_bonf, 1 if d4_flag[family] else 0,
                  ",".join(ctrl_sources)))

    # Rank-ordered admission. Rank keys use counts/labels only;
    # the fragment strings themselves never leave this process.
    first_seen = {}
    for idx, s in enumerate(census.objects["real"]):
        first_seen[s] = idx

    def best_family(s):
        fams = census.objects["real"][s]
        for family in FAMILIES:
            if family in fams:
                return family
        raise AssertionError("fragment without family")

    def rank_key(s):
        fam = best_family(s)
        return (FAMILIES.index(fam), -multiplicity[s],
                0 if d4_flag[fam] else 1, first_seen[s])

    def rank_key_mult_first(s):
        fam = best_family(s)
        return (-multiplicity[s], FAMILIES.index(fam),
                0 if d4_flag[fam] else 1, first_seen[s])

    ranked = sorted(clean_set("real"), key=rank_key)
    ranked_alt = sorted(clean_set("real"),
                        key=rank_key_mult_first)
    assert len(ranked) == f_unique["real"], "ranked size"

    def composition(fragments):
        by_family = Counter(best_family(s) for s in fragments)
        by_mult = Counter(multiplicity[s] for s in fragments)
        fam_text = ",".join(
            "{}:{}".format(fam, by_family.get(fam, 0))
            for fam in FAMILIES)
        mult_text = ",".join(
            "m{}:{}".format(m, by_mult.get(m, 0))
            for m in (1, 2, 3, 4))
        return fam_text, mult_text

    print("pricing L={} placements_p=2..10 P_eff={} baby_log2={} "
          "log2_M={:.2f} G_offset={:.4f} baby_builds={}x2^{} "
          "F_unique_real={} G_frozen={} G_tiled={}".format(
              LENGTH, PLACEMENTS, BABY_LOG2, LOG2_M, G_OFFSET,
              PLACEMENTS, BABY_LOG2, f_unique["real"],
              ("{:.2f}".format(giant_exponent(f_unique["real"]))
               if f_unique["real"] else "none"),
              ("{:.2f}".format(giant_exponent(f_unique["real"],
                                               TILING_BITS))
               if f_unique["real"] else "none")))

    for band_name, band_exp, tiling in BANDS:
        cap_f = band_cap(band_exp, tiling)
        admitted_search = ranked[:cap_f]
        deferred = ranked[cap_f:]
        assert len(admitted_search) + len(deferred) \
            == f_unique["real"], "admitted plus deferred"
        fam_a, mult_a = composition(admitted_search)
        fam_d, mult_d = composition(deferred)
        whole = 1 if not deferred else 0
        print("admission band={} band_exponent={:.0f} "
              "tiling_bits={:.2f} cap_F={} G_at_cap={:.2f} "
              "G_at_cap_plus1={:.2f} F_unique={} admitted={} "
              "deferred={} whole_union={} "
              "admitted_by_family={} admitted_by_mult={} "
              "deferred_by_family={} deferred_by_mult={}".format(
                  band_name, band_exp, tiling, cap_f,
                  giant_exponent(cap_f, tiling),
                  giant_exponent(cap_f + 1, tiling),
                  f_unique["real"], len(admitted_search),
                  len(deferred), whole, fam_a, mult_a, fam_d,
                  mult_d))
        # Cut neighbourhood: attributes at the cut, counts only.
        if admitted_search and deferred:
            last = admitted_search[-1]
            first_def = deferred[0]
            print("cut band={} last_admitted_rank={} "
                  "last_admitted_family={} "
                  "last_admitted_multiplicity={} "
                  "first_deferred_rank={} "
                  "first_deferred_family={} "
                  "first_deferred_multiplicity={}".format(
                      band_name, len(admitted_search),
                      best_family(last), multiplicity[last],
                      len(admitted_search) + 1,
                      best_family(first_def),
                      multiplicity[first_def]))
        # Sensitivity: multiplicity-first ordering, same cap.
        alt_admitted = set(ranked_alt[:cap_f])
        differs = len(alt_admitted ^ set(admitted_search)) // 2
        print("sensitivity band={} ordering=multiplicity_first "
              "admitted={} admitted_set_differs_by={}".format(
                  band_name, len(alt_admitted), differs))

    print("total census_objects_admitted={} cap={} truncated={} "
          "scalar_offers_ignored={} unknown_family_offers={} "
          "oracle_checked=0 hits=0".format(
              admitted_total, CAP, truncated_total,
              census.scalar_offers_ignored,
              census.unknown_family_offers))
    if truncated_total:
        print("verdict_scope truncated_gt_0=1 "
              "F_unique_is_lower_bound=1 closure_claim=void_D2")
    else:
        print("verdict_scope truncated_gt_0=0 "
              "F_unique_is_lower_bound=0 closure_claim=counts_only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
