#!/usr/bin/env python3
"""
compose_dual_stream.py - Komposisi Multi-Stream Side-by-Side & Watermark Timestamp
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 10: Integrasi Gateway atau Recording dan Media Processing
"""

import os
import sys
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_file = os.path.join(OUTPUT_DIR, "conference_composed_split.mp4")
    
    print("=" * 70)
    print("  KOMPOSISI SERVER-SIDE RECORDING MULTI-STREAM (JOBSHEET 10)")
    print("=" * 70)
    print("Membuat rekaman komposit dua presenter secara berdampingan (Side-by-Side)")
    print("lengkap dengan timestamp clock dan audio mixing terpadu.\n")
    
    # Filter complex menggabungkan 2 stream sintetis (testsrc dan smptebars)
    cmd = [
        "ffmpeg", "-hide_banner", "-y",
        "-f", "lavfi", "-i", "testsrc2=size=640x720:rate=30:duration=10",
        "-f", "lavfi", "-i", "smptebars=size=640x720:rate=30:duration=10",
        "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=10",
        "-filter_complex",
        "[0:v][1:v]hstack=inputs=2[stacked];"
        "[stacked]drawtext=text='VVN 2026 RECORDING SERVER - %{pts\\:localtime}':x=20:y=20:fontsize=24:fontcolor=yellow:box=1:boxcolor=black@0.6[v_out]",
        "-map", "[v_out]", "-map", "2:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k",
        out_file
    ]
    
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0 and os.path.exists(out_file):
        sz_mb = os.path.getsize(out_file) / (1024 * 1024)
        print(f"[V] Komposisi rekaman berhasil dibuat ({sz_mb:.2f} MB):")
        print(f"    {out_file}")
    else:
        print(f"[X] Gagal melakukan komposisi video:\n{res.stderr}")

if __name__ == "__main__":
    main()
