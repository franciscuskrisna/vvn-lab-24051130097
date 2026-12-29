# Jobsheet 04 - Analisis SDP, RTP, RTCP, dan Aliran Paket

## Tujuan
Menganalisis negosiasi SDP dan aliran RTP (sequence, timestamp, SSRC, jitter, loss)
dari capture loopback sungguhan menggunakan TShark.

## Lingkungan
WSL2 Ubuntu, TShark 4.2.2, generator RTP via FFmpeg ke 127.0.0.1:5004 (PCMU/G.711, 15 detik)

## Reproduksi
cd jobsheet-04-kit
tshark -i lo -f "udp port 5004" -a duration:20 -w capture_rtp.pcapng &
python3 generate_sample_rtp_stream.py
wait
tshark -r capture_rtp.pcapng -d udp.port==5004,rtp -Y rtp -T fields -e frame.number -e frame.time_relative -e ip.src -e udp.srcport -e ip.dst -e udp.dstport -e rtp.ssrc -e rtp.seq -e rtp.timestamp -e rtp.p_type > rtp_packets.tsv
python3 parse_rtp_metrics.py rtp_packets.tsv

## Temuan Kunci
- Tanpa Decode As manual (-d udp.port==5004,rtp), TShark membaca port 5004 sebagai UDP generik,
  bukan RTP -- rtp_packets.tsv kosong meski capture 130KB valid berisi 118 paket. Ini contoh nyata
  keterbatasan statistik Wireshark bila heuristic dissector tidak mengenali port non-standar (jawaban
  Pertanyaan Analisis no. 4).
- 118 paket, sequence 3160-3277 kontinyu, 0% loss, jitter RFC 3550 = 0.126ms (wajar untuk loopback lokal
  tanpa kontensi jaringan nyata).
- sip_flow.tsv kosong karena eksperimen ini murni RTP tanpa signaling SIP sungguhan (SDP dibuat statis
  sebagai file, bukan dinegosiasikan lewat INVITE/200 OK).

## Artefak
- captures/capture_rtp.pcapng (tidak di-commit, disimpan lokal -- lihat .gitignore)
- evidence/rtp_packets.tsv, evidence/rtp-metrics-analysis.txt, evidence/rtp_session.sdp

- captures/capture_rtp.pcapng (tidak di-commit, disimpan lokal -- lihat .gitignore)
- evidence/rtp_packets.tsv, evidence/rtp-metrics-analysis.txt, evidence/rtp_session.sdp
