# Laporan Analisis Riset Primer — BEKAL (STATUS: `PENDING DATA`)

- **Tanggal Penyusunan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Status Pengumpulan Data Aktual:**
  - Survei Berbasis Skenario ([survey_data.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/survey_data.csv)): **`n = 0`** *(Target eksploratif: `100–150` responden)*
  - Wawancara Mendalam ([interview_notes_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/interview_notes_anonymized.csv)): **`n = 0`** *(Target eksploratif: `6–8` partisipan)*
- **Status Validasi Kebutuhan Pengguna:** **BELUM SELESAI**

> [!IMPORTANT]
> Sesuai standar integritas BEKAL, **tidak ada responden fiktif, tidak ada data sintetis, dan tidak ada estimasi angka survei/wawancara**. Bagian analisis kuantitatif dan kualitatif di bawah ini merupakan struktur siap-isi yang akan diaktifkan segera setelah data lapangan nyata dikumpulkan.

---

## 1. Kesiapan Instrumen Lapangan (Sudah Diverifikasi Prosedur)

Seluruh instrumen riset primer telah selesai disusun dan diselaraskan dengan hasil verifikasi prosedur resmi per `2026-12-22`:
1. **Kuesioner Survei:** [survey_questionnaire.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/survey_questionnaire.md) — mengukur profil minimal tanpa PII, pengalaman masalah lintas 6 kategori BEKAL, pencarian informasi (`RQ5`), serta pemisahan tegas 3 ukuran (*Perceived Understanding*, *Objective Understanding*, dan *Action Confidence*) pada 4 dimensi pemahaman.
2. **Bank Skenario Objektif Terverifikasi:** [scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx) — memuat `4` skenario (`SCEN-01` Penipuan transfer/IASC, `SCEN-02` KTP-el hilang & privasi Dukcapil, `SCEN-03` IGD JKN tanpa rujukan, `SCEN-04` PHK & upaya bipartit/Disnaker) dengan kunci jawaban yang merujuk langsung sumber resmi *(catatan: kunci `SCEN-04` menanyakan prinsip umum urutan bipartit→Disnaker dan tidak menguji rincian pasal `PP 6/2025` yang masih `NEEDS_EXPERT_REVIEW`)*.
3. **Panduan & Template Wawancara:** [interview_guide.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_guide.md) & [interview_notes_template.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_notes_template.md).
4. **Template Output Terstruktur:** [user_understanding_gap.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/user_understanding_gap.xlsx) (stempel `PENDING DATA`).

---

## 2. Rencana Analisis Setelah Data Nyata Terkumpul

Begitu tim mengisi `survey_data.csv` (`n = 100–150`) dan `interview_notes_anonymized.csv` (`n = 6–8`), jalankan ulang `07_scripts/clean_data.py`, `07_scripts/analyze_survey.py`, dan `07_scripts/generate_visualizations.py` untuk menghasilkan:
1. **Profil Sampel & Catatan Non-Representativitas:** Sebaran kelompok usia (`18–35` vs `36–55`), wilayah, pendidikan, dan kenyamanan layanan digital (*purposive/quota sampling* — bukan prevalensi nasional).
2. **Frekuensi Pengalaman Aktual (`Frequency` 1–5):** Mengganti status `PENDING SURVEY` pada kolom D [mvp_prioritization_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/mvp_prioritization_matrix.xlsx) sehingga formula Excel otomatis menghitung **Skor Penuh (+Frequency)** dan memperbarui **Visual 8 & 12**.
3. **Perbandingan Terpisah 3 Ukuran (`RQ3`):** *Perceived Understanding* (mean 1–5) vs *Objective Understanding* (% benar skenario) vs *Action Confidence* (mean 1–5) per dimensi, per kategori, dan per segmen usia — mengaktifkan **Visual 6 (`06_user_understanding_gap.png`)**.
4. **Sintesis Kualitatif Wawancara (`RQ5`):** Pola kanal pencarian informasi aktual, hambatan verifikasi sumber, respons pengguna terhadap *Freshness Badge*, serta validasi atau penolakan hipotesis fitur *Tanya BEKAL* (`R2D-06`) dan *Conditional Applicability Cards* (`R2D-07`).
