# Analisis Jobsheet 09 - SFU Janus VideoRoom

## 1. Rumus kasar uplink/downlink mesh dan SFU
Misalkan N peserta, bitrate satu stream = b, semua peserta subscribe
semua stream lain.

Mesh (peer-to-peer penuh):
- Uplink per endpoint: (N-1) x b
- Downlink per endpoint: (N-1) x b
- Jumlah koneksi: N(N-1)/2
- Untuk N=4: uplink 3b, downlink 3b per endpoint.

SFU:
- Uplink per endpoint: 1 x b
- Downlink per endpoint: (N-1) x b (berkurang bila memakai simulcast,
  layer selection, atau active speaker)
- Ingress server: N x b
- Egress server: N(N-1) x b
- Untuk N=4: uplink 1b, downlink 3b per endpoint, egress server 12b.

Data praktikum mendukung pola ini: pada 1 publisher TX server hampir nol
(0.006 Mbps, belum ada subscriber), pada 2 publisher RX dan TX seimbang
(0.442/0.442 Mbps), dan pada 3 publisher TX (1.637 Mbps) hampir dua kali
RX (0.854 Mbps) karena tiap stream diteruskan ke dua peserta lain.

## 2. Mengapa SFU mengurangi uplink endpoint tetapi menaikkan egress server
Endpoint cukup mengirim satu salinan stream ke SFU, bukan satu salinan ke
tiap peserta seperti mesh. Beban replikasi berpindah ke server: SFU
menerima N stream dan meneruskan tiap stream ke N-1 subscriber, sehingga
egress server tumbuh mendekati N(N-1)b. CPU server tetap relatif rendah
pada data praktikum (2.26% -> 5.90% -> 10.41%) karena SFU melakukan
forwarding paket RTP terpilih tanpa decoding/transcoding penuh.

## 3. Kapan MCU lebih sesuai daripada SFU
MCU mencampur dan mentranscode media menjadi satu stream komposit.
MCU sesuai bila endpoint sangat terbatas bandwidth/CPU, dibutuhkan layout
seragam atau recording komposit, interoperabilitas codec/format harus
dijembatani server, atau peserta memakai perangkat lama/PSTN. Harganya
adalah CPU server jauh lebih tinggi, latensi tambahan, dan fleksibilitas
layout per peserta berkurang dibanding SFU.

## 4. Indikator overload dan mitigasi
Indikator: CPU/RAM server naik konsisten, egress mendekati kapasitas
interface, packet loss/jitter dan permintaan FIR/PLI meningkat, bitrate
remote turun atau resolusi beradaptasi turun, serta latensi bertambah.
Mitigasi: batasi bitrate publisher (terbukti menurunkan RX/TX pada uji
bandwidth cap), gunakan simulcast/SVC dengan layer selection, active
speaker, batasi jumlah publisher/resolusi, matikan fitur tidak perlu,
dan skala horizontal dengan beberapa SFU bila egress menjadi bottleneck.

## Refleksi
Akar masalah utama adalah dua lapis autentikasi Janus yang tidak ditangani
script starter kit dan demo client. Perubahan minimum paling berpengaruh
adalah menyertakan admin_key pada create room dan menonaktifkan api_secret
khusus lab lokal. Keterbatasan pengukuran: tiga tab berada di satu mesin
dan satu kamera, bitrate beradaptasi, dan tab background dapat menurunkan
bitrate, sehingga angka bersifat indikatif untuk skala kecil, bukan
benchmark produksi.
