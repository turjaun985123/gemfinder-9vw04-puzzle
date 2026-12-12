# Agent 256 — Hint-generation simulation: puzzle-first author vs observed

**Oracle candidates checked: 0. Hits: 0. NOT SOLVED.**
Simulation/judgement only; no candidate constructed, checked, or
printed; no author contact; no commit from this seat. Script:
`tools/ci/check_256_puz.py`, 8,000 judgement-error draws + 5
archetypes × 2,000 hint sets = 18,000 sims ≤ 20,000 cap (asserted
in-script). **Not run locally** (workspace law); numbers below are
hand-derived from the frozen inputs, CI to confirm. Verdict rule
fixed before the CI run (§4). Hints were known when the inputs were
frozen, so this is structured judgement + sensitivity, **not** a
blind prediction, and per seat 250 P4 simulated hints resembling
real hints would be compatibility, not author evidence.

## Verdict up front (analytic, CI to confirm)

**The observed hint set strains puzzle-first-solvable, weakly-to-
moderately, and does not kill it.** Frozen per-hint scoring gives
log₁₀ LR(P-solvable / N) = **−1.06 undiscounted, −0.64 at the
headline 0.6 correlation discount** (LR ≈ 0.23, i.e. N favoured
≈4:1 on hints alone; ≈11:1 undiscounted). That misses the
pre-registered −1 strain bar after discounting, so the formal
verdict is *hints favour N, puzzle-first strained but not
decisively*. The pull is asymmetric by cluster: compute hints
(rainbow/Shanks/grind, −1.10) and Brian (−0.52) strain P because
they are parameter-free or mutually contradictory; extraction
hints (mirror + grey-map, +0.41) and spelling (+0.15) genuinely
pull toward a fixed intended path. The archetype simulation's
coherence check says the same thing a second way: an *open*
solvable author almost never produces this profile (≥6/7 themes,
0 parameters, ≥2 contradictions), a *metering* solvable author
produces it at roughly the flawed-fixed rate — so hints separate
open-P from N, but **cannot separate metering-P from N**. How much
this seat moves P therefore depends entirely on what share of
puzzle-first authors one believes meter for two years.

## 1. What a puzzle-first solvable author would be expected to hint

P-solvable = fixed intended extraction designed first, key derived
from / fitted to it, author knows the exact solve path and could
in principle verify a solver's progress. Over 26 posts / 31 hint
records / ~2 years (HINTS.md, read in full), such an author is
expected to: (a) point at the actual mechanism steps, vaguely at
first; (b) **eventually supply the parameter each named mechanism
cannot run without** — what is hashed (rainbow), what interval
(BSGS), which axis/start (mirror/grey-map), what bound (grind) —
or solvers cannot converge and the author knows it; (c) correct
wrong semantics when solvers visibly go astray; (d) not assert
mutually exclusive solve modes (by-eye vs compute) as both literal.
N (seat 249's operational null: flawed-fixed + improvising/
metering, no recoverable fixed extraction) predicts the opposite
on (b) and (d): repeatable theme hints, zero parameters,
contradictions left standing, closeness claims instead of
parameters. Observed: 7/7 named themes present, **0 parameters
ever**, ≥2 standing contradictions (Brian vs BSGS/rainbow/grind;
`0` "as is in the WIF" vs Base58; 36-char mask vs 51/52-char WIF).

**Controls, honestly:** the assignment asked for other-puzzle hint
sets from repo sources. There are none — `sources/` is 27/27
`gemfinderofx-*.md` (script counts and prints this in CI). Controls
are therefore synthetic author archetypes (§3), labelled as such;
no empirical other-puzzle base rate is claimed anywhere below.
That absence is itself a limit: every probability here is judgement
about author behaviour, propagated, not measured.

## 2. Per-hint LR (frozen in script)

Scored object is the hint **in its observed form** (theme +
zero-parameter/contradiction features), not theme presence alone —
theme presence is cheap under both hypotheses.

| Hint (observed form) | p(·\|P) | p(·\|N) | log₁₀LR | Why |
|---|---:|---:|---:|---|
| rainbow: repeated, escalated to explicit table + chain diagram, no hash/charset/chain parameter, first phrased as dislike | 0.25 | 0.45 | −0.26 | If the path needs a rainbow table, a solvable author must eventually say what is hashed; a theme author repeats the meme free |
| Shanks/BSGS: "very important", no interval/bound/partial scalar | 0.10 | 0.35 | −0.54 | BSGS without an interval is not a hint, it is a name; the one parameter it cannot run without is exactly what is missing |
| mirror: "look in the mirror", no axis | 0.40 | 0.30 | +0.12 | Cheap, testable pointer to a reversal step — what a solvable author gives; also easy vague hint under N |
| grey-map: volunteered correction, "not shift instructions — a map… which characters to take, and in what order", no example/start | 0.35 | 0.18 | +0.29 | Most mechanism-bearing hint; favours fixed intent. Capped: very late (2026-12-11), image-only, and flawed-fixed inside N also believes its map |
| spelling: "incorrect on purpose", no target named | 0.35 | 0.25 | +0.15 | Solvable author flags deliberate anomalies as signal; under N it doubles as a standing excuse for errors |
| Brian: "just your Brian", no software, alongside rainbow/BSGS/grind | 0.12 | 0.40 | −0.52 | At most one of {by-eye, compute} can be literal in a solvable design; N improvises both reassurances |
| grind: "Grind", no search-space bound | 0.20 | 0.40 | −0.30 | A solvable brute-force step needs a bound to be finite/fair; unbounded grind is metering language |
| **Total** | | | **−1.06** | clusters: compute −1.10, extraction +0.41, meta −0.38 |

Hints are not independent (one author, three clusters), so the
headline applies seat-249-style correlation discounting: 0.5 →
−0.53, **0.6 → −0.64**, 0.75 → −0.80, 1.0 → −1.06. Judgement-error
propagation (per-hint sd 0.20 log₁₀ + shared bias sd 0.10, 8,000
draws) is expected to give median ≈ −0.64, p10 ≈ −1.3, p90 ≈ 0.0,
P(LR favours P) ≈ 11%, P(≤ −1) ≈ 25%, P(≥ +1) ≈ 0%. The sign is
robust to judgement error; the magnitude is not precise, and
nobody should quote −0.64 to two decimals as a measurement.
Consistency note, not independence: seat 249's hint blocks (E6+E7)
already priced roughly this evidence at Δlog₁₀ ≈ −0.75 pre-discount
for P vs N; this seat re-derives a similar number hint-by-hint and
must **not** be multiplied into 249/259 as new evidence — it is the
same hints, itemised. Its new content is the cluster split and §3.

Excluded from scoring, deliberately: token-twice mask, "WIF",
skip-cipher, closeness claims, endorsed starting-place link. They
are scored in 249's E2/E3/E6; adding them here would double-count
inside this seat. (Directionally: mask/token pull P, endpoint
impossibilities and closeness-without-parameters pull N.)

## 3. Archetype controls (synthetic; coherence check)

Five author archetypes draw hint profiles (themes present of 7,
parameters given, of 3 contradiction pairs standing). Emission
probabilities frozen in-script; e.g. P_open gives a parameter with
p=0.55 per theme present, P_metering p=0.08, N_flawed 0.15,
N_improv 0.03; silent_control (minimal-hint other-puzzle archetype)
barely hints at all. Expected profile-close rates
(≥6 themes, 0 parameters, ≥2 contradictions; observed profile),
hand-derived, CI to confirm to Monte-Carlo error:

| Archetype | mean themes | mean params | mean contras | profile-close |
|---|---:|---:|---:|---:|
| P_open | 4.0 | 2.2 | 0.45 | ≈0% (0/2,000 expected) |
| P_metering | 4.2 | 0.34 | 0.75 | ≈1.2% |
| N_flawed | 3.55 | 0.53 | 1.35 | ≈1.0% |
| N_improv | 3.35 | 0.10 | 1.80 | ≈2.2% |
| silent_control | 0.35 | 0.04 | 0.15 | ≈0% |

Composite N (flawed 0.625 / improv 0.375, seat 191 weights) ≈1.4%.
Profile LR(P/N) by metering share within P: 0 → ≈0, 0.3 → ≈0.25,
0.5 → ≈0.4, 0.8 → ≈0.7. Two readings, both important: (i) the
observed verbosity + theme spread excludes silent/minimal authors
outright — this author *wants* to be seen hinting; (ii) the only
puzzle-first author who looks like this is the metering one, and
he is hint-indistinguishable from flawed/improvising N. These rates
are assumption-driven (parameter-giving probabilities do the work);
their value is showing *which* assumption carries the verdict, not
the decimals. Sensitivity: even halving P_open's parameter rate to
~0.28/theme leaves 0-parameters-in-≥6-themes at ≲15% before the
contradiction term — open-P stays strained; raising metering share
is the only route that rescues P on hints, and it rescues it to
LR ≈ 1, never to support.

## 4. Decision rules for the coordinator

- **Expected outcome — headline log₁₀LR ≈ −0.64, archetype rates
  as §3:** record hints as *favouring N over puzzle-first-solvable
  by roughly 4:1 (discounted), strain bar not met*. Seat 259 may
  use this only as the itemisation of 249's E6/E7, not as an
  additional independent factor. Grey-map + mirror remain the two
  hints a fixed-intent reading legitimately rests on; they do not
  reopen grey extraction (seat 250 §5 triggers unchanged — a hint
  *about* a map is not extraction semantics).
- **Surprise — CI arithmetic differs from §2/§3 beyond Monte-Carlo
  error:** script or hand arithmetic is wrong; stop and reconcile,
  do not average (seat 249 rule). Keyword/source-count assertions
  failing voids the run, not the verdict wording.
- **What would actually change this seat's answer:** a single
  parameter-bearing author hint (hash, interval, worked grey-map
  example, grind bound) — that one post would flip the compute
  cluster and likely the total. Another theme repetition, meme, or
  closeness claim changes nothing and should not be re-scored.
- **Deviation:** any change to probabilities, discount, archetypes,
  or profile definition after seeing CI output voids the
  pre-registration; a revised scoring is a new seat.

## 5. Scope limits

Not tested: key-first hint generation (a key-first solvable author
faces the same parameter duty, so most of §2 transfers, but that is
259's call, not asserted here); author identity/psychology beyond
the archetypes; hint *timing*/burst structure (249 E6); whether any
single hint is literally true of a real mechanism — this seat
scores hint *behaviour*, and a true-but-parameter-free hint and a
false one score identically here, which is precisely the problem
the observed set presents.

## Candidates / hits

Oracle candidates checked: 0. Sims planned: 18,000 under the
20,000 cap, truncated 0. Hits: 0. Puzzle NOT SOLVED. CI verdict
pending coordinator; no commit or push from this seat.
