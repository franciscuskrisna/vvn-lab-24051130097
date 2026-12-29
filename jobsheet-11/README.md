# Jobsheet 11 - Pipeline Live Streaming HLS dan Pengukuran Latensi

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Membangun pipeline live streaming HTTP Live Streaming, mengamati playlist
dan segmen yang berputar, memutar stream di browser, mengukur buffer dan
live latency, serta menguji perilaku saat encoder berhenti.

## Lingkungan
WSL2 Ubuntu, FFmpeg 6.1.1, Python http.server, browser Windows, dan
hls.js. Input jobsheet-01/media/sample_av.mp4 diputar berulang secara
realtime dengan -re -stream_loop -1. Encoder menghasilkan H.264 1280x720
30 fps dan AAC mono 44,1 kHz 96 kbit/s, GOP 60 frame, segmen target
2 detik, playlist berisi 6 segmen, dan segmen lama dihapus.

Catatan kit: serve_hls.sh awalnya memakai port 8088 sedangkan player.html
dan README kit mengarah ke port 8000. Port server disamakan menjadi 8000
agar player dapat memuat playlist.

## Reproduksi
    unzip -o starter-kits/Starter_Kit_Jobsheet_11_Live_Streaming_HLS.zip -d jobsheet-11-kit
    sed -i 's/http.server 8088/http.server 8000/' jobsheet-11-kit/serve_hls.sh
    cd jobsheet-11-kit
    ./serve_hls.sh
    ./start_hls.sh ../jobsheet-01/media/sample_av.mp4
    # buka http://localhost:8000/player.html

## Hasil pengukuran
Playlist awal memiliki EXT-X-TARGETDURATION 2 dan segmen EXTINF 2,000000.
Pada sample 15:44:34 WIB media sequence adalah 16 dengan segmen live16.ts
sampai live21.ts. Enam detik kemudian media sequence naik menjadi 19
dengan segmen live19.ts sampai live24.ts. Kenaikan 3 segmen dalam 6 detik
sesuai durasi segmen 2 detik dan membuktikan rolling playlist bekerja.

Segmen live24.ts berdurasi 2,000 detik, ukuran 152.280 byte, bitrate
609.120 bit/s, video H.264 1280x720 30 fps, audio AAC mono 44,1 kHz.
Playlist 270 byte diambil dalam 0,001420 detik dan segmen dalam 0,001910
detik melalui localhost. Player menampilkan video 1280x720, Buffer Length
7,57 detik, dan Live Latency 2,57 detik pada screenshot evidence.

## Failure test dan cleanup
Encoder dihentikan dengan SIGTERM. FFmpeg menutup segmen terakhir
live85.ts berdurasi 1,666667 detik dan menambahkan EXT-X-ENDLIST. Dua
sample playlist berjarak 5 detik sama persis dengan media sequence 80,
sehingga tidak ada segmen baru. Playlist lama masih dapat diambil dengan
HTTP 200 karena file statisnya masih dilayani HTTP server. Setelah HTTP
server dihentikan, permintaan player menghasilkan HTTP 000 dan kedua
proses terverifikasi berhenti.

## Artefak
- configs/start_hls.sh, configs/serve_hls.sh, configs/player.html
- evidence/hls-encoder.log dan evidence/http-server.log
- evidence/live-playlist.m3u8
- evidence/hls-measurements.txt
- evidence/hls-player.png
- evidence/failure-encoder-stopped.txt
- report/analisis.md

Segmen .ts dan playlist kerja berada di jobsheet-11-kit/hls dan tidak
di-commit.
