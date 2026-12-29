#!/usr/bin/env bash
set -euo pipefail
IN="${1:-../00-common/media/sample_av.mp4}"
mkdir -p hls
ffmpeg -hide_banner -re -stream_loop -1 -i "$IN" -c:v libx264 -preset veryfast -tune zerolatency -g 60 -keyint_min 60 -sc_threshold 0 -c:a aac -b:a 96k -f hls -hls_time 2 -hls_list_size 6 -hls_flags delete_segments+independent_segments hls/live.m3u8
