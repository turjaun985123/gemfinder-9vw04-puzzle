"""Seat 366, batch 37: R4 (L=34) admission routes, or empty-as-result.

Counts only. No fragment, candidate, scalar or key is printed,
logged or put in an assertion message. Oracle-checked: 0. Hits: 0
by construction. Pure stdlib. Not run locally by its author; CI is
the judge, coordinator wires it.

Question (agent-220 R4/D4/D5, agent-319 owner brief): a length-34
fragment may spend a long session (giant exponent about 34.15 per
fragment, frozen spec, 10 ungated placements p=2..11, baby 2^26)
only if admitted by one of two routes:
  route M  multiplicity >= 2 across INDEPENDENT families (D5:
           distinct generation paths, not the same path twice);
  route D4 its family row carries a control-excess flag (D4:
           binomial upper tail of the row's F_clean, against the
           pooled same-family/same-length control clean rate,
           < 0.001 after Bonferroni correction).
If no fragment qualifies by either route, R4 is EMPTY and that is
a result, not a gap and not a failure: zero qualifiers, zero
session cost, nothing deferred (agent-220 section 4, agent-319).

Families are a disjoint partition by generation path, so a
multiplicity count can never be the same path counted twice.
In particular seat 211's "grey" is NOT a family here, because it
is the union of the cross/scan/mask groups below; counting grey
plus scan would manufacture multiplicity. The five families:
  cross            seats 101-120 capture (seat 211 group)
  scan             seats 121-129 capture (seats 211/213 group)
  mask             seats 131-136,139 capture (seat 211 group)
  mirror_dihedral  seat 214 declared generation, imported
  post_text_token  seat 215 declared generation, imported
Within-family multiplicity (several seats/configs of one family
producing one fragment) is dedupe noise and promotes nothing (D5).

L=34 derivation is each family's own declared census derivation,
not a new semantics: capture families take tier A (offered at
exactly 34) plus tier B (34-prefix of a distinct captured string
of length 36..64), exactly seat 211's rule; mirror_dihedral takes
the 34-prefix of each shaped 40-char stream (seat 214's rule);
post_text_token takes its length-34 windows and repaired-token
frames (seat 215's rule; literal-token frames contain the digit
zero, are never Base58-clean, and are excluded as in seat 215).
Only Base58-clean distinct real fragments can qualify; controls
are censused for the D4 denominators and are never searched,
never merged with real, and never qualify (agents 190/196/220).

D4 details, pre-registered here: one row per family at L=34
(5 rows). Expected clean = distinct_real x pooled control clean
rate of the same family at L=34 (sum of control F_clean over sum
of control distinct; a family with no control denominator gets
no flag, per D4). Tail = P(X >= F_clean_real) for
X ~ Binomial(distinct_real, pooled_rate), computed in log space.
Primary flag: tail x 60 < 0.001, i.e. Bonferroni over the full
5-family x 12-length (29..40) census grid agent-220 D4 refers
to, even though this seat tests only L=34 -- the stricter,
programme-wide correction, chosen before any count exists. The
L=34-only correction (tail x 5) is printed alongside for the
coordinator; admission uses the primary flag only. A D4 flag
promotes a row, it does not identify a fragment: every clean
fragment of a flagged family is route-D4-eligible, and the band
cap below then selects among qualifiers by the pre-registered
rank (family prior grey-side first: cross, scan, mask,
post_text_token, mirror_dihedral -- agent-220's grey >
post-text/token-frame > scan > mirror prior mapped onto this
partition, with cross/scan/mask being the grey-side groups --
then multiplicity descending). Eligible-but-not-selected
qualifiers are deferred with their count, never closed.

Band cap (agent-319): frozen spec admits 1 fragment inside
total exponent <= 35 (G = log2(F) + 34.15); tiled-if-adopted
admits up to 3 (G about log2(F) + 33.24). Both caps are printed;
which solver spec runs is the owner's declared decision, not
this seat's. Qualifier counts above the cap do not breach the
band: subset by rank, defer the rest (D7).

Cap: 20,000 distinct census objects (family, source, fragment),
admitted balanced round-robin across family x source cells so
no cell is starved; truncated counted per cell and printed.
Empty-as-result may be declared ONLY if truncated = 0: under
truncation a zero qualifier count is a lower bound, not a
verdict, and the script prints R4_VERDICT=INDETERMINATE_TRUNCATED
instead. Qualifiers found under truncation remain valid
admissions (their multiplicity/flag evidence is in hand); only
the count and any empty claim are lower-bounded (D2).
"""
import contextlib
import importlib.util
import io
import math
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000
LENGTH = 34
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)
CAPTURE_SOURCES = ("real", "control_M", "control_G", "control_N",
                   "control_shuffled")
POST_SOURCES = ("real", "control_shuffled", "control_word_shuffled")
FAMILIES = ("cross", "scan", "mask", "mirror_dihedral",
            "post_text_token")
# Rank order for subsetting qualifiers to the band cap (see header).
FAMILY_RANK = ("cross", "scan", "mask", "post_text_token",
               "mirror_dihedral")
CAPTURE_GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)
BONFERRONI_CELLS_PRIMARY = 60   # 5 families x lengths 29..40
BONFERRONI_CELLS_L34 = 5        # this seat's rows only, reported
D4_ALPHA = 0.001
# Agent-319 pricing at L=34, P_eff=10, b=26.
G_BASE_FROZEN = 34.15
G_BASE_TILED = 33.24
BAND_CAP = 35.0


def is_clean(s):
    return len(s) == LENGTH and all(c in B58_SET for c in s)


def load_module(filename, name):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
    module = load_module(filename, "seat_" + filename[:-3])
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


def binomial_upper_tail(k, n, p):
    """P(X >= k), X ~ Binomial(n, p), in log space. Counts only."""
    if k <= 0:
        return 1.0
    if n <= 0 or p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    log_p = math.log(p)
    log_q = math.log1p(-p)
    total = 0.0
    for i in range(k, n + 1):
        log_pmf = (math.lgamma(n + 1) - math.lgamma(i + 1)
                   - math.lgamma(n - i + 1)
                   + i * log_p + (n - i) * log_q)
        total += math.exp(log_pmf)
    return min(total, 1.0)


def multiplicity_hist(values):
    """Distinct-object counts by family multiplicity 1..5."""
    buckets = [0, 0, 0, 0, 0]
    for value in values:
        assert 1 <= value <= 5, "multiplicity within family count"
        buckets[value - 1] += 1
    return buckets


def main():
    # Self-tests on synthetic values only.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * LENGTH), "synthetic clean"
    assert not is_clean("0" * LENGTH), "zero not base58"
    assert not is_clean("O" * LENGTH), "capital O not base58"
    assert not is_clean("1" * (LENGTH - 1)), "wrong length"
    assert multiplicity_hist([1, 1, 2, 3, 5]) == [2, 1, 1, 0, 1], \
        "multiplicity buckets"
    # Binomial(10, 0.5): P(X>=10)=1/1024, P(X>=9)=11/1024.
    assert abs(binomial_upper_tail(10, 10, 0.5) - 1.0 / 1024) < 1e-12, \
        "binomial tail edge"
    assert abs(binomial_upper_tail(9, 10, 0.5) - 11.0 / 1024) < 1e-12, \
        "binomial tail"
    assert binomial_upper_tail(0, 10, 0.5) == 1.0, "binomial tail zero"
    assert binomial_upper_tail(1, 10, 0.0) == 0.0, "binomial tail p0"

    # cells[(family, source)] -> OrderedDict of distinct L34 strings
    cells = OrderedDict()
    offers = {}
    scalar_offers = 0
    unknown_family_offers = 0

    def cell(family, source):
        key = (family, source)
        if key not in cells:
            cells[key] = OrderedDict()
        return cells[key]

    def offer(family, source, s):
        assert len(s) == LENGTH, "census object length"
        offers[(family, source)] = offers.get((family, source), 0) + 1
        cell(family, source)[s] = None

    # Families cross / scan / mask: capture, seat 211 tiers A+B at 34.
    for family, seats, suffix in CAPTURE_GROUPS:
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            per_source = dict((src, OrderedDict())
                              for src in CAPTURE_SOURCES)
            for fam, s in capture.offers:
                if fam not in CAPTURE_SOURCES:
                    unknown_family_offers += 1
                    continue
                per_source[fam][s] = None
            for source in CAPTURE_SOURCES:
                for s in per_source[source]:
                    if len(s) == LENGTH:
                        offer(family, source, s)
                    elif 36 <= len(s) <= 64:
                        offer(family, source, s[:LENGTH])
            print("capture family={} seat={} offers={} "
                  "scalar_offers_ignored={}".format(
                      family, seat, len(capture.offers),
                      capture.scalar_offers))

    # Family mirror_dihedral: seat 214 generation, 34-prefixes.
    m214 = load_module("check_214_census.py", "seat_214_census")
    pair_rows, char_rows = m214.load_grid()
    flat_pairs0 = m214.flatten(pair_rows)
    readings = OrderedDict()
    for name in m214.TRANSFORMS:
        readings[name] = (
            m214.flatten(m214.transform(pair_rows, name)),
            m214.flatten(m214.transform(char_rows, name)))
    for source in CAPTURE_SOURCES:
        digits = m214.source_digits(flat_pairs0, source)
        for name in m214.TRANSFORMS:
            flat_pairs, flat_chars = readings[name]
            streams = m214.streams_for(flat_pairs, flat_chars, digits)
            for _grid, _method, stream in streams:
                for shaping in m214.SHAPINGS:
                    shaped = m214.shape(stream, shaping)
                    offer("mirror_dihedral", source, shaped[:LENGTH])
    print("generated family=mirror_dihedral transforms={} "
          "shapings={}".format(len(m214.TRANSFORMS),
                               len(m214.SHAPINGS)))

    # Family post_text_token: seat 215 generation at length 34.
    m215 = load_module("check_215_census.py", "seat_215_census")
    pools = m215.build_pools()
    starts = m215.word_starts(m215.WORDS)
    middle_len = LENGTH - 16
    for variant in ("identity", "lower_0o"):
        for source in POST_SOURCES:
            pool = pools[source]
            for offset in range(len(pool) - LENGTH + 1):
                window = pool[offset:offset + LENGTH]
                offer("post_text_token", source,
                      m215.transform(variant, window))
    for source in POST_SOURCES:
        pool = pools[source]
        for start in starts:
            middle = pool[start:start + middle_len]
            assert len(middle) == middle_len, "middle available"
            frame = (middle[:6] + m215.TOKEN_REPAIRED + middle
                     + m215.TOKEN_REPAIRED)
            offer("post_text_token", source, frame)
    print("generated family=post_text_token word_starts={}".format(
        len(starts)))
    print("unknown_family_offers={} scalar_offers_ignored={}".format(
        unknown_family_offers, scalar_offers))

    # Balanced round-robin cap admission across family x source cells.
    cell_keys = list(cells.keys())
    admitted = dict((key, set()) for key in cell_keys)
    iterators = dict((key, iter(cells[key])) for key in cell_keys)
    admitted_total = 0
    active = list(cell_keys)
    while active and admitted_total < CAP:
        still_active = []
        for key in active:
            if admitted_total >= CAP:
                still_active.append(key)
                continue
            try:
                s = next(iterators[key])
            except StopIteration:
                continue
            admitted[key].add(s)
            admitted_total += 1
            still_active.append(key)
        active = still_active
    generated_total = sum(len(cells[key]) for key in cell_keys)
    truncated_total = generated_total - admitted_total

    # Per-cell counts; clean sets per family for real and controls.
    clean_real = {}
    row = {}
    for family in FAMILIES:
        sources = POST_SOURCES if family == "post_text_token" \
            else CAPTURE_SOURCES
        control_distinct = 0
        control_clean = 0
        for source in sources:
            key = (family, source)
            censused = admitted.get(key, set())
            generated = len(cells.get(key, ()))
            f_clean = sum(1 for s in censused if is_clean(s))
            rate = (f_clean / len(censused)) if censused else 0.0
            print("cell family={} source={} length={} offers={} "
                  "distinct_generated={} distinct_censused={} "
                  "truncated={} F_clean={} clean_rate={:.4f}".format(
                      family, source, LENGTH,
                      offers.get(key, 0), generated, len(censused),
                      generated - len(censused), f_clean, rate))
            if source == "real":
                clean_real[family] = set(s for s in censused
                                         if is_clean(s))
                row[family] = (len(censused), f_clean)
            else:
                control_distinct += len(censused)
                control_clean += f_clean
        row[family] = row[family] + (control_distinct, control_clean)

    # D4 control-excess flag per family row (primary: x60).
    d4_flagged = []
    for family in FAMILIES:
        distinct_real, f_clean, ctrl_distinct, ctrl_clean = row[family]
        if ctrl_distinct == 0:
            print("d4 family={} distinct_real={} F_clean={} "
                  "control_distinct=0 flag=none "
                  "reason=no_denominator".format(
                      family, distinct_real, f_clean))
            continue
        pooled_rate = ctrl_clean / ctrl_distinct
        expected = distinct_real * pooled_rate
        tail = binomial_upper_tail(f_clean, distinct_real, pooled_rate)
        flag_primary = tail * BONFERRONI_CELLS_PRIMARY < D4_ALPHA
        flag_l34 = tail * BONFERRONI_CELLS_L34 < D4_ALPHA
        if flag_primary:
            d4_flagged.append(family)
        print("d4 family={} distinct_real={} F_clean={} "
              "control_distinct={} control_F_clean={} "
              "pooled_rate={:.4f} expected={:.2f} "
              "tail={:.3e} tail_x60={:.3e} tail_x5={:.3e} "
              "flag_primary={} flag_l34only={}".format(
                  family, distinct_real, f_clean, ctrl_distinct,
                  ctrl_clean, pooled_rate, expected, tail,
                  tail * BONFERRONI_CELLS_PRIMARY,
                  tail * BONFERRONI_CELLS_L34,
                  "yes" if flag_primary else "no",
                  "yes" if flag_l34 else "no"))

    # Multiplicity across independent families, clean real only.
    family_sets = {}
    for family in FAMILIES:
        for s in clean_real[family]:
            family_sets.setdefault(s, set()).add(family)
    union_clean = set(family_sets.keys())
    hist = multiplicity_hist([len(v) for v in family_sets.values()])
    print("union length={} F_unique={} multiplicity_1_2_3_4_5={} "
          "family_order={}".format(
              LENGTH, len(union_clean),
              ",".join(str(v) for v in hist), ",".join(FAMILIES)))
    for family in FAMILIES:
        overlaps = [len(clean_real[family] & clean_real[other])
                    for other in FAMILIES]
        print("overlap_clean row_family={} values={}".format(
            family, ",".join(str(v) for v in overlaps)))

    # Admission routes.
    route_m = set(s for s, fams in family_sets.items()
                  if len(fams) >= 2)
    route_d4 = set()
    for family in d4_flagged:
        route_d4 |= clean_real[family]
    qualifiers = route_m | route_d4
    print("admission route_multiplicity_ge2={} "
          "route_d4_flagged_families={} route_d4_fragments={} "
          "both_routes={} qualifiers_union={}".format(
              len(route_m),
              ",".join(d4_flagged) if d4_flagged else "none",
              len(route_d4), len(route_m & route_d4),
              len(qualifiers)))

    # Rank qualifiers and apply the band caps (counts only out).
    def rank_key(s):
        fams = family_sets[s]
        best_rank = min(FAMILY_RANK.index(f) for f in fams)
        return (best_rank, -len(fams))

    ranked = sorted(qualifiers, key=rank_key)
    for label, base in (("frozen", G_BASE_FROZEN),
                        ("tiled_if_adopted", G_BASE_TILED)):
        cap_fragments = int(2 ** (BAND_CAP - base))
        selected = min(len(ranked), cap_fragments)
        deferred = len(ranked) - selected
        if selected > 0:
            g_selected = math.log2(selected) + base
        else:
            g_selected = 0.0
        print("band spec={} cap_fragments_at_G_le_35={} "
              "selected={} deferred={} G_selected={:.2f}".format(
                  label, cap_fragments, selected, deferred,
                  g_selected))

    # Verdict: empty is a result only when nothing was truncated.
    if truncated_total > 0:
        verdict = "INDETERMINATE_TRUNCATED" if not qualifiers \
            else "QUALIFIERS_LOWER_BOUND"
    elif not qualifiers:
        verdict = "EMPTY_AS_RESULT"
    else:
        verdict = "QUALIFIERS_ADMITTED"
    print("total census_objects_admitted={} cap={} "
          "distinct_generated={} truncated={} oracle_checked=0 "
          "hits=0".format(admitted_total, CAP, generated_total,
                          truncated_total))
    print("R4_QUALIFIERS={} R4_VERDICT={}".format(
        len(qualifiers), verdict))
    if verdict == "EMPTY_AS_RESULT":
        print("R4 empty tier: zero qualifiers, zero session cost, "
              "nothing deferred; empty is the result, not a failure")
    return 0


if __name__ == "__main__":
    sys.exit(main())
