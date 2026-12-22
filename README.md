# BEKAL Research & Data Intelligence

Sistem riset data berbasis bukti, objektif, dan dapat diaudit untuk pengembangan produk digital **BEKAL** (*Everyday Situational Action Guide* — `#life-hack hidupnya orang WNI`).

## Status Eksekusi Saat Ini

- **Tanggal cutoff & verifikasi:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Fase selesai (Batch Sumber Publik Terverifikasi):**
  - ✅ **Phase 1 — Source Audit** (`01_source_audit/`: 20 entri sumber teraudit)
  - ✅ **Phase 2 — Data Collection** (`02_raw_data/`: 24 berkas mentah resmi ber-SHA-256; `03_processed_data/`: 53 statistik terverifikasi + 7 gap eksplisit; 19 langkah prosedur lintas 9 skenario)
  - ✅ **Phase 3 — Data Quality Assurance** (`06_reports/data_quality_report.md`: 13 uji QA & 5/5 cross-check aritmetika lulus)
  - ✅ **Phase 4 — Integrated Analysis** (`04_analysis/`: 6 workbook Excel + 3 ringkasan/rencana data tambahan)
  - ✅ **Phase 5 — Data Visualization** (`05_visualizations/`: 9 grafik PNG terverifikasi + 3 slot eksplisit `PENDING DATA` tanpa grafik dummy)
  - ✅ **Phase 6 — Final Reports & Governance** (`06_reports/`: 9 dokumen laporan siap-proposal, pemetaan 12 pertanyaan juri, tata kelola konten RQ8, & daftar pustaka APA 7)
- **Status Validasi Pengguna Primer:** **BELUM SELESAI** (`Survei n = 0`, `Wawancara n = 0`, `Observasi Manual YouTube n = 0`). Lihat rencana pelengkapan bukti pada `04_analysis/additional_data_collection_plan.md`.

## Prinsip Integritas Data

1. Tidak mengarang angka, sumber, kutipan, responden, atau data dummy.
2. Memisahkan secara ketat kelas validitas sumber: **A** (*Primary official*), **B** (*Official secondary*), **C** (*Exploratory social*), **D** (*Primary research*), dan **E** (*Supporting*).
3. Mencatat tiga tanggal secara terpisah: *Publication date*, *Data coverage period*, dan *Retrieval date*; data parsial 2026 tidak dibandingkan langsung dengan tahun penuh 2025.
4. Mematuhi kebijakan platform dan batas akses resmi (`robots.txt`, ToS, login gate, SSL valid, tanpa bypass anti-bot/CAPTCHA).
5. Membedakan secara tegas label epistemik: `FACT`, `OBSERVATION`, `FINDING`, `INTERPRETATION`, `HYPOTHESIS`, dan `RECOMMENDATION`.
6. Mengunci 3 langkah berstatus `NEEDS_EXPERT_REVIEW` (`ISS-PEK-01` langkah 1–2; `ISS-TRN-01` langkah 1) agar tidak dirilis sebagai panduan final sebelum audit pasal lengkap.

## Struktur Folder

```text
bekal_research/
├── README.md
├── requirements.txt
├── config/               # Konfigurasi sumber, 6 kategori baku, codebook K1-K6, & aturan riset
├── 01_source_audit/      # Phase 1: source_availability_audit.xlsx, summary.md, priority_matrix.png
├── 02_raw_data/          # Phase 2: 24 arsip mentah resmi + raw_manifest.csv + protokol manual/primer
├── 03_processed_data/    # Phase 2-3: official_statistics.csv, official_procedure_registry.csv, data_dictionary.xlsx, & template kosong
├── 04_analysis/          # Phase 4: 6 workbook matriks analisis terintegrasi & additional_data_collection_plan.md
├── 05_visualizations/    # Phase 5: 9 grafik PNG berbasis data aktual & VISUALIZATION_INDEX.md (3 slot PENDING DATA)
├── 06_reports/           # Phase 6: executive_summary, methodology, findings, limitations, proposal_evidence, content_governance, references_apa7, primary_research_analysis, & data_quality_report
├── 07_scripts/           # Skrip Python reproducible per fase (Phase 1 s.d. Phase 5)
└── 08_logs/              # Log akses/retrieval, ekstraksi, validasi QA, dan error
```

## Cara Menjalankan Pipeline Reproducible (Di Dalam Virtual Environment Proyek)

```powershell
# Aktivasi virtual environment lokal (tidak instal global)
.\.venv\Scripts\Activate.ps1

# Phase 1: Source Audit
python .\07_scripts\source_audit.py

# Phase 2-3: Ekstraksi Terverifikasi & QA (dari arsip lokal 02_raw_data/)
python .\07_scripts\extract_pdf_tables.py
python .\07_scripts\clean_data.py

# Phase 4: Analisis Terintegrasi
python .\07_scripts\analyze_statistics.py
python .\07_scripts\analyze_youtube.py
python .\07_scripts\analyze_survey.py
python .\07_scripts\analyze_procedures.py

# Phase 5: Visualisasi Berbasis Data Aktual
python .\07_scripts\generate_visualizations.py
```
