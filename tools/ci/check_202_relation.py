"""Seat 202, batch 21, Round 3: RELATION_HIT harness fix self-test.

Exercises harness.classify_point / classify_scalar (agent 199
section 2 spec) against synthetic targets only -- the generator and
twice the generator -- covering all three outcomes: "hit" (x and
parity match), "relation" (x matches, parity does not: the negated
scalar), and None (x mismatch). Also exercises the HitFound kind
plumbing and _record_hit counters directly, the deprecated
is_hit_scalar wrapper, and one small-cap Harness.run() over known
non-hit scalars so report() prints relation_hits=0 per family and
in the total.

No real candidate is constructed or checked: every scalar here is
a fixed synthetic value whose classification is known by
construction. Counts only are printed; no scalar, point, pubkey or
candidate material is printed, logged, or put in an assertion
message, and no bare hit token is printed by this script.
Cap: 8 (the Harness.run() family offers 3 scalars). Not run
locally by its author; CI is the judge.
"""
import os
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness  # noqa: E402

CAP = 8


def synthetic_cases():
    """(scalar, target_x, target_pub, expected) with known outcomes.

    Target 1 is the generator: scalar 1 hits, its negation is a
    relation, scalar 2 misses. Target 2 is twice the generator:
    scalar 2 hits, its negation is a relation, scalar 1 misses.
    """
    n = harness.N
    gx = harness.G[0]
    g_pub = harness.verify.pubkey_compressed(1)
    two_x = harness._affine(harness.jac_mul_g(2))[0]
    two_pub = harness.verify.pubkey_compressed(2)
    return (
        (1, gx, g_pub, "hit"),
        (n - 1, gx, g_pub, "relation"),
        (2, gx, g_pub, None),
        (2, two_x, two_pub, "hit"),
        (n - 2, two_x, two_pub, "relation"),
        (1, two_x, two_pub, None),
    )


def main():
    harness.self_test()

    cases = synthetic_cases()
    assert len(cases) <= CAP, "synthetic case count within cap"
    tally = OrderedDict((("hit", 0), ("relation", 0), ("none", 0)))
    for scalar, target_x, target_pub, expected in cases:
        kind = harness.classify_point(
            harness.jac_mul_g(scalar), scalar, target_x, target_pub)
        assert kind == expected, "synthetic classification"
        tally[kind if kind is not None else "none"] += 1
    assert tally["hit"] == 2, "synthetic hit count"
    assert tally["relation"] == 2, "synthetic relation count"
    assert tally["none"] == 2, "synthetic none count"
    print("classify_point synthetic_cases={} hit={} relation={} "
          "none={}".format(len(cases), tally["hit"],
                           tally["relation"], tally["none"]))

    # Real-target classification of a known non-hit scalar, and the
    # deprecated wrapper agreeing with it.
    assert harness.classify_scalar(2) is None, "classify_scalar none"
    assert harness.is_hit_scalar(2) is False, "is_hit_scalar wrapper"
    print("classify_scalar known_none=1 is_hit_scalar_false=1")

    # HitFound carries its kind; an unknown kind is rejected.
    for kind in ("hit", "relation"):
        assert harness.HitFound(kind).kind == kind, "HitFound kind"
    try:
        harness.HitFound("other")
    except AssertionError:
        pass
    else:
        raise AssertionError("HitFound invalid kind accepted")
    print("hitfound_kinds=2 invalid_kind_rejected=1")

    # _record_hit increments the counter matching the kind and
    # raises HitFound carrying that kind (synthetic families only;
    # no token is printed here).
    probe = harness.Harness(cap=CAP)
    for kind, counter in (("hit", "hits"),
                          ("relation", "relation_hits")):
        try:
            probe._record_hit("synthetic_" + kind, kind)
        except harness.HitFound as exc:
            assert exc.kind == kind, "recorded kind"
        else:
            raise AssertionError("record_hit did not raise")
        assert probe.stats["synthetic_" + kind][counter] == 1, \
            "recorded counter"
        assert probe.hit is True, "recorded hit flag"
    print("record_hit hit_counter=1 relation_counter=1")

    # Small-cap end-to-end run over known non-hit scalars: report()
    # must print relation_hits per family and in the total, rc 0.
    families = OrderedDict()
    families["synthetic_none"] = (2, 3, 4)
    rc = harness.Harness(cap=CAP).run(families)
    assert rc == 0, "synthetic run return code"
    print("total synthetic_checked=3 cap={} hits=0 "
          "relation_hits=0".format(CAP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
