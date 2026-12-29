# Refleksi dan Cleanup - Jobsheet 01

| Pernyataan | Jawaban Singkat |
|---|---|
| Akar masalah/keterbatasan utama yang ditemukan | WSL2 awalnya gagal jalan karena virtualisasi CPU (SVM Mode) belum aktif di BIOS ASUS TUF A15 |
| Perubahan minimum yang paling berpengaruh | Mengaktifkan SVM Mode di BIOS + hypervisorlaunchtype auto di bcdedit |
| Risiko etika/privasi dan kontrol yang diterapkan | Menggunakan media sintetis (testsrc/sine FFmpeg) alih-alih rekaman wajah/suara asli untuk menghindari isu privasi |
| Bukti bahwa layanan/interface telah dipulihkan | Docker daemon aktif (systemctl status: running), docker run hello-world sukses, env-check.py: SIAP |
| Hal yang perlu dipelajari sebelum pertemuan berikutnya | Karakteristik codec audio (Jobsheet 02): bitrate, sample rate, perceptual quality |
