# Jobsheet 03 - Eksperimen Codec Video, Rate Control, dan Kompleksitas

## Tujuan
Membandingkan H.264, HEVC, VP9, dan AV1 pada berbagai rate control (CRF/CBR)
dari sisi ukuran file, waktu encoding, dan kualitas objektif (PSNR/SSIM).

## Lingkungan
WSL2 Ubuntu, FFmpeg 6.1.1 (libx264, libx265, libvpx, libsvtav1/libaom tersedia)

## Reproduksi
cd jobsheet-03-kit
python3 01_generate_sample_video.py
python3 02_run_video_experiments.py
python3 03_calc_quality_metrics.py

## Temuan Awal
- VP9 paling lambat encode (34.4 detik) dibanding AV1 (5.0 detik) dan H.264 (~1.5-2 detik)
- AV1 tidak terukur PSNR/SSIM oleh script (kemungkinan masalah kompatibilitas container .mkv pada tool pengukuran), dicatat sebagai keterbatasan
- H.264 CRF18 kualitas tertinggi (PSNR 49.6dB, SSIM 0.998) tapi ukuran terbesar (5.8MB)
- VP9 CRF32 justru PSNR rendah (28.3dB) dibanding codec lain pada bitrate sebanding, perlu dibahas di analisis trade-off

## Artefak
- evidence/output/: seluruh file video hasil encode beserta log eksekusi
- report/video_summary.md dan report/psnr_ssim_report.md: tabel hasil pengukuran
