# Jobsheet 10 - Recording dan Media Processing

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Menjalankan pipeline perekaman sisi server secara lokal: remux lossless,
transcode untuk kompatibilitas, komposisi dua stream side-by-side dengan
watermark timestamp, verifikasi integritas SHA-256, dan failure test.

## Lingkungan dan ruang lingkup
WSL2 Ubuntu, FFmpeg/FFprobe 6.1.1. Input adalah media sampel lab
jobsheet-01/media/sample_av.mp4, bukan rekaman orang, sehingga tidak ada
persetujuan peserta yang diperlukan pada pengujian ini. Untuk rekaman sesi
nyata, peserta harus diberi tahu dan menyetujui sebelum perekaman dimulai,
akses dibatasi pada pihak yang berkepentingan, masa simpan ditentukan di
awal, dan file dihapus setelah masa simpan berakhir. File media hasil uji
berada di jobsheet-10-kit/output dan tidak di-commit; yang disimpan di repo
adalah script, log, metadata, checksum, dan satu frame bukti komposit.

## Reproduksi
    unzip -o starter-kits/Starter_Kit_Jobsheet_10_Recording_Gateway.zip -d jobsheet-10-kit
    cd jobsheet-10-kit
    ./record_local.sh ../jobsheet-01/media/sample_av.mp4
    python3 compose_dual_stream.py
    sha256sum -c output/checksums.sha256

## Hasil
Input: MP4 10,00 detik, video H.264 1280x720 30 fps sekitar 116 kbit/s,
audio AAC mono 44,1 kHz sekitar 69 kbit/s, bitrate total 195 kbit/s.

| Output | Codec | Resolusi | Durasi | Ukuran | Bitrate |
|---|---|---:|---:|---:|---:|
| session_copy.mkv | H.264 + AAC | 1280x720 | 10,023 dtk | 238.144 B | 190.078 bit/s |
| session_720p.mp4 | H.264 + AAC | 1280x720 | 10,008 dtk | 257.136 B | 205.544 bit/s |
| conference_composed_split.mp4 | H.264 + AAC 48 kHz | 1280x720 | 10,000 dtk | 2.264.540 B | 1.811.632 bit/s |

Remux menunjukkan stream mapping copy untuk video dan audio dengan speed
205x. Transcode menunjukkan h264 native ke libx264 dan aac native ke aac
dengan speed 5,77x. Script record_local.sh selesai dalam real 2,128 detik
dan compose_dual_stream.py dalam real 1,877 detik. Checksum SHA-256 kedua
output record_local terverifikasi OK, checksum file komposit dicatat
terpisah, dan ketiga output lolos decode validation ke null output.

## Failure test
Script dijalankan di folder uji terpisah dengan input yang tidak ada.
FFmpeg melaporkan No such file or directory dan proses berhenti dengan
exit 254. Folder uji berada di /tmp sehingga output utama tidak tertimpa.

## Artefak
- configs/record_local.sh dan configs/compose_dual_stream.py
- evidence/input-probe.json
- evidence/record-local.log dan evidence/compose-dual-stream.log
- evidence/output-verification.txt
- evidence/checksums.sha256, checksum-verification.txt, composed-checksum.txt
- evidence/decode-validation.txt
- evidence/composed-frame.png
- evidence/failure-missing-input.log
- report/analisis.md
