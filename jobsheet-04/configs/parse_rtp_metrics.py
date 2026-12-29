#!/usr/bin/env python3
"""
parse_rtp_metrics.py - Ekstraktor & Penghitung Jitter RFC 3550 dari File TSV TShark
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 04: Analisis SDP, RTP, RTCP, dan Aliran Paket
"""

import sys
import os

def main():
    tsv_file = sys.argv[1] if len(sys.argv) > 1 else "rtp_packets.tsv"
    if not os.path.exists(tsv_file):
        print(f"[!] Berkas '{tsv_file}' tidak ditemukan.")
        print("    Jalankan terlebih dahulu: ./tshark_commands.sh <capture.pcapng>")
        sys.exit(1)
        
    print("=" * 70)
    print(f"  ANALISIS ALIRAN PAKET RTP (RFC 3550): {tsv_file}")
    print("=" * 70)
    
    packets = []
    with open(tsv_file, "r") as fp:
        for line in fp:
            parts = line.strip().split("\t")
            if len(parts) >= 8:
                try:
                    packets.append({
                        "frame": int(parts[0]),
                        "time": float(parts[1]),
                        "src": parts[2],
                        "dst": parts[4],
                        "ssrc": parts[6],
                        "seq": int(parts[7]),
                        "ts": int(parts[8]) if len(parts) > 8 else 0,
                        "pt": parts[9] if len(parts) > 9 else "N/A"
                    })
                except ValueError:
                    continue
                    
    if not packets:
        print("[!] Tidak ada paket RTP yang berhasil diparsing.")
        sys.exit(0)
        
    total_pkts = len(packets)
    seqs = [p["seq"] for p in packets]
    ssrcs = set(p["ssrc"] for p in packets)
    
    # Hitung loss berdasarkan lompatan sequence number
    min_seq = min(seqs)
    max_seq = max(seqs)
    expected_pkts = (max_seq - min_seq + 1)
    lost_pkts = max(0, expected_pkts - total_pkts)
    loss_rate = (lost_pkts / expected_pkts * 100.0) if expected_pkts > 0 else 0.0
    
    # Hitung Jitter RFC 3550: J(i) = J(i-1) + (|D(i-1, i)| - J(i-1))/16
    jitter = 0.0
    if total_pkts > 1:
        clock_rate = 8000.0 # Standard G.711 clock
        for i in range(1, total_pkts):
            d_transit = (packets[i]["time"] - packets[i-1]["time"]) - ((packets[i]["ts"] - packets[i-1]["ts"]) / clock_rate)
            d_transit = abs(d_transit * 1000.0) # Dalam ms
            jitter += (d_transit - jitter) / 16.0
            
    print(f"Total Paket RTP Diterima : {total_pkts} paket")
    print(f"Rentang Sequence Number  : {min_seq} s.d. {max_seq} (Ekspektasi: {expected_pkts})")
    print(f"Paket Hilang (Loss)      : {lost_pkts} paket ({loss_rate:.2f}%)")
    print(f"Aliran SSRC Terdeteksi   : {', '.join(ssrcs)}")
    print(f"Estimasi Jitter RFC 3550 : {jitter:.3f} ms")
    
    if jitter < 20 and loss_rate < 1.0:
        print("\nEvaluasi Kualitas: PRIMA (Memenuhi standar VoIP ITU-T G.114)")
    elif jitter < 50:
        print("\nEvaluasi Kualitas: CUKUP (Dibutuhkan jitter buffer adaptif)")
    else:
        print("\nEvaluasi Kualitas: BURUK (Terjadi artefak klik atau penundaan ucapan)")

if __name__ == "__main__":
    main()
