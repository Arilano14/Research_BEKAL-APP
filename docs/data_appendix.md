# Data Appendix — Inventaris Dataset dan Panduan Membaca Berkas

Lampiran ini memetakan seluruh dataset olahan, matriks analisis, instrumen riset, dan log audit yang dipublikasikan dalam repository BEKAL Research (cutoff verifikasi: `2026-12-22`). Ringkasan navigasi folder data tersedia di [data/README.md](../data/README.md) dan definisi rinci tiap kolom tersedia di [data/data_dictionary.md](../data/data_dictionary.md).

---

## 1. Inventaris Dataset Publik

| Berkas | Format | Unit Analisis & Volume | Periode / Cakupan | Status Kelengkapan |
| :--- | :---: | :--- | :--- | :--- |
| [data/processed/official_statistics.csv](../data/processed/official_statistics.csv) | CSV | `60` baris (`52` `VERIFIED`, `1` `VERIFIED_WITH_NOTE`, `7` penanda gap kosong) | Tahun penuh `2024–2025`, Parsial `2026`, Kumulatif `2024–2026` | Siap pakai (tanpa imputasi pada 7 gap) |
| [data/processed/official_procedure_registry.csv](../data/processed/official_procedure_registry.csv) | CSV | `19` langkah prosedural pada `9` skenario lintas 6 kategori (`22` kolom) | Berlaku per `2026-12-22` (silang regulasi `1999–2025`) | `16` terverifikasi (5 dengan catatan), `3` `NEEDS_EXPERT_REVIEW` |
| [data/source_register.csv](../data/source_register.csv) | CSV | `16` entri sumber utama (`15` kolom metadata, URL, SHA-256, izin publikasi) | Audit `2026-12-22` | Lengkap |
| [data/analysis/problem_landscape_matrix.xlsx](../data/analysis/problem_landscape_matrix.xlsx) | XLSX | 2 sheet: 6 kategori BEKAL + 6 indikator konteks digital BPS | Cutoff `2026-12-22` | Siap pakai |
| [data/analysis/evidence_triangulation_matrix.xlsx](../data/analysis/evidence_triangulation_matrix.xlsx) | XLSX | 10 isu/klaim (`TRI-01..10`) × 5 pilar bukti | Cutoff `2026-12-22` | Siap pakai (pilar YouTube & primer bertanda `PENDING`) |
| [data/analysis/procedure_complexity_matrix.xlsx](../data/analysis/procedure_complexity_matrix.xlsx) | XLSX | 2 sheet: nilai asli 7 dimensi struktural + daftar 3 langkah `NEEDS_EXPERT_REVIEW` | Cutoff `2026-12-22` | Siap pakai (tanpa skor komposit tak terkalibrasi) |
| [data/analysis/mvp_prioritization_matrix.xlsx](../data/analysis/mvp_prioritization_matrix.xlsx) | XLSX | 2 sheet: matriks prioritas kualitatif multi-kriteria + catatan audit penghapusan skor numerik | Provisional per `2026-12-22` | Provisional (*Frequency* menunggu survei `n = 0`) |
| [data/analysis/research_to_design_traceability.xlsx](../data/analysis/research_to_design_traceability.xlsx) | XLSX | 7 jalur ketertelusuran (`R2D-01..07`) | Cutoff `2026-12-22` | Siap pakai (metrik produk menunggu uji primer) |

---

## 2. Instrumen Siap Lapangan & Log Audit

- **Instrumen Riset (`data/instruments/`):**
  - [survey_questionnaire.md](../data/instruments/survey_questionnaire.md) & [scenario_assessment.xlsx](../data/instruments/scenario_assessment.xlsx) — kuesioner survei eksploratif dan bank 4 skenario terverifikasi.
  - [interview_guide.md](../data/instruments/interview_guide.md) & [interview_notes_template.md](../data/instruments/interview_notes_template.md) — panduan dan format pencatatan wawancara mendalam tanpa PII.
  - [youtube_observation_protocol.md](../data/instruments/youtube_observation_protocol.md) — protokol observasi manual `@hanifproduktif` (tanpa scraping, tanpa username/PII).
  - [kemnaker_spa_download_guide.md](../data/instruments/kemnaker_spa_download_guide.md) — panduan unduhan manual file XLSX Satu Data Kemnaker dan PDF Laporan BPJS 2025.
- **Log Audit (`logs/`):**
  - [retrieval_log.csv](../logs/retrieval_log.csv) — jejak pengujian HTTP, `robots.txt`, dan pengumpulan dokumen resmi.
  - [extraction_log.csv](../logs/extraction_log.csv) — riwayat ekstraksi terstruktur dan jumlah verifikasi token.
  - [data_validation_log.csv](../logs/data_validation_log.csv) — hasil terbaru eksekusi `scripts/data_processing/validate_data.py`.
  - [error_log.csv](../logs/error_log.csv) — dokumentasi kegagalan akses teknis (`SSLError`, timeout, login gate, SPA kosong).

---

## 3. Kebijakan Penyimpanan Data Mentah Pihak Ketiga

Sebanyak 24 arsip mentah resmi pihak ketiga (`~54 MB`, antara lain PDF *Statistik Telekomunikasi Indonesia 2024–2025* milik BPS, *LKIP 2025* milik Kemenhub, *Panduan JKN-KIS* milik BPJS Kesehatan, serta siaran pers PDF/HTML OJK dan Kemendag) **tetap disimpan utuh secara lokal** di folder `internal_raw_data/` (tidak diunggah ke tree publik GitHub) guna menghormati hak cipta dokumen lembaga dan menjaga ukuran repository tetap ringkas. Setiap angka yang digunakan dapat diverifikasi mandiri melalui tautan resmi dan checksum SHA-256 pada [data/source_register.csv](../data/source_register.csv).

---

## 4. Cara Membaca Berkas dengan Benar

1. **Periksa kolom `is_partial_year` dan `data_coverage_period`** pada `official_statistics.csv` sebelum membandingkan dua angka. Jangan menjumlahkan atau membandingkan data parsial 2026 dengan tahun penuh 2025.
2. **Periksa kolom `verification_status`** pada `official_procedure_registry.csv`. Abaikan baris `NEEDS_EXPERT_REVIEW` sebagai panduan final sampai audit pasal selesai.
3. **Periksa kolom `denominator_or_base`** sebelum menafsirkan persentase — khususnya rasio pengembalian dana IASC (`22,18%`) yang menggunakan *dana terblokir* sebagai penyebut, bukan total kerugian korban.
