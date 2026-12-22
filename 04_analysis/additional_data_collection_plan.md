# Daftar Pengumpulan Data Tambahan yang Diperlukan Sebelum Proposal Final

- **Tanggal Penyusunan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Status Validasi Pengguna Saat Ini:** **BELUM SELESAI** (`survey n = 0`, `interview n = 0`, `youtube manual n = 0`).
- **Tujuan:** Melengkapi bukti yang masih berstatus `PENDING DATA`, `NEEDS_MANUAL_DOWNLOAD_SPA`, atau `NEEDS_EXPERT_REVIEW` sebelum klaim final diajukan ke juri kompetisi.

---

## Prioritas A — Riset Primer Pengguna BEKAL (WAJIB untuk Validasi Kebutuhan & Frequency MVP)

| Item | Target | Berkas Instrumen / Template Siap Pakai | Output yang Akan Diaktifkan |
| :--- | :--- | :--- | :--- |
| **1. Survei Berbasis Skenario** | `100–150` responden nyata (*purposive/quota sampling* usia `18–35` & `36–55`; non-representatif nasional; tanpa PII) | [survey_questionnaire.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/survey_questionnaire.md), [scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx), [survey_data.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/survey_data.csv) | Mengaktifkan `user_understanding_gap.xlsx`, kolom **Frequency** di `mvp_prioritization_matrix.xlsx`, dan **Visual 6 & 8**. |
| **2. Wawancara Mendalam** | `6–8` partisipan teranonimisasi (`INT-01` s.d. `INT-08`, durasi 30–45 menit) | [interview_guide.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_guide.md), [interview_notes_template.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_notes_template.md), [interview_notes_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/interview_notes_anonymized.csv) | Mengonfirmasi hambatan pencarian/verifikasi informasi (RQ5), kebutuhan fitur *Tanya BEKAL*, dan triangulasi kualitatif. |

## Prioritas B — Observasi Manual Terstruktur YouTube `@hanifproduktif` (Sumber A — Kelas C)

| Item | Target & Aturan Etika | Berkas Protokol & Template | Output yang Akan Diaktifkan |
| :--- | :--- | :--- | :--- |
| **3. Observasi Video & Komentar Manual** | Maksimal **12 video** dalam 12 bulan terakhir (idealnya 2/kategori bila tersedia; jangan paksakan kuota; verifikasi manual Shorts) & maksimal **20 komentar relevan/video** (15 terbaru relevan + maks 5 tambahan; total maks 240). **TANPA scraping otomatis & TANPA username/foto/PII.** | [MANUAL_OBSERVATION_PROTOCOL.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/youtube/MANUAL_OBSERVATION_PROTOCOL.md), [coding_framework.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/coding_framework.yaml), [youtube_videos.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_videos.csv), [youtube_comments_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_comments_anonymized.csv) | Mengaktifkan coding K1–K6, cross-tab Kategori × Kode, analisis pertanyaan tak terjawab, dan **Visual 3 & 4**. |

## Prioritas C — Unduhan Manual SPA & Audit Pasal `NEEDS_EXPERT_REVIEW`

| Item | Sumber & URL | Tindakan Konkret | Dampak pada Matriks |
| :--- | :--- | :--- | :--- |
| **4. Dataset XLSX Satu Data Kemnaker** | `satudata.kemnaker.go.id/data/kumpulan-data/4096` (Mediator Okt 2026), `3020`/`3893` (cek judul seri 2025!), `4115` (PHK JKP Jan–Nov 2026) | Unduh manual via browser ke `02_raw_data/kemnaker/` mengikuti [MANUAL_SPA_DOWNLOAD_GUIDE.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/kemnaker/MANUAL_SPA_DOWNLOAD_GUIDE.md), lalu jalankan `07_scripts/process_xlsx.py`. | Mengisi bukti statistik resmi Kelas A kategori **Pekerjaan** (`STAT-GAP-001/002`). |
| **5. Audit Naskah Lengkap 3 Langkah `NEEDS_EXPERT_REVIEW`** | `ISS-PEK-01` (2 langkah: UU 2/2004, PP 35/2021, **PP 6/2025**) & `ISS-TRN-01` (1 langkah: UU 22/2009 + prosedur LP/Jasa Raharja) | Unduh PDF naskah penuh PP 6/2025 & UU 2/2004 dari JDIH BPK serta dokumen resmi Jasa Raharja/Polri; lakukan review pakar hukum/ketenagakerjaan sebelum mengizinkan rilis panduan final. | Membuka kunci *Governance Gate* Tier 3 pada `mvp_prioritization_matrix.xlsx`. |
| **6. Unduhan Manual PDF BPJS Kesehatan & Kemenkes 2025** | Menu Informasi Publik SPA `bpjs-kesehatan.go.id` (Laporan 2025) & tombol *Unduh* `kemkes.go.id/id/profil-kesehatan-indonesia-2025` | Simpan PDF resmi ke `02_raw_data/bpjs_kemenkes/` dan verifikasi keselarasan Panduan BPJS 2022 terhadap Perpres 59/2024 (KRIS & tarif poli eksekutif). | Meningkatkan `TRI-04` (Kesehatan) dari `SUPPORTED BY ONE SOURCE` menjadi `SUPPORTED BY MULTIPLE SOURCES`. |
