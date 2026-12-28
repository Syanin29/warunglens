"""Mock reader — NOT VisionPsy2. Parses a text fixture shaped like OCR output.
Replace `read()` with the official VisionPsy2 call during build window."""
import re

def read(text: str):
    items = []
    for line in text.splitlines():
        m = re.match(r"(.+?)\s+x(\d+)\s+@\s*(\d+)", line.strip())
        if m:
            name, qty, price = m.group(1), int(m.group(2)), int(m.group(3))
            items.append({"name": name, "qty": qty, "unit_price": price,
                          "total": qty * price})
    return {"reader": "mock-local (not VisionPsy2)", "items": items,
            "grand_total": sum(i["total"] for i in items)}
