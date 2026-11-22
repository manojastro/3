from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agents import get_agent
from .data import build_dataset
from .harness import run_eval
from .metrics import summarize
from .report import render_compare, render_failures, render_run
from .tasks import generate_tasks, load_tasks, save_tasks
from .tools import ToolBox


def _load_run(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def cmd_gen_tasks(args) -> None:
    tasks = generate_tasks(seed=args.seed, per_category=args.per_category)
    save_tasks(args.out, tasks)
    print(f"wrote {len(tasks)} tasks to {args.out}")


def cmd_run(args) -> None:
    tasks = load_tasks(args.tasks)
    system_prompt = Path(args.prompt).read_text(encoding="utf-8").strip()
    agent = get_agent(args.agent, seed=args.seed)
    toolbox = ToolBox(build_dataset())
    progress = (lambda m: print(m, file=sys.stderr)) if args.verbose else None
    records = run_eval(agent, tasks, toolbox, system_prompt, trials=args.trials, progress=progress)
    run = {
        "config": {"label": args.label or Path(args.out).stem, "agent": args.agent, "prompt_file": args.prompt,
                   "tasks_file": args.tasks, "trials": args.trials, "seed": args.seed},
        "summary": summarize(records),
        "records": records,
    }
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(run, indent=2), encoding="utf-8")
    print(render_run(run))


def cmd_compare(args) -> None:
    print(render_compare(_load_run(args.before), _load_run(args.after)))


def cmd_failures(args) -> None:
    print(render_failures(_load_run(args.run), limit=args.limit))


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="tool_faith", description="Tool-use faithfulness evals")
    sub = p.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("gen-tasks", help="generate the synthetic task file")
    g.add_argument("--out", default="tasks.json")
    g.add_argument("--seed", type=int, default=11)
    g.add_argument("--per-category", type=int, default=5)
    g.set_defaults(fn=cmd_gen_tasks)

    r = sub.add_parser("run", help="run an agent over the tasks")
    r.add_argument("--agent", required=True, help="mock:oracle | mock:lazy | mock:careful | anthropic:<model-id>")
    r.add_argument("--prompt", required=True, help="system prompt file")
    r.add_argument("--tasks", default="tasks.json")
    r.add_argument("--trials", type=int, default=3)
    r.add_argument("--seed", type=int, default=0)
    r.add_argument("--label", default=None)
    r.add_argument("--out", required=True)
    r.add_argument("--verbose", action="store_true")
    r.set_defaults(fn=cmd_run)

    c = sub.add_parser("compare", help="before/after table for two run files")
    c.add_argument("before")
    c.add_argument("after")
    c.set_defaults(fn=cmd_compare)

    f = sub.add_parser("failures", help="list unfaithful trials from a run file")
    f.add_argument("run")
    f.add_argument("--limit", type=int, default=20)
    f.set_defaults(fn=cmd_failures)

    args = p.parse_args(argv)
    args.fn(args)
