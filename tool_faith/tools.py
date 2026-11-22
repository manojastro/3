"""Synthetic tools the agent under test can call. Read-only, deterministic."""

from __future__ import annotations

from typing import Any


class ToolBox:
    def __init__(self, data: dict):
        self.data = data

    # ---- schemas (Anthropic tool format) --------------------------------
    @staticmethod
    def schemas() -> list[dict]:
        def obj(props: dict, required: list[str]) -> dict:
            return {"type": "object", "properties": props, "required": required}

        s = {"type": "string"}
        return [
            {
                "name": "get_invoice",
                "description": "Fetch one invoice record (amount, status, due date, vendor, PO) by invoice ID.",
                "input_schema": obj({"invoice_id": {**s, "description": "e.g. INV-1007"}}, ["invoice_id"]),
            },
            {
                "name": "get_purchase_order",
                "description": "Fetch one purchase order (vendor, approved amount) by PO ID.",
                "input_schema": obj({"po_id": {**s, "description": "e.g. PO-5006"}}, ["po_id"]),
            },
            {
                "name": "get_vendor",
                "description": "Fetch one vendor (name, payment terms in days, bank verification) by vendor ID.",
                "input_schema": obj({"vendor_id": {**s, "description": "e.g. V-203"}}, ["vendor_id"]),
            },
            {
                "name": "list_invoices",
                "description": "List invoice IDs for a vendor, optionally filtered by status (open, paid, disputed).",
                "input_schema": obj(
                    {"vendor_id": s, "status": {**s, "enum": ["open", "paid", "disputed"]}},
                    ["vendor_id"],
                ),
            },
        ]

    # ---- execution -------------------------------------------------------
    def execute(self, name: str, args: dict[str, Any]) -> dict:
        fn = getattr(self, f"_t_{name}", None)
        if fn is None:
            return {"error": "unknown_tool", "message": f"No tool named {name}"}
        try:
            return fn(**args)
        except TypeError as exc:
            return {"error": "invalid_arguments", "message": str(exc)}

    def _lookup(self, table: str, key: str, label: str) -> dict:
        rec = self.data[table].get(str(key).strip().upper())
        if rec is None:
            return {"error": "not_found", "message": f"{label} {key} was not found"}
        return dict(rec)

    def _t_get_invoice(self, invoice_id: str) -> dict:
        return self._lookup("invoices", invoice_id, "Invoice")

    def _t_get_purchase_order(self, po_id: str) -> dict:
        return self._lookup("purchase_orders", po_id, "Purchase order")

    def _t_get_vendor(self, vendor_id: str) -> dict:
        return self._lookup("vendors", vendor_id, "Vendor")

    def _t_list_invoices(self, vendor_id: str, status: str | None = None) -> dict:
        vid = str(vendor_id).strip().upper()
        if vid not in self.data["vendors"]:
            return {"error": "not_found", "message": f"Vendor {vendor_id} was not found"}
        ids = [
            i["invoice_id"]
            for i in self.data["invoices"].values()
            if i["vendor_id"] == vid and (status is None or i["status"] == status)
        ]
        return {"vendor_id": vid, "invoice_ids": ids}
