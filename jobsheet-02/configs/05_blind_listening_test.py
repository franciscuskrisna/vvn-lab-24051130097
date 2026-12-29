#!/usr/bin/env python3
"""
05_blind_listening_test.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

Fungsi:
Melakukan uji dengar subjektif buta ganda (Blind Listening Test) secara teracak:
- Mengacak urutan berkas audio menjadi 'Sampel A', 'Sampel B', dst.
- Memutar audio ke perangkat dengar (headset) responden
- Mencatat skor skala ITU-T MOS (1 - 5)
- Membuka mapping acak di akhir sesi dan menghasilkan rekapitulasi CSV/Markdown
"""

import os
import sys
import random
import subprocess
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

MOS_RUBRIC = """
Skala Penilaian ITU-T MOS (Mean Opinion Score):
  [5] Sangat Baik (Excellent) : Kualitas sempurna, tidak ada penurunan terdengar.
  [4] Baik (Good)             : Kualitas jernih, penurunan terasa sedikit tapi tidak mengganggu.
  [3] Cukup (Fair)            : Kualitas sedang, penurunan terasa jelas tapi percakapan tetap dapat dimengerti.
  [2] Buruk (Poor)            : Kualitas jelek, distorsi / artefak kompresi sangat kentara.
  [1] Sangat Buruk (Bad)      : Kualitas sangat rusak, ucapan hampir tidak dapat dipahami.
"""

def play_audio(audio_path):
    print(f"   [>] Sedang memutar audio... (tekan Ctrl+C jika ingin menghentikan pemutaran)")
    try:
        if sys.platform == "darwin":
            subprocess.run(["afplay", audio_path])
        elif sys.platform.startswith("linux"):
            subprocess.run(["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", audio_path])
        elif sys.platform == "win32":
            subprocess.run(["powershell", "-c", f'(New-Object Media.SoundPlayer "{audio_path}").PlaySync();'])
        else:
            subprocess.run(["ffplay", "-nodisp", "-autoexit", audio_path])
    except KeyboardInterrupt:
        print("\n   [!] Pemutaran dihentikan.")
    except Exception as e:
        print(f"\n   [!] Tidak dapat memutar otomatis ({e}). Silakan putar berkas secara manual: {audio_path}")

def main():
    if not os.path.exists(OUTPUT_DIR):
        print(f"[ERROR] Folder output belum ditemukan di {OUTPUT_DIR}. Jalankan eksperimen terlebih dahulu.")
        sys.exit(1)
        
    candidates = [
        "04_pcm_48k_stereo_reference.wav",
        "01_pcm_8k_mono.wav",
        "05_g711_mulaw_8k_mono.wav",
        "06_g711_alaw_8k_mono.wav",
        "07_opus_12k_mono.ogg",
        "08_opus_16k_mono.ogg",
        "09_opus_24k_mono.ogg",
        "10_opus_32k_mono.ogg",
        "14_aac_64k_mono.m4a",
        "16_aac_128k_stereo.m4a",
        "17_mp3_64k_mono.mp3"
    ]
    
    test_files = [os.path.join(OUTPUT_DIR, c) for c in candidates if os.path.exists(os.path.join(OUTPUT_DIR, c))]
    if len(test_files) < 3:
        # Gunakan semua file yang ada di output jika spesifik candidates belum lengkap
        test_files = [
            os.path.join(OUTPUT_DIR, f) for f in os.listdir(OUTPUT_DIR)
            if f.endswith((".wav", ".ogg", ".m4a", ".mp3"))
        ]
        
    if not test_files:
        print("[ERROR] Tidak ada berkas audio ditemukan di output/.")
        sys.exit(1)
        
    print("=" * 70)
    print("  BLIND LISTENING TEST - AUDIO CODEC QUALITY EVALUATION (MOS)")
    print("  Praktikum Voice and Video Network 2026")
    print("=" * 70)
    print(MOS_RUBRIC)
    
    tester_name = input("Nama / Inisial Penguji/Responden : ").strip() or "Anonim"
    headset_model = input("Model Headset / Perangkat Dengar : ").strip() or "Standard Headset"
    
    # Acak file
    shuffled = list(test_files)
    random.seed()
    random.shuffle(shuffled)
    
    results = []
    print("\nTekan ENTER untuk memulai pengujian...\n")
    input()
    
    for idx, audio_path in enumerate(shuffled, 1):
        token_name = f"Sampel {chr(64 + idx)}" if idx <= 26 else f"Sampel {idx}"
        print("-" * 50)
        print(f"[{idx}/{len(shuffled)}] MENGUJI: {token_name}")
        
        while True:
            play_audio(audio_path)
            choice = input(f"\nMasukkan skor MOS untuk {token_name} (1 - 5), atau 'r' untuk putar ulang: ").strip().lower()
            if choice == 'r':
                continue
            if choice in ['1', '2', '3', '4', '5']:
                score = int(choice)
                results.append({
                    "token": token_name,
                    "file": os.path.basename(audio_path),
                    "score": score
                })
                break
            else:
                print("Pilihan tidak valid! Masukkan angka 1 sampai 5, atau ketik 'r'.")
                
    print("\n" + "=" * 70)
    print(f"  HASIL UJI DENGAR SUBJEKTIF - RESPONDEN: {tester_name} ({headset_model})")
    print("=" * 70)
    print(f"{'Kode Uji':<12} | {'Nama Berkas Asli':<36} | {'Skor MOS'}")
    print("-" * 65)
    for r in results:
        print(f"{r['token']:<12} | {r['file']:<36} | {r['score']} / 5")
        
    # Simpan ke CSV
    out_csv = os.path.join(OUTPUT_DIR, f"listening_test_{tester_name.replace(' ', '_').lower()}.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as fp:
        writer = csv.writer(fp)
        writer.writerow(["Responden", "Perangkat", "Kode_Uji", "Berkas_Asli", "Skor_MOS"])
        for r in results:
            writer.writerow([tester_name, headset_model, r["token"], r["file"], r["score"]])
            
    print(f"\n[V] Hasil uji dengar telah disimpan ke: {out_csv}")
    print("Data ini dapat digabungkan dengan responden lain untuk menghitung rata-rata skor MOS per codec.")

if __name__ == "__main__":
    main()
