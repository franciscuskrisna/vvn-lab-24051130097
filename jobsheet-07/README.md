# Jobsheet 07 - ICE, STUN, TURN, NAT Traversal, dan Diagnosis Konektivitas

## Tujuan
Membedakan kandidat ICE (HOST/SRFLX/RELAY) via Trickle ICE test terhadap STUN publik,
STUN lokal, dan TURN lokal (Coturn via Docker).

## Lingkungan
WSL2 Ubuntu, Coturn 4.19.2 (Docker, network_mode: host), browser Chrome/Edge Windows

## Reproduksi
cd jobsheet-07-kit
docker compose up -d
# buka test_trickle_ice.html di browser, uji 3 skenario URI (lihat evidence/ice-candidates-test.txt)

## Temuan Kunci (Keterbatasan Topologi Lab)
- STUN publik (Google) berhasil penuh: HOST + SRFLX dengan IP publik asli (182.8.249.203) -- NAT
  traversal via STUN terbukti bekerja.
- STUN/TURN lokal (Coturn WSL2) tidak menghasilkan SRFLX/RELAY dari browser Windows, MESKIPUN
  Coturn terverifikasi sehat: `ss -ulnp` mengonfirmasi listener UDP aktif di 127.0.0.1:3478,
  172.26.46.49:3478, dll, dan log Coturn bersih tanpa error.
- Root cause dikonfirmasi via capture tshark (filter udp port 3478, interface any) selama test
  TURN berjalan: 0 paket tertangkap sama sekali. Ini membuktikan WSL2 localhost port-forwarding
  untuk UDP tidak meneruskan trafik Windows->Linux secara konsisten (berbeda dari TCP yang terbukti
  lancar di Jobsheet 06 port 8080). Ini keterbatasan topologi WSL2, bukan kesalahan konfigurasi
  turnserver.conf atau docker-compose.yml.
- Implikasi praktis: pengujian RELAY candidate yang valid di WSL2 perlu TURN server dengan IP
  LAN asli (mis. diakses dari perangkat kedua di jaringan yang sama), bukan via localhost mapping.

## Artefak
- captures/turn-test-capture.pcapng (capture kosong, bukti negatif penting)
- evidence/ice-candidates-test.txt, coturn-logs.txt, coturn-ss-ulnp.txt
- configs/docker-compose.yml, turnserver.conf
