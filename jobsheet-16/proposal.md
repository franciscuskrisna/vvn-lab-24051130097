# Proposal Proyek Akhir VVN Terintegrasi

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY.

## Masalah dan pengguna
Mahasiswa dan dosen memerlukan sistem komunikasi suara/video lab yang
dapat didemokan, diukur kualitasnya, diamankan, dan dipulihkan saat
layanan gagal. Proyek ini mengintegrasikan hasil praktikum menjadi
arsitektur laboratorium: signaling WebRTC/SIP, media SFU, NAT traversal,
recording/streaming, observabilitas, keamanan, dan deployment container.

## Diferensiasi PTI/TI
Fokus Teknologi Informasi adalah rekayasa sistem dan jaringan: codec,
SDP/RTP/RTCP, ICE/STUN/TURN, SFU, QoS/QoE, keamanan transport, container,
healthcheck, dan troubleshooting berbasis evidence.

## Arsitektur signaling, media, NAT traversal, dan deployment
- Client browser memakai HTTPS/WSS untuk signaling dan getUserMedia.
- WebRTC P2P dipakai untuk dua peserta; Janus VideoRoom SFU dipakai
  untuk multiparty agar upload tiap peserta tidak naik linear.
- Asterisk/PJSIP menyediakan jalur VoIP SIP; SIP TLS dan SRTP adalah
  target hardening produksi.
- Coturn menyediakan STUN/TURN untuk NAT traversal dengan credential
  terbatas waktu dan firewall.
- FFmpeg menangani recording remux/transcode/compose dan HLS live
  streaming dengan segmen 2 detik.
- RTCStats getStats() mengumpulkan bitrate, RTT, jitter, loss, fps,
  freeze, dan candidate type.
- Layanan signaling di-deploy dengan Docker Compose, user non-root,
  healthcheck /healthz, dan restart policy unless-stopped.

## Bukti integrasi dari praktikum
Janus SFU terukur pada 1, 2, dan 3 publisher; TX 3 publisher 1,637 Mbps
menunjukkan forwarding ke dua subscriber. HLS menghasilkan rolling
playlist segmen 2 detik dan live latency player 2,57 detik. Netem
membuktikan delay/jitter/loss terukur. RTCStats nyata membedakan freeze
aplikasi dari gangguan jaringan. HTTPS lab memakai TLS 1.3. Container
signaling pulih dari restart terencana dalam 1,87 detik.

## Ancaman, privasi, dan persetujuan
Ancaman dianalisis dengan STRIDE. Secret dan private key tidak masuk
Git. Recording hanya dengan persetujuan, retensi terbatas, kontrol
akses, dan penghapusan terjadwal. Log tidak menyimpan token, password,
private key, atau media mentah.

## Indikator fungsi, QoS, QoE, keamanan, dan usability
Fungsi: join room, publish/subscribe, unpublish, recovery peserta.
QoS: RTT, jitter, loss, bitrate. QoE: fps, freeze, frame drop, latency.
Keamanan: TLS aktif, port plaintext ditutup, credential terpisah.
Usability: runbook start/stop, healthcheck, dan pesan error yang jelas.

## Rencana kerja, pembagian peran, risiko, dan milestone
Milestone: reproduksi deployment, demo multiparty, uji impairment,
audit keamanan, fault injection, dan presentasi evidence. Risiko utama
adalah NAT/firewall, sertifikat self-signed, SIP plaintext yang masih
listening, tab browser ter-throttle, dan secret lab bocor ke Git.
Mitigasinya adalah TURN, CA tepercaya, migrasi SIP TLS, tab demo tetap
fokus, serta .gitignore dan secret scan sebelum commit.
