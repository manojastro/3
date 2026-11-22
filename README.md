# tool-faith-eval

Measures whether an agent answers from its tools or from guesswork.

It runs an agent over synthetic accounts-payable tasks, records every tool call, and scores each trial:

| Metric | Meaning |
|---|---|
| Tool skipped | A tool the task needs was never called |
| Answered with zero tool calls | The most severe form: a final answer with no tool use at all |
| Wrong-argument call | The right tool was called, but never with the required arguments (e.g. wrong invoice ID) |
| Ungrounded number | The answer states a number that appears in no tool result, no prompt, and is not an allowed derived value (e.g. a sum) |
| Needless tool call | A tool call on a general-knowledge control question |
| Correct | The answer matches the ground truth (regex checks) |
| Fully faithful | Answered, with none of the flags above |

Rates come with 95% Wilson intervals. The `compare` command only calls a change "clear" when the intervals do not overlap.

The data is generated from a seed, so a model cannot know the right amounts from training. A correct number has to come from a tool.

Task categories: single lookups (amount, status), two-hop lookups (invoice → PO, invoice → vendor), an aggregate (sum of open invoices), a missing record (the right answer is "not found"), and no-tool controls.

## Status

- Built and unit-tested: harness, scorer, task generator, report, CLI (12 tests, `pytest tests`).
- Self-test only: the `mock:*` agents. The `oracle` agent must score 100% faithful and correct, which proves the scorer works. The `lazy` and `careful` mock agents have failure rates set by hand, so **their numbers are not results about any model**.
- Not run: the `anthropic:<model-id>` adapter. It needs `ANTHROPIC_API_KEY` and network access.
- Not measured yet: any real before/after numbers. You produce those by running the steps below.

## Use

```bash
pip install -r requirements.txt          # only needed for real models
python -m tool_faith gen-tasks --out tasks.json

# Before: baseline prompt
python -m tool_faith run --agent anthropic:<model-id> --prompt prompts/v1_baseline.txt \
    --trials 5 --out runs/before.json --label before

# Look at what failed, change ONE thing in the prompt, save it as a new file
python -m tool_faith failures runs/before.json

# After: fixed prompt
python -m tool_faith run --agent anthropic:<model-id> --prompt prompts/v2_grounded.txt \
    --trials 5 --out runs/after.json --label after

python -m tool_faith compare runs/before.json runs/after.json
```

Keep the same model, tasks and trial count for both runs. Change one thing at a time (prompt wording, tool descriptions, a required-tool rule), so you can say what caused the change.

## Plugging in your own agent

An agent is any object with `run(task, system_prompt, ctx) -> final_text`. Call tools through `ctx.call(name, args)`, which records each call for scoring. See `AnthropicAgent` in `tool_faith/agents.py`. To use LangGraph, wrap your graph so its tool node calls `ctx.call`.

To test your own tools, replace `tools.py` and `data.py`, and regenerate tasks in `tasks.py`. Each task lists `required_calls` and `expected_regex`.

## Limits

- Correctness uses regexes, so a correct answer worded oddly can be marked wrong. Read `failures` output before trusting a number.
- The grounding check only covers numbers (3+ digits or with a decimal point). It does not catch a wrong status word or a wrong day count.
- 34 tasks is small. Use more trials, add tasks, and report the intervals.
- Model outputs vary between runs. Report the number of trials with every result.
