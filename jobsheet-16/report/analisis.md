# Analisis Jobsheet 16 - Integrasi dan Kesiapan Demo

## Integrasi
Proyek akhir menggabungkan codec, SIP, WebRTC P2P, ICE/STUN/TURN, Janus
SFU, recording, HLS, QoS netem, RTCStats, keamanan TLS, dan deployment
container. Nilai integrasinya bukan sekadar banyak teknologi, tetapi
alur diagnosis yang sama: signaling sehat, candidate terbentuk, media
mengalir, QoS/QoE terukur, port aman, dan layanan dapat dipulihkan.

## Kesiapan dan batas
Evidence lab menunjukkan multiparty SFU, HLS rolling playlist,
impairment terukur, freeze QoE, HTTPS TLS 1.3, dan recovery container
1,87 detik. Batasnya juga jelas: sertifikat masih self-signed, SIP UDP
5060 dan TURN 3478 masih listening saat audit, WSS/SIP TLS/TURNS belum
dibuktikan end-to-end, dan MTTR baru satu kejadian terencana. Karena
itu status keamanan pada test plan ditulis partial, bukan pass penuh.

## Demo yang disarankan
Mulai dari healthcheck container, tunjukkan arsitektur dan runbook,
demo Janus tiga peserta, tampilkan RTCStats atau evidence freeze,
tunjukkan hasil netem, lalu tutup dengan audit keamanan dan rencana
hardening. Urutan ini membuktikan fungsi, kualitas, keamanan, dan
operasional tanpa mengklaim kesiapan produksi.

## Kesimpulan
Dokumen proyek akhir siap divalidasi dan didemokan sebagai sistem lab.
Sebelum dipakai di jaringan bersama, pekerjaan wajib berikutnya adalah
CA tepercaya, SIP TLS/SRTP, pembatasan TURN, autentikasi room, monitoring
alert, dan uji beban/failure berulang.
