#!/usr/bin/env python3
"""
01_generate_sample_video.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 03: Eksperimen Codec Video, Rate Control, dan Kompleksitas

Fungsi:
Menghasilkan video acuan sintetis (Reference Raw Master) 10 detik, 720p@30fps
lengkap dengan pola gerak, timer milidetik, dan color bar untuk uji kompresi dan PSNR/SSIM.
"""

import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media")

def main():
    os.makedirs(MEDIA_DIR, exist_ok=True)
    out_video = os.path.join(MEDIA_DIR, "reference_720p30.mp4")
    
    print("=== MEMBUAT VIDEO ACUAN UJI SINTETIS (JOBSHEET 03) ===")
    print(f"Output: {out_video}")
    
    # Filter testsrc2 menampilkan pola warna gerak + timer milidetik
    cmd = [
        "ffmpeg", "-hide_banner", "-y",
        "-f", "lavfi",
        "-i", "testsrc2=size=1280x720:rate=30:duration=10",
        "-f", "lavfi",
        "-i", "sine=frequency=1000:sample_rate=48000:duration=10",
        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k",
        out_video
    ]
    
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0 and os.path.exists(out_video):
        sz_mb = os.path.getsize(out_video) / (1024 * 1024)
        print(f"[V] Video acuan berhasil dibuat ({sz_mb:.2f} MB, 720p 30fps).")
    else:
        print(f"[X] Gagal membuat video:\n{res.stderr}")
        sys.exit(1)

if __name__ == "__main__":
    main()
