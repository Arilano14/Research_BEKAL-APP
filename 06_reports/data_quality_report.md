# Laporan Pemeriksaan Kualitas Data (Phase 3 — Data Quality Assurance)

- **Tanggal Audit QA:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Status Kelayakan Analisis (Batch Sumber Publik):** **LOLOS QA DENGAN CATATAN BATASAN & GAP TERDOKUMENTASI**
- **Berkas Pendukung:**
  - [data_validation_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/data_validation_log.csv)
  - [data_dictionary.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/data_dictionary.xlsx)
  - [raw_manifest.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/raw_manifest.csv)

---

## 1. Ringkasan Eksekutif Validasi (12 Kriteria QA)

- **FACT (Data Mentah):** `24` artefak mentah resmi (PDF & HTML) berhasil dikumpulkan ke `02_raw_data/` dengan `0` kegagalan pada batch prioritas publik, seluruhnya ber-checksum SHA-256 dan bertanda waktu akses `2026-12-22`.
- **FACT (Data Statistik Terproses):** `53` indikator statistik resmi (OJK APPK, Satgas PASTI, IASC, Kemendag PKTN, Kemenhub LKIP 2025, BPS Statistik Telekomunikasi 2024–2025) lolos verifikasi verbatim langsung terhadap file PDF/HTML mentah dan lulus **5 dari 5 uji konsistensi aritmetika**.
- **FACT (Data Prosedur Terproses):** `19` langkah prosedural pada 9 skenario lintas 6 kategori BEKAL telah dicatat dengan 22 kolom wajib; `3` langkah ditandai **`NEEDS_EXPERT_REVIEW`** (prosedur PHK/JKP PP 6/2025 & kecelakaan Korlantas UU 22/2009) hingga naskah lengkap pasal diverifikasi.
- **OBSERVATION (Kekosongan Data yang Jujur):** `7` indikator resmi ditandai eksplisit tanpa angka fiktif (`NEEDS_MANUAL_DOWNLOAD_SPA` = 4, `NEEDS_ACCESS` = 2, `DATA_NOT_FOUND` = 1), dan 4 template dataset (YouTube video/komentar manual & survei/wawancara primer) dibiarkan kosong (`0` baris).

## 2. Tabel Hasil 13 Pengujian Kualitas Data

| ID | Dataset | Pemeriksaan | Severity | Diperiksa | Temuan | Status | Ringkasan |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `QA-01` | `official_statistics.csv` | `01_missing_values` | **PASS** | 53 | 0 | `PASSED` | 0 missing values pada 53 baris statistik terverifikasi; 7 baris gap (NEEDS_MANUAL_DOWNLOAD_SPA / DATA_NOT_FOUND / NEEDS_ACCESS) sengaja dibiarkan kosong tanpa imputasi. |
| `QA-02` | `official_procedure_registry.csv` | `01_missing_values` | **PASS** | 19 | 0 | `PASSED` | Seluruh 19 baris prosedur memiliki kolom inti lengkap; biaya/estimasi waktu yang tidak diterbitkan sumber dicatat eksplisit 'Tidak dinyatakan pada sumber'. |
| `QA-03` | `all_processed_and_manifest` | `02_duplicate_rows` | **PASS** | 103 | 0 | `PASSED` | Duplikat stat_id=0, (issue_id,step)=0, doc_id=0. |
| `QA-04` | `official_statistics.csv + procedure_registry` | `03_date_format_consistency` | **PASS** | 79 | 0 | `PASSED` | Format ISO YYYY-MM-DD: bad retrieval_date=0, bad verified publication_date=0, bad last_verified_date=0. |
| `QA-05` | `official_statistics.csv` | `04_unit_consistency` | **INFO** | 53 | 0 | `PASSED` | Satuan terstandar dan terdokumentasi eksplisit (10 satuan unik): entitas, kejadian, laporan, layanan, miliar Rp, nomor telepon, pengaduan, persen, rekening, sengketa. Dilarang menggabungkan satuan berbeda dalam satu sumbu grafik. |
| `QA-06` | `official_statistics.csv + procedure_registry` | `05_data_types` | **PASS** | 72 | 0 | `PASSED` | Seluruh 53 angka statistik terverifikasi valid numerik (error=0); seluruh nomor langkah prosedur valid integer (error=0). |
| `QA-07` | `official_statistics.csv + procedure_registry` | `06_category_labels` | **PASS** | 79 | 0 | `PASSED` | Label kategori baku konsisten dengan config/categories.yaml (bad_stat=[], bad_proc=[]). |
| `QA-08` | `official_statistics.csv + procedure_registry` | `07_url_validity` | **PASS** | 79 | 0 | `PASSED` | Semua URL menggunakan skema https:// valid dan terverifikasi pada log akses (invalid_stat=0, invalid_proc=0). |
| `QA-09` | `official_statistics.csv` | `08_reporting_period_guardrail` | **WARNING** | 53 | 0 | `DOCUMENTED_GUARDRAIL` | Terdeteksi campuran periode: Tahun Penuh=26, Parsial 2026=18, Kumulatif Multi-Tahun=9. ATURAN KERAS: Dilarang membandingkan langsung data parsial 2026 (OJK/Kemendag) dengan tahun penuh 2025, dan dilarang membandingkan IKSS Kemenhub 2025 (%) dengan 2020-2024 (rasio). |
| `QA-10` | `official_statistics.csv` | `09_definition_completeness` | **PASS** | 53 | 0 | `PASSED` | Semua 53 baris statistik terverifikasi memiliki definisi cakupan eksplisit (>=30 karakter) termasuk peringatan pemisahan indikator (APPK != Satgas PASTI != IASC != korban unik). |
| `QA-11` | `03_processed_data/*` | `10_source_availability_and_gaps` | **WARNING** | 6 | 11 | `DOCUMENTED_GAPS` | Dataset terisi & terverifikasi: official_statistics (53 baris aktif + 7 baris gap), official_procedure_registry (19 langkah). Template kosong (0 baris, tanpa data dummy): {'youtube_videos.csv': 0, 'youtube_comments_anonymized.csv': 0, 'survey_data.csv': 0, 'interview_notes_anonymized.csv': 0}. |
| `QA-12` | `official_statistics.csv` | `11_extraction_arithmetic_crosscheck` | **PASS** | 5 | 0 | `PASSED` | 5 uji konsistensi aritmetika LULUS 100%: OJK APPK (110.345), Satgas PASTI (48.047), IASC (780.706), BPS Generasi (100,00%), Kemenhub rata-rata 4 moda (89,248%). Catatan QA sumber asli: narasi LKIP Kemenhub hal. 89 salah ketik '98,841' vs Tabel III.29/III.31 '89,248%' — kita memakai nilai tabel yang klop dengan rata-rata 4 moda. |
| `QA-13` | `02_raw_data/raw_manifest.csv` | `12_version_and_checksum_integrity` | **PASS** | 24 | 0 | `PASSED` | Seluruh 24 artefak mentah di raw_manifest.csv ada secara fisik, >0 bytes, bertanda SHA-256, dan memiliki retrieval timestamp 2026-12-22. |

---

## 3. Temuan Kualitas Kritis pada Dokumen Sumber Asli (Audit-Grade Findings)

1. **OBSERVATION — Inkonsistensi Internal Dokumen Asli LKIP Kemenhub 2025 (Hal. 89 vs Tabel III.29/III.31):**
   - Pada teks narasi halaman 89 tercantum realisasi `98,841`, namun **Tabel III.29 (hal. 87)**, **Gambar III.19 (hal. 88)**, dan **Tabel III.31 (hal. 89)** konsisten mencantumkan **`89,248%`**. Verifikasi aritmetika rata-rata 4 moda (`(57,927 + 99,993 + 100,000 + 99,073) / 4 = 89,24825%`) membuktikan nilai benar adalah **`89,248%`**. Narasi hal. 89 dicatat sebagai typo dokumen sumber asli.
2. **OBSERVATION — Perubahan Definisi IKSS Kemenhub 2025 vs 2020–2024:**
   - LKIP Kemenhub 2025 (hal. 88 & 111) secara eksplisit menyatakan bahwa indikator 2025 (**Tingkat Keselamatan Transportasi Nasional, %**) **tidak dapat dibandingkan langsung** dengan seri 2020–2024 (**Rasio Kejadian Kecelakaan per 1 Juta Keberangkatan**). Grafik Phase 5 wajib mematuhi larangan komparasi langsung ini.
3. **OBSERVATION — Perbedaan Tanggal Cutoff dalam Satu Dokumen OJK (`SP 247`):**
   - Dalam `SP 247/DKPU/OJK/XII/2026` (terbit 8 Des 2026), terdapat 4 tanggal cutoff berbeda: Penggantian kerugian PUJK s.d. **6 Nov 2026**, APPK layanan/pengaduan s.d. **16 Nov 2026**, indikasi pelanggaran s.d. **23 Nov 2026**, serta Satgas PASTI & LAPS SJK & IASC s.d. **30 Nov 2026**. Seluruh perbedaan cutoff tersebut telah dipisahkan pada kolom `data_coverage_period`.
4. **OBSERVATION — Umur Dokumen Panduan Layanan JKN-KIS BPJS (`2022-03-08`):**
   - File PDF resmi `bpjs_hak_kewajiban_peserta.pdf` yang terunduh dari `bpjs-kesehatan.go.id` memiliki metadata `creationDate = 2022-03-08`. Oleh sebab itu, seluruh prosedur BPJS terkait kelas rawat/tarif selisih (mis. poli eksekutif Rp400.000) ditandai `VERIFIED_WITH_NOTE` dan wajib disilangkan dengan **Perpres No. 59 Tahun 2024** (KRIS).
5. **OBSERVATION — Halaman SPA Kosong / AJAX Tanpa Tabel Statis:**
   - `eppid_polri_laka_2025.html` hanya memuat kerangka SPA (`Invalid Date` tanpa isi berita), `s4p4n.lapor.go.id/statistik/*` memuat grafik via AJAX JS tanpa tabel statis, dan `s.kemkes.go.id/profil2025` mengembalikan halaman HTML / timeout. Seluruhnya **tidak diekstrak secara paksa** dan ditandai jujur.

## 4. Rekomendasi Sebelum Masuk Phase 4 (Analysis)

- **RECOMMENDATION 1:** Batch sumber publik (OJK, Kemendag, Kemenhub LKIP 2025, BPS 2024–2025, Prosedur Dukcapil/BPJS/IASC/PKTN) **siap dianalisis** pada Phase 4 untuk Problem Landscape, Procedure Complexity, Evidence Triangulation, dan sebagian visualisasi resmi.
- **RECOMMENDATION 2:** Untuk melengkapi kategori **Pekerjaan** (`Satu Data Kemnaker XLSX`), **YouTube** (`@hanifproduktif` observasi manual), dan **User Understanding Gap** (`Survei/Wawancara BEKAL`), tim dapat meletakkan file/isian manual di folder target kapan saja—atau mengonfirmasi agar Phase 4–6 dijalankan terlebih dahulu berdasarkan bukti publik yang sudah terverifikasi sambil menandai grafik yang belum memiliki data primer/YouTube sebagai **`NOT AVAILABLE`** sesuai standar Master Prompt Section 9.