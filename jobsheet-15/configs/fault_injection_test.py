#!/usr/bin/env python3
"""
fault_injection_test.py - Pengujian Keandalan SRE & Pemulihan Layanan Otomatis
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 15: Deployment Container dan Troubleshooting End-to-End
"""

import urllib.request
import time
import subprocess
import sys

HEALTHZ_URL = "http://localhost:8080/healthz"

def check_service_health():
    try:
        with urllib.request.urlopen(HEALTHZ_URL, timeout=2) as res:
            return res.status == 200
    except Exception:
        return False

def main():
    print("=" * 70)
    print("  SIMULASI KEGAGALAN LAYANAN & UJI OBSERVABILITAS SRE (JOBSHEET 15)")
    print("=" * 70)
    print(f"Target Healthcheck: {HEALTHZ_URL}\n")
    
    # 1. Baseline check
    if not check_service_health():
        print("[!] Layanan belum aktif. Memulai container melalui Docker Compose...")
        subprocess.run(["docker", "compose", "up", "-d"], check=False)
        time.sleep(3)
        
    if check_service_health():
        print("[V] Status Awal: LAYANAN SEHAT (200 OK)")
    else:
        print("[X] Layanan tidak merespon. Pastikan container signaling berjalan.")
        sys.exit(1)
        
    print("\n[*] Menyuntikkan kegagalan (Fault Injection): Me-restart container...")
    t_start = time.time()
    subprocess.run(["docker", "compose", "restart", "signaling"], check=False)
    
    print("[*] Memantau waktu deteksi & pemulihan (Mean Time to Recovery - MTTR)...")
    recovered = False
    attempts = 0
    while attempts < 30:
        time.sleep(1)
        attempts += 1
        if check_service_health():
            dur = time.time() - t_start
            print(f"[V] Layanan berhasil pulih kembali! (MTTR: {dur:.2f} detik)")
            recovered = True
            break
        else:
            print(f"    ... menunggu pemulihan ({attempts}s)")
            
    if not recovered:
        print("[X] Layanan gagal pulih dalam batas waktu 30 detik. Periksa 'docker compose logs'.")

if __name__ == "__main__":
    main()
