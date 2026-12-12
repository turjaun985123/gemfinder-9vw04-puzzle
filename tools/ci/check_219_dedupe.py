"""Seat 219: fragment dedupe / overlap across census groups.

Counts-only companion to check_196_synth.py. It reconstructs exactly
the same 36-char census objects as seat 196 (tier 1: batch-13 seats
121-129 declared extracts; tier 2: batch-14 canonical repaired mask
frames from seats 131-136/139 middles; tier 3: seat 132 head-rule
and seat 134 placement extensions), reusing seat 196's own capture
stub, middle adapters and frame builders, and measures what seat
196 did not: gross offers vs distinct objects, per-object offer
multiplicity, novel contribution per subsource, and pairwise
overlap matrices (tier x tier per source, source x source, and the
full subsource x subsource matrix for the real source), each for
all distinct objects and for the Base58-clean subset F that sizes
the owner-PC union MITM.

Object identity is the 36-char string itself: at fixed length 36,
distinct Base58 strings are distinct fragment values, so distinct
clean count is exactly the MITM fragment count and duplicate clean
offers add no search measure. Real, control_M, control_G,
control_N and control_shuffled are never merged; cross-source
overlap is reported as a matrix, not pooled.

Scope boundary: this measures overlap only where a common census
object exists. The oracle-scalar overlaps declared in agent 192
(e.g. seat 153 vs 151, seat 155 vs 134, batch 14 vs batches 11-13
canonical frames as hashed candidates) are a different object type
(derived scalars under named lanes) and are not measured here;
Round 1 candidates are likewise not 36-char census objects. No
unique-candidate total for those lanes may be inferred from this
script.

Cap: 20,000 distinct census objects total (real + controls),
admitted in seat 196's pre-declared order (tier, then source, then
subsource, then first-seen generation order); distinct objects
beyond the cap are counted as truncated and printed, and all
distinct/overlap figures are over admitted objects. Counts only:
no candidate string, scalar or key is printed, logged or put in an
assertion message. Oracle-checked: 0. Not run locally by its
author; CI is the judge.
"""
import contextlib
import importlib.util
import io
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = 20000

# Regression anchors measured by seat 196 in CI (batch-20 README):
# real distinct / F_clean per scope. Printed counts come first; the
# assertions at the end turn CI red if reconstruction ever drifts.
ANCHORS = {
    "tier1": (624, 50),
    "tier2": (122, 16),
    "tier12": (746, 66),
    "grand": (1586, 169),
}


def load_module(filename, name):
    path = os.path.join(HERE, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


C196 = load_module("check_196_synth.py", "seat_196_census")
SOURCES = C196.SOURCES
is_clean = C196.is_clean


class Subsource:
    """One declared generator group; per-source offer multiplicities."""

    def __init__(self, tier, seat, label):
        self.tier = tier
        self.seat = seat
        self.label = label
        self.offers = dict((src, Counter()) for src in SOURCES)
        self.dropped = dict((src, 0) for src in SOURCES)


def multiplicity_hist(values):
    """Distinct-object counts by total offers: 1, 2, 3, 4, 5+."""
    buckets = [0, 0, 0, 0, 0]
    for value in values:
        buckets[min(value, 5) - 1] += 1
    return buckets


def build_subsources():
    subsources = []
    e2_offers = dict((src, Counter()) for src in SOURCES)
    scalar_offers_ignored = 0

    # Tier 1: batch-13 seats 121-129, captured exactly as seat 196
    # captures them (own main(), harness replaced by capture stub),
    # but keeping per-object multiplicity seat 196 discarded. The
    # E2 classification is seat 196's rule verbatim: a 36-char
    # string offered only via the sha256 lane with the literal
    # token in both frame slots is a mask frame, not an extract.
    for seat in C196.B13_SEATS:
        module = C196.load_seat("check_{}_scan.py".format(seat))
        original = module.harness.Harness
        module.harness.Harness = C196.CaptureRun
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                rc = module.main()
        finally:
            module.harness.Harness = original
        assert rc == 0, "seat main return code"
        capture = C196.CaptureRun.last_capture
        assert capture is not None, "capture present"
        scalar_offers_ignored += capture.scalar_offers
        sub = Subsource(1, seat, "b13_seat{}".format(seat))
        for family, s, lanes in capture.offers:
            assert family in SOURCES, "declared source family"
            if len(s) != 36:
                continue
            literal_frame = (s[6:11] == C196.TOKEN_LITERAL
                             and s[31:36] == C196.TOKEN_LITERAL)
            if literal_frame and lanes == ("sha256",):
                e2_offers[family][s] += 1
            else:
                sub.offers[family][s] += 1
        subsources.append(sub)

    # Tier 2: batch-14 canonical repaired frames, middles from each
    # seat module's own generator via seat 196's adapters.
    b14_modules = {}
    b14_middles = {}
    for seat in C196.B14_CANONICAL_SEATS:
        module = C196.load_seat("check_{}_mask.py".format(seat))
        b14_modules[seat] = module
        sub = Subsource(2, seat, "b14_seat{}_canonical".format(seat))
        for source in SOURCES:
            middles, digits = C196.MIDDLE_ADAPTERS[seat](module, source)
            kept, dropped = C196.admitted_middles(middles)
            b14_middles[(seat, source)] = (kept, digits)
            sub.dropped[source] = dropped
            for middle in kept:
                sub.offers[source][C196.canonical_frame(middle)] += 1
        subsources.append(sub)

    # Tier 3 extension: seat 132 head-rule repaired frames.
    module132 = b14_modules[132]
    sub = Subsource(3, 132, "b14_seat132_heads_ext")
    for source in SOURCES:
        kept, digits = b14_middles[(132, source)]
        for middle in kept:
            heads = module132.heads_for(digits, middle,
                                        C196.TOKEN_REPAIRED)
            for _head_name, head in heads:
                frame = head + C196.TOKEN_REPAIRED + middle \
                    + C196.TOKEN_REPAIRED
                assert len(frame) == 36, "extension frame length"
                sub.offers[source][frame] += 1
    subsources.append(sub)

    # Tier 3 extension: seat 134 length-36 repaired placements.
    module134 = b14_modules[134]
    sub = Subsource(3, 134, "b14_seat134_placements_ext")
    for source in SOURCES:
        kept, digits = b14_middles[(134, source)]
        digit_text = "".join(str(d) for d in digits)
        for middle in kept:
            for head_len in range(36 - 30 + 1):
                for filler in module134.FILLERS:
                    frame = module134.build_frame(
                        middle, digit_text, 36, head_len, filler,
                        C196.TOKEN_REPAIRED)
                    assert len(frame) == 36, "extension frame length"
                    sub.offers[source][frame] += 1
    subsources.append(sub)

    return subsources, e2_offers, scalar_offers_ignored


def clean_subset(objects):
    return set(s for s in objects if is_clean(s))


def matrix_rows(sets):
    """Pairwise intersection counts; diagonal is each set's size."""
    return [[len(a & b) for b in sets] for a in sets]


def main():
    # Self-test on synthetic counters only.
    assert multiplicity_hist([1, 1, 2, 3, 4, 5, 9]) == [2, 1, 1, 1, 2], \
        "multiplicity buckets"
    assert matrix_rows([{"a", "b"}, {"b", "c"}]) == [[2, 1], [1, 2]], \
        "overlap matrix"
    assert is_clean("1" * 36) and not is_clean("0" * 36), \
        "clean predicate"

    subsources, e2_offers, scalar_offers_ignored = build_subsources()
    print("capture scalar_offers_ignored={}".format(
        scalar_offers_ignored))

    # Cap admission in seat 196's pre-declared order.
    admitted = dict((src, set()) for src in SOURCES)
    truncated = dict((src, set()) for src in SOURCES)
    admitted_total = 0
    for tier in (1, 2, 3):
        for source in SOURCES:
            for sub in subsources:
                if sub.tier != tier:
                    continue
                for s in sub.offers[source]:
                    if s in admitted[source] \
                            or s in truncated[source]:
                        continue
                    if admitted_total < CAP:
                        admitted[source].add(s)
                        admitted_total += 1
                    else:
                        truncated[source].add(s)
    truncated_total = sum(len(truncated[src]) for src in SOURCES)

    # Admitted distinct / clean sets per subsource and source.
    sub_sets = {}
    sub_clean = {}
    for sub in subsources:
        for source in SOURCES:
            objects = set(s for s in sub.offers[source]
                          if s in admitted[source])
            sub_sets[(sub.label, source)] = objects
            sub_clean[(sub.label, source)] = clean_subset(objects)

    def union_sets(tiers, source, clean=False):
        out = set()
        table = sub_clean if clean else sub_sets
        for sub in subsources:
            if sub.tier in tiers:
                out |= table[(sub.label, source)]
        return out

    # Per-subsource gross vs distinct, with novel contribution in
    # declared subsource order within each source.
    cumulative = dict((src, set()) for src in SOURCES)
    cumulative_clean = dict((src, set()) for src in SOURCES)
    novel_totals = dict((src, [0, 0]) for src in SOURCES)
    for sub in subsources:
        for source in SOURCES:
            counter = sub.offers[source]
            objects = sub_sets[(sub.label, source)]
            clean = sub_clean[(sub.label, source)]
            novel = len(objects - cumulative[source])
            novel_clean = len(clean - cumulative_clean[source])
            cumulative[source] |= objects
            cumulative_clean[source] |= clean
            novel_totals[source][0] += novel
            novel_totals[source][1] += novel_clean
            print("subsource={} tier={} seat={} source={} "
                  "offers_gross={} distinct_generated={} "
                  "distinct_admitted={} clean_offers_gross={} "
                  "F_clean_distinct={} dropped_middles={} "
                  "novel_distinct={} novel_F_clean={}".format(
                      sub.label, sub.tier, sub.seat, source,
                      sum(counter.values()), len(counter), len(objects),
                      sum(n for s, n in counter.items() if is_clean(s)),
                      len(clean), sub.dropped[source],
                      novel, novel_clean))

    # Tier unions and tier x tier overlap matrices, per source.
    tier_sets = {}
    for source in SOURCES:
        for tier in (1, 2, 3):
            tier_sets[(tier, source)] = union_sets((tier,), source)
        for scope, tiers in (("tier1", (1,)), ("tier2", (2,)),
                             ("tier3", (3,)), ("tier12", (1, 2)),
                             ("grand", (1, 2, 3))):
            objects = union_sets(tiers, source)
            print("union={} source={} distinct_admitted={} "
                  "F_clean={}".format(scope, source, len(objects),
                                      len(clean_subset(objects))))
        for kind, clean in (("distinct", False), ("F_clean", True)):
            sets = []
            for tier in (1, 2, 3):
                objects = tier_sets[(tier, source)]
                sets.append(clean_subset(objects) if clean else objects)
            for tier, row in zip((1, 2, 3), matrix_rows(sets)):
                print("tier_matrix source={} kind={} row_tier={} "
                      "values={}".format(
                          source, kind, tier,
                          ",".join(str(v) for v in row)))

    # Source x source overlap (real vs controls never pooled; this
    # matrix is the attribution check, not a merged total).
    for scope, tiers in (("tier12", (1, 2)), ("grand", (1, 2, 3))):
        for kind, clean in (("distinct", False), ("F_clean", True)):
            sets = []
            for source in SOURCES:
                objects = union_sets(tiers, source)
                sets.append(clean_subset(objects) if clean else objects)
            for source, row in zip(SOURCES, matrix_rows(sets)):
                print("source_matrix scope={} kind={} row_source={} "
                      "values={}".format(
                          scope, kind, source,
                          ",".join(str(v) for v in row)))
    print("source_order={}".format(",".join(SOURCES)))

    # Full subsource x subsource overlap matrix, real source. The
    # batch-13 rows x batch-14 columns block is the cross-batch
    # fragment overlap; diagonal entries are subsource distinct.
    print("subsource_order={}".format(
        ",".join(sub.label for sub in subsources)))
    for kind, table in (("distinct", sub_sets), ("F_clean", sub_clean)):
        sets = [table[(sub.label, "real")] for sub in subsources]
        for sub, row in zip(subsources, matrix_rows(sets)):
            print("subsource_matrix source=real kind={} row={} "
                  "values={}".format(
                      kind, sub.label,
                      ",".join(str(v) for v in row)))

    # Gross vs distinct over the grand union: total offers per
    # admitted object, summed across subsources within a source.
    for source in SOURCES:
        total_offers = Counter()
        for sub in subsources:
            for s, n in sub.offers[source].items():
                if s in admitted[source]:
                    total_offers[s] += n
        for kind, clean in (("distinct", False), ("F_clean", True)):
            values = [n for s, n in total_offers.items()
                      if not clean or is_clean(s)]
            gross = sum(values)
            distinct = len(values)
            print("gross_vs_distinct scope=grand source={} kind={} "
                  "offers_gross_admitted={} distinct_admitted={} "
                  "duplicate_excess={} multiplicity_1_2_3_4_5plus={}"
                  .format(source, kind, gross, distinct,
                          gross - distinct,
                          ",".join(str(v) for v in
                                   multiplicity_hist(values))))

    # E2 literal frames: excluded from the census by construction;
    # report their size and any string-level overlap with it.
    for source in SOURCES:
        counter = e2_offers[source]
        overlap = len(set(counter) & admitted[source])
        print("e2_literal_frames source={} offers_gross={} "
              "distinct={} F_clean={} overlap_census_distinct={}"
              .format(source, sum(counter.values()), len(counter),
                      len(clean_subset(counter)), overlap))

    print("total census_objects_admitted={} cap={} truncated={} "
          "oracle_checked=0 hits=0".format(admitted_total, CAP,
                                           truncated_total))
    for source in SOURCES:
        grand = union_sets((1, 2, 3), source)
        print("source_total source={} admitted={} truncated={} "
              "F_clean={} novel_distinct_sum={} novel_F_clean_sum={}"
              .format(source, len(admitted[source]),
                      len(truncated[source]),
                      len(clean_subset(grand)),
                      novel_totals[source][0], novel_totals[source][1]))
        assert novel_totals[source][0] == len(grand), \
            "novel contributions sum to grand distinct"
        assert novel_totals[source][1] == len(clean_subset(grand)), \
            "novel clean contributions sum to grand F"

    # Regression anchors from seat 196's measured CI counts. A
    # failure here means reconstruction drifted from seat 196; the
    # printed counts above are the evidence, not a new result.
    measured = {}
    for scope, tiers in (("tier1", (1,)), ("tier2", (2,)),
                         ("tier12", (1, 2)), ("grand", (1, 2, 3))):
        objects = union_sets(tiers, "real")
        measured[scope] = (len(objects), len(clean_subset(objects)))
        assert measured[scope] == ANCHORS[scope], \
            "seat196 anchor {}".format(scope)
    assert truncated_total == 0, "seat196 truncated anchor"
    print("anchors seat196_real=ok truncated=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
