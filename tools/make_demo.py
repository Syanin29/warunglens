#!/usr/bin/env python3
"""Build the WarungLens demo video (<=2 min, 1280x720, burned captions).

Slides via PIL + Indonesian narration via edge-tts (id-ID-ArdiNeural) +
ffmpeg concat. Honest labeling: this draft runs the mock reader; the
final in-window demo re-runs this script with real VisionPsy2 output.
Run: python3 tools/make_demo.py  ->  demo/warunglens-demo.mp4
"""
import asyncio
import os
import subprocess
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
BG, CARD, INK, ACCENT, MUTED, BAD, GOOD = (
    (13, 59, 64), (250, 247, 240), (26, 32, 36), (245, 166, 35),
    (180, 205, 205), (200, 48, 49), (24, 140, 84))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
OUT = os.path.join(os.path.dirname(__file__), "..", "demo")
os.makedirs(OUT, exist_ok=True)


def font(size, bold=False, mono=False):
    return ImageFont.truetype(MONO if mono else F % ("-Bold" if bold else ""), size)


SCENES = [
    dict(title="WarungLens", sub="Foto nota warung jadi catatan utang otomatis",
         body=["Pemilik warung masih mencatat utang pelanggan",
               "di buku tulis, dari nota kertas yang mudah hilang.",
               "", "WarungLens membaca foto nota, memvalidasi total,",
               "lalu menyimpan catatan utang ke WarungLink."],
         vo="WarungLens. Pemilik warung masih mencatat utang pelanggan di buku "
            "tulis, dari nota kertas yang mudah hilang. WarungLens membaca foto "
            "nota, memvalidasi totalnya, lalu menyimpan catatan utang ke WarungLink."),
    dict(title="Cara kerja", sub="Lihat, validasi, koreksi, simpan",
         body=["1. Foto nota / label harga",
               "2. VisionPsy2 membaca item dan harga",
               "3. Total divalidasi terhadap nota",
               "4. Pemilik mengoreksi bila ada salah baca",
               "5. Tersimpan sebagai utang / piutang"],
         vo="Cara kerjanya lima langkah. Foto nota atau label harga. VisionPsy dua "
            "membaca item dan harga. Total divalidasi. Pemilik mengoreksi bila ada "
            "salah baca. Lalu tersimpan sebagai catatan utang atau piutang."),
    dict(title="Contoh bersih", sub="Nota terbaca, total cocok Rp90.000",
         body=["Beras 1kg        x2 @ 15.000 = 30.000",
               "Minyak goreng    x1 @ 18.000 = 18.000",
               "Gula pasir       x3 @ 14.000 = 42.000",
               "TOTAL            90.000  =  nota 90.000  OK"],
         mono=True,
         vo="Contoh bersih. Beras, minyak goreng, dan gula pasir terbaca lengkap. "
            "Total hitungan sembilan puluh ribu rupiah, sama persis dengan total "
            "di nota. Tidak perlu koreksi."),
    dict(title="Kasus sulit: nota buram", sub="Salah baca tertangkap, bukan tersimpan diam-diam",
         body=["Gula pasir terbaca @ 11.000 (asli 14.000)",
               "Hitungan 63.000  !=  nota 69.000",
               "-> DITANDAI: total mismatch, perlu koreksi",
               "Pemilik koreksi 11.000 -> 14.000",
               "Total 69.000 cocok. Koreksi tercatat untuk audit."],
         vo="Kasus sulitnya, nota buram. Gula pasir salah terbaca sebelas ribu, "
            "padahal aslinya empat belas ribu. Sistem menandai selisih total, "
            "enam puluh tiga ribu melawan enam puluh sembilan ribu di nota. "
            "Pemilik mengoreksi, total cocok, dan koreksinya tercatat untuk audit."),
    dict(title="Tersimpan ke WarungLink", sub="Catatan utang siap, label harga juga bisa",
         body=['{ "kind": "utang", "customer": "Bu Sari",',
               '  "grand_total_idr": 69000,',
               '  "corrections_applied": [gula 11000->14000] }',
               "",
               "Label harga satuan juga terbaca: Beras 1kg Rp15.000"],
         mono=True,
         vo="Hasil akhirnya catatan utang Bu Sari sebesar enam puluh sembilan ribu "
            "rupiah di WarungLink, lengkap dengan riwayat koreksinya. Label harga "
            "satuan di rak juga bisa dibaca dengan cara yang sama."),
    dict(title="Status jujur + repo", sub="github.com/Syanin29/warunglens",
         body=["Draft ini memakai mock reader berlabel jelas.",
               "VisionPsy2 asli dijalankan di build window 11-17 Jan,",
               "hasil nyata dicatat di RESULTS.md, demo direkam ulang.",
               "",
               "Pipeline + 8/8 tes sudah jalan hari ini."],
         vo="Status jujurnya, draft ini memakai mock reader yang berlabel jelas. "
            "Model VisionPsy dua asli dijalankan pada build window sebelas sampai "
            "tujuh belas Januari, hasil nyatanya dicatat di RESULTS, dan demo ini "
            "direkam ulang. Pipeline dan delapan tesnya sudah jalan hari ini. "
            "Repo ada di github dot com slash Syanin29 slash warunglens."),
]


def slide(i, s):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=ACCENT)
    d.text((70, 56), s["title"], font=font(58, True), fill=(255, 255, 255))
    d.text((72, 132), s["sub"], font=font(30), fill=ACCENT)
    d.rounded_rectangle([70, 196, W - 70, 548], 18, fill=CARD)
    y = 232
    for line in s["body"]:
        color = BAD if "DITANDAI" in line else GOOD if line.endswith("OK") else INK
        d.text((110, y), line, font=font(31, mono=s.get("mono", False)), fill=color)
        y += 56
    d.rectangle([0, H - 104, W, H], fill=(0, 0, 0))
    d.multiline_text((70, H - 96), "\n".join(textwrap.wrap(s["vo"], 104)[:3]),
                     font=font(21), fill=(255, 255, 255), spacing=5)
    d.text((W - 190, 60), f"{i + 1}/{len(SCENES)}", font=font(26), fill=MUTED)
    path = os.path.join(OUT, f"scene{i}.png")
    img.save(path)
    return path


async def synth(i, text):
    import edge_tts
    path = os.path.join(OUT, f"scene{i}.mp3")
    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    await edge_tts.Communicate(text, "id-ID-ArdiNeural", rate="+8%",
                               proxy=proxy).save(path)
    return path


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    parts = []
    for i, s in enumerate(SCENES):
        png = slide(i, s)
        mp3 = os.path.join(OUT, f"scene{i}.mp3")
        if not os.path.exists(mp3):
            mp3 = asyncio.run(synth(i, s["vo"]))
        d = dur(mp3) + 0.45
        part = os.path.join(OUT, f"part{i}.mp4")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png,
             "-i", mp3, "-t", f"{d:.2f}", "-r", "30",
             "-vf", "scale=1280:720,format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", "-crf", "20",
             "-c:a", "aac", "-b:a", "128k", "-shortest", part], check=True)
        parts.append(part)
        print(f"scene {i}: {d:.1f}s")
    lst = os.path.join(OUT, "concat.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    final = os.path.join(OUT, "warunglens-demo.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", lst, "-c", "copy", final], check=True)
    print(f"FINAL {final} duration={dur(final):.1f}s size={os.path.getsize(final)}")


if __name__ == "__main__":
    main()
