#!/usr/bin/env python3
"""
generate_sample_rtp_stream.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 04: Analisis SDP, RTP, RTCP, dan Aliran Paket

Fungsi:
Menghasilkan aliran streaming RTP/UDP langsung di localhost (port 5004)
menggunakan FFmpeg, sekaligus mencetak deskripsi SDP (Session Description Protocol)
yang dihasilkan ke console dan menyimpan berkas rtp_session.sdp.
"""

import subprocess
import time
import sys

def main():
    print("=" * 70)
    print("  SIMULATOR ALIRAN STREAMING RTP / UDP (RFC 3550 & RFC 3551)")
    print("  Jobsheet 04: Analisis SDP, RTP, RTCP, dan Aliran Paket")
    print("=" * 70)
    print("Target Pengiriman : rtp://127.0.0.1:5004")
    print("Payload Type      : PCMU (G.711 mu-law, PT 0, 8000 Hz)")
    print("Durasi Aliran     : 15 detik\n")
    print("[*] Buka Wireshark sekarang dan pasang filter: 'rtp || sdp'")
    print("    Interface: Loopback (lo0 / lo / npcap loopback)\n")
    
    # Cetak SDP session
    sdp_content = """v=0
o=- 1600000000 1 IN IP4 127.0.0.1
s=VVN 2026 Lab Session
c=IN IP4 127.0.0.1
t=0 0
m=audio 5004 RTP/AVP 0
a=rtpmap:0 PCMU/8000
"""
    with open("rtp_session.sdp", "w") as fp:
        fp.write(sdp_content)
    print("--- Deskripsi Sesi SDP (rtp_session.sdp) ---")
    print(sdp_content)
    print("--------------------------------------------")
    
    cmd = [
        "ffmpeg", "-hide_banner", "-re",
        "-f", "lavfi", "-i", "sine=frequency=1000:sample_rate=8000:duration=15",
        "-c:a", "pcm_mulaw",
        "-f", "rtp", "rtp://127.0.0.1:5004"
    ]
    
    print("[*] Memulai pengiriman paket RTP ke 127.0.0.1:5004...")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print("\n[V] Pengiriman 15 detik paket RTP selesai.")
        print("    Simpan hasil tangkapan Wireshark sebagai 'capture_rtp.pcapng'.")
    else:
        print("[X] Terjadi kesalahan dalam transmisi RTP.")

if __name__ == "__main__":
    main()
