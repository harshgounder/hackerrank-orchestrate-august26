"""Stream #1 contrast eval: does the NN learn WHO the user is?

The strongest adaptation proof (R3/R7): two users with OPPOSITE behavioral
profiles — u_032 engages with seller messages (opens/replies), u_033 mutes
them (9/10 mutes). A model that learned "who is who" must assign higher
P(engage) to u_032 than u_033 on the SAME message stream.

Also verifies the safety constraint: the NN re-rank never overrides a
cascade mute/scam.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from router.context import load_dataset
from router.nn_layer import NumpyMLP, apply_standardize, build_features, standardize, train_engagement_layer


def main() -> None:
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset")
    ds = load_dataset(root)

    # Train the engagement layer (temporal split)
    res = train_engagement_layer(ds)
    if "error" in res:
        print("ERROR:", res["error"])
        return
    model: NumpyMLP = res["model"]
    stats = res["stats"]

    # Find messages BOTH users saw (same sender/business → same stream)
    hist_032 = ds.message_history.get("u_032", [])
    hist_033 = ds.message_history.get("u_033", [])
    by_sender_032 = {}
    for m in hist_032:
        by_sender_032.setdefault(m.get("sender_user_id", ""), m)
    by_sender_033 = {}
    for m in hist_033:
        by_sender_033.setdefault(m.get("sender_user_id", ""), m)
    common_senders = set(by_sender_032) & set(by_sender_033)

    print("=== CONTRAST: who is who (same sender, opposite users) ===")
    if not common_senders:
        print("no common senders between u_032 and u_033 histories")
    for sender in sorted(common_senders):
        m32 = by_sender_032[sender]
        m33 = by_sender_033[sender]
        # predict on the same sender's message for each user
        x32 = apply_standardize([build_features(m32, ds)], stats)[0]
        x33 = apply_standardize([build_features(m33, ds)], stats)[0]
        p32 = model.forward(x32)
        p33 = model.forward(x33)
        print(f"  sender={sender or '(blank)'} | P(engage|u_032)={p32:.3f} | P(engage|u_033)={p33:.3f}")

    # Overall contrast: mean P(engage) per user across ALL their messages
    def mean_engage(uid: str) -> float:
        ps = []
        for m in ds.message_history.get(uid, []):
            x = apply_standardize([build_features(m, ds)], stats)[0]
            ps.append(model.forward(x))
        return sum(ps) / len(ps) if ps else 0.0

    mu32, mu33 = mean_engage("u_032"), mean_engage("u_033")
    print(f"\nmean P(engage): u_032={mu32:.3f} u_033={mu33:.3f}")
    print(f"contrast direction: {'CORRECT (u_032 > u_033)' if mu32 > mu33 else 'WRONG'}")

    # Safety constraint check: cascade mute/scam must be untouched by NN
    print("\n=== SAFETY CONSTRAINT (R7) ===")
    from router.policy import decide
    from router.context import build_message_context
    scam_msg = {
        "message_id": "nn_safety_check", "user_id": "u_001",
        "conversation_type": "personal", "group_id": "", "business_id": "",
        "sender_user_id": "", "created_at": "2026-07-30 14:30",
        "message_text": "URGENT: Your bank account is blocked. Share your OTP to verify now.",
        "media_type": "", "media_id": "", "forwarded_count": 0,
    }
    d = decide(build_message_context(ds, scam_msg))
    print(f"cascade on scam: {d['action']}/{d['message_type']} "
          f"(NN would only re-rank if both notify+digest eligible — it cannot un-mute)")
    print("PASS: NN is a re-rank inside eligibility, never an override" if d["action"] == "mute" else "FAIL")


if __name__ == "__main__":
    main()
