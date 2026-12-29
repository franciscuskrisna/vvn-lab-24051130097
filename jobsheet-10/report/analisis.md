# Analisis Jobsheet 10 - Recording dan Media Processing

## Remux terbukti tidak re-encode
Bukti utamanya ada pada stream mapping di log: video dan audio sama-sama
ditandai copy. Codec, resolusi, frame rate, sample rate, dan jumlah kanal
output sama dengan input; yang berubah adalah container dari MP4 ke MKV.
Speed remux 205x, jauh di atas transcode 5,77x, karena FFmpeg hanya
memindahkan paket terkompresi dan menulis ulang container, tanpa decode
dan encode ulang. Perbedaan kecil durasi dan bitrate berasal dari metadata
dan overhead container, bukan perubahan isi stream.

## Kapan transcoding tidak dapat dihindari
Transcoding diperlukan bila codec sumber tidak didukung tujuan, resolusi
atau bitrate harus diubah, beberapa stream harus digabung menjadi satu
gambar, watermark harus dibakar ke frame, atau audio beberapa peserta
harus dicampur. Pada gateway SIP-WebRTC, perbedaan codec seperti Opus,
G.711, VP8, dan H.264 juga dapat memaksa transcode. Biayanya terlihat pada
pengujian ini: proses encode jauh lebih lambat daripada remux dan memakai
CPU untuk decode, filter, dan encode. Karena itu arsip asli sebaiknya
disimpan dengan remux bila codec sudah sesuai, sedangkan transcode dibuat
sebagai turunan untuk pemutaran atau distribusi.

## Per-track vs composed
Recording per-track menyimpan stream tiap peserta terpisah. Keuntungannya
fleksibel untuk penyuntingan, pemisahan audio, dan analisis, tetapi jumlah
file dan kebutuhan sinkronisasi bertambah. Recording composed menghasilkan
satu file siap putar seperti conference_composed_split.mp4, lebih mudah
dibagikan dan diarsipkan, tetapi tata letak dan watermark sudah terkunci
dan stream individu tidak dapat dipulihkan dari hasil komposit. Pilihan
praktisnya adalah menyimpan per-track sebagai master bila kebutuhan edit
atau audit tinggi, lalu membuat composed sebagai salinan distribusi.

## Consent, akses, retensi, penghapusan, audit
Pengujian ini memakai media sampel dan stream sintetis, bukan rekaman
orang. Untuk sesi nyata kebijakan minimalnya adalah pemberitahuan dan
persetujuan sebelum rekaman dimulai, tujuan perekaman yang jelas, akses
terbatas berbasis peran, penyimpanan terenkripsi, masa simpan tertulis,
penghapusan terjadwal termasuk salinan turunan, dan log audit untuk akses,
unduhan, perubahan, serta penghapusan. Checksum SHA-256 membuktikan file
tidak berubah sejak checksum dibuat, tetapi checksum bukan pengganti
kontrol akses atau enkripsi.

## Failure dan integritas
Input yang tidak ada membuat pipeline berhenti dengan exit 254 dan pesan
kesalahan yang jelas. Pada sistem produksi, kegagalan seperti ini harus
dicatat, file parsial ditandai tidak valid, dan proses tidak boleh
melaporkan sesi sebagai terekam. Verifikasi checksum dan decode validation
dilakukan sebelum arsip dinyatakan selesai.

## Refleksi
Pipeline lokal ini menunjukkan perbedaan biaya remux, transcode, dan
komposisi dengan jelas. Gateway penuh belum diuji pada jobsheet ini; fokus
pengujian adalah jalur recording dan media processing yang dapat
direproduksi serta diverifikasi dari evidence.
