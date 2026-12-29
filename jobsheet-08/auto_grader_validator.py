#!/usr/bin/env python3
"""
auto_grader_validator.py - Skrip Pemeriksa Kesiapan Artefak UTS Praktik
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 08: UTS Praktik - Integrasi Media, Signaling, dan Diagnosis
"""

import os
import sys

CHECKLIST = [
    ("Tahap 1", "evidence/rtp_analysis.tsv", "Ekstraksi paket RTP dari Wireshark / TShark"),
    ("Tahap 1", "evidence/jitter_report.md", "Laporan analisis jitter dan packet loss"),
    ("Tahap 2", "configs/pjsip.conf", "Berkas konfigurasi endpoint dan auth Asterisk PJSIP"),
    ("Tahap 2", "configs/extensions.conf", "Dialplan panggilan P2P dan Echo Test 600"),
    ("Tahap 2", "evidence/sip_call.pcapng", "Capture Wireshark pensinyalan SIP lengkap"),
    ("Tahap 3", "evidence/ice_candidates.txt", "Daftar kandidat ICE (Host, srflx, relay)"),
    ("Tahap 3", "evidence/webrtc_call_screenshot.png", "Tangkapan layar panggilan WebRTC P2P"),
    ("Laporan", "README.md", "Dokumentasi identitas, topologi, dan langkah reproduksi")
]

def main():
    base_folder = sys.argv[1] if len(sys.argv) > 1 else "."
    print("=" * 70)
    print("  VALIDATOR ARTEFAK UTS PRAKTIK VVN 2026 (JOBSHEET 08)")
    print("=" * 70)
    print(f"Direktori Target : {os.path.abspath(base_folder)}\n")
    
    total_items = len(CHECKLIST)
    found_items = 0
    
    for stage, rel_path, desc in CHECKLIST:
        full_path = os.path.join(base_folder, rel_path)
        if os.path.exists(full_path) and os.path.getsize(full_path) > 0:
            sz = os.path.getsize(full_path)
            print(f"  [V] {stage:<8} | {rel_path:<32} : ADA ({sz} bytes) - {desc}")
            found_items += 1
        else:
            print(f"  [X] {stage:<8} | {rel_path:<32} : BELUM ADA / KOSONG - {desc}")
            
    pct = (found_items / total_items) * 100.0
    print("\n" + "-" * 70)
    print(f"Kelengkapan Artefak : {found_items} dari {total_items} komponen ({pct:.1f}%)")
    if pct == 100.0:
        print("Status: SEMPURNA! Berkas UTS siap diserahkan ke BeSmart.")
    elif pct >= 75.0:
        print("Status: CUKUP. Lengkapi beberapa artefak yang masih bertanda [X].")
    else:
        print("Status: PERINGATAN! Banyak komponen wajib yang belum dikumpulkan.")
    print("=" * 70)

if __name__ == "__main__":
    main()
