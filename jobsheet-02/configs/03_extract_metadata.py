#!/usr/bin/env python3
"""
03_extract_metadata.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

Fungsi:
Mengekstrak metadata teknis dari seluruh berkas audio di folder output/ menggunakan ffprobe:
- Codec, Sample Rate, Kanal, Durasi, Ukuran, Actual Bitrate
- Menghitung Rasio Kompresi terhadap referensi uncompressed PCM 48 kHz stereo
- Menyimpan hasil ke output/summary_metadata.csv dan output/summary_metadata.md
"""

import os
import sys
import json
import subprocess
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def check_ffprobe():
    try:
        subprocess.run(["ffprobe", "-version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    except Exception:
        print("[ERROR] ffprobe tidak ditemukan di PATH. Pastikan FFmpeg terpasang.")
        sys.exit(1)

def get_audio_metadata(file_path):
    cmd = [
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", "-select_streams", "a:0", file_path
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        return None
    try:
        data = json.loads(res.stdout)
    except Exception:
        return None
        
    stream = data.get("streams", [{}])[0] if data.get("streams") else {}
    format_info = data.get("format", {})
    
    file_name = os.path.basename(file_path)
    file_size = int(format_info.get("size", os.path.getsize(file_path)))
    duration = float(format_info.get("duration", stream.get("duration", 0.0)))
    
    codec_name = stream.get("codec_name", "unknown")
    sample_rate = int(stream.get("sample_rate", 0))
    channels = int(stream.get("channels", 1))
    channel_layout = stream.get("channel_layout", "mono" if channels == 1 else "stereo")
    
    # Hitung actual bitrate jika tidak langsung ada di stream
    bit_rate_raw = stream.get("bit_rate") or format_info.get("bit_rate")
    if bit_rate_raw:
        actual_bitrate_kbps = round(int(bit_rate_raw) / 1000.0, 1)
    elif duration > 0:
        actual_bitrate_kbps = round((file_size * 8) / (duration * 1000.0), 1)
    else:
        actual_bitrate_kbps = 0.0
        
    return {
        "file": file_name,
        "codec": codec_name,
        "sample_rate": sample_rate,
        "channels": channels,
        "layout": channel_layout,
        "duration": round(duration, 2),
        "size_bytes": file_size,
        "size_kb": round(file_size / 1024.0, 2),
        "actual_bitrate_kbps": actual_bitrate_kbps
    }

def main():
    check_ffprobe()
    if not os.path.exists(OUTPUT_DIR):
        print(f"[ERROR] Direktori {OUTPUT_DIR} belum ada. Jalankan 02_run_codec_experiments.py terlebih dahulu.")
        sys.exit(1)
        
    files = sorted(glob.glob(os.path.join(OUTPUT_DIR, "*.*")))
    audio_files = [f for f in files if f.endswith((".wav", ".ogg", ".m4a", ".mp3", ".aac"))]
    
    if not audio_files:
        print(f"[ERROR] Tidak ada berkas audio ditemukan di {OUTPUT_DIR}.")
        sys.exit(1)
        
    print(f"Menganalisis {len(audio_files)} berkas audio menggunakan ffprobe...")
    records = []
    ref_size = None
    
    for f in audio_files:
        meta = get_audio_metadata(f)
        if meta:
            records.append(meta)
            # Acuan baseline: 04_pcm_48k_stereo
            if "pcm_48k" in meta["file"]:
                ref_size = meta["size_bytes"]
                
    if not ref_size and records:
        ref_size = records[0]["size_bytes"]
        
    for r in records:
        ratio = (ref_size / r["size_bytes"]) if r["size_bytes"] > 0 else 1.0
        savings_pct = ((ref_size - r["size_bytes"]) / ref_size) * 100.0 if ref_size else 0.0
        r["ratio"] = round(ratio, 2)
        r["savings_pct"] = round(savings_pct, 1)
        
    # 1. Tulis ke CSV
    csv_path = os.path.join(OUTPUT_DIR, "summary_metadata.csv")
    with open(csv_path, "w", encoding="utf-8") as fp:
        fp.write("Berkas,Codec,Sample Rate (Hz),Kanal,Durasi (s),Ukuran (KB),Bitrate Riil (kbps),Rasio Kompresi,Penghematan (%)\n")
        for r in records:
            fp.write(f'"{r["file"]}",{r["codec"]},{r["sample_rate"]},{r["channels"]},{r["duration"]},{r["size_kb"]},{r["actual_bitrate_kbps"]},{r["ratio"]}x,{r["savings_pct"]}%\n')
    print(f"[V] CSV berhasil dibuat: {csv_path}")
    
    # 2. Tulis ke Markdown Table
    md_path = os.path.join(OUTPUT_DIR, "summary_metadata.md")
    with open(md_path, "w", encoding="utf-8") as fp:
        fp.write("# Tabel Rekapitulasi Karakteristik Codec Audio (Jobsheet 02)\n\n")
        fp.write("| No | Nama Berkas | Codec | Sample Rate | Kanal | Ukuran (KB) | Bitrate Riil | Rasio Kompresi | Penghematan |\n")
        fp.write("|:--:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|\n")
        for idx, r in enumerate(records, 1):
            fp.write(f"| {idx:02d} | `{r['file']}` | **{r['codec'].upper()}** | {r['sample_rate']} Hz | {r['channels']} ch ({r['layout']}) | {r['size_kb']} KB | {r['actual_bitrate_kbps']} kbps | **{r['ratio']}x** | {r['savings_pct']}% |\n")
            
        fp.write("\n\n### Analisis Ringkas Trade-Off:\n")
        fp.write("1. **Baseline Telephony (G.711):** Menggunakan sampling 8 kHz mono menghasilkan bitrate konstan ~64 kbps tanpa algoritma psikoakustik kompleks. Efisien untuk chip legacy PSTN namun spektrum suara terpotong di bawah 3.4 kHz.\n")
        fp.write("2. **Opus Adaptif (RFC 6716):** Pada 16 kbps mono, Opus menghemat bandwidth hingga 90%+ dibanding PCM uncompressed namun mempertahankan frekuensi audio lebih luas berkat hybrid mode (SILK + CELT).\n")
        fp.write("3. **AAC (Advanced Audio Coding):** Sangat stabil untuk streaming konten broadcast/webinar pada rentang 64-128 kbps stereo.\n")
        
    print(f"[V] Markdown berhasil dibuat: {md_path}")
    
    # Tampilkan preview ringkas di terminal
    print("\n--- RINGKASAN METRIK AUDIO ---")
    print(f"{'Berkas':<32} | {'Codec':<10} | {'Sample':<8} | {'Ukuran':<10} | {'Bitrate':<10} | {'Rasio'}")
    print("-" * 85)
    for r in records[:6]:
        print(f"{r['file']:<32} | {r['codec']:<10} | {r['sample_rate']:<8} | {str(r['size_kb']) + ' KB':<10} | {str(r['actual_bitrate_kbps']) + ' kbps':<10} | {r['ratio']}x")
    if len(records) > 6:
        print(f"... dan {len(records)-6} profil lainnya. Lihat file summary_metadata.md untuk tabel lengkap.")

if __name__ == "__main__":
    main()
