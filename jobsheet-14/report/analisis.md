# Analisis Jobsheet 14 - STRIDE dan Hardening VVN

## Temuan utama
HTTPS lokal berhasil memakai TLS 1.3, tetapi sertifikatnya self-signed.
Enkripsi transport sudah bekerja, sedangkan autentikasi server belum
dipercaya browser atau curl tanpa opsi -k. Untuk produksi sertifikat
harus diterbitkan CA tepercaya, hostname harus cocok dengan SAN, private
key harus dilindungi, dan masa berlaku serta rotasinya dipantau.

Audit menemukan SIP UDP 5060 dan STUN/TURN 3478 masih listening. SIP
plaintext dapat membocorkan metadata dan rentan spoofing/tampering bila
dapat dijangkau jaringan bersama. STUN/TURN diperlukan untuk NAT
traversal, tetapi TURN tanpa autentikasi kuat dan pembatasan firewall
dapat disalahgunakan sebagai relay. Janus 8088/8089 tidak listening saat
audit, sehingga API SFU tidak terekspos pada saat pengujian.

## STRIDE
- Spoofing: penyerang menyamar sebagai endpoint, SIP registrar, TURN,
  atau server signaling. Mitigasi: TLS dengan verifikasi sertifikat,
  autentikasi pengguna/endpoint, credential TURN terbatas waktu, dan
  fingerprint DTLS yang terikat pada signaling tepercaya.
- Tampering: SDP, ICE candidate, atau media diubah di tengah jalan.
  Mitigasi: HTTPS/WSS atau SIP TLS untuk signaling, DTLS-SRTP untuk
  media, serta integrity check SRTP.
- Repudiation: pengguna menyangkal panggilan atau perubahan room.
  Mitigasi: audit log bertimestamp, identitas terautentikasi, dan log
  yang tidak dapat diubah sembarangan tanpa menyimpan isi media.
- Information disclosure: penyadapan signaling/media, private key bocor,
  atau rekaman diakses pihak lain. Mitigasi: TLS, SRTP, izin private key
  600, secret di luar Git, enkripsi storage, dan kontrol akses rekaman.
- Denial of service: banjir INVITE, TURN relay abuse, atau exhaust port
  media. Mitigasi: rate limit, firewall, kuota TURN, batas room/session,
  monitoring, dan pemisahan jaringan lab dari produksi.
- Elevation of privilege: pengguna biasa membuat room, mengakses API
  admin, atau memakai credential default. Mitigasi: otorisasi per room,
  API secret/admin key terpisah, least privilege, dan rotasi credential.

## HTTPS/WSS, SIP TLS, dan DTLS-SRTP
HTTPS melindungi halaman dan API, WSS melindungi signaling WebSocket,
dan secure context diperlukan browser untuk getUserMedia di luar
localhost. SIP TLS pada 5061 melindungi signaling SIP, tetapi tidak
otomatis mengenkripsi RTP. Media WebRTC memakai DTLS untuk pertukaran
kunci dan SRTP untuk enkripsi serta autentikasi paket media. Karena itu
signaling aman dan media aman adalah dua lapisan berbeda yang keduanya
diperlukan.

## TURN dan firewall
TURN membantu media melewati NAT simetris atau firewall, tetapi relay
menambah biaya bandwidth dan permukaan serangan. Credential TURN harus
berumur pendek, terikat pengguna/sesi, dan port relay dibatasi. TURNS
pada 5349 membantu melewati firewall yang hanya mengizinkan TLS, tetapi
tetap memerlukan autentikasi dan monitoring. Port yang tidak dipakai,
termasuk SIP plaintext bila sudah migrasi ke TLS, harus ditutup.

## Batas pengujian
Pengujian ini membuktikan sertifikat lab, HTTPS TLS 1.3, penolakan plain
HTTP, dan paparan socket lokal. Pengujian tidak membuktikan WSS,
SIP TLS, DTLS-SRTP antarperangkat, atau TURNS karena layanan tersebut
tidak dijalankan pada sesi ini. Script audit UDP bawaan juga tidak valid
sebagai bukti port terbuka karena selalu mengembalikan true setelah
sendto; ss dipakai sebagai bukti socket listening.

## Kesimpulan
Lapisan HTTPS lab sudah terenkripsi, tetapi kepercayaan sertifikat,
SIP plaintext, dan pembatasan TURN masih menjadi pekerjaan hardening
sebelum sistem dipakai di jaringan bersama.
