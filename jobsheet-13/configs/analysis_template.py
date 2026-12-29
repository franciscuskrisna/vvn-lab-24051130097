import sys
from pathlib import Path
import csv, statistics

# Menerima path file CSV sebagai argumen opsional agar skrip tidak lagi
# bergantung pada direktori kerja saat dijalankan (sebelumnya selalu membaca
# 'rtcstats.csv' relatif terhadap cwd, sehingga gagal bila dijalankan dari
# luar folder jobsheet-13). Contoh pemakaian:
#   python3 13-observability/analysis_template.py jobsheet-13/rtcstats.csv
# atau tanpa argumen (default 'rtcstats.csv' di direktori saat ini):
#   cd jobsheet-13 && python3 ../13-observability/analysis_template.py
p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('rtcstats.csv')

if not p.exists():
    raise SystemExit(
        f"File tidak ditemukan: {p}\n"
        "Jalankan dari dalam folder jobsheet (mis. 'cd jobsheet-13') sehingga "
        "'rtcstats.csv' berada di direktori saat ini, ATAU berikan path secara "
        "eksplisit sebagai argumen, mis.:\n"
        "  python3 13-observability/analysis_template.py jobsheet-13/rtcstats.csv"
    )

rows = list(csv.DictReader(p.open()))
for field in ['bitrate_bps', 'packets_lost', 'jitter_s', 'rtt_s', 'frames_per_second']:
    vals = [float(r[field]) for r in rows if r.get(field) not in ('', None)]
    print(field, {'n': len(vals), 'mean': statistics.fmean(vals) if vals else None,
                  'min': min(vals) if vals else None, 'max': max(vals) if vals else None})
