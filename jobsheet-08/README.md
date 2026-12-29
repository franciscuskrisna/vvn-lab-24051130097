# Jobsheet 08 - UTS Praktik: Integrasi Media, Signaling, dan Diagnosis

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Mengintegrasikan tiga domain praktikum (RTP/SDP, Asterisk PJSIP, WebRTC/ICE)
menjadi satu paket bukti UTS, dengan diagnosis berbasis evidence ganda.

## Lingkungan
WSL2 Ubuntu, Docker (Asterisk + Coturn), Node.js v20.20.2, FFmpeg 6.1.1, TShark 4.2.2

## Reproduksi
Lihat README.md masing-masing jobsheet sumber:
- Tahap 1 (RTP/Jitter): jobsheet-04/README.md
- Tahap 2 (Asterisk PJSIP): jobsheet-05/README.md
- Tahap 3 (ICE/STUN/TURN + WebRTC): jobsheet-07/README.md, jobsheet-06/README.md

## Ringkasan Tiga Tahap

### Tahap 1 - Analisis RTP
118 paket RTP (PCMU), sequence kontinyu, 0% loss, jitter RFC 3550 = 0.126ms.
Temuan metodologis: TShark butuh Decode As manual untuk port RTP non-standar.

### Tahap 2 - Asterisk PJSIP
Endpoint 6001 teregistrasi dari MicroSIP (Windows), echo test ekstensi 7000
berhasil (679 paket SIP/RTP tertangkap, alur INVITE-401-INVITE-200 OK lengkap).

### Tahap 3 - ICE/STUN/TURN dan WebRTC P2P
- STUN publik: HOST + SRFLX berhasil (IP publik 182.8.249.203)
- TURN lokal (Coturn WSL2): RELAY gagal diuji akibat keterbatasan UDP port-forwarding
  WSL2->Windows (dibuktikan via capture tshark 0 paket, Coturn sendiri sehat)
- WebRTC P2P: setelah memperbaiki placeholder ICE server yang belum diisi di app.js
  (<LAB_STUN_HOST>/<LAB_TURN_HOST> tidak valid), panggilan P2P berhasil penuh:
  connectionState=connected, ice=connected, video Lokal dan Remote aktif berdampingan.

## Diagnosis Utama (Pertanyaan Analisis K.1-K.3)
1. Bukti terkuat yang membedakan akar masalah dari gejala: capture tshark filter
   "udp port 3478" yang menunjukkan 0 paket selama test TURN berjalan -- ini
   membedakan "Coturn salah konfigurasi" (gejala awal yang diduga) dari akar masalah
   sebenarnya ("paket tidak sampai ke Coturn sama sekali", dibuktikan independen dari
   config Coturn lewat ss -ulnp yang menunjukkan listener aktif).
2. Perubahan minimum: untuk WebRTC P2P, perbaikan hanya satu baris (rtcConfig
   iceServers dikosongkan) tanpa mengubah arsitektur signaling/server lain, karena
   test P2P di satu mesin secara inheren tidak memerlukan STUN/TURN.
3. Risiko regresi: mengosongkan iceServers valid untuk test lokal sesama mesin, tapi
   TIDAK valid untuk P2P lintas jaringan nyata (butuh STUN/TURN asli saat deployment),
   sehingga perubahan ini didokumentasikan sebagai scoped ke lingkungan uji lokal saja.

## Artefak
- configs/: pjsip.conf, extensions.conf
- evidence/: rtp_analysis.tsv, jitter_report.md, sip_call.pcapng, ice_candidates.txt,
  webrtc_call_screenshot.png
