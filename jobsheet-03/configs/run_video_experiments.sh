#!/usr/bin/env bash
set -euo pipefail
IN="${1:-../00-common/media/sample_av.mp4}"
mkdir -p output logs

# Pengukuran waktu portabel lintas-OS (menggantikan '/usr/bin/time -f' yang
# hanya tersedia pada GNU time/Linux dan tidak berjalan di macOS/BSD time).
# Bekerja identik di Linux, macOS, WSL2, dan Git Bash (Windows).
run_timed() {
  local logfile="$1"; shift
  local start end
  start=$(date +%s)
  "$@"
  end=$(date +%s)
  echo $((end - start)) > "$logfile"
}

run_timed logs/h264_seconds.txt \
  ffmpeg -hide_banner -y -i "$IN" -an -c:v libx264 -preset medium -crf 23 -g 60 -pix_fmt yuv420p output/h264_crf23.mp4

run_timed logs/vp9_seconds.txt \
  ffmpeg -hide_banner -y -i "$IN" -an -c:v libvpx-vp9 -b:v 0 -crf 32 -g 60 output/vp9_crf32.webm

if ffmpeg -hide_banner -encoders 2>/dev/null | grep -qE 'libsvtav1|libaom-av1'; then
  ENC=$(ffmpeg -hide_banner -encoders 2>/dev/null | awk '/libsvtav1/{print "libsvtav1"; exit} /libaom-av1/{print "libaom-av1"; exit}')
  run_timed logs/av1_seconds.txt \
    ffmpeg -hide_banner -y -i "$IN" -an -c:v "$ENC" -crf 35 -b:v 0 -g 60 output/av1_crf35.mkv
else
  echo 'Encoder AV1 tidak tersedia; catat sebagai keterbatasan lingkungan.' | tee logs/av1_skipped.txt
fi

# Ukuran file dengan 'wc -c' (POSIX, tersedia di Linux/macOS/WSL2/Git Bash)
# menggantikan 'stat -c%s' yang hanya berlaku pada GNU stat/Linux dan akan
# gagal di macOS (BSD stat memakai sintaks '-f%z' yang berbeda).
for f in output/*; do
  bytes=$(wc -c < "$f" | tr -d ' ')
  dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$f")
  codec=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name -of default=nw=1:nk=1 "$f")
  echo "$(basename "$f"),$codec,$bytes,$dur"
done | tee output/summary.csv
