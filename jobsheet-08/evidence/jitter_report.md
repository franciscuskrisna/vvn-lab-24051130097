# Laporan Analisis Jitter dan Packet Loss (RTP)

Sumber: Jobsheet 04 - capture loopback RTP (PCMU/G.711, 127.0.0.1:5004)

| Metrik | Nilai |
|---|---|
| Total Paket RTP Diterima | 118 paket |
| Rentang Sequence Number | 3160 s.d. 3277 (Ekspektasi: 118) |
| Paket Hilang (Loss) | 0 paket (0.00%) |
| SSRC Terdeteksi | 0x8e406a08 |
| Estimasi Jitter (RFC 3550) | 0.126 ms |
| Evaluasi Kualitas | PRIMA (memenuhi standar VoIP ITU-T G.114) |

## Catatan Metodologi
Pengukuran dilakukan pada capture loopback lokal (127.0.0.1), sehingga nilai loss 0%
dan jitter sangat rendah adalah hasil yang diharapkan (tidak melalui kontensi jaringan
nyata). TShark tidak otomatis mengenali port 5004 sebagai RTP (heuristic dissector
berbasis port well-known) sehingga ekstraksi memerlukan Decode As manual
(`-d udp.port==5004,rtp`) -- lihat jobsheet-04/README.md untuk detail.
