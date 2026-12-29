# Jobsheet 13 - Observabilitas QoE dengan RTCStats

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Mengumpulkan metrik WebRTC nyata melalui RTCPeerConnection.getStats(),
menyimpannya sebagai CSV, menganalisis bitrate, RTT, jitter, packet loss,
fps, frame drop, dan freeze, lalu membedakan QoS jaringan dari QoE yang
dirasakan pengguna.

## Catatan collector
Halaman webrtc_stats_collector.html bawaan starter kit tidak memanggil
getStats(); halaman itu membuat metrik acak dengan Math.random(). Karena
itu data simulasi tersebut tidak dipakai sebagai evidence. Pengujian ini
memakai configs/real_rtcstats_collector.html yang membuat dua
RTCPeerConnection loopback di browser, mengirim video canvas 640x360 dan
audio oscillator 440 Hz, lalu membaca inbound-rtp video dan candidate-pair
dari pc2.getStats() setiap detik selama 30 detik.

## Reproduksi
    unzip -o starter-kits/Starter_Kit_Jobsheet_13_Observabilitas_RTCStats.zip -d jobsheet-13-kit
    cd jobsheet-13-kit
    python3 -m http.server 8000
    # buka http://localhost:8000/real_rtcstats_collector.html
    # klik Mulai 30 detik, tunggu rtcstats.csv terunduh
    cd ..
    python3 jobsheet-13-kit/analysis_template.py jobsheet-13/evidence/rtcstats.csv

## Hasil
CSV berisi 30 sampel inbound video dengan candidate type host. Analisis
bawaan menghasilkan bitrate mean 308.994 bit/s termasuk sampel pertama
0 bit/s, packet loss 0, jitter mean 0,001033 detik, RTT mean 0,001 detik,
dan fps mean 15,667.

| Segmen | n | Bitrate mean | FPS mean | Jitter mean | RTT mean | Freeze akhir |
|---|---:|---:|---:|---:|---:|---:|
| Seluruh sesi, bitrate nol awal dikeluarkan | 30 | 319.649 bit/s | 15,67 | 1,033 ms | 1,000 ms | 13 |
| Aktif 13 detik pertama | 13 | 585.479 bit/s | 29,85 | 0,692 ms | 1,000 ms | 0 |
| Ter-throttle 17 detik terakhir | 17 | 132.004 bit/s | 4,82 | 1,294 ms | 1,000 ms | 13 |

Packet loss dan frames dropped tetap 0 pada seluruh sesi. Penurunan fps
dan kenaikan freeze tanpa kenaikan RTT atau loss menunjukkan masalah
sumber/rendering, konsisten dengan throttling canvas atau tab browser
yang tidak fokus, bukan degradasi jaringan loopback.

## Artefak
- configs/real_rtcstats_collector.html
- configs/analysis_template.py
- configs/rtcstats_schema.csv
- evidence/rtcstats.csv
- evidence/analysis-output.txt
- evidence/summary.txt
- evidence/http-server.log
- report/analisis.md
