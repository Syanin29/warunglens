# WarungLens

Vision agent for Indonesian warung (small shop) receipts and price labels.
Photo of a nota/struk or label harga -> vision model reads items/prices ->
manual correction -> record utang/piutang (credit ledger) in WarungLink.

Built for VisionPsy Hackathon: Build Agents That See (Everyday apps track),
submit window 11 Jan 20:00 - 18 Jan 00:00 WITA.

## Status (honest)
Prototype pipeline with a **mock/local reader** (`src/reader_mock.py`) that is
clearly labeled. No VisionPsy2 results are claimed yet: the official model
will be plugged in during the build window (11-17 Jan) and RESULTS.md will
only contain real runs.

## Pipeline
1. `src/pipeline.py` loads a receipt image (or sample text fixture).
2. Reader returns structured items: name, qty, unit price, total.
3. `src/ledger.py` validates totals, flags mismatches for manual correction.
4. Corrected record exported as JSON for WarungLink.

## Run
```bash
python3 src/pipeline.py examples/nota-sample.txt
python3 -m pytest tests/ -q   # or: python3 tests/test_pipeline.py
```

## Demo video plan (<=2 min)
See VIDEO-PLAN.md.
