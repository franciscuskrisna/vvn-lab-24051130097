#!/usr/bin/env python3
"""
01_generate_sample_audio.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

Fungsi:
Membuat berkas audio uji sintetis murni menggunakan FFmpeg:
1. media/tone_1khz.wav        : Nada murni sinusoidal 1.000 Hz (48 kHz, 16-bit PCM mono, 10s)
2. media/sweep_20hz_20khz.wav  : Sapuan spektrum harmonik multi-frekuensi (48 kHz, 16-bit stereo, 10s)
3. media/speech_synthetic.wav  : Pola spektrum vokal harmonik formant (48 kHz, 16-bit mono, 12s)
"""

import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media")

def check_ffmpeg():
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    except Exception:
        print("[ERROR] FFmpeg tidak ditemukan di PATH sistem. Pastikan FFmpeg telah terinstal.")
        sys.exit(1)

def run_cmd(cmd, desc):
    print(f"[*] Membuat: {desc}...")
    res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print(f"[ERROR] Gagal membuat {desc}:\n{res.stderr}")
        return False
    return True

def main():
    check_ffmpeg()
    os.makedirs(MEDIA_DIR, exist_ok=True)
    print("=== PENYIAPAN BAHAN UJI AUDIO SINTETIS (JOBSHEET 02) ===")
    print(f"Folder tujuan: {MEDIA_DIR}\n")

    # 1. Pure Sine 1 kHz (10 detik, 48 kHz, mono PCM 16-bit)
    tone_path = os.path.join(MEDIA_DIR, "tone_1khz.wav")
    cmd_tone = (
        f'ffmpeg -hide_banner -y -f lavfi '
        f'-i "sine=frequency=1000:sample_rate=48000:duration=10" '
        f'-c:a pcm_s16le "{tone_path}"'
    )
    run_cmd(cmd_tone, "Nada Murni 1 kHz (tone_1khz.wav)")

    # 2. Multi-Harmonik Sweep 20 Hz - 20.000 Hz (10 detik, 48 kHz, stereo PCM 16-bit)
    sweep_path = os.path.join(MEDIA_DIR, "sweep_20hz_20khz.wav")
    cmd_sweep = (
        f'ffmpeg -hide_banner -y -f lavfi '
        f'-i "anoisesrc=d=10:c=pink:r=48000,lowpass=f=20000,highpass=f=20" '
        f'-f lavfi -i "sine=frequency=440:sample_rate=48000:duration=10" '
        f'-filter_complex "[0:a][1:a]amix=inputs=2:weights=0.3 0.7[aout]" -map "[aout]" '
        f'-c:a pcm_s16le "{sweep_path}"'
    )
    run_cmd(cmd_sweep, "Sapuan Spektrum Multi-Harmonik (sweep_20hz_20khz.wav)")

    # 3. Formant Harmonic Speech Simulator
    speech_path = os.path.join(MEDIA_DIR, "speech_synthetic.wav")
    cmd_speech = (
        f'ffmpeg -hide_banner -y -f lavfi '
        f'-i "sine=f=130:r=48000:d=12" '
        f'-f lavfi -i "sine=f=730:r=48000:d=12" '
        f'-f lavfi -i "sine=f=1200:r=48000:d=12" '
        f'-f lavfi -i "sine=f=2500:r=48000:d=12" '
        f'-filter_complex "[0:a][1:a][2:a][3:a]amix=inputs=4:weights=0.4 0.3 0.2 0.1,volume=1.5,tremolo=f=4:d=0.6[aout]" '
        f'-map "[aout]" -c:a pcm_s16le "{speech_path}"'
    )
    run_cmd(cmd_speech, "Simulasi Suara Vokal/Ucapan (speech_synthetic.wav)")

    print("\n[V] Semua berkas audio uji sintetis berhasil dibuat di folder media/!")
    print(f"    - {tone_path}")
    print(f"    - {sweep_path}")
    print(f"    - {speech_path}")
    print("\nTip: Mahasiswa juga dapat menambahkan berkas rekaman suara ucapan asli (misal: voice_speech.wav) ke folder media/.")

if __name__ == "__main__":
    main()
