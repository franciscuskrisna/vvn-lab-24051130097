#!/usr/bin/env bash
set -euo pipefail
IFACE="${IFACE:-eth0}"
ACTION="${1:-show}"
case "$ACTION" in
  baseline) sudo tc qdisc del dev "$IFACE" root 2>/dev/null || true ;;
  delay)    sudo tc qdisc replace dev "$IFACE" root netem delay 100ms 20ms distribution normal ;;
  loss)     sudo tc qdisc replace dev "$IFACE" root netem loss 5% ;;
  reorder)  sudo tc qdisc replace dev "$IFACE" root netem delay 50ms reorder 10% 50% ;;
  rate)     sudo tc qdisc replace dev "$IFACE" root netem rate 1mbit delay 60ms ;;
  mixed)    sudo tc qdisc replace dev "$IFACE" root netem delay 120ms 30ms loss 3% rate 1.5mbit ;;
  show)     tc qdisc show dev "$IFACE" ;;
  *) echo "pakai: $0 baseline|delay|loss|reorder|rate|mixed|show"; exit 2 ;;
esac
sudo tc qdisc show dev "$IFACE"
