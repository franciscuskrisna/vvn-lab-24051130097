# Jobsheet 09 - Komunikasi Multiparty dengan SFU/Janus VideoRoom

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Men-deploy Janus VideoRoom sebagai SFU, menghubungkan minimal tiga klien
browser sebagai publisher/subscriber, mengukur dampak penambahan peserta
terhadap CPU/RAM dan bandwidth server, serta membandingkannya dengan mesh.

## Lingkungan
WSL2 Ubuntu, Docker Compose (image komunitas canyan/janus-gateway:0.10.7,
network_mode: host), tiga tab browser di Windows sebagai peserta1/2/3,
demo HTML Janus disajikan lokal dengan Python http.server di port 8000,
API Janus di port 8088. Secret pada configs/ sudah disanitasi (CHANGE_ME).

## Topologi Publisher/Subscriber
peserta1 --publish--> [ Janus VideoRoom room 1234 ] --subscribe--> peserta2, peserta3
peserta2 --publish--> [        SFU forwarding     ] --subscribe--> peserta1, peserta3
peserta3 --publish--> [  tanpa transcoding/MCU    ] --subscribe--> peserta1, peserta2

Setiap peserta mengunggah satu stream ke SFU dan menerima stream peserta
lain dari SFU. Room dibuat dinamis lewat REST API (publishers=6,
bitrate=1000000, audiocodec=opus, videocodec=vp8,h264, permanent=false),
bukan didefinisikan statis di konfigurasi.

## Reproduksi
1. Salin configs/ ke folder kerja, ganti CHANGE_ME dengan secret lab lokal.
2. docker compose up -d, lalu cek curl http://localhost:8088/janus/info
3. Buat room 1234 lewat REST API; request create wajib menyertakan
   admin_key plugin VideoRoom (lihat Diagnosis).
4. Sajikan demo HTML Janus secara lokal, buka videoroomtest.html di tiga
   tab browser, join sebagai peserta1, peserta2, peserta3 secara bertahap.
5. Ukur tiap tahap: docker stats --no-stream dan sample-net.py
   (counter interface eth0 selama 10 detik).
6. Cleanup: destroy room lewat API, docker compose down, matikan server demo.

## Hasil Pengukuran
Pengukuran network dari counter eth0 WSL selama 10 detik. NET I/O pada
docker stats selalu 0B/0B karena container memakai network_mode: host,
sehingga throughput diukur dari interface host.

| Kondisi | CPU Janus | RAM | RX ke Janus | TX dari Janus |
|---|---:|---:|---:|---:|
| 1 publisher | 2.26% | 6.758 MiB | 0.228 Mbps | 0.006 Mbps |
| 2 publisher | 5.90% | 8.289 MiB | 0.442 Mbps | 0.442 Mbps |
| 3 publisher | 10.41% | 10.38 MiB | 0.854 Mbps | 1.637 Mbps |
| Bandwidth cap peserta1 | 10.04% | 9.941 MiB | 0.518 Mbps | 0.970 Mbps |
| Unpublish peserta3 | 7.96% | 10.52 MiB | 0.458 Mbps | 0.863 Mbps |
| Failure (tab peserta3 ditutup) | 6.03% | 9.332 MiB | 0.446 Mbps | 0.448 Mbps |
| Recovery (peserta3 join lagi) | 10.60% | 10.55 MiB | 0.436 Mbps | 0.813 Mbps |

Screenshot evidence/videoroom-3-clients.png menunjukkan tiga video
640x480; remote peserta2 terbaca 232 kbit/s dan peserta3 189 kbit/s.

Catatan: nilai bandwidth cap persisnya tidak tercatat pada evidence, yang terukur adalah penurunan trafik sebelum dan sesudah pembatasan.

## Diagnosis Utama
1. Create room gagal diam-diam: script starter kit terlihat sukses, tetapi
   room tidak muncul pada list. Response mentah API menunjukkan
   error_code 429 "Missing mandatory element (admin_key)". admin_key adalah
   validasi level plugin VideoRoom, berbeda dari apisecret level transport
   Janus Core; keduanya harus dipenuhi. Status "success" di level transport
   tidak menjamin operasi plugin berhasil, isi plugindata.data wajib dicek.
2. Demo HTML bawaan Janus tidak menyisipkan apisecret, sehingga muncul
   "Unauthorized request". Untuk lab lokal tertutup, api_secret dinonaktifkan
   (terverifikasi api_secret: False), sedangkan admin_secret dan admin_key
   tetap aktif membatasi pembuatan/penghapusan room. Trade-off ini hanya
   valid di mesin lokal yang tidak terekspos ke jaringan luas.
3. Room non-permanent hilang saat container restart, sehingga room harus
   dibuat ulang dan diverifikasi ulang sebelum klien join.

## Feature dan Failure Test
- Bandwidth cap pada publisher peserta1 menurunkan RX 0.854 -> 0.518 Mbps
  dan TX 1.637 -> 0.970 Mbps, CPU relatif tetap; SFU meneruskan stream,
  bukan melakukan transcoding.
- Unpublish peserta3 menurunkan CPU dan trafik; peserta lain tetap jalan.
- Menutup tab peserta3 secara mendadak mengembalikan pola trafik ke
  2 publisher (RX/TX 0.446/0.448 Mbps). Join ulang sebagai peserta3
  memulihkan forwarding ke dua peserta lain (TX 0.813 Mbps). RX recovery
  lebih rendah dari sampel awal, diduga bandwidth cap masih aktif atau
  adaptasi bitrate browser/tab background.
- Simulcast/substream dan active speaker tidak diuji karena publisher demo
  tidak mengirim layer simulcast dan audiolevel_event room tidak diaktifkan.

## Cleanup dan Etika
Room 1234 di-destroy lewat API dan list terverifikasi kosong, container
Janus dihapus dengan docker compose down, server demo dimatikan, port
8088 dan 8000 terverifikasi tidak lagi merespons. Config yang dikumpulkan
sudah disanitasi dari secret. Pengujian hanya pada mesin lab lokal sendiri
dengan peserta tab browser sendiri.

## Artefak
- configs/: docker-compose.yml, janus.jcfg, janus.plugin.videoroom.jcfg,
  room-create.json, create_videoroom.py, sample-net.py
- evidence/: screenshot 3 klien, docker stats dan network tiap tahap,
  room list/destroy JSON, diagnosis-create-room.txt
- report/analisis.md: tabel, rumus mesh vs SFU, dan jawaban analisis
