# Audit dan Restrukturisasi Repository

Dokumen ini meringkas hasil audit awal (Phase A), perbaikan substansi (Phase B), serta keputusan konsolidasi struktur repository `Research_BEKAL-APP` sebelum rilis publik sebagai lampiran proposal kompetisi UI/UX nasional.

---

## 1. Kondisi Awal Repository (Cutoff Audit: 22 Desember 2026)

- **Branch & Remote:** `main` → `https://github.com/Arilano14/Research_BEKAL-APP.git`
- **Commit Awal Sebelum Pembersihan:** `6e214b4` (*working tree* bersih)
- **Tag Backup Aman:** `backup/pre-cleanup-v1` (dibuat sebelum restrukturisasi tanpa mengubah riwayat Git)
- **Pemindaian Keamanan:** `0` kredensial, API key, token, atau berkas `.env` ditemukan baik di *working tree* maupun seluruh riwayat commit.

### Temuan Utama Audit Awal

1. **Beban Berkas Mentah Pihak Ketiga (`~54 MB`):** Folder `02_raw_data/` sebelumnya melacak 24 berkas PDF dan HTML milik instansi pemerintah (termasuk dua PDF BPS masing-masing `>20 MB` dan PDF Kemenhub `5,7 MB`). Berkas mentah pihak ketiga tersebut tidak perlu didistribusikan ulang pada repository publik GitHub karena pertimbangan hak cipta dan ukuran repository.
2. **Duplikasi Narasi dan Tautan Lokal:** Terdapat 13 dokumen Markdown yang saling mengulang konteks BEKAL dan memuat `79` tautan path absolut komputer lokal (skema URI berkas lokal) yang tidak berfungsi di GitHub.
3. **Skor Numerik MVP Tak Terkalibrasi:** Matriks prioritas sebelumnya menampilkan skor komposit numerik (`4,58`, `3,94`, `3,58`, `3,68`) meskipun variabel inti *Frequency* belum diukur (`n = 0`) dan bobot `30/40/30` belum terkalibrasi secara empiris. Skor numerik tersebut bahkan sempat berlawanan dengan penempatan tier antara `ISS-UANG-02` (`3,68`) dan `ISS-KON-01` (`3,58`).
4. **Berkas Kosong dan Sisa Fase:** Terdapat 4 CSV template berbaris nol (`youtube_videos.csv`, `youtube_comments_anonymized.csv`, `survey_data.csv`, `interview_notes_anonymized.csv`), 1 workbook placeholder kosong (`user_understanding_gap.xlsx`), 2 berkas `.gitkeep`, dan 1 cache `__pycache__/*.pyc`.
5. **Redundansi Visual:** Dari 10 PNG lama, beberapa grafik menyajikan topik yang tumpang tindih (`01_source_coverage.png` dan `02_problem_landscape.png`; `08_mvp_prioritization.png` dan `12_mvp_selection.png`) atau menampilkan skor komposit numerik yang telah dicabut.

---

## 2. Rencana & Realisasi Konsolidasi

| Tindakan | Objek | Keterangan |
| :--- | :--- | :--- |
| **Dipertahankan & Dipindahkan ke Jalur Publik** | `official_statistics.csv`, `official_procedure_registry.csv`, `config/` (`categories`, `coding_framework`, `research_config`), `logs/` (`retrieval`, `extraction`, `data_validation`, `error`), dan 6 instrumen siap lapangan (`data/instruments/`). | Seluruh tautan lokal diganti menjadi *relative path* valid. |
| **Diperbaiki Substansinya** | `procedure_complexity_matrix.xlsx`, `mvp_prioritization_matrix.xlsx`, `research_to_design_traceability.xlsx`, serta seluruh grafik final di `assets/figures/`. | Skor numerik tak terkalibrasi dihapus dan diganti matriks kualitatif multi-kriteria; penyebut rasio IASC (`22,18%`) dipertegas sebagai rasio terhadap dana diblokir, bukan total kerugian. |
| **Digabung (Konsolidasi Dokumen)** | `executive_summary.md`, `research_findings.md`, `proposal_evidence.md`, `primary_research_analysis.md`, `research_methodology.md`, `data_quality_report.md`, `data_limitations.md`, `content_governance.md`, `references_apa7.md`, `source_availability_summary.md`, `official_statistics_summary.md`, `additional_data_collection_plan.md`. | Dikonsolidasikan menjadi 5 dokumen utama di `docs/` (`research_report.md`, `methodology.md`, `data_appendix.md`, `limitations_and_governance.md`, `references.md`) ditambah `data/source_register.csv` dan `data/data_dictionary.md`. |
| **Diarsipkan Lokal (Gitignored)** | 24 berkas mentah PDF/HTML pihak ketiga + `raw_manifest.csv` + `source_availability_audit.xlsx`. | Tetap tersimpan utuh di `internal_raw_data/` pada penyimpanan lokal untuk audit tanpa didistribusikan ulang ke GitHub publik; seluruh metadata, URL resmi, dan checksum SHA-256 dicatat di `data/source_register.csv`. |
| **Dihapus dari Tree Publik** | 4 CSV kosong (0 baris), `user_understanding_gap.xlsx` (0 responden), `04_analysis/.gitkeep`, `05_visualizations/.gitkeep`, `config/sources.yaml` (digantikan `data/source_register.csv`), 10 PNG lama (digantikan 7 visual final), dan skrip terpecah di `07_scripts/` (digantikan 4 skrip bersih di `scripts/`). | Seluruh versi awal tetap tersimpan utuh pada riwayat Git dan tag `backup/pre-cleanup-v1`. |
