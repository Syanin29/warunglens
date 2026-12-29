# VisionPsy entry — siap submit (paste ke DoraHacks saat window buka)

Window: buka 11 Jan 2027 12:00 UTC (20:00 WITA), tutup 17 Jan 2027
16:00 UTC (18 Jan 00:00 WITA). JANGAN submit sebelum window / sebelum
hasil VisionPsy2 asli masuk RESULTS.md + demo final direkam ulang.
Prize pool 2,750 USDT (1,250/750/500 + Community Reach 250).

## Title
WarungLens — photo of a warung receipt becomes a credit-ledger record

## Track
Everyday apps

## Description (paste)
Indonesian warung (small shop) owners still record customer credit
(utang) in paper notebooks, copied by hand from paper receipts that get
lost. WarungLens turns a photo of a nota/struk or price label into a
structured, validated ledger record: VisionPsy2 (qvac/VisionPsy2-850M)
reads items, quantities and prices; the pipeline validates line totals
and the stated total; any mismatch is flagged for the owner to correct
before saving (the original misread stays in an audit trail); the
corrected record is exported as a WarungLink utang/piutang entry.

Tricky case included: a blurry receipt where one price is misread —
the total mismatch is caught, flagged, corrected by the owner, and only
then saved. Nothing is silently written to the ledger.

Built for this hackathon: VisionPsy2 adapter + prompt, validation /
correction / export pipeline, fixtures, 8/8 tests, demo video.
Reused: WarungLink ledger concept (my own prior project).
Honest status: pre-window draft runs a clearly-labeled mock reader;
real VisionPsy2 runs, photos, latencies and errors are recorded in
RESULTS.md during the 11–17 Jan build window, and the demo is
re-recorded with real model output before submission.

## Links
- Repo: https://github.com/Syanin29/warunglens
- Demo video (draft, mock-labeled, ≤2 min): GitHub release asset —
  final: public YouTube link, plays without login (upload in-window)
- Results: RESULTS.md in repo

## Checklist sebelum klik submit (in-window)
- [ ] VisionPsy2 asli jalan (llama.cpp quantized / Transformers),
      device+runtime+latency dicatat
- [ ] 4 contoh RESULTS.md terisi dari run asli (bersih, label,
      buram, tulisan tangan) + foto milik sendiri tanpa data pribadi
- [ ] Demo final ≤2:00 direkam ulang dgn output asli, upload YouTube
      publik, cek play tanpa login, paste via +Video di Build form
- [ ] Repo publik, README setup/run, prompt + model version tercantum
- [ ] Submit sebelum 17 Jan 16:00 UTC, tangkap ID/status resmi DoraHacks
      (tanpa ID = UNCONFIRMED, jangan klaim terkirim)
- [ ] Community Reach 250: share link publik orang mencoba/feedback
