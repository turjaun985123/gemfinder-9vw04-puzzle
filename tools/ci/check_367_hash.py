"""Seat 367: complementary hash lanes (228) in tier pricing.

Pure-stdlib arithmetic over COUNTS ONLY. No string, fragment,
candidate, scalar or oracle check exists in this script; it prices
the hash-lane row that sits beside agent-220's fragment tiers and
validates the accounting identities the coordinator applies to
seat 228's printed `declared_lanes` rows.

Accounting (per source/length cell, distinct admitted strings D):
  categories over declared lanes {sha256, sha256d}:
    both_hash = a, sha256-only = b, sha256d-only = c, no_hash = d
    D = a + b + c + d
    n_sha256 = a + b,  n_sha256d = a + c
  complementary (new) checks offered by seat 228:
    new = b + c + 2*d = 2*D - n_sha256 - n_sha256d
        = D - both_hash + no_hash
  The literal-WIF lane is a no-op below 51 chars and `other` lanes
  (sha1/md5/utf8/...) are separate hypotheses: neither subtracts
  from `new`. Hash lanes apply to all D distinct strings; the
  fragment tier prices only the Base58-clean subset F_clean <= D,
  so D - F_clean strings are hash-only coverage. The split of
  `new` between clean and non-clean strings is NOT derivable from
  aggregate declared_lanes rows and is reported as unknown.

Caps (seat 228): census cap 20,000 admitted distinct strings and
direct cap 20,000 EC checks are different units. Admission and
direct offers run real first, length 40..37, then controls, so
truncation bites controls and shorter lengths first. Worst case
new = 2*D: D_real <= 10,000 guarantees the real hash row fits the
direct cap whatever the lane mix; the exact condition is
new_real_total <= 20,000 with census truncated = 0.

Usage: no arguments prints the cap-boundary table. Optional rows
from seat 228's CI output (real source, length 40..37 order):
  check_367_hash.py L:D:n_sha256:n_sha256d:both_hash:no_hash:F_clean:truncated_census [...]
Counts only; rows are validated against the identities above and
priced cumulatively against the direct cap. Not run locally by its
author; CI is the judge, coordinator wires it.
"""

import math
import sys

CAP_CENSUS = 20000
CAP_DIRECT = 20000
LOG2_58 = math.log2(58.0)
LENGTHS = (40, 39, 38, 37)


def new_checks(distinct, n_sha256, n_sha256d, both_hash, no_hash):
    """Complementary checks for one cell, identities asserted."""
    assert distinct >= 0, "distinct count"
    assert 0 <= both_hash <= min(n_sha256, n_sha256d), "both_hash"
    assert n_sha256 <= distinct and n_sha256d <= distinct, "lane counts"
    # Inclusion-exclusion: no_hash = D - |sha256 union sha256d|.
    assert no_hash == distinct - n_sha256 - n_sha256d + both_hash, \
        "no_hash identity"
    new = 2 * distinct - n_sha256 - n_sha256d
    assert new == distinct - both_hash + no_hash, "new identity"
    assert 0 <= new <= 2 * distinct, "new bounds"
    return new


def exponent(count):
    if count <= 0:
        return float("-inf")
    return math.log2(count)


def self_test():
    # Category grid: every (a, b, c, d) small case must satisfy
    # new = b + c + 2*d under both closed forms.
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    distinct = a + b + c + d
                    new = new_checks(distinct, a + b, a + c, a, d)
                    assert new == b + c + 2 * d, "category identity"
    # Cap boundaries quoted in agent-367.
    assert new_checks(20000, 20000, 20000, 20000, 0) == 0
    assert new_checks(20000, 20000, 0, 0, 0) == CAP_DIRECT
    assert new_checks(10000, 0, 0, 0, 10000) == CAP_DIRECT
    assert new_checks(20000, 0, 0, 0, 20000) == 2 * CAP_DIRECT
    assert abs(math.log2(CAP_DIRECT) - 14.288) < 0.001, "cap exponent"
    # Fragment direct-completion measure (agent 220/218) stays far
    # above the whole hash row at every length in scope.
    for length in LENGTHS:
        mu = 256.0 - LOG2_58 * length
        assert mu > math.log2(CAP_DIRECT), "mu above hash cap"
    print("self_test=ok")


def boundary_table():
    rows = (
        ("all_both_hash", 20000, 20000, 20000, 20000, 0),
        ("all_single_lane", 20000, 20000, 0, 0, 0),
        ("all_no_hash_at_cap", 10000, 0, 0, 0, 10000),
        ("all_no_hash_full_census", 20000, 0, 0, 0, 20000),
    )
    for name, distinct, n_sha, n_d, both, no_hash in rows:
        new = new_checks(distinct, n_sha, n_d, both, no_hash)
        print("boundary case={} D={} new_checks={} exponent={:.3f} "
              "direct_cap={} over_cap={}".format(
                  name, distinct, new, exponent(new), CAP_DIRECT,
                  max(0, new - CAP_DIRECT)))
    for length in LENGTHS:
        mu = 256.0 - LOG2_58 * length
        print("length={} fragment_mu={:.3f} hash_checks_per_string_max=2 "
              "hash_row_exponent_max={:.3f}".format(
                  length, mu, math.log2(CAP_DIRECT)))


def price_rows(specs):
    cumulative = 0
    for spec in specs:
        fields = [int(part) for part in spec.split(":")]
        assert len(fields) == 8, "row field count"
        (length, distinct, n_sha, n_d, both, no_hash,
         f_clean, truncated) = fields
        assert length in LENGTHS, "row length"
        assert 0 <= f_clean <= distinct, "F_clean subset of D"
        assert truncated >= 0, "truncated count"
        new = new_checks(distinct, n_sha, n_d, both, no_hash)
        cumulative += new
        complete = 1 if (cumulative <= CAP_DIRECT
                         and truncated == 0) else 0
        print("hash_row length={} D={} F_clean={} hash_only={} "
              "new_checks={} exponent={:.3f} cumulative_new={} "
              "cap_headroom={} truncated_census={} complete={} "
              "new_checks_clean_split=unknown_from_aggregates".format(
                  length, distinct, f_clean, distinct - f_clean, new,
                  exponent(new), cumulative, CAP_DIRECT - cumulative,
                  truncated, complete))
    print("hash_total cumulative_new={} direct_cap={} "
          "exponent={:.3f}".format(cumulative, CAP_DIRECT,
                                    exponent(cumulative)))


def main(argv):
    self_test()
    if argv:
        price_rows(argv)
    else:
        boundary_table()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
