# RESULTS — WarungLens

Honesty rule: mock pipeline runs and real VisionPsy2 runs are never mixed.
Real model runs happen in the build window (11–17 Jan 2027); until then
every number below is labeled MOCK and proves the pipeline, not the model.

Scoring map (official): task completion 40 · VisionPsy2 contribution 25 ·
reproducibility 20 · difficult cases 10 · demo clarity 5.

## Mock pipeline runs (done 29 Dec 2026, reader = mock-local, NOT VisionPsy2)

### Example 1 — clean receipt (`examples/nota-sample.txt`)
- Items read: 3/3 (Beras 1kg ×2 @15000, Minyak goreng ×1 @18000, Gula pasir ×3 @14000)
- Calc total 90,000 = stated 90,000 → `needs_correction: false`
- Errors: none

### Example 2 — price label (`examples/label-harga.txt`)
- Items read: 1/1 (Beras 1kg ×1 @15000), total 15,000, no correction needed

### Example 3 — tricky case (`examples/nota-blurry.txt`, simulated blurry misread)
- Misread: Gula pasir @11,000 (true 14,000) → calc 63,000 vs stated 69,000
- Validation flags: `total mismatch: stated 69000 vs calc 63000`,
  `needs_correction: true` — the error is caught, not silently saved
- Manual correction `Gula pasir=14000` → total 69,000, validation clean,
  correction kept in `corrections_applied` for audit
- Export: WarungLink utang record for the customer, JSON verified

Tests: `python3 tests/test_pipeline.py` → 8/8 PASS (incl. VisionPsy2
text-parser tests; parser only, model not run).

## Real VisionPsy2 runs (TBD in-window 11–17 Jan — do not fill from mock)

For each: input photo (own, no personal data), raw model text, correct
items/total, errors, correction applied, device + runtime + latency.
1. Clean receipt photo — TBD
2. Price label photo — TBD
3. Tricky: blurry/crumpled nota — TBD (required)
4. Tricky 2: handwritten utang note — TBD
