#!/usr/bin/env bash
# run_audio_experiments.sh
# Praktikum Voice and Video Network 2026 - PTI & TI UNY
# Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Menjalankan seluruh pipeline otomasi eksperimen Audio Codec (Jobsheet 02)..."

# 1. Pastikan media sampel tersedia
if [ ! -d "media" ] || [ -z "$(ls -A media 2>/dev/null)" ]; then
    echo "[1/4] Menghasilkan audio sintetis uji..."
    python3 01_generate_sample_audio.py
fi

# 2. Jalankan konversi eksperimen
echo "[2/4] Menjalankan konversi 18 profil codec audio..."
INPUT_AUDIO="${1:-media/speech_synthetic.wav}"
python3 02_run_codec_experiments.py "$INPUT_AUDIO"

# 3. Ekstrak metadata ke CSV & Markdown
echo "[3/4] Mengekstrak metadata teknis & metrik efisiensi..."
python3 03_extract_metadata.py

# 4. Generate Spektrogram perbandingan
echo "[4/4] Menghasilkan gambar spektrogram & galeri HTML..."
python3 04_generate_spectrograms.py

echo ""
echo "=== SELURUH ARTEFAK EKSPERIMEN AUDIO SELESAI DIBUAT ==="
echo "Periksa folder output/ untuk:"
echo "- Berkas audio hasil encoding (.wav, .ogg, .m4a, .mp3)"
echo "- Tabel rekapitulasi teknis: output/summary_metadata.csv dan output/summary_metadata.md"
echo "- Galeri spektrogram visual: output/spectrogram_gallery.html"
echo ""
echo "Untuk uji dengar buta (Listening Test 1-5 MOS):"
echo "  python3 05_blind_listening_test.py"
