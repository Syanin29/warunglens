import json, sys
sys.path.insert(0, "src")
from reader_mock import read
from ledger import validate

if __name__ == "__main__":
    text = open(sys.argv[1]).read()
    rec = read(text)
    rec["validation"] = validate(rec)
    print(json.dumps(rec, indent=2, ensure_ascii=False))
