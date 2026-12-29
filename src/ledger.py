"""Validation, manual correction, and WarungLink export for WarungLens records."""


def validate(record, stated_total=None):
    calc = sum(i["total"] for i in record["items"])
    issues = []
    if not record["items"]:
        issues.append("no items read")
    for i in record["items"]:
        if i["qty"] <= 0 or i["unit_price"] <= 0:
            issues.append(f"suspicious qty/price: {i['name']}")
        if i["total"] != i["qty"] * i["unit_price"]:
            issues.append(f"line total mismatch: {i['name']}")
    if stated_total is not None and stated_total != calc:
        issues.append(f"total mismatch: stated {stated_total} vs calc {calc}")
    return {"calc_total": calc, "issues": issues,
            "needs_correction": bool(issues)}


def apply_corrections(record, corrections):
    """corrections: {item_name: new_unit_price}. Returns (record, applied[]).

    The warung owner fixes a misread price before anything is saved; the
    original read is kept in `corrections_applied` for audit/results.
    """
    applied = []
    for item in record["items"]:
        if item["name"] in corrections:
            old = item["unit_price"]
            item["unit_price"] = int(corrections[item["name"]])
            item["total"] = item["qty"] * item["unit_price"]
            applied.append({"name": item["name"], "from": old,
                            "to": item["unit_price"]})
    record["grand_total"] = sum(i["total"] for i in record["items"])
    record["corrections_applied"] = applied
    return record, applied


def export_warunglink(record, customer=None, kind="utang"):
    """Shape a corrected record for the WarungLink credit ledger."""
    return {
        "source": "warunglens",
        "kind": kind,  # utang (customer owes shop) | piutang (shop is owed)
        "customer": customer,
        "items": record["items"],
        "grand_total_idr": record["grand_total"],
        "reader": record.get("reader"),
        "corrections_applied": record.get("corrections_applied", []),
    }
