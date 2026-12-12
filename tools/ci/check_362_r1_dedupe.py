"""Seat 362, batch 37: R1 (L37-40) dedupe + overlap/subsumption
accounting against R0 (L36 grand union, F = 169), agent-220 D6.

Counts only. No fragment, candidate, scalar or key is printed,
logged or put in an assertion message. Oracle-checked: 0. Hits: 0
by construction. Pure stdlib. Not run locally by its author; CI is
the judge, coordinator wires it.

Families (agent-220 section 2 / section 4 R1), reconstructed with
each census seat's own declared derivation, lengths 37-40 only:

  grey_exact   seat 211 tier A / seat 228 exact-declared slice:
               strings offered at exactly L by cross seats 101-120,
               scan seats 121-129, mask seats 131-136/139, captured
               by running each declaring seat's main() with its
               harness replaced by a capture stub (seat 196/211
               method). Gross = raw captured offers at length L
               (lane repeats included).
  grey_prefix  seat 211 tier B: length-L prefixes (L < len) of
               distinct captured strings of length 36..64, deduped
               per declaring seat/source before prefixing, as in
               seat 211. Gross = (per-seat distinct base, L) pairs.
  scan         seat 213: per scan seat/source, maximal bases
               (length >= 29, E2 literal frames excluded) contribute
               their length-L prefixes. Gross = (seat, base, L)
               triples reaching L.
  mirror       seat 214: prefixes of the shaped 40-char dihedral
               reading streams, via check_214_census's own
               load_grid/transform/streams_for/shape functions.
               Gross = 7 transforms x 9 streams x 4 shapings = 252
               offers per source/length, asserted.
  post_text    seat 215 family A: sliding windows over the post
               pool, identity + lower_0o, via check_215_census's
               own build_pools/transform. Gross = 2 x (268-L).
  token_frame  seat 215 family B: repaired-token frames at total
               length L over the 54 word-boundary middles.
               Gross = 54 per source/length, asserted. Literal
               frames are never Base58-clean and are excluded.

Sources: real + control_M/G/N/shuffled for grey_exact, grey_prefix,
scan, mirror (identical pipeline, never merged, never searched);
post_text/token_frame controls are pool shuffles, a different
construction, labelled post_control_shuffled /
post_control_word_shuffled and never pooled with the digit-source
controls. Control counts are the D4 attribution baseline only.

R0: reconstructed by check_219_dedupe.build_subsources() (seat
196/219 machinery). Anchors asserted after printing: real distinct
1586, F_clean 169; control grand F_clean M202/G254/N267/
shuffled228 (batch-22 README). A red anchor means reconstruction
drift, not a new result. R0 is not resized, merged or re-ranked.

Subsumption (D6, direction stated exactly): a longer clean
fragment containing a shorter clean fragment at offset d is closed
at placement p_long by a null on the shorter at p_short = p_long+d.
The converse is false: a null on the longer closes nothing shorter.
This script therefore reports, clean fragments only:
  - within R1, every (L_short < L_long) pair: containment pairs by
    offset, distinct long/short fragments involved, prefix-only
    (offset 0) subset, and (fragment, ungated placement) pairs of
    the longer length that a complete shorter-length null would
    close vs leave open (hypothetical accounting, labelled as such;
    no search has run);
  - R1 vs R0: R1 fragments containing an R0 clean fragment as a
    substring (offset 0..L-36), by offset, distinct R0 fragments
    involved, and (fragment, ungated placement p=2..45-L) pairs a
    completed Run A null would close (p+d in 2..9) vs leave open,
    plus fragments fully / partially / not closed at ungated
    placements. Identity overlap R1 vs R0 is 0 by length; substring
    containment is the only relation.
Containment is decided by substring lookup: a length-L_long string
has at most 5 substrings of a given shorter length in scope, so no
pairwise scan is needed.

Dedupe accounting: per family/source/length gross offers, gross
clean offers, distinct, F_clean distinct, duplicate excess; union
F_unique per source/length (the only F that prices, agent-220
section 1) with gross-vs-unique excess; pairwise family overlap
matrices (real, distinct and F_clean, per length and total);
novel-F contribution in agent-220 family-prior order (grey_exact,
grey_prefix, post_text, token_frame, scan, mirror); multiplicity
histograms across families and across independence groups
{capture-derived: grey_exact/grey_prefix/scan} / {mirror} /
{post-derived: post_text/token_frame} -- grey_prefix and scan are
derived from the same captured bases as grey_exact and post_text /
token_frame from the same pool, so family multiplicity alone must
not be read as D5 independent multiplicity.

Cap: 200,000 distinct census objects (source, fragment) admitted
real first (length 40..37), then digit-source controls, then post
controls; generated counts are printed alongside admitted counts
and truncated is printed per source. If truncated > 0 every union
figure is a lower bound and closure scope is void (D2); per-family
generated counts remain exact. Admission never drops a real object
before a control object.
"""
import contextlib
import importlib.util
import io
import os
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 200000
LENGTHS = (37, 38, 39, 40)
DIGIT_SOURCES = ("real", "control_M", "control_G", "control_N",
                 "control_shuffled")
POST_SOURCES = ("real", "post_control_shuffled",
                "post_control_word_shuffled")
# seat-215 source label -> this script's label (real is shared;
# its controls are pool shuffles, not digit-source controls).
POST_LABEL = {"real": "real",
              "control_shuffled": "post_control_shuffled",
              "control_word_shuffled": "post_control_word_shuffled"}
FAMILIES = ("grey_exact", "grey_prefix", "scan", "mirror",
            "post_text", "token_frame")
# Novel-contribution order: agent-220 family prior
# grey > post-text/token-frame > scan > mirror, exact before prefix.
NOVEL_ORDER = ("grey_exact", "grey_prefix", "post_text",
               "token_frame", "scan", "mirror")
INDEPENDENCE = {"grey_exact": "capture", "grey_prefix": "capture",
                "scan": "capture", "mirror": "mirror",
                "post_text": "post", "token_frame": "post"}
TOKEN_LITERAL = "9vw04"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B58_SET = frozenset(B58)

GROUPS = (
    ("cross", tuple(range(101, 121)), "_cross.py"),
    ("scan", tuple(range(121, 130)), "_scan.py"),
    ("mask", (131, 132, 133, 134, 135, 136, 139), "_mask.py"),
)
SCAN_SEATS = tuple(range(121, 130))

# Measured anchors (batch-22 README; seat 196/219). Printed counts
# come first; assertions at the end turn CI red on drift.
R0_ANCHOR_REAL = (1586, 169)
R0_ANCHOR_CONTROL_F = {"control_M": 202, "control_G": 254,
                       "control_N": 267, "control_shuffled": 228}


def is_clean(s):
    return all(c in B58_SET for c in s)


def load_module(filename, name):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ungated_placements(length):
    """Agent-220 section 3: p = 2..45-L (empty above L=43)."""
    return tuple(range(2, 46 - length))


# --- Capture of declaring seats (seat 196/211 stub, with lanes) ---

class Capture:
    """Harness stub: records offered strings, checks nothing."""

    def __init__(self):
        self.offers = []          # (family, string, lanes tuple)
        self.scalar_offers = 0
        self.seen = set()
        self.stats = OrderedDict()

    def check_string(self, s, family, lanes=("sha256",)):
        self.offers.append((family, s, tuple(lanes)))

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
    """Replacement harness class; the instance is the capture."""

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


def maximal_bases(strings):
    """Seat 213: length >= 29 strings not a strict prefix of another."""
    pool = [s for s in strings if len(s) >= 29]
    ordered = sorted(pool)
    subsumed = set()
    for idx, s in enumerate(ordered[:-1]):
        nxt = ordered[idx + 1]
        if len(nxt) > len(s) and nxt.startswith(s):
            subsumed.add(s)
    return [s for s in pool if s not in subsumed]


# --- Family construction -------------------------------------------
# cells[(family, source, length)] = [gross, gross_clean, OrderedDict]
# distinct fragments in first-seen order. Gross is family-defined
# in the module docstring; distinct/F_clean are exact per cell.

def new_cells():
    return {}


def offer(cells, family, source, length, s, gross=1):
    assert len(s) == length, "census object length"
    key = (family, source, length)
    cell = cells.get(key)
    if cell is None:
        cell = [0, 0, OrderedDict()]
        cells[key] = cell
    cell[0] += gross
    if is_clean(s):
        cell[1] += gross
    cell[2][s] = None


def build_capture_families(cells):
    """grey_exact, grey_prefix, scan from one capture pass."""
    scalar_offers = 0
    unknown = Counter()
    for group, seats, suffix in GROUPS:
        for seat in seats:
            capture = capture_seat("check_{}{}".format(seat, suffix))
            scalar_offers += capture.scalar_offers
            per_source = dict((src, OrderedDict())
                              for src in DIGIT_SOURCES)
            scan_extracts = dict((src, OrderedDict())
                                 for src in DIGIT_SOURCES)
            for family, s, lanes in capture.offers:
                if family not in DIGIT_SOURCES:
                    unknown[family] += 1
                    continue
                if len(s) in LENGTHS:
                    offer(cells, "grey_exact", family, len(s), s)
                per_source[family][s] = None
                if seat in SCAN_SEATS:
                    literal_frame = (
                        len(s) == 36 and s[6:11] == TOKEN_LITERAL
                        and s[31:36] == TOKEN_LITERAL)
                    if not (literal_frame and lanes == ("sha256",)):
                        scan_extracts[family][s] = None
            for source in DIGIT_SOURCES:
                # Seat 211 tier B: prefixes of per-seat distinct
                # captured strings of length 36..64.
                for s in per_source[source]:
                    if 36 <= len(s) <= 64:
                        for length in LENGTHS:
                            if length < len(s):
                                offer(cells, "grey_prefix", source,
                                      length, s[:length])
                # Seat 213: maximal-base prefixes, scan seats only.
                if seat in SCAN_SEATS:
                    for base in maximal_bases(scan_extracts[source]):
                        for length in LENGTHS:
                            if length <= len(base):
                                offer(cells, "scan", source, length,
                                      base[:length])
            print("capture group={} seat={} offers={} "
                  "scalar_offers_ignored={}".format(
                      group, seat, len(capture.offers),
                      capture.scalar_offers))
    for family in sorted(unknown):
        print("unknown_family family={} offers={}".format(
            family, unknown[family]))
    return scalar_offers


def build_mirror(cells):
    """Seat 214 derivation via its own functions, L37-40 prefixes."""
    c214 = load_module("check_214_census.py", "seat_214_census")
    pair_rows, char_rows = c214.load_grid()
    flat_pairs0 = c214.flatten(pair_rows)
    readings = {}
    for name in c214.TRANSFORMS:
        readings[name] = (
            c214.flatten(c214.transform(pair_rows, name)),
            c214.flatten(c214.transform(char_rows, name)))
    for source in DIGIT_SOURCES:
        digits = c214.source_digits(flat_pairs0, source)
        for name in c214.TRANSFORMS:
            flat_pairs, flat_chars = readings[name]
            for _grid, _method, stream in c214.streams_for(
                    flat_pairs, flat_chars, digits):
                for shaping in c214.SHAPINGS:
                    shaped = c214.shape(stream, shaping)
                    assert len(shaped) == 40, "mirror stream length"
                    for length in LENGTHS:
                        offer(cells, "mirror", source, length,
                              shaped[:length])
    for source in DIGIT_SOURCES:
        for length in LENGTHS:
            gross = cells[("mirror", source, length)][0]
            assert gross == 252, "mirror gross accounting"


def build_post(cells):
    """Seat 215 families via its own pools/transform, L37-40."""
    c215 = load_module("check_215_census.py", "seat_215_census")
    pools = c215.build_pools()
    starts = c215.word_starts(c215.WORDS)
    assert len(starts) == 54, "word-boundary start count"
    for length in LENGTHS:
        for variant in ("identity", "lower_0o"):
            for src215, pool in pools.items():
                source = POST_LABEL[src215]
                for offset in range(len(pool) - length + 1):
                    window = pool[offset:offset + length]
                    offer(cells, "post_text", source, length,
                          c215.transform(variant, window))
        middle_len = length - 16
        for src215, pool in pools.items():
            source = POST_LABEL[src215]
            for start in starts:
                middle = pool[start:start + middle_len]
                assert len(middle) == middle_len, "middle available"
                frame = (middle[:6] + c215.TOKEN_REPAIRED + middle
                         + c215.TOKEN_REPAIRED)
                offer(cells, "token_frame", source, length, frame)
    for source in POST_SOURCES:
        for length in LENGTHS:
            assert cells[("post_text", source, length)][0] == \
                2 * (268 - length), "post_text gross accounting"
            assert cells[("token_frame", source, length)][0] == 54, \
                "token_frame gross accounting"


def build_r0():
    """R0 distinct/clean sets per digit source via seat 219."""
    c219 = load_module("check_219_dedupe.py", "seat_219_dedupe")
    subsources, _e2, _scalar = c219.build_subsources()
    distinct = dict((src, set()) for src in DIGIT_SOURCES)
    for sub in subsources:
        for source in DIGIT_SOURCES:
            distinct[source].update(sub.offers[source])
    clean = dict((src, set(s for s in distinct[src] if is_clean(s)))
                 for src in DIGIT_SOURCES)
    return distinct, clean


# --- Subsumption accounting ----------------------------------------

def containment(long_clean, short_clean, short_len):
    """Substring containment of short fragments inside long ones.

    Returns (pairs, pairs_by_offset, long_involved, short_involved,
    offsets_per_long) where pairs counts (long, offset) with the
    substring at that offset in short_clean. Counts only; the
    offset map is internal bookkeeping, never printed per fragment.
    """
    pairs_by_offset = Counter()
    short_involved = set()
    offsets_per_long = {}
    for s in long_clean:
        hits = []
        for offset in range(len(s) - short_len + 1):
            sub = s[offset:offset + short_len]
            if sub in short_clean:
                hits.append(offset)
                pairs_by_offset[offset] += 1
                short_involved.add(sub)
        if hits:
            offsets_per_long[s] = hits
    pairs = sum(pairs_by_offset.values())
    return (pairs, pairs_by_offset, len(offsets_per_long),
            len(short_involved), offsets_per_long)


def placement_closure(offsets_per_long, long_len, short_placements):
    """(fragment, ungated placement) pairs a shorter null closes.

    A null on the shorter fragment at every placement in
    short_placements closes the longer at p_long iff p_long+d is a
    searched shorter placement for some containment offset d.
    Returns (total_pairs, closed_pairs, fully, partially, untouched)
    over all long fragments supplied via the caller: total_pairs is
    computed by the caller from F_unique; here only involved
    fragments are classified.
    """
    placements = ungated_placements(long_len)
    short_set = set(short_placements)
    closed = 0
    fully = 0
    partially = 0
    for offsets in offsets_per_long.values():
        n_closed = sum(
            1 for p in placements
            if any(p + d in short_set for d in offsets))
        closed += n_closed
        if n_closed == len(placements):
            fully += 1
        elif n_closed > 0:
            partially += 1
    return closed, fully, partially


def multiplicity_hist(values, top):
    """Buckets 1..top for distinct-fragment family/group counts."""
    buckets = [0] * top
    for value in values:
        assert 1 <= value <= top, "multiplicity range"
        buckets[value - 1] += 1
    return buckets


def self_test():
    # Synthetic strings only; no census object is touched here.
    assert len(B58) == 58 and len(B58_SET) == 58, "base58 size"
    assert is_clean("1" * 40) and not is_clean("0" * 40), "clean"
    assert ungated_placements(37) == (2, 3, 4, 5, 6, 7, 8), "p37"
    assert ungated_placements(40) == (2, 3, 4, 5), "p40"
    short = {"abc", "bcd"}
    pairs, by_off, n_long, n_short, offs = containment(
        {"xabcd", "zzzzz"}, short, 3)
    assert pairs == 2 and by_off[1] == 1 and by_off[2] == 1, \
        "containment pairs"
    assert n_long == 1 and n_short == 2, "containment involved"
    # L40-style geometry on synthetic lengths: long_len 40, offset 4,
    # shorter searched at p=2..9 closes p_long in 2..5 with p+4<=9,
    # i.e. all four ungated placements.
    closed, fully, partially = placement_closure(
        {"synthetic": [4]}, 40, range(2, 10))
    assert (closed, fully, partially) == (4, 1, 0), "closure full"
    closed, fully, partially = placement_closure(
        {"synthetic": [0]}, 37, range(2, 10))
    assert (closed, fully, partially) == (7, 1, 0), "closure p37"
    assert multiplicity_hist([1, 2, 2, 6], 6) == [1, 2, 0, 0, 0, 1], \
        "multiplicity buckets"
    assert maximal_bases(["a" * 36, "a" * 40, "b" * 29]) == \
        ["a" * 40, "b" * 29], "maximal bases synthetic"
    print("self_test=ok")


def main():
    self_test()
    cells = new_cells()
    scalar_offers = build_capture_families(cells)
    build_mirror(cells)
    build_post(cells)
    r0_distinct, r0_clean = build_r0()

    def cell(family, source, length):
        return cells.get((family, source, length),
                         [0, 0, OrderedDict()])

    def families_for(source):
        if source in POST_SOURCES[1:]:
            return ("post_text", "token_frame")
        return FAMILIES

    all_sources = DIGIT_SOURCES + POST_SOURCES[1:]

    # Cap admission over distinct (source, fragment) objects:
    # real first (L40..37), then digit controls, then post controls.
    # Family order inside a source/length follows NOVEL_ORDER so a
    # binding cap truncates scan/mirror before grey/post rows.
    admitted = dict((src, set()) for src in all_sources)
    generated = dict((src, set()) for src in all_sources)
    for source in all_sources:
        for family in families_for(source):
            for length in LENGTHS:
                generated[source].update(cell(family, source,
                                              length)[2])
    admitted_total = 0
    for source in all_sources:
        seen = OrderedDict()
        for length in reversed(LENGTHS):
            for family in NOVEL_ORDER:
                if family not in families_for(source):
                    continue
                for s in cell(family, source, length)[2]:
                    seen[s] = None
        assert len(seen) == len(generated[source]), "admission pool"
        for s in seen:
            if admitted_total < CAP:
                admitted[source].add(s)
                admitted_total += 1
    truncated = dict((src, len(generated[src]) - len(admitted[src]))
                     for src in all_sources)
    truncated_total = sum(truncated.values())

    def admitted_clean(family, source, length):
        return set(s for s in cell(family, source, length)[2]
                   if s in admitted[source] and is_clean(s))

    def union_clean(source, length):
        out = set()
        for family in families_for(source):
            out |= admitted_clean(family, source, length)
        return out

    # Per family/source/length: gross vs unique.
    for family in FAMILIES:
        sources = POST_SOURCES if family in ("post_text",
                                             "token_frame") \
            else DIGIT_SOURCES
        for source in sources:
            for length in LENGTHS:
                gross, gross_clean, distinct = cell(family, source,
                                                    length)
                censused = [s for s in distinct
                            if s in admitted[source]]
                f_clean = sum(1 for s in censused if is_clean(s))
                print("family_row family={} source={} length={} "
                      "gross_offers={} gross_clean_offers={} "
                      "distinct_generated={} distinct_censused={} "
                      "F_clean={} duplicate_excess={} "
                      "clean_duplicate_excess={}".format(
                          family, source, length, gross, gross_clean,
                          len(distinct), len(censused), f_clean,
                          gross - len(distinct),
                          gross_clean - sum(
                              1 for s in distinct if is_clean(s))))

    # Union per source/length: F_unique, the pricing count.
    unions = {}
    for source in all_sources:
        for length in LENGTHS:
            clean = union_clean(source, length)
            unions[(source, length)] = clean
            gross = sum(cell(f, source, length)[0]
                        for f in families_for(source))
            gross_clean = sum(cell(f, source, length)[1]
                              for f in families_for(source))
            distinct_union = set()
            for family in families_for(source):
                distinct_union.update(
                    s for s in cell(family, source, length)[2]
                    if s in admitted[source])
            placements = ungated_placements(length)
            print("union source={} length={} gross_offers={} "
                  "gross_clean_offers={} distinct_censused={} "
                  "F_unique={} clean_duplicate_excess_vs_gross={} "
                  "ungated_placements={} fragment_placement_pairs={}"
                  .format(source, length, gross, gross_clean,
                          len(distinct_union), len(clean),
                          gross_clean - len(clean), len(placements),
                          len(clean) * len(placements)))
        total_f = sum(len(unions[(source, length)])
                      for length in LENGTHS)
        print("union_total source={} lengths=37-40 F_unique_sum={} "
              "distinct_generated={} distinct_censused={} "
              "truncated={}".format(source, total_f,
                                    len(generated[source]),
                                    len(admitted[source]),
                                    truncated[source]))

    # Novel F in family-prior order, real, per length; sums asserted
    # against F_unique (admitted objects).
    for length in LENGTHS:
        cumulative = set()
        for family in NOVEL_ORDER:
            clean = admitted_clean(family, "real", length)
            novel = len(clean - cumulative)
            cumulative |= clean
            print("novel length={} family={} F_clean={} "
                  "novel_F={} cumulative_F_unique={}".format(
                      length, family, len(clean), novel,
                      len(cumulative)))
        assert cumulative == unions[("real", length)], \
            "novel sums to F_unique"

    # Pairwise family overlap, real: distinct and F_clean, per
    # length and summed over lengths (lengths are disjoint).
    for kind in ("distinct", "F_clean"):
        for length in LENGTHS:
            sets = []
            for family in FAMILIES:
                if kind == "F_clean":
                    sets.append(admitted_clean(family, "real",
                                               length))
                else:
                    sets.append(set(
                        s for s in cell(family, "real", length)[2]
                        if s in admitted["real"]))
            for family, row_set in zip(FAMILIES, sets):
                values = ",".join(str(len(row_set & other))
                                  for other in sets)
                print("family_matrix kind={} length={} row={} "
                      "values={}".format(kind, length, family,
                                         values))
    print("family_order={}".format(",".join(FAMILIES)))

    # Multiplicity across families and independence groups, real
    # clean union per length (D5: group count is the independence
    # reading; family count alone overstates independence).
    for length in LENGTHS:
        fam_count = Counter()
        group_count = {}
        for family in FAMILIES:
            for s in admitted_clean(family, "real", length):
                fam_count[s] += 1
                group_count.setdefault(s, set()).add(
                    INDEPENDENCE[family])
        assert set(fam_count) == unions[("real", length)], \
            "multiplicity pool is F_unique"
        print("multiplicity length={} F_unique={} "
              "families_1_to_6={} independence_groups_1_to_3={} "
              "multi_family_ge2={} multi_group_ge2={}".format(
                  length, len(fam_count),
                  ",".join(str(v) for v in multiplicity_hist(
                      fam_count.values(), 6)),
                  ",".join(str(v) for v in multiplicity_hist(
                      [len(g) for g in group_count.values()], 3)),
                  sum(1 for v in fam_count.values() if v >= 2),
                  sum(1 for g in group_count.values()
                      if len(g) >= 2)))

    # Real vs control identity overlap (same length), F_clean:
    # attribution context only, never subtracted from F_unique.
    for source in DIGIT_SOURCES[1:] + POST_SOURCES[1:]:
        for length in LENGTHS:
            print("real_control_overlap source={} length={} "
                  "F_unique_control={} overlap_F_clean={}".format(
                      source, length,
                      len(unions[(source, length)]),
                      len(unions[("real", length)]
                          & unions[(source, length)])))

    # Within-R1 subsumption, real clean union: shorter null would
    # close longer placements (D6); longer null closes nothing.
    for short_len in LENGTHS:
        for long_len in LENGTHS:
            if long_len <= short_len:
                continue
            pairs, by_off, n_long, n_short, offs = containment(
                unions[("real", long_len)],
                unions[("real", short_len)], short_len)
            closed, fully, partially = placement_closure(
                offs, long_len, ungated_placements(short_len))
            total_pairs = (len(unions[("real", long_len)])
                           * len(ungated_placements(long_len)))
            print("subsumption_r1 short_length={} long_length={} "
                  "containment_pairs={} pairs_by_offset={} "
                  "prefix_pairs={} long_involved={} "
                  "short_involved={} long_F_unique={} "
                  "placement_pairs_total={} "
                  "placement_pairs_closed_by_shorter_null={} "
                  "placement_pairs_open={} fragments_fully_closed={} "
                  "fragments_partially_closed={} "
                  "fragments_untouched={}".format(
                      short_len, long_len, pairs,
                      ",".join("{}:{}".format(d, by_off[d])
                               for d in sorted(by_off)) or "none",
                      by_off.get(0, 0), n_long, n_short,
                      len(unions[("real", long_len)]), total_pairs,
                      closed, total_pairs - closed, fully, partially,
                      len(unions[("real", long_len)]) - n_long))

    # R1 vs R0 subsumption, real and each digit-source control
    # against its own R0 control set (baseline rate; controls are
    # never searched). Run A searched p=2..9 at L36.
    for source in DIGIT_SOURCES:
        for length in LENGTHS:
            pairs, by_off, n_long, n_short, offs = containment(
                unions[(source, length)], r0_clean[source], 36)
            closed, fully, partially = placement_closure(
                offs, length, range(2, 10))
            total_pairs = (len(unions[(source, length)])
                           * len(ungated_placements(length)))
            print("subsumption_r0 source={} length={} "
                  "F_unique={} r0_F={} containment_pairs={} "
                  "pairs_by_offset={} prefix_pairs={} "
                  "r1_involved={} r0_involved={} "
                  "placement_pairs_total={} "
                  "placement_pairs_closed_by_r0_null={} "
                  "placement_pairs_open={} fragments_fully_closed={} "
                  "fragments_partially_closed={} "
                  "fragments_untouched={}".format(
                      source, length, len(unions[(source, length)]),
                      len(r0_clean[source]), pairs,
                      ",".join("{}:{}".format(d, by_off[d])
                               for d in sorted(by_off)) or "none",
                      by_off.get(0, 0), n_long, n_short, total_pairs,
                      closed, total_pairs - closed, fully, partially,
                      len(unions[(source, length)]) - n_long))
    print("r1_r0_identity_overlap=0_by_length")
    for source in DIGIT_SOURCES:
        print("r0 source={} distinct={} F_clean={}".format(
            source, len(r0_distinct[source]), len(r0_clean[source])))

    print("total census_objects_admitted={} cap={} truncated={} "
          "scalar_offers_ignored={} oracle_checked=0 hits=0".format(
              admitted_total, CAP, truncated_total, scalar_offers))

    # Anchors last: drift turns CI red after counts are printed.
    assert (len(r0_distinct["real"]), len(r0_clean["real"])) == \
        R0_ANCHOR_REAL, "R0 real anchor 1586/169"
    for source, expected in R0_ANCHOR_CONTROL_F.items():
        assert len(r0_clean[source]) == expected, \
            "R0 control anchor {}".format(source)
    print("anchors r0_real=1586/169 r0_controls=ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
