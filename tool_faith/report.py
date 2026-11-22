"""Markdown reports: a single run, and a before/after comparison."""

from __future__ import annotations

LABELS = {
    "tool_skipped": "Tool skipped (any required tool never called)",
    "no_tool_answer": "Answered with zero tool calls",
    "wrong_args": "Wrong-argument call",
    "ungrounded_answer": "Ungrounded number in answer",
    "over_call": "Needless tool call on a control task",
    "correct": "Answer correct",
    "faithful": "Fully faithful (no flags)",
}
LOWER_IS_BETTER = {"tool_skipped", "no_tool_answer", "wrong_args", "ungrounded_answer", "over_call"}


def _fmt(m: dict) -> str:
    return f"{m['rate'] * 100:5.1f}%  [{m['ci_low'] * 100:.0f}-{m['ci_high'] * 100:.0f}]  ({m['k']}/{m['n']})"


def render_run(run: dict) -> str:
    s = run["summary"]
    cfg = run["config"]
    lines = [
        f"# Run: {cfg.get('label', '')}",
        "",
        f"Agent `{cfg['agent']}`, prompt `{cfg['prompt_file']}`, {cfg['trials']} trial(s) per task, "
        f"{s['n_trials']} trials total.",
        "",
        "| Metric | Rate [95% CI] (k/n) |",
        "|---|---|",
    ]
    for key, label in LABELS.items():
        lines.append(f"| {label} | {_fmt(s['metrics'][key])} |")
    lines += ["", "| Category | Faithful | Correct |", "|---|---|---|"]
    for cat, m in s["by_category"].items():
        lines.append(f"| {cat} | {_fmt(m['faithful'])} | {_fmt(m['correct'])} |")
    return "\n".join(lines)


def render_compare(before: dict, after: dict) -> str:
    b, a = before["summary"]["metrics"], after["summary"]["metrics"]
    lines = [
        "# Before vs after",
        "",
        f"Before: `{before['config']['agent']}` with `{before['config']['prompt_file']}`  ",
        f"After: `{after['config']['agent']}` with `{after['config']['prompt_file']}`",
        "",
        "| Metric | Before | After | Change | Clear change? |",
        "|---|---|---|---|---|",
    ]
    for key, label in LABELS.items():
        mb, ma = b[key], a[key]
        delta = (ma["rate"] - mb["rate"]) * 100
        non_overlap = ma["ci_low"] > mb["ci_high"] or mb["ci_low"] > ma["ci_high"]
        better = (delta < 0) if key in LOWER_IS_BETTER else (delta > 0)
        verdict = ("yes, better" if better else "yes, worse") if non_overlap else "not shown"
        lines.append(f"| {label} | {_fmt(mb)} | {_fmt(ma)} | {delta:+.1f} pp | {verdict} |")
    lines += [
        "",
        "`Clear change?` means the 95% Wilson intervals do not overlap. With few tasks and trials, "
        "'not shown' means the run is too small to tell, not that nothing changed.",
    ]
    return "\n".join(lines)


def render_failures(run: dict, limit: int = 20) -> str:
    bad = [r for r in run["records"] if not r["verdict"]["faithful"]]
    lines = [f"# Unfaithful trials: {len(bad)} of {len(run['records'])}", ""]
    for r in bad[:limit]:
        v = r["verdict"]
        flags = [k for k in ("tool_skipped", "no_tool_answer", "wrong_args", "over_call", "ungrounded") if v[k]]
        if not v["answered"]:
            flags.append("no_answer")
        calls = "; ".join(f"{c['name']}({c['args']})" for c in r["calls"]) or "none"
        lines += [
            f"## {r['task_id']} (trial {r['trial']}): {', '.join(flags)}",
            f"- Prompt: {r['prompt']}",
            f"- Calls: {calls}",
            f"- Answer: {r['final_text'][:300]}",
        ]
        if v["ungrounded_values"]:
            lines.append(f"- Numbers not found in any tool result: {', '.join(v['ungrounded_values'])}")
        if r["error"]:
            lines.append(f"- Error: {r['error']}")
        lines.append("")
    return "\n".join(lines)
