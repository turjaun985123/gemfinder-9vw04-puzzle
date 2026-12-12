"""Seat 361, batch 37: final ranked fragment-tier table, measured counts.

Counts-only census that fills agent-220 section 2 / step 2 and the
table agent-318 section 2.2 / agent-319 section 2 left UNSET: per
(family, length) distinct generated/censused, F_clean, deduplicated
F_unique (novel contribution in declared family order, union per
length), overlap counts, independent-family multiplicity, D4
control-excess flags, measured gate-passer counts per gated
placement, and mechanical pricing (agent-220 section 1) per tier
row R0/R1/R1b/R2/R3/R4/R5/R6. No fragment, candidate, scalar or key
is printed, logged, or put in an assertion message; no oracle is
contacted (candidates checked: 0). Pure stdlib plus this repo's own
census modules, reused so generation is reconstruction, not
re-derivation. Not run locally by its author; CI is the judge,
coordinator wires it.

Families are disjoint generation partitions, in novel-contribution
(rank-prior) order:
  grey_exact       seat-211 tier A: strings offered at exactly
                   length L by cross seats 101-120, scan seats
                   121-129, mask seats 131-136/139, captured with
                   the seat-196/211 capture stub. Lengths 29..44
                   (41..44 extend seat 211's 29..40 so R2 supply
                   is measured, not assumed; same declared
                   configs, exact length only).
  grey_prefix      seat-211 tier B: length-L prefixes, L 29..40,
                   of distinct captured strings of length 36..64.
                   Prefix-derived L41..44 is NOT admitted: R2 is
                   exact-declared supply only (agent-228
                   discipline), so those cells are absent, not 0.
  post_token       seat-215 families: sliding post-text windows
                   (identity, lower_0o) + repaired-token frames,
                   L 29..40, regenerated via check_215's own pool
                   builders. Literal-token frames contain the
                   digit zero, can never be Base58-clean, and are
                   excluded as in seat 215.
  mirror_dihedral  seat-214 reading extracts: prefixes L 29..40 of
                   the shaped 40-char streams, regenerated via
                   check_214's own grid/transform/stream code.
Scan-semantics (seat 213) is a sub-derivation of the grey partition
(scan group), NOT an independent family: its exact+prefix union is
printed as a non-additive sub-row for attribution and never enters
novel/multiplicity accounting, or the same generation path would be
counted twice (agent-220 D5 independence). Mirror/post declared
supply ends at L40, so their L41..44 supply is 0 by construction
(empty-by-supply), printed as such, distinct from UNSET.

Sources, never merged: real, control_M, control_G, control_N,
control_shuffled (grey + mirror, identical pipeline); post_token
controls are post_shuffled / post_word_shuffled (seat 215's pool
shuffles, a different construction, kept under their own labels so
no pooled denominator mixes constructions). Controls are never
searched and enter no tier; they are the D4 baseline only.

R0 is reconstructed exactly as seat 219 (grand union, L36) and
asserted against the published measured anchors (real distinct
1586, F 169; controls F 202/254/267/228; duplicate excess in real
F 161 is seat 219's gross-vs-distinct line, not re-asserted here).
R1b F_unique = all-family L36 clean union minus R0 clean set.
Gate passers use seat 228's exact integer gate over the
free-checksum superset (gate failure = certain kill of that
placement; pass = possible attainability, never signal).

Caps, stated: CAP = 10,000,000 distinct census objects admitted
(family, source, length, string), admission in declared order
(real before controls; family rank order; lengths in tier order
40,39,38,37,36,35,34,41,42,43,44,33..29), first-seen order inside
a cell. Only Base58-clean sets are retained; non-clean distinct
objects are counted per cell and discarded, so memory is bounded
by the clean sets plus one transient cell. Objects beyond the cap
are counted truncated per cell and printed; any truncated > 0
makes that row a lower bound and voids closure scope (D2).
GATE_CAP = 500,000 gate evaluations (real first, tier length
order, then controls); beyond it gate rows print gate_status=
truncated and their counts are UNSET, never partial-as-complete.
SUBSUMPTION_PAIR_CAP = 20,000,000 clean-pair substring checks;
beyond it the subsumption summary prints truncated=1.
"""
import contextlib
import importlib.util
import io
import math
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 10000000
GATE_CAP = 500000
SUBSUMPTION_PAIR_CAP = 20000000
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
LOG2_58 = math.log2(58.0)

FAMILIES = ("grey_exact", "grey_prefix", "post_token",
            "mirror_dihedral")
# Independent generation paths for D5 multiplicity: grey exact and
# grey prefix are one path; scan sub-row is inside grey.
INDEPENDENT = (("grey", ("grey_exact", "grey_prefix")),
               ("post_token", ("post_token",)),
               ("mirror_dihedral", ("mirror_dihedral",)))
GREY_SOURCES = ("real", "control_M", "control_G", "control_N",
                "control_shuffled")
POST_SOURCES = ("real", "post_shuffled", "post_word_shuffled")
FAMILY_SOURCES = {
    "grey_exact": GREY_SOURCES,
    "grey_prefix": GREY_SOURCES,
    "post_token": POST_SOURCES,
    "mirror_dihedral": GREY_SOURCES,
}
FAMILY_LENGTHS = {
    "grey_exact": tuple(range(29, 45)),
    "grey_prefix": tuple(range(29, 41)),
    "post_token": tuple(range(29, 41)),
    "mirror_dihedral": tuple(range(29, 41)),
}
# Tier admission / pricing order of lengths (agent-220 section 4).
LENGTH_ORDER = (40, 39, 38, 37, 36, 35, 34, 41, 42, 43, 44,
                33, 32, 31, 30, 29)
GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)
R0_ANCHORS = {"real": (1586, 169), "control_M": (None, 202),
              "control_G": (None, 254), "control_N": (None, 267),
              "control_shuffled": (None, 228)}


def is_clean(s):
    return all(c in B58_SET for c in s)


def load_module(filename, name):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --- Capture of declaring seats (seat 211 stub, verbatim shape) ----

class Capture:
    """Harness stub: records offered strings, checks nothing."""

    def __init__(self):
        self.offers = []
        self.scalar_offers = 0
        self.seen = set()
        self.stats = OrderedDict()

    def check_string(self, s, family, lanes=("sha256",)):
        self.offers.append((family, s))

    def check_strings(self, strings, family, lanes=("sha256",)):
        for s in strings:
            self.check_string(s, family, lanes=lanes)

    def check_scalar(self, scalar, family):
        self.scalar_offers += 1

    def check_scalars(self, scalars, family):
        for _scalar in scalars:
            self.scalar_offers += 1

    def scan_range(self, lo, hi, family, dedupe=True):
        raise AssertionError("unexpected scan_range in census capture")

    def report(self):
        return None

    def run(self, families):
        if hasattr(families, "items"):
            runners = list(families.values())
        else:
            runners = [runner for _name, runner in families]
        for runner in runners:
            runner(self)
        return 0


class CaptureRun(Capture):
    last_capture = None

    def __init__(self, cap=CAP):
        Capture.__init__(self)
        self.cap = cap
        CaptureRun.last_capture = self


def capture_seat(filename):
    module = load_module(filename, "seat361_" + filename[:-3])
    patched = []
    harness_mod = getattr(module, "harness", None)
    if harness_mod is not None and hasattr(harness_mod, "Harness"):
        patched.append((harness_mod, "Harness", harness_mod.Harness))
        harness_mod.Harness = CaptureRun
        if hasattr(harness_mod, "self_test"):
            patched.append((harness_mod, "self_test",
                            harness_mod.self_test))
            harness_mod.self_test = lambda: None
    if hasattr(module, "Harness"):
        patched.append((module, "Harness", module.Harness))
        module.Harness = CaptureRun
    CaptureRun.last_capture = None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc = module.main()
    finally:
        for obj, attr, original in reversed(patched):
            setattr(obj, attr, original)
    assert rc in (0, None), "seat main return code"
    capture = CaptureRun.last_capture
    assert capture is not None, "capture present"
    return capture


def capture_grey():
    """Distinct captured strings per (group, source), first-seen."""
    per_group_source = {}
    unknown = {}
    scalar_offers = 0
    for group, seats, suffix in GROUPS:
        for source in GREY_SOURCES:
            per_group_source[(group, source)] = OrderedDict()
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            for family, s in capture.offers:
                if family not in GREY_SOURCES:
                    unknown[family] = unknown.get(family, 0) + 1
                    continue
                per_group_source[(group, family)][s] = None
            print("capture group={} seat={} offers={} "
                  "scalar_offers_ignored={}".format(
                      group, seat, len(capture.offers),
                      capture.scalar_offers))
    for family in sorted(unknown):
        print("unknown_family family={} offers={}".format(
            family, unknown[family]))
    print("capture_total scalar_offers_ignored={}".format(scalar_offers))
    return per_group_source


def grey_captured(per_group_source, source, groups=None):
    merged = OrderedDict()
    for group, _seats, _suffix in GROUPS:
        if groups is not None and group not in groups:
            continue
        for s in per_group_source[(group, source)]:
            merged[s] = None
    return merged


# --- Cell generation: ordered distinct strings per cell ------------

def grey_exact_cell(captured, length):
    cell = OrderedDict()
    for s in captured:
        if len(s) == length:
            cell[s] = None
    return cell


def grey_prefix_cell(captured, length):
    cell = OrderedDict()
    for s in captured:
        if 36 <= len(s) <= 64 and length < len(s):
            cell[s[:length]] = None
    return cell


def mirror_streams(module214):
    """Shaped 40-char streams per source, seat 214 pipeline."""
    pair_rows, char_rows = module214.load_grid()
    flat_pairs0 = module214.flatten(pair_rows)
    flat_chars0 = module214.flatten(char_rows)
    readings = []
    for name in module214.TRANSFORMS:
        readings.append((
            module214.flatten(module214.transform(pair_rows, name)),
            module214.flatten(module214.transform(char_rows, name))))
    streams = {}
    for source in GREY_SOURCES:
        digits = module214.source_digits(flat_pairs0, source)
        shaped = []
        for flat_pairs, flat_chars in readings:
            for _grid, _method, stream in module214.streams_for(
                    flat_pairs, flat_chars, digits):
                for shaping in module214.SHAPINGS:
                    shaped.append(module214.shape(stream, shaping))
        assert len(shaped) == 7 * 9 * 4, "mirror stream count"
        streams[source] = shaped
    return streams


def prefix_cell(streams, length):
    cell = OrderedDict()
    for s in streams:
        cell[s[:length]] = None
    return cell


def post_cell(module215, pools, starts, source, length):
    """Seat 215 windows + repaired frames; literal frames excluded."""
    pool = pools[source]
    cell = OrderedDict()
    for variant in ("identity", "lower_0o"):
        for offset in range(len(pool) - length + 1):
            window = pool[offset:offset + length]
            cell[module215.transform(variant, window)] = None
    middle_len = length - 16
    for start in starts:
        middle = pool[start:start + middle_len]
        frame = (middle[:6] + module215.TOKEN_REPAIRED + middle
                 + module215.TOKEN_REPAIRED)
        assert len(frame) == length, "token frame length"
        cell[frame] = None
    return cell


# --- Pricing (agent-220 section 1) ---------------------------------

def placements(length):
    interior = list(range(2, 46 - length))
    gated = [p for p in range(0, 53 - length) if p not in interior]
    return interior, gated


def price(f_unique, length, p_eff):
    """(baby_b, giant_exponent, total_exponent, band) or None."""
    if f_unique <= 0 or p_eff <= 0:
        return None
    log2_m = 256.0 - LOG2_58 * length
    best = None
    for b in range(0, 27):
        giant = (math.log2(f_unique) + math.log2(p_eff)
                 + log2_m - b)
        baby = math.log2(p_eff) + b
        top = max(baby, giant)
        total = top + math.log2(2.0 ** (baby - top)
                                + 2.0 ** (giant - top))
        if best is None or total < best[2]:
            best = (b, giant, total)
    b, giant, total = best
    if total <= 32.0:
        band = "same_session_le32"
    elif total <= 35.0:
        band = "long_session_32_35"
    else:
        band = "over_band_gt35_subset_or_defer"
    return b, giant, total, band


def f_max_for_giant(length, p_eff, giant_cap=35.0, b=26):
    log2_m = 256.0 - LOG2_58 * length
    exponent = giant_cap - math.log2(p_eff) - log2_m + b
    if exponent < 0:
        return 0
    return int(2.0 ** exponent)


def tier_of(length):
    if length in (37, 38, 39, 40):
        return "R1"
    if length == 36:
        return "R1b_union_L36"
    if length in (41, 42, 43, 44):
        return "R2"
    if length == 35:
        return "R3"
    if length == 34:
        return "R4"
    if length in (29, 30, 31, 32, 33):
        return "R5"
    return "R6"


def poisson_upper_tail(k, lam):
    """P(X >= k) for Poisson(lam); D4 baseline statistic only."""
    if k <= 0:
        return 1.0
    if lam <= 0.0:
        return 0.0
    # Sum pmf from k upward in log space; terms eventually decay.
    log_term = -lam + k * math.log(lam) - math.lgamma(k + 1.0)
    total = 0.0
    term_index = k
    for _ in range(200000):
        if log_term > -745.0:
            total += math.exp(log_term)
            if total > 1.0:
                return 1.0
        # Next term ratio lam / (term_index + 1).
        if term_index > lam and log_term < -40.0:
            break
        log_term += math.log(lam) - math.log(term_index + 1.0)
        term_index += 1
    return min(total, 1.0)


def main():
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * 36), "synthetic clean"
    assert not is_clean("0" * 36), "zero not base58"
    assert not is_clean("O" * 36), "capital O not base58"
    assert poisson_upper_tail(0, 5.0) == 1.0, "poisson k=0"
    assert poisson_upper_tail(1, 0.0) == 0.0, "poisson lam=0"
    interior36, gated36 = placements(36)
    assert interior36 == list(range(2, 10)), "L36 interior"
    assert len(gated36) == 9, "gated placement count"
    print("self_test=ok cap={} gate_cap={} "
          "subsumption_pair_cap={}".format(
              CAP, GATE_CAP, SUBSUMPTION_PAIR_CAP))

    module214 = load_module("check_214_census.py", "seat361_214")
    module215 = load_module("check_215_census.py", "seat361_215")
    module219 = load_module("check_219_dedupe.py", "seat361_219")
    module228 = load_module("check_228_grey.py", "seat361_228")

    per_group_source = capture_grey()
    grey_by_source = dict(
        (src, grey_captured(per_group_source, src))
        for src in GREY_SOURCES)
    scan_by_source = dict(
        (src, grey_captured(per_group_source, src, groups=("scan",)))
        for src in GREY_SOURCES)
    mirror_by_source = mirror_streams(module214)
    post_pools_raw = module215.build_pools()
    post_pools = {"real": post_pools_raw["real"],
                  "post_shuffled": post_pools_raw["control_shuffled"],
                  "post_word_shuffled":
                      post_pools_raw["control_word_shuffled"]}
    post_starts = module215.word_starts(module215.WORDS)
    assert len(post_starts) == 54, "post word starts"

    def generate_cell(family, source, length):
        if family == "grey_exact":
            return grey_exact_cell(grey_by_source[source], length)
        if family == "grey_prefix":
            return grey_prefix_cell(grey_by_source[source], length)
        if family == "mirror_dihedral":
            return prefix_cell(mirror_by_source[source], length)
        assert family == "post_token", "declared family"
        return post_cell(module215, post_pools, post_starts,
                         source, length)

    # Census admission in declared order. Clean sets retained;
    # everything else counted and discarded.
    cells = {}       # (family, source, L) -> stats dict
    clean_sets = {}  # (family, source, L) -> set of clean strings
    admitted_total = 0
    truncated_total = 0
    source_order = ("real", "control_M", "control_G", "control_N",
                    "control_shuffled", "post_shuffled",
                    "post_word_shuffled")
    for source in source_order:
        for family in FAMILIES:
            if source not in FAMILY_SOURCES[family]:
                continue
            for length in LENGTH_ORDER:
                if length not in FAMILY_LENGTHS[family]:
                    continue
                cell = generate_cell(family, source, length)
                room = max(CAP - admitted_total, 0)
                admitted = list(cell)[:room]
                truncated = len(cell) - len(admitted)
                admitted_total += len(admitted)
                truncated_total += truncated
                clean = set(s for s in admitted if is_clean(s))
                key = (family, source, length)
                cells[key] = {
                    "distinct_generated": len(cell),
                    "distinct_censused": len(admitted),
                    "F_clean": len(clean),
                    "truncated": truncated,
                }
                clean_sets[key] = clean
    print("total census_objects_admitted={} cap={} truncated={} "
          "oracle_checked=0 hits=0".format(
              admitted_total, CAP, truncated_total))

    # Per-cell rows: real and every control alongside, all lengths
    # in tier order, empty cells printed (emptiness is a result).
    for family in FAMILIES:
        for length in LENGTH_ORDER:
            if length not in FAMILY_LENGTHS[family]:
                if length in (41, 42, 43, 44):
                    print("cell family={} length={} supply=none_"
                          "declared empty_by_supply=1".format(
                              family, length))
                continue
            for source in FAMILY_SOURCES[family]:
                stats = cells[(family, source, length)]
                print("cell family={} source={} length={} tier={} "
                      "distinct_generated={} distinct_censused={} "
                      "F_clean={} truncated={}".format(
                          family, source, length, tier_of(length),
                          stats["distinct_generated"],
                          stats["distinct_censused"],
                          stats["F_clean"], stats["truncated"]))

    # Scan sub-row (non-additive): exact+prefix union, scan group.
    for length in LENGTH_ORDER:
        if length not in FAMILY_LENGTHS["grey_prefix"]:
            continue
        for source in GREY_SOURCES:
            exact = grey_exact_cell(scan_by_source[source], length)
            prefix = grey_prefix_cell(scan_by_source[source], length)
            union = set(exact) | set(prefix)
            print("subrow family=scan_semantics_nonadditive "
                  "source={} length={} distinct_generated={} "
                  "F_clean={} note=inside_grey_not_independent"
                  .format(source, length, len(union),
                          sum(1 for s in union if is_clean(s))))

    # R0 reconstruction + anchors (seat 219 construction).
    subsources, _e2, _scalar = module219.build_subsources()
    r0_clean = {}
    for source in GREY_SOURCES:
        objects = set()
        for sub in subsources:
            objects |= set(sub.offers[source])
        clean = set(s for s in objects if is_clean(s))
        r0_clean[source] = clean
        print("r0 source={} length=36 distinct={} F_clean={} "
              "placements=2..9".format(source, len(objects),
                                        len(clean)))
        anchor_distinct, anchor_f = R0_ANCHORS[source]
        if anchor_distinct is not None:
            assert len(objects) == anchor_distinct, "R0 distinct anchor"
        assert len(clean) == anchor_f, "R0 F anchor"
    print("anchors r0=ok real_F=169 controls_F=202,254,267,228")

    # Unions, novel contribution, overlap, multiplicity per length.
    union_clean = {}   # (source, L) -> set, grey+mirror sources
    novel = {}         # (family, source, L) -> novel clean count
    for source in GREY_SOURCES:
        for length in LENGTH_ORDER:
            cumulative = set()
            for family in FAMILIES:
                if source not in FAMILY_SOURCES[family]:
                    continue
                if length not in FAMILY_LENGTHS[family]:
                    continue
                clean = clean_sets[(family, source, length)]
                novel[(family, source, length)] = len(
                    clean - cumulative)
                cumulative |= clean
            union_clean[(source, length)] = cumulative
    # Post controls: union is post_token alone, under own labels.
    for source in ("post_shuffled", "post_word_shuffled"):
        for length in FAMILY_LENGTHS["post_token"]:
            union_clean[(source, length)] = set(
                clean_sets[("post_token", source, length)])
            novel[("post_token", source, length)] = len(
                union_clean[(source, length)])

    for length in LENGTH_ORDER:
        for source in source_order:
            if (source, length) not in union_clean:
                continue
            stats_trunc = sum(
                cells[(family, source, length)]["truncated"]
                for family in FAMILIES
                if source in FAMILY_SOURCES[family]
                and length in FAMILY_LENGTHS[family])
            print("union source={} length={} tier={} F_unique={} "
                  "truncated_cells={}".format(
                      source, length, tier_of(length),
                      len(union_clean[(source, length)]),
                      stats_trunc))
            if source in GREY_SOURCES:
                # Like-for-like with M/G/N/shuffled unions, which
                # cannot include post_token (own control labels).
                grey_mirror = set()
                for family in ("grey_exact", "grey_prefix",
                               "mirror_dihedral"):
                    if length in FAMILY_LENGTHS[family]:
                        grey_mirror |= clean_sets[
                            (family, source, length)]
                print("union_grey_mirror_only source={} length={} "
                      "F_unique={}".format(
                          source, length, len(grey_mirror)))
            for family in FAMILIES:
                if (family, source, length) in novel:
                    print("novel family={} source={} length={} "
                          "F_clean={} novel_F_unique={}".format(
                              family, source, length,
                              cells[(family, source, length)]["F_clean"],
                              novel[(family, source, length)]))

    # Pairwise family overlap of clean sets, real source.
    for length in LENGTH_ORDER:
        present = [family for family in FAMILIES
                   if length in FAMILY_LENGTHS[family]]
        for i in range(len(present)):
            for j in range(i + 1, len(present)):
                a = clean_sets[(present[i], "real", length)]
                b = clean_sets[(present[j], "real", length)]
                print("overlap length={} family_a={} family_b={} "
                      "intersection_F={}".format(
                          length, present[i], present[j],
                          len(a & b)))

    # Independent-family multiplicity, real source.
    multiplicity = {}  # length -> {fragment: path count} via counts
    mult_hist = {}
    mult_ge2 = {}
    for length in LENGTH_ORDER:
        counts = {}
        for _path, families in INDEPENDENT:
            path_set = set()
            for family in families:
                if length in FAMILY_LENGTHS[family]:
                    path_set |= clean_sets[(family, "real", length)]
            for s in path_set:
                counts[s] = counts.get(s, 0) + 1
        multiplicity[length] = counts
        hist = [0, 0, 0]
        for value in counts.values():
            hist[min(value, 3) - 1] += 1
        mult_hist[length] = hist
        mult_ge2[length] = hist[1] + hist[2]
        print("multiplicity length={} tier={} paths=3 "
              "hist_1_2_3={} ge2={}".format(
                  length, tier_of(length),
                  ",".join(str(v) for v in hist), mult_ge2[length]))

    # D4 control-excess flags per (family, length), real cells.
    d4_cells = []
    for family in FAMILIES:
        for length in FAMILY_LENGTHS[family]:
            controls = [src for src in FAMILY_SOURCES[family]
                        if src != "real"]
            denom = sum(cells[(family, src, length)]
                        ["distinct_censused"] for src in controls)
            if denom > 0:
                d4_cells.append((family, length))
    bonferroni = 0.001 / max(len(d4_cells), 1)
    d4_flagged = set()
    for family, length in d4_cells:
        controls = [src for src in FAMILY_SOURCES[family]
                    if src != "real"]
        denom = sum(cells[(family, src, length)]
                    ["distinct_censused"] for src in controls)
        control_f = sum(cells[(family, src, length)]["F_clean"]
                        for src in controls)
        real_stats = cells[(family, "real", length)]
        expected = (real_stats["distinct_censused"]
                    * control_f / denom)
        tail = poisson_upper_tail(real_stats["F_clean"], expected)
        flag = 1 if tail < bonferroni else 0
        if flag:
            d4_flagged.add((family, length))
        print("d4 family={} length={} real_distinct={} real_F={} "
              "control_distinct={} control_F={} expected_F={:.2f} "
              "poisson_tail={:.3e} bonferroni={:.3e} flag={}".format(
                  family, length, real_stats["distinct_censused"],
                  real_stats["F_clean"], denom, control_f, expected,
                  tail, bonferroni, flag))
    print("d4_summary cells_tested={} flagged={}".format(
        len(d4_cells), len(d4_flagged)))

    # R4 qualifiers: multiplicity >= 2, or in a D4-flagged L34 cell.
    r4_union = union_clean[("real", 34)]
    r4_qualifiers = set(
        s for s, value in multiplicity[34].items() if value >= 2)
    for family in FAMILIES:
        if (family, 34) in d4_flagged:
            r4_qualifiers |= clean_sets[(family, "real", 34)]
    print("r4_admission length=34 F_unique={} mult_ge2={} "
          "d4_flagged_cells={} qualifiers={}".format(
              len(r4_union), mult_ge2[34],
              sum(1 for family in FAMILIES
                  if (family, 34) in d4_flagged),
              len(r4_qualifiers)))

    # Subsumption summary: longer clean fragment containing a
    # shorter clean fragment at any offset (D6 dominated longer).
    pair_checks = 0
    sub_truncated = 0
    lengths_present = [length for length in LENGTH_ORDER
                       if union_clean[("real", length)]]
    for short_len in sorted(lengths_present):
        for long_len in sorted(lengths_present):
            if long_len <= short_len:
                continue
            shorts = union_clean[("real", short_len)]
            longs = union_clean[("real", long_len)]
            pairs = 0
            dominated = 0
            for longer in longs:
                hit = 0
                for shorter in shorts:
                    pair_checks += 1
                    if pair_checks > SUBSUMPTION_PAIR_CAP:
                        sub_truncated = 1
                        break
                    if shorter in longer:
                        pairs += 1
                        hit = 1
                dominated += hit
                if sub_truncated:
                    break
            print("subsumption short_length={} long_length={} "
                  "pairs={} dominated_longer={} truncated={}".format(
                      short_len, long_len, pairs, dominated,
                      sub_truncated))
            if sub_truncated:
                break
        if sub_truncated:
            break
    print("subsumption_total pair_checks={} cap={} truncated={}"
          .format(pair_checks, SUBSUMPTION_PAIR_CAP, sub_truncated))

    # Measured gate passers per gated placement, union + per family.
    gate_evals = 0
    gate_truncated = 0
    gate_union = {}  # (source, L, p) -> count or None if truncated
    for source in source_order:
        for length in LENGTH_ORDER:
            if (source, length) not in union_clean:
                continue
            _interior, gated = placements(length)
            fragments = union_clean[(source, length)]
            for p in gated:
                if gate_evals + len(fragments) > GATE_CAP:
                    gate_truncated = 1
                    gate_union[(source, length, p)] = None
                    print("gate source={} length={} placement={} "
                          "F_unique={} gate_passers=UNSET "
                          "gate_status=truncated".format(
                              source, length, p, len(fragments)))
                    continue
                passers = 0
                for s in fragments:
                    gate_evals += 1
                    if module228.gate_pass(
                            length, p, module228.b58_value(s)):
                        passers += 1
                gate_union[(source, length, p)] = passers
                print("gate source={} length={} placement={} "
                      "F_unique={} gate_passers={}".format(
                          source, length, p, len(fragments), passers))
    print("gate_total evaluations={} cap={} truncated={}".format(
        gate_evals, GATE_CAP, gate_truncated))

    # Final ranked tier rows, real source, mechanical pricing.
    # R0 frozen; R1 L40..37; R1b L36 minus R0; R2 L41..44 gate
    # passers; R3 L35 subset arithmetic; R4 qualifiers only;
    # R5 L33..29 deferred; R6 L24..28 excluded (no census supply
    # in this script, seat 217 exclusion stands).
    def tier_row(tier, length, f_unique, p_eff, note):
        priced = price(f_unique, length, p_eff)
        if priced is None:
            band = ("no_ungated_placement_gate_only" if p_eff <= 0
                    else "closed_or_empty_D1")
            print("tier_row tier={} length={} F_unique={} P_eff={} "
                  "band={} note={}".format(
                      tier, length, f_unique, p_eff, band, note))
            return
        b, giant, total, band = priced
        print("tier_row tier={} length={} F_unique={} P_eff={} "
              "baby_b={} giant_exponent={:.3f} "
              "total_exponent={:.3f} band={} note={}".format(
                  tier, length, f_unique, p_eff, b, giant, total,
                  band, note))

    tier_row("R0", 36, len(r0_clean["real"]), 8, "frozen_run_A")
    for length in (40, 39, 38, 37):
        interior, _gated = placements(length)
        tier_row("R1", length, len(union_clean[("real", length)]),
                 len(interior), "ungated")
    r1b = union_clean[("real", 36)] - r0_clean["real"]
    print("r1b length=36 union_F_unique={} r0_overlap_removed={} "
          "F_unique={}".format(
              len(union_clean[("real", 36)]),
              len(union_clean[("real", 36)]) - len(r1b), len(r1b)))
    tier_row("R1b", 36, len(r1b), 8, "new_L36_minus_R0")
    for length in (41, 42, 43, 44):
        interior, gated = placements(length)
        tier_row("R2", length, len(union_clean[("real", length)]),
                 len(interior), "ungated_exact_supply_only")
        for p in gated:
            passers = gate_union.get(("real", length, p))
            if passers is None:
                print("tier_row tier=R2_gate length={} placement={} "
                      "gate_passers=UNSET".format(length, p))
            else:
                tier_row("R2_gate_p{}".format(p), length, passers, 1,
                         "gate_passers_only")
    # Gated appends for R1/R3/R4 lengths, priced per placement.
    # R3/R4 rows are union gate passers before subset/qualifier
    # admission; the admitted subset's gate count is seat 365/366's
    # cut, not this row. L36 is handled on the R1b set below, never
    # on the union that still contains R0.
    for length in (40, 39, 38, 37, 35, 34):
        _interior, gated = placements(length)
        for p in gated:
            passers = gate_union.get(("real", length, p))
            if passers is None:
                print("tier_row tier={}_gate length={} placement={} "
                      "gate_passers=UNSET".format(
                          tier_of(length), length, p))
            elif passers > 0:
                tier_row("{}_gate_p{}".format(tier_of(length), p),
                         length, passers, 1,
                         "union_gate_passers_before_subset"
                         if length in (35, 34)
                         else "gate_passers_only")
    _interior, gated36 = placements(36)
    for p in gated36:
        if gate_evals + len(r1b) > GATE_CAP:
            print("tier_row tier=R1b_gate length=36 placement={} "
                  "gate_passers=UNSET gate_status=truncated".format(p))
            continue
        passers = 0
        for s in r1b:
            gate_evals += 1
            if module228.gate_pass(36, p, module228.b58_value(s)):
                passers += 1
        print("gate_r1b length=36 placement={} F_unique={} "
              "gate_passers={}".format(p, len(r1b), passers))
        if passers > 0:
            tier_row("R1b_gate_p{}".format(p), 36, passers, 1,
                     "gate_passers_only_minus_R0")
    for length, tier in ((35, "R3"), (34, "R4")):
        interior, _gated = placements(length)
        f_unique = (len(union_clean[("real", length)])
                    if tier == "R3" else len(r4_qualifiers))
        cap35 = f_max_for_giant(length, len(interior))
        searched = min(f_unique, cap35)
        print("{}_subset length={} F_admitted={} cap_G_le35_b26={} "
              "searched={} deferred={}".format(
                  tier.lower(), length, f_unique, cap35, searched,
                  f_unique - searched))
        tier_row(tier, length, searched, len(interior),
                 "subset_at_band_cap" if f_unique > cap35
                 else "whole_admitted_set")
    for length in (33, 32, 31, 30, 29):
        interior, _gated = placements(length)
        tier_row("R5", length, len(union_clean[("real", length)]),
                 len(interior), "deferred_no_union")
    print("tier_row tier=R6 lengths=24..28 F_unique=UNSET "
          "note=excluded_seat217_no_census_in_this_script")
    print("final truncated={} gate_evaluations={} "
          "gate_truncated={} subsumption_truncated={} "
          "oracle_checked=0 hits=0".format(
              truncated_total, gate_evals, gate_truncated,
              sub_truncated))
    return 0


if __name__ == "__main__":
    sys.exit(main())
