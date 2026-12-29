# Pertanyaan Analisis - Jobsheet 01

## 1. Mengapa versi perangkat lunak dan parameter command harus dicatat?
Praktikum ini melibatkan banyak eksperimen (codec, SFU, gateway, keamanan) yang hasilnya
sangat tergantung pada versi tool dan parameter yang dipakai. Tanpa mencatatnya, hasil
eksperimen tidak dapat direproduksi ulang (oleh diri sendiri di minggu berikutnya maupun
oleh orang lain), dan ketika terjadi masalah (bug/perbedaan hasil), sulit menelusuri apakah
penyebabnya adalah perbedaan versi FFmpeg, parameter encoding, atau faktor lain. Pencatatan
versi dan command adalah dasar dari reproducibility dan debugging yang berbasis bukti,
bukan tebakan.

## 2. Risiko privasi apa yang mungkin muncul pada packet capture, log signaling, dan rekaman?
Packet capture (pcap) dapat memuat payload media/sinyal yang berisi data pribadi (suara,
video wajah, metadata SIP/SDP berisi nomor ekstensi atau alamat IP pribadi). Log signaling
bisa memuat kredensial, token, atau identitas pengguna. Rekaman audio/video jelas memuat
data biometrik (suara dan wajah). Risikonya termasuk pelanggaran privasi pihak lain,
kebocoran kredensial jika pcap tersebar, dan masalah hukum/etik jika rekaman diambil tanpa
persetujuan. Mitigasinya: gunakan media sintetis/persetujuan eksplisit, sanitasi bukti
sebelum diunggah (hapus kredensial, blur wajah bila perlu), dan simpan di repo privat.

## 3. Bagaimana membedakan bukti yang dapat direproduksi dengan screenshot dekoratif?
Bukti yang dapat direproduksi memuat command persis yang dijalankan, parameter, versi tool,
serta output mentah (teks/JSON/log) yang bisa diverifikasi ulang oleh orang lain mengikuti
langkah yang sama dan mendapat hasil yang konsisten. Screenshot dekoratif hanya menampilkan
tangkapan visual sesaat tanpa konteks command/parameter, sehingga tidak bisa diverifikasi
atau diulang orang lain -- sering hanya untuk "menunjukkan sesuatu terjadi" tanpa bukti
metodologis di baliknya.

## 4. Apa keterbatasan lingkungan perangkat Anda untuk praktikum codec, SFU, atau container?
TODO: ini perlu kamu refleksikan sendiri dari pengalaman setup tadi -- misalnya: WSL2 di
Windows butuh virtualisasi CPU aktif di BIOS (sempat kita benerin bareng), resource RAM
WSL2 terbatas (default separuh dari RAM fisik, bisa dibatasi lebih lanjut via .wslconfig
untuk container berat seperti Janus SFU di Jobsheet 09), dan performa NAT WSL2 yang bisa
mempengaruhi pengujian ICE/STUN/TURN di Jobsheet 07.
