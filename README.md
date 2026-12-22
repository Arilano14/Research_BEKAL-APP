# BEKAL Research & Data Intelligence

Sistem riset data berbasis bukti, objektif, dan dapat diaudit untuk pengembangan produk digital **BEKAL** (*Everyday Situational Action Guide* — `#life-hack hidupnya orang WNI`).

## Status Eksekusi Saat Ini

- **Tanggal cutoff audit:** 22 Desember 2026 (`2026-12-22`)
- **Fase aktif:** `PHASE 1 — SOURCE AUDIT` (audit ketersediaan, legalitas akses, format, kebaruan, dan validitas sumber sebelum pengumpulan data mentah).
- **Fase berikutnya (menunggu checkpoint & persetujuan):** `PHASE 2 — DATA COLLECTION` → `PHASE 3 — DATA QUALITY` → `PHASE 4 — ANALYSIS` → `PHASE 5 — VISUALIZATION` → `PHASE 6 — REPORT`.

## Prinsip Integritas Data

1. Tidak mengarang angka, sumber, kutipan, responden, atau data dummy.
2. Memisahkan secara ketat kelas validitas sumber: **A** (Primary official), **B** (Official secondary), **C** (Exploratory social), **D** (Primary research), dan **E** (Supporting).
3. Mencatat tiga tanggal secara terpisah: *Publication date*, *Data coverage period*, dan *Retrieval date*.
4. Mematuhi kebijakan platform dan batas akses resmi (`robots.txt`, ToS, API resmi, login gate, tanpa bypass anti-bot/CAPTCHA).
5. Membedakan secara tegas label epistemik: `FACT`, `OBSERVATION`, `FINDING`, `INTERPRETATION`, `HYPOTHESIS`, dan `RECOMMENDATION`.

## Struktur Folder

```text
bekal_research/
├── README.md
├── requirements.txt
├── config/               # Konfigurasi sumber, 6 kategori, codebook K1-K6, & aturan riset
├── 01_source_audit/      # Hasil Phase 1: source_availability_audit.xlsx, summary.md, priority_matrix.png
├── 02_raw_data/          # Data mentah per sumber (diisi pada Phase 2)
├── 03_processed_data/    # Dataset bersih & terstruktur (diisi pada Phase 2-3)
├── 04_analysis/          # Matriks analisis terintegrasi (diisi pada Phase 4)
├── 05_visualizations/    # Grafik riset berbasis data aktual (diisi pada Phase 5)
├── 06_reports/           # Laporan final proposal & tata kelola konten (diisi pada Phase 6)
├── 07_scripts/           # Skrip Python reproducible per tahap
└── 08_logs/              # Log akses/retrieval, ekstraksi, validasi, dan error
```

## Cara Menjalankan Skrip Phase 1

```powershell
python .\07_scripts\source_audit.py
```
