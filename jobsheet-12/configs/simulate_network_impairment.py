#!/usr/bin/env python3
"""
simulate_network_impairment.py - Simulator Kerusakan Jaringan Lintas OS (UDP Proxy)
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 12: Pengujian QoS dengan tc-netem dan Mitigasi Gangguan

Fungsi:
Simulator UDP Forwarding Proxy yang menyuntikkan latensi artifisial, jitter,
dan packet loss tanpa memerlukan root/tc-netem (berjalan mulus di macOS, Windows, & Linux).
"""

import socket
import sys
import time
import random
import threading

LISTEN_PORT = 5004
TARGET_HOST = "127.0.0.1"
TARGET_PORT = 5005

# Preset Gangguan Jaringan
PRESETS = {
    "1": ("Baseline (Jaringan Ideal)", 0, 0, 0.0),
    "2": ("Intercontinental Latency (Delay 150ms)", 150, 5, 0.0),
    "3": ("Jittery 4G / Wi-Fi (Delay 80ms, Jitter 40ms)", 80, 40, 1.0),
    "4": ("Lossy Wireless (Delay 50ms, Loss 5%)", 50, 10, 5.0),
    "5": ("Severe Congestion (Delay 200ms, Jitter 80ms, Loss 15%)", 200, 80, 15.0)
}

def forward_packet(sock, data, addr, delay_ms):
    if delay_ms > 0:
        time.sleep(delay_ms / 1000.0)
    try:
        sock.sendto(data, (TARGET_HOST, TARGET_PORT))
    except Exception:
        pass

def main():
    print("=" * 70)
    print("  SIMULATOR KERUSAKAN JARINGAN UDP (QOS / IMPAIRMENT PROXY)")
    print("  Jobsheet 12 - Pengujian QoS dan Mitigasi Gangguan")
    print("=" * 70)
    print("Pilih Profil Simulasi:")
    for k, (name, d, j, l) in PRESETS.items():
        print(f"  [{k}] {name} -> Delay: {d}ms, Jitter: +/-{j}ms, Loss: {l}%")
        
    choice = input("\nMasukkan pilihan (1-5) [default 3]: ").strip() or "3"
    desc, base_delay, jitter_range, loss_pct = PRESETS.get(choice, PRESETS["3"])
    
    print(f"\n[*] Profil Aktif : {desc}")
    print(f"    Mendengarkan : 0.0.0.0:{LISTEN_PORT}")
    print(f"    Meneruskan ke: {TARGET_HOST}:{TARGET_PORT}")
    print(f"    Delay: {base_delay} ms | Jitter: +/-{jitter_range} ms | Loss: {loss_pct}%\n")
    
    sock_in = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock_in.bind(("0.0.0.0", LISTEN_PORT))
    
    sock_out = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    pkt_count = 0
    dropped_count = 0
    
    try:
        while True:
            data, addr = sock_in.recvfrom(65535)
            pkt_count += 1
            
            # Simulasi Packet Loss
            if loss_pct > 0 and (random.random() * 100.0) < loss_pct:
                dropped_count += 1
                continue
                
            # Simulasi Jitter
            delay = base_delay + random.uniform(-jitter_range, jitter_range)
            delay = max(0, delay)
            
            t = threading.Thread(target=forward_packet, args=(sock_out, data, addr, delay), daemon=True)
            t.start()
            
            if pkt_count % 100 == 0:
                print(f"    [Status] Terkirim: {pkt_count - dropped_count} | Dibuang (Loss): {dropped_count} ({(dropped_count/pkt_count)*100:.1f}%)")
    except KeyboardInterrupt:
        print("\n[*] Proxy dihentikan.")

if __name__ == "__main__":
    main()
