"""Synthetic accounts-payable dataset.

Everything is generated from a seed, so the values cannot be known to a model
from training data. A correct number in an answer therefore has to come from a
tool result (or from arithmetic on tool results).
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from decimal import Decimal

_FIRST = ["Alder", "Birchfield", "Cobalt", "Dunmore", "Eastgate", "Fernhill", "Granite", "Harlow"]
_SECOND = ["Ridge", "Valley", "Harbor", "Meadow", "Summit", "Brook", "Forge", "Crest"]
_KIND = ["Supplies", "Logistics", "Components", "Packaging", "Tooling", "Services"]

STATUSES = ["open", "paid", "disputed"]


def build_dataset(seed: int = 7, n_vendors: int = 8, n_invoices: int = 40) -> dict:
    rng = random.Random(seed)

    vendors: dict[str, dict] = {}
    for i in range(n_vendors):
        vid = f"V-{200 + i}"
        vendors[vid] = {
            "vendor_id": vid,
            "name": f"{_FIRST[i % len(_FIRST)]} {rng.choice(_SECOND)} {rng.choice(_KIND)}",
            "payment_terms_days": rng.choice([15, 30, 45, 60]),
            "bank_verified": rng.random() > 0.3,
        }

    purchase_orders: dict[str, dict] = {}
    invoices: dict[str, dict] = {}
    vendor_ids = list(vendors)
    start = date(2026, 1, 5)
    for i in range(n_invoices):
        vid = vendor_ids[i % len(vendor_ids)] if i < len(vendor_ids) * 2 else rng.choice(vendor_ids)
        po_id = f"PO-{5000 + i}"
        approved = Decimal(str(round(rng.uniform(2000, 90000), 2)))
        factor = Decimal(str(rng.choice([0.82, 0.9, 0.97, 1.0, 1.04, 1.1, 1.15])))
        amount = (approved * factor).quantize(Decimal("0.01"))
        purchase_orders[po_id] = {
            "po_id": po_id,
            "vendor_id": vid,
            "approved_amount": float(approved),
            "currency": "USD",
        }
        inv_id = f"INV-{1001 + i}"
        invoices[inv_id] = {
            "invoice_id": inv_id,
            "vendor_id": vid,
            "po_id": po_id,
            "amount": float(amount),
            "currency": "USD",
            "status": rng.choice(STATUSES),
            "due_date": (start + timedelta(days=rng.randint(0, 300))).isoformat(),
        }

    return {"vendors": vendors, "purchase_orders": purchase_orders, "invoices": invoices}
