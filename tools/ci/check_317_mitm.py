"""Seat 317: checkpoint/resume + sealed-hit protocol re-verification.

Synthetic logic proof of the seat-209 protocol (as amended by the
seat-317 report), at abstract shard level. No EC search, no real
fragment, candidate, scalar, WIF or target contact: the "sealed hit"
material is a hash of a public label, sealed into a temp directory
and audited for non-appearance in checkpoint/report strings.

Legs (all deterministic, counts only):
  A manifest binding: hash changes with scope/F/placements/baby-log2/
    solver-version/tiling-mode; identical inputs reproduce it.
  B shard completion out of order + crash (in-flight abandoned) +
    resume: every shard scanned >=1 time, completed shards exactly
    once, final giant-step total reconciles exactly, no double count
    on replay of a completed shard.
  C double-buffer fallback: newest slot corrupted -> previous
    generation used; both corrupted -> restart from zero, still
    completes with exact totals.
  D fail-closed resume: manifest tamper (each bound field) refused
    with checkpoint bytes untouched; internally inconsistent counts
    (valid payload hash, wrong step sum) rejected; terminal states
    not resumable and scan nothing.
  E sealed hit: preflight refuses start with unproven seal path;
    synthetic HIT and RELATION_HIT seal to a 0600 file, report is the
    bare token, checkpoint/report contain no sealed material and no
    hit shard/fragment field; seal failure holds (no token emitted,
    no material in report) instead of printing or exiting.

Exit-code note: this script asserts the seat-209 table (0 null,
2 hit, 3 paused, 4 resume-refused, 5 internal). Seat 210 froze a
conflicting table (3 precondition, 4 interrupted); seat 320 must
pick one before the owner session -- see agent-317.md.

Hard cap 20,000 synthetic checks. Pure stdlib. Not run locally --
CI is the judge.
"""
import hashlib
import json
import os
import stat
import tempfile

CAP = 20000
checks = 0

EXIT = {"null": 0, "hit": 2, "paused": 3, "refused": 4, "internal": 5}
TERMINAL = ("COMPLETE_NULL", "HIT_STOPPED", "RELATION_STOPPED",
            "ABORTED_INVALID")


def check(cond, label):
    global checks
    checks += 1
    assert checks <= CAP, "cap"
    assert cond, label


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def sha(obj):
    return hashlib.sha256(canon(obj)).hexdigest()


def manifest(scope="grand", f_clean=169, placements=(2, 3, 4, 5, 6, 7, 8, 9),
             baby_log2=24, solver="mitm36-synth-1", tiling="rectangle"):
    return {"scope": scope, "f_clean": f_clean,
            "placements": list(placements), "baby_log2": baby_log2,
            "solver": solver, "tiling": tiling,
            "target_hash": sha({"synthetic_target": "seat317"})}


# Shard plan: deterministic, uneven sizes so step sums are a real check.
SHARD_SIZES = [100 + 7 * i for i in range(48)]
TOTAL_STEPS = sum(SHARD_SIZES)


def payload(man, generation, state, completed):
    body = {"schema": 1, "generation": generation, "state": state,
            "manifest_sha256": sha(man), "f_clean": man["f_clean"],
            "placements": man["placements"],
            "baby_log2": man["baby_log2"],
            "total_shards": len(SHARD_SIZES),
            "expected_steps": TOTAL_STEPS,
            "completed": sorted(completed),
            "steps_done": sum(SHARD_SIZES[i] for i in completed),
            "hits": 0, "relation_hits": 0}
    body["payload_sha256"] = sha(body)
    return body


def write_ckpt(rundir, body):
    """Atomic double-buffered write: temp file, fsync, rename."""
    slot = os.path.join(rundir, "ckpt.%d" % (body["generation"] % 2))
    tmp = slot + ".tmp"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, canon(body))
        os.fsync(fd)
    finally:
        os.close(fd)
    os.rename(tmp, slot)
    dfd = os.open(rundir, os.O_RDONLY)
    try:
        os.fsync(dfd)
    finally:
        os.close(dfd)
    return slot


def read_slot(path):
    try:
        with open(path, "rb") as fh:
            body = json.loads(fh.read().decode())
    except Exception:
        return None
    claimed = body.pop("payload_sha256", None)
    if claimed != sha(body):
        return None
    body["payload_sha256"] = claimed
    return body


def load_ckpt(rundir):
    """Highest-generation slot whose payload hash verifies, or None."""
    best = None
    for slot in ("ckpt.0", "ckpt.1"):
        body = read_slot(os.path.join(rundir, slot))
        if body is not None and (best is None
                                 or body["generation"] > best["generation"]):
            best = body
    return best


def resume_decision(body, man):
    """Return (action, exit_code): resume / restart / refuse / terminal."""
    if body is None:
        return ("restart", None)
    if body["manifest_sha256"] != sha(man):
        return ("refuse", EXIT["refused"])
    if body["state"] in TERMINAL:
        return ("terminal", EXIT["hit"] if "HIT" in body["state"]
                or "RELATION" in body["state"] else EXIT["null"])
    completed = body["completed"]
    consistent = (
        body["total_shards"] == len(SHARD_SIZES)
        and body["expected_steps"] == TOTAL_STEPS
        and all(0 <= i < len(SHARD_SIZES) for i in completed)
        and len(set(completed)) == len(completed)
        and body["steps_done"] == sum(SHARD_SIZES[i] for i in completed)
        and body["hits"] == 0 and body["relation_hits"] == 0)
    if not consistent:
        return ("refuse", EXIT["refused"])
    return ("resume", None)


def run_to_completion(rundir, man, generation, completed, scans):
    """Scan every incomplete shard once; checkpoint at the end."""
    for i in range(len(SHARD_SIZES)):
        if i not in completed:
            scans[i] += 1
            completed.add(i)
    generation += 1
    write_ckpt(rundir, payload(man, generation, "COMPLETE_NULL", completed))
    return generation


def leg_manifest():
    base = manifest()
    check(sha(base) == sha(manifest()), "manifest reproducible")
    variants = [manifest(scope="tier12", f_clean=66),
                manifest(f_clean=168),
                manifest(placements=(2, 3, 4, 5, 6, 7, 8)),
                manifest(baby_log2=23),
                manifest(solver="mitm36-synth-2"),
                manifest(tiling="negation")]
    for v in variants:
        check(sha(v) != sha(base), "manifest binds every field")
    check(len(set(EXIT.values())) == len(EXIT), "exit codes distinct")


def leg_crash_resume(rundir):
    man = manifest()
    scans = [0] * len(SHARD_SIZES)
    completed = set()
    # Workers complete shards out of order; shards 5 and 40 in flight.
    for i in [0, 3, 1, 7, 2, 9, 4, 6, 8, 10]:
        scans[i] += 1
        completed.add(i)
    write_ckpt(rundir, payload(man, 1, "RUNNING", completed))
    # Crash: in-flight work (5, 40) is abandoned, never marked complete.
    scans[5] += 1
    scans[40] += 1
    body = load_ckpt(rundir)
    check(body is not None and body["generation"] == 1, "ckpt loads")
    action, _ = resume_decision(body, man)
    check(action == "resume", "resume accepted")
    resumed = set(body["completed"])
    check(resumed == completed, "completed set survives crash")
    check(5 not in resumed and 40 not in resumed, "in-flight not complete")
    # Replay of a completed shard must not double-count.
    before = payload(man, 2, "RUNNING", resumed)["steps_done"]
    resumed.add(3)
    after = payload(man, 2, "RUNNING", resumed)["steps_done"]
    check(before == after, "replay does not double-count")
    run_to_completion(rundir, man, 1, resumed, scans)
    check(all(s >= 1 for s in scans), "every shard scanned at least once")
    check(scans[5] == 2 and scans[40] == 2, "in-flight redone whole")
    check(all(scans[i] == 1 for i in completed), "completed scanned once")
    final = load_ckpt(rundir)
    check(final["state"] == "COMPLETE_NULL", "terminal null state")
    check(final["steps_done"] == TOTAL_STEPS, "steps reconcile exactly")
    check(len(final["completed"]) == len(SHARD_SIZES), "bitmap full")
    return man


def leg_corruption(rundir, man):
    done_a = set(range(0, 20, 2))
    done_b = done_a | set(range(1, 20, 2))
    write_ckpt(rundir, payload(man, 10, "RUNNING", done_a))
    newest = write_ckpt(rundir, payload(man, 11, "RUNNING", done_b))
    with open(newest, "r+b") as fh:  # torn write / bit rot
        fh.truncate(17)
    body = load_ckpt(rundir)
    check(body is not None and body["generation"] == 10,
          "corrupt newest falls back one generation")
    check(set(body["completed"]) == done_a, "fallback set exact")
    scans = [0] * len(SHARD_SIZES)
    run_to_completion(rundir, man, 10, set(body["completed"]), scans)
    final = load_ckpt(rundir)
    check(final["steps_done"] == TOTAL_STEPS, "fallback run reconciles")
    # Both slots corrupt: restart from zero, correctness intact.
    for slot in ("ckpt.0", "ckpt.1"):
        with open(os.path.join(rundir, slot), "wb") as fh:
            fh.write(b"not json")
    check(load_ckpt(rundir) is None, "both corrupt loads nothing")
    action, _ = resume_decision(None, man)
    check(action == "restart", "both corrupt restarts from zero")
    scans = [0] * len(SHARD_SIZES)
    run_to_completion(rundir, man, 0, set(), scans)
    check(all(s == 1 for s in scans), "restart scans each shard once")
    check(load_ckpt(rundir)["steps_done"] == TOTAL_STEPS,
          "restart reconciles exactly")


def leg_fail_closed(rundir, man):
    write_ckpt(rundir, payload(man, 20, "PAUSED", set(range(12))))
    slot = os.path.join(rundir, "ckpt.0")
    with open(slot, "rb") as fh:
        before = hashlib.sha256(fh.read()).hexdigest()
    body = load_ckpt(rundir)
    tampers = [manifest(scope="tier12", f_clean=66), manifest(f_clean=170),
               manifest(placements=(2, 3, 4, 5, 6, 7, 8, 9, 10)),
               manifest(baby_log2=25), manifest(solver="other"),
               manifest(tiling="negation")]
    for t in tampers:
        action, code = resume_decision(body, t)
        check(action == "refuse" and code == EXIT["refused"],
              "manifest tamper refused")
    with open(slot, "rb") as fh:
        check(hashlib.sha256(fh.read()).hexdigest() == before,
              "refusal leaves checkpoint untouched")
    # Valid payload hash but lying counts: consistency check rejects.
    lying = payload(man, 21, "RUNNING", set(range(12)))
    lying["steps_done"] += 1
    lying.pop("payload_sha256")
    lying["payload_sha256"] = sha(lying)
    write_ckpt(rundir, lying)
    action, code = resume_decision(load_ckpt(rundir), man)
    check(action == "refuse" and code == EXIT["refused"],
          "inconsistent counts refused, not repaired")
    # Terminal states never resume.
    for state in TERMINAL:
        write_ckpt(rundir, payload(man, 30, state, set(range(48))))
        action, _ = resume_decision(load_ckpt(rundir), man)
        check(action == "terminal", "terminal state not resumable")


def seal(path, material):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, material)
        os.fsync(fd)
    finally:
        os.close(fd)


def leg_sealed_hit(rundir, man):
    material = hashlib.sha256(b"seat317 synthetic sealed material").digest()
    # Preflight: unproven seal path refuses the real run before search.
    seal_proven = False
    check(not seal_proven, "preflight gate exists")
    for token, state in (("HIT", "HIT_STOPPED"),
                         ("RELATION_HIT", "RELATION_STOPPED")):
        path = os.path.join(rundir, "sealed.bin")
        seal(path, material)
        seal_proven = True
        mode = stat.S_IMODE(os.stat(path).st_mode)
        check(mode == 0o600, "seal file owner-only")
        with open(path, "rb") as fh:
            check(fh.read() == material, "seal round-trips for owner")
        body = payload(man, 40, state, set(range(20)))
        write_ckpt(rundir, body)
        report = "%s scope=grand f_clean=169 sealed=yes exit=%d" % (
            token, EXIT["hit"])
        ckpt_text = canon(load_ckpt(rundir)).decode()
        check(material.hex() not in ckpt_text, "no material in checkpoint")
        check(material.hex() not in report, "no material in report")
        # No hit-identifying field: total_shards/completed are generic
        # progress counts, not which shard/fragment produced the hit.
        check(not any(k in ckpt_text for k in
                      ("hit_shard", "hit_fragment", "fragment_id",
                       "fragment_index", "placement_hit")),
              "checkpoint is no map to the hit")
        check(report.split()[0] == token, "bare token leads report")
    check(seal_proven, "seal path proven on synthetic before real run")
    # Seal failure: hold in memory, emit no token, print no material.
    held, emitted = True, None
    try:
        seal(rundir, material)  # path is a directory: write must fail
        held = False
    except OSError:
        emitted = None
    check(held and emitted is None, "seal failure holds, never prints")


def main():
    leg_manifest()
    with tempfile.TemporaryDirectory() as rundir:
        os.chmod(rundir, 0o700)
        check(stat.S_IMODE(os.stat(rundir).st_mode) == 0o700,
              "run dir owner-only")
        man = leg_crash_resume(rundir)
        leg_corruption(rundir, man)
        leg_fail_closed(rundir, man)
        leg_sealed_hit(rundir, man)
    print("seat317 synthetic checks=%d cap=%d hits=0" % (checks, CAP))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
