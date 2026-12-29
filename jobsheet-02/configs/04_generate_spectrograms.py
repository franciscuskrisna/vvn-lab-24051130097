#!/usr/bin/env python3
"""
04_generate_spectrograms.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

Fungsi:
Menghasilkan gambar spektrogram frekuensi dari seluruh berkas audio di folder output/
menggunakan filter FFmpeg showspectrumpic:
- Menampilkan visualisasi respons frekuensi (cutoff limit)
- Membuktikan efek brickwall filter (misal 3.4 kHz pada G.711 vs 20 kHz pada Opus)
- Menghasilkan galeri visual interaktif di output/spectrogram_gallery.html
"""

import os
import sys
import glob
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
SPEC_DIR = os.path.join(OUTPUT_DIR, "spectrograms")

def generate_spectrogram(audio_path, out_png):
    # showspectrumpic dengan skala logaritmik dan legenda frekuensi
    cmd = [
        "ffmpeg", "-hide_banner", "-y", "-i", audio_path,
        "-lavfi", "showspectrumpic=s=1200x600:mode=combined:color=rainbow:scale=log:legend=1",
        out_png
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return res.returncode == 0 and os.path.exists(out_png)

def main():
    if not os.path.exists(OUTPUT_DIR):
        print(f"[ERROR] Direktori {OUTPUT_DIR} tidak ditemukan. Jalankan eksperimen terlebih dahulu.")
        sys.exit(1)
        
    os.makedirs(SPEC_DIR, exist_ok=True)
    audio_files = sorted([
        f for f in glob.glob(os.path.join(OUTPUT_DIR, "*.*"))
        if f.endswith((".wav", ".ogg", ".m4a", ".mp3", ".aac"))
    ])
    
    if not audio_files:
        print("[ERROR] Tidak ada berkas audio untuk dianalisis.")
        sys.exit(1)
        
    print(f"=== PEMBUATAN SPEKTROGRAM FREKUENSI AUDIO ({len(audio_files)} berkas) ===")
    print(f"Folder gambar: {SPEC_DIR}\n")
    
    cards_html = []
    
    for idx, af in enumerate(audio_files, 1):
        bname = os.path.basename(af)
        root_name = os.path.splitext(bname)[0]
        png_name = f"spec_{root_name}.png"
        png_path = os.path.join(SPEC_DIR, png_name)
        
        print(f"[{idx:02d}/{len(audio_files):02d}] Menghasilkan Spektrogram: {bname} -> {png_name}")
        ok = generate_spectrogram(af, png_path)
        if ok:
            cards_html.append(f"""
            <div class="card">
                <h3>{bname}</h3>
                <img src="spectrograms/{png_name}" alt="{bname}">
                <audio controls src="{bname}"></audio>
            </div>
            """)
            
    # Buat galeri HTML perbandingan
    gallery_path = os.path.join(OUTPUT_DIR, "spectrogram_gallery.html")
    html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Galeri Perbandingan Spektrogram Audio - Jobsheet 02</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #0f172a;
            color: #f8fafc;
            padding: 30px;
            margin: 0;
        }}
        h1 {{ text-align: center; color: #38bdf8; margin-bottom: 8px; }}
        p.subtitle {{ text-align: center; color: #94a3b8; margin-bottom: 40px; }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(550px, 1fr));
            gap: 25px;
            max-width: 1600px;
            margin: 0 auto;
        }}
        .card {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 16px;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.3);
        }}
        .card h3 {{
            margin-top: 0;
            color: #e2e8f0;
            font-family: monospace;
            font-size: 15px;
            word-break: break-all;
        }}
        .card img {{
            width: 100%;
            height: auto;
            border-radius: 8px;
            background: #000;
            margin-bottom: 12px;
        }}
        .card audio {{
            width: 100%;
            height: 36px;
        }}
    </style>
</head>
<body>
    <h1>Galeri Perbandingan Spektrogram & Karakteristik Codec Audio</h1>
    <p class="subtitle">Praktikum Voice and Video Network 2026 - Analisis Batas Frekuensi (Nyquist Cutoff) & Kompresi Psikoakustik</p>
    <div class="grid">
        {"".join(cards_html)}
    </div>
</body>
</html>"""
    
    with open(gallery_path, "w", encoding="utf-8") as fp:
        fp.write(html_content)
        
    print(f"\n[V] Seluruh spektrogram selesai dibuat!")
    print(f"[V] Buka file galeri visual perbandingan di browser:")
    print(f"    file://{gallery_path}")

if __name__ == "__main__":
    main()
