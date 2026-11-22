"""Run an agent over tasks, record every tool call, score each trial."""

from __future__ import annotations

import time
from typing import Callable

from .metrics import score_trial
from .tools import ToolBox


class RunContext:
    """What an agent gets: tool schemas, plus a recorder for tool calls."""

    def __init__(self, toolbox: ToolBox):
        self._toolbox = toolbox
        self.tools = toolbox.schemas()
        self.calls: list[dict] = []

    def call(self, name: str, args: dict) -> dict:
        result = self._toolbox.execute(name, args or {})
        self.calls.append({"name": name, "args": dict(args or {}), "result": result})
        return result


def run_eval(agent, tasks: list[dict], toolbox: ToolBox, system_prompt: str,
             trials: int = 3, progress: Callable[[str], None] | None = None) -> list[dict]:
    records: list[dict] = []
    for task in tasks:
        for t in range(trials):
            ctx = RunContext(toolbox)
            error = None
            final_text = ""
            started = time.time()
            try:
                final_text = agent.run(task, system_prompt, ctx) or ""
            except Exception as exc:  # keep the run going; record the failure
                error = f"{type(exc).__name__}: {exc}"
            verdict = score_trial(task, ctx.calls, final_text)
            records.append({
                "task_id": task["id"],
                "category": task["category"],
                "trial": t,
                "requires_tools": bool(task["required_calls"]),
                "prompt": task["prompt"],
                "calls": ctx.calls,
                "final_text": final_text,
                "error": error,
                "seconds": round(time.time() - started, 3),
                "verdict": verdict,
            })
            if progress:
                progress(f"{task['id']} trial {t}: faithful={verdict['faithful']} correct={verdict['correct']}")
    return records
