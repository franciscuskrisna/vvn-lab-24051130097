# Analisis Jobsheet 15 - Deployment dan Keandalan

## Deployment
Dockerfile memisahkan copy package dan npm ci dari copy kode aplikasi
agar layer dependensi dapat memakai cache. Aplikasi tidak mempunyai
dependensi eksternal, sehingga permukaan serangan dan ukuran build kecil.
Container berjalan sebagai user node, bukan root, dan Compose hanya
menerbitkan port ke 127.0.0.1. Restart policy unless-stopped membuat
layanan kembali setelah crash atau restart Docker, tetapi tidak
menggantikan diagnosis akar masalah.

## Healthcheck dan observabilitas
Endpoint /healthz membuktikan proses HTTP dapat menjawab, bukan sekadar
container berstatus Up. Healthcheck Compose dan Dockerfile memakai wget
ke endpoint yang sama dengan interval 5 detik, timeout 3 detik, dan
3 retries. Log aplikasi, docker compose ps, health JSON, dan inspect
container memberi bukti berlapis untuk troubleshooting.

## MTTD dan MTTR
Fault injection ini mengukur waktu dari perintah restart sampai polling
berikutnya melihat HTTP 200, yaitu 1,87 detik. Angka tersebut adalah
waktu pemulihan satu kejadian terencana, bukan rata-rata statistik MTTR
produksi. MTTD juga belum terukur penuh karena script tidak mencatat
kapan kegagalan pertama terdeteksi oleh sistem monitoring; polling
script sendiri yang menemukan pemulihan. Untuk SLA nyata diperlukan
banyak kejadian, timestamp deteksi alert, definisi layanan pulih, dan
pemisahan restart terencana dari insiden tidak terencana.

## Troubleshooting end-to-end
Urutan diagnosis yang dipakai adalah memeriksa health endpoint, status
dan health container, log aplikasi, konfigurasi Compose, lalu inspect
user/image/restart policy. Bila health gagal, langkah berikutnya adalah
memeriksa apakah proses listen pada port benar, variabel PORT, konflik
port host, DNS antarcontainer, dependency database/TURN/SFU, dan resource
CPU/memori. Untuk media real-time, health signaling saja tidak cukup;
candidate ICE, TURN allocation, DTLS handshake, RTP flow, dan RTCStats
juga harus dipantau.

## Batas pengujian
Layanan yang di-deploy adalah signaling HTTP minimal untuk membuktikan
pipeline container dan healthcheck. Pengujian ini tidak membuktikan
signaling WebSocket produksi, panggilan media, NAT traversal, atau
ketahanan terhadap beban. Image memakai tag node:lts-alpine yang dapat
berubah; deployment produksi sebaiknya mem-pin digest, memindai image,
dan menyimpan versi rollback.

## Kesimpulan
Deployment container berhasil, healthcheck bekerja, container berjalan
non-root, dan restart terencana pulih dalam 1,87 detik. Bukti ini cukup
untuk pipeline deployment lab, sedangkan klaim keandalan produksi
memerlukan monitoring dan pengujian beban/failure yang lebih luas.
