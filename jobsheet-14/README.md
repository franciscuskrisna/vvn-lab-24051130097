# Jobsheet 14 - Keamanan Voice and Video Network

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Menganalisis ancaman dengan STRIDE, membuat sertifikat TLS lab,
menjalankan HTTPS lokal, mengaudit paparan port layanan VVN, dan menyusun
checklist hardening untuk HTTPS/WSS, SIP TLS, DTLS-SRTP, dan TURN.

## Reproduksi
    unzip -o starter-kits/Starter_Kit_Jobsheet_14_Keamanan_VVN.zip -d jobsheet-14-kit
    cd jobsheet-14-kit
    ./create-lab-cert.sh vvn.lab.local
    python3 https_server.py
    curl -k https://127.0.0.1:8443/README.md
    python3 audit_sip_rtp_security.py 127.0.0.1

Private key certs/lab.key hanya berada di jobsheet-14-kit yang
ter-ignore, berizin 600, dan tidak di-commit. Sertifikat publik lab.crt
disimpan di configs untuk verifikasi SAN dan masa berlaku.

## Hasil
Sertifikat self-signed CN=vvn.lab.local berlaku 29 Desember 2026 sampai
28 Januari 2027, dengan SAN DNS vvn.lab.local, DNS localhost, dan IP
127.0.0.1. HTTPS pada 127.0.0.1:8443 mengembalikan HTTP 200, handshake
memakai TLS 1.3 dengan cipher TLS_AES_256_GCM_SHA384, dan verify return
code 18 karena sertifikat self-signed belum dipercaya CA sistem. Plain
HTTP ke port TLS gagal dengan HTTP 000.

Audit TCP menunjukkan 8443 terbuka, sedangkan 5061, 8080, 5349, 8088,
dan 8089 tertutup. Pemeriksaan socket ss menunjukkan SIP UDP 5060 dan
STUN/TURN 3478 masih listening dari layanan lab sebelumnya. Script audit
bawaan selalu melaporkan UDP terbuka setelah mengirim datagram, sehingga
kesimpulan UDP pada laporan ini didasarkan pada ss, bukan script audit.

## Artefak
- configs/create-lab-cert.sh
- configs/audit_sip_rtp_security.py
- configs/hardening_checklist.md
- configs/https_server.py
- configs/lab.crt
- evidence/certificate-info.txt
- evidence/certificate-permissions.txt
- evidence/https-verification.txt
- evidence/port-audit.txt
- evidence/listening-sockets.txt
- report/analisis.md
