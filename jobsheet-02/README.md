# Jobsheet 02 - Eksperimen Codec Audio dan Karakteristik Suara

## Tujuan
Menguji pengaruh sampling rate, kanal, bitrate, dan codec (PCM/G.711/Opus/AAC/MP3)
terhadap ukuran dan kualitas audio, menggunakan sumber sintetis (speech_synthetic.wav).

## Lingkungan
- WSL2 Ubuntu, FFmpeg 6.1.1, Python 3.12.3
- Sumber: media sintetis FFmpeg (bukan rekaman asli) untuk menghindari isu privasi

## Reproduksi
```bash
cd 02-audio
bash run_audio_experiments.sh
python3 05_blind_listening_test.py
```

## Artefak
- evidence/run-log.txt: log eksekusi 18 profil codec
- evidence/summary_metadata.csv / report/summary_metadata.md: metadata FFprobe lengkap
- evidence/spectrograms/: 18 spektrogram perbandingan visual
- evidence/listening_test_3.csv: hasil blind listening test (1 responden)
