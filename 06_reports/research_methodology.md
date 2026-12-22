# Metodologi Penelitian — BEKAL Research & Data Intelligence

- **Tanggal Cutoff Riset (*Retrieval Date*):** 22 Desember 2026 (`2026-12-22`, WIB)
- **Konfigurasi Acuan:** [research_config.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/research_config.yaml), [categories.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/categories.yaml), [coding_framework.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/coding_framework.yaml), [sources.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/sources.yaml)

---

## 1. Desain Penelitian & Pertanyaan Penelitian (`RQ1–RQ8`)

Penelitian BEKAL menggunakan **desain riset metode campuran bertahap (*sequential audit-first mixed-methods design*)** yang terdiri atas enam fase berpagar (*gated phases*):

1. **Phase 1 — Source Audit:** Verifikasi ketersediaan, legalitas akses (`robots.txt`, login, SSL, API), periode cakupan, dan format seluruh 11 sumber target sebelum mengunduh data.
2. **Phase 2 — Data Collection:** Pengumpulan terkendali hanya dari sumber publik yang diizinkan, pemisahan ketat antara `02_raw_data/` (arsip mentah ber-SHA-256) dan `03_processed_data/` (ekstraksi terstruktur), serta penyusunan protokol & template kosong untuk data manual/primer.
3. **Phase 3 — Data Quality Assurance (QA):** Pemeriksaan 13 butir kualitas data (missing values, duplikasi, format tanggal ISO, satuan, tipe data, konsistensi kategori, validitas URL, periode pelaporan, definisi, ketersediaan, cross-check aritmetika, integritas checksum).
4. **Phase 4 — Integrated Analysis:** Analisis statistik resmi, pemetaan lanskap masalah 6 kategori, audit kompleksitas prosedural 19 langkah, triangulasi bukti, prioritisasi MVP provisional, dan ketertelusuran *Research-to-Design*.
5. **Phase 5 — Data Visualization:** Pembuatan visualisasi berbasis data terverifikasi saja (9 PNG) serta pelabelan tegas `PENDING DATA` untuk grafik yang belum memiliki data (3 slot tanpa grafik dummy).
6. **Phase 6 — Reporting & Governance:** Penyusunan laporan final siap-proposal, pemetaan 12 pertanyaan juri, tata kelola konten (`RQ8`), dan daftar pustaka APA 7 terverifikasi.

### Pertanyaan Penelitian yang Dijawab
- **RQ1 (*Problem Landscape*):** Masalah sehari-hari apa yang muncul dalam 6 kategori BEKAL?
- **RQ2 (*Problem Evidence*):** Apakah masalah tercatat dalam laporan lembaga resmi atau dialami calon pengguna?
- **RQ3 (*User Understanding Gap*):** Apakah pengguna memahami situasi, hak & pilihan, prosedur, serta sumber penyelesaian? *(Menunggu data primer)*
- **RQ4 (*Procedural Complexity*):** Bagian mana dari suatu prosedur yang berpotensi menyulitkan pengguna?
- **RQ5 (*Information Seeking*):** Dari mana pengguna mencari informasi dan apa hambatannya? *(Menunggu data primer & YouTube manual)*
- **RQ6 (*Product Opportunity*):** Masalah mana yang paling layak diprioritaskan untuk MVP BEKAL?
- **RQ7 (*Design Implication*):** Fitur, informasi, dan struktur panduan apa yang dibutuhkan berdasarkan bukti?
- **RQ8 (*Content Governance*):** Bagaimana BEKAL menjaga informasi tetap benar, relevan, kontekstual, dan tidak kedaluwarsa?

---

## 2. Klasifikasi Validitas Sumber & Aturan Kebaruan

### Lima Kelas Validitas (Tidak Pernah Dicampur)
- **Kelas A — Primary official source:** Peraturan perundang-undangan (`UU`, `PP`, `Perpres`, `POJK`), publikasi statistik primer probabilitas nasional (`BPS Susenas 2024–2025`), dan halaman/dokumen prosedur resmi lembaga berwenang (`Dukcapil`, `BPJS Kesehatan`, `IASC`, `Ditjen PKTN`).
- **Kelas B — Official secondary source:** Siaran pers resmi & laporan kinerja (`OJK SP 247`, `OJK SP 22`, `Kemendag SP 17 Des 2026`, `LKIP Kemenhub 2025`).
- **Kelas C — Exploratory social source:** Konten kreator & komentar publik (`YouTube @hanifproduktif`) hanya untuk menemukan pola isu/pertanyaan, **bukan** otoritas hukum dan **bukan** prevalensi nasional.
- **Kelas D — Primary research:** Survei berbasis skenario (`n = 100–150`) dan wawancara mendalam (`n = 6–8`) yang dikumpulkan tim BEKAL.
- **Kelas E — Supporting source:** Konteks tambahan, bukan bukti utama.

### Aturan Tiga Tanggal & Periode Data
Setiap indikator dan dokumen mencatat tiga tanggal terpisah: **(1) *Publication date***, **(2) *Data coverage period***, dan **(3) *Retrieval date (`2026-12-22`)***. Data parsial tahun berjalan 2026 (OJK APPK s.d. 16 Nov 2026, Satgas PASTI & Kemendag s.d. 30 Nov 2026) **tidak pernah dibandingkan langsung** dengan data satu tahun penuh 2025.

---

## 3. Metode Pengambilan Data, Kepatuhan, & Etika

1. **Batch Sumber Publik (Otomatis Terkendali — `07_scripts/collect_data.py`):**
   - Mematuhi `robots.txt` tiap domain (contoh: `www.kemendag.go.id` memiliki `Disallow: /*.pdf$`, sehingga skrip hanya mengarsipkan halaman HTML resmi dan tidak melakukan crawling PDF).
   - Tidak mem-bypass kegagalan sertifikat SSL (`korlantas.polri.go.id`, `menpan.go.id`) maupun gerbang login (`irsms.korlantas.polri.go.id`).
   - Seluruh berkas mentah dicatat ke [raw_manifest.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/raw_manifest.csv), [retrieval_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/retrieval_log.csv), dan [error_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/error_log.csv).
2. **Portal SPA Manual (Kemnaker & BPJS/Kemenkes):**
   - Tidak menggunakan otomatisasi ilegal atau Chrome remote debugging tanpa persetujuan. Panduan unduhan manual disediakan di [MANUAL_SPA_DOWNLOAD_GUIDE.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/kemnaker/MANUAL_SPA_DOWNLOAD_GUIDE.md) disertai skrip inspeksi struktur sheet [process_xlsx.py](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/07_scripts/process_xlsx.py).
3. **Eksplorasi YouTube `@hanifproduktif` (Sumber A — Kelas C):**
   - Menggunakan metode **observasi manual terstruktur** tanpa crawler otomatis dan tanpa API key pada tahap ini ([MANUAL_OBSERVATION_PROTOCOL.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/youtube/MANUAL_OBSERVATION_PROTOCOL.md)).
   - Target maksimal `12` video (periode 12 bulan terakhir, verifikasi manual Shorts) dan maksimal `20` komentar relevan/video (`15` terbaru relevan + maks `5` tambahan untuk mencegah bias *top likes*).
   - **Perlindungan Privasi:** Dilarang menyimpan username, foto profil, tautan kanal, atau PII komentator. Pengkodean menggunakan kerangka `K1–K6` (*Awareness, Procedural, Applicability, Recovery/action, Verification, Trust/barrier*) yang diuji pilot terlebih dahulu.
4. **Riset Primer BEKAL (Sumber D — Belum Dilaksanakan):**
   - *Purposive/quota sampling* pada segmen hipotesis dewasa `18–35` tahun (*Primary*) dan `36–55` tahun (*Secondary*); target eksploratif `100–150` responden survei dan `6–8` wawancara mendalam. **Tidak pernah diklaim sebagai sampel representatif nasional.**
   - Memisahkan secara ketat tiga ukuran psikometrik/evaluatif: **(A) *Perceived understanding*** (skala 1–5), **(B) *Objective understanding*** (% jawaban benar pada `4` skenario terverifikasi di [scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx)), dan **(C) *Action confidence*** (skala 1–5).

---

## 4. Metode Analisis & Keterbatasan Skor Internal

1. **Verifikasi Ekstraksi & QA (`07_scripts/extract_pdf_tables.py` & `clean_data.py`):**
   - `92` token angka/frasa diverifikasi verbatim langsung dari teks PDF/HTML lokal, diikuti 5 uji silang aritmetika (`OJK APPK`, `Satgas PASTI`, `IASC`, `BPS Generasi`, `Kemenhub 4 Moda`).
2. **Skor Kompleksitas Prosedur Internal (`procedure_complexity_matrix.xlsx`):**
   - Seluruh **7 variabel struktural asli** ditampilkan utuh (*Langkah tercatat, Dokumen/bukti, Instansi/pihak, Kanal resmi, Variasi wilayah 1–3, Pengecualian, Titik keputusan*).
   - Formula komposit internal (skala `1–5`): rata-rata setara dari 7 komponen ternormalisasi maks `5` (`ROUND((MIN(5,D*1.5)+MIN(5,F*0.625)+MIN(5,G*1.25)+MIN(5,H*5/6)+(I*5/3)+MIN(5,J*1.25)+MIN(5,K*1.25))/7, 2)`). **Risiko salah tindakan (`1–5`)** dipisahkan agar tidak terhitung ganda.
   - **Batasan:** Formula ini adalah *alat bantu komparasi internal*, **bukan** skala ilmiah tervalidasi.
3. **Prioritisasi MVP Provisional & Aturan Anti-Proksi (`mvp_prioritization_matrix.xlsx`):**
   - **Aturan Anti-Proksi:** Dimensi `Frequency` hanya boleh diisi dari persentase responden survei nyata BEKAL; saat ini berstatus `PENDING SURVEY` dan **dilarang diganti** oleh views YouTube maupun jumlah pengaduan lembaga resmi.
   - **Formula Provisional Internal:** `IF(Gate="NEEDS_EXPERT_REVIEW", 0, ROUND(0.30*Difficulty + 0.40*Risk + 0.30*Evidence, 2))`. *Governance Gate* mengunci setiap skenario yang memiliki langkah `NEEDS_EXPERT_REVIEW` ke skor `0,00` (Tier 3 — Tunda) karena kebenaran dan keselamatan informasi mengalahkan skor urgensi.

---

## 5. Standar Penulisan Epistemik

Seluruh klaim pada paket laporan Phase 6 mematuhi pembedaan istilah baku berikut:
- **FACT:** Angka atau informasi eksplisit dari sumber resmi terverifikasi.
- **OBSERVATION:** Pola langsung yang teramati pada arsip atau audit data yang terkumpul.
- **FINDING:** Hasil perhitungan/sintesis analisis yang didukung data aktual.
- **INTERPRETATION:** Makna atau implikasi desain/produk yang ditarik dari temuan beserta batasannya.
- **HYPOTHESIS:** Dugaan yang masih wajib diuji melalui data lapangan atau observasi lanjutan.
- **RECOMMENDATION:** Keputusan produk/riset yang disarankan berdasarkan kekuatan bukti saat ini.
