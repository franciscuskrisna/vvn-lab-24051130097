#!/usr/bin/env python3
"""
02_run_video_experiments.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 03: Eksperimen Codec Video, Rate Control, dan Kompleksitas
"""

import os
import sys
import subprocess
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

EXPERIMENTS = [
    {"out": "h264_crf18_high.mp4", "args": "-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p", "codec": "H.264", "mode": "CRF 18"},
    {"out": "h264_crf23_standard.mp4", "args": "-c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p", "codec": "H.264", "mode": "CRF 23 (Default)"},
    {"out": "h264_crf28_web.mp4", "args": "-c:v libx264 -preset medium -crf 28 -pix_fmt yuv420p", "codec": "H.264", "mode": "CRF 28"},
    {"out": "h264_crf35_lowbw.mp4", "args": "-c:v libx264 -preset medium -crf 35 -pix_fmt yuv420p", "codec": "H.264", "mode": "CRF 35 (Low-BW)"},
    {"out": "h264_cbr_1000k.mp4", "args": "-c:v libx264 -b:v 1000k -minrate 1000k -maxrate 1000k -bufsize 2000k -pix_fmt yuv420p", "codec": "H.264", "mode": "CBR 1000k"},
    {"out": "hevc_crf28.mp4", "args": "-c:v libx265 -crf 28 -pix_fmt yuv420p", "codec": "HEVC/H.265", "mode": "CRF 28"},
    {"out": "vp9_crf32.webm", "args": "-c:v libvpx-vp9 -b:v 0 -crf 32", "codec": "VP9", "mode": "CRF 32"},
    {"out": "av1_crf35.mkv", "args": "-c:v libsvtav1 -crf 35 -b:v 0", "codec": "AV1", "mode": "CRF 35"}
]

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    in_video = os.path.join(MEDIA_DIR, "reference_720p30.mp4")
    if not os.path.exists(in_video):
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "01_generate_sample_video.py")], check=True)
        
    print("=" * 70)
    print("  EKSPERIMEN CODEC VIDEO, RATE CONTROL & KOMPLEKSITAS (JOBSHEET 03)")
    print("=" * 70)
    print(f"Video Input : {in_video}\n")
    
    results = []
    
    for exp in EXPERIMENTS:
        out_path = os.path.join(OUTPUT_DIR, exp["out"])
        cmd = f'ffmpeg -hide_banner -y -i "{in_video}" -an {exp["args"]} "{out_path}"'
        print(f"[*] Encoding: {exp['out']} ({exp['codec']} - {exp['mode']})...")
        
        t0 = time.time()
        res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        dur = time.time() - t0
        
        if res.returncode == 0 and os.path.exists(out_path):
            sz_kb = os.path.getsize(out_path) / 1024.0
            print(f"    [OK] Selesai: {sz_kb:.1f} KB dalam {dur:.2f} detik.\n")
            results.append({
                "file": exp["out"],
                "codec": exp["codec"],
                "mode": exp["mode"],
                "size_kb": sz_kb,
                "time_sec": dur
            })
        else:
            print(f"    [!] Dilewati / Tidak didukung: {res.stderr.strip().splitlines()[-1] if res.stderr else 'Error'}\n")
            
    # Tulis summary ke markdown
    summary_path = os.path.join(OUTPUT_DIR, "video_summary.md")
    with open(summary_path, "w", encoding="utf-8") as fp:
        fp.write("# Tabel Karakteristik Codec Video & Rate Control (Jobsheet 03)\n\n")
        fp.write("| No | Nama Berkas | Codec | Mode / CRF | Ukuran (KB) | Waktu Encode (s) |\n")
        fp.write("|:--:|:---|:---:|:---:|:---:|:---:|\n")
        for i, r in enumerate(results, 1):
            fp.write(f"| {i:02d} | `{r['file']}` | **{r['codec']}** | {r['mode']} | {r['size_kb']:.1f} KB | {r['time_sec']:.2f} s |\n")
            
    print(f"[V] Hasil ringkasan tersimpan di: {summary_path}")

if __name__ == "__main__":
    main()
