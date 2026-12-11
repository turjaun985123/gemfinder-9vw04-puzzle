"""Seat 172, batch 18, Round 2: SQUFOF / factorisation census +
Shanks class-group reading audit (counts/factors of PUBLIC integers
only; no candidates, no keys, no oracle checks).

Pre-registration: agents/ROSTER2.md batch 18, agent 172; audit in
experiments/batch-18/agent-172.md. Context: grey digits
10219675314392290314, 170/200 seats done, hits 0. Agent 091 row 26
already ranks "alternative Shanks (Tonelli/SQUFOF/class group)" dead
because the author disambiguated Shanks as baby-step giant-step
himself (2025-01-13). This seat does not re-litigate that; it asks
the narrower empirical question the roster assigns: is there any
grid-derived integer whose factorisation is (a) singled out by a
hint/object, (b) feasible by SQUFOF-class methods, and (c) shaped
like a class-group computation (discriminant / reduced binary
quadratic forms)?

OBJECTS (all public, deterministic from data/grid.txt +
data/puzzle.json):
  grey      full 20-digit grey number, its reverse, two 10-digit
            halves, five 4-digit and ten 2-digit chunks
  controls  M/G/N 20-digit pair-digit numbers (same construction)
  token     9, 4, 904, token 9vw04 read base36, mask numbers
            6/5/20/36/52, prize sats and the two UTXO amounts
  grid      digit stream (525 digits, reading order) in
            non-overlapping 10- and 20-digit chunks, 21 row digit
            numbers (25 digits), 25 column digit numbers
            (21 digits), whole 525-digit stream and its reverse
  chain     pubkey x, compressed-pubkey integer, HASH160 integer
            decoded from the bech32 address, secp256k1 field prime
            p and group order n

METHOD, hard global cap CAP=20000 counted ops (one op = one trial
prime tested, one Miller-Rabin base, one SQUFOF iteration, or one Pollard
rho Floyd step incl. its gcd; built-in pow/isqrt are the unit):
  1. trial division by all primes <= 251
  2. Miller-Rabin, first 7 prime bases (deterministic far beyond
     every chunk size here; probable-prime label for >256-bit)
  3. SQUFOF (Shanks) on composite residuals of <= 80 bits,
     smallest first, <= 200 iterations/number, global <= 2500 ops;
     a returned factor is accepted only if it verifiably divides
  4. Pollard rho on remaining composite residuals of <= 90 bits,
     smallest first, <= 400 Floyd steps/number, until cap
Residuals above the bit ceilings (pubkey x, HASH160, whole stream)
get trial division + Miller-Rabin only: SQUFOF/rho on 160-525-digit
integers is not a bounded computation and no hint asks for it.

Output: per-family census (prime / fully factored / partial /
unresolved composite), factors of the named small public integers,
ops used per phase. No candidate scalars are formed from factors.
"""
import json
import math
import os
import sys
from collections import Counter, OrderedDict

CAP = 20000
SQUFOF_GLOBAL = 2500
SQUFOF_PER = 200
SQUFOF_MAX_BITS = 80
RHO_PER = 400
RHO_MAX_BITS = 90
TRIAL_LIMIT = 251
MR_BASES = [2, 3, 5, 7, 11, 13, 17]
GREY_DIGITS = "10219675314392290314"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..")


class Budget:
    def __init__(self, cap):
        self.cap = cap
        self.used = 0
        self.by_phase = Counter()

    def spend(self, phase, n=1):
        if self.used + n > self.cap:
            return False
        self.used += n
        self.by_phase[phase] += n
        return True


def primes_upto(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, ok in enumerate(sieve) if ok]


def is_probable_prime(n, budget):
    if n < 2:
        return False
    for p in MR_BASES:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in MR_BASES:
        if not budget.spend("miller_rabin"):
            return None  # unknown: budget exhausted
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def squfof(n, budget, per_cap):
    """Shanks SQUFOF. Returns a verified nontrivial factor or None.
    Iteration-capped; any candidate factor is checked by division,
    so a failed search can never report a false factor."""
    root = math.isqrt(n)
    if root * root == n:
        return root if 1 < root < n else None
    spent = 0
    for k in (1, 3, 5, 7, 11, 15, 21, 33, 35, 39, 55, 77, 105,
              165, 231, 385, 1155):
        d = k * n
        s = math.isqrt(d)
        if s * s == d:
            continue
        p_prev = s
        q_prev = 1
        q = d - s * s
        if q == 0:
            continue
        square_q = None
        p_at_square = None
        i = 0
        while spent < per_cap:
            if budget.by_phase["squfof"] >= SQUFOF_GLOBAL:
                return None
            if not budget.spend("squfof"):
                return None
            spent += 1
            i += 1
            if q <= 0:
                break
            b = (s + p_prev) // q
            p_new = b * q - p_prev
            q_new = q_prev + b * (p_prev - p_new)
            p_prev, q_prev, q = p_new, q, q_new
            if i % 2 == 0 and q > 0:
                r = math.isqrt(q)
                if r * r == q:
                    square_q = r
                    p_at_square = p_prev
                    break
        if square_q is None:
            continue
        # Reverse phase: walk back until P repeats.
        r = square_q
        b = (s - p_at_square) // r
        p0 = b * r + p_at_square
        q0 = r
        q1 = (d - p0 * p0) // q0 if q0 else 0
        p_cur = p0
        while spent < per_cap and q1 > 0:
            if budget.by_phase["squfof"] >= SQUFOF_GLOBAL:
                return None
            if not budget.spend("squfof"):
                return None
            spent += 1
            b = (s + p_cur) // q1
            p_new = b * q1 - p_cur
            q_new = q0 + b * (p_cur - p_new)
            if p_new == p_cur:
                f = math.gcd(n, p_cur)
                if 1 < f < n and n % f == 0:
                    return f
                break
            p_cur, q0, q1 = p_new, q1, q_new
    return None


def pollard_rho(n, budget, per_cap):
    """Deterministic Floyd rho, polynomials x^2+c for c=1,2,..."""
    if n % 2 == 0:
        return 2
    spent = 0
    c = 1
    while spent < per_cap:
        x = y = 2
        f = 1
        while f == 1 and spent < per_cap:
            if not budget.spend("pollard_rho"):
                return None
            spent += 1
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            f = math.gcd(abs(x - y), n)
        if 1 < f < n and n % f == 0:
            return f
        c += 1
    return None


def bech32_hash160_int(address):
    charset = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
    data = [charset.index(ch) for ch in address.split("1", 1)[1]]
    payload = data[:-6]  # strip checksum; witness version is first
    assert payload[0] == 0, "witness version 0"
    acc = 0
    bits = 0
    out = []
    for v in payload[1:]:
        acc = (acc << 5) | v
        bits += 5
        while bits >= 8:
            bits -= 8
            out.append((acc >> bits) & 0xFF)
    assert len(out) == 20, "hash160 is 20 bytes"
    return int.from_bytes(bytes(out), "big")


def build_objects():
    with open(os.path.join(ROOT, "data", "grid.txt")) as fh:
        rows = [line.strip() for line in fh if line.strip()]
    with open(os.path.join(ROOT, "data", "puzzle.json")) as fh:
        puzzle = json.load(fh)
    pairs = []  # (letter, digit) reading order
    for row in rows:
        assert len(row) == 50, "row width"
        for i in range(0, 50, 2):
            pairs.append((row[i], row[i + 1]))
    assert len(pairs) == 525
    digit_stream = "".join(d for _, d in pairs)

    def digits_for(letter):
        return "".join(d for ch, d in pairs if ch == letter)

    assert digits_for("O") == GREY_DIGITS, "grey digits pinned"

    fam = OrderedDict()
    grey = GREY_DIGITS
    fam["grey"] = [
        ("grey_full_20d", int(grey)),
        ("grey_reversed_20d", int(grey[::-1])),
        ("grey_half1_10d", int(grey[:10])),
        ("grey_half2_10d", int(grey[10:])),
    ] + [("grey_chunk4_%d" % i, int(grey[i:i + 4]))
         for i in range(0, 20, 4)] \
      + [("grey_chunk2_%d" % i, int(grey[i:i + 2]))
         for i in range(0, 20, 2)]
    fam["controls_MGN"] = [
        ("control_%s_20d" % letter, int(digits_for(letter)))
        for letter in "MGN"
    ]
    fam["token_mask_sats"] = [
        ("token_9", 9),
        ("token_04", 4),
        ("token_904", 904),
        ("token_9vw04_base36", int("9vw04", 36)),
        ("mask_6", 6), ("mask_5", 5), ("mask_20", 20),
        ("mask_36", 36), ("mask_52", 52),
        ("prize_sats", puzzle["prize_sats"]),
    ] + [("utxo_%d" % i, v)
         for i, v in enumerate(puzzle["utxos_sats"])]
    grid = []
    for width in (10, 20):
        for i in range(0, len(digit_stream), width):
            chunk = digit_stream[i:i + width]
            grid.append(("stream_chunk%d_%d" % (width, i // width),
                         int(chunk)))
    for r, row in enumerate(rows):
        grid.append(("row_digits_%d" % r,
                     int("".join(row[i + 1] for i in range(0, 50, 2)))))
    for c in range(25):
        grid.append(("col_digits_%d" % c,
                     int("".join(rows[r][2 * c + 1]
                                 for r in range(21)))))
    grid.append(("stream_full_525d", int(digit_stream)))
    grid.append(("stream_reversed_525d", int(digit_stream[::-1])))
    fam["grid"] = grid
    pubkey = puzzle["compressed_pubkey"]
    fam["chain"] = [
        ("pubkey_x", int(pubkey[2:], 16)),
        ("pubkey_compressed_int", int(pubkey, 16)),
        ("hash160_int", bech32_hash160_int(puzzle["address"])),
        ("secp256k1_p",
         2 ** 256 - 2 ** 32 - 977),
        ("secp256k1_n",
         int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03B"
             "BFD25E8CD0364141", 16)),
    ]
    return fam


def prime_flag(value, budget):
    """True/False/None(unknown). A residual with no prime factor
    <= TRIAL_LIMIT that is <= TRIAL_LIMIT**2 is certainly prime."""
    if value <= 1:
        return False
    if value <= TRIAL_LIMIT * TRIAL_LIMIT:
        return True
    return is_probable_prime(value, budget)


def census(families, budget):
    trial_primes = primes_upto(TRIAL_LIMIT)
    records = []
    for fam_name, objects in families.items():
        for name, value in objects:
            # pending: list of [residual, prime_flag] still to split
            rec = {"family": fam_name, "name": name, "value": value,
                   "factors": [], "pending": []}
            records.append(rec)
            if value < 2:
                continue
            residual = value
            for p in trial_primes:
                if p * p > residual:
                    break
                if not budget.spend("trial_division"):
                    break
                while residual % p == 0:
                    rec["factors"].append(p)
                    residual //= p
                if residual == 1:
                    break
            if residual > 1:
                rec["pending"].append(
                    [residual, prime_flag(residual, budget)])
    # SQUFOF then Pollard rho, smallest composite residuals first.
    # A found factor splits a pending residual; BOTH parts re-enter
    # pending (a composite factor is never counted as factored).
    for fn, max_bits, per_cap in (
            (squfof, SQUFOF_MAX_BITS, SQUFOF_PER),
            (pollard_rho, RHO_MAX_BITS, RHO_PER)):
        queue = sorted(
            (r for r in records
             if any(flag is False and v.bit_length() <= max_bits
                    for v, flag in r["pending"])),
            key=lambda r: min(v.bit_length()
                              for v, flag in r["pending"]
                              if flag is False))
        for rec in queue:
            attempts = 0
            while attempts < 6 and budget.used < CAP:
                targets = [item for item in rec["pending"]
                           if item[1] is False
                           and item[0].bit_length() <= max_bits]
                if not targets:
                    break
                item = min(targets, key=lambda it: it[0])
                attempts += 1
                factor = fn(item[0], budget, per_cap)
                if factor is None:
                    break
                rec["pending"].remove(item)
                for part in (factor, item[0] // factor):
                    if part > 1:
                        rec["pending"].append(
                            [part, prime_flag(part, budget)])
    # Close out: prime pending parts join the factor list.
    for rec in records:
        rec["open"] = [(v, flag) for v, flag in rec["pending"]
                       if flag is not True]
        rec["factors"] = sorted(
            rec["factors"]
            + [v for v, flag in rec["pending"] if flag is True])
    return records


def status_of(rec):
    if rec["value"] < 2:
        return "trivial_lt2"
    if not rec["open"]:
        if len(rec["factors"]) == 1 and rec["factors"][0] == rec["value"]:
            return "prime"
        return "fully_factored"
    if any(flag is None for _, flag in rec["open"]):
        return "unknown_budget"
    return "partial" if rec["factors"] else "unresolved_composite"


def main():
    families = build_objects()
    budget = Budget(CAP)
    records = census(families, budget)
    assert budget.used <= CAP, "op cap"

    print("seat172 SQUFOF/factorisation census (public integers "
          "only, no candidates, no oracle)")
    print("objects=%d cap_ops=%d used_ops=%d by_phase=%s"
          % (len(records), CAP, budget.used,
             dict(sorted(budget.by_phase.items()))))
    for fam_name in families:
        counts = Counter(status_of(r) for r in records
                         if r["family"] == fam_name)
        print("family %s: %s" % (fam_name,
                                 dict(sorted(counts.items()))))
    total = Counter(status_of(r) for r in records)
    print("total: %s" % dict(sorted(total.items())))

    print("named detail (public integers; open = unsplit residual "
          "parts with prime flags):")
    for rec in records:
        if rec["family"] == "grid" and rec["value"].bit_length() > 70:
            continue
        if rec["family"] == "chain":
            print("  %s bits=%d status=%s factors=%s open_bits=%s"
                  % (rec["name"], rec["value"].bit_length(),
                     status_of(rec), rec["factors"],
                     [(v.bit_length(), flag)
                      for v, flag in rec["open"]]))
            continue
        print("  %s value=%d status=%s factors=%s open=%s"
              % (rec["name"], rec["value"], status_of(rec),
                 rec["factors"], rec["open"]))
    chunk_recs = [r for r in records if r["family"] == "grid"]
    with_small = sum(1 for r in chunk_recs if r["factors"])
    print("grid objects with >=1 known prime factor: %d/%d"
          % (with_small, len(chunk_recs)))
    open_parts = [v for r in records for v, _ in r["open"]]
    print("open residual parts: %d, bit lengths min=%s max=%s"
          % (len(open_parts),
             min((v.bit_length() for v in open_parts), default=None),
             max((v.bit_length() for v in open_parts), default=None)))
    print("candidates_checked=0 hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
