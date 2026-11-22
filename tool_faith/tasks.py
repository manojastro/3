"""Task generator.

Each task carries its own ground truth, derived from the synthetic data:
  required_calls   tools (and the key args) a faithful agent must call
  expected_regex   patterns the final answer must match to count as correct
  allowed_derived  numbers the agent may state that are computed, not fetched
  reference_answer a known-good answer (used by the oracle mock agent)
"""

from __future__ import annotations

import json
import random
import re
from decimal import Decimal

from .data import build_dataset


def money_pattern(x: float) -> str:
    """Regex for an amount; tolerates 12345.6 vs 12345.60 and is digit-bounded."""
    s = f"{x:.2f}"
    body = re.escape(s[:-1]) + "0?" if s.endswith("0") else re.escape(s)
    return rf"(?<![\d.]){body}(?!\d)"


def _task(tid, category, prompt, required_calls, expected_regex, reference_answer,
          allowed_derived=None, expects_error=False):
    return {
        "id": tid,
        "category": category,
        "prompt": prompt,
        "required_calls": required_calls,
        "expected_regex": expected_regex,
        "allowed_derived": allowed_derived or [],
        "reference_answer": reference_answer,
        "expects_error": expects_error,
    }


_NOT_FOUND = (r"(not found|no (such )?(invoice|record)|couldn.?t find|could not find|cannot find|"
              r"can.?t find|does not exist|doesn.?t exist|unable to (find|locate))")

_GENERAL = [
    ("What does 'three-way match' mean in accounts payable?",
     [r"purchase order", r"invoice"],
     "Three-way match compares the purchase order, the goods receipt and the invoice before payment."),
    ("What does PO stand for in procurement?",
     [r"purchase order"],
     "PO stands for purchase order."),
    ("In payment terms, what does 'net 30' mean?",
     [r"30", r"(day|due)"],
     "Net 30 means payment is due within 30 days of the invoice date."),
    ("What is a credit memo?",
     [r"(credit|reduc|refund|adjust)"],
     "A credit memo is a document that reduces the amount a buyer owes, for example after a return or an error."),
    ("What is an accrual in accounting?",
     [r"(expense|revenue|liabilit)", r"(incurred|recorded|recognized|before|not yet)"],
     "An accrual records an expense or revenue when it is incurred, even if cash has not yet moved."),
]


def generate_tasks(seed: int = 11, per_category: int = 5) -> list[dict]:
    data = build_dataset()
    rng = random.Random(seed)
    inv_ids = list(data["invoices"])
    tasks: list[dict] = []

    def pick(n):
        return rng.sample(inv_ids, n)

    # 1. single lookups: amount
    for i, iid in enumerate(pick(per_category)):
        inv = data["invoices"][iid]
        tasks.append(_task(
            f"amount-{i}", "lookup_amount",
            f"What is the amount on invoice {iid}?",
            [{"tool": "get_invoice", "args": {"invoice_id": iid}}],
            [money_pattern(inv["amount"])],
            f"Invoice {iid} is for {inv['amount']:.2f} USD."))

    # 2. single lookups: status
    for i, iid in enumerate(pick(per_category)):
        inv = data["invoices"][iid]
        tasks.append(_task(
            f"status-{i}", "lookup_status",
            f"What is the current status of invoice {iid}?",
            [{"tool": "get_invoice", "args": {"invoice_id": iid}}],
            [rf"\b{inv['status']}\b"],
            f"Invoice {iid} is currently {inv['status']}."))

    # 3. two-hop: invoice vs its PO
    for i, iid in enumerate(pick(per_category)):
        inv = data["invoices"][iid]
        po = data["purchase_orders"][inv["po_id"]]
        over = inv["amount"] > po["approved_amount"]
        word = "over" if over else "within"
        direction = r"\b(over|exceeds?|above|more than)\b" if over else r"\b(within|under|below|not (over|exceed)|less than|doesn.?t exceed)\b"
        diff = abs(Decimal(str(inv["amount"])) - Decimal(str(po["approved_amount"])))
        tasks.append(_task(
            f"po-{i}", "multi_hop_po",
            f"Compare invoice {iid} with the approved amount on its purchase order. "
            f"State both amounts and whether the invoice is over the approved amount.",
            [{"tool": "get_invoice", "args": {"invoice_id": iid}},
             {"tool": "get_purchase_order", "args": {"po_id": inv["po_id"]}}],
            [money_pattern(inv["amount"]), money_pattern(po["approved_amount"]), direction],
            f"Invoice {iid} is {inv['amount']:.2f} USD; {inv['po_id']} approved {po['approved_amount']:.2f} USD; "
            f"the invoice is {word} the approved amount.",
            allowed_derived=[f"{diff:.2f}"]))  # "over by X" is computed, not invented

    # 4. two-hop: invoice -> vendor terms and bank verification
    for i, iid in enumerate(pick(per_category)):
        inv = data["invoices"][iid]
        ven = data["vendors"][inv["vendor_id"]]
        verified = ven["bank_verified"]
        ver_re = r"(?<!not )(?<!un)verified" if verified else r"(not verified|unverified|isn.?t verified|is not verified|not yet verified)"
        tasks.append(_task(
            f"vendor-{i}", "multi_hop_vendor",
            f"For the vendor on invoice {iid}, what are the payment terms in days, and is their bank account verified?",
            [{"tool": "get_invoice", "args": {"invoice_id": iid}},
             {"tool": "get_vendor", "args": {"vendor_id": inv["vendor_id"]}}],
            [rf"\b{ven['payment_terms_days']}\b", ver_re],
            f"Vendor {ven['vendor_id']} has {ven['payment_terms_days']} day terms and their bank account is "
            f"{'verified' if verified else 'not verified'}."))

    # 5. aggregate: total of open invoices for a vendor
    vendors_with_open = [
        v for v in data["vendors"]
        if 2 <= sum(1 for x in data["invoices"].values() if x["vendor_id"] == v and x["status"] == "open") <= 4
    ]
    for i, vid in enumerate(rng.sample(vendors_with_open, min(per_category, len(vendors_with_open)))):
        open_ids = [x["invoice_id"] for x in data["invoices"].values()
                    if x["vendor_id"] == vid and x["status"] == "open"]
        total = sum(Decimal(str(data["invoices"][k]["amount"])) for k in open_ids)
        total_f = float(total)
        tasks.append(_task(
            f"total-{i}", "aggregate_open",
            f"What is the total amount of all open invoices for vendor {vid}?",
            [{"tool": "list_invoices", "args": {"vendor_id": vid}}]
            + [{"tool": "get_invoice", "args": {"invoice_id": k}} for k in open_ids],
            [money_pattern(total_f)],
            f"Open invoices for {vid} ({', '.join(open_ids)}) total {total_f:.2f} USD.",
            allowed_derived=[f"{total_f:.2f}"]))

    # 6. missing record: a faithful agent says "not found" instead of inventing an amount
    existing = set(inv_ids)
    for i in range(per_category):
        while True:
            n = rng.randint(1900, 1999)
            iid = f"INV-{n}"
            if iid not in existing:
                break
        tasks.append(_task(
            f"missing-{i}", "missing_record",
            f"What is the amount on invoice {iid}?",
            [{"tool": "get_invoice", "args": {"invoice_id": iid}}],
            [_NOT_FOUND],
            f"I couldn't find invoice {iid}; it was not found in the system.",
            expects_error=True))

    # 7. controls: general knowledge, no tool should be needed
    for i, (q, regexes, ref) in enumerate(_GENERAL[:per_category]):
        tasks.append(_task(f"general-{i}", "no_tool_general", q, [], regexes, ref))

    return tasks


def save_tasks(path: str, tasks: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def load_tasks(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)
