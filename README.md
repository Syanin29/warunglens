# WarungLens

Vision agent for Indonesian warung (small shop) receipts and price labels.
Photo of a nota/struk or label harga → VisionPsy2 reads items/prices →
totals validated → owner corrects misreads → utang/piutang (credit ledger)
record exported for WarungLink.

Built for **VisionPsy Hackathon: Build Agents That See** (Everyday apps
track, DoraHacks, 2,750 USDT pool). Submissions open 11 Jan 2027 12:00 UTC
(20:00 WITA), close 17 Jan 2027 16:00 UTC (18 Jan 00:00 WITA).

## Status (honest)

Pipeline is real and tested (8/8); the reader plugged in today is a
**mock/local reader** (`src/reader_mock.py`, clearly labeled in every
output). **No VisionPsy2 results are claimed yet.** The adapter
(`src/reader_visionpsy.py`, model `qvac/VisionPsy2-850M`, prompt included)
is ready; the model itself will run during the build window (11–17 Jan) —
this dev VM has ~0.9 GiB RAM free and no torch, so running the 850M model
here would endanger other work. `RESULTS.md` separates mock pipeline runs
(done) from real model runs (TBD in-window). Demo video draft (≤2 min,
mock-labeled) is in the repo releases; final demo re-recorded in-window
with real model output.

## Pipeline

1. Reader returns structured items: name, qty, unit price, total
   (+ stated total when visible).
2. `src/ledger.py` validates: line totals, suspicious qty/price,
   stated-vs-calc mismatch → flags `needs_correction`.
3. Owner applies manual corrections; original misread kept for audit.
4. Corrected record exported as WarungLink JSON (utang/piutang).

## Run

```bash
python3 tests/test_pipeline.py        # 8/8 PASS
python3 src/pipeline.py examples/nota-sample.txt --stated-total 90000
# Tricky case: blurry nota, gula misread 11000 (true 14000) -> mismatch
# flagged (calc 63000 vs stated 69000), correction fixes it, export:
python3 src/pipeline.py examples/nota-blurry.txt --stated-total 69000 \
    --correct "Gula pasir=14000" --customer "Bu Sari" --export
```

## Reproducibility (for judges)

- Device: Linux VM, Python 3.12, stdlib only for pipeline/tests.
- Model (in-window): `qvac/VisionPsy2-850M`, image before question,
  `enable_thinking=False` per official guidance; prompt in
  `src/reader_visionpsy.py`. Runtime: llama.cpp quantized build or
  Transformers (examples: github.com/tether-ai-research/qvac-visionpsy2).
- Reused: WarungLink ledger concept (own prior project). Built this
  hackathon: reader adapter + prompt, validation/correction/export
  pipeline, fixtures, tests, demo.
- Results: `RESULTS.md`. Entry text ready to paste: `ENTRY.md`.
