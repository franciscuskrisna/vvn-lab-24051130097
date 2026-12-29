#!/usr/bin/env python3
"""
validate_final_project.py - Pemeriksa Kelengkapan Dokumen & Kode Proyek Akhir VVN
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 16: UAS / Proyek Akhir - Sistem VVN Terintegrasi
"""

import os
import sys

REQUIRED_DOCS = [
    ("proposal.md", "Dokumen Proposal Sistem & Arsitektur Jaringan VVN"),
    ("runbook.md", "Runbook Prosedur Operasional, Deployment, & Rollback"),
    ("test_plan.csv", "Rencana Pengujian Beban & Matriks Validasi SLA")
]

def check_runbook(file_path):
    sections = [
        "Prasyarat", "Instalasi", "Variabel", "Start", "Health check",
        "Backup", "Observabilitas", "Troubleshooting", "Rollback"
    ]
    with open(file_path, "r", encoding="utf-8") as fp:
        content = fp.read()
    missing = [s for s in sections if s.lower() not in content.lower()]
    return missing

def main():
    print("=" * 70)
    print("  VALIDASI DOKUMEN & KESIAPAN PROYEK AKHIR VVN (JOBSHEET 16)")
    print("=" * 70)
    
    missing_count = 0
    for fname, desc in REQUIRED_DOCS:
        if os.path.exists(fname) and os.path.getsize(fname) > 50:
            print(f"  [V] {fname:<16} : LENGKAP ({desc})")
        else:
            print(f"  [X] {fname:<16} : BELUM LENGKAP / KOSONG ({desc})")
            missing_count += 1
            
    if os.path.exists("runbook.md"):
        missing_sec = check_runbook("runbook.md")
        if missing_sec:
            print(f"\n[!] Catatan: Bagian berikut belum diisi pada runbook.md: {', '.join(missing_sec)}")
            
    print("\n" + "-" * 70)
    if missing_count == 0:
        print("Status: SEMUA DOKUMEN & ARTEFAK PROYEK AKHIR SIAP DISERAHKAN!")
    else:
        print(f"Status: Masih terdapat {missing_count} dokumen yang perlu diselesaikan.")
    print("=" * 70)

if __name__ == "__main__":
    main()
