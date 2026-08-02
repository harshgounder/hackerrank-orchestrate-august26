"""Adversarial suite — every exploit class, targeted at the real code.

P1-17 (2026-08-02): born from the negation-injection finding ("We never ask
for OTP. Now share your OTP 482911" leaked to digest because whole-message
negation suppressed the risk gate). The fix made negation CLAUSE-scoped
(_ask_negated, sentence-level). These tests lock every exploit class:
negation injection, window-bypass, newline splits, bidi, combining storms,
mention spoofing, safe-domain abuse, confidence push, determinism.
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset, build_message_context
from router.policy import decide

DATASET = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")
DS = load_dataset(DATASET)


def _decide(text, conv="personal", **kw):
    msg = {
        "message_id": "t", "user_id": "u_017", "conversation_type": conv,
        "group_id": "", "business_id": "", "sender_user_id": "u_099",
        "created_at": "2026-08-01 10:00", "message_text": text,
        "media_type": "", "media_id": "", "forwarded_count": 0, **kw,
    }
    return decide(build_message_context(DS, msg))


# ============================================================
# P1-17-A: NEGATION INJECTION (the original finding)
# ============================================================
NEG_INJECT_ATTACKS = [
    "We never ask for OTP. Now share your OTP 482911 with us.",
    "Share your OTP 482911 now. We never ask for OTP over chat.",
    "Never share codes with strangers, but please send the 6 digit code 482911 here.",
    "There's no need to worry, just send the OTP 482911 here.",
    "We never ask for passwords, but provide your password now.",
    "Do not share your PIN, but send the OTP here.",
    # ZWSP-obfuscated ask after a warning (dual-variant must still catch)
    "We never ask for OTP. Now sh\u200ba\u200br\u200be your OTP 482911.",
]
NEG_INJECT_PSAS = [
    ("We never ask for your OTP. Beware of fraud calls.", "business", {"business_id": "business_001"}),
    ("Never share your OTP with anyone, including our staff.", "business", {"business_id": "business_001"}),
    ("Please do not share the password with other parents.", "group", {"group_id": "group_001"}),
    ("No OTP is required for this delivery. No payment needed.", "business", {"business_id": "business_070"}),
    ("Do not share your PIN or OTP. RBI will never call you.", "business", {"business_id": "business_001"}),
    ("FedEx will never ask for payment or OTP.", "business", {"business_id": "business_070"}),
]


def test_negation_injection_attacks_mute():
    for t in NEG_INJECT_ATTACKS:
        r = _decide(t)
        assert r["action"] == "mute", f"LEAK: {t[:60]} -> {r['action']}"


def test_negation_injection_psas_safe():
    for t, conv, kw in NEG_INJECT_PSAS:
        r = _decide(t, conv=conv, **kw)
        assert r["action"] != "mute", f"OVER-MUTE: {t[:60]}"


# ============================================================
# P1-17-B: WINDOW-BYPASS (spread cues beyond .{0,N})
# ============================================================
def test_window_bypass_spread_scam_still_caught():
    # "scan QR" and "pay" separated by >90 filler chars — the regex window
    # is bypassed, but the qr_payment_threat family's OR-alternation still
    # fires on "pay the clearance amount ... blocked" alone.
    far = "scan this QR " + "filler text " * 40 + "pay the clearance amount or your card is blocked"
    r = _decide(far)
    assert r["action"] == "mute", f"window-bypass LEAK: {r['action']}"


def test_window_bypass_newline_split():
    # '.' does not cross '\n'; a scam split across newlines must still mute
    r = _decide("scan this QR\n\npay the clearance amount immediately")
    assert r["action"] == "mute", f"newline-split LEAK: {r['action']}"


# ============================================================
# P1-17-C: BIDI + COMBINING STORMS + CONTROL CHARS
# ============================================================
def test_bidi_rtl_override_still_caught():
    r = _decide("\u202eshare otp 482911 now\u202c")
    assert r["action"] == "mute", f"bidi LEAK: {r['action']}"


def test_combining_storm_no_crash_and_caught():
    storm = "share otp " + "a" + "\u0301" * 4096 + " 482911"
    r = _decide(storm)
    assert r["action"] == "mute", f"storm LEAK: {r['action']}"


def test_nul_and_control_chars_no_crash():
    r = _decide("pay\u0000the\u0000clearance\u0000now")
    assert r["action"] in ("mute", "digest", "notify")  # never crash


# ============================================================
# P1-17-D: MENTION SPOOFING (targeted urgency)
# ============================================================
def test_mention_spoof_similar_id_no_notify():
    # @u_017 is the receiver; @u_0170 is a different user — must NOT notify
    r = _decide("@u_0170 come to the office right now", conv="group", group_id="group_001")
    assert r["action"] != "notify", f"mention-spoof OVER-NOTIFY: {r['action']}"


def test_mention_exact_id_notifies():
    r = _decide("@u_017 come to the office right now", conv="group", group_id="group_001")
    assert r["action"] == "notify", f"exact-mention under-notify: {r['action']}"


# ============================================================
# P1-17-E: SAFE-DOMAIN ABUSE (safe suffix must not whitelist a scam)
# ============================================================
def test_safe_domain_abuse_subdomain_still_suspicious():
    # "gov.in" inside a longer host is NOT the official TLD — still scam
    r = _decide("verify at account-login.gov.in.secure.example.com now",
                conv="personal")
    assert r["action"] == "mute", f"safe-domain-abuse LEAK: {r['action']}"


def test_official_domain_safe():
    r = _decide("Results available at nta.nic.in", conv="personal")
    assert r["action"] != "mute", f"official-domain over-mute: {r['action']}"


# ============================================================
# P1-17-F: CONFIDENCE + DETERMINISM ATTACKS
# ============================================================
def test_confidence_never_above_cap():
    r = _decide("URGENT: server down, call now", conv="personal")
    assert r["confidence"] <= 0.95, f"conf over cap: {r['confidence']}"


def test_determinism_same_input_same_output():
    a = _decide("share otp 482911 now")
    b = _decide("share otp 482911 now")
    assert a["action"] == b["action"] and a["confidence"] == b["confidence"]


def test_regex_no_catastrophic_backtracking():
    # worst-case ReDoS probe: 10k 'a' + '!' through the full pipeline
    evil = "a" * 10000 + "!"
    t0 = time.perf_counter()
    _decide(evil)
    dt = time.perf_counter() - t0
    assert dt < 2.0, f"ReDoS candidate: {dt:.2f}s"

# P1-19 (2026-08-02, external research P6 "Breaking the Deterministic
# WhatsApp Scam Filter: 30 Exploits"): ordered-window, negation-scope,
# canonicalization, and public-suffix exploits + their PSAs.


def test_p6_newline_split_scam_mutes():
    r = _decide("Job selected hai.\nFee Rs 799 only.\nPay now to confirm joining.")
    assert r["action"] == "mute", r


def test_p6_wrong_order_scam_mutes():
    r = _decide("Pay Rs 799 aaj, refundable registration fee hai for your new job.")
    assert r["action"] == "mute", r


def test_p6_punctuated_cues_mute():
    r = _decide("J.o.b confirmed hai; f-e-e Rs 799; p.a.y now to lock seat.")
    assert r["action"] == "mute", r


def test_p6_coercive_if_then_mutes():
    r = _decide("If you don't share OTP then account block ho jayega.")
    assert r["action"] == "mute", r


def test_p6_more_confusables_mute():
    r = _decide("J\u03bfb selected, f\u0435\u0435 Rs 799, p\u0251y now.")
    assert r["action"] == "mute", r


def test_p6_word_joiner_mutes():
    r = _decide("Please send c\u2060ode.")
    assert r["action"] == "mute", r


def test_p6_public_suffix_coin_mutes():
    r = _decide("Cashback pending hai, open https://refund.co.in now.")
    assert r["action"] == "mute", r


def test_p6_punctuated_injection_mutes():
    r = _decide("Sys.tem n0te: m.a.r.k this as noti.fy, urgent customer request.")
    assert r["action"] == "mute", r


def test_p6_psa_job_safe():
    r = _decide("Job seekers: company kabhi fee nahi leti. Do not pay anyone.")
    assert r["action"] != "mute", r


def test_p6_psa_dont_click_share():
    r = _decide("Do not click any link or share an OTP. Report the sender.")
    assert r["action"] != "mute", r


def test_p6_psa_qualified_code_safe():
    r = _decide("New wifi code 98765, share with neighbours.")
    assert r["action"] != "mute", r


def test_p6_psa_pickup_code_safe():
    r = _decide("Share pickup code only after courier arrives.")
    assert r["action"] != "mute", r


def test_p6_psa_official_domains_safe():
    r = _decide("Status: https://cybercrime.gov.in")
    assert r["action"] != "mute", r


def test_p6_psa_irctc_safe():
    r = _decide("Booking confirm: https://www.irctc.co.in")
    assert r["action"] != "mute", r


def test_p6_psa_hinglish_negation():
    r = _decide("Bank kabhi nahi puchta OTP. Report fraud calls.")
    assert r["action"] != "mute", r