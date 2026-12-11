# Agent 044 — Daniel Shanks' other work: Tonelli–Shanks, Shanks–Mestre, class groups

**Candidates checked: 0. Hits: 0. NOT SOLVED.**

## Hypothesis

The Daniel Shanks hint might point not (only) at baby-step giant-step
(BSGS) but at his other named work: the Tonelli–Shanks algorithm for
modular square roots, the Shanks–Mestre point-counting method, or
baby-step methods in (quadratic-field) class groups / infrastructure.
One of these might be a hidden step in recovering the key for
`bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, e.g. recovering the
pubkey's y-coordinate from its x-coordinate.

## Method

Desk analysis only, against `PUZZLE.md`, `HINTS.md`, `data/puzzle.json`,
and the batch-01..04 README syntheses. No candidates generated, no keys
derived or checked, no code run. Three questions: (1) does Tonelli–Shanks
add anything for secp256k1 point recovery; (2) does Shanks–Mestre add
anything for this curve; (3) is there any class-group object in the
puzzle for a baby-step method to act on.

## Evidence

### The author already disambiguated which Shanks work he means

2025-01-13: "another hit was a imagine of Daniel shanks the creator of
'baby step giant step' and trust me that's very important here." The
hint names BSGS explicitly. Nothing in any of the 26 posts mentions
square roots, quadratic residues, Legendre symbols, discriminants,
binary quadratic forms, class numbers, regulators, or point counting.
Reading other Shanks results into the hint is name-association, and it
has to overcome the author's own gloss. It does not.

### Tonelli–Shanks on secp256k1 collapses to textbook decompression

The field prime is p = 2^256 − 2^32 − 977. Since 2^256 and 2^32 are
0 mod 4 and −977 ≡ 3 (mod 4), p ≡ 3 (mod 4); equivalently
v2(p − 1) = 1. Tonelli–Shanks exists for the general case
p − 1 = 2^s · q with s large; here s = 1, so the algorithm degenerates
to the standard special case: for a quadratic residue α mod p,
sqrt(α) = α^((p+1)/4) mod p, one exponentiation, no loop, no
non-residue search.

Applied to the known compressed pubkey
`039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`:
α = x³ + 7 mod p, β = α^((p+1)/4) mod p, and y is whichever of
β, p − β is odd, because the `03` prefix already encodes odd y. This
is exactly what every secp256k1 library does on decompression. It
yields the full point P — which any BSGS implementation needs as its
target — but it yields zero information beyond what the compressed
pubkey already states: x plus one parity bit is the whole point, and
the parity bit is given. Even in the counterfactual where only x were
known, the sqrt would leave a P vs −P ambiguity (k vs n − k, one bit),
and resolving it still would not touch the discrete logarithm itself.

Crucially, sqrt mod p acts on field elements (coordinates), not on the
scalar. The private key lives mod the group order n, a different
modulus. There is no route from "can take square roots of coordinates"
to "can recover k": given a candidate k you compute k·G directly, and
given P no square-root operation inverts scalar multiplication. The
only way Tonelli–Shanks could matter for the scalar is if the key had
been constructed as a square (or square root) of something
puzzle-derived — no hint, grid feature, or batch-01..04 finding
suggests any squaring step, and batch-04 already established there is
no published reduced range or extra algebraic structure to exploit.
The address is P2WPKH (bech32 v0), not Taproot, so there is not even an
x-only-pubkey convention in play that would make y-recovery a puzzle
step rather than library plumbing.

### Shanks–Mestre: nothing unknown to count

Shanks–Mestre counts points on an elliptic curve over a finite field,
using BSGS-style search for a multiple of a random point inside the
Hasse interval to pin down #E(F_q). For secp256k1, #E = n is a
published, prime group order with cofactor 1 — a fixed public
parameter of Bitcoin, not a puzzle secret. Recomputing it reveals
nothing about this address's scalar. The puzzle also supplies no
alternative curve (no a, b, or field of its own; the grid digits are,
per batch-01, a structured digit stream with no identified algebraic
role) for point counting to be performed on.

### Class-group baby steps: no class group present

Shanks' infrastructure / class-group baby-step methods solve discrete
logs and compute regulators/class numbers in quadratic fields, acting
on reduced binary quadratic forms or ideals for a given discriminant.
The puzzle contains no discriminant, no form, and no quadratic field,
and there is no known map that would transfer a class-group discrete
log into a secp256k1 scalar. The only honest connection is generic:
BSGS works in any abelian group, including both class groups and the
secp256k1 group — but that is the already-named BSGS hint, not an
additional clue. (Same verdict, in passing, for Shanks' square-forms
factorization: p and n are prime, and factoring the pubkey's
x-coordinate as an integer has no relation to the scalar.)

## Candidates / hits

- Candidates checked: 0
- Hits: 0

## Verdict

Dead as an independent clue. Tonelli–Shanks has exactly one role here —
the trivial p ≡ 3 (mod 4) decompression of an already-known compressed
pubkey, a prerequisite subroutine for any BSGS attempt and a source of
zero new bits. Shanks–Mestre and class-group methods have no object to
act on: the curve order is public and no discriminant/form exists in
the puzzle. The author's own words point at BSGS, and the open problem
remains what batch-03/04 left it as: BSGS is only as good as the
interval or candidate structure fed into it, which must come from the
grid/token, not from square roots.

## Next

Close this seat; do not spend further agents on other-Shanks readings.
Reopen only on independent evidence of a squaring/quadratic/class-group
encoding in the grid or posts (none exists in batches 01–04). If a BSGS
seat is implemented, use library point decompression and spend the
effort where the uncertainty actually is: deriving a defensible search
interval or candidate family from the digit stream and the `9vw04`
constraints.
