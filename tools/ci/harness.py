"""Reusable CI grind harness for the 9vw04 puzzle (agent 094, batch-10).

One implementation of the machinery every batch-08 seat re-derived by
hand: Jacobian EC, oracle self-test, scalar dedupe, hard cap, and
counts/hits-only reporting. A seat script supplies only deterministic
candidate generators; this module does all checking and all printing.

Output discipline (the whole point):
  * Prints ONLY family names, counters, cap, elapsed time, and the
    self-test verdict. Candidate strings, passphrases, scalars,
    hashes and WIFs are never printed, logged, or put in an exception
    message or assertion.
  * On a hit: counters so far are printed, then a bare line "HIT"
    (no family, no candidate), and run() returns 2. The candidate is
    reproduced privately from the deterministic generation order plus
    the printed counters, never from CI output.
  * An x-match without parity is a relation hit: the candidate is
    the negated key, a complete solve after one negation. It is
    reported the same way with a bare line "RELATION_HIT" and
    run() returns 2; the token, not the exit code, distinguishes it
    from a direct hit. It is never silently counted as checked.
  * Exit codes: 0 = exhausted, hits 0. 2 = hit or relation hit.
    Anything else (an assertion, a generator bug) propagates and
    turns CI red; it is never disguised as a hit or a pass.

Checking: Jacobian double-and-add with an x-only match against the
target (cross-multiplied, no modular inversion per candidate). An
x-match alone also fires for the negated key, so a match is confirmed
against tools/verify.py parity: parity match is a hit, parity
mismatch is a relation hit (negated key = solve), reported as bare
RELATION_HIT with exit 2. That oracle call happens at most once in
practice. Contiguous ranges use incremental mixed addition of G
(one point add per step).

Pure stdlib. Not run locally by its author (workspace law: CI is the
judge); the self-test below is the contract CI enforces before any
candidate is trusted.
"""
import hashlib
import os
import sys
import time
from collections import OrderedDict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import verify  # noqa: E402

P, N, G = verify.P, verify.N, verify.G
TARGET_PUB = verify.TARGET_PUB
TARGET_X = int(TARGET_PUB[2:], 16)

# Batch-08 convention for arbitrary-scalar families. Range scans may
# raise it explicitly (incremental steps are ~300x cheaper than a
# full multiplication; see experiments/batch-10/agent-094.md).
DEFAULT_CAP = 20000

_COUNTERS = ("generated", "invalid", "duplicates", "truncated",
             "checked", "hits", "relation_hits")


class HitFound(Exception):
    """Internal control flow: stop generation the moment a hit lands.

    kind is "hit" (parity match) or "relation" (x-match without
    parity: the negated key). Carries no candidate material.
    """

    def __init__(self, kind):
        assert kind in ("hit", "relation"), "hit kind"
        super().__init__(kind)
        self.kind = kind


# --- Jacobian EC (a=0). Point (X, Y, Z); affine x=X/Z^2, y=Y/Z^3. ---
# Infinity is None. Formulas are the standard explicit ones; note
# mixed-addition Z3 = 2*Z1*H -- seat 079's first version carried an
# extra factor of Z here and failed its self-test in CI, which is
# exactly what the self-test below exists to catch.

def jac_double(pt):
    if pt is None or pt[1] == 0:
        return None
    x, y, z = pt
    a = x * x % P
    b = y * y % P
    c = b * b % P
    d = 2 * ((x + b) * (x + b) - a - c) % P          # 4*x*y^2
    e = 3 * a % P
    f = e * e % P
    x3 = (f - 2 * d) % P
    y3 = (e * (d - x3) - 8 * c) % P
    z3 = 2 * y * z % P
    return (x3, y3, z3)


def jac_add(p1, p2):
    """General Jacobian + Jacobian."""
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    z1z1 = z1 * z1 % P
    z2z2 = z2 * z2 % P
    u1 = x1 * z2z2 % P
    u2 = x2 * z1z1 % P
    s1 = y1 * z2 % P * z2z2 % P
    s2 = y2 * z1 % P * z1z1 % P
    h = (u2 - u1) % P
    if h == 0:
        return jac_double(p1) if s1 == s2 else None
    i = 4 * h * h % P
    j = h * i % P
    r = 2 * (s2 - s1) % P
    v = u1 * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * s1 * j) % P
    z3 = ((z1 + z2) * (z1 + z2) - z1z1 - z2z2) * h % P
    return (x3, y3, z3)


def jac_add_g(pt):
    """Mixed addition: Jacobian point + affine generator G."""
    if pt is None:
        return (G[0], G[1], 1)
    x, y, z = pt
    zz = z * z % P
    u2 = G[0] * zz % P
    s2 = G[1] * z % P * zz % P
    h = (u2 - x) % P
    r = 2 * (s2 - y) % P
    if h == 0:
        return jac_double(pt) if r == 0 else None
    hh = h * h % P
    i = 4 * hh % P
    j = h * i % P
    v = x * i % P
    x3 = (r * r - j - 2 * v) % P
    y3 = (r * (v - x3) - 2 * y * j) % P
    z3 = 2 * z * h % P
    return (x3, y3, z3)


def jac_mul_g(k):
    """k*G by MSB double-and-add; the addend is always affine G."""
    pt = None
    for bit in bin(k)[2:]:
        pt = jac_double(pt)
        if bit == "1":
            pt = jac_add_g(pt)
    return pt


def _affine(pt):
    x, y, z = pt
    zi = pow(z, P - 2, P)
    zi2 = zi * zi % P
    return (x * zi2 % P, y * zi2 % P * zi % P)


def pubkey_fast(k):
    """Compressed pubkey via Jacobian; for the self-test, not the grind."""
    if not 1 <= k < N:
        raise ValueError("scalar out of range")
    ax, ay = _affine(jac_mul_g(k))
    return ("03" if ay & 1 else "02") + format(ax, "064x")


def x_matches(pt):
    """True iff pt's affine x equals the target x. No inversion."""
    if pt is None:
        return False
    x, _y, z = pt
    return x == TARGET_X * (z * z % P) % P


def classify_point(pt, k, target_x=TARGET_X, target_pub=TARGET_PUB):
    """'hit' | 'relation' | None for point pt = k*G.

    'relation' = x matches, parity does not: k is the negated key.
    Parameterised so the self-test can exercise it against a
    synthetic target, since the real negated key is unknown.
    """
    x, _y, z = pt
    if x != target_x * (z * z % P) % P:
        return None
    return "hit" if verify.pubkey_compressed(k) == target_pub \
        else "relation"


def classify_scalar(k):
    return classify_point(jac_mul_g(k), k)


def is_hit_scalar(k):
    """Deprecated: True only for a direct hit; a relation hit
    (negated key) returns False here. Prefer classify_scalar()."""
    return classify_scalar(k) == "hit"


def self_test():
    """Tie every EC path to the oracle before any candidate is trusted.

    Covers: full multiplication vs oracle (incl. N-1, the negated
    generator), general addition, mixed/incremental addition, the
    x-only match firing for both a point and its negation, and
    classify_point/classify_scalar against a synthetic target
    (generator): hit, relation, and None -- proving the relation
    path fires before any real candidate is trusted. Prints a
    verdict only.
    """
    for k in (1, 2, 3, 5, 0x12345, N - 2, N - 1):
        assert pubkey_fast(k) == verify.pubkey_compressed(k), "mul parity"
    assert _affine(jac_add(jac_mul_g(7), jac_mul_g(11))) == \
        _affine(jac_mul_g(18)), "general add"
    assert jac_add(jac_mul_g(9), jac_mul_g(N - 9)) is None, "add inverse"
    pt = None
    for k in range(1, 51):                    # incremental vs multiply
        pt = jac_add_g(pt)
        assert _affine(pt) == _affine(jac_mul_g(k)), "incremental parity"
    gx, gy = _affine(jac_mul_g(N - 1))        # -G: same x, flipped y
    assert (gx, gy) == (G[0], P - G[1]), "negated generator"
    # Synthetic target = generator: hit / relation / None.
    assert classify_point(jac_mul_g(1), 1, G[0],
                          verify.pubkey_compressed(1)) == "hit", \
        "classify hit"
    assert classify_point(jac_mul_g(N - 1), N - 1, G[0],
                          verify.pubkey_compressed(1)) == "relation", \
        "classify relation"
    assert classify_scalar(2) is None, "classify none"
    print("self_test=ok")


# --- Scalar derivations (string lanes; the string never leaves memory) ---

def literal_wif_scalar(s):
    """Scalar iff s is a valid-shape mainnet WIF, else None.

    Shape-gated before the checksum so junk costs no EC work. Oracle
    errors are swallowed whole: verify.b58decode's message names the
    offending character, and no fragment of a candidate may print.
    """
    if len(s) == 52 and s[0] not in "KL":
        return None
    if len(s) == 51 and s[0] != "5":
        return None
    if len(s) not in (51, 52) or any(c not in verify.B58 for c in s):
        return None
    try:
        return verify.wif_to_priv(s)
    except Exception:
        return None


def derive(s, lane):
    """One named string->scalar lane, or None if it does not apply.

    Lanes: sha256, sha256d, sha1, md5 (brainwallet-style digests, BE),
    utf8be / utf8le (raw bytes as integer), decimal / hex (numeric
    strings only), wif (literal valid WIF only). Range/dedupe/cap
    handling is the harness's job, not the lane's.
    """
    raw = s.encode()
    if lane == "sha256":
        return int.from_bytes(hashlib.sha256(raw).digest(), "big")
    if lane == "sha256d":
        return int.from_bytes(
            hashlib.sha256(hashlib.sha256(raw).digest()).digest(), "big")
    if lane == "sha1":
        return int.from_bytes(hashlib.sha1(raw).digest(), "big")
    if lane == "md5":
        return int.from_bytes(hashlib.md5(raw).digest(), "big")
    if lane == "utf8be":
        return int.from_bytes(raw, "big")
    if lane == "utf8le":
        return int.from_bytes(raw, "little")
    if lane == "decimal":
        return int(s) if s.isdigit() else None
    if lane == "hex":
        if s and all(c in "0123456789abcdefABCDEF" for c in s):
            return int(s, 16)
        return None
    if lane == "wif":
        return literal_wif_scalar(s)
    raise ValueError("unknown lane")           # lane name is ours, safe


# --- The grind ------------------------------------------------------------

class Harness:
    """Dedupe + cap + counters around the EC check.

    cap bounds total EC checks across all families (duplicates and
    invalid scalars do not consume it). Generation order is the
    caller's insertion order and must be deterministic -- no set or
    dict iteration over candidates -- so a hit is reproducible from
    the printed counters alone.
    """

    def __init__(self, cap=DEFAULT_CAP):
        assert cap > 0, "cap must be positive"
        self.cap = cap
        self.stats = OrderedDict()            # family -> counter dict
        self.seen = set()                     # deduped scalars checked
        self.checked_total = 0
        self.hit = False
        self._started = None

    def _family(self, name):
        return self.stats.setdefault(
            name, dict.fromkeys(_COUNTERS, 0))

    def _offer(self, scalar, family):
        """Account for one offered scalar; return it iff it must be
        EC-checked now, else None. Raises HitFound via _record_hit."""
        st = self._family(family)
        st["generated"] += 1
        if not isinstance(scalar, int) or isinstance(scalar, bool) \
                or not 1 <= scalar < N:
            st["invalid"] += 1
            return None
        if scalar in self.seen:
            st["duplicates"] += 1
            return None
        if self.checked_total >= self.cap:
            # Not added to seen: a repeat offer past the cap counts as
            # truncated again, so truncation is never under-reported.
            st["truncated"] += 1
            return None
        self.seen.add(scalar)
        self.checked_total += 1
        st["checked"] += 1
        return scalar

    def _record_hit(self, family, kind):
        counter = "hits" if kind == "hit" else "relation_hits"
        self._family(family)[counter] += 1
        self.hit = True
        raise HitFound(kind)

    def check_scalar(self, scalar, family):
        """Offer one scalar. Raises HitFound on a hit/relation hit."""
        k = self._offer(scalar, family)
        if k is not None:
            kind = classify_scalar(k)
            if kind is not None:
                self._record_hit(family, kind)

    def check_scalars(self, scalars, family):
        for scalar in scalars:
            self.check_scalar(scalar, family)

    def check_string(self, s, family, lanes=("sha256",)):
        """Offer a string through each named lane (see derive()).

        A lane that does not apply (None) is not counted at all; the
        family counters therefore count scalars offered, per lane.
        """
        for lane in lanes:
            scalar = derive(s, lane)
            if scalar is not None:
                self.check_scalar(scalar, family)

    def check_strings(self, strings, family, lanes=("sha256",)):
        for s in strings:
            self.check_string(s, family, lanes)

    def scan_range(self, lo, hi, family, dedupe=True):
        """Check every scalar in [lo, hi] by incremental addition.

        One mixed add per step instead of a full multiplication.
        With dedupe=True (default) the range shares the global seen
        set and cap accounting; pass dedupe=False only for a range
        the caller guarantees is disjoint from everything else, to
        avoid storing up to millions of ints -- counters and the cap
        still apply either way.
        """
        assert 1 <= lo <= hi < N, "range out of bounds"
        pt = jac_mul_g(lo - 1) if lo > 1 else None
        for k in range(lo, hi + 1):
            pt = jac_add_g(pt)
            if dedupe:
                if self._offer(k, family) is None:
                    continue
            else:
                st = self._family(family)
                st["generated"] += 1
                if self.checked_total >= self.cap:
                    st["truncated"] += 1
                    continue
                self.checked_total += 1
                st["checked"] += 1
            kind = classify_point(pt, k)
            if kind is not None:
                self._record_hit(family, kind)

    def report(self):
        """Counters only: per family, then total with cap and timing.

        Elapsed/rate are printed so future batches record the seat
        timings batch-08 lacked (its CI printed none).
        """
        total = dict.fromkeys(_COUNTERS, 0)
        for name, st in self.stats.items():
            print("family={} generated={} invalid={} duplicates={} "
                  "truncated={} checked={} hits={} "
                  "relation_hits={}".format(
                      name, st["generated"], st["invalid"],
                      st["duplicates"], st["truncated"], st["checked"],
                      st["hits"], st["relation_hits"]))
            for key in _COUNTERS:
                total[key] += st[key]
        elapsed = time.monotonic() - self._started \
            if self._started is not None else 0.0
        rate = total["checked"] / elapsed if elapsed > 0 else 0.0
        print("total generated={} invalid={} duplicates={} truncated={} "
              "checked={} hits={} relation_hits={} cap={} "
              "elapsed_s={:.3f} checks_per_s={:.1f}".format(
                  total["generated"], total["invalid"],
                  total["duplicates"], total["truncated"],
                  total["checked"], total["hits"],
                  total["relation_hits"], self.cap, elapsed, rate))

    def run(self, families):
        """Self-test, grind each family, report. Return 0 or 2.

        families: ordered mapping name -> callable(harness) or
        iterable of scalars. A callable typically drives
        check_string/check_scalars/scan_range with its own generator.
        """
        self_test()
        self._started = time.monotonic()
        try:
            for name, source in families.items():
                self._family(name)            # report even if empty
                if callable(source):
                    source(self)
                else:
                    self.check_scalars(source, name)
        except HitFound as e:
            self.report()
            print("HIT" if e.kind == "hit" else "RELATION_HIT")
            return 2
        self.report()
        return 0
