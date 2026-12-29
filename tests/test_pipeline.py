import sys
sys.path.insert(0, "src")
from reader_mock import read
from reader_visionpsy import parse_model_text
from ledger import validate, apply_corrections, export_warunglink


def test_parse_clean():
    rec = read(open("examples/nota-sample.txt").read())
    assert len(rec["items"]) == 3
    assert rec["grand_total"] == 30000 + 18000 + 42000
    assert validate(rec, 90000)["needs_correction"] is False


def test_mismatch_flagged():
    rec = read(open("examples/nota-blurry.txt").read())
    v = validate(rec, 69000)
    assert v["needs_correction"] is True
    assert "total mismatch: stated 69000 vs calc 63000" in v["issues"]


def test_correction_fixes_tricky_case():
    rec = read(open("examples/nota-blurry.txt").read())
    rec, applied = apply_corrections(rec, {"Gula pasir": 14000})
    assert applied == [{"name": "Gula pasir", "from": 11000, "to": 14000}]
    assert rec["grand_total"] == 69000
    assert validate(rec, 69000)["needs_correction"] is False


def test_export_shape():
    rec = read(open("examples/nota-sample.txt").read())
    out = export_warunglink(rec, customer="Bu Sari")
    assert out["kind"] == "utang" and out["grand_total_idr"] == 90000
    assert out["reader"] == "mock-local (not VisionPsy2)"


def test_price_label():
    rec = read(open("examples/label-harga.txt").read())
    assert rec["items"][0]["name"] == "Beras 1kg"
    assert rec["grand_total"] == 15000


def test_empty_read_flagged():
    rec = read("tidak terbaca\n")
    assert validate(rec)["needs_correction"] is True


def test_visionpsy_text_parser():
    # Parser only — model itself not run yet (see RESULTS.md honesty note).
    text = "Beras 1kg x2 @ 15000\n- Gula pasir x3 @ 14000\nTOTAL 72000\n"
    rec = parse_model_text(text)
    assert len(rec["items"]) == 2 and rec["stated_total"] == 72000
    assert rec["grand_total"] == 72000
    assert validate(rec, rec["stated_total"])["needs_correction"] is False


def test_unreadable_price_flagged():
    rec = parse_model_text("Minyak goreng x1 @ 0\nTOTAL 18000\n")
    assert validate(rec, 18000)["needs_correction"] is True


CASES = [test_parse_clean, test_mismatch_flagged,
         test_correction_fixes_tricky_case, test_export_shape,
         test_price_label, test_empty_read_flagged,
         test_visionpsy_text_parser, test_unreadable_price_flagged]

if __name__ == "__main__":
    for t in CASES:
        t()
    print(f"{len(CASES)}/{len(CASES)} PASS")
