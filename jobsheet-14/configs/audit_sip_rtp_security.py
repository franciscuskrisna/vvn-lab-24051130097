#!/usr/bin/env python3
"""
audit_sip_rtp_security.py - Alat Audit & Pemindai Keamanan Komunikasi Real-Time
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 14: Keamanan Voice-Video - HTTPS-WSS, DTLS-SRTP, TURN, dan Hardening
"""

import socket
import ssl
import sys

def check_port_open(host, port, proto="tcp", timeout=2.0):
    try:
        sock_type = socket.SOCK_STREAM if proto == "tcp" else socket.SOCK_DGRAM
        sock = socket.socket(socket.AF_INET, sock_type)
        sock.settimeout(timeout)
        if proto == "tcp":
            res = sock.connect_ex((host, port))
            sock.close()
            return res == 0
        else:
            # UDP test
            sock.sendto(b"\r\n\r\n", (host, port))
            sock.close()
            return True
    except Exception:
        return False

def check_tls_support(host, port):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        with socket.create_connection((host, port), timeout=3) as sock:
            with ctx.wrap_socket(sock) as ssock:
                return True, ssock.version(), ssock.cipher()
    except Exception as e:
        return False, None, str(e)

def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    print("=" * 70)
    print(f"  AUDIT POSTUR KEAMANAN SISTEM VOICE & VIDEO NETWORK: {target}")
    print("  Jobsheet 14 - STRIDE Threat Assessment & Port Exposure")
    print("=" * 70)
    
    PORTS_AUDIT = [
        (5060, "udp", "Plaintext SIP Signaling", "RISIKO TINGGI: Kredensial & metadata panggilan rentan disadap"),
        (5061, "tcp", "SIP over TLS (SIPS)", "AMAN: Pensinyalan terenkripsi TLS"),
        (8080, "tcp", "HTTP / Plaintext WebSocket", "RISIKO SEDANG: Browser memblokir getUserMedia pada non-HTTPS"),
        (8443, "tcp", "HTTPS / Secure WebSocket (WSS)", "AMAN: Diperlukan untuk WebRTC API"),
        (3478, "udp", "STUN / TURN (Cleartext)", "STANDAR: Resolusi alamat NAT"),
        (5349, "tcp", "TURNS (TURN over TLS)", "AMAN: Penembusan firewall perusahaan terenkripsi"),
        (8088, "tcp", "Janus SFU HTTP REST API", "PERHATIAN: Pastikan API secret aktif"),
        (8089, "tcp", "Janus SFU HTTPS REST API", "AMAN: API Gateway terenkripsi")
    ]
    
    print("\n[1] Pindaian Port & Protokol:")
    for port, proto, name, desc in PORTS_AUDIT:
        is_open = check_port_open(target, port, proto)
        status = "TERBUKA (OPEN)" if is_open else "TERTUTUP (CLOSED)"
        color = "[!]" if is_open and "RISIKO" in desc else "[*]"
        print(f"  {color} Port {port:>5}/{proto.upper():<3} ({name:<30}) : {status}")
        if is_open:
            print(f"      Dampak: {desc}")
            
    print("\n" + "=" * 70)
    print("Rekomendasi Hardening:")
    print("1. Selalu gunakan SIP TLS (5061) dan SRTP untuk melindungi percakapan dari penyadapan (Eavesdropping).")
    print("2. Terapkan HTTPS / WSS wajib untuk seluruh aplikasi WebRTC client.")
    print("3. Ganti seluruh default credential (misal: password Asterisk dan secret TURN).")
    print("=" * 70)

if __name__ == "__main__":
    main()
