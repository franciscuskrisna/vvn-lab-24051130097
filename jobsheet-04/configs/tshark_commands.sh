#!/usr/bin/env bash
set -euo pipefail
PCAP="${1:?pakai: $0 capture.pcapng}"
tshark -r "$PCAP" -Y sip -T fields -e frame.number -e frame.time_relative -e ip.src -e ip.dst -e sip.Method -e sip.Status-Code -e sip.Call-ID > sip_flow.tsv
tshark -r "$PCAP" -Y rtp -T fields -e frame.number -e frame.time_relative -e ip.src -e udp.srcport -e ip.dst -e udp.dstport -e rtp.ssrc -e rtp.seq -e rtp.timestamp -e rtp.p_type > rtp_packets.tsv
