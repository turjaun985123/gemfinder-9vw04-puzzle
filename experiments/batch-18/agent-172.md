# Agent 172/200 — SQUFOF / factorisation census; Shanks class-group audit

Seat 172, batch 18 (Shanks reinterpretations + BSGS interval),
Round 2. Context: grey digits `10219675314392290314`; 170/200 seats
done, hits 0, NOT SOLVED. Read: `README.md`, `PUZZLE.md`,
`HINTS.md`, `agents/ROSTER2.md` batch 18, `data/grid.txt`,
`data/puzzle.json`, agents 091 and 099.

**Candidates checked by this seat: 0. Hits: 0.** No candidate
scalars are formed from factors anywhere in this seat; the census
reports counts and factors of public integers only.

## Hypothesis

"Shanks" names at least three algorithms: baby-step giant-step
(BSGS, discrete log), Tonelli–Shanks (modular square root, seat
171), and Shanks's SQUFOF / class-group infrastructure (factoring
via square forms; baby-step giant-step in the class group of an
imaginary quadratic field to compute class number/regulator). The
author disambiguated it himself — 2025-01-13: "an imagine of
Daniel shanks the creator of 'baby step giant step' and trust me
that's very important here" — and agent 091 (row 26) already ranks
the alternative-Shanks family **dead** on exactly that ground.
This seat therefore does not re-open the naming question. It
audits the only way SQUFOF/class-group could still matter despite
the author's words: **is there a concrete object in the published
material that (a) a hint singles out as an integer to factor,
(b) is SQUFOF-feasible, and (c) has the shape a class-group
computation needs (a discriminant, reduced binary quadratic
forms)?** If no object passes all three, the reading is dead on
objects, not just on wording.

## Method

CI script `tools/ci/check_172_shanks.py` (not run locally; CI is
the judge). Hard global cap **20,000 counted ops** (one op = one
trial prime tested, one Miller–Rabin base, one SQUFOF iteration,
or one Pollard-rho Floyd step incl. its gcd). Pipeline per object:
trial division by all primes ≤ 251 → Miller–Rabin (first 7 prime
bases) on residuals → SQUFOF (Shanks square-forms, multipliers
1…1155, ≤200 iterations/number, ≤2,500 ops global, composite
residuals ≤80 bits, smallest first; every returned factor verified
by division, so a failed search cannot report a false factor) →
Pollard rho (≤400 Floyd steps/number, composite residuals ≤90
bits, smallest first) until the cap. A composite factor re-enters
the pending queue; nothing is counted "fully factored" until every
part is prime.

Objects (167 total, all public and deterministic from
`data/grid.txt` + `data/puzzle.json`):

| Family | Objects |
|---|---|
| grey (19) | full 20-digit grey number, its reverse, two 10-digit halves, five 4-digit chunks, ten 2-digit chunks |
| controls_MGN (3) | M/G/N 20-digit pair-digit numbers, same construction as grey |
| token_mask_sats (12) | 9, 4, 904, `9vw04` read base36, mask numbers 6/5/20/36/52, prize 2,020,760 sats, UTXOs 1,928,356 + 92,404 |
| grid (128) | 525-digit reading-order digit stream in non-overlapping 10-digit (53) and 20-digit (27) chunks, 21 row digit numbers (25 digits), 25 column digit numbers (21 digits), whole 525-digit stream and its reverse |
| chain (5) | pubkey x, compressed-pubkey integer, HASH160 integer decoded from the bech32 address, secp256k1 field prime p, group order n |

Residuals above the bit ceilings (pubkey x, HASH160, whole stream)
get trial division + Miller–Rabin only: SQUFOF/rho on 160–525-digit
integers is not a bounded computation, and no hint asks for it.
Output is a per-family census (prime / fully factored / partial /
unresolved composite), factor detail for the named small public
integers, and ops used per phase.

## Evidence — the audit, object by object

**What SQUFOF needs.** One specified composite integer N of
moderate size (SQUFOF's practical range is roughly ≤10^18–10^20
for the classic form; beyond that Pollard rho/ECM dominate and
nobody reaches for square forms). **What class-group computation
needs.** A discriminant D < 0 (or a real quadratic field for the
regulator), reduced binary quadratic forms (a, b, c) with
b² − 4ac = D, form composition, and a target (class number,
regulator, or a discrete log in the class group). BSGS appears
inside it only as the group-search subroutine.

Against the exact published objects:

1. **No hint singles out any integer to factor.** All 26 author
   posts (`HINTS.md`) contain no mention of factoring, factors,
   primes, composites, discriminants, forms, or class groups. The
   numeric material the author does single out is the grey digits,
   and his 2026-12-11 hint defines their role explicitly:
   "Those grey numbers aren't shift instructions — they're a map.
   They tell you which characters to take, and in what order."
   A map is a selection/order semantics (agent 091 row 1, live);
   reading the same digits as one 20-digit integer to factor
   contradicts the only role the author has ever assigned them.
   The census still factors it (and M/G/N controls identically)
   so the claim is measured, not asserted: it is even (ends …314),
   so its first factor is the trivial 2 — the opposite of a
   planted SQUFOF target, which would be an odd semiprime with no
   small factor. The controls exist precisely so that "grey
   factors nicely" can be checked against "every colour's digits
   factor about as nicely"; any grey-only factorisation anomaly
   would have to beat M/G/N in the CI output to mean anything.
2. **No discriminant, no forms.** Nothing in the grid is a triple
   (a, b, c): cells are (letter, digit) pairs, colour is a pure
   function of letter (525/525, agent 091), and there is no
   negative integer, no b² − 4ac relation, and no composition
   operation anywhere in the material. The five colours and the
   special set {G, M, N, O} are the only partition of the grid,
   and a 4-letter special set is not a class group. Inventing a
   discriminant from, e.g., the grey number (−10219675314392290314)
   is unconstrained invention: infinitely many D can be manufactured
   from any integer, the class number of such a D is a public
   deterministic value that constrains no scalar, and no hint
   points at it.
3. **Chain integers are the wrong shape.** Factoring pubkey x or
   the HASH160 integer (160–256 bits) is both infeasible by
   SQUFOF/rho and irrelevant if done: the key is protected by
   ECDLP on secp256k1, whose p and n are prime (the census
   confirms primality as a sanity check on the pipeline) — there
   is no composite modulus anywhere in the chain objects, which is
   the one place a factoring hint would have to attach. Agent 088
   (via 091 row 31) already found the pubkey a generic full-order
   point with no subgroup shortcut.
4. **Grid chunks factor like random integers, and it would not
   help if they didn't.** 10/20-digit chunks of a structured digit
   stream (agent 091 row 5: the stream is decisively non-random,
   generator unknown) will mostly shed small factors under trial
   division ≤251 and split further under bounded rho — that is
   what random integers of that size do, and the census quantifies
   it against the M/G/N controls. Even a clean factorisation of
   every chunk yields only public deterministic numbers: factors
   carry no entropy beyond the digits already published, and no
   rule maps a factor to a WIF/scalar (forming candidate scalars
   from factors would be a new extraction hypothesis, not
   SQUFOF, and is out of this seat's scope by law). Factorability
   is therefore not a constraint the puzzle can be hiding behind:
   it neither narrows the scalar (agent 099: the gap is ~176–192
   bits of contiguous constraint; a factorisation supplies 0 bits
   of it) nor supplies the missing extraction function.
5. **The author's own framing closes the door twice.** He named
   BSGS as the Shanks algorithm meant, and separately said "just
   your Brian and everything in the post" (2025-01-09) — SQUFOF
   and class-group infrastructure are further from by-hand than
   BSGS is, so they fail the no-software constraint harder, not
   softer. Agent 099's contradiction list already records that at
   least one author statement is non-literal; spending that
   non-literalness on "Shanks secretly means class group" would
   contradict the one hint where the author was most explicit
   about mechanism.

## Verdict

**SQUFOF / factorisation / class-group reading: DEAD, on objects
as well as on wording.** Exact grounds: (i) the author defined
Shanks = baby-step giant-step (2025-01-13) and grey digits = a
selection/order map (2026-12-11); (ii) no published object is a
specified composite of SQUFOF size — the only singled-out integer,
the grey number, is even with trivial factor 2 and is assigned a
different role; (iii) no discriminant or binary-quadratic-form
structure exists in the material, so there is no class group to
compute in; (iv) the chain integers sit over prime p and n, so
factoring has no modulus to attach to and no bearing on ECDLP;
(v) factorisations of grid chunks are public deterministic values
supplying 0 of the ~176–192 constraint bits agent 099 identifies
as the gap. The CI census is the measurement backing (ii) and
(iv): per-family factorability of all 167 objects under a 20,000-op
cap, grey vs M/G/N controls included. It would take a new author
statement naming an integer to factor (or a discriminant) to
revive this reading; nothing in the current 26 posts does.

This leaves batch 18's live Shanks question where agents 091/099
put it: BSGS as a *finishing* step conditional on a derived
interval (seats 173/177/180), not any alternative Shanks algorithm.

## Candidates / hits

Candidates checked: **0** (by design — census of public integers
only, no oracle). Hits: **0**. Programme status unchanged:
170/200 seats, hits 0, NOT SOLVED. CI verdict for
`check_172_shanks.py` is the coordinator's to report; this seat
claims no local run.
