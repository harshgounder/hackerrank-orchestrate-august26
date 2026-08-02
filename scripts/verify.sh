#!/usr/bin/env bash
# verify.sh — canonical verification command for the router repo.
#
# Runs the four gates that define "green" in this project:
#   1. Sample eval        — joint action+type accuracy on the 30 gold rows
#   2. Edge suite         — 44 adversarial/personalization cases
#   3. pytest smoke       — 8 unit tests
#   4. Determinism        — output.csv must be byte-identical across runs
#
# Usage:  bash scripts/verify.sh          (full battery)
#         bash scripts/verify.sh --fast    (eval + edge only)
#
# Exit code 0 = all selected gates pass. Any failure prints a marker line
# starting with "GATE FAIL" and exits non-zero.

set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

FAST="${1:-}"
FAILED=0

gate() {
    local name="$1"
    shift
    echo "── $name"
    if "$@"; then
        echo "   ✔ $name passed"
    else
        echo "   ✘ $name FAILED"
        FAILED=1
    fi
}

# Gate 1: sample eval — require 100% joint (the gold contract)
gate "sample eval (100% joint)" \
    bash -c '.venv/bin/python code/evaluation/main.py --dataset dataset 2>&1 | grep -q "joint accuracy     : 100.00%"'

if [ "$FAST" != "--fast" ]; then
    # Gate 2: adversarial edge suite (74 cases — 44 original + P1-12 QR/link
    # payment-threat + P1-13 injection framing + P1-14 reassurance/metadata +
    # pure-injection mutation-gap closure + P1-15 red-team families/safe-domain
    # + P1-16 unicode/zero-width + M1 risk-before-urgency)
    gate "edge suite (74/74)" \
        bash -c '.venv/bin/python code/tests/test_edge_cases.py 2>&1 | grep -q "74 passed, 0 failed"'

    # Gate 3: pytest (79 tests: router/adapt/learning-layer/calibration +
    # 10 properties + 3 fuzz + 8 boundary + 5 stress + 15 P1-17 adversarial
    # + 15 P1-19 P6 exploits + 5 P1-21 evidence retrieval)
    gate "pytest (79 passed)" \
        bash -c '.venv/bin/python -m pytest code/tests -q 2>&1 | grep -q "79 passed"'

    # Gate 3b: mutation testing — injected bugs must be caught (kill rate 7/7)
    gate "mutation (7/7 killed)" \
        bash -c '.venv/bin/python code/tests/test_mutation.py 2>&1 | grep -q "MUTATION KILL RATE: 7/7"'

    # Gate 4: determinism — two runs must produce byte-identical output
    echo "── determinism (output.csv byte-identical)"
    .venv/bin/python code/main.py --dataset dataset --output /tmp/verify_out_1.csv --trace /tmp/verify_trace_1.jsonl >/dev/null 2>&1
    .venv/bin/python code/main.py --dataset dataset --output /tmp/verify_out_2.csv --trace /tmp/verify_trace_2.jsonl >/dev/null 2>&1
    if cmp -s /tmp/verify_out_1.csv /tmp/verify_out_2.csv; then
        echo "   ✔ determinism passed"
        # also compare against the committed output.csv
        if cmp -s /tmp/verify_out_1.csv output.csv; then
            echo "   ✔ committed output.csv matches"
        else
            echo "   ✘ committed output.csv DIVERGES from fresh run (regenerate)"
            FAILED=1
        fi
    else
        echo "   ✘ determinism FAILED (runs differ)"
        FAILED=1
    fi
    rm -f /tmp/verify_out_1.csv /tmp/verify_out_2.csv /tmp/verify_trace_1.jsonl /tmp/verify_trace_2.jsonl
fi

echo ""
if [ "$FAILED" -eq 0 ]; then
    echo "VERIFY: ALL GATES PASS"
    exit 0
else
    echo "VERIFY: GATE FAILURES PRESENT"
    exit 1
fi
