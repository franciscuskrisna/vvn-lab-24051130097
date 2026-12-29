# Runbook Sistem VVN Terintegrasi

## Prasyarat dan port
WSL2 Ubuntu, Docker, FFmpeg, Python 3, browser modern. Port lab:
8080 signaling container, 8443 HTTPS lab, 8088 Janus HTTP lokal,
8000 demo/HLS/RTCStats lokal, 3478 STUN/TURN, 5060 SIP UDP lama,
5061 SIP TLS target, 5349 TURNS target. Jangan membuka port lab ke
jaringan bersama tanpa firewall dan autentikasi.

## Instalasi/deployment
Clone repo, masuk folder jobsheet terkait, ekstrak starter kit ke folder
*-kit yang ter-ignore, lalu ikuti README jobsheet. Untuk signaling
container: cd jobsheet-15 && docker compose up -d --build.

## Variabel lingkungan dan secret
PORT mengatur port signaling. Secret Janus, TURN, SIP, dan private key
disimpan di folder kit lokal atau secret manager, berizin terbatas, dan
tidak di-commit. Config contoh memakai CHANGE_ME.

## Start/stop/restart
Start: docker compose up -d --build. Stop: docker compose down.
Restart terencana: docker compose restart signaling. Layanan lokal
Python/FFmpeg dihentikan dengan PID yang dicatat saat start, lalu port
diverifikasi mengembalikan HTTP 000.

## Health check
curl http://localhost:8080/healthz harus mengembalikan status ok.
docker compose ps harus menunjukkan healthy. Untuk media, periksa join
room, candidate ICE, RTP flow, dan RTCStats, bukan hanya HTTP health.

## Backup/restore konfigurasi
Backup config tersanitasi, proposal, runbook, test plan, dan evidence.
Jangan backup private key ke Git. Restore dilakukan dari commit yang
diketahui baik, lalu secret dibuat ulang atau dipulihkan dari secret
manager.

## Observabilitas
Kumpulkan RTCStats getStats(), log container, docker stats, counter
interface, playlist HLS, dan hasil netem. Dashboard minimal menampilkan
bitrate, RTT, jitter, loss, fps, freeze, candidate type, dan health.

## Troubleshooting umum
Bila health gagal: cek docker compose ps, logs, konflik port, dan PORT.
Bila media tidak mengalir: cek ICE candidate, STUN/TURN, firewall, DTLS
fingerprint, codec SDP, dan room SFU. Bila fps jatuh tetapi RTT/loss
baik: cek tab browser tidak fokus dan throttling canvas/rendering.
Bila HLS stale: cek encoder masih menulis segmen dan media sequence naik.

## Rollback
Catat commit/image sebelum perubahan. Bila deployment baru gagal,
kembali ke commit sebelumnya, build ulang, jalankan healthcheck, dan
validasi demo. Jangan rollback dengan menghapus evidence insiden.

## Penghapusan data/revocation
Hapus room non-permanen, matikan container/server lokal, revoke
credential TURN/SIP/API, rotasi secret yang pernah terekspos, dan hapus
rekaman sesuai retensi serta persetujuan peserta.
