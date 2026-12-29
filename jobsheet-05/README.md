# Jobsheet 05 - Konfigurasi Layanan SIP dengan Asterisk/PJSIP

## Tujuan
Menjalankan server Asterisk/PJSIP via Docker, mendaftarkan softphone MicroSIP (6001), memverifikasi echo test (7000), dan merekam sinyal SIP/RTP.

## Lingkungan
- Host: WSL2 Ubuntu (`172.26.46.49`) + MicroSIP Windows
- Container: `vvn-asterisk-server` (`network_mode: "host"`, UDP 5060)

## Troubleshooting & Temuan
- Port UDP 5060 sempat bentrok dengan proses Asterisk host lama (`Address already in use` pada `transport-udp`); diatasi dengan menghentikan proses lama lalu `docker compose up -d --force-recreate`.
- Ekstensi echo test pada starter kit adalah `7000` (bukan `600`).
- Verifikasi capture `sip-echo-7000.pcapng` (679 paket): negosiasi `INVITE` -> `401` -> `INVITE` -> `100 Trying` -> `200 OK` -> `ACK` -> `UPDATE`/`200 OK` sukses, `1 call processed`.

## Artefak
- `configs/`: `pjsip.conf`, `extensions.conf`, `rtp.conf`, `docker-compose.yml`
- `evidence/`: output `pjsip show *`, `sip-echo-7000-flow.txt`, `rtp-echo-7000-streams.txt`
- `captures/`: `*.pcapng` (diabaikan Git lewat `.gitignore`)
