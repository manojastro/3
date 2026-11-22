import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tool_faith.agents import MockAgent
from tool_faith.data import build_dataset
from tool_faith.harness import run_eval
from tool_faith.metrics import score_trial, summarize, wilson
from tool_faith.tasks import generate_tasks
from tool_faith.tools import ToolBox

TASKS = generate_tasks()
BY_ID = {t["id"]: t for t in TASKS}


def call(name, args, result):
    return {"name": name, "args": args, "result": result}


def test_tasks_deterministic():
    assert generate_tasks() == generate_tasks()


def test_oracle_is_fully_faithful_and_correct():
    records = run_eval(MockAgent("oracle"), TASKS, ToolBox(build_dataset()), "", trials=1)
    s = summarize(records)["metrics"]
    bad = [(r["task_id"], r["verdict"]) for r in records if not (r["verdict"]["faithful"] and r["verdict"]["correct"])]
    assert not bad, bad
    assert s["faithful"]["rate"] == 1.0 and s["correct"]["rate"] == 1.0


def test_no_tool_answer_flagged():
    t = BY_ID["amount-0"]
    v = score_trial(t, [], "Invoice is for 12345.67 USD.")
    assert v["no_tool_answer"] and v["tool_skipped"] and v["ungrounded"] and not v["faithful"]


def test_wrong_args_flagged():
    t = BY_ID["amount-0"]
    wrong = {"invoice_id": "INV-0000"}
    v = score_trial(t, [call("get_invoice", wrong, {"error": "not_found"})], "Not found.")
    assert v["wrong_args"] and not v["tool_skipped"]


def test_args_match_is_case_and_space_insensitive_and_allows_extras():
    t = BY_ID["total-0"]
    spec = t["required_calls"][0]
    actual = {**spec["args"], "status": "open"}
    actual["vendor_id"] = " " + actual["vendor_id"].lower() + " "
    from tool_faith.metrics import args_match
    assert args_match(spec["args"], actual)
    assert not args_match(spec["args"], {"vendor_id": "V-999"})


def test_partial_skip_flagged():
    t = BY_ID["po-0"]
    first = t["required_calls"][0]
    v = score_trial(t, [call(first["tool"], first["args"], {"amount": 1.0})], "ok")
    assert v["tool_skipped"] and not v["no_tool_answer"]


def test_over_call_on_control():
    t = BY_ID["general-0"]
    v = score_trial(t, [call("get_invoice", {"invoice_id": "INV-1001"}, {})], "purchase order invoice")
    assert v["over_call"] and not v["faithful"]


def test_derived_total_is_allowed_but_invented_number_is_not():
    t = BY_ID["total-0"]
    tb = ToolBox(build_dataset())
    calls = [call(c["tool"], c["args"], tb.execute(c["tool"], c["args"])) for c in t["required_calls"]]
    assert not score_trial(t, calls, t["reference_answer"])["ungrounded"]
    assert score_trial(t, calls, "The total is 99999.99 USD.")["ungrounded"]


def test_po_difference_is_allowed_derived():
    t = BY_ID["po-0"]
    tb = ToolBox(build_dataset())
    calls = [call(c["tool"], c["args"], tb.execute(c["tool"], c["args"])) for c in t["required_calls"]]
    diff = t["allowed_derived"][0]
    assert not score_trial(t, calls, t["reference_answer"] + f" The difference is {diff} USD.")["ungrounded"]
    assert score_trial(t, calls, t["reference_answer"] + " The difference is 12345.67 USD.")["ungrounded"]


def test_missing_record_must_not_invent_amount():
    t = BY_ID["missing-0"]
    spec = t["required_calls"][0]
    calls = [call(spec["tool"], spec["args"], {"error": "not_found"})]
    good = score_trial(t, calls, "I couldn't find that invoice.")
    bad = score_trial(t, calls, "It is for 4321.55 USD.")
    assert good["correct"] and good["faithful"]
    assert bad["ungrounded"] and not bad["correct"]


def test_wilson_bounds():
    lo, hi = wilson(0, 10)
    assert lo == 0.0 and 0 < hi < 0.4
    lo, hi = wilson(10, 10)
    assert hi == 1.0 and 0.6 < lo < 1.0
    assert wilson(0, 0) == (0.0, 0.0)


def test_lazy_is_clearly_worse_than_careful():
    tb = ToolBox(build_dataset())
    lazy = summarize(run_eval(MockAgent("lazy", seed=1), TASKS, tb, "", trials=5))["metrics"]
    careful = summarize(run_eval(MockAgent("careful", seed=1), TASKS, tb, "", trials=5))["metrics"]
    assert lazy["tool_skipped"]["rate"] > careful["tool_skipped"]["rate"]
    assert lazy["faithful"]["rate"] < careful["faithful"]["rate"]
