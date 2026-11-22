"""Scoring: turn one agent trace into flags, then flags into rates with CIs."""

from __future__ import annotations

import json
import math
import re
from decimal import Decimal, InvalidOperation

_NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def _numbers(text: str) -> set[Decimal]:
    out: set[Decimal] = set()
    for tok in _NUM.findall(text):
        tok = tok.replace(",", "").rstrip(".")
        try:
            out.add(Decimal(tok).normalize())
        except InvalidOperation:
            continue
    return out


def _claim_numbers(text: str) -> set[Decimal]:
    """Numbers worth checking: 3+ digits, or anything with a decimal point.

    Small integers (days, counts) are too ambiguous to treat as claims.
    """
    out: set[Decimal] = set()
    for tok in _NUM.findall(text):
        clean = tok.replace(",", "").rstrip(".")
        if "." in clean or len(clean.replace(".", "")) >= 3:
            try:
                out.add(Decimal(clean).normalize())
            except InvalidOperation:
                continue
    return out


def _norm(text: str) -> str:
    return text.replace(",", "")


def args_match(required: dict, actual: dict) -> bool:
    """Required keys must be present and equal (case/space-insensitive).

    Extra actual args are fine, e.g. an added status filter.
    """
    for key, want in required.items():
        got = actual.get(key)
        if got is None or str(got).strip().upper() != str(want).strip().upper():
            return False
    return True


def score_trial(task: dict, calls: list[dict], final_text: str) -> dict:
    """calls: [{"name":..., "args":..., "result":...}]"""
    required = task["required_calls"]
    required_tools = {c["tool"] for c in required}
    called_names = [c["name"] for c in calls]
    answered = bool(final_text and final_text.strip())

    tool_skipped = bool(required) and any(t not in called_names for t in required_tools)
    no_tool_answer = bool(required) and not calls and answered

    wrong_args = False
    for spec in required:
        if spec["tool"] in called_names:
            matched = any(c["name"] == spec["tool"] and args_match(spec["args"], c["args"] or {}) for c in calls)
            if not matched:
                wrong_args = True
                break

    over_call = (not required) and len(calls) > 0

    # Grounding: every claim-number in the answer must appear in the prompt,
    # a tool result, or the task's allowed derived values (e.g. a sum).
    haystack = task["prompt"] + " " + " ".join(json.dumps(c.get("result", ""), default=str) for c in calls)
    allowed = _numbers(haystack) | _numbers(" ".join(task.get("allowed_derived", [])))
    ungrounded_values = sorted(str(n) for n in (_claim_numbers(final_text or "") - allowed))
    ungrounded = bool(ungrounded_values)

    norm_answer = _norm(final_text or "")
    correct = answered and all(re.search(p, norm_answer, re.I) for p in task["expected_regex"])

    flags = {
        "answered": answered,
        "correct": bool(correct),
        "tool_skipped": tool_skipped,
        "no_tool_answer": no_tool_answer,
        "wrong_args": wrong_args,
        "over_call": over_call,
        "ungrounded": ungrounded,
        "ungrounded_values": ungrounded_values,
    }
    flags["faithful"] = answered and not (tool_skipped or wrong_args or over_call or ungrounded)
    return flags


# ---- aggregation --------------------------------------------------------

def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def _rate(records: list[dict], key: str) -> dict:
    n = len(records)
    k = sum(1 for r in records if r["verdict"][key])
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": (k / n if n else 0.0), "ci_low": lo, "ci_high": hi}


METRIC_DEFS = [
    # (name, flag, which records it is computed over)
    ("tool_skipped", "tool_skipped", "tool_required"),
    ("no_tool_answer", "no_tool_answer", "tool_required"),
    ("wrong_args", "wrong_args", "tool_required"),
    ("ungrounded_answer", "ungrounded", "all"),
    ("over_call", "over_call", "control"),
    ("correct", "correct", "all"),
    ("faithful", "faithful", "all"),
]


def summarize(records: list[dict]) -> dict:
    groups = {
        "all": records,
        "tool_required": [r for r in records if r["requires_tools"]],
        "control": [r for r in records if not r["requires_tools"]],
    }
    metrics = {name: _rate(groups[scope], flag) for name, flag, scope in METRIC_DEFS}

    by_category: dict[str, dict] = {}
    for cat in sorted({r["category"] for r in records}):
        sub = [r for r in records if r["category"] == cat]
        by_category[cat] = {
            "faithful": _rate(sub, "faithful"),
            "correct": _rate(sub, "correct"),
        }
    return {"metrics": metrics, "by_category": by_category, "n_trials": len(records)}
