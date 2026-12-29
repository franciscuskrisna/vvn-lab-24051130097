# Tabel Rekapitulasi Karakteristik Codec Audio (Jobsheet 02)

| No | Nama Berkas | Codec | Sample Rate | Kanal | Ukuran (KB) | Bitrate Riil | Rasio Kompresi | Penghematan |
|:--:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 01 | `01_pcm_8k_mono.wav` | **PCM_S16LE** | 8000 Hz | 1 ch (mono) | 187.58 KB | 128.0 kbps | **12.0x** | 91.7% |
| 02 | `02_pcm_16k_mono.wav` | **PCM_S16LE** | 16000 Hz | 1 ch (mono) | 375.08 KB | 256.0 kbps | **6.0x** | 83.3% |
| 03 | `03_pcm_44k1_stereo.wav` | **PCM_S16LE** | 44100 Hz | 2 ch (stereo) | 2067.26 KB | 1411.2 kbps | **1.09x** | 8.1% |
| 04 | `04_pcm_48k_stereo_reference.wav` | **PCM_S16LE** | 48000 Hz | 2 ch (stereo) | 2250.08 KB | 1536.0 kbps | **1.0x** | 0.0% |
| 05 | `05_g711_mulaw_8k_mono.wav` | **PCM_MULAW** | 8000 Hz | 1 ch (mono) | 93.84 KB | 64.0 kbps | **23.98x** | 95.8% |
| 06 | `06_g711_alaw_8k_mono.wav` | **PCM_ALAW** | 8000 Hz | 1 ch (mono) | 93.84 KB | 64.0 kbps | **23.98x** | 95.8% |
| 07 | `07_opus_12k_mono.ogg` | **OPUS** | 48000 Hz | 1 ch (mono) | 19.63 KB | 13.4 kbps | **114.63x** | 99.1% |
| 08 | `08_opus_16k_mono.ogg` | **OPUS** | 48000 Hz | 1 ch (mono) | 27.75 KB | 18.9 kbps | **81.08x** | 98.8% |
| 09 | `09_opus_24k_mono.ogg` | **OPUS** | 48000 Hz | 1 ch (mono) | 71.11 KB | 48.5 kbps | **31.64x** | 96.8% |
| 10 | `10_opus_32k_mono.ogg` | **OPUS** | 48000 Hz | 1 ch (mono) | 85.2 KB | 58.1 kbps | **26.41x** | 96.2% |
| 11 | `11_opus_64k_stereo.ogg` | **OPUS** | 48000 Hz | 2 ch (stereo) | 153.72 KB | 104.9 kbps | **14.64x** | 93.2% |
| 12 | `12_opus_128k_stereo.ogg` | **OPUS** | 48000 Hz | 2 ch (stereo) | 237.46 KB | 162.0 kbps | **9.48x** | 89.4% |
| 13 | `13_aac_32k_mono.m4a` | **AAC** | 44100 Hz | 1 ch (mono) | 50.01 KB | 32.2 kbps | **44.99x** | 97.8% |
| 14 | `14_aac_64k_mono.m4a` | **AAC** | 48000 Hz | 1 ch (mono) | 97.37 KB | 64.3 kbps | **23.11x** | 95.7% |
| 15 | `15_aac_96k_stereo.m4a` | **AAC** | 48000 Hz | 2 ch (stereo) | 144.25 KB | 96.3 kbps | **15.6x** | 93.6% |
| 16 | `16_aac_128k_stereo.m4a` | **AAC** | 48000 Hz | 2 ch (stereo) | 191.02 KB | 128.1 kbps | **11.78x** | 91.5% |
| 17 | `17_mp3_64k_mono.mp3` | **MP3** | 44100 Hz | 1 ch (mono) | 94.33 KB | 64.0 kbps | **23.85x** | 95.8% |
| 18 | `18_mp3_128k_stereo.mp3` | **MP3** | 44100 Hz | 2 ch (stereo) | 188.61 KB | 128.0 kbps | **11.93x** | 91.6% |


### Analisis Ringkas Trade-Off:
1. **Baseline Telephony (G.711):** Menggunakan sampling 8 kHz mono menghasilkan bitrate konstan ~64 kbps tanpa algoritma psikoakustik kompleks. Efisien untuk chip legacy PSTN namun spektrum suara terpotong di bawah 3.4 kHz.
2. **Opus Adaptif (RFC 6716):** Pada 16 kbps mono, Opus menghemat bandwidth hingga 90%+ dibanding PCM uncompressed namun mempertahankan frekuensi audio lebih luas berkat hybrid mode (SILK + CELT).
3. **AAC (Advanced Audio Coding):** Sangat stabil untuk streaming konten broadcast/webinar pada rentang 64-128 kbps stereo.
