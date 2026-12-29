# Jobsheet 16 - UAS Proyek Akhir VVN Terintegrasi

## Identitas
Krisna Aji - NIM 24051130097 - S1 Teknologi Informasi, FT UNY

## Tujuan
Mengintegrasikan hasil Jobsheet 01-15 menjadi proposal, runbook, dan
test plan sistem Voice and Video Network laboratorium yang dapat
didemokan dan dipertanggungjawabkan dengan evidence.

## Artefak utama
- proposal.md
- runbook.md
- test_plan.csv
- configs/validate_final_project.py
- evidence/validator-output.txt
- evidence/repository-inventory.txt
- report/analisis.md

## Reproduksi validasi
    cd jobsheet-16
    python3 configs/validate_final_project.py

Validator memeriksa keberadaan dan ukuran proposal, runbook, dan test
plan serta kelengkapan bagian runbook. Validator tidak membuktikan
kualitas demo media; bukti fungsi dirujuk dari evidence jobsheet
sebelumnya pada test_plan.csv.
