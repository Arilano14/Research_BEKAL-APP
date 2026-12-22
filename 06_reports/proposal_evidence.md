# Proposal Evidence Mapping — Jawaban Berbasis Bukti untuk 12 Pertanyaan Juri

- **Cutoff Data & Verifikasi:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Aturan Integritas Proposal:** Jangan menyatakan seluruh pertanyaan telah terjawab final jika data primer (`n = 0`) atau observasi YouTube (`n = 0`) belum dikumpulkan. Setiap pertanyaan di bawah ini diberi status kesiapan bukti yang jujur.

---

## Ringkasan Kesiapan 12 Pertanyaan Juri

| # | Pertanyaan Juri (Master Prompt Section 14) | Status Kesiapan Bukti | Pilar Bukti Utama |
| :-: | :--- | :--- | :--- |
| 1 | Apa masalah nyata yang diselesaikan BEKAL? | **KUAT (Bukti Resmi)** | Statistik OJK, Kemendag, Kemenhub + Audit 19 Langkah |
| 2 | Dari mana bukti masalah tersebut berasal? | **LENGKAP & TERLUSUR** | 24 berkas mentah ber-SHA-256 (`Kelas A & B`) |
| 3 | Siapa pengguna yang mengalami masalah? | **SEBAGIAN (Konteks BPS; Primer Pending)** | BPS Susenas 2025 (`Kelas A`) + Hipotesis `18–35` & `36–55` |
| 4 | Apa yang belum mereka pahami? | **BELUM TERVALIDASI (Pending Primer & YT)** | Indikasi struktural prosedur; celah `K1–K6` masih `HYPOTHESIS` |
| 5 | Mengapa solusi yang sudah ada belum cukup membantu? | **KUAT (Audit Kanal & Prosedur)** | Fragmentasi 3–6 kanal, PDF panjang/lama, timeout/SSL error |
| 6 | Mengapa BEKAL membutuhkan enam kategori? | **SEBAGIAN (Struktur Operasional)** | Audit lintas 6 domain layanan publik; relevansi primer pending |
| 7 | Mengapa fitur *Tanya BEKAL* diperlukan? | **HIPOTESIS BERBASIS FRIKSI KANAL** | Irisan kewenangan Kemendag vs OJK/BI/IASC (`R2D-06`); wajib uji |
| 8 | Mengapa *Action Guide* menjadi struktur solusi utama? | **KUAT (Audit Prosedur + BPS)** | 6 komponen menjawab beban bukti, pengecualian, & mobile-first |
| 9 | Mengapa panduan membutuhkan sumber & tanggal verifikasi? | **SANGAT KUAT (Bukti Audit Langsung)** | PDF BPJS 2022 vs Perpres 59/2024; PP 6/2025; typo LKIP |
| 10 | Mengapa skenario MVP dipilih? | **PROVISIONAL BERBASIS BUKTI & GATE** | `mvp_prioritization_matrix.xlsx` (Frequency menunggu survei) |
| 11 | Bagaimana fitur diturunkan dari temuan riset? | **LENGKAP & TERLUSUR** | `research_to_design_traceability.xlsx` (`R2D-01..07`) |
| 12 | Bagaimana efektivitas desain diuji? | **SIAP EKSEKUSI (Protokol Lengkap)** | Survei skenario (`SCEN-01..04`), wawancara, & metrik usability |

---

## Jawaban Rinci per Pertanyaan Juri

### 1. Apa masalah nyata yang diselesaikan BEKAL?
- **FACT:** Warga menghadapi masalah transaksional, finansial, kesehatan darurat, dan administrasi yang memiliki konsekuensi biaya/keselamatan nyata — misalnya `780.706` laporan penipuan IASC (dana kembali baru `22,18%` dari `Rp950,98 miliar` yang diblokir), `110.345` pengaduan APPK OJK, `48.047` pengaduan entitas ilegal Satgas PASTI, dan `3.207` pengaduan konsumen Kemendag (`89,8%` transaksi daring).
- **FINDING:** Audit `19` langkah (`9` skenario) menunjukkan friksi prosedural nyata: beban hingga `8` dokumen/bukti (`ISS-UANG-01`), hingga `6` kanal resmi paralel (`ISS-KON-01`), `2–4` pengecualian kritis per skenario (`21` kategori tidak dijamin JKN; 2 jalur SPTJM Dukcapil), dan variasi loket antardaerah.
- **INTERPRETATION:** BEKAL menyederhanakan situasi sehari-hari tersebut menjadi panduan tindakan berurutan yang jelas, kontekstual, dan dapat diverifikasi. *(Bukti: [05_official_complaints.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/05_official_complaints.png), [07_procedure_complexity.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/07_procedure_complexity.png)).*

### 2. Dari mana bukti masalah tersebut berasal?
- **FACT:** Seluruh bukti saat ini berasal dari **24 dokumen mentah resmi** ber-checksum SHA-256 (`02_raw_data/raw_manifest.csv`) yang dipisahkan menurut kelas validitas: **Kelas A** (BPS Statistik Telekomunikasi 2024–2025, regulasi UU/PP/Perpres/POJK, halaman prosedur resmi Dukcapil, BPJS Kesehatan, IASC, Ditjen PKTN) dan **Kelas B** (Siaran Pers OJK `SP 247` & `SP 22`, Siaran Pers Kemendag 17 Des 2026, LKIP Kemenhub 2025). Seluruhnya lulus 13 uji QA dan 5/5 cross-check aritmetika ([data_quality_report.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/06_reports/data_quality_report.md)).
- **OBSERVATION (Kejujuran Gap):** Data eksplorasi YouTube (`Kelas C`) dan data primer survei/wawancara (`Kelas D`) masih `PENDING DATA` dan tidak disubstitusi dengan data fiktif.

### 3. Siapa pengguna yang mengalami masalah?
- **FACT (Konteks BPS Susenas 2025 — Kelas A):** `77,63%` penduduk usia 5+ mengakses internet (`99,08%` lewat telepon seluler; `88,16%` berpendidikan SMA ke bawah), dengan komposisi generasi Gen Z (`32,65%`), Milenial (`30,45%`), dan Gen X (`19,19%`).
- **HYPOTHESIS (Wajib Diuji Survei):** Segmentasi operasional awal BEKAL adalah dewasa mandiri `18–35` tahun (*Primary*) dan pengelola kebutuhan pribadi/keluarga `36–55` tahun (*Secondary*). Karena data survei (`n = 0`) belum terkumpul, segmen ini disajikan jujur sebagai **hipotesis rekrutmen operasional**, bukan temuan empiris.

### 4. Apa yang belum mereka pahami?
- **OBSERVATION:** Secara jujur, **pertanyaan ini BELUM terjawab secara empiris pada pengguna** karena survei berbasis skenario (`n = 0`), wawancara (`n = 0`), dan observasi manual komentar YouTube (`n = 0`) belum dilaksanakan ([user_understanding_gap.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/user_understanding_gap.xlsx)).
- **HYPOTHESIS:** Berdasarkan audit prosedur resmi, titik rawan salah paham diduga berada pada pengecualian (`K3`: IGD tanpa rujukan, faskes non-mitra pasca-stabil, `1` laporan IASC = `1` rekening penipu, SPTJM Dukcapil, batas `PP 6/2025`) dan pemilihan kanal (`K2`/`K5`). Instrumen 4 skenario objektif ([scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx)) siap dijalankan untuk mengukurnya.

### 5. Mengapa solusi yang sudah ada belum cukup membantu dalam konteks tersebut?
- **FINDING (Audit Langsung 22 Desember 2026):**
  1. **Fragmentasi antarlembaga & kanal:** Satu peristiwa sering memotong 2–4 instansi (contoh: penipuan transfer butuh IASC + Bank/PJP + Laporan Polisi paralel; belanja daring memiliki 6 kanal PKTN/ODR ditambah irisan OJK/BI/IASC).
  2. **Format berat & jargon di tengah dominasi ponsel (`99,08%`):** Panduan resmi BPJS berbentuk PDF `105` halaman (`3,63 MB`), regulasi berbentuk pasal hukum panjang, sementara `88,16%` pengguna internet RI berpendidikan SMA ke bawah.
  3. **Hambatan akses nyata pada portal resmi:** Portal `kontak157.ojk.go.id` mengalami `ConnectTimeout`, `korlantas.polri.go.id` gagal SSL, dan banyak laman daerah berbeda antar-Kab/Kota.
- **HYPOTHESIS (Perlu Konfirmasi Wawancara):** Pengalaman hambatan pencarian informasi warga sehari-hari (`RQ5`) masih perlu dikonfirmasi lewat `6–8` wawancara mendalam.

### 6. Mengapa BEKAL membutuhkan enam kategori?
- **OBSERVATION:** Keenam kategori baku (*Administrasi, Uang & Transaksi, Kesehatan, Pekerjaan, Transportasi, Konsumen & Jasa*) mencerminkan pemisahan kewenangan lembaga publik utama di Indonesia (Kemendagri/Dukcapil, OJK/BI/Polri, BPJS/Kemenkes, Kemnaker/BPJS TK, Kemenhub/Korlantas, Kemendag PKTN).
- **INTERPRETATION & BATASAN:** Enam kategori dipakai sebagai taksonomi arsitektur informasi jangka panjang agar warga menemukan panduan berdasarkan situasi hidupnya—bukan menghafal nama kementerian—namun **tidak semua 6 kategori dirilis serentak pada MVP** (lihat Pertanyaan 10). Validasi frekuensi pengalaman lintas 6 kategori menunggu hasil survei primer.

### 7. Mengapa fitur *Tanya BEKAL* diperlukan?
- **FINDING:** Pada kasus lintas sektor (contoh: sengketa belanja daring vs gagal bayar/penipuan transfer vs pinjol ilegal), warga harus memilih di antara sedikitnya 5–6 kanal berbeda (Pusat Resolusi Platform, WA/SIMPKTN/ODR Kemendag, IASC, SIPASTI, APPK OJK, SP4N-LAPOR!).
- **HYPOTHESIS (`R2D-06`):** *Tanya BEKAL* diposisikan secara ketat sebagai **pencarian klarifikasi & *guided triage* kontekstual** yang mengarahkan pengguna ke Action Guide terverifikasi (bukan *chatbot* umum yang mengarang hukum). Kebutuhan dan efektivitas fitur ini masih berstatus **hipotesis wajib uji** pada wawancara & usability test.

### 8. Mengapa *Action Guide* menjadi struktur solusi utama?
- **FINDING:** Setiap skenario resmi yang diaudit memiliki unsur yang sama namun krusial bila dipisahkan dari narasi panjang: status situasi (*darurat vs non-darurat*), hak/batasan (mis. Rp0 GRATIS Dukcapil atau IGD tanpa rujukan), urutan tindakan, daftar bukti wajib (hingga 8 item IASC), peringatan risiko/privasi (larangan unggah KTP/NIK di medsos; 21 pengecualian JKN), dan rujukan instansi resmi.
- **INTERPRETATION:** Struktur 6 komponen *Action Guide* (*Situasi, Hak & Pilihan, Langkah Penyelesaian, Persiapan, Perhatian, Rujukan*) mengubah dokumen ratusan halaman menjadi daftar tindakan siap-pakai di layar ponsel (`99,08%` akses seluler).

### 9. Mengapa panduan membutuhkan sumber dan tanggal verifikasi?
- **FACT (Bukti Audit Langsung 22 Desember 2026):**
  - PDF resmi *Panduan Layanan JKN-KIS* di situs BPJS masih bertanggal pembuatan `2022-03-08`, padahal `Perpres 59/2024` (KRIS) sudah berlaku sejak `2024-05-08`.
  - `PP No. 6 Tahun 2025` (berlaku `2025-02-07`) baru saja mengubah aturan klaim JKP (`PP 37/2021`).
  - Portal `kontak157.ojk.go.id` timeout dan `korlantas.polri.go.id` gagal SSL pada hari audit.
- **FINDING:** Tanpa tanggal verifikasi, nomor regulasi, cakupan wilayah, dan mekanisme audit berkala ([content_governance.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/06_reports/content_governance.md)), panduan digital berisiko tinggi menyesatkan warga.

### 10. Mengapa skenario MVP dipilih?
- **FINDING & RECOMMENDATION (Provisional — [12_mvp_selection.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/12_mvp_selection.png)):**
  - **Tier 1 Provisional (`ISS-UANG-01` `4,58`, `ISS-KES-01` `3,94`, `ISS-KON-01` `3,58`)** dipilih karena menggabungkan risiko dampak tertinggi (kerugian finansial cepat & keselamatan jiwa), kompleksitas struktural tinggi, status prosedur terverifikasi lintas 3 kategori berbeda, dan dukungan bukti resmi terkuat saat ini.
  - **Tier 3 Ditunda (`ISS-PEK-01` & `ISS-TRN-01`, skor gate `0,00`):** Meskipun kompleksitas/risikonya tinggi, keduanya sengaja ditunda demi menjaga integritas hukum karena memiliki 3 langkah berstatus `NEEDS_EXPERT_REVIEW`.
  - **Keterbukaan kepada Juri:** Keputusan ini dinyatakan jujur sebagai **provisional** sampai kolom `Frequency` terisi oleh survei aktual (`n = 100–150`).

### 11. Bagaimana fitur diturunkan dari temuan riset?
- **FINDING:** Seluruh fitur utama dipetakan 1-ke-1 pada [research_to_design_traceability.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/research_to_design_traceability.xlsx) dan [10_research_to_design.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/10_research_to_design.png) (`R2D-01` s.d. `R2D-07`), memisahkan secara transparan fitur yang diturunkan dari bukti resmi (`R2D-01..05`) dengan fitur yang masih berupa hipotesis uji (`R2D-06` *Tanya BEKAL* & `R2D-07` *Conditional Applicability Cards*).

### 12. Bagaimana efektivitas desain diuji?
- **RECOMMENDATION (Rencana Evaluasi Terukur):**
  1. **Baseline & Post-Test Pemahaman Objektif:** Bandingkan skor jawaban benar pada `4` skenario terverifikasi ([scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx)) sebelum vs sesudah memakai prototipe BEKAL (ukur terpisah *Perceived*, *Objective*, dan *Action Confidence*).
  2. **Usability & Safety Testing:** Uji tugas nyata pada target `18–35` & `36–55` dengan metrik terukur dari `R2D-01..06`: waktu menemukan langkah darurat `< 30 detik`, ketepatan pemilihan alur & kanal `>= 85%`, `100%` memilih langsung ke IGD/PSC 119 pada skenario gawat darurat (`0` salah tafsir sebagai diagnosis medis), dan kepercayaan terhadap badge rujukan `>= 80%`.
