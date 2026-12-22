# Audit Visualisasi Data (Phase E)

Seluruh berkas PNG sebelum pembersihan (`10` gambar) maupun versi revisi final (`7` gambar pada `assets/figures/`) telah dibuka dan diperiksa secara visual terhadap keterbacaan teks, label sumbu, konsistensi warna, kelengkapan sumber/periode, serta risiko salah tafsir.

---

## 1. Evaluasi 10 Visualisasi Lama (Pra-Pembersihan)

| Berkas Lama | Resolusi & Ukuran | Evaluasi Visual & Metodologis | Keputusan |
| :--- | :--- | :--- | :--- |
| `01_source_audit/source_priority_matrix.png` | `2400×1500` (`567 KB`) | Visual internal Phase 1 menggunakan skor aksesibilitas internal 1–5; tidak diperlukan pada repository publik setelah ada `data/source_register.csv`. | **ARCHIVE** *(tersimpan di tag `backup/pre-cleanup-v1`)* |
| `05_visualizations/01_source_coverage.png` | `3240×1824` (`443 KB`) | Terbaca baik, namun tumpang tindih peran dengan `02_problem_landscape.png`. | **REVISE** *(digabung ke `assets/figures/problem-landscape.png`)* |
| `05_visualizations/02_problem_landscape.png` | `2928×1536` (`287 KB`) | Jelas dan jujur bukan prevalensi nasional, lebih efektif jika dipadukan langsung dengan matriks cakupan sumber. | **REVISE** *(digabung ke `assets/figures/problem-landscape.png`)* |
| `05_visualizations/05_official_complaints.png` | `3960×2352` (`604 KB`) | Enam panel terpisah sudah rapi, namun Panel C perlu penegasan eksplisit bahwa `22,18%` adalah rasio terhadap dana diblokir, bukan total kerugian korban. | **REVISE** → `assets/figures/official-evidence-overview.png` |
| `05_visualizations/07_procedure_complexity.png` | `3648×1728` (`381 KB`) | Heatmap nilai asli sangat kuat, tetapi panel kanan masih memuat skor komposit numerik tak terkalibrasi. | **REVISE** → `assets/figures/procedure-complexity.png` |
| `05_visualizations/08_mvp_prioritization.png` | `3072×1824` (`456 KB`) | Bubble chart memakai angka *Evidence Strength* dan skor *Difficulty* tak terkalibrasi sebagai sumbu; dihapus sesuai audit Phase B. | **REMOVE** *(digantikan matriks kualitatif `mvp-prioritization.png`)* |
| `05_visualizations/09_evidence_triangulation.png` | `3360×1967` (`405 KB`) | Sangat terbaca, kontras warna jelas, memisahkan status `HYPOTHESIS` dan `CONTRADICTED`. | **KEEP_AND_EMBED** → `assets/figures/evidence-triangulation.png` |
| `05_visualizations/10_research_to_design.png` | `3960×2208` (`719 KB`) | Diagram alur rapi, tetapi terlalu lebar/padat untuk README dan teks IASC pada `R2D-01` perlu penyesuaian penyebut. | **REVISE & KEEP_IN_REPORT** → `assets/figures/research-to-design.png` |
| `05_visualizations/11_source_freshness.png` | `3408×1824` (`397 KB`) | Jelas menunjukkan pemisahan periode data, publikasi, dan cutoff; paling relevan mendukung `docs/methodology.md`. | **KEEP_IN_REPORT** → `assets/figures/source-freshness.png` |
| `05_visualizations/12_mvp_selection.png` | `3840×1824` (`434 KB`) | Memuat skor komposit numerik (`4,58`, `3,94`, `3,58`, `3,68`) yang dicabut pada audit Phase B. | **REMOVE** *(digantikan matriks kualitatif `mvp-prioritization.png`)* |

---

## 2. Daftar 7 Visualisasi Final (`assets/figures/`)

Seluruh visualisasi final dihasilkan secara reproducible oleh [scripts/visualization/generate_figures.py](../scripts/visualization/generate_figures.py) dan telah diperiksa visual secara langsung (0 label terpotong, 0 tumpuk).

| Berkas Final | Resolusi & Ukuran | Jenis Grafik | Sumber Data | Periode | Penempatan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `assets/figures/problem-landscape.png` | `3256×1496` (`336,4 KB`) | Matriks cakupan + horizontal stacked bar (2 panel) | `source_register.csv`, `official_procedure_registry.csv` | Cutoff `2026-12-22` | **KEEP_AND_EMBED (README & Laporan)** |
| `assets/figures/official-evidence-overview.png` | `3564×2112` (`541,8 KB`) | Multi-panel horizontal bar (6 panel terpisah) | `official_statistics.csv` | Parsial 2026, Penuh 2025, Kumulatif 2024–2026 | **KEEP_AND_EMBED (README & Laporan)** |
| `assets/figures/procedure-complexity.png` | `3388×1584` (`401,5 KB`) | Heatmap nilai mentah 7 dimensi + strip risiko & gate | `procedure_complexity_matrix.xlsx` | Cutoff `2026-12-22` | **KEEP_AND_EMBED (README & Laporan)** |
| `assets/figures/evidence-triangulation.png` | `3080×1760` (`357,4 KB`) | Matriks triangulasi 10 isu × 5 pilar | `evidence_triangulation_matrix.xlsx` | Cutoff `2026-12-22` | **KEEP_AND_EMBED (README & Laporan)** |
| `assets/figures/mvp-prioritization.png` | `3388×1738` (`561,0 KB`) | Matriks prioritas kualitatif multi-kriteria (tanpa skor semu) | `mvp_prioritization_matrix.xlsx` | Provisional `2026-12-22` | **KEEP_AND_EMBED (README & Laporan)** |
| `assets/figures/research-to-design.png` | `3520×1980` (`677,5 KB`) | Diagram alur ketertelusuran `R2D-01..07` | `research_to_design_traceability.xlsx` | Cutoff `2026-12-22` | **KEEP_IN_REPORT (`docs/research_report.md`)** |
| `assets/figures/source-freshness.png` | `3168×1628` (`329,9 KB`) | Lini masa periode cakupan, publikasi, & cutoff | `source_register.csv`, `official_statistics.csv` | `2022–2026` | **KEEP_IN_REPORT (`docs/methodology.md`)** |

**Visualisasi yang sengaja tidak dibuat (`PENDING DATA`):** Grafik *User Understanding Gap* (`survei n = 0`), *YouTube Theme Distribution* (`K1–K6`, `komentar n = 0`), dan *Category × Theme Heatmap* tidak dibuat dalam bentuk placeholder atau data dummy.
