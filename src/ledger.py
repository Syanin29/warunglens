def validate(record, stated_total=None):
    calc = sum(i["total"] for i in record["items"])
    issues = []
    if stated_total is not None and stated_total != calc:
        issues.append(f"total mismatch: stated {stated_total} vs calc {calc}")
    return {"calc_total": calc, "issues": issues, "needs_correction": bool(issues)}
