# Indeks Visualisasi Data BEKAL — Phase 5

- **Tanggal Pembuatan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Prinsip Ketat:** Setiap grafik menjawab satu pertanyaan penelitian, menampilkan satuan/periode/denominator dan sumber di bawah grafik, serta **TIDAK membuat grafik dummy** untuk data yang belum terkumpul (`YouTube n = 0`, `Survei n = 0`, `Kemnaker XLSX = PENDING SPA`).

| No | Visual | Berkas | Status Phase 5 | Basis Data & Catatan Kepatuhan |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Source Coverage Matrix | `01_source_coverage.png` | **GENERATED** | 6 kategori BEKAL × 5 pilar sumber (`source_availability_audit.xlsx`, `official_statistics.csv`, `official_procedure_registry.csv`). |
| 2 | Problem Landscape | `02_problem_landscape.png` | **GENERATED** | Cakupan sampel audit `19` langkah (`9` skenario) lintas 6 kategori — diberi label tegas *bukan prevalensi nasional*. |
| 3 | YouTube Comment Theme Distribution (`K1–K6`) | `03_youtube_theme_distribution.png` | **PENDING DATA (n = 0 — TIDAK dibuat grafik dummy)** | Menunggu observasi manual terstruktur `@hanifproduktif` ke `youtube_comments_anonymized.csv`. |
| 4 | Category × Theme Heatmap (`6 Kategori × K1–K6`) | `04_category_theme_heatmap.png` | **PENDING DATA (n = 0 — TIDAK dibuat grafik dummy)** | Menunggu observasi manual terstruktur `@hanifproduktif` ke `youtube_comments_anonymized.csv`. |
| 5 | Official Statistics Overview (6 Panel Terpisah) | `05_official_complaints.png` | **GENERATED** | OJK APPK, Satgas PASTI, IASC, Kemendag PKTN, Kemenhub LKIP 2025, & BPS 2025 dipisah per definisi, kelas validitas, & periode. Kemnaker XLSX, BPJS/Kemenkes 2025, & Dukcapil dicatat sebagai gap eksplisit. |
| 6 | User Understanding Gap (`Perceived vs Objective vs Confidence`) | `06_user_understanding_gap.png` | **PENDING DATA (n = 0 — TIDAK dibuat grafik dummy)** | Menunggu data aktual survei berbasis skenario (`n = 100–150`) di `survey_data.csv`. |
| 7 | Procedure Complexity Matrix | `07_procedure_complexity.png` | **GENERATED** | Menampilkan nilai mentah 7 variabel struktural sebelum skor gabungan internal (1–5) + Risiko terpisah + penandaan `NEEDS_EXPERT_REVIEW`. |
| 8 | Problem Prioritization Matrix (Provisional) | `08_mvp_prioritization.png` | **GENERATED (PROVISIONAL)** | Memetakan `Evidence Strength × Difficulty` (bubble = `Risk 3–5`) dengan banner eksplisit bahwa `Frequency` masih `PENDING SURVEY` (bukan proksi views/pengaduan). |
| 9 | Evidence Triangulation Map | `09_evidence_triangulation.png` | **GENERATED** | 10 isu (`TRI-01..10`) × 5 pilar sumber + status triangulasi jujur (`MULTIPLE`, `ONE SOURCE`, `INSUFFICIENT`, `HYPOTHESIS`, `CONTRADICTED`). |
| 10 | Research-to-Design Traceability Flow | `10_research_to_design.png` | **GENERATED** | Flowchart `R2D-01..07` dari Bukti → Kebutuhan → Design Req → Fitur → Metrik → Status Validasi (garis putus-putus untuk hipotesis). |
| 11 | Source Freshness Timeline | `11_source_freshness.png` | **GENERATED** | Memisahkan periode cakupan data, tanggal publikasi, & tanggal cutoff (`2026-12-22`), menyorot parsial 2026 vs tahun penuh 2025 vs PDF BPJS 2022. |
| 12 | MVP Selection Ranking & Scorecard | `12_mvp_selection.png` | **GENERATED (PROVISIONAL)** | Ranking skor provisional + scorecard 6 kriteria + *Governance Gate* (`0,00` untuk `NEEDS_EXPERT_REVIEW`). |
