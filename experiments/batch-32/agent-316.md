# Agent 316 — Benchmark gate spec: owner-PC measurement protocol + runtime projection

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Spec only: no solver
or benchmark was run anywhere by this seat, no candidate/fragment/
scalar constructed or oracle-checked, no author contact, no
shared-file edit, no commit. This seat does not authorise an owner-PC
run (agent-210 §3, gate G11).

Sources: agent-210 §3–§5 (frozen `--bench` command, 4096 MiB cap,
half-day session plan, exit codes), agent-207 §3–§6 (ops/sec classes
A–G as labelled estimates, measured-rate bands), agent-203 §2–§3
(table formats, lookup-latency pricing, 8 per-placement builds),
agent-289 / agent-296 §2 (negation tiling: giant side
`2^31.514 → ≈2^30.60 ≈ 1.63×10^9` centres at baby `m = 2^24`;
planned-count unit changes), agent-209 (checkpoint/shard accounting).
Sibling seats 311–315 were not in the tree when checked; in
particular seat 312's re-freeze decision (tiled vs untiled) is
**not assumed** — this protocol is unit-agnostic (§1) so it holds
under either outcome. Batch-32 synthesis (320) owns adopting it.

## Verdict up front

**Benchmark gate: OPEN, and the frozen bench as literally specified
cannot close it.** Agent-210 §4 step 3 (`--bench-giant-log2 20`) is
`2^20 ≈ 1.05×10^6` giant steps: at agent-207's class-E planning
rate (10 M/s) that leg lasts ≈0.1 s — timer resolution, thread
spin-up, page faults and cache warm-up are the measurement. Even at
1 M/s it is ≈1 s, single-placement, single-rep, no baby-build leg,
no thread-scaling leg, no sustained leg. It can detect a
catastrophically slow delivery; it cannot produce the rate the
runtime projection is divided by. Agent-207 §6 already specified
the right scale (`2^24` synthetic steps, rates at 6 and 12 threads);
this seat turns that into an exact protocol: adaptive leg sizing to
a duration floor, placement extremes sampled, baby builds timed at
full size, peak RSS and swap checked, projection from the
**minimum sustained** rate with an explicit margin, and a
pass/conditional/fail table fixed before any number exists. No
compiled solver exists in the repo yet (agent-296 G8/G9), so today
the gate is unpassable by construction; this spec is the acceptance
contract for the solver's `--bench` mode, not a result.

## 1. Unit discipline (tiled or untiled, one rule)

The bench rate and the planned total must be in the **same unit the
solver's exact integer accounting prints**: giant steps for the
untiled spec (planned ≈ `2^31.514 ≈ 3.07×10^9`), centres for the
tiled amendment (planned ≈ `2^30.60 ≈ 1.63×10^9`, agent-296 §2).
Exponents size the job; only the solver's printed per-placement
planned counts `planned_p` audit it (agent-209 §2). A bench that
reports steps/s against a centres total (or vice versa) is invalid
on its face — that factor-≈1.88 error is exactly the tiling saving,
and it would silently halve or double the projection. The bench
record (§6) therefore states `unit=giant_step|centre` and the
solver version/commit; a rate measured under one spec never prices
the other.

## 2. What the bench must measure (five legs, synthetic only)

All legs use synthetic step points and synthetic chains — no real
fragment, no target pubkey contact, no oracle. A `HIT`/
`RELATION_HIT` token from `--bench` is a solver bug: exit 3
(precondition failure, agent-210 §4), never exit 2. Every leg
verifies `completed == planned` for that leg and folds lookup
results into a counts-only sink, so the compiler cannot optimise
the lookup away and a short leg cannot masquerade as a fast one.

1. **Baby-build leg (full size, geometry extremes).** Build the
   real-size table (`--baby-log2 24`, declared format — planning
   assumption `2^25` slots × 16 B = 512 MiB, agent-203 §2) at
   placements `p ∈ {2, 8, 9}`: `p=2` is U-capped (baby factor
   1.125), `p=8` is the centred/motivated case, `p=9` is the
   off-½ edge (ratio 0.75 tiled; few-wide vs many-narrow rectangle
   untiled). Time build+insert per placement, entries built,
   distinct fingerprints. Unsampled placements are priced at the
   slowest sampled build rate scaled by their entry count — never
   interpolated optimistically. Eight builds total are charged to
   the projection (agent-203 §1: per-placement, not shared).
2. **Pilot leg.** The frozen `--bench-giant-log2 20` leg at `p=8`,
   `--threads 6`, retained as a pilot only: its sole job is sizing
   leg 3. Its rate is recorded but never used in the projection.
3. **Main rate legs (placement-sampled, duration-floored).** One
   leg per `p ∈ {2, 5, 8, 9}` (the self-test placements,
   agent-210 §3), each sized from the pilot to run **≥10 s** at
   the pilot rate, with a floor of `2^22` units and a cap of
   `2^27` units per leg. Structure must mimic production or the
   rate is fiction: same table size/format (a cache-resident toy
   table measures a different machine — agent-203 §3), same batch-
   inversion batch size, incremental chains (never scalar
   multiplication per step, agent-207 §1), chain count matching
   production parallelism (fragment×placement units; ≥169 chains
   available per placement at F=169, workers claiming units as in
   the real run), random-access lookup pattern into the full
   table. Fingerprint hits are counted (expected false hits
   `units·m/2^64 ≈ 0` at bench scale, agent-207 §1); a planted-hit
   micro-leg may verify the collision path but is timed separately
   and excluded from the rate — the real run is miss-dominated.
4. **Thread-scaling legs.** Leg 3's `p=8` configuration repeated
   at `--threads 1` and `--threads 12` (duration floor ≥10 s
   each; 1-thread is diagnostic). `--threads 6` is the frozen
   default (6 physical cores, Ryzen 5 PRO 5650G class). If 12
   threads is materially faster (>15% sustained), using it is a
   declared deviation recorded in the run record, not a silent
   flag change; if `--threads` is ignored by the solver it must
   reject loudly, exit 3 (agent-210 §4).
5. **Sustained leg (conditional).** If the §4 projection from
   legs 1–4 puts the giant/centre phase over 1 h, one sustained
   leg of `min(10 min, 10% of projected phase)` at the chosen
   thread count, rate reported in 1-minute buckets. A >15% decay
   from first to last bucket (thermal, memory pressure) replaces
   the projection rate with the last-bucket rate. Under a 1 h
   projection, legs 3–4 already total ≥1 min at full table size
   and this leg is waived — benching longer than the run it gates
   buys nothing.

Bench budget cap: 30 min wall total. If the pilot rate is so slow
that duration floors would breach the cap, legs shrink to a 5 s
floor and the record flags `precision=reduced`; the §5 fail band
will almost certainly already apply at such rates.

## 3. Environment freeze and validity checks

Measured on the owner PC, same binary/commit/flags as the intended
run, after census assertion and self-test pass (agent-210 §4 steps
1–2 precede step 3; a fast bench never rescues a failed self-test).
Recorded before leg 1, counts/descriptors only: solver commit,
unit (§1), CPU model, physical/logical cores, total RAM, OS/kernel,
thread count, baby format and slot count, 1-minute load average,
power source (AC required). Validity conditions, any failure =
bench invalid, exit 3, no projection quoted:

- **Peak RSS ≤ 4096 MiB** (`--max-rss-mib 4096`), measured as peak
  (`ru_maxrss` or equivalent), not final — a table freed before
  exit must not hide its footprint. Solver allocation accounting
  reported alongside as a cross-check.
- **No swap activity** during legs 3–5 (swap-in/out counts or
  major-fault delta recorded). Swapping invalidates the rate and
  endangers the session on a ~6.7 GiB machine; the fix is a
  smaller table as a declared deviation with new sizing
  (agent-207 §5: `2^23` still minutes-class at class E), then
  re-bench — never "run it anyway, it's only paging a little".
- **Background load quiet**: 1-min load average < 1.0 before leg 3
  (excluding the bench itself); heavy co-tenants (browser renders,
  other solvers) closed. A bench run against a busy machine
  measures the machine's other tenants.
- **Rep stability**: leg 3's `p=8` leg is run 3 times; if
  max/min rate > 1.25, the cause (load, thermal, frequency
  scaling) is found and the bench repeated, not averaged over.
  The projection uses the **minimum** of the three regardless.

## 4. Runtime projection (from measured rate, exact formula)

```
rate_p        = measured units/s at placement p (legs 3–4, chosen threads)
rate_unsampled = min over sampled p of rate_p        (conservative)
rate_proj     = min( min-rep rate at p=8, sustained last-bucket rate if leg 5 ran )
T_giant       = Σ_p planned_p / rate_p    (unsampled p at rate_unsampled,
                                           and no p priced above rate_proj)
T_baby        = Σ_p baby_entries_p / build_rate_p   (unsampled: slowest sampled)
T_fixed       = census/regen elapsed (step 1, measured) + 5 min startup allowance
T_central     = T_fixed + T_baby + T_giant
T_upper       = T_fixed + 1.25 × (T_baby + T_giant)   (margin on measured parts only)
```

Checkpoint overhead is inside the 1.25 margin (agent-207 §5:
coarse per-placement checkpointing is negligible at this scale);
if the delivered solver checkpoints per shard at fine grain
(agent-209), its write cost is measured in leg 3 by enabling
checkpointing to the real run directory during one rep, and any
overhead >2% is added explicitly instead of absorbed. The old
1.5–3× blanket overhead factor (agent-207 §5) is retired once
components are measured — it was pricing unmeasured ignorance, and
keeping it would double-count the margin. Both `T_central` and
`T_upper` are reported; the gate (§5) judges `T_upper` only.
Worked scale, for sanity-checking a future record (model rates,
not measurements): tiled planned ≈1.63×10^9 centres ⇒ giant phase
≈4.5 h at 100k/s, ≈27 min at 1 M/s, ≈9 min at 3 M/s, ≈2.7 min at
10 M/s; untiled ≈3.07×10^9 steps ⇒ ≈8.5 h / 51 min / 17 min /
5.1 min at the same rates (agent-210 §5, agent-296 §2). A bench
record whose projection disagrees with its own rate by more than
the margin arithmetic is wrong and must not be quoted.

## 5. Gate decision table (fixed before any measurement)

The owner declares the session window `W` (hours) **before** the
bench runs — planning default is agent-210's half-day window, but
the number is the owner's, stated in the record; choosing `W`
after seeing the projection is goalpost-moving and voids the gate.

| Outcome | Condition (all validity checks §3 pass unless stated) | Consequence |
|---|---|---|
| **PASS** | `T_upper ≤ W`, peak RSS ≤ 4096 MiB, no swap, `rate_proj ≥ 100k` units/s | Bench gate closed. Run may proceed when remaining gates (self-test, checkpoint/sealed-hit, owner approval) close. Scope unchanged — a fast bench never expands scope post hoc (agent-210 §5) |
| **CONDITIONAL** | `T_upper > W` for grand F=169 but `≤ W` for headline F=66 (planned counts scaled by solver accounting, not by 66/169 approximation), **or** fits only at 12 threads, **or** fits only under a longer owner-declared window | Owner re-declares scope/threads/window as a new recorded decision before starting; headline-then-grand are separate runs with separate counts, never merged (agent-209 §1). No silent downgrade inside one run |
| **FAIL — implementation** | `rate_proj < 100k` units/s (agent-207 classes A/B/C by accident: unbatched inversion, per-step scalar mult, Python giant loop, sorted-array lookup) | Fix batching/incremental chains/table format and re-bench. Owner may override only as a declared deviation with `W` covering `T_upper` and checkpointing mandatory — a slow correct null is still valid, but pure-Python delivery remains unacceptable per agent-210 §2 |
| **FAIL — resources** | Peak RSS > 4096 MiB, or swap activity, or `--threads` silently ignored | Declared deviation (smaller `m`, new sizing, re-proof of planned counts) then full re-bench; or delivery fixed. Never start the real run hoping memory behaves |
| **INVALID** | Any §3 validity failure, unit mismatch (§1), `completed ≠ planned` on any leg, HIT token from bench, rep instability unresolved | No projection exists. Fix cause, re-run whole bench. An invalid bench is not a slow bench and must not be quoted as one |

Note the deliberate asymmetry: rate alone never passes the gate
(projection vs declared window does), and window alone never
passes it either (the 100k floor is a delivery-quality bar from
agent-207 §6, kept because at <100k the session is hours of
sustained load on the owner's only machine for a job a correct
implementation does in minutes).

## 6. Bench record (exact fields leaving the owner PC)

Counts, rates, sizes, descriptors only — no fragment, scalar,
fingerprint, or index ever appears (agent-203 §4, agent-210 §4):

```
commit, unit, baby_log2, table_format, slots, threads_chosen,
cpu_model, cores_phys/logical, ram_mib, os_kernel, load1_before,
window_W_hours (declared pre-bench),
per sampled p in {2,5,8,9}: planned_units_leg, completed_units_leg,
  seconds, units_per_sec, fingerprint_hits
p=8 reps: rate_rep1..3; threads 1/12 rates at p=8
baby builds p in {2,8,9}: entries, seconds, entries_per_sec
peak_rss_mib, swap_delta, major_fault_delta,
planned_total_units (solver exact, per placement), T_central, T_upper,
gate_outcome (PASS|CONDITIONAL|FAIL-impl|FAIL-res|INVALID), exit_code
```

Flag-contract note for the coordinator/solver build: the frozen
command (agent-210 §4 step 3) is unchanged on the command line;
`--bench` semantics are upgraded to this protocol internally, with
`--bench-giant-log2 20` demoted to pilot sizing. A solver whose
`--bench` runs only the single `2^20` leg does not pass this gate
however fast it prints. If the build instead exposes explicit
flags (`--bench-target-seconds`, `--bench-reps`, …), the
coordinator records the substitution in the run record exactly as
agent-210 §2 allows for the executable path — flags may vary,
legs/floors/decision table may not.

## 7. Reuse for Run B/C

The measured rate prices Run B (R1/R1b/R2) or Run C (R3/R4) only
if binary, table format/size, thread count and unit are unchanged
and seat 318/319 supply exact planned counts for those tiers —
projection is then §4 with the new `planned_p` (and per-length
geometry: L=37–40 rectangles differ from L=36, agent-220). Minimum
re-bench for a new length class: legs 1 and 3 at the placement
extremes for that length. A rate measured for Run A must never be
quoted as a Run B/C runtime without that leg; counts across runs
are never merged (agent-220 D-rules).

## Candidates checked / Hits

Candidates checked: **0**. Hits: **0**. NOT SOLVED. Nothing was
benchmarked, searched, or oracle-checked in this seat; all rates
quoted are agent-207/210 model figures labelled as such.

## Next step

Coordinator/seat 320: adopt or amend this protocol in the batch-32
gate table alongside seat 312's re-freeze outcome (unit §1 follows
that decision). Solver build (when commissioned) implements
`--bench` to §§2–3 and prints the §6 record; owner declares `W`,
runs census → self-test → bench in that order, and the §5 table —
not optimism, not the model table — decides whether the session
starts. Until a solver exists, correct programme state for this
gate: **specified, OPEN, unpassable today (agent-296 G9).**
