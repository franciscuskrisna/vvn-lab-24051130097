#!/usr/bin/env bash
set -euo pipefail
INPUT="${1:-../00-common/media/sample_av.mp4}"
mkdir -p output
ffmpeg -hide_banner -y -i "$INPUT" -map 0 -c copy output/session_copy.mkv
ffmpeg -hide_banner -y -i "$INPUT" -vf "scale=-2:720" -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 96k output/session_720p.mp4
sha256sum output/* > output/checksums.sha256
