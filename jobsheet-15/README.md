# Jobsheet 15 - Deployment Container dan Troubleshooting

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Membangun layanan signaling dalam container, menjalankannya dengan
Docker Compose, memverifikasi healthcheck, melakukan fault injection
berupa restart container, dan mengukur waktu pemulihan layanan.

## Catatan starter kit
compose.yml bawaan kit menunjuk build context ../06-webrtc-p2p yang tidak
sesuai struktur repo ini. Karena itu aplikasi signaling kecil tanpa
dependensi eksternal dibuat di app/server.js dan compose.yml diarahkan
ke ./app. Dockerfile memakai node:lts-alpine, npm ci, user non-root node,
dan healthcheck wget ke /healthz.

## Reproduksi
    cd jobsheet-15
    docker compose up -d --build
    curl http://localhost:8080/healthz
    docker compose ps
    python3 configs/fault_injection_test.py
    docker compose down

Port hanya diterbitkan ke 127.0.0.1:8080 agar layanan lab tidak terbuka
ke jaringan bersama.

## Hasil
Build berhasil dan npm audit melaporkan 0 vulnerabilities untuk aplikasi
tanpa dependensi. Percobaan health pertama HTTP 000 saat container baru
mulai, percobaan berikutnya HTTP 200 dengan status ok. Setelah 6 detik
container berstatus healthy. Fault injection me-restart container dan
layanan pulih dalam MTTR 1,87 detik. Pemeriksaan akhir menunjukkan
user=node, health=healthy, dan restart=unless-stopped.

## Artefak
- app/server.js, app/package.json, app/package-lock.json, app/Dockerfile
- compose.yml
- configs/fault_injection_test.py
- configs/incident_report.md
- evidence/compose-config.txt
- evidence/compose-up.txt
- evidence/healthz.json dan healthz-after-fault.json
- evidence/fault-injection.txt
- evidence/compose-ps-before-fault.txt dan compose-ps-after-fault.txt
- evidence/container-inspect.txt
- report/analisis.md
