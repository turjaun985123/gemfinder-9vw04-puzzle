"""Seat 266 (batch 27): close-call claims audit, CI only.

Pre-registered in experiments/batch-27/agent-266.md BEFORE any CI run.
Question: do the author's closeness claims carry operational content
(an operation, parameter, endpoint, pool, or order -- agent-260 S5
signal definition), or are they content-free encouragement?

Slice: the 5 closeness rows of HINTS.md vs all other hint rows.
Metric: row contains >=1 term from the frozen operational lexicon
below (declared in the seat file; not fitted to the outcome).
Control: exact label-permutation (hypergeometric) tail -- if the
closeness label were exchangeable with other rows, how often would
<= observed closeness rows be operational? No sampling, no seed.

Oracle candidates checked: 0 (cap 20000 not approached; no candidate
is constructed). Prints counts only. Exit 0 = audit ran as declared.
"""
import math
import os
import re
from datetime import date

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")

# Frozen closeness phrases (exact, from HINTS.md wording).
CLOSE_PHRASES = ("he's close", "really close", "leeway",
                 "headway", "so so close")
# Frozen operational lexicon: operation / parameter / pool / order
# vocabulary. Declared in agent-266.md; changing it voids the audit.
OPERATIONAL = ("rainbow", "table", "shanks", "baby step",
               "giant step", "mirror", "skip", "interval", "grey",
               "gray", "map", "shift", "wif", "spelling",
               "private key", "9vw04", "zero", "bingo")


def hint_rows():
    rows = []
    with open(os.path.join(ROOT, "HINTS.md"), encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"\|\s*(\d{4})-(\d{2})-(\d{2})\s*\|(.*)\|\s*$",
                         line.strip())
            if m:
                y, mo, d, text = m.groups()
                rows.append((date(int(y), int(mo), int(d)),
                             text.strip().lower()))
    return rows


def main():
    rows = hint_rows()
    assert len(rows) >= 20, "hint table parse"
    close = [(d, t) for d, t in rows
             if any(p in t for p in CLOSE_PHRASES)]
    other = [(d, t) for d, t in rows
             if not any(p in t for p in CLOSE_PHRASES)]
    # Each frozen phrase must match exactly one row: no double-count,
    # no silent miss if HINTS.md wording drifts.
    for phrase in CLOSE_PHRASES:
        n = sum(1 for _, t in rows if phrase in t)
        assert n == 1, "phrase count drift"
    assert len(close) == 5, "close row count"
    assert len(close) + len(other) == len(rows), "partition"

    def operational(text):
        return any(term in text for term in OPERATIONAL)

    close_op = sum(1 for _, t in close if operational(t))
    other_op = sum(1 for _, t in other if operational(t))
    total_op = close_op + other_op
    n, k = len(rows), len(close)

    # Exact hypergeometric tail P(X <= close_op): draw k labelled
    # rows from n with total_op operational, labels exchangeable.
    denom = math.comb(n, k)
    numer = sum(math.comb(total_op, x)
                * math.comb(n - total_op, k - x)
                for x in range(0, close_op + 1)
                if x <= total_op and k - x <= n - total_op)
    p_le = numer / denom
    expected = k * total_op / n

    close_sorted = sorted(d for d, _ in close)
    span_days = (close_sorted[-1] - close_sorted[0]).days
    burst = sum(1 for d in close_sorted
                if (close_sorted[-1] - d).days <= 31)

    print("rows={} close_rows={} other_rows={}".format(
        n, len(close), len(other)))
    print("operational close={}/{} other={}/{}".format(
        close_op, len(close), other_op, len(other)))
    print("expected_close_operational={:.3f} "
          "perm_p_le={:.4f}".format(expected, p_le))
    print("close_span_days={} close_in_final_31d={}".format(
        span_days, burst))
    print("candidates_checked=0 hits=0 relation_hits=0 cap=20000")
    print("audit=ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
