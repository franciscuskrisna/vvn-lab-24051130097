# Jobsheet 12 - Pengujian QoS dengan tc-netem dan Mitigasi Gangguan

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Menginjeksi delay, jitter, packet loss, dan pembatasan rate secara
terukur dengan Linux Traffic Control netem, mengukur dampaknya dengan
ping, lalu membahas mitigasi untuk media real-time.

## Lingkungan dan keamanan pengujian
WSL2 Ubuntu, iproute2 tc 6.1.0. Pengujian memakai interface loopback lo,
bukan eth0, agar koneksi WSL tidak terganggu. Setiap skenario diukur
dengan 20 ping ICMP ke 127.0.0.1 interval 0,2 detik. Skenario terakhir
adalah baseline untuk menghapus netem, dan qdisc akhir terverifikasi
kembali noqueue.

Karena request dan reply ping sama-sama melewati qdisc egress lo, delay
dan loss satu arah terakumulasi pada RTT. Delay terkonfigurasi 100 ms
karena itu terbaca sekitar 200 ms RTT, dan loss terkonfigurasi 5 persen
dapat menghasilkan loss RTT mendekati 10 persen sebelum variasi acak
sampel kecil diperhitungkan.

## Reproduksi
    unzip -o starter-kits/Starter_Kit_Jobsheet_12_QoS_Netem.zip -d jobsheet-12-kit
    cd jobsheet-12-kit
    export IFACE=lo
    ./netem.sh baseline && ping -c 20 -i 0.2 -W 2 127.0.0.1
    ./netem.sh delay && ping -c 20 -i 0.2 -W 2 127.0.0.1
    ./netem.sh loss && ping -c 20 -i 0.2 -W 2 127.0.0.1
    ./netem.sh mixed && ping -c 20 -i 0.2 -W 2 127.0.0.1
    ./netem.sh baseline
    tc qdisc show dev lo

## Hasil
| Skenario netem | Terkirim/diterima | Loss teramati | RTT min/avg/max/mdev ms |
|---|---:|---:|---:|
| Baseline akhir | 20/20 | 0% | 0,041 / 0,057 / 0,095 / 0,012 |
| Delay 100 ms, jitter 20 ms | 20/20 | 0% | 157,139 / 205,371 / 285,389 / 30,308 |
| Loss 5% | 20/17 | 15% | 0,052 / 0,083 / 0,200 / 0,044 |
| Mixed delay 120 ms, jitter 30 ms, loss 3%, rate 1,5 Mbit/s | 20/18 | 10% | 141,850 / 249,927 / 325,183 / 42,061 |

## Artefak
- configs/netem.sh
- configs/simulate_network_impairment.py
- configs/experiment_matrix.csv
- evidence/ping-baseline.txt
- evidence/ping-delay.txt
- evidence/ping-loss.txt
- evidence/ping-mixed.txt
- evidence/qdisc-final.txt
- report/analisis.md
