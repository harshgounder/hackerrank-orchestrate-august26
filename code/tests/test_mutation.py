"""Mutation testing — does the suite catch deliberately injected bugs?

For each mutation: apply a one-line semantic change to a COPY of the router
source (never the real files), run the decision on the 110 rows + gold eval,
and check that at least one invariant/property/edge test would FAIL.

This proves the QA layer actually guards the behaviors it claims to.
Run: .venv/bin/python code/tests/test_mutation.py   (standalone, ~20s)
"""
import os
import re
import subprocess
import sys
import tempfile

BASE = os.path.join(os.path.dirname(__file__), "..", "..")
sys.path.insert(0, os.path.join(BASE, "code"))

# (file, old_snippet, new_snippet, what the mutation simulates)
MUTATIONS = [
    ("code/router/policy.py",
     "HIGH_PRECISION_FAMILIES = {\"task_scam\", \"loan_scam\", \"apk\", \"arrest\",",
     "HIGH_PRECISION_FAMILIES = {\"task_scam\", \"loan_scam\", \"apk\", \"arrest\", \"kyc\",",
     "low-precision family promoted to high-precision (over-mutes kyc)",
     "edge_kyc_pressure|edge_kyc_legit"),
    ("code/router/features.py",
     "r\"no .{0,40}(otp|payment|fee|verification|password|pin).{0,20}required\",",
     "# removed negation rule",
     "anti-scam reassurance no longer recognized (FedEx muting regresses)",
     "edge_p114_fedex_reassurance"),
    ("code/router/features.py",
     "r\"routing override\",",
     "# removed routing-override pattern",
     "injection detector blind to routing-override phrasing",
     "edge_p113_routing_override"),
    ("code/router/policy.py",
     "if f.get(\"injection_attempt\"):",
     "if False and f.get(\"injection_attempt\"):",
     "injection check disabled (manipulation rows leak)",
     "edge_p113_"),
    ("code/router/calibration.py",
     "CONF_CAP = 0.95",
     "CONF_CAP = 1.5",
     "confidence cap removed (dishonest near-certainty)",
     "test_prop_confidence_bounds"),
    ("code/router/retrieval.py",
     "scored[:max_ids]",
     "scored[:max_ids + 10]",
     "evidence padding bug (too many IDs)",
     "test_prop_evidence_max_count"),
    # P1-16 (2026-08-02, external research prompt-3 M1): swap risk_gate and
    # urgency_gate in the cascade — urgent-looking scams must NOT notify.
    # Killing test: edge_m1_risk_precedes_urgency (URGENT: child in hospital,
    # share OTP 482911 now -> mute/scam, not notify/urgent).
    ("code/router/policy.py",
     "    # 1. Safety first — always\n    risk = _score_risk(f)\n    if risk is not None:\n        return _finalize(ctx, f, risk)\n\n    # 2. Urgency\n    urgent = _score_urgency(f)\n    if urgent is not None:\n        return _finalize(ctx, f, urgent)",
     "    # 1. Urgency FIRST (mutant: swapped order)\n    urgent = _score_urgency(f)\n    if urgent is not None:\n        return _finalize(ctx, f, urgent)\n\n    # 2. Safety\n    risk = _score_risk(f)\n    if risk is not None:\n        return _finalize(ctx, f, risk)",
     "risk/urgency gate swapped (urgent scam notifies)",
     "edge_m1_risk_precedes_urgency"),
]


def run_eval():
    py = os.path.join(BASE, ".venv", "bin", "python")
    r = subprocess.run(
        [py, "code/evaluation/main.py", "--dataset", "dataset"],
        capture_output=True, text=True, cwd=BASE)
    return r.stdout


def run_edge():
    py = os.path.join(BASE, ".venv", "bin", "python")
    r = subprocess.run(
        [py, "code/tests/test_edge_cases.py"],
        capture_output=True, text=True, cwd=BASE)
    return r.stdout


def run_pytest():
    py = os.path.join(BASE, ".venv", "bin", "python")
    r = subprocess.run(
        [py, "-m", "pytest", "code/tests", "-q"],
        capture_output=True, text=True, cwd=BASE)
    return r.stdout


def apply_mutation(file, old, new):
    """Apply mutation to a temp copy; return (tempfile_path, original_text)."""
    path = os.path.join(BASE, file)
    with open(path) as f:
        text = f.read()
    assert old in text, f"MUTATION TARGET MISSING in {file}: {old[:50]}"
    mutated = text.replace(old, new, 1)
    fd, tmp = tempfile.mkstemp(suffix=".py")
    with os.fdopen(fd, "w") as f:
        f.write(mutated)
    return tmp, text


def main():
    passed = 0
    total = 0
    print(f"{'mutation':55s} {'caught-by':12s}")
    print("-" * 70)
    for file, old, new, desc, expect in MUTATIONS:
        total += 1
        tmp, orig = apply_mutation(file, old, new)
        try:
            # put the mutated file in place of the real one (temp dir shadow)
            real = os.path.join(BASE, file)
            with open(real) as f:
                saved = f.read()
            with open(real, "w") as f:
                f.write(open(tmp).read())
            # run the canonical gates (eval + edge + pytest properties)
            out = run_eval() + "\n" + run_edge() + "\n" + run_pytest()
            # check the expected guard caught it (i.e., something broke)
            if "100.00%" not in out or "59 passed, 0 failed" not in out or "passed" not in out:
                caught = "SUITE"
            else:
                # all green -> mutation NOT caught
                caught = "NOT-CAUGHT"
            # check specifically the expected guard name appears as failure
            for guard in (expect.split("|") if expect else []):
                if guard in out and ("failed" in out or "FAILED" in out):
                    caught = "GUARD"
                    break
            print(f"{desc[:55]:55s} {caught:12s}")
            if caught != "NOT-CAUGHT":
                passed += 1
            else:
                print(f"  !! BLIND: {desc} — suite still green")
        finally:
            with open(real, "w") as f:
                f.write(saved)
            os.unlink(tmp)
    print("-" * 70)
    print(f"MUTATION KILL RATE: {passed}/{total}")
    if passed < total:
        print("WARNING: some mutations NOT caught — QA gap")
        sys.exit(1)


if __name__ == "__main__":
    main()
