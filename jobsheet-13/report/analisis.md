# Analisis Jobsheet 13 - QoS, QoE, dan RTCStats

## QoS yang terukur
Dari sisi jaringan loopback, kualitasnya sangat baik: candidate type
host, RTT stabil 1 ms, jitter rata-rata 1,033 ms, packet loss 0, dan
frames dropped 0. Pada 13 detik pertama bitrate video rata-rata
585.479 bit/s dan fps rata-rata 29,85, sesuai sumber canvas 30 fps.
Metrik ini adalah QoS teknis yang dapat diamati dari getStats().

## QoE yang berbeda dari QoS
Setelah detik ke-13, fps turun tajam, sebagian besar sampel berikutnya
berada pada 1 fps, bitrate turun, dan freeze count naik sampai 13.
Namun RTT tetap 1 ms dan packet loss tetap 0. Artinya pengalaman
pengguna memburuk walaupun jaringan tidak memburuk. Penyebab yang paling
konsisten adalah throttling timer/canvas ketika tab browser kehilangan
fokus, sehingga sumber video berhenti menghasilkan frame baru secara
normal. Inilah alasan observabilitas tidak cukup hanya melihat RTT dan
loss; freezeCount, framesPerSecond, framesDropped, quality limitation,
dan keadaan aplikasi juga harus dipantau.

## MOS dan E-Model
MOS adalah skor persepsi pengguna, sedangkan E-Model ITU-T G.107
memperkirakan kualitas suara dari parameter seperti delay, loss, codec,
dan impairment. Dengan RTT 1 ms, jitter sekitar 1 ms, dan loss 0,
perkiraan jaringan saja akan memberi skor sangat tinggi. Skor itu akan
menyesatkan bila dipakai sebagai QoE video keseluruhan karena freeze
akibat throttling tidak tertangkap oleh model suara sederhana. MOS hasil
rumus harus diberi label estimasi, parameter dan batas modelnya harus
ditulis, dan tidak boleh menggantikan penilaian pengguna atau metrik
freeze untuk video.

## Dashboard dan alert yang berguna
Dashboard sesi WebRTC minimal menampilkan bitrate inbound/outbound, RTT,
jitter, packet loss, fps, freeze, frame drop, candidate type, dan
quality limitation reason. Alert sebaiknya berbasis perubahan dan durasi,
misalnya freeze bertambah berulang, fps di bawah ambang selama beberapa
detik, loss naik, atau RTT/jitter melewati ambang. Log harus menyimpan
timestamp, peer/session ID yang tidak sensitif, dan konteks versi aplikasi,
tetapi tidak menyimpan token, password, atau media mentah.

## Batas pengujian
Sesi ini adalah loopback satu browser dengan sumber sintetis, bukan
panggilan antarperangkat melalui NAT/TURN. Candidate host dan RTT 1 ms
karena itu tidak mewakili internet. Audio dikirim sebagai oscillator,
tetapi CSV yang dianalisis berfokus pada inbound video; kualitas audio
dan MOS subjektif tidak diukur. Nilai utama pengujian adalah pipeline
observabilitas nyata dan kemampuan membedakan freeze aplikasi dari
gangguan jaringan.

## Kesimpulan
RTCStats nyata berhasil dikumpulkan selama 30 detik dan dianalisis.
Jaringan loopback sehat, tetapi QoE video menurun pada bagian akhir
karena freeze. Observabilitas yang baik harus menggabungkan metrik
jaringan, media, rendering, dan konteks aplikasi sebelum menyimpulkan
penyebab gangguan.
