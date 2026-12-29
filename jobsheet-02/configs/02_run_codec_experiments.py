#!/usr/bin/env python3
"""
02_run_codec_experiments.py
Praktikum Voice and Video Network 2026 - PTI & TI UNY
Jobsheet 02: Eksperimen Codec Audio dan Karakteristik Suara

Fungsi:
Mengonversi berkas audio sumber menjadi variasi sampling rate, kanal, codec, dan bitrate:
- PCM Uncompressed (8k, 16k, 44.1k, 48k)
- Telephony Baselines: G.711 mu-law & a-law (RFC 3551)
- Interactive RTC: Opus 12k, 16k, 24k, 32k, 64k, 128k (RFC 6716)
- Streaming: AAC 32k, 64k, 96k, 128k
- Legacy: MP3 64k, 128k
"""

import os
import sys
import subprocess
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Matriks Konfigurasi Eksperimen
EXPERIMENT_MATRIX = [
    # 1. PCM Sampling Variations (Baseline Lossless)
    {
        "output": "01_pcm_8k_mono.wav",
        "desc": "PCM Uncompressed 8 kHz Mono (Narrowband)",
        "args": "-ar 8000 -ac 1 -c:a pcm_s16le",
        "category": "PCM",
        "target_br": 128
    },
    {
        "output": "02_pcm_16k_mono.wav",
        "desc": "PCM Uncompressed 16 kHz Mono (Wideband)",
        "args": "-ar 16000 -ac 1 -c:a pcm_s16le",
        "category": "PCM",
        "target_br": 256
    },
    {
        "output": "03_pcm_44k1_stereo.wav",
        "desc": "PCM Uncompressed 44.1 kHz Stereo (CD Audio)",
        "args": "-ar 44100 -ac 2 -c:a pcm_s16le",
        "category": "PCM",
        "target_br": 1411
    },
    {
        "output": "04_pcm_48k_stereo_reference.wav",
        "desc": "PCM Uncompressed 48 kHz Stereo (Studio Master / Baseline)",
        "args": "-ar 48000 -ac 2 -c:a pcm_s16le",
        "category": "PCM",
        "target_br": 1536
    },

    # 2. Telephony Standards (RFC 3551)
    {
        "output": "05_g711_mulaw_8k_mono.wav",
        "desc": "G.711 mu-Law (PCMU / RFC 3551 PT 0) 64 kbps",
        "args": "-ar 8000 -ac 1 -c:a pcm_mulaw",
        "category": "G.711",
        "target_br": 64
    },
    {
        "output": "06_g711_alaw_8k_mono.wav",
        "desc": "G.711 a-Law (PCMA / RFC 3551 PT 8) 64 kbps",
        "args": "-ar 8000 -ac 1 -c:a pcm_alaw",
        "category": "G.711",
        "target_br": 64
    },

    # 3. Interactive WebRTC / VoIP Codec (Opus - RFC 6716)
    {
        "output": "07_opus_12k_mono.ogg",
        "desc": "Opus Speech Narrowband 12 kbps Mono (Cellular/Low-BW)",
        "args": "-ar 48000 -ac 1 -c:a libopus -b:a 12k -vbr on",
        "category": "Opus",
        "target_br": 12
    },
    {
        "output": "08_opus_16k_mono.ogg",
        "desc": "Opus Speech Wideband 16 kbps Mono (Standard WebRTC)",
        "args": "-ar 48000 -ac 1 -c:a libopus -b:a 16k -vbr on",
        "category": "Opus",
        "target_br": 16
    },
    {
        "output": "09_opus_24k_mono.ogg",
        "desc": "Opus Speech Superwideband 24 kbps Mono (High-Fidelity)",
        "args": "-ar 48000 -ac 1 -c:a libopus -b:a 24k -vbr on",
        "category": "Opus",
        "target_br": 24
    },
    {
        "output": "10_opus_32k_mono.ogg",
        "desc": "Opus Speech Fullband 32 kbps Mono (Broadcast Voice)",
        "args": "-ar 48000 -ac 1 -c:a libopus -b:a 32k -vbr on",
        "category": "Opus",
        "target_br": 32
    },
    {
        "output": "11_opus_64k_stereo.ogg",
        "desc": "Opus Audio Fullband 64 kbps Stereo (Music & Game Audio)",
        "args": "-ar 48000 -ac 2 -c:a libopus -b:a 64k -vbr on",
        "category": "Opus",
        "target_br": 64
    },
    {
        "output": "12_opus_128k_stereo.ogg",
        "desc": "Opus Audio Transparent 128 kbps Stereo (Archival)",
        "args": "-ar 48000 -ac 2 -c:a libopus -b:a 128k -vbr on",
        "category": "Opus",
        "target_br": 128
    },

    # 4. Multimedia Streaming Codec (AAC - ISO/IEC 14496-3)
    {
        "output": "13_aac_32k_mono.m4a",
        "desc": "AAC-LC 32 kbps Mono (Low-rate Streaming)",
        "args": "-ar 44100 -ac 1 -c:a aac -b:a 32k",
        "category": "AAC",
        "target_br": 32
    },
    {
        "output": "14_aac_64k_mono.m4a",
        "desc": "AAC-LC 64 kbps Mono (Standard Streaming Voice)",
        "args": "-ar 48000 -ac 1 -c:a aac -b:a 64k",
        "category": "AAC",
        "target_br": 64
    },
    {
        "output": "15_aac_96k_stereo.m4a",
        "desc": "AAC-LC 96 kbps Stereo (Webinar / Video LMS)",
        "args": "-ar 48000 -ac 2 -c:a aac -b:a 96k",
        "category": "AAC",
        "target_br": 96
    },
    {
        "output": "16_aac_128k_stereo.m4a",
        "desc": "AAC-LC 128 kbps Stereo (High-Definition Broadcast)",
        "args": "-ar 48000 -ac 2 -c:a aac -b:a 128k",
        "category": "AAC",
        "target_br": 128
    },

    # 5. Legacy Baseline (MP3)
    {
        "output": "17_mp3_64k_mono.mp3",
        "desc": "MP3 (MPEG-1 Layer 3) 64 kbps Mono",
        "args": "-ar 44100 -ac 1 -c:a libmp3lame -b:a 64k",
        "category": "MP3",
        "target_br": 64
    },
    {
        "output": "18_mp3_128k_stereo.mp3",
        "desc": "MP3 (MPEG-1 Layer 3) 128 kbps Stereo",
        "args": "-ar 44100 -ac 2 -c:a libmp3lame -b:a 128k",
        "category": "MP3",
        "target_br": 128
    }
]

def find_input_file(arg_input=None):
    if arg_input and os.path.exists(arg_input):
        return arg_input
        
    candidates = [
        os.path.join(MEDIA_DIR, "speech_synthetic.wav"),
        os.path.join(MEDIA_DIR, "tone_1khz.wav"),
        os.path.join(MEDIA_DIR, "sweep_20hz_20khz.wav"),
        os.path.join(BASE_DIR, "../00-common/media/tone_1khz.wav"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
            
    # Auto generate if none found
    gen_script = os.path.join(BASE_DIR, "01_generate_sample_audio.py")
    if os.path.exists(gen_script):
        print("[*] Berkas media belum ada. Menjalankan 01_generate_sample_audio.py...")
        subprocess.run([sys.executable, gen_script], check=True)
        if os.path.exists(candidates[0]):
            return candidates[0]
            
    print("[ERROR] Berkas audio sumber tidak ditemukan. Jalankan 01_generate_sample_audio.py terlebih dahulu.")
    sys.exit(1)

def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else None
    source_audio = find_input_file(input_file)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print("=" * 70)
    print("  EKSPERIMEN CODEC AUDIO & KARAKTERISTIK SUARA (JOBSHEET 02)")
    print("=" * 70)
    print(f"Berkas Sumber    : {source_audio}")
    print(f"Direktori Output : {OUTPUT_DIR}")
    print(f"Jumlah Profil    : {len(EXPERIMENT_MATRIX)} variasi encoding\n")
    
    t0 = time.time()
    success_count = 0
    
    for idx, item in enumerate(EXPERIMENT_MATRIX, 1):
        out_path = os.path.join(OUTPUT_DIR, item["output"])
        cmd = f'ffmpeg -hide_banner -y -i "{source_audio}" {item["args"]} "{out_path}"'
        print(f"[{idx:02d}/{len(EXPERIMENT_MATRIX):02d}] Mengonversi -> {item['output']}")
        print(f"       Profil: {item['desc']}")
        
        res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode == 0 and os.path.exists(out_path):
            sz_kb = os.path.getsize(out_path) / 1024.0
            print(f"       [OK] Selesai ({sz_kb:.1f} KB)\n")
            success_count += 1
        else:
            # Fallback jika libmp3lame tidak ada, coba native mp3
            if "libmp3lame" in item["args"]:
                fallback_cmd = cmd.replace("libmp3lame", "mp3")
                res_fb = subprocess.run(fallback_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                if res_fb.returncode == 0:
                    sz_kb = os.path.getsize(out_path) / 1024.0
                    print(f"       [OK (fallback)] Selesai ({sz_kb:.1f} KB)\n")
                    success_count += 1
                    continue
            print(f"       [GAGAL] {res.stderr.strip().splitlines()[-1] if res.stderr else 'Unknown error'}\n")
            
    duration = time.time() - t0
    print("-" * 70)
    print(f"Eksperimen selesai dalam {duration:.2f} detik.")
    print(f"Berhasil: {success_count}/{len(EXPERIMENT_MATRIX)} berkas di {OUTPUT_DIR}")
    print("\nLangkah berikutnya:")
    print("1. Ekstrak metadata: python3 03_extract_metadata.py")
    print("2. Visualisasi spektrum: python3 04_generate_spectrograms.py")
    print("3. Uji dengar buta: python3 05_blind_listening_test.py")

if __name__ == "__main__":
    main()
