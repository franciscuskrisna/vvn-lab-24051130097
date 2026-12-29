# Analisis Jobsheet 12 - QoS dan Mitigasi Gangguan

## Interpretasi hasil
Baseline loopback hampir nol, sehingga kenaikan RTT pada skenario delay
dan mixed dapat diatribusikan ke netem. Delay 100 ms dengan jitter 20 ms
menghasilkan RTT rata-rata 205,371 ms dan mdev 30,308 ms. Ini sesuai
dengan request dan reply yang masing-masing dikenai delay, ditambah
distribusi jitter pada kedua arah. Untuk percakapan, RTT sekitar 200 ms
sudah terasa mengganggu giliran bicara walaupun paket tidak hilang.

Skenario loss 5 persen menghasilkan 17 dari 20 reply atau loss teramati
15 persen. Nilai ini lebih tinggi dari peluang gabungan dua arah sekitar
9,75 persen karena sampel hanya 20 paket sehingga satu paket mengubah
hasil sebesar 5 persen. RTT paket yang berhasil tetap sekitar baseline,
menunjukkan loss dan delay adalah degradasi yang berbeda: loss membuat
media putus atau artefak, sedangkan delay membuat interaksi lambat.

Skenario mixed adalah yang paling buruk untuk media real-time: RTT
rata-rata 249,927 ms, mdev 42,061 ms, dan loss teramati 10 persen.
Jitter besar memaksa jitter buffer bekerja lebih keras; buffer yang
terlalu kecil menyebabkan paket terlambat dianggap hilang, sedangkan
buffer besar menambah latency. Rate 1,5 Mbit/s pada ping kecil tidak
menjadi faktor dominan, tetapi pada video rate tersebut dapat memicu
antrean, penurunan resolusi, atau frame drop bila bitrate encoder tidak
menyesuaikan.

## DSCP
Penandaan DSCP membantu jaringan yang menghormatinya memberi perlakuan
berbeda. EF bernilai 46 atau 0x2e cocok untuk media RTP real-time,
sedangkan CS3 bernilai 24 atau 0x18 dipakai untuk signaling SIP.
Penandaan saja tidak menciptakan bandwidth dan dapat diabaikan atau
ditulis ulang di luar domain administratif, sehingga DSCP harus dipadukan
dengan antrean prioritas, policing, dan kapasitas yang cukup.

## Mitigasi codec dan transport
Opus in-band FEC membantu memulihkan frame audio yang hilang dengan
mengirim informasi redundan frame sebelumnya, dengan biaya bitrate
tambahan. Packet loss concealment menyembunyikan celah pendek, DTX
mengurangi trafik saat diam, dan dynamic bitrate adaptation menurunkan
bitrate atau resolusi video saat loss dan delay naik. NACK dan RTX dapat
meminta pengiriman ulang bila RTT masih memungkinkan, sedangkan FEC
lebih sesuai saat retransmisi akan terlambat. Jitter buffer adaptif,
congestion control, simulcast atau SVC, dan pemilihan jalur TURN yang
sehat melengkapi mitigasi di sisi aplikasi.

## Batas pengujian
Pengujian memakai ICMP loopback, bukan aliran RTP/WebRTC dan bukan
jaringan fisik. Hasilnya membuktikan perilaku netem dan orde dampak QoS,
tetapi tidak mengukur kualitas audio/video, MOS, freeze, atau adaptasi
codec secara langsung. Sampel 20 paket juga terlalu kecil untuk estimasi
loss presisi. Pengujian lanjutan yang lebih kuat adalah menjalankan
WebRTC atau RTP melalui impairment yang sama sambil merekam RTCStats,
jitter buffer, frame drop, dan bitrate adaptif.

## Kesimpulan
Netem berhasil menciptakan degradasi terukur dan baseline berhasil
dipulihkan. Delay/jitter terutama merusak interaktivitas, loss merusak
kontinuitas media, dan kombinasi keduanya membutuhkan FEC, concealment,
jitter buffer adaptif, congestion control, serta prioritas DSCP yang
didukung antrean jaringan.
