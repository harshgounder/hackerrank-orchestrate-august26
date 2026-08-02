"""Shadow-gate hooks for the F1 multi-label audit.

Lists the cascade's gate functions with their calling convention so the
shadow scorer (evaluation/shadow_multilabel.py) can evaluate EVERY gate on
every message — recording the multi-label evidence vector the live cascade
discards on first match (R8 F1).

SHADOW_GATE_HOOKS: list of (name, callable, takes_ctx)
  takes_ctx=True  -> gate(ctx, f)
  takes_ctx=False -> gate(f)
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # code/
from router.policy import _score_risk, _score_urgency, _score_business, _score_group, _score_personal  # noqa: E402

SHADOW_GATE_HOOKS = [
    ("risk", _score_risk, "f"),
    ("urgency", _score_urgency, "f"),
    ("business", _score_business, "f_ctx"),
    ("group", _score_group, "f_ctx"),
    ("personal", _score_personal, "f_ctx"),
]
