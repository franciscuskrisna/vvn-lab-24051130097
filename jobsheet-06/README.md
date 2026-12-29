# Jobsheet 06 - Membangun WebRTC P2P

## Tujuan
Menjalankan server pensinyalan WebSocket/Node.js dan menguji media lokal, panggilan P2P, serta screen share pada room `lab1`.

## Lingkungan
- Runtime: Node.js v20.20.2, npm 10.8.2 (`express`, `ws`)
- Klien: Browser di `http://localhost:8080` (Realtek Microphone Array + USB2.0 HD UVC WebCam)

## Temuan
- `getUserMedia()` berhasil menangkap audio dan video lokal.
- `getDisplayMedia()` sempat gagal sekali (`NotAllowedError: Permission denied by user`), lalu berhasil (`window:132510:0`).
- Pada tangkapan layar tunggal, kotak `Remote` masih hitam karena belum ada peer kedua aktif yang mengirim stream balik.

## Artefak
- `configs/`: `server.js`, `package.json`, `public/`
- `evidence/`: `npm-install.txt`, `server-start.txt`, `webrtc-internals-media-log.txt`
