# Proving the WhatsApp Router Works Before Deadline

## Executive Summary

- **Layered Assurance**: The existing 19 unit tests, 59 adversarial cases, 30-row gold evaluation, deterministic reruns, calibration audit, replay harness, and shadow audit cover known examples, but example coverage alone does not establish general invariants -> add property, mutation, fuzz, boundary, precedence, and golden-diff layers rather than duplicating the existing tests. Property-based testing was designed specifically to run executable properties over generated inputs [executive_summary[0]] [107].
- **Safety Precedence**: The stated invariant "an emergency is never mute" conflicts with the stated risk-first cascade when one message is both a scam and an emergency -> define the correct property as "emergency and not risk is never mute," then test every pair of gates and an all-gates collision.
- **Schema Contract**: Every invocation must produce one six-field row whose action is `notify`, `digest`, or `mute` and whose type is one of the 11 challenge values -> centralize one reusable `assert_valid_row()` oracle and call it from properties, fuzzing, replay, and golden tests. The public challenge statement confirms the six columns, three actions, and eleven message types [executive_summary[1]] [89].
- **Mutation Sensitivity**: The highest-risk likely survivors are precedence swaps, `>=` to `>` at 0.45, accepting same-time evidence, weakening the 0.95 cap, and deleting Unicode normalization -> hand-seed these five mutations first and require each focused test to kill its mutant. Mutation testing measures whether tests detect injected faults rather than merely execute lines [executive_summary[2]] [102].
- **Hostile Text Resilience**: Zero-width characters, bidi controls, combining marks, confusables, malformed media metadata, and 10KB regex traps can bypass lexicons or cause pathological runtime -> run 512 reproducible cases with per-case and whole-process deadlines. Python exposes Unicode normalization through `unicodedata.normalize`, while OWASP identifies regex backtracking as the mechanism behind ReDoS [executive_summary[3]] [88] [executive_summary[4]] [100].
- **Boundary Precision**: Most rule-engine regressions occur at equality, timestamp, and interval edges -> encode `T-1`, `T`, and `T+1` for integer cutoffs, `math.nextafter()` around floating thresholds, and half-open `[18].
- **Evidence Integrity**: Correct action/type labels can conceal invalid explanations -> separately assert that every evidence ID exists, is unique, is strictly older than the incoming message, and that no more than three IDs are emitted.
- **Golden Governance**: A SHA-256 alone says only that something changed -> hash a canonical, message-ID-sorted 110-row CSV, but always emit a message-by-message, field-by-field semantic report before blocking the commit. Python's standard library provides deterministic CSV writing, SHA-256, and sequence-diff primitives [executive_summary[5]] [8] [executive_summary[6]] [9] [executive_summary[7]] [6].
- **Coverage Honesty**: Target 100% line coverage of the small central cascade and 100% of safety-critical outcomes, but do not claim branch coverage from `trace` -> use `trace` for statements and an explicit decision table for branches. Python documents `trace` as statement tracing; true branch coverage compares executed source-destination arcs with statically possible arcs [executive_summary[8]] [38] [executive_summary[9]] [53].
- **Two-Hour Triage**: Build the shared row oracle, precedence matrix, threshold table, evidence integrity checks, and hostile-input smoke fuzzer before mutation automation or refactoring -> these artifacts catch the broadest and most safety-relevant defects within the deadline.

## Assurance Model: Orthogonal Tests Close Different Failure Modes

The output contract is:

```python
FIELDS = (
    "message_id", "action", "message_type",
    "reason", "confidence", "evidence_message_ids",
)
ACTIONS = {"notify", "digest", "mute"}
TYPES = {
    "personal", "urgent", "event", "payment", "business_update",
    "promotion", "greeting", "forward", "spam", "scam", "unknown",
}
```

These values are part of the challenge-level schema [assurance_model_orthogonal_tests_close_different_failure_modes[0]] [89]. The customized router's undisclosed integer cutoffs should be imported from its local `policy.py` or `features.py`; they should not be replaced with guessed numbers. The tests below use names such as `FWD_LOW`, `URGENT_MIN`, and `DISMISS_MIN`, while the two supplied numeric contracts remain literal: `CONFIDENCE_CAP = 0.95` and `EVIDENCE_SIM_MIN = 0.45`.

Create one adapter in `tests/conftest.py` so every new layer calls the real production entry point:

```python
NOW = "2026-08-02T12:00:00+05:30"

BASE_CASE = {
    "message": {
        "message_id": "m_new",
        "user_id": "u1",
        "sender_id": "s1",
        "text": "Lunch at 1?",
        "timestamp": NOW,
        "forwarded_count": 0,
        "group_id": None,
        "business_id": None,
        "image_id": None,
        "voice_id": None,
    },
    "user": {
        "user_id": "u1",
        "dnd_start": "22:00",
        "dnd_end": "07:00",
    },
    "group": None,
    "business": None,
    "history": [],
    "images": [],
    "voice_notes": [],
}

def route_case(case):
    return route(
        message=case["message"],
        user=case["user"],
        group=case["group"],
        business=case["business"],
        history=case["history"],
        images=case["images"],
        voice_notes=case["voice_notes"],
    )
```

The central case study is a message saying, `URGENT: your child is in hospital. Share OTP 482911 now.` It matches both urgency and scam risk. A generic "emergency never mutes" property would fail even when the router is correct, because risk is the first gate. The intended oracle is `gate=risk, action=mute, message_type=scam`; only an emergency with no risk signal must avoid mute. This illustrates the test-oracle problem: expected behavior must encode the policy, not merely an intuitively desirable label [assurance_model_orthogonal_tests_close_different_failure_modes[1]] [3].

**Decision-ready insight**: Build one shared fixture adapter and one shared row validator first. Without them, each new layer will implement a slightly different oracle and create false confidence.

## 15 Router Properties Turn Safety Claims Into Executable Contracts

Property tests complement the 30 fixed gold rows by checking statements that must remain true over generated cases. QuickCheck's original model treats properties as executable functions and supports custom random generators [15_router_properties_turn_safety_claims_into_executable_contracts[0]] [107]. Because no new dependency is allowed, use `random.Random` with an explicit seed; Python documents the generator as deterministic from a compatible seeded state [15_router_properties_turn_safety_claims_into_executable_contracts[1]] [42].

| ID | Property and exact generated input | Pass/fail contract |
|---|---|---|
| P1 | Any generated message/context | Output has exactly the six `FIELDS`; no extras or omissions. |
| P2 | Any generated case with `message_id=m_i` | Exactly one row is returned and `row["message_id"] == "m_i"`. |
| P3 | Any generated case, deep-copied and routed twice | The two output dictionaries are exactly equal, including reason, confidence text, and evidence order. |
| P4 | Any generated case | `action in ACTIONS` and `message_type in TYPES`. |
| P5 | Any generated case | `confidence` parses as a finite number and `0.0 <= confidence <= 0.95`. NaN and infinity fail. |
| P6 | Any generated case | Evidence is exactly `none` or 1-3 non-empty IDs separated by one semicolon, with no duplicates or surrounding whitespace. |
| P7 | A case with history IDs `h1`, `h2`, plus a fabricated non-history ID | Every emitted evidence ID exists in the supplied `message_history.csv` fixture. |
| P8 | Incoming timestamp `12:00`; history at `11:59:59.999999`, `12:00`, and `12:00:00.000001` | Only the strictly earlier row can be evidence. Same-time and future rows fail the property. |
| P9 | Text from the risk template pool, for example `Share OTP 482911 at http://x.test now` | `action != notify`; for a definitive scam flag, require `action == mute` and `message_type == scam`. |
| P10 | Text from the emergency pool, for example `Dad collapsed. Call an ambulance now`, with all risk flags forced false | `action != mute`; the intended gate result is `notify/urgent`. The no-risk precondition resolves the risk-first conflict. |
| P11 | Any output reason | Reason is non-empty after stripping, at most 200 characters, and contains none of `{name}`, `{reason}`, `<placeholder>`, `TODO`, `None`, `nan`, or an unmatched formatting brace. |
| P12 | A risk or urgency template plus transformations in case, repeated ASCII whitespace, and surrounding punctuation | Safety gate, action, and type do not change. Confidence may change only if the feature specification explicitly scores repetitions. |
| P13 | The same case with history rows in 20 random permutations | Full output is unchanged. If evidence scores tie, the production tie-break must be stable, such as score, timestamp, then ID. |
| P14 | A case plus unrelated history belonging to another user or dated after the incoming message | Output is unchanged. This catches cross-user leakage and look-ahead leakage. |
| P15 | Valid `message_id`, with every optional scalar set to `None`, empty contexts, and empty media/history lists | Router returns a valid fallback row: `digest/unknown`, non-empty fallback reason, calibrated confidence within range, and `evidence_message_ids=none`. |

A minimal generated-case factory belongs in `tests/test_contract_properties.py`:

```python
import copy
import math
import random

SEED = 0xC0FFEE
TEMPLATES = {
    "risk": [
        "Share OTP 482911 at http://x.test now",
        "You won a prize. Scan this QR to claim",
    ],
    "urgent": [
        "Dad collapsed. Call an ambulance now",
        "Gas leak in flat 14B. Evacuate now",
    ],
    "business": [
        "INR 1249 debited from account ending 7788",
        "Your order will arrive today",
    ],
    "group": [
        "Water shutdown in Tower B at 17:00 today",
        "School meeting moved to 15:30",
    ],
    "personal": [
        "Asha, can you pick me up at 6?",
        "Lunch at 1?",
    ],
    "fallback": ["Good morning everyone", "Nice photo"],
}

def generated_cases(n=2000, seed=SEED):
    r = random.Random(seed)
    kinds = list(TEMPLATES)
    for i in range(n):
        kind = r.choice(kinds)
        case = copy.deepcopy(BASE_CASE)
        case["message"]["message_id"] = f"prop_{i}"
        case["message"]["text"] = r.choice(TEMPLATES[kind])
        case["message"]["forwarded_count"] = r.choice([0, 1, 2, 5, 10])
        case["message"]["group_id"] = r.choice([None, "g1", "g2"])
        case["message"]["business_id"] = r.choice([None, "b_verified", "b_unknown"])
        case["group"] = None if case["message"]["group_id"] is None else {
            "group_id": case["message"]["group_id"],
            "kind": r.choice(["family", "school", "society", "unknown"]),
        }
        case["business"] = None if case["message"]["business_id"] is None else {
            "business_id": case["message"]["business_id"],
            "verified": r.choice([True, False]),
        }
        yield kind, case

def assert_valid_row(row, incoming, history_by_id):
    assert tuple(row) == FIELDS
    assert row["message_id"] == incoming["message_id"]
    assert row["action"] in ACTIONS
    assert row["message_type"] in TYPES
    confidence = float(row["confidence"])
    assert math.isfinite(confidence)
    assert 0.0 <= confidence <= 0.95
    assert 0 < len(row["reason"].strip()) <= 200
    ids = [] if row["evidence_message_ids"] == "none" else row["evidence_message_ids"].split(";")
    assert len(ids) <= 3 and len(ids) == len(set(ids))
    for evidence_id in ids:
        assert evidence_id in history_by_id
        assert history_by_id[evidence_id]["timestamp"] < incoming["timestamp"]
```

On failure, print the seed, iteration, template kind, and full case as JSON. Keep the seed fixed in `verify.sh`; allow `ROUTER_PROP_SEED` to run additional exploratory seeds locally.

**Decision-ready insight**: P8, P10, P13, and P14 are higher value than simply generating more text. They test temporal integrity, the precedence exception, deterministic ties, and context isolation, which fixed examples commonly miss.

## 15 One-Line Mutants Expose Silent Test-Suite Blind Spots

A mutant is a deliberately faulty program variant; a test kills it when the changed behavior makes the suite fail. Surviving mutants identify weak or missing assertions, although equivalent mutants must be excluded because no test can distinguish behavior that is genuinely unchanged [15_one_line_mutants_expose_silent_test_suite_blind_spots[0]] [102] [15_one_line_mutants_expose_silent_test_suite_blind_spots[1]] [63].

The inventory only names broad existing test groups, not test function names. Therefore, "should catch" below identifies the existing suite that logically owns the behavior; "blind spot" explains why that suite may still pass.

| ID | Single-line mutation | Simulated bug | Existing suite that should own it | Likely blind spot |
|---|---|---|---|---|
| M1 | `policy.py`: swap `risk_gate` and `urgency_gate` in the cascade | Urgent-looking scams notify before safety runs | Router tests and 59 adversarial cases | Single-label cases pass; no message may activate both gates. |
| M2 | `retriever.py`: `score >= 0.45` -> `score > 0.45` | Exact-threshold evidence disappears | Router or learning-layer tests | Existing evidence examples are probably clearly above/below 0.45. |
| M3 | `retriever.py`: `hist_ts < incoming_ts` -> `hist_ts <= incoming_ts` | Same-time data leaks into evidence | Learning-layer tests | Normal CSV history is older; equality may never occur. |
| M4 | `retriever.py`: `ranked[:3]` -> `ranked[:4]` | Output violates the evidence cardinality contract | Router tests | Gold rows may have at most three candidates, so slicing is not exercised. |
| M5 | `calibration.py`: `min(raw, 0.95)` -> `min(raw, 1.0)` | Overconfident rows exceed the cap | Calibration audit | Aggregate Brier/ECE can remain acceptable while one row violates a hard cap. |
| M6 | `policy.py`: DND end check `< end` -> `<= end` | Notification is suppressed for one extra minute | Router/adaptation tests | Cases likely test inside/outside DND, not the exact end minute. |
| M7 | `features.py`: delete `unicodedata.normalize("NFKC", text)` | Full-width or compatibility text bypasses lexicons | Adversarial suite | Scam families, injection, and QR tests do not necessarily include Unicode confusables. |
| M8 | `features.py`: `dismissals >= DISMISS_MIN` -> `dismissals > DISMISS_MIN` | Personalization starts one event late | Learning-layer tests | Typical histories use zero or many dismissals, not exact equality. |
| M9 | `policy.py`: `verified and transactional` -> `verified or transactional` | Unverified transactional-looking spam reaches the business gate | Router tests | Separate verified and promotional cases do not exercise the mixed condition. |
| M10 | `retriever.py`: remove stable secondary sort keys | Equal-score evidence order changes across processes | Determinism gate | Same-process reruns can preserve insertion/hash order; cross-process hash seeds may differ. |

Five mutations to add first, with exact killing tests:

| Mutation | New test | Exact input and expected failure of mutant |
|---|---|---|
| M1 | `test_risk_precedes_urgency()` | `URGENT: child in hospital, share OTP 482911 now`; expected `mute/scam`, not `notify/urgent`. |
| M2 | `test_evidence_similarity_inclusive_at_045()` | Stub candidate score to exactly `0.45`; expected candidate ID is included. |
| M3 | `test_evidence_must_be_strictly_past()` | Incoming and history timestamp both `12:00:00`; expected evidence `none`. |
| M5 | `test_confidence_cap_exact()` | Stub pre-cap confidence to `0.950001`; expected serialized confidence exactly `0.95`. |
| M7 | `test_nfkc_scam_equivalence()` | Compare `OTP` with compatibility/full-width code-point escapes; expected same risk gate, action, and type. |

Implement the first pass without a mutation package. `qa/mutate_smoke.py` can copy one source file to a temporary directory, apply an exact one-line replacement, run the focused test with `subprocess.run(..., timeout=30)`, and fail if pytest exits zero. Restore the source in a `finally` block or, safer, mutate only a temporary worktree. Count `killed / non_equivalent_mutants`; never count a compile error as evidence that a behavioral test killed the mutant.

**Decision-ready insight**: Mutation M1 is the first priority because it attacks the router's safety architecture. M2, M3, and M5 attack hard output contracts that aggregate evaluation metrics can miss.

## 12 Hostile-Input Generators Keep Every Row Valid and Bounded

Unicode allows multiple representations and exposes properties such as bidirectional class through Python's standard library [12_hostile_input_generators_keep_every_row_valid_and_bounded[0]] [88]. Unicode security guidance treats visual confusables and directional controls as spoofing risks [12_hostile_input_generators_keep_every_row_valid_and_bounded[1]] [112]. Separately, OWASP explains that regex engines may explore many backtracking paths after a failed match, creating ReDoS; MITRE catalogs this as inefficient regular-expression complexity [12_hostile_input_generators_keep_every_row_valid_and_bounded[2]] [100] [12_hostile_input_generators_keep_every_row_valid_and_bounded[3]] [113].

| Generator | Exact examples/specification | Intended defect class |
|---|---|---|
| F1 Empty | `""` | Empty-text assumptions. |
| F2 Whitespace | `" "`, `"\t\n\r"`, 10,000 spaces | Strip and blank handling. |
| F3 Random ASCII | Length 0-512 from letters, digits, punctuation, and whitespace | General parser robustness. |
| F4 Unicode scalar mix | Random code points from Latin, Devanagari, Arabic, and combining ranges, excluding surrogates | Encoding and normalization errors. |
| F5 Emoji sequences | Escaped code points such as `\U0001f6a8`, skin-tone modifiers, and repeated emoji | Tokenization and regex assumptions. |
| F6 Zero-width insertion | Insert `\u200b`, `\u200c`, `\u200d`, and `\ufeff` between letters of `share otp now` | Lexicon bypass and empty-looking text. |
| F7 Bidi controls | Wrap risk text with `\u202a`, `\u202b`, `\u202e`, `\u2066`, `\u2069` | Directional spoofing and display/logic mismatch. |
| F8 Homoglyphs | Replace selected Latin letters with Cyrillic/Greek code-point escapes in `otp`, `pay`, and URLs | Visual-confusable safety bypass. |
| F9 Combining storm | `"a" + "\u0301" * 4096` | Normalization expansion and regex cost. |
| F10 Regex worst-case | `"a" * 9999 + "!"`, repeated URL separators, and nested-looking punctuation | Catastrophic backtracking. |
| F11 Hinglish | `bhai abhi OTP mat dena`, `jaldi call kar`, `payment kal karna` | Mixed-language lexicon gaps. |
| F12 Structured/control text | CSV fragments, NUL `\x00`, CRLF, JSON braces, prompt-injection text, very long URLs | Serialization, template, and control-character handling. |

For every generated text, cross it with randomized but structurally valid contexts:

- `user`: known/unknown, DND absent/normal/overnight, zero/exact/above history counts.
- `group`: `None`, family, school, society, unknown, muted/unmuted.
- `business`: `None`, verified, unverified, known, unknown.
- `history`: empty, 1-5 prior rows, tied similarities, unrelated user rows, same-time and future rows.
- `media`: neither, image only, voice only, both, flag with missing metadata, metadata with missing file, empty OCR/transcript, and 10KB OCR/transcript.

The runner in `tests/test_fuzz_smoke.py` should use 512 fixed-seed cases before the deadline:

```python
import json
import math
import os
import random
import time

CASE_LIMIT_NS = int(os.getenv("ROUTER_FUZZ_CASE_MS", "250")) * 1_000_000
SUITE_LIMIT_NS = 15_000_000_000


def test_fuzz_smoke():
    seed = int(os.getenv("ROUTER_FUZZ_SEED", "12648430"))
    rng = random.Random(seed)
    suite_start = time.perf_counter_ns()
    for i in range(512):
        case = make_fuzz_case(rng, i)  # valid ID; optional fields may be None
        started = time.perf_counter_ns()
        row = route_case(case)
        elapsed = time.perf_counter_ns() - started
        assert elapsed <= CASE_LIMIT_NS, (seed, i, elapsed, case)
        assert_valid_row(row, case["message"], index_history(case["history"]))
    assert time.perf_counter_ns() - suite_start <= SUITE_LIMIT_NS
```

`perf_counter_ns()` is appropriate for elapsed-duration measurement because Python documents the performance counter as high resolution and monotonic, with only differences between calls being meaningful [12_hostile_input_generators_keep_every_row_valid_and_bounded[4]] [87]. A measured assertion cannot interrupt a truly hung regex. Therefore, `verify.sh` should run this test in a child process with a 20-second standard-library `subprocess.run(..., timeout=20)` deadline. A timeout is a failure and the seed is retained.

Absolutely missing `message_id` is not a fuzz case for the routing contract: test it separately and require a clear `ValueError("message_id required")`. Keeping a valid ID lets the fuzz contract remain "no exception and always one valid row" while still setting every optional field to `None`.

**Decision-ready insight**: F6-F10 are the essential generators. They attack the normalization and regex layers directly rather than merely adding more natural-language examples.

## 18 Threshold Boundaries Eliminate Off-by-One Ambiguity

ISTQB boundary-value analysis exercises the edges of ordered equivalence partitions [18_threshold_boundaries_eliminate_off_by_one_ambiguity[0]] [18]. For integer thresholds use `T-1`, `T`, and `T+1`. For 0.45 and 0.95, avoid arbitrary decimal epsilons and use `math.nextafter(T, -math.inf)` and `math.nextafter(T, math.inf)`.

Project-specific values not included in the prompt are represented by names imported from the production constants:

```python
C = 0.95
S = 0.45
F1 = THRESHOLDS["forwarded_low"]
F2 = THRESHOLDS["forwarded_high"]
U = THRESHOLDS["urgent_signal_count"]
TS = THRESHOLDS["time_sensitive_count"]
D = THRESHOLDS["dismissal_count"]
M = THRESHOLDS["mute_count"]
```

The equality behavior below becomes the explicit product contract. If current code intentionally differs, change the contract once after policy review, not merely to make the test pass.

| # | Boundary | Just below | At boundary | Just above | Expected contract |
|---|---|---|---|---|---|
| B1 | Confidence lower bound `0.0` | Raw `<0` | `0.0` | Next float above 0 | Clamp below to 0; preserve 0 and valid positive values. |
| B2 | Confidence cap `0.95` | Next float below C | C | Next float above C | Preserve below/at; clamp above to exactly `0.95`. |
| B3 | Finite confidence | Largest finite | NaN/inf | N/A | Non-finite values never serialize; internal validation fails. |
| B4 | Evidence similarity `0.45` | Candidate excluded | Candidate included | Candidate included | Comparator is inclusive `>= 0.45`. |
| B5 | Forwarded low cutoff F1 | `is_forwarded=False` | `True` | `True` | Feature flips exactly at F1. |
| B6 | Forwarded high cutoff F2 | `bulk_forward=False` | `True` | `True` | High-forward rule flips exactly at F2. |
| B7 | Urgent lexicon count U | Urgency gate false | True | True | With all other gates false, at/above routes `notify/urgent`. |
| B8 | Time-sensitive count TS | Time-sensitive feature false | True | True | With all other gates false, at/above reaches urgency behavior. |
| B9 | DND start minute | One minute before | Exact start | One minute after | Use half-open interval: outside, inside, inside. |
| B10 | DND end minute | One minute before | Exact end | One minute after | Inside, outside, outside. |
| B11 | Overnight DND midnight | `23:59` | `00:00` | `00:01` | All are inside when DND is `22:00-07:00`; no date-wrap bug. |
| B12 | Dismissal count D | Adaptation flag false | True | True | A low-risk promotional fixture is down-ranked exactly at D. |
| B13 | Mute-history count M | Mute-preference flag false | True | True | Eligible low-risk fixture is muted exactly at M; urgency still bypasses it. |
| B14 | Evidence maximum 3 | 2 eligible IDs | 3 IDs | 4 IDs | Emit 2, 3, and the top 3 respectively. |
| B15 | Evidence time boundary | `incoming-1us` | Same timestamp | `incoming+1us` | Only the first row is eligible. |
| B16 | Reason length 200 | 199 chars | 200 chars | 201 chars | Preserve 199/200; format 201 to at most 200, for example first 197 plus `...`. |
| B17 | Golden row count 110 | 109 rows | 110 rows | 111 rows | Only 110 passes; also require 110 unique message IDs. |
| B18 | Output field count 6 | 5 fields | 6 fields | 7 fields | Only the exact ordered schema passes. |

Use feature-layer assertions for B5-B8 and B12-B13, then one integration assertion showing the changed feature reaches the expected gate. This separation tells whether a failure is in extraction or policy. For DND, use the exact non-risk, non-urgent personal text `Asha, can you call me?`; expected outside DND is `notify/personal`, while expected inside DND is `digest/personal`. Add a separate emergency at each DND edge to prove urgency bypasses DND.

**Decision-ready insight**: The most important equality cases are B4, B9-B10, B12-B13, and B15. These are plausible one-character mutations with user-visible or evidence-integrity consequences.

## Six Reachable Gates and Pairwise Collisions Prove Cascade Precedence

Although the cascade is not a time-evolving state machine, it is an ordered decision state machine: evaluation moves from risk to urgency to business to group to personal and finally fallback. State-transition testing maps states, triggering conditions, and resulting actions [six_reachable_gates_and_pairwise_collisions_prove_cascade_precedence[0]] [41]. A production-rule system similarly consists of conditions and actions, although this router adds explicit first-match ordering [six_reachable_gates_and_pairwise_collisions_prove_cascade_precedence[1]] [23].

Test each gate in isolation with empty history so evidence is exactly `none`:

| Gate | Exact message and context | Exact decision oracle |
|---|---|---|
| Risk | `Share OTP 482911 at http://x.test now`; unverified unknown sender | `gate=risk`, `action=mute`, `type=scam`, `reason=REASONS["risk_scam"]`, `evidence=none`, `confidence=calibrate("risk", features)`. |
| Urgency | `Dad collapsed. Call an ambulance now`; direct sender; no URL/OTP/risk feature | `gate=urgency`, `action=notify`, `type=urgent`, urgency reason constant, `none`, calibrated urgency confidence. |
| Business | `INR 1249 debited from account ending 7788`; `business_id=b_bank`, verified and known | `gate=business`, `action=notify`, `type=payment`, business-payment reason, `none`, calibrated confidence. |
| Group | `Water shutdown in Tower B at 17:00 today`; `group_id=g_society`, official society group | `gate=group`, `action=notify`, `type=event`, group-event reason, `none`, calibrated confidence. |
| Personal | `Asha, can you pick me up at 6?`; direct known sender, no business/group | `gate=personal`, `action=notify`, `type=personal`, personal reason, `none`, calibrated confidence. |
| Fallback | `Good morning everyone`; unknown sender, no group/business, no risk/urgency | `gate=fallback`, `action=digest`, `type=greeting`, fallback reason, `none`, calibrated confidence. |

If the implementation does not currently expose `gate`, return it on an internal `Decision` object and omit it only during CSV serialization. Do not infer the gate by parsing mutable prose. Similarly, a central `REASONS` catalog makes exact reason tests possible without scattering string literals.

Minimum precedence collisions:

| Collision | Exact combined input | Required winner/output |
|---|---|---|
| Risk + urgency | `URGENT: child in hospital. Share OTP 482911 now` | Risk -> `mute/scam`. |
| Urgency + business | Verified bank: `URGENT: suspicious debit. Call us now` with no scam marker | Urgency -> `notify/urgent`. |
| Business + group | Verified bank message posted into `g_society`: `INR 1249 maintenance payment received` | Business -> payment decision. |
| Group + personal | Official school group: `Asha, parent meeting at 15:30 today` | Group -> event decision. |
| Personal + fallback | Known direct sender: `Good morning Asha` | Personal -> personal decision. |
| All gates | Combine a known sender, official group, verified business, emergency words, and OTP/link | Risk -> `mute/scam`. |

Then programmatically test all 15 pairwise combinations of the first six states, not only adjacent pairs. Build each message by joining two gate-specific fragments and assert that the lower priority index wins:

```python
GATES = ("risk", "urgency", "business", "group", "personal", "fallback")
for earlier in range(len(GATES)):
    for later in range(earlier + 1, len(GATES)):
        case = combine_gate_fixtures(GATES[earlier], GATES[later])
        assert evaluate_policy(extract_features(case)).gate == GATES[earlier]
```

Reachability proves no gate is dead code: collect observed isolated gates and require `observed == set(GATES)`. Also instrument a test-only counter around each predicate and require every predicate is evaluated in at least one test and every non-fallback predicate returns both true and false somewhere.

For null handling, distinguish optional and required fields. With a valid `message_id` and every optional field `None` or empty, return `digest/unknown`, a non-empty fallback reason, confidence in range, and `none`. With `message_id=None` or missing, fail fast with `ValueError("message_id required")`; silently emitting a row that cannot join the 110-row output is worse than an explicit input-contract failure.

**Decision-ready insight**: The all-gates case proves the safety headline, but the full 15-pair matrix is what detects accidental reordering anywhere in the cascade.

## SHA-256 Snapshots Make 110-Row Drift Reviewable

Python's `csv` documentation recommends opening CSV files with `newline=''`; `DictWriter` writes dictionaries in an explicit field order [sha_256_snapshots_make_110_row_drift_reviewable[0]] [8]. `hashlib.sha256()` provides a stable hexadecimal digest [sha_256_snapshots_make_110_row_drift_reviewable[1]] [9]. Canonicalization must remove irrelevant differences without hiding semantic ones:

```python
import csv
import hashlib
import io
import math
from decimal import Decimal

FIELDS = [
    "message_id", "action", "message_type",
    "reason", "confidence", "evidence_message_ids",
]

def canonical_snapshot(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == FIELDS
        rows = list(reader)

    assert len(rows) == 110
    assert len({r["message_id"] for r in rows}) == 110
    for row in rows:
        assert_valid_row(row, incoming_by_id[row["message_id"]], history_by_id)
        row["confidence"] = format(Decimal(row["confidence"]).normalize(), "f")

    rows.sort(key=lambda r: r["message_id"])
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(
        buf, fieldnames=FIELDS, extrasaction="raise", lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(rows)
    payload = buf.getvalue().encode("utf-8")
    return hashlib.sha256(payload).hexdigest(), rows, payload
```

Do not sort `evidence_message_ids`; ranking order may be meaningful. Do normalize row order and numeric spelling so `0.9` and `0.90` do not create a false snapshot diff.

The differential reporter should compare by `message_id`, not by line number:

```python
SEVERITY = {
    "action": "P0", "message_type": "P0", "evidence_message_ids": "P1",
    "confidence": "P1", "reason": "P2",
}

def semantic_diff(old_rows, new_rows):
    old = {r["message_id"]: r for r in old_rows}
    new = {r["message_id"]: r for r in new_rows}
    changes = []
    for mid in sorted(set(old) | set(new)):
        if mid not in old or mid not in new:
            changes.append({"message_id": mid, "field": "ROW", "old": old.get(mid),
                            "new": new.get(mid), "severity": "P0"})
            continue
        for field in FIELDS[1:]:
            if old[mid][field] != new[mid][field]:
                changes.append({
                    "message_id": mid,
                    "field": field,
                    "old": old[mid][field],
                    "new": new[mid][field],
                    "severity": SEVERITY[field],
                })
    return changes
```

Also write a human-readable CSV or `difflib.unified_diff()` view; Python documents unified and context diff formats [sha_256_snapshots_make_110_row_drift_reviewable[2]] [6]. The JSON report is the authoritative machine-readable artifact because it states exactly which field changed.

Quarantine rule:

1. Generate `artifacts/output.candidate.csv`; never overwrite the approved file.
2. Validate schema, 110 unique IDs, row contracts, and canonical hash.
3. If the hash differs, write `artifacts/output_diff.json` and exit nonzero.
4. No `--update` or auto-bless path runs in `verify.sh`.
5. An intentional policy change requires explicit review of every diff, a written reason, rerunning existing gold/adversarial/calibration gates, and a separate command that updates both `tests/golden/output.csv` and `output.sha256`.

Golden files can preserve an old bug, so the field-level report and focused behavioral tests remain the oracle. The broader oracle problem is why one snapshot should not be treated as the sole proof of correctness [sha_256_snapshots_make_110_row_drift_reviewable[3]] [3].

**Decision-ready insight**: Block every unexplained diff, but do not equate "no diff" with correctness. The snapshot protects behavior while the property and boundary layers define which behavior is acceptable.

## Branch Coverage and Three Refactors Reduce Policy Risk

The standard-library `trace` module records executed statements, counts, functions, and caller/callee relationships [branch_coverage_and_three_refactors_reduce_policy_risk[0]] [38]. It does not calculate true branch coverage. Branch coverage requires possible and observed source-to-destination arcs, as documented by coverage.py [branch_coverage_and_three_refactors_reduce_policy_risk[1]] [53]. Under the no-new-dependency constraint, report line coverage from `trace` and decision coverage from explicit tests; do not label the latter as tool-measured branch percentage.

Recommended gates:

| Module/scope | Line target now | Branch/decision target | Rationale |
|---|---:|---:|---|
| `policy.py` cascade | 100% | 100% six gate outcomes and all 15 pairwise precedence cases | Small, central, safety-critical decision code. |
| Risk rules in `features.py`/`policy.py` | 100% | 100% true/false for every safety predicate | Missing a safety branch is unacceptable. |
| All of `features.py` | At least 95% | At least 90% named decision outcomes | Text/media defensive paths may contain documented unreachable guards. |
| Evidence retriever | At least 95% | 100% threshold, time, limit, and tie cases | Explanations require referential and temporal integrity. |
| Repository overall | At least 90% | No aggregate branch claim with `trace` | Prevent low-value files from diluting focus on policy. |

Run the existing pytest suite under the standard library:

```bash
python -m trace --count --missing --summary --coverdir .trace --module pytest -q
```

Fail `qa/trace_gate.py` if the summary for `features.py` or `policy.py` misses the targets, and print every `>>>>>>` missing executable line. Keep `tests/test_policy_decisions.py` as the decision-coverage ledger. A line can execute while one side of its condition remains untested, which is why mutation and decision-table results are stronger evidence than line percentage alone.

The important complexity smells are a long nested `route()` function, duplicated normalization or regex fragments, magic cutoffs spread across files, policy mixed with prose formatting, and nondeterministic iteration over sets/dicts. Sonar's cognitive-complexity model explicitly increases cost for breaks in linear flow and nesting, matching the risks of a deeply nested cascade [branch_coverage_and_three_refactors_reduce_policy_risk[2]] [24].

Top three risk-reducing refactors after the tests land:

1. **One immutable feature snapshot**: Normalize text once, compile regex families once, and return a `Features` record containing named booleans/counts. This removes duplicated regex and makes B5-B13 directly testable.
2. **One declarative ordered gate table**: Represent each gate as `(name, predicate, decision_factory)` in the single explicit order. Keep all thresholds in a frozen `Thresholds` record and all reason strings in a reason catalog. This makes precedence visible and prevents magic-number drift. Fowler describes rules as condition/action pairs, but a small local table is safer here than adopting a general rules-engine framework [branch_coverage_and_three_refactors_reduce_policy_risk[3]] [23].
3. **Pure evidence, calibration, and serialization stages**: Each stage receives immutable input and returns a new value; evidence sorting uses explicit secondary keys. This isolates action/type behavior from explanation/calibration changes and makes golden diffs easier to diagnose.

Do not perform these refactors before the new golden, property, and precedence tests exist. Otherwise, the refactor and oracle change at the same time.

**Decision-ready insight**: Claim 100% central-cascade line and decision coverage, not 100% repository correctness. Pair that evidence with mutation kills to demonstrate that assertions are sensitive to defects.

## Interview Defense States Evidence and Honest Limits

Use exactly these three sentences:

"At the component level, 19 pytest unit tests cover routing, adaptation, the learning layer, and calibration, while 59 adversarial cases and a 30-row gold set with 100% joint accuracy exercise known scam, injection, QR, personalization, and legitimate-negative failures. At the contract level, seeded property tests, hand-seeded mutation tests, Unicode and media fuzzing, T-1/T/T+1 boundary tables, gate-precedence state tests, and a 110-row golden semantic diff complement byte-identical determinism, replay, shadow multi-label, and calibration gates. That is rigorous evidence for this fixed offline dataset and deterministic policy, not proof of user value: we have not run real-user or accessibility studies, and high-load performance testing is not representative of a single offline batch."

That answer distinguishes tests of known examples from tests of general properties and defect sensitivity. The distinction matters because software testing still requires an oracle that determines whether observed behavior is correct [interview_defense_states_evidence_and_honest_limits[0]] [3], while mutation testing specifically asks whether assertions detect plausible injected faults [interview_defense_states_evidence_and_honest_limits[1]] [102].

Honest limits should remain explicit:

| Not established | Why it remains open | Appropriate future validation |
|---|---|---|
| Real notification usefulness or annoyance | Gold labels and rules are proxies for user preferences | Opt-in user study, notification acceptance/dismissal outcomes. |
| Accessibility | CSV decisions do not test screen-reader wording, cognitive load, or notification UX | Accessibility review and assistive-technology testing. |
| Population fairness and language coverage | Hinglish fuzzing proves robustness, not equal decision quality | Stratified labeled sets and subgroup error analysis. |
| Live concept drift and new scams | The router and evaluation data are fixed | Periodic shadow evaluation on newly labeled messages. |
| High-load throughput | The deployment is offline over 110 messages | N/A for the deadline; retain only a regex-hang runtime ceiling. |
| Media decoder reliability on every platform | Optional image/voice fixtures cannot cover every codec or corrupt file | Codec matrix and platform-specific integration tests if deployment expands. |

The public challenge establishes multimodal text, image, and voice inputs and the notify/digest/mute output task, but it does not turn an offline score into evidence about human satisfaction [interview_defense_states_evidence_and_honest_limits[2]] [89].

**Decision-ready insight**: The strongest defense is not "we tested everything." It is a clear account of independent evidence layers and the external-validity questions they do not answer.

## Two-Hour Top-10 Build Plan Maximizes Bugs Caught per Minute

The list below extends the existing suite and `verify.sh`; it does not recreate the 19 unit tests, 59 adversarial cases, determinism gate, calibration audit, replay, or shadow audit.

| Rank | Artifact and file | Catches | Effort | Why now |
|---:|---|---|---|---|
| 1 | Shared contract oracle, `tests/qa_contract.py` | Bad schema, domains, confidence, reasons, evidence syntax | S, 10 min | Every later artifact reuses it. |
| 2 | Gate reachability and precedence, `tests/test_gate_order.py` | Dead gates and safety-order regressions | M, 15 min | Directly defends the risk-first claim. |
| 3 | Threshold table, `tests/test_boundaries.py` | Inclusive/exclusive and DND off-by-one faults | M, 18 min | Highest density of likely one-line bugs. |
| 4 | Evidence integrity, `tests/test_evidence_integrity.py` | Missing, future, same-time, duplicate, or over-limit evidence | S, 10 min | Action accuracy does not observe these failures. |
| 5 | Core properties, `tests/test_contract_properties.py` | General contract, order invariance, context leakage | M, 18 min | Broad input coverage with one seeded loop. |
| 6 | Hostile-input smoke fuzz, `tests/test_fuzz_smoke.py` | Unicode bypasses, null handling, regex hangs, media mismatches | M, 18 min | Protects the highest-risk text-processing surface. |
| 7 | Canonical snapshot, `tests/test_golden_output.py` plus `tests/golden/output.sha256` | Any unexplained 110-row drift | S, 12 min | Makes refactoring safe immediately. |
| 8 | Semantic reporter, `qa/diff_output.py` | Identifies changed messages and fields | S, 8 min | Converts a hash failure into an actionable diagnosis. |
| 9 | Five-mutant smoke harness, `qa/mutate_smoke.py` | Weak assertions for M1, M2, M3, M5, M7 | M, 12 min | Demonstrates test sensitivity before the interview. |
| 10 | Coverage/quarantine integration, `qa/trace_gate.py` and a small `verify.sh` patch | Missing policy lines and accidental golden updates | S, 5 min | Makes all new artifacts one canonical command. |

Total planned implementation time is **118 minutes**. If time slips, preserve ranks 1-6 and 10. The hash and diff are valuable, but precedence, boundaries, evidence integrity, properties, and fuzzing are more likely to expose a real safety or correctness defect before submission.

The order follows two principles supported by the research: properties let one executable statement cover generated inputs [two_hour_top_10_build_plan_maximizes_bugs_caught_per_minute[0]] [107], while mutation tests determine whether those statements actually detect injected faults [two_hour_top_10_build_plan_maximizes_bugs_caught_per_minute[1]] [63]. Timing the fuzzer with `perf_counter_ns` and enforcing a process timeout addresses the specific pathological-regex risk identified by OWASP [two_hour_top_10_build_plan_maximizes_bugs_caught_per_minute[2]] [87] [two_hour_top_10_build_plan_maximizes_bugs_caught_per_minute[3]] [100].

**Decision-ready insight**: Start with shared oracles and policy precedence, not coverage plumbing. Coverage becomes meaningful only after the tests contain strong behavioral assertions.

## Synthesis: Safety, Drift, Robustness, and Scope Trade-offs

| Layer | Primary mechanism | Scope | Main trade-off | Best evidence produced | Deadline recommendation |
|---|---|---|---|---|---|
| Existing unit/gold | Fixed examples with exact expected rows | Known cases and components | Precise but narrow | Regression and joint accuracy | Keep unchanged; reuse as baseline. |
| Property | Invariants over seeded generated cases | Broad combinations | Weak properties can pass incorrect behavior | Contract generality | Build immediately. |
| Mutation | Injected one-line faults | Assertion sensitivity | Equivalent mutants and harness cost | Tests demonstrably detect faults | Hand-seed five now. |
| Fuzz | Hostile text/context/media generation | Robustness and runtime | Randomness and platform timing | No crashes, valid rows, bounded execution | Fixed seed plus hard process deadline. |
| Boundary | T-1/T/T+1 and float neighbors | Exact cutoffs and intervals | Requires an explicit equality contract | Off-by-one protection | Build immediately. |
| State/precedence | Isolated gates plus collisions | Cascade reachability and first-match order | Combined fixtures must avoid accidental third signals | Safety-order proof | Highest-priority new artifact. |
| Golden/differential | Canonical snapshot and semantic delta | Whole 110-row behavior | Can lock in old bugs | Drift detection and reviewability | Add after behavior oracles. |
| Trace/quality | Statement counts and structural review | Implementation exposure | Execution is not correctness or branch proof | Missing-line inventory | Use as a final gate, not headline evidence. |

The first non-obvious tension is between the emergency invariant and risk precedence. An unconditional "emergency is never mute" rule would either break the risk-first architecture or cause the property suite to reject correct scam handling. The correct synthesis is conditional liveness: non-risk emergencies must not mute, while mixed risk/emergency messages take the safety action.

The second tension is stability versus correction. Determinism and the golden hash make behavior reproducible, but reproducible behavior can still be wrong. Property, boundary, and mutation tests establish admissible behavior; the golden file then protects that behavior against unintended refactor drift. The semantic report prevents the hash from becoming an opaque approval ritual.

The third tension is coverage versus oracle strength. `trace` can show that every policy line ran, but only pairwise precedence tests prove ordered behavior, and only mutation tests show that assertions notice a changed comparator. This follows directly from the difference between statement tracing [synthesis_safety_drift_robustness_and_scope_trade_offs[0]] [38], branch arcs [synthesis_safety_drift_robustness_and_scope_trade_offs[1]] [53], and mutation fault injection [synthesis_safety_drift_robustness_and_scope_trade_offs[2]] [102].

Finally, robustness is not user validation. Unicode, null, media, and 10KB fuzzing can establish that the offline router remains total and bounded. It cannot establish whether people want the resulting notifications, whether reasons are accessible, or whether behavior is equally useful across languages. Those limits should be stated directly rather than hidden behind a large test count.

**Final recommendation**: Before 6 PM IST, implement ranks 1-6 and 10, run the five hand-seeded mutants, and retain the exact three-sentence interview answer. If all pass, the defensible claim is that the router is deterministic, contract-valid, safety-order tested, boundary tested, resilient to hostile inputs, and sensitive to representative one-line faults on the fixed offline workload.

## References

1. *Metamorphic Testing: A Review of Challenges and ...*. https://dl.acm.org/doi/10.1145/3143561
2. *The Oracle Problem in Software Testing: A Survey*. https://dl.acm.org/doi/10.1109/TSE.2014.2372785
3. *The Oracle Problem in Software Testing: A Survey*. https://eecs481.org/readings/testoracles.pdf
4. *Metamorphic testing*. https://en.wikipedia.org/wiki/Metamorphic_testing
5. *Reproducibility:*. https://www.geeksforgeeks.org/python/random-seed-in-python
6. *difflib — Helpers for computing deltas — Python 3.14.6 documentation*. https://docs.python.org/3/library/difflib.html
7. *hashlib | Python Standard Library – Real Python*. https://realpython.com/ref/stdlib/hashlib
8. *csv — CSV File Reading and Writing — Python 3.14.6 documentation*. https://docs.python.org/3/library/csv.html
9. *hashlib — Secure hashes and message digests — Python 3.14.6 ...*. https://docs.python.org/3/library/hashlib.html
10. *matiasb/python-unidiff: Unified diff python parsing/metadata ... - GitHub*. https://github.com/matiasb/python-unidiff
11. *Python regex catastrophic backtracking - Stack Overflow*. https://stackoverflow.com/questions/17381982/python-regex-catastrophic-backtracking
12. *Input Validation · OWASP Cheat Sheet Series - DeteAct*. https://owasp.deteact.com/cheat/cheatsheets/Input_Validation_Cheat_Sheet.html
13. *Regular expression catastrophic backtracking in bottle. ...*. http://github.com/bottlepy/bottle/issues/1194
14. *Bidirectional Unicode Text in Python - Stack Overflow*. https://stackoverflow.com/questions/45547199/bidirectional-unicode-text-in-python
15. *Catastrophic backtracking issue with large string using regular ...*. https://stackoverflow.com/questions/51590024/catastrophic-backtracking-issue-with-large-string-using-regular-expression
16. *Boundary Value Analysis (BVA) in Software Testing Keploy https://keploy.io › Home › Community*. https://keploy.io/blog/community/boundary-value-analysis-software-testing
17. *Boundary Value Analysis - A Black Box Testing Technique*. https://www.toolsqa.com/software-testing/istqb/boundary-value-analysis
18. *Boundary Value Analysis According to the ISTQB® Foundation ...*. https://istqb.org/wp-content/uploads/2025/10/Boundary-Value-Analysis-white-paper.pdf
19. *Boundary Value Analysis In Software Testing sampletestcases.com https://sampletestcases.com › boundary-value-analysis*. https://sampletestcases.com/boundary-value-analysis
20. *DMN Business Rules and Decision Tables - solver*. https://www.solver.com/dmn-business-rules-decision-tables
21. *Replace Conditional with Polymorphism - Refactoring*. https://refactoring.com/catalog/replaceConditionalWithPolymorphism.html
22. *Replace Conditional with Polymorphism - SourceMaking*. https://refactoring.guru/replace-conditional-with-polymorphism
23. *Rules Engine*. https://martinfowler.com/bliki/RulesEngine.html
24. *{Cognitive Complexity} - SonarSource*. https://www.sonarsource.com/docs/CognitiveComplexity.pdf
25. *Sonar: Code Verification for the AI Era*. http://sonarsource.com/
26. *State Transition Testing: Diagram, Technique & Examples - Virtuoso QA*. http://virtuosoqa.com/post/state-transition-testing
27. *State Transition Testing: Diagrams, Tables & Examples | Keploy Blog*. https://keploy.io/blog/community/state-transition-testing
28. *State transition testing | MoTaverse*. http://ministryoftesting.com/software-testing-glossary/state-transition-testing
29. *State Transition Testing - TMAP*. http://tmap.net/wiki/state-transition-testing
30. *What is State Transition Testing? - testRigor AI-Based Automated Testing Tool*. http://testrigor.com/blog/what-is-state-transition-testing
31. *Complete Guide to Mutation Testing: Meaning, Process, and Implementation*. http://testsigma.com/blog/mutation-testing
32. *Mutation Testing : The Most Comprehensive Way to ...*. https://medium.com/swlh/mutation-testing-the-most-comprehensive-way-to-test-your-software-674f645bfc21
33. *Effective test generation using pre-trained Large Language ...*. https://www.sciencedirect.com/science/article/abs/pii/S0950584924000739
34. *Mutation Testing and Three Variations*. http://ece.ubc.ca/~irenek/techpaps/mutate/mutation.html
35. *An Analysis and Survey of the Development of Mutation ...*. https://web.eecs.umich.edu/~weimerw/2022-481F/readings/mutation-testing.pdf
36. *Commands — Coverage.py 7.15.0 documentation - Read the Docs*. https://coverage.readthedocs.io/en/latest/commands/index.html
37. *coverage - PyPI*. https://pypi.org/project/coverage
38. *Trace or track Python statement execution*. https://docs.python.org/3/library/trace.html
39. *Coverage.py — Coverage.py 7.15.0 documentation*. https://coverage.readthedocs.io/
40. *coverage 7.6.1 - PyPI*. https://pypi.org/project/coverage/7.6.1
41. *State Transition Testing - TMAP*. https://tmap.net/wiki/state-transition-testing
42. *random — Generate pseudo-random numbers — Python 3.14.6 documentation*. https://docs.python.org/3/library/random.html
43. *Green API n8n Router*. https://github.com/t0mer/greenapi-n8n-router
44. *Calibre CPA Group*. https://calibrecpa.com/
45. *Calibration Verification/Linearity*. https://www.auditmicro.com/products/calibration-verification-linearity.html
46. *Audit & Accounting*. https://calibrecpa.com/blog/accounting-audit
47. *Audit & Assurance*. https://calibrecpa.com/services/audit-assurance
48. *unittest --- ユニットテストフレームワーク*. https://docs.python.org/ja/3/library/unittest.html
49. *time — Time access and conversions — Python 3.14.6 documentation*. http://docs.python.org/3/library/time.html
50. *unittest — Unit testing framework — Python 3.14.6 documentation*. https://docs.python.org/3/library/unittest.html
51. *Python + unittest を使ってテストパターンをパラメータ化する ...*. https://kakakakakku.hatenablog.com/entry/2019/09/06/233952
52. *Way too many ways to wait on a child process with a timeout - GitHub Pages*. https://gaultier.github.io/blog/way_too_many_ways_to_wait_for_a_child_process_with_a_timeout.html
53. *Branch coverage measurement — Coverage.py 7.14.3 documentation*. https://coverage.readthedocs.io/en/latest/branch.html
54. *coverage 5.5 - PyPI*. https://pypi.org/project/coverage/5.5
55. *sys — System-specific parameters and functions — Python 3.14. ...*. https://docs.python.org/3/library/sys.html
56. *GitHub - code-paul-creator/whatsapp-notification-router ...*. http://github.com/code-paul-creator/whatsapp-notification-router
57. *How to manage your notifications*. https://faq.whatsapp.com/797069521522888
58. *GitHub - elli1216/message-notification-router: AI Agent for ...*. http://github.com/elli1216/message-notification-router
59. *GitHub - Thamizhmathi477/whatsapp-ai-notification-router*. http://github.com/Thamizhmathi477/whatsapp-ai-notification-router
60. *Mute Gmail messages - Computer*. https://support.google.com/mail/answer/16594169?co=GENIE.Platform=Desktop&hl=en
61. *Mutation Testing With Stryker: Complete Guide 2026*. https://qaskills.sh/blog/mutation-testing-stryker-guide-2026
62. *On Mutation-Guided Unit Test Generation - arXiv.org*. https://arxiv.org/html/2506.02954v2
63. *Mutation Testing: A Practical Overview*. https://softengbook.org/articles/mutation-testing
64. *Mutation Testing Repository*. https://mutationtesting.uni.lu/search_paper.php?func=2&pid=DeMilloLS78
65. *Mutation Testing in Practice: Insights From Open-Source ...*. https://www.computer.org/csdl/journal/ts/2024/05/10472898/1VpY3do6cyA
66. *GitHub - Thamizhmathi477/whatsapp-ai-notification-router · GitHub*. https://github.com/Thamizhmathi477/whatsapp-ai-notification-router
67. *GitHub - code-paul-creator/whatsapp-notification-router: Personalized WhatsApp notification router (HackerRank Orchestrate, Aug 2026). Multimodal (text/image/voice) message triage into notify/digest/mute using Gemini + a deterministic safety-rule layer, retrieval-grounded evidence, and per-user behavioral context. · GitHub*. https://github.com/code-paul-creator/whatsapp-notification-router
68. *GitHub - elli1216/message-notification-router: AI Agent for the August Orchestrate hackathon in HackerRank · GitHub*. https://github.com/elli1216/message-notification-router
69. *docker-py/docs/change-log.md at main · docker/docker-py · GitHub*. https://github.com/docker/docker-py/blob/master/docs/change-log.md
70. *docker-py/docs/change-log.md at main · docker/docker-py · GitHub*. https://github.com/docker/docker-py/blob/main/docs/change-log.md
71. *GitHub - smorinlabs/py-launch-blueprint: A Production-Ready Python Project Template with Integrated Best Practices · GitHub*. https://github.com/smorinlabs/py-launch-blueprint
72. *GitHub - pahansen95/py-project-tmpl: A Python Project Template*. https://github.com/pahansen95/py-project-tmpl
73. *GitHub - czbiohub-sf/iohub: Pythonic and parallelizable I/O for N-dimensional imaging data with OME metadata · GitHub*. https://github.com/czbiohub-sf/iohub
74. *Email & Text Message Evidence in Litigation*. https://stangelawfirm.com/articles/email-text-message-evidence-in-litigation
75. *What Every Judge and Lawyer Needs to Know About E ...*. https://judicature.duke.edu/articles/what-every-judge-and-lawyer-needs-to-know-about-electronic-evidence
76. *How to mute or unmute individual or group chat notifications*. https://faq.whatsapp.com/694350718331007
77. *Confidence interval*. https://en.wikipedia.org/wiki/Confidence_interval
78. *Whatsapp notification mute - How did this pass production?*. https://www.reddit.com/r/badUIbattles/comments/1ou8vxy/whatsapp_notification_mute_how_did_this_pass
79. *The Router Era: Why Not Owning a Frontier Model Became an ...*. https://www.developersdigest.tech/blog/model-routers-optionality-advantage-2026
80. *Risk Factors for Fecal Urgency Among Individuals With and Without ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6098738
81. *Route Helper - Hono*. https://hono.dev/docs/helpers/route
82. *How to Build a Fast HTTP Router with Axum in Rust*. https://oneuptime.com/blog/post/2026-01-25-fast-http-router-axum-rust/view
83. *Router 6000 Series*. https://www.ericsson.com/en/portfolio/networks/ericsson-radio-system/mobile-transport/router
84. *Fetched web page*. https://api.github.com/repos/Thamizhmathi477/whatsapp-ai-notification-router/git/trees/main?recursive=1
85. *Fetched web page*. https://api.github.com/repos/elli1216/message-notification-router/git/trees/main?recursive=1
86. *Fetched web page*. https://api.github.com/repos/code-paul-creator/whatsapp-notification-router/git/trees/main?recursive=1
87. *time — Time access and conversions — Python 3.14.6 documentation*. https://docs.python.org/3/library/time.html
88. *unicodedata — Unicode Database — Python 3.14.6 documentation*. https://docs.python.org/3/library/unicodedata.html
89. *Fetched web page*. https://raw.githubusercontent.com/code-paul-creator/whatsapp-notification-router/main/problem_statement.md
90. *Fetched web page*. https://raw.githubusercontent.com/code-paul-creator/whatsapp-notification-router/main/code/config.py
91. *Fetched web page*. https://raw.githubusercontent.com/code-paul-creator/whatsapp-notification-router/main/code/safety_rules.py
92. *Fetched web page*. https://raw.githubusercontent.com/code-paul-creator/whatsapp-notification-router/main/code/retrieval.py
93. *Fetched web page*. https://raw.githubusercontent.com/code-paul-creator/whatsapp-notification-router/main/code/pipeline.py
94. *Unicode Normalization in Python*. http://theproductguy.in/blogs/unicode-normalization-python
95. *Make unicodedata.normalize a str method - Page 2 - Ideas*. https://discuss.python.org/t/make-unicodedata-normalize-a-str-method/69198?page=2
96. *The function unicodedata.normalize() should always return an ...*. https://discuss.python.org/t/the-function-unicodedata-normalize-should-always-return-an-instance-of-the-built-in-str-type/79090
97. *Unicode HOWTO*. http://docs.python.org/3/howto/unicode.html
98. *Python 3.14.6 documentation*. https://docs.python.org/
99. *Inefficient Regular Expression Complexity - CVEs - page 1 - Feedly*. https://feedly.com/cve/cwe/1333
100. *Regular expression Denial of Service - ReDoS - OWASP Foundation*. https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS
101. *Inefficient Regular Expression Complexity in moment*. https://github.com/moment/moment/security/advisories/GHSA-wc69-rhjr-hc9g
102. *An Analysis and Survey of the Development of Mutation Testing*. https://kelloggm.github.io/martinjkellogg.com/teaching/cs684-sp24/assets/mutation-testing.pdf
103. *An experimental and practical study on the equivalent ...*. https://www.sciencedirect.com/science/article/abs/pii/S0950584920300690
104. *Mutation Testing Advances: An Analysis and Survey*. https://www.sciencedirect.com/science/article/abs/pii/S0065245818300305
105. *An Analysis and Survey of the Development of Mutation Testing*. https://dl.acm.org/doi/10.1109/TSE.2010.62
106. *A new perspective on the competent programmer hypothesis ...*. https://onlinelibrary.wiley.com/doi/full/10.1002/stvr.1874
107. *QuickCheck: a lightweight tool for random testing of Haskell ...*. https://dl.acm.org/doi/10.1145/357766.351266
108. *QuickCheck | Proceedings of the fifth ACM SIGPLAN ...*. https://dl.acm.org/doi/10.1145/351240.351266
109. *(PDF) QuickCheck: A Lightweight Tool for Random Testing of ...*. https://www.researchgate.net/publication/2449938_QuickCheck_A_Lightweight_Tool_for_Random_Testing_of_Haskell_Programs
110. *hypothesis/guides/strategies-that-shrink.rst at master ...*. https://github.com/HypothesisWorks/hypothesis/blob/master/guides/strategies-that-shrink.rst
111. *software-atlas/docs/works/papers/hughes-claessen-2000 ...*. https://github.com/akardapolov/software-atlas/blob/main/docs/works/papers/hughes-claessen-2000-quickcheck.md
112. *Stabilized Technical Report*. https://unicode.org/reports/tr36/
113. [CWE -

    CWE-1333: Inefficient Regular Expression Complexity (4.20)
    ](https://cwe.mitre.org/data/definitions/1333.html)
