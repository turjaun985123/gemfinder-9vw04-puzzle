"""Seat 363, batch 37: R1b (new L36 families) dedupe vs R0.

Counts only. No fragment, candidate, scalar or key is printed,
logged or put in an assertion message. Candidates oracle-checked:
0. Hits: 0 by construction. Pure stdlib. Not run locally by its
author; CI is the judge, coordinator wires it.

Question (agents/ROSTER4.md seat 363; agent-220 R1b + D6;
agent-350 section 4 fragment routing; agent-318 Run B pack):
which length-36 fragment families are genuinely new strings
relative to frozen R0 (seat 196 grand union, real distinct 1586,
F_clean 169, placements p = 2..9), and which are renamed
re-offers of strings R0 already contains? R1b is exactly the
deduplicated novel-clean union measured here; it never joins R0
retroactively and a Run A null removes nothing further from it
(the R0 overlap is already subtracted, with its count printed).

Reconstruction, no re-derivation: R0 is rebuilt with seat 196's
own machinery (capture_batch13_seat, middle adapters, canonical
frames, seat-132 heads, seat-134 placements) and asserted
against its measured anchors. Candidate families reuse their
declaring census scripts' own generation:

  cross_exact        seats 101-120 exact L36 offers (211 tier A)
  mask_exact         seats 131-136/139 exact L36 offers (211 A)
  grey23_exact       seats 221-227/229 exact L36 offers (batch 23
                     residual cells; 228 is L37-40 census, out)
  cross_prefix_only  L36 prefixes of distinct captured strings
                     of length 37..64 (211 tier B), minus exact
  mask_prefix_only   same, mask seats, minus exact
  post_text_identity sliding L36 windows, post pool (215 A)
  post_text_lower_0o sliding L36 windows, lower + 0->o (215 A)
  token_frame        canonical repaired frames, word-boundary
                     middles (215 B); literal frames never clean
  scan_exact         seats 121-129 exact L36 extracts (213;
                     E2 literal frames excluded as in 196/213)
  scan_prefix_only   L36 prefixes of maximal bases (213), minus
                     exact; expected renamed-R0 control row
  mirror214          L36 prefixes of shaped 40-char dihedral
                     reading streams, identity excluded (214)

Controls are censused through the identical pipeline per family
(M/G/N/shuffled for grey/scan/mirror families; shuffled and
word-shuffled for post/token families, as declared in 215),
deduped against the same-source R0 where one exists, reported
separately and never merged or searched. The D4 control-excess
flag (agent-220 D4) is printed as a within-tier reordering
signal only: binomial upper tail of the real clean count at the
pooled same-family control clean rate, Bonferroni-corrected
across the families tested, flag iff corrected p < 0.001. Clean
strings inside a family are not independent (overlapping
windows, nested prefixes), so the flag is a ranking heuristic,
never signal; no flag demotes or removes an F > 0 row.

Cap: 100,000 distinct (source, string) census objects admitted
in pre-declared order (R0 all sources, then real candidate
families in declared order, then controls source by source).
The cap is raised from the 20,000 census precedent because this
seat is the final dedupe: a truncated row is a lower bound and
voids closure scope (agent-220 D2), so truncation is counted
and printed per family/source either way. Generation itself is
bounded by the declaring seat scripts, which have all run in CI.
"""
import importlib.util
import math
import os
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 100000
LENGTH = 36
SOURCES = ("real", "control_M", "control_G", "control_N",
           "control_shuffled")
POST_SOURCES = ("real", "control_shuffled",
                "control_word_shuffled")
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

# Declared order: agent-220 family prior (grey > post-text /
# token-frame > scan-semantics > mirror/dihedral), exact before
# prefix-derived within grey. Novel contribution is reported in
# this order and is order-dependent by construction; the
# multiplicity histograms are the order-free record.
FAMILIES = (
    "cross_exact", "mask_exact", "grey23_exact",
    "cross_prefix_only", "mask_prefix_only",
    "post_text_identity", "post_text_lower_0o", "token_frame",
    "scan_exact", "scan_prefix_only", "mirror214",
)
# Coarse independence groups for agent-220 D5: cross/mask/
# grey23/scan share grey semantics and are not independent
# families; post/token and mirror are separate generation paths.
COARSE = {
    "cross_exact": "grey", "mask_exact": "grey",
    "grey23_exact": "grey", "cross_prefix_only": "grey",
    "mask_prefix_only": "grey", "scan_exact": "grey",
    "scan_prefix_only": "grey",
    "post_text_identity": "post_token",
    "post_text_lower_0o": "post_token", "token_frame": "post_token",
    "mirror214": "mirror",
}
R0_ANCHORS_F = {"real": 169, "control_M": 202, "control_G": 254,
                "control_N": 267, "control_shuffled": 228}


def is_clean(s):
    return len(s) == LENGTH and all(c in B58_SET for c in s)


def clean_set(strings):
    return set(s for s in strings if is_clean(s))


def load_module(filename):
    path = os.path.join(HERE, filename)
    name = "seat363_" + filename[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def binom_sf(k, n, p):
    """P(X >= k) for X ~ Binomial(n, p), log-sum-exp stable."""
    if k <= 0:
        return 1.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    log_terms = []
    for i in range(k, n + 1):
        log_terms.append(
            math.lgamma(n + 1) - math.lgamma(i + 1)
            - math.lgamma(n - i + 1)
            + i * math.log(p) + (n - i) * math.log1p(-p))
    top = max(log_terms)
    return min(1.0, math.exp(top) * sum(
        math.exp(t - top) for t in log_terms))


# --- R0 reconstruction (seat 196 machinery, anchors asserted) ------

def build_r0(c196):
    """Return (tier_sets, union_sets): source -> tier -> set."""
    tier_sets = dict((src, dict((t, set()) for t in (1, 2, 3)))
                     for src in SOURCES)
    for seat in c196.B13_SEATS:
        per_source, _offers, _e2, _e2_offers, _scalar = \
            c196.capture_batch13_seat(seat)
        for source in SOURCES:
            tier_sets[source][1].update(per_source[source])
    b14_modules = {}
    b14_middles = {}
    for seat in c196.B14_CANONICAL_SEATS:
        module = c196.load_seat("check_{}_mask.py".format(seat))
        b14_modules[seat] = module
        for source in SOURCES:
            middles, digits = c196.MIDDLE_ADAPTERS[seat](
                module, source)
            kept, _dropped = c196.admitted_middles(middles)
            b14_middles[(seat, source)] = (kept, digits)
            for middle in kept:
                tier_sets[source][2].add(
                    c196.canonical_frame(middle))
    module132 = b14_modules[132]
    for source in SOURCES:
        kept, digits = b14_middles[(132, source)]
        for middle in kept:
            heads = module132.heads_for(
                digits, middle, c196.TOKEN_REPAIRED)
            for _head_name, head in heads:
                tier_sets[source][3].add(
                    head + c196.TOKEN_REPAIRED + middle
                    + c196.TOKEN_REPAIRED)
    module134 = b14_modules[134]
    for source in SOURCES:
        kept, digits = b14_middles[(134, source)]
        digit_text = "".join(str(d) for d in digits)
        for middle in kept:
            for head_len in range(36 - 30 + 1):
                for filler in module134.FILLERS:
                    tier_sets[source][3].add(module134.build_frame(
                        middle, digit_text, 36, head_len, filler,
                        c196.TOKEN_REPAIRED))
    union_sets = dict(
        (src, tier_sets[src][1] | tier_sets[src][2]
         | tier_sets[src][3]) for src in SOURCES)
    return tier_sets, union_sets


# --- Candidate family generation (declaring scripts' own code) -----

def capture_exact_prefix(c211, filenames):
    """Exact L36 offers and prefix-only L36, per source.

    Returns (exact, prefix_only, offers_exact, bases_prefix,
    unknown_family_offers). Prefix bases are distinct captured
    strings of length 37..64 (211 tier B bounds at L = 36).
    """
    exact = dict((src, set()) for src in SOURCES)
    prefix = dict((src, set()) for src in SOURCES)
    offers_exact = Counter()
    bases_prefix = Counter()
    unknown = Counter()
    for filename in filenames:
        capture = c211.capture_seat(filename)
        per_source = dict((src, OrderedDict()) for src in SOURCES)
        for family, s in capture.offers:
            if family not in SOURCES:
                unknown[family] += 1
                continue
            if len(s) == LENGTH:
                offers_exact[family] += 1
                exact[family].add(s)
            per_source[family][s] = None
        for source in SOURCES:
            for s in per_source[source]:
                if LENGTH < len(s) <= 64:
                    bases_prefix[source] += 1
                    prefix[source].add(s[:LENGTH])
    prefix_only = dict(
        (src, prefix[src] - exact[src]) for src in SOURCES)
    return exact, prefix_only, offers_exact, bases_prefix, unknown


def scan_families(c213):
    exact = dict((src, set()) for src in SOURCES)
    prefix = dict((src, set()) for src in SOURCES)
    offers_exact = Counter()
    bases = Counter()
    for seat in c213.B13_SEATS:
        extracts, _e2, _offers, _scalar = c213.capture_seat(seat)
        for source in SOURCES:
            for s in extracts[source]:
                if len(s) == LENGTH:
                    offers_exact[source] += 1
                    exact[source].add(s)
            for base in c213.maximal_bases(extracts[source]):
                if len(base) >= LENGTH:
                    bases[source] += 1
                    prefix[source].add(base[:LENGTH])
    prefix_only = dict(
        (src, prefix[src] - exact[src]) for src in SOURCES)
    return exact, prefix_only, offers_exact, bases


def post_token_families(c215):
    pools = c215.build_pools()
    starts = c215.word_starts(c215.WORDS)
    assert len(starts) == 54, "word-boundary start count"
    families = {}
    offers = {}
    for variant, name in (("identity", "post_text_identity"),
                          ("lower_0o", "post_text_lower_0o")):
        per_source = {}
        per_offers = Counter()
        for source in POST_SOURCES:
            pool = pools[source]
            strings = set()
            for offset in range(len(pool) - LENGTH + 1):
                per_offers[source] += 1
                strings.add(c215.transform(
                    variant, pool[offset:offset + LENGTH]))
            per_source[source] = strings
        families[name] = per_source
        offers[name] = per_offers
    per_source = {}
    per_offers = Counter()
    middle_len = LENGTH - 16
    for source in POST_SOURCES:
        pool = pools[source]
        strings = set()
        for start in starts:
            middle = pool[start:start + middle_len]
            assert len(middle) == middle_len, "middle available"
            per_offers[source] += 1
            strings.add(middle[:6] + c215.TOKEN_REPAIRED + middle
                        + c215.TOKEN_REPAIRED)
        per_source[source] = strings
    families["token_frame"] = per_source
    offers["token_frame"] = per_offers
    return families, offers


def mirror_family(c214):
    pair_rows, char_rows = c214.load_grid()
    flat_pairs0 = c214.flatten(pair_rows)
    readings = OrderedDict()
    for name in c214.TRANSFORMS:
        readings[name] = (
            c214.flatten(c214.transform(pair_rows, name)),
            c214.flatten(c214.transform(char_rows, name)))
    per_source = {}
    offers = Counter()
    for source in SOURCES:
        digits = c214.source_digits(flat_pairs0, source)
        strings = set()
        for name in c214.TRANSFORMS:
            flat_pairs, flat_chars = readings[name]
            for _grid, _method, stream in c214.streams_for(
                    flat_pairs, flat_chars, digits):
                for shaping in c214.SHAPINGS:
                    offers[source] += 1
                    strings.add(
                        c214.shape(stream, shaping)[:LENGTH])
        per_source[source] = strings
    return per_source, offers


def main():
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * 36), "synthetic clean"
    assert not is_clean("0" * 36), "zero not base58"
    assert binom_sf(0, 10, 0.1) == 1.0, "binom sf edge"
    assert 0.0 < binom_sf(5, 10, 0.1) < 0.01, "binom sf synthetic"

    c196 = load_module("check_196_synth.py")
    c211 = load_module("check_211_census.py")
    c213 = load_module("check_213_census.py")
    c214 = load_module("check_214_census.py")
    c215 = load_module("check_215_census.py")

    tier_sets, r0 = build_r0(c196)
    for source in SOURCES:
        f_clean = len(clean_set(r0[source]))
        f_tier12 = len(clean_set(
            tier_sets[source][1] | tier_sets[source][2]))
        print("r0 source={} distinct={} F_clean={} "
              "F_tier12={} F_tier1={} F_tier2={} F_tier3={}"
              .format(source, len(r0[source]), f_clean, f_tier12,
                      len(clean_set(tier_sets[source][1])),
                      len(clean_set(tier_sets[source][2])),
                      len(clean_set(tier_sets[source][3]))))
    # Regression anchors: drift here voids every dedupe count.
    assert len(r0["real"]) == 1586, "R0 real distinct anchor"
    assert len(clean_set(
        tier_sets["real"][1] | tier_sets["real"][2])) == 66, \
        "R0 real tier12 F anchor"
    for source in SOURCES:
        assert len(clean_set(r0[source])) == R0_ANCHORS_F[source], \
            "R0 F anchor per source"

    families = {}   # name -> {source: set}
    offers = {}     # name -> Counter(source)

    exact, prefix_only, off_e, off_p, unknown = \
        capture_exact_prefix(
            c211, ["check_{}_cross.py".format(s)
                   for s in range(101, 121)])
    families["cross_exact"] = exact
    families["cross_prefix_only"] = prefix_only
    offers["cross_exact"] = off_e
    offers["cross_prefix_only"] = off_p

    exact, prefix_only, off_e, off_p, unk = capture_exact_prefix(
        c211, ["check_{}_mask.py".format(s)
               for s in (131, 132, 133, 134, 135, 136, 139)])
    families["mask_exact"] = exact
    families["mask_prefix_only"] = prefix_only
    offers["mask_exact"] = off_e
    offers["mask_prefix_only"] = off_p
    unknown.update(unk)

    exact, _prefix_only, off_e, _off_p, unk = \
        capture_exact_prefix(
            c211, ["check_{}_grey.py".format(s)
                   for s in (221, 222, 223, 224, 225, 226, 227,
                             229)])
    families["grey23_exact"] = exact
    offers["grey23_exact"] = off_e
    unknown.update(unk)

    post_families, post_offers = post_token_families(c215)
    families.update(post_families)
    offers.update(post_offers)

    exact, prefix_only, off_e, off_p = scan_families(c213)
    families["scan_exact"] = exact
    families["scan_prefix_only"] = prefix_only
    offers["scan_exact"] = off_e
    offers["scan_prefix_only"] = off_p

    mirror, mirror_offers = mirror_family(c214)
    families["mirror214"] = mirror
    offers["mirror214"] = mirror_offers

    for family in sorted(unknown):
        print("unknown_family family={} offers={}".format(
            family, unknown[family]))
    assert set(families) == set(FAMILIES), "family roster"

    # Cap admission over distinct (source, string) objects:
    # R0 first, then real families in declared order, then
    # controls source by source. Truncation counted once per
    # union object and per family/source censused shortfall.
    admitted = dict((src, set()) for src in SOURCES)
    admitted["control_word_shuffled"] = set()
    truncated_union = Counter()
    admitted_total = 0

    def admit(source, strings):
        nonlocal admitted_total
        for s in strings:
            if s in admitted[source]:
                continue
            if admitted_total < CAP:
                admitted[source].add(s)
                admitted_total += 1
            else:
                truncated_union[source] += 1

    for source in SOURCES:
        admit(source, sorted(r0[source]))
    for name in FAMILIES:
        admit("real", sorted(families[name]["real"]))
    for source in SOURCES[1:] + ("control_word_shuffled",):
        for name in FAMILIES:
            if source in families[name]:
                admit(source, sorted(families[name][source]))

    def censused(name, source):
        return families[name][source] & admitted[source]

    # Per family/source dedupe rows vs same-source R0 (word-
    # shuffled has no R0; its overlap is vs real R0, labelled
    # cross-source attribution only, never searched).
    for name in FAMILIES:
        for source in sorted(families[name]):
            strings = censused(name, source)
            clean = clean_set(strings)
            r0_ref = r0[source] if source in r0 else r0["real"]
            r0_clean = clean_set(r0_ref)
            overlap_clean = len(clean & r0_clean)
            rate = (len(clean) / len(strings)) if strings else 0.0
            print("family={} source={} offers_or_bases={} "
                  "distinct_generated={} distinct_censused={} "
                  "truncated={} F_clean={} clean_rate={:.4f} "
                  "overlap_R0_distinct={} overlap_R0_clean={} "
                  "novel_clean_vs_R0={}".format(
                      name, source, offers[name][source],
                      len(families[name][source]), len(strings),
                      len(families[name][source]) - len(strings),
                      len(clean), rate, len(strings & r0_ref),
                      overlap_clean, len(clean) - overlap_clean))

    # Real overlap attribution by R0 tier (renamed-dead diagnosis).
    for name in FAMILIES:
        clean = clean_set(censused(name, "real"))
        print("tier_overlap family={} clean={} tier1={} tier2={} "
              "tier3={} novel={}".format(
                  name, len(clean),
                  len(clean & clean_set(tier_sets["real"][1])),
                  len(clean & clean_set(tier_sets["real"][2])),
                  len(clean & clean_set(tier_sets["real"][3])),
                  len(clean - clean_set(r0["real"]))))

    # D4 control-excess reordering flag per family (real row).
    for name in FAMILIES:
        real_strings = censused(name, "real")
        real_clean = len(clean_set(real_strings))
        ctrl_distinct = 0
        ctrl_clean = 0
        for source in sorted(families[name]):
            if source == "real":
                continue
            strings = censused(name, source)
            ctrl_distinct += len(strings)
            ctrl_clean += len(clean_set(strings))
        pooled_rate = (ctrl_clean / ctrl_distinct) \
            if ctrl_distinct else 0.0
        expected = len(real_strings) * pooled_rate
        p_raw = binom_sf(real_clean, len(real_strings),
                         pooled_rate)
        p_bonf = min(1.0, p_raw * len(FAMILIES))
        print("d4 family={} real_distinct={} real_F_clean={} "
              "control_distinct={} control_F_clean={} "
              "pooled_control_rate={:.4f} expected_clean={:.2f} "
              "p_bonferroni={:.4g} flag={}".format(
                  name, len(real_strings), real_clean,
                  ctrl_distinct, ctrl_clean, pooled_rate, expected,
                  p_bonf, 1 if p_bonf < 0.001 else 0))

    # Union accounting per source: R1b F_unique is the real
    # novel-clean union; control unions are attribution only.
    all_sources = SOURCES + ("control_word_shuffled",)
    for source in all_sources:
        union = set()
        for name in FAMILIES:
            if source in families[name]:
                union |= censused(name, source)
        clean = clean_set(union)
        r0_ref = r0[source] if source in r0 else r0["real"]
        novel_clean = clean - clean_set(r0_ref)
        print("union source={} distinct_censused={} F_clean={} "
              "overlap_R0_clean={} novel_clean_vs_R0={} "
              "truncated_union={}".format(
                  source, len(union), len(clean),
                  len(clean & clean_set(r0_ref)),
                  len(novel_clean), truncated_union[source]))
        if source == "real":
            r1b_f_unique = len(novel_clean)
            r1b_novel_clean = novel_clean

    # Novel contribution in declared order (order-dependent)
    # plus order-free multiplicity over novel clean fragments.
    seen_novel = set()
    family_of_novel = Counter()
    coarse_of_novel = {}
    for name in FAMILIES:
        clean = clean_set(censused(name, "real"))
        novel = clean - clean_set(r0["real"])
        print("novel_contribution family={} novel_clean={} "
              "novel_in_declared_order={}".format(
                  name, len(novel), len(novel - seen_novel)))
        seen_novel |= novel
        for s in novel:
            family_of_novel[s] += 1
            coarse_of_novel.setdefault(s, set()).add(COARSE[name])
    assert len(seen_novel) == r1b_f_unique, "novel union accounting"
    hist_family = Counter(family_of_novel.values())
    hist_coarse = Counter(
        len(v) for v in coarse_of_novel.values())
    print("multiplicity novel_clean={} families1={} families2={} "
          "families3={} families4plus={} coarse1={} coarse2={} "
          "coarse3={}".format(
              r1b_f_unique, hist_family.get(1, 0),
              hist_family.get(2, 0), hist_family.get(3, 0),
              sum(v for k, v in hist_family.items() if k >= 4),
              hist_coarse.get(1, 0), hist_coarse.get(2, 0),
              hist_coarse.get(3, 0)))

    # Family x family real clean overlap matrix (counts only).
    real_clean = dict(
        (name, clean_set(censused(name, "real")))
        for name in FAMILIES)
    for name in FAMILIES:
        cells = " ".join(
            "{}={}".format(other,
                           len(real_clean[name]
                               & real_clean[other]))
            for other in FAMILIES)
        print("overlap_matrix family={} {}".format(name, cells))

    # R1b pricing at agent-220 section 1 (L36, p = 2..9, b = 26):
    # sizing only, no search runs here.
    log2_m36 = 256.0 - LENGTH * math.log2(58.0)
    if r1b_f_unique == 0:
        print("r1b_pricing F_unique=0 lane=empty placements=8")
    else:
        giant_exp = math.log2(r1b_f_unique) + 3.0 + log2_m36 - 26.0
        baby_exp = 3.0 + 26.0
        top = max(baby_exp, giant_exp)
        total_exp = top + math.log2(
            2.0 ** (baby_exp - top) + 2.0 ** (giant_exp - top))
        print("r1b_pricing F_unique={} placements=8 baby_exp=26 "
              "log2_measure={:.3f} giant_exp={:.3f} "
              "total_exp={:.3f}".format(
                  r1b_f_unique, log2_m36, giant_exp, total_exp))

    print("total census_objects_admitted={} cap={} "
          "truncated_union={} oracle_checked=0 hits=0".format(
              admitted_total, CAP, sum(truncated_union.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
