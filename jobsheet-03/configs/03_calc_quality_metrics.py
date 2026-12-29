#!/usr/bin/env python3
"""
03_calc_quality_metrics.py - Perhitungan Metrik Kualitas Objektif (PSNR & SSIM)
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 03: Eksperimen Codec Video, Rate Control, dan Kompleksitas
"""

import os
import glob
import subprocess
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def calc_psnr_ssim(ref_file, dist_file):
    # Filter PSNR dan SSIM terpadu via ffmpeg
    cmd = [
        "ffmpeg", "-hide_banner",
        "-i", dist_file,
        "-i", ref_file,
        "-filter_complex", "[0:v][1:v]psnr[psnr_out];[0:v][1:v]ssim[ssim_out]",
        "-map", "[psnr_out]", "-f", "null", "-",
        "-map", "[ssim_out]", "-f", "null", "-"
    ]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
    
    psnr_val = "N/A"
    ssim_val = "N/A"
    
    # Parse PSNR average: PSNR y:... average:38.25
    psnr_match = re.search(r"average:([0-9.]+|inf)", res.stderr)
    if psnr_match:
        psnr_val = psnr_match.group(1)
        
    # Parse SSIM All: All:0.9785
    ssim_match = re.search(r"All:([0-9.]+)", res.stderr)
    if ssim_match:
        ssim_val = ssim_match.group(1)
        
    return psnr_val, ssim_val

def main():
    ref_video = os.path.join(MEDIA_DIR, "reference_720p30.mp4")
    if not os.path.exists(ref_video):
        print(f"[ERROR] Video acuan {ref_video} tidak ditemukan.")
        return
        
    videos = sorted(glob.glob(os.path.join(OUTPUT_DIR, "*.mp4")) + glob.glob(os.path.join(OUTPUT_DIR, "*.webm")))
    print("=" * 70)
    print("  PENGUKURAN METRIK OBJEKTIF VIDEO (PSNR & SSIM)")
    print("=" * 70)
    print(f"Referensi: {ref_video}\n")
    
    records = []
    for v in videos:
        bname = os.path.basename(v)
        print(f"[*] Mengukur kualitas {bname} terhadap acuan...")
        psnr, ssim = calc_psnr_ssim(ref_video, v)
        print(f"    PSNR: {psnr} dB | SSIM: {ssim}\n")
        records.append({"file": bname, "psnr": psnr, "ssim": ssim})
        
    # Simpan laporan
    out_rep = os.path.join(OUTPUT_DIR, "psnr_ssim_report.md")
    with open(out_rep, "w", encoding="utf-8") as fp:
        fp.write("# Laporan Metrik Kualitas Video Objektif (PSNR & SSIM)\n\n")
        fp.write("| Nama Berkas | PSNR Rata-rata (dB) | SSIM (Skala 0-1) | Kategori Kualitas |\n")
        fp.write("|:---|:---:|:---:|:---:|\n")
        for r in records:
            try:
                p_val = float(r["psnr"])
                if p_val > 40:
                    cat = "Sangat Tinggi (Excellent)"
                elif p_val > 35:
                    cat = "Bagus (Good - Standar Broadcast)"
                elif p_val > 30:
                    cat = "Cukup (Fair - Kompresi Terasa)"
                else:
                    cat = "Rendah (Poor)"
            except Exception:
                cat = "Lossless / N/A"
            fp.write(f"| `{r['file']}` | {r['psnr']} dB | {r['ssim']} | {cat} |\n")
            
    print(f"[V] Laporan PSNR/SSIM tersimpan di: {out_rep}")

if __name__ == "__main__":
    main()
