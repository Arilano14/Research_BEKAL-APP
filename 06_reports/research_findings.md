# Laporan Temuan Riset Terintegrasi — BEKAL Research & Data Intelligence

- **Cutoff Data & Verifikasi:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Dasar Analisis:** Seluruh workbook Phase 4 (`04_analysis/*.xlsx`) dan 9 visualisasi terverifikasi Phase 5 (`05_visualizations/*.png`).
- **Peringatan Awal:** Validasi kebutuhan pengguna primer **belum selesai** (`survey n = 0`, `interview n = 0`, `youtube manual n = 0`). Seluruh klaim di bawah ini menandai status epistemiknya secara eksplisit.

---

## 1. Source Audit & Kualitas Kebaruan Sumber (Bagian C)

- **FACT:** Dari `20` entri audit ([source_availability_audit.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/01_source_audit/source_availability_audit.xlsx)), `7` berstatus *Tersedia*, `6` *Tersedia Sebagian*, `3` *Perlu Izin* (`YouTube API`, `IRSMS`, `BPS WebAPI`), `2` *Tidak Dapat Diakses* (`kontak157.ojk.go.id` timeout; `korlantas.polri.go.id` gagal SSL), dan `2` *Tidak Ditemukan* (statistik pengaduan rinci Dukcapil `2025–2026` & riset primer BEKAL).
- **OBSERVATION:** Visual [01_source_coverage.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/01_source_coverage.png) dan [11_source_freshness.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/11_source_freshness.png) memperlihatkan ketimpangan cakupan dan kebaruan yang tajam: statistik resmi terbaru dari OJK & Kemendag merupakan **periode parsial 2026** (Jan–Nov 2026), data tahunan penuh terbaru berasal dari **2025** (BPS & Kemenhub), sementara PDF resmi *Panduan Layanan JKN-KIS* yang tersedia langsung di situs BPJS bertanggal pembuatan **`2022-03-08`**.
- **FINDING:** Hanya dua kategori (**Uang & Transaksi** dan **Konsumen & Jasa**) yang saat ini memiliki cakupan ganda penuh (*Statistik Resmi + Prosedur Resmi Terverifikasi*).

---

## 2. Temuan Statistik Resmi Lintas Lembaga (Visual 5)

Lihat rincian angka pada [official_statistics_summary.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/official_statistics_summary.md) dan visualisasi 6 panel terpisah pada [05_official_complaints.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/05_official_complaints.png).

### 2.1 OJK — APPK, Satgas PASTI, & IASC (`Uang & Transaksi` | Kelas B)
- **FACT (APPK — `2026-01-01` s.d. `2026-11-16`, parsial 2026):** Tercatat `692.469` permintaan layanan dan `110.345` pengaduan (`15,94%` dari total layanan). Penyelesaian melalui IDR PUJK sebesar `92,98%` (`7,02%` dalam proses); `845` indikasi pelanggaran (cutoff `2026-11-23`); `12.063` sengketa masuk ke LAPS SJK (cutoff `2026-11-30`); dan penggantian kerugian konsumen sebesar `Rp109,12 miliar` oleh `176` PUJK (cutoff `2026-11-06`).
- **FINDING:** Sebanyak `96,60%` pengaduan APPK terkonsentrasi pada 3 sektor: **Fintech (`44,86%`; `49.497`)**, **Perbankan (`31,12%`; `34.343`)**, dan **Perusahaan Pembiayaan (`20,62%`; `22.748`)**; sisanya Asuransi (`1,76%`) dan Pasar Modal & IKNB (`1,64%`).
- **FACT (Satgas PASTI — `2026-01-01` s.d. `2026-11-30`, parsial 2026):** Diterima `48.047` pengaduan entitas ilegal (`43.229` pinjol ilegal / `89,97%`; `4.320` investasi ilegal / `8,99%`; `498` gadai ilegal / `1,04%`). Penghentian entitas ilegal tahunan penuh turun dari `3.240` (2024) menjadi `2.617` (2025; `-19,23%` YoY), sedangkan parsial Jan–Nov 2026 tercatat `1.529` entitas (kumulatif 2017–Nov 2026: `15.535`).
- **FINDING (IASC — Kumulatif `2024-11-22` s.d. `2026-11-30`):** Dari `780.706` laporan penipuan (`53,74%` langsung oleh korban; `46,26%` melalui bank/PJP), dilaporkan `1.583.947` rekening (`2,03` rekening per laporan) dan `204.946` nomor telepon. Sebanyak `792.397` rekening (`50,03%`) berhasil diblokir dengan dana terblokir `Rp950,98 miliar`, namun dana dikembalikan kepada korban baru `Rp210,89 miliar` (**`22,18%`** dari dana terblokir).
- **INTERPRETATION:** Kesenjangan besar antara dana terblokir (`Rp950,98 M`) dan dana kembali (`Rp210,89 M`) serta peringatan Satgas PASTI bahwa dana berpindah dalam hitungan menit/detik menunjukkan nilai tinggi panduan darurat menit-pertama. Namun, jumlah pengaduan dan laporan **bukan** ukuran jumlah korban unik dan **tidak** membuktikan proporsi ketidaktahuan masyarakat.

### 2.2 Kemendag Ditjen PKTN (`Konsumen & Jasa` | Kelas B)
- **FACT (`2026-01-01` s.d. `2026-11-30`, parsial 11 bulan):** Direktorat Pemberdayaan Konsumen menerima `3.207` pengaduan konsumen dengan **`89,8%`** terkait transaksi daring (`PMSE`), dan menetapkan 4 sektor prioritas (PMSE, jasa keuangan & pembayaran, pertunjukan/tiket, perumahan).
- **INTERPRETATION:** Dominasi transaksi daring dalam pengaduan masuk mendukung prioritas panduan sengketa belanja daring termasuk kejelasan pemisahan kanal antara Kemendag PKTN/ODR dengan OJK/IASC bila menyangkut sistem pembayaran atau penipuan transfer.

### 2.3 Kemenhub LKIP 2025 (`Transportasi` | Kelas B)
- **FACT (Tahun penuh 2025):** Realisasi *Tingkat Keselamatan Transportasi Nasional* sebesar `89,248%` (target `97,925%`): **Jalan `57,927%`** (target `91,700%`, selisih `-33,773` pp), Perkeretaapian `99,073%` (`10` anjlokan dari `1.078.866` perjalanan), Laut `99,993%` (`101` kejadian dari `1.347.459` SPB: 46 faktor alam, 39 *human error*, 16 teknis), dan Udara `100,000%` (`0` fatal dari `795.217` keberangkatan).
- **OBSERVATION (QA Sumber Asli):** Narasi LKIP hal. 89 salah ketik menulis `98,841`, sedangkan Tabel III.29/III.31 dan rata-rata aritmetika 4 moda membuktikan angka benar adalah `89,248%`. Indikator 2025 (%) juga tidak dapat dibandingkan dengan seri 2020–2024 (rasio per 1 juta keberangkatan).
- **INTERPRETATION:** Transportasi jalan memiliki celah keselamatan terbesar terhadap target nasional, tetapi statistik makro keselamatan ini **bukan** ukuran kebingungan prosedural masyarakat.

### 2.4 BPS Statistik Telekomunikasi Indonesia 2024 & 2025 (`Konteks Digital` | Kelas A)
- **FACT (Susenas 2025, tahun penuh):** Penduduk usia 5+ yang mengakses internet mencapai `77,63%` (naik `+4,85` pp dari `72,78%` pada 2024; rumah tangga `91,66%`).
- **FINDING:** `99,08%` pengguna internet mengakses melalui telepon seluler (komputer rumah tangga hanya `19,94%`, laptop `10,29%`, desktop `2,97%`); gap perkotaan (`82,72%`) vs perdesaan (`70,14%`) sebesar `12,58` pp; gap ekstrem antarprovinsi `75,92` pp (Kepulauan Riau `91,32%` vs Papua Pegunungan `15,40%`); `63,10%` berasal dari Gen Z (`32,65%`) + Milenial (`30,45%`), dan ditambah Gen X (`19,19%`) mencapai `82,29%`; mayoritas (`88,16%`) berpendidikan SMA ke bawah; serta tujuan utama meliputi informasi/berita (`79,65%`), belanja daring (`26,73%`), dan *e-banking* (`15,11%`).
- **INTERPRETATION:** Data probabilitas nasional Kelas A ini memvalidasi secara kuat kebutuhan desain **mobile-first, ringan untuk jaringan terbatas, dan bahasa lugas non-jargon hukum**, sekaligus menegaskan bahwa akses internet ≠ literasi digital atau pemahaman prosedur.

---

## 3. Problem Landscape & Triangulasi Bukti (Bagian D | Visual 2 & 9)

Dirinci di [problem_landscape_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/problem_landscape_matrix.xlsx), [evidence_triangulation_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/evidence_triangulation_matrix.xlsx), [02_problem_landscape.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/02_problem_landscape.png), dan [09_evidence_triangulation.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/09_evidence_triangulation.png):

- **`SUPPORTED BY MULTIPLE SOURCES` (`3` isu — 2 pilar resmi independen):** `TRI-01` (`ISS-UANG-01` penipuan IASC), `TRI-02` (`ISS-UANG-02` sengketa PUJK/APPK/LAPS SJK), dan `TRI-03` (`ISS-KON-01` sengketa belanja daring PKTN). *Catatan: belum ada triangulasi pengalaman pengguna.*
- **`SUPPORTED BY ONE SOURCE` (`3` isu):** `TRI-04` (`ISS-KES-01/02` — prosedur JKN tersedia dengan catatan umur PDF 2022; statistik 2025 BPJS/Kemenkes masih pending SPA), `TRI-05` (`ISS-ADM-01/02` — prosedur Dukcapil Rp0 GRATIS lengkap; statistik pengaduan rinci `DATA NOT FOUND`), dan `TRI-06` (Konteks Digital BPS Kelas A).
- **`INSUFFICIENT EVIDENCE` (`2` isu):** `TRI-07` (`ISS-PEK-01` — XLSX Kemnaker pending SPA & `2` langkah `NEEDS_EXPERT_REVIEW`) dan `TRI-08` (`ISS-TRN-01` — Korlantas/IRSMS terblokir & `1` langkah `NEEDS_EXPERT_REVIEW`).
- **`HYPOTHESIS` (`1` klaim lintas kategori):** `TRI-09` — dugaan adanya celah pemahaman pengguna (`Perceived > Objective`) & hambatan `K1–K6`.
- **`CONTRADICTED` (`1` temuan QA terselesaikan):** `TRI-10` — typo narasi LKIP Kemenhub hal. 89 (`98,841`) vs tabel resmi (`89,248%`).

---

## 4. User Understanding Gap (Bagian E — `PENDING DATA`)

- **OBSERVATION:** Berkas [user_understanding_gap.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/user_understanding_gap.xlsx) dan [primary_research_analysis.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/06_reports/primary_research_analysis.md) berstatus **`PENDING DATA` (`n = 0`)**. Visual 6 (`06_user_understanding_gap`) tidak dibuat sebagai grafik dummy.
- **HYPOTHESIS:** Berdasarkan banyaknya pengecualian (`2–4` per skenario) dan kanal paralel (`3–6` per skenario), diduga pengguna merasakan keyakinan umum lebih tinggi daripada ketepatan menerapkan pengecualian di situasi nyata. Hipotesis ini **harus diuji** dengan survei skenario (`n = 100–150`) sebelum klaim final diajukan.

---

## 5. Procedural Complexity Audit (Bagian F | Visual 7)

Audit `19` langkah pada `9` skenario ([procedure_complexity_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/procedure_complexity_matrix.xlsx) & [07_procedure_complexity.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/07_procedure_complexity.png)):

| Issue ID | Kategori | Langkah (Asli) | Dokumen (Asli) | Instansi (Asli) | Kanal (Asli) | Variasi Wil (1–3) | Pengecualian (Asli) | Titik Keput. (Asli) | Risiko (1–5) | Skor Internal (1–5) | Status Gate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `ISS-UANG-01` | Uang & Transaksi | 3 | 8 | 3 | 4 | 2 | 3 | 4 | **5** | **`4,10`** | `VERIFIED` |
| `ISS-PEK-01` | Pekerjaan | 2 | 6 | 4 | 3 | 3 | 3 | 4 | 4 | **`4,00`** | **`NEEDS_EXPERT_REVIEW` (2 step)** |
| `ISS-KON-01` | Konsumen & Jasa | 2 | 5 | 3 | 6 | 3 | 2 | 3 | 3 | **`3,73`** | `VERIFIED` |
| `ISS-KES-02` | Kesehatan | 2 | 4 | 3 | 5 | 1 | 4 | 4 | 4 | **`3,58`** | `VERIFIED_WITH_NOTE` |
| `ISS-ADM-01` | Administrasi | 3 | 3 | 2 | 4 | 3 | 3 | 3 | 3 | **`3,53`** | `VERIFIED` |
| `ISS-KES-01` | Kesehatan | 2 | 3 | 3 | 3 | 1 | 4 | 4 | **5** | **`3,26`** | `VERIFIED_WITH_NOTE` |
| `ISS-ADM-02` | Administrasi | 2 | 5 | 1 | 3 | 3 | 3 | 3 | 3 | **`3,20`** | `VERIFIED` |
| `ISS-UANG-02` | Uang & Transaksi | 2 | 4 | 3 | 4 | 1 | 2 | 3 | 4 | **`2,93`** | `VERIFIED_WITH_NOTE` |
| `ISS-TRN-01` | Transportasi | 1 | 4 | 2 | 3 | 2 | 2 | 3 | **5** | **`2,65`** | **`NEEDS_EXPERT_REVIEW` (1 step)** |

- **FINDING (Titik Friksi Utama):** Prosedur resmi menyulitkan warga bukan hanya karena panjang langkah, melainkan karena **(a) beban bukti ketat** (`8` item pada IASC, `1` formulir = `1` rekening penipu), **(b) fragmentasi kanal** (`6` kanal PKTN Kemendag + irisan OJK/BI; `5` kanal BPJS Kesehatan), **(c) pengecualian kritis** (`21` kategori tak dijamin JKN, transfer non-mitra pasca-stabil, 2 jalur SPTJM Dukcapil), dan **(d) variasi implementasi antar-daerah** (loket/aplikasi Disdukcapil Kab/Kota).
- **OBSERVATION (3 Langkah Non-Final):** `ISS-PEK-01` langkah 1–2 dan `ISS-TRN-01` langkah 1 tetap dikunci sebagai **`NEEDS_EXPERT_REVIEW`** dan tidak diperlakukan sebagai informasi final.

---

## 6. Prioritisasi MVP Provisional (Bagian G | Visual 8 & 12)

Lihat [mvp_prioritization_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/mvp_prioritization_matrix.xlsx), [08_mvp_prioritization.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/08_mvp_prioritization.png), dan [12_mvp_selection.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/12_mvp_selection.png):

- **RECOMMENDATION (Provisional Tier 1):**
  1. **`ISS-UANG-01` (Skor Provisional `4,58`, `VERIFIED`):** Penipuan transaksi keuangan (IASC + Bank + Laporan Polisi).
  2. **`ISS-KES-01` (Skor Provisional `3,94`, `VERIFIED_WITH_NOTE`):** Pelayanan Gawat Darurat (IGD) JKN-KIS dengan banner keselamatan PSC 119 & guardrail non-diagnosis.
  3. **`ISS-KON-01` (Skor Provisional `3,58`, `VERIFIED`):** Sengketa belanja daring / PMSE (PKTN & ODR), dipilih ke Tier 1 untuk cakupan kategori ke-3 berstatus `VERIFIED` penuh (sementara `ISS-UANG-02` skor `3,68` ditempatkan di Tier 2 sebagai sub-alur kategori Uang & Transaksi karena `ISS-UANG-01` sudah #1 dan portal `kontak157.ojk.go.id` mengalami timeout).
- **RECOMMENDATION (Provisional Tier 3 — Tunda):** Tunda `ISS-PEK-01` dan `ISS-TRN-01` hingga audit pasal penuh (`PP 6/2025`, `UU 2/2004`, `PP 35/2021`), unduhan XLSX Kemnaker, dan verifikasi LP/Jasa Raharja selesai.

---

## 7. Research-to-Design Implication (Bagian H | Visual 10)

Dirinci di [research_to_design_traceability.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/research_to_design_traceability.xlsx) dan [10_research_to_design.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/05_visualizations/10_research_to_design.png):

1. **`R2D-01` → *Emergency First-Steps Card & Interactive Evidence Checklist*** (dari celah pengembalian dana IASC `22,18%` & `8` item bukti wajib).
2. **`R2D-02` → *Safety-First Emergency Banner (PSC 119 / IGD) & Pengecualian Accordion*** (dari risiko keselamatan jiwa IGD JKN `5/5` & `21` kategori pengecualian; wajib disclaimer non-diagnosis).
3. **`R2D-03` → *6-Component Mobile-First Action Guide + Plain-Language Copy + Offline Cache*** (dari BPS Susenas 2025: `99,08%` ponsel, `88,16%` SMA ke bawah, gap desa `12,58` pp).
4. **`R2D-04` → *Verified Source & Freshness Badge + Regional Scope Tag + Lapor Info Berubah*** (dari temuan PDF BPJS 2022, PP 6/2025, `kontak157` timeout, & Korlantas SSL error).
5. **`R2D-05` → *Regional Variation Callout & Privacy Warning Box*** (dari variasi loket Disdukcapil Kab/Kota, layanan Rp0 GRATIS, & peringatan larangan unggah KTP/KK/NIK di medsos).
6. **`R2D-06` (`HYPOTHESIS` Fitur) → *Tanya BEKAL (Guided Triage & Contextual Search berbasis Action Guide Terverifikasi)*** (dari `6` kanal PKTN + tumpang tindih OJK/BI/IASC; wajib uji di wawancara & usability test).
7. **`R2D-07` (`HYPOTHESIS`) → *Conditional Applicability Cards*** (menunggu bukti kode `K3` dari observasi YouTube manual & survei).
