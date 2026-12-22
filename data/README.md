# Panduan Folder Data — BEKAL Research

Folder ini memisahkan dataset resmi yang telah diverifikasi, matriks analisis, instrumen pengumpulan data lapangan, serta register sumber.

## Isi Direktori

- **`processed/`** — Dataset publik terverifikasi hasil ekstraksi verbatim:
  - [official_statistics.csv](processed/official_statistics.csv) (`60` baris: `53` indikator aktif + `7` penanda gap tanpa imputasi).
  - [official_procedure_registry.csv](processed/official_procedure_registry.csv) (`19` langkah prosedural pada `9` skenario lintas 6 kategori BEKAL).
- **`analysis/`** — Lima workbook analisis terintegrasi (`.xlsx`) yang dibangun langsung oleh [scripts/analysis/build_analysis_matrices.py](../scripts/analysis/build_analysis_matrices.py).
- **`instruments/`** — Kuesioner survei, bank 4 skenario terverifikasi, panduan wawancara, protokol observasi manual YouTube, dan panduan unduhan manual portal SPA (Kemnaker & BPJS).
- **[source_register.csv](source_register.csv)** — Register `16` sumber utama beserta URL resmi, periode cakupan, tanggal publikasi, checksum SHA-256 arsip lokal, dan catatan izin publikasi.
- **[data_dictionary.md](data_dictionary.md)** — Definisi kolom, satuan, aturan nilai kosong, dan batasan interpretasi.

## Catatan Arsip Mentah Pihak Ketiga

Sebanyak `24` dokumen mentah pihak ketiga (`~54 MB` PDF/HTML milik BPS, OJK, Kemendag, Kemenhub, BPJS Kesehatan, Kemenkes, dan instansi terkait) disimpan secara lokal di `internal_raw_data/` (tidak diunggah ulang ke GitHub publik) demi kepatuhan hak cipta dokumen lembaga. Setiap angka pada `processed/` dapat diperiksa ulang langsung melalui tautan resmi pada [source_register.csv](source_register.csv).
