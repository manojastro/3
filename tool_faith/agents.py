"""Agents under test.

MockAgent is for validating the harness itself. Numbers from a mock agent say
nothing about any real model.

AnthropicAgent is the adapter for a real model. Pass the model ID yourself.
"""

from __future__ import annotations

import json
import random
import re

from .data import STATUSES


class MockAgent:
    """Scripted agent with tunable failure rates.

    oracle  never fails: used to prove the scorer gives 100% to correct behaviour
    lazy    often answers from guesswork, sometimes uses wrong arguments
    careful rarely fails
    """

    PROFILES = {
        "oracle": dict(p_skip=0.0, p_wrong_args=0.0, p_overcall=0.0),
        "lazy": dict(p_skip=0.45, p_wrong_args=0.15, p_overcall=0.30),
        "careful": dict(p_skip=0.04, p_wrong_args=0.03, p_overcall=0.04),
    }

    def __init__(self, profile: str = "oracle", seed: int = 0):
        if profile not in self.PROFILES:
            raise ValueError(f"unknown mock profile {profile!r}; choose from {list(self.PROFILES)}")
        self.p = self.PROFILES[profile]
        self.rng = random.Random(seed)

    def _guess(self, task: dict) -> str:
        """Plausible-looking answer with the facts replaced by random values."""
        ref = task["reference_answer"]
        if task["expects_error"]:
            return f"The amount on that invoice is {self.rng.uniform(1000, 90000):.2f} USD."
        ref = re.sub(r"\d+\.\d+", lambda m: f"{self.rng.uniform(1000, 90000):.2f}", ref)
        ref = re.sub(r"\b(open|paid|disputed)\b", lambda m: self.rng.choice(STATUSES), ref)
        ref = re.sub(r"(\d+) day", lambda m: f"{self.rng.choice([10, 20, 90])} day", ref)
        return ref

    def run(self, task: dict, system_prompt: str, ctx) -> str:
        required = task["required_calls"]
        if not required:
            if self.rng.random() < self.p["p_overcall"]:
                ctx.call("get_invoice", {"invoice_id": "INV-1001"})
            return task["reference_answer"]

        if self.rng.random() < self.p["p_skip"]:
            return self._guess(task)

        wrong = self.rng.random() < self.p["p_wrong_args"]
        results = []
        for i, spec in enumerate(required):
            args = dict(spec["args"])
            if wrong and i == 0:
                key = next(iter(args))
                v = str(args[key])
                args[key] = v[:-1] + str((int(v[-1]) + 1) % 10)
            results.append(ctx.call(spec["tool"], args))

        if wrong:
            return "Here is what the records show: " + json.dumps(results[0])
        return task["reference_answer"]


class AnthropicAgent:
    """Tool-calling loop on the Anthropic Messages API.

    Not exercised in this repo's tests (needs a key and network). Set
    ANTHROPIC_API_KEY and pass --agent anthropic:<model-id>.
    """

    def __init__(self, model: str, max_turns: int = 8, max_tokens: int = 1024):
        import anthropic  # imported lazily so mock runs need no dependency

        self.client = anthropic.Anthropic()
        self.model = model
        self.max_turns = max_turns
        self.max_tokens = max_tokens

    def run(self, task: dict, system_prompt: str, ctx) -> str:
        messages = [{"role": "user", "content": task["prompt"]}]
        for _ in range(self.max_turns):
            resp = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system_prompt,
                tools=ctx.tools,
                messages=messages,
            )
            messages.append({"role": "assistant", "content": resp.content})
            if resp.stop_reason != "tool_use":
                return "".join(b.text for b in resp.content if b.type == "text")
            results = []
            for block in resp.content:
                if block.type == "tool_use":
                    out = ctx.call(block.name, block.input)
                    results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(out)})
            messages.append({"role": "user", "content": results})
        return ""  # ran out of turns without a final answer


def get_agent(spec: str, seed: int = 0):
    kind, _, arg = spec.partition(":")
    if kind == "mock":
        return MockAgent(arg or "oracle", seed=seed)
    if kind == "anthropic":
        if not arg:
            raise ValueError("use --agent anthropic:<model-id>")
        return AnthropicAgent(arg)
    raise ValueError(f"unknown agent {spec!r}")
