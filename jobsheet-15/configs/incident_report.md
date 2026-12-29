# Laporan Insiden Terencana Jobsheet 15
- Waktu mulai/selesai: 29 Desember 2026, sekitar 15.56 WIB.
- Gejala dan dampak: container signaling di-restart sebagai fault
  injection; endpoint /healthz sempat tidak merespons lalu kembali 200.
- Topologi/versi: Docker Compose, image jobsheet-15-signaling berbasis
  node:lts-alpine, port host 127.0.0.1:8080 ke container 8080.
- Perubahan terakhir: deployment awal aplikasi signaling tanpa
  dependensi eksternal dan healthcheck interval 5 detik.
- Timeline diagnosis: health awal 200, script menjalankan docker compose
  restart signaling, polling /healthz tiap detik, layanan pulih dengan
  MTTR terukur 1,87 detik, status container kembali healthy.
- Bukti packet/log/metric: evidence/fault-injection.txt,
  evidence/healthz-after-fault.json, evidence/compose-ps-after-fault.txt,
  dan evidence/signaling-after-fault.log.
- Akar masalah: restart terencana untuk pengujian, bukan kegagalan
  aplikasi.
- Tindakan pemulihan: Docker memulai ulang proses Node; tidak ada
  intervensi manual selama polling.
- Validasi: /healthz mengembalikan status ok, container healthy, user
  node, restart policy unless-stopped.
- Pencegahan berulang: healthcheck, restart policy, log terpusat,
  alert bila unhealthy berulang, dan rollback image bila versi baru gagal.
- Penanggung jawab: Krisna Aji, NIM 24051130097.
