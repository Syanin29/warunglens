import sys; sys.path.insert(0, "src")
from reader_mock import read
from ledger import validate

def test_parse():
    rec = read(open("examples/nota-sample.txt").read())
    assert len(rec["items"]) == 3
    assert rec["grand_total"] == 30000 + 18000 + 42000
    assert validate(rec, 90000)["needs_correction"] is False
    assert validate(rec, 91000)["needs_correction"] is True
    print("OK")

if __name__ == "__main__":
    test_parse()
