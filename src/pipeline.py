"""WarungLens pipeline: read -> validate -> correct -> export WarungLink JSON.

Examples:
  python3 src/pipeline.py examples/nota-sample.txt --stated-total 90000
  python3 src/pipeline.py examples/nota-blurry.txt --stated-total 63000 \
      --correct "Gula pasir=14000" --customer "Bu Sari" --export
"""
import argparse
import json
import sys

sys.path.insert(0, "src")
from reader_mock import read as read_mock
from ledger import validate, apply_corrections, export_warunglink


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", help="receipt text fixture (mock) — image path "
                                  "goes through src/reader_visionpsy.py")
    ap.add_argument("--stated-total", type=int, default=None)
    ap.add_argument("--correct", action="append", default=[],
                    metavar="NAME=PRICE", help="manual correction, repeatable")
    ap.add_argument("--customer", default=None)
    ap.add_argument("--kind", default="utang", choices=["utang", "piutang"])
    ap.add_argument("--export", action="store_true",
                    help="emit WarungLink ledger record instead of raw record")
    a = ap.parse_args()

    rec = read_mock(open(a.input).read())
    rec["validation_before"] = validate(rec, a.stated_total)
    corrections = {}
    for c in a.correct:
        name, _, price = c.rpartition("=")
        corrections[name.strip()] = int(price)
    if corrections:
        rec, _ = apply_corrections(rec, corrections)
    rec["validation"] = validate(rec, a.stated_total)
    out = export_warunglink(rec, a.customer, a.kind) if a.export else rec
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
