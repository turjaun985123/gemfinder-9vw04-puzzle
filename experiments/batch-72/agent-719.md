# Seat 719 — Fallback if never posted: draft archived as decision-pack annex (Batch 72, ROSTER8)

Verdict: **FALLBACK-ANNEX-DESIGN-READY — if the breakdown post
is never posted, the Batch 72 draft is archived once as a
decision-pack annex, weights do not move, and no re-draft is
scheduled on a calendar. NOT SOLVED.**

**Candidates checked: 0. Hits: 0. NOT SOLVED.** Cumulative
600 agents at Batch 71 close, HEAD `fa37186`, CI
`48938713753` GREEN (coordinator-supplied). Weights
K6.4/P5.5/N88.1 verbatim, LR = 1, Δ = 0/0/0. Ledger/design
only: no publication, no author contact, no lookup, oracle,
or gated execution, no local build/linter/test/grind (CI is
judge), no shared-file edit, no commit — this file is the
seat's only write; coordinator commits. Counts/hits only; no
candidate, fragment, scalar, or key material anywhere below.

Sources read: `agents/ROSTER8.md` header + Batch 72 section
(seat 719; Gate A covers author ask / breakdown-post
publication; no calendar surface rounds; detector silence is
never evidence); `experiments/batch-70/README.md`
(SYNTHESIS-V7, decision pack v7, all gates closed, breakdown
INTAKE-NOT-LANDED) and seat 698 (decision pack v7: Gate A
UNAPPROVED, A1–A5 absent; A1–A3 valid only for the exact
frozen text shown at approval; doing neither is a recordable
outcome; pack re-presents only on a named trigger);
`experiments/batch-71/README.md` (600 agents, design-only
precedent, nothing authorises execution).

Sibling-conditional: seats 711–718 and 720 had not landed
when this seat was written (batch-72 directory absent at
HEAD). "The draft" below means whatever seat 712's draft
post text v1 plus seat 713's parameter request list land as,
read with seats 711/714–718 and the seat-720 synthesis. This
seat invents no draft content, venue, or owner wording —
seat 718 owns the approve/edit/decline/defer one-lines; this
seat owns only the disposition if none of them ever results
in a post.

## 1. What "never posted" covers — three states, one disposition

The fallback disposition (archive as annex, §2) is the same
in all three cases, but the recorded state must not blur
them, because silence is not a decision (seat 698; ROSTER8
header):

- **DECLINED-ARCHIVED** — an owner decline line (seat 718
  wording) is on record. Gate A publication route is closed
  by decision, not merely by absence. Reopening needs a new
  owner line; the annex is then a superseded record, not a
  live draft (§4).
- **DEFERRED-ARCHIVED** — an owner defer line with a named
  trigger (seat 718 wording; open-ended deferral is drift,
  recorded as undecided instead). The annex waits on that
  trigger only. The trigger firing re-presents the frozen
  draft for a fresh owner line; it does not post anything
  and does not authorise a re-draft by itself.
- **UNDECIDED-ARCHIVED** — no owner line at all: silence,
  "continue", the standing order, or approval of some other
  gate. This is the default at Batch 72 close if seat 718's
  options draw no line. Gate A stays closed-by-absence
  exactly as in decision pack v7; archiving converts silence
  into neither a decline nor an approval, and no later
  wording may read it as either.

In every state: archiving is not publication, not author
contact, not a Gate A opening, and not intake. No replies
are expected, solicited, or monitored under this fallback;
seats 715 (intake readiness) and 717 (moderation cost)
stand down unactivated, and their designs ride in the annex
as paper only. The author's own promised breakdown is a
separate object: its detector (ROSTER8 Batch 74 protocol;
promised window plus index lag) is unaffected by whether
our draft is ever posted, and detector silence remains "no
detector fired", never evidence of absence.

One honesty note: this repo is public, so an archived draft
is readable by anyone who looks, including the author. That
is the programme's existing posture for every batch, and
the draft is counts/facts only by seat 712's design — but
annexing must never be described as posting, announcing, or
contacting, no link is sent anywhere, and a third party
copying or posting the draft elsewhere is not an owner
Gate A line and creates no obligation; any replies that
somehow surfaced would still only be classified under seat
715's pipeline if a coordinator line activated it.

## 2. The annex: manifest, not a copy

The annex is a manifest entry in the decision pack, not a
second copy of the draft (copies drift; pointers don't). It
lands at the next pack refresh that actually runs — Batch
79 seat 782 (Gate A state incl. Batch 72 draft decision
state) feeding Batch 80 seat 798 (decision pack v8); if
Batch 79 is GATE-CLOSED-SKIP, the one-line annex pointer
rides the Batch 80 synthesis instead. No standalone annex
document is created and the pack is not re-presented just
to carry it.

Manifest fields, filled once at Batch 72 close by the
coordinator and thereafter changed only by a §4 trigger:

- state label (§1) + signer/date of the owner line, or
  "no line" for UNDECIDED-ARCHIVED;
- pointers by path + commit to seats 711–720's landed
  files (purpose audit, draft v1, parameter list, venue/
  timing options, intake design, risk review, cost
  estimate, owner one-lines, this fallback, synthesis
  verdict) — the annex references them, it does not
  reproduce or summarise their content into a new text that
  could diverge;
- freeze note: the archived draft text is byte-frozen as
  landed. Any edit is a new version, lapses any prior
  approval (seat 698 A1–A3 exact-frozen-text rule), and
  needs its own owner line against the new exact text;
  edits never silently amend the annex;
- superseded-by field, empty until a §4 trigger produces a
  successor draft or the author's breakdown lands and makes
  the draft moot; superseded annexes are retained, never
  deleted (the negative-ledger / provenance habit: closed
  and conditional states stay on record).

Nothing else enters the annex: no venue account, no
scheduled post, no external-platform draft is authoritative
(if an external draft was ever created by hand, the repo
annex is the sole copy of record and the external one is
the owner's to discard — a seat creates none). Maintenance
cost of the fallback is zero seats: no moderation (seat
717's cost is avoided, not spent), no reply detector, no
cadence of any kind.

## 3. No weight movement — and why none is available

Weights K6.4/P5.5/N88.1 verbatim, LR = 1, Δ = 0/0/0, in all
three §1 states. An unpublished draft generates no
observation: there is no author response to classify, and
the absence of a post is our own programme's choice or
non-decision, which carries no information about the
construction families the weights price. Specifically
forbidden readings, each of which would be manufacturing
evidence from our own filing cabinet:

- decline/defer/silence says nothing about whether a
  parameter exists, whether the author would answer, or
  which family (K/P/N) is likelier — no family is demoted
  or promoted, and the Batch 70 ranking (breakdown intake
  > author ask bundle > MITM A+R1 > …) is unchanged; only
  the availability state of this one route is recorded;
- no negative-ledger entry is created (candidates checked
  0, searched 0 — nothing was tested, so nothing is
  excluded), no HINTS.md row is added, no hint state
  changes, flip bars stay where they were, above the
  statement cap;
- the annex is not a detector firing, not intake, and not
  surface evidence: SURFACE-INCONCLUSIVE stands,
  SURFACE-NULL stays forbidden, breakdown remains
  INTAKE-NOT-LANDED until material actually lands.

## 4. No re-draft on a calendar — triggers only

Mirroring the ROSTER8 no-calendar-surface-rounds rule
(seat 586: 50 seats across Batches 51/54/64/68/69 bought
delta 0; the shape is not re-run on a schedule): the draft
is not refreshed per round, per synthesis, or per elapsed
time. Batch 79/80 carry the annex as a one-line state
(§2); they do not re-draft, re-polish, or re-present it for
decision. A stale draft is flagged stale, never silently
refreshed — and never posted as-is (§5).

The only events that reopen the draft, each bounded and
each still requiring a fresh owner line before anything is
posted:

1. **Owner line** asking to revisit, edit, or post — the
   edit/post then proceeds under seat 718's options against
   exact frozen text; a revisit alone authorises at most
   one bounded refresh seat, sized to what changed.
2. **Author's breakdown lands** — intake runs via late-run
   Batch 61 / Batch 77 pre-emption as rostered; our draft
   is marked superseded-moot in the annex, not posted as a
   redundant duplicate.
3. **Parameter-bearing material lands** (detector delta ≠ 0
   per seat-586 §3) changing which slots seat 713 asks
   about — refresh is bounded to the affected slots, and
   only if the owner still wants a post at all.
4. **Material fact change** — a new HINTS.md row or a
   PUZZLE.md contradiction resolving — invalidating facts
   the draft states; again, refresh only on an owner line,
   never automatically on the fact change alone.

Elapsed time, a new round roster, a synthesis batch, venue
fashion, or a seat's spare capacity are not triggers. If no
trigger ever fires, the annex simply remains the final
disposition — that is a complete outcome, not an open task,
and it does not stop or slow the standing-order programme:
Batches 73–80, the late-run queue (46–49/55–58/61/63/67,
incl. Gate A late-run 49, which this fallback neither
launches nor consumes), and Batch 77's trigger are all
unaffected.

## 5. If it is ever revived: staleness gate

Because there is no calendar refresh, a revived draft is
presumed stale until revalidated. Before any future posting
under a fresh owner line, one bounded revalidation seat
checks, on paper: counts and facts against current
PUZZLE.md/HINTS.md, contradiction statements still honest,
parameter slots still open (not already answered by landed
material), venue/timing options (seat 714) still valid
under that venue's current rules, and risk/cost notes
(seats 716/717) still priced. Any failure produces a new
draft version for fresh approval; the archived version is
never edited in place and never posted unrevalidated. This
gate is what makes "no re-draft on a calendar" safe rather
than merely cheap.

## 6. Coordinator checklist at Batch 72 close

- [ ] Decision state recorded as exactly one of
  DECLINED- / DEFERRED- (trigger named) / UNDECIDED-
  ARCHIVED, with signer/date or "no line".
- [ ] Annex manifest (§2) queued for Batch 79 seat 782, or
  Batch 80 synthesis if 79 skips; pointers by path+commit
  to seats 711–720 as landed.
- [ ] No external post, announcement, link-send, or author
  contact made or scheduled; intake/moderation unactivated.
- [ ] Weights restated verbatim K6.4/P5.5/N88.1, LR = 1;
  no ledger, hint, ranking, or surface-state change booked
  against the fallback.
- [ ] No re-draft, refresh, or re-presentation scheduled;
  §4 triggers are the only reopening path, §5 gate applies
  on revival.

## Verdict

**FALLBACK-ANNEX-DESIGN-READY.** Never-posted is a complete,
recordable outcome: draft archived once as a decision-pack
annex manifest (state-labelled, byte-frozen, pointer-based),
weights K6.4/P5.5/N88.1 verbatim with LR = 1 because an
unpublished draft is no observation, and no re-draft on a
calendar — reopening only on the four named triggers, with
a staleness revalidation before any revival could post.
Gate A remains closed (by decision, deferral, or absence,
as recorded); this seat authorises no publication and no
author contact.

**Candidates checked: 0. Hits: 0. NOT SOLVED.**
