# Analisis Jobsheet 11 - HLS dan Latensi

## Cara kerja pipeline
FFmpeg membaca input secara realtime, meng-encode H.264/AAC, memotong
media menjadi segmen MPEG-TS sekitar 2 detik, lalu memperbarui playlist
live.m3u8. Playlist hanya menyimpan 6 segmen terakhir atau sekitar
12 detik media. Player mengunduh playlist dan segmen melalui HTTP biasa,
sehingga HLS mudah melewati CDN dan cache, tetapi player harus menunggu
segmen selesai dibuat sebelum segmen itu dapat diputar.

## Latensi dan buffer
Screenshot menunjukkan Live Latency 2,57 detik dan Buffer Length 7,57
detik. Nilai latency player adalah jarak posisi putar ke live sync
position hls.js, bukan pengukuran glass-to-glass penuh dari kamera ke
layar. Buffer yang lebih besar memberi ketahanan terhadap jitter dan
variasi unduhan, tetapi menambah jarak dari kejadian langsung. Konfigurasi
liveSyncDurationCount 3 dengan segmen 2 detik memberi target sekitar
6 detik dari ujung playlist, walaupun posisi aktual player pada saat
screenshot menghasilkan latency terukur 2,57 detik.

## Trade-off segmen
Segmen lebih pendek menurunkan waktu tunggu dan latency, tetapi menambah
frekuensi permintaan playlist/segmen, overhead container, dan kebutuhan
keyframe yang lebih rapat. Segmen lebih panjang lebih efisien dan stabil
untuk distribusi massal, tetapi latency naik. GOP 60 frame pada 30 fps
menyelaraskan keyframe tiap 2 detik dengan batas segmen sehingga segmen
dapat dimulai secara independen.

## Perbandingan dengan WebRTC dan LL-HLS
WebRTC dirancang untuk komunikasi interaktif dan dapat berada di bawah
500 ms karena media dikirim sebagai paket RTP tanpa menunggu segmen HTTP
selesai. HLS standar lebih cocok untuk siaran satu-ke-banyak dan CDN,
dengan latency beberapa detik. Low-Latency HLS memakai partial segment
dan playlist update yang lebih agresif untuk mendekati 1-3 detik, dengan
kompleksitas server dan player yang lebih tinggi. Pipeline jobsheet ini
adalah HLS standar bersegmen 2 detik, bukan LL-HLS.

## Failure
Saat encoder berhenti secara graceful, playlist mendapat EXT-X-ENDLIST
dan media sequence berhenti di 80. Ini membedakan akhir stream yang
terkontrol dari playlist basi akibat encoder mati mendadak. Pada produksi,
monitor harus memeriksa umur playlist dan kenaikan media sequence, bukan
hanya HTTP 200, karena file playlist lama tetap dapat dilayani walaupun
encoder sudah berhenti. Mitigasinya adalah alarm stale playlist, restart
encoder, dan halaman status yang tidak mengklaim stream masih live.

## Refleksi
Pengujian membuktikan segmentasi, rolling playlist, pemutaran browser,
dan penghentian stream. Keterbatasannya adalah input berupa file yang
di-loop, satu rendition saja, dan latency yang dibaca dari player, bukan
pengukuran kamera-ke-layar dengan penanda waktu eksternal.
