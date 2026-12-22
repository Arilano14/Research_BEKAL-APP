# Metodologi Penelitian — BEKAL Research

Dokumen ini menjelaskan desain riset, klasifikasi validitas sumber, metode pengumpulan dan validasi data, kerangka pengkodean, serta alasan perubahan metode prioritas MVP.

---

## 1. Desain Penelitian dan Pertanyaan Riset

Penelitian BEKAL menerapkan desain **metode campuran berpagar (*audit-first mixed-methods*)** untuk menjawab delapan pertanyaan penelitian (`RQ1–RQ8`):

1. **RQ1 (*Problem Landscape*):** Masalah sehari-hari apa yang muncul pada enam kategori BEKAL?
2. **RQ2 (*Problem Evidence*):** Apakah masalah tersebut tercatat pada laporan lembaga resmi atau dialami calon pengguna?
3. **RQ3 (*User Understanding Gap*):** Sejauh mana pengguna memahami situasi, hak, prosedur, dan verifikasi sumber? *(Menunggu survei primer)*
4. **RQ4 (*Procedural Complexity*):** Bagian mana dari prosedur resmi yang menciptakan beban bagi warga?
5. **RQ5 (*Information Seeking*):** Dari mana pengguna mencari informasi dan apa hambatannya? *(Menunggu wawancara & observasi YouTube)*
6. **RQ6 (*Product Opportunity*):** Skenario mana yang layak diprioritaskan untuk MVP BEKAL?
7. **RQ7 (*Design Implication*):** Fitur dan struktur panduan apa yang diturunkan secara langsung dari bukti?
8. **RQ8 (*Content Governance*):** Bagaimana BEKAL menjaga akurasi, relevansi, dan keberlakuan panduan?

---

## 2. Klasifikasi Sumber dan Aturan Kebaruan Data

### Kelas Validitas Sumber (Tidak Dicampur)
- **Kelas A (*Primary official source*):** Peraturan perundang-undangan (`UU`, `PP`, `Perpres`, `POJK`), survei probabilitas nasional BPS (`Susenas 2024–2025`), dan halaman/panduan prosedur resmi lembaga berwenang (`Dukcapil`, `BPJS Kesehatan`, `IASC`, `Ditjen PKTN`).
- **Kelas B (*Official secondary source*):** Siaran pers resmi dan laporan kinerja lembaga (`OJK SP 247`, `OJK SP 22`, `Kemendag SP 17 Des 2026`, `LKIP Kemenhub 2025`).
- **Kelas C (*Exploratory social source*):** Konten kreator dan komentar publik (`YouTube @hanifproduktif`) untuk eksplorasi tema dan bahasa pertanyaan; bukan otoritas hukum dan bukan prevalensi nasional.
- **Kelas D (*Primary research*):** Survei berbasis skenario dan wawancara mendalam yang dikumpulkan langsung oleh tim BEKAL.
- **Kelas E (*Supporting source*):** Sumber konteks tambahan, bukan bukti utama.

### Pemisahan Tiga Tanggal
Setiap indikator dan dokumen mencatat secara terpisah **tanggal publikasi**, **periode cakupan data**, dan **tanggal pengambilan (`2026-12-22`)**. Data parsial tahun berjalan 2026 tidak dibandingkan langsung dengan tahun penuh 2025.

![Lini Masa Kebaruan Sumber](../assets/figures/source-freshness.png)

---

## 3. Pengumpulan Data, Kepatuhan, dan Validasi Kualitas

1. **Audit Sebelum Pengumpulan:** Seluruh 11 sumber target diuji langsung melalui HTTP/HTTPS, pemeriksaan `robots.txt`, status SSL, dan gerbang login sebelum pengunduhan (`logs/retrieval_log.csv` & `logs/error_log.csv`).
2. **Kepatuhan Akses:**
   - Domain `www.kemendag.go.id` memiliki aturan `Disallow: /*.pdf$` pada `robots.txt`, sehingga hanya halaman HTML siaran pers resmi yang diarsipkan.
   - Kegagalan SSL (`korlantas.polri.go.id`, `menpan.go.id`) dan gerbang login (`irsms.korlantas.polri.go.id`) tidak dilewati (*no bypass*).
   - Portal React/Angular SPA (Satu Data Kemnaker, Laporan BPJS 2025) tidak di-scrape paksa; tim menyediakan panduan unduhan manual pada [data/instruments/kemnaker_spa_download_guide.md](../data/instruments/kemnaker_spa_download_guide.md).
3. **Ekstraksi Verbatim dan Pemeriksaan Kualitas (`scripts/data_processing/validate_data.py`):**
   - Seluruh angka pada `data/processed/official_statistics.csv` diverifikasi langsung terhadap teks PDF/HTML lokal (tersimpan di `internal_raw_data/` dengan checksum SHA-256).
   - Lima uji silang aritmetika dijalankan otomatis: penjumlahan 5 sektor OJK APPK (`110.345`), 3 kategori Satgas PASTI (`48.047`), 2 kanal laporan IASC (`780.706`), proporsi 5 generasi BPS (`100,00%`), serta rata-rata 4 moda LKIP Kemenhub (`89,248%`).
   - Indikator yang datanya tidak tersedia (`7` baris) sengaja dibiarkan kosong tanpa imputasi.

---

## 4. Kerangka Pengkodean Eksplorasi & Desain Riset Primer (Tahap Berikutnya)

- **Observasi Manual YouTube `@hanifproduktif`:** Mengikuti [data/instruments/youtube_observation_protocol.md](../data/instruments/youtube_observation_protocol.md) dan [config/coding_framework.yaml](../config/coding_framework.yaml). Target maksimal 12 video (12 bulan terakhir, verifikasi manual Shorts) dan maksimal 20 komentar relevan per video (`15` terbaru relevan + maks `5` tambahan guna menghindari bias komentar teratas) tanpa menyimpan username, foto profil, atau PII. Komentar dikodekan dengan `K1–K6` (*Awareness, Procedural, Applicability, Recovery/action, Verification, Trust/barrier*) pasca uji pilot pada 2–3 video.
- **Survei dan Wawancara Primer:** Menggunakan *purposive/quota sampling* pada segmen operasional `18–35` dan `36–55` tahun (`n = 100–150` survei; `n = 6–8` wawancara). Hasil sampel non-probabilitas ini tidak akan digeneralisasi sebagai populasi nasional. Instrumen memisahkan tiga ukuran berbeda: *Perceived Understanding* (Likert 1–5), *Objective Understanding* (% benar pada 4 skenario terverifikasi), dan *Action Confidence* (Likert 1–5).

---

## 5. Metode Analisis Prosedur dan Revisi Metode Prioritas MVP

1. **Audit Kompleksitas Prosedur:** Setiap skenario dievaluasi berdasarkan tujuh ukuran struktural asli (jumlah langkah tercatat, dokumen/bukti, instansi, kanal resmi, variasi wilayah, pengecualian, titik keputusan) dan profil risiko salah tindakan secara terpisah.
2. **Penghapusan Skor Komposit Numerik MVP (Hasil Audit Phase B):** Pada draf awal, tim sempat menggunakan skor berbobot `30/40/30` (`Difficulty`, `Risk`, `Evidence Strength`) yang menghasilkan angka seperti `4,58`, `3,94`, `3,58`, dan `3,68`. Setelah diaudit, angka komposit tersebut **dihapus dari publikasi** karena:
   - Dimensi inti *Frequency* pengalaman pengguna belum diukur (`n = 0`) dan dilarang diganti dengan views YouTube atau volume pengaduan resmi.
   - Bobot setara/tetap dan nilai *Evidence Strength* belum memiliki kalibrasi empiris.
   - Skor numerik menciptakan kesan presisi semu dan sempat bertentangan dengan keputusan keragaman kategori antara `ISS-UANG-02` (`3,68`) dan `ISS-KON-01` (`3,58`).
   - Matriks kualitatif multi-kriteria dengan **Governance Gate** (otomatis menunda skenario `NEEDS_EXPERT_REVIEW`) dinilai jauh lebih transparan dan dapat dipertanggungjawabkan.

---

## 6. Reproduksibilitas dan Batasannya

Dari direktori root repository (setelah mengaktifkan virtual environment Python `>= 3.10`):

```bash
pip install -r requirements.txt
python scripts/data_processing/validate_data.py
python scripts/analysis/build_analysis_matrices.py
python scripts/visualization/generate_figures.py
```

**Batasan reproduksi penuh:** Skrip di atas mereproduksi seluruh validasi, matriks Excel (`data/analysis/`), dan 7 grafik (`assets/figures/`) langsung dari dataset olahan publik (`data/processed/`). Pengulangan unduhan dokumen mentah pihak ketiga (`~54 MB` PDF/HTML) memerlukan akses internet ke URL resmi pada `data/source_register.csv` serta unduhan manual untuk portal SPA (Kemnaker, Laporan BPJS 2025, Profil Kesehatan Kemenkes 2025).
