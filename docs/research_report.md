# Laporan Riset BEKAL — Everyday Situational Action Guide

**Tanggal cutoff verifikasi:** 22 Desember 2026 (`2026-12-22`, WIB)  
**Cakupan data terverifikasi:** Batch sumber resmi publik (Kelas A & B) lintas 6 kategori BEKAL  
**Status riset primer:** Belum dilaksanakan (`survei n = 0`, `wawancara n = 0`, `observasi manual YouTube n = 0`)

---

## 1. Ringkasan Eksekutif

Riset ini memetakan lanskap masalah sehari-hari masyarakat Indonesia, mengaudit kompleksitas prosedur layanan publik dan transaksi, serta menyusun dasar bukti perancangan produk digital **BEKAL** (*Everyday Situational Action Guide*) pada enam kategori baku: **Administrasi**, **Uang & Transaksi**, **Kesehatan**, **Pekerjaan**, **Transportasi**, dan **Konsumen & Jasa**.

Dari audit terhadap 11 lembaga/kanal sumber, tim berhasil memverifikasi `53` indikator statistik resmi (disertai `7` penanda kekosongan data tanpa imputasi) dan `19` langkah prosedural pada `9` skenario lintas keenam kategori. Seluruh data olahan lulus pengujian validasi otomatis dan lima uji silang aritmetika (`logs/data_validation_log.csv`).

Tiga kesimpulan utama yang didukung bukti saat ini:
1. **Konsentrasi masalah pada transaksi keuangan dan belanja daring:** Data OJK, Satgas PASTI, IASC, dan Kemendag menunjukkan volume pengaduan tinggi pada layanan keuangan digital, pinjaman daring ilegal, penipuan transaksi, serta sengketa belanja daring (*PMSE*).
2. **Kebutuhan arsitektur *mobile-first* dan bahasa lugas:** Data Susenas BPS 2025 (Kelas A) menunjukkan `99,08%` pengguna internet mengakses melalui telepon seluler dan `88,16%` berpendidikan SMA ke bawah, sementara panduan resmi umumnya masih tersebar lintas kanal atau berbentuk dokumen hukum panjang.
3. **Risiko keusangan dan fragmentasi prosedur nyata:** Audit menemukan dokumen resmi berusia lama (PDF panduan BPJS bertanggal `2022-03-08` di tengah berlakunya Perpres No. 59 Tahun 2024), perubahan regulasi JKP (`PP No. 6 Tahun 2025`), kegagalan akses portal (`kontak157.ojk.go.id` timeout; `korlantas.polri.go.id` gagal SSL), serta salah ketik internal pada narasi LKIP Kemenhub 2025.

Berdasarkan kekuatan bukti resmi, profil risiko, dan gerbang verifikasi hukum, **tiga skenario direkomendasikan sebagai kandidat MVP provisional (Tier 1)**: penipuan transaksi keuangan (`ISS-UANG-01`), pelayanan gawat darurat JKN-KIS (`ISS-KES-01`), dan sengketa belanja daring (`ISS-KON-01`). Rekomendasi ini **bersifat provisional** karena validasi empiris terhadap pengalaman dan pemahaman pengguna belum dijalankan.

---

## 2. Lanskap Masalah dan Cakupan Bukti (6 Kategori)

Cakupan bukti resmi tidak merata di keenam kategori BEKAL. Hanya **Uang & Transaksi** dan **Konsumen & Jasa** yang saat ini memiliki dukungan ganda (statistik resmi sekaligus prosedur resmi terverifikasi).

![Lanskap Masalah dan Cakupan Bukti BEKAL](../assets/figures/problem-landscape.png)

| Kategori BEKAL | Statistik Resmi (Kelas A/B) | Prosedur & Regulasi Resmi (Kelas A) | Skenario Teraudit (`n = 9`) | Kesiapan Bukti Saat Ini |
| :--- | :--- | :--- | :--- | :--- |
| **Uang & Transaksi** | Tersedia (OJK APPK, Satgas PASTI, IASC — parsial 2026 & kumulatif) | Tersedia (IASC 4 langkah + LP paralel, alur IDR → APPK → LAPS SJK, POJK 22/2023) | `ISS-UANG-01`, `ISS-UANG-02` (5 langkah) | Bukti resmi ganda terkuat; portal `kontak157.ojk.go.id` timeout saat audit. |
| **Konsumen & Jasa** | Tersedia (Kemendag PKTN — parsial Jan–Nov 2026) | Tersedia (6 kanal Ditjen PKTN/ODR, UU 8/1999, PP 80/2019) | `ISS-KON-01` (2 langkah) | Bukti resmi ganda terverifikasi penuh; rincian angka per sub-sektor tidak dipublikasikan. |
| **Kesehatan** | Pending unduh manual SPA (PDF BPJS & Kemenkes 2025) | Tersedia dengan catatan umur (PDF Panduan BPJS 2022 + Perpres 59/2024) | `ISS-KES-01`, `ISS-KES-02` (4 langkah) | Risiko keselamatan jiwa tertinggi; wajib penyelarasan mutakhir Perpres 59/2024 & guardrail non-diagnosis. |
| **Administrasi** | `DATA NOT FOUND` (statistik pengaduan rinci Dukcapil 2025–2026 tidak tersedia) | Tersedia (4 halaman prosedur Dukcapil, Perpres 96/2018, Rp0 gratis) | `ISS-ADM-01`, `ISS-ADM-02` (5 langkah) | Prosedur terverifikasi penuh; statistik SP4N-LAPOR! tidak dipakai sebagai pengganti Dukcapil. |
| **Pekerjaan** | Pending unduh manual SPA (XLSX Satu Data Kemnaker) | `NEEDS_EXPERT_REVIEW` (2 langkah; naskah pasal UU 2/2004, PP 35/2021, PP 6/2025 belum diaudit) | `ISS-PEK-01` (2 langkah) | Ditunda dari panduan final hingga audit pasal dan XLSX selesai. |
| **Transportasi** | Sebagian (LKIP Kemenhub 2025; Korlantas gagal SSL & IRSMS wajib login) | `NEEDS_EXPERT_REVIEW` (1 langkah; detail LP & santunan Jasa Raharja belum terverifikasi) | `ISS-TRN-01` (1 langkah) | Ditunda dari MVP awal hingga sumber primer LP dan santunan terverifikasi. |

Data lengkap tersedia pada [data/analysis/problem_landscape_matrix.xlsx](../data/analysis/problem_landscape_matrix.xlsx).

---

## 3. Ringkasan Statistik Resmi Lintas Lembaga

Statistik resmi di bawah ini dipisahkan secara ketat menurut definisi indikator, satuan, kelas validitas, dan periode cakupan. Data parsial 2026 tidak dibandingkan langsung dengan tahun penuh 2025, dan jumlah pengaduan/laporan tidak disamakan dengan jumlah korban unik atau prevalensi nasional.

![Ringkasan Statistik Resmi 6 Panel](../assets/figures/official-evidence-overview.png)

### 3.1 Sektor Keuangan dan Penipuan Transaksi (OJK — Kelas B)
- **Pengaduan PUJK Berizin (APPK, `1 Jan–16 Nov 2026`, parsial 2026):** Dari `692.469` permintaan layanan, tercatat `110.345` pengaduan (`15,94%`). Tiga sektor mendominasi `96,60%` pengaduan: *Fintech* `44,86%` (`49.497`), Perbankan `31,12%` (`34.343`), dan Perusahaan Pembiayaan `20,62%` (`22.748`); sisanya Asuransi (`1,76%`) dan Pasar Modal & IKNB (`1,64%`). Penyelesaian melalui *Internal Dispute Resolution* (IDR) PUJK mencapai `92,98%` (`7,02%` dalam proses). Pada tanggal cutoff berbeda dalam siaran pers yang sama (`OJK SP 247`, terbit `8 Des 2026`), tercatat `845` indikasi pelanggaran (s.d. `23 Nov 2026`), `12.063` sengketa masuk LAPS SJK (s.d. `30 Nov 2026`), dan penggantian kerugian konsumen `Rp109,12 miliar` oleh `176` PUJK (s.d. `6 Nov 2026`).
- **Aktivitas Keuangan Ilegal (Satgas PASTI, `1 Jan–30 Nov 2026`, parsial 2026):** Tercatat `48.047` pengaduan entitas ilegal (definisi terpisah dari APPK): pinjaman daring ilegal `43.229` (`89,97%`), investasi ilegal `4.320` (`8,99%`), dan gadai ilegal `498` (`1,04%`). Untuk komparasi tahun penuh yang setara, penghentian entitas ilegal turun `-19,23%` dari `3.240` (2024) menjadi `2.617` (2025), sementara periode parsial Jan–Nov 2026 mencatat `1.529` entitas (`OJK SP 22`, terbit `17 Des 2026`).
- **Penipuan Transaksi (IASC, kumulatif `22 Nov 2024–30 Nov 2026`):** Diterima `780.706` laporan (`53,74%` langsung oleh korban; `46,26%` melalui bank/PJP) yang melibatkan `1.583.947` rekening terlapor (rata-rata `2,03` rekening per laporan — menegaskan bahwa laporan ≠ rekening ≠ korban unik) dan `204.946` nomor telepon. Sebanyak `792.397` rekening (`50,03%`) berhasil diblokir dengan total dana terblokir `Rp950,98 miliar`, sedangkan dana yang dikembalikan ke korban dari 24 bank mencapai `Rp210,89 miliar`.
  - **Catatan interpretasi penyebut IASC:** Rasio `Rp210,89 miliar / Rp950,98 miliar` (`22,18%`) mencakup periode kumulatif yang sama dan **hanya menyatakan perbandingan dana yang dikembalikan terhadap dana yang berhasil diblokir**. Karena total kerugian seluruh pelapor tidak dipublikasikan dalam `SP 22` maupun `SP 247`, angka `22,18%` **bukan** probabilitas keberhasilan korban dan **bukan** tingkat pemulihan terhadap seluruh kerugian penipuan. Meski demikian, pernyataan resmi Satgas PASTI bahwa dana korban berpindah dalam hitungan menit hingga detik mendukung relevansi panduan langkah cepat menit-pertama.

### 3.2 Pengaduan Konsumen Daring (Kemendag Ditjen PKTN — Kelas B)
- Pada periode parsial `1 Jan–30 Nov 2026`, Direktorat Pemberdayaan Konsumen Kemendag menerima `3.207` pengaduan konsumen dengan **`89,8%`** terkait transaksi daring (`PMSE`). Siaran pers `17 Des 2026` menetapkan empat sektor prioritas (PMSE, jasa keuangan & pembayaran, jasa pertunjukan, perumahan) namun tidak merinci jumlah pengaduan per sub-sektor. Proporsi `89,8%` hanya berlaku untuk pengaduan yang masuk ke Kemendag.

### 3.3 Keselamatan Transportasi (Kemenhub LKIP 2025 — Kelas B)
- Realisasi *Tingkat Keselamatan Transportasi Nasional* tahun penuh 2025 mencapai `89,248%` (di bawah target `97,925%`): Udara `100,000%` (`0` kecelakaan fatal/`795.217` keberangkatan), Laut `99,993%` (`101` kejadian/`1.347.459` SPB: 46 alam, 39 *human error*, 16 teknis), Perkeretaapian `99,073%` (`10` anjlokan/`1.078.866` perjalanan), dan **Jalan `57,927%`** (target `91,700%`, selisih `-33,773` pp).
- Sesuai catatan resmi LKIP hal. 88, indikator 2025 (%) tidak dapat dibandingkan dengan seri 2020–2024 (rasio per 1 juta keberangkatan). Narasi hal. 89 yang menulis `98,841` teridentifikasi sebagai kesalahan ketik dokumen sumber asli karena Tabel III.29/III.31 dan rata-rata aritmetika empat moda menghasilkan `89,248%`.

### 3.4 Konteks Akses Digital Nasional (BPS Susenas 2024–2025 — Kelas A)
- Penetrasi internet penduduk usia 5+ tahun naik dari `72,78%` (2024) menjadi `77,63%` (2025; tingkat rumah tangga `91,66%`).
- **`99,08%`** pengguna mengakses internet lewat telepon seluler (kepemilikan komputer rumah tangga hanya `19,94%`, laptop `10,29%`, desktop `2,97%`).
- Masih terdapat kesenjangan akses perkotaan (`82,72%`) vs perdesaan (`70,14%`) sebesar `12,58` pp, serta selisih `75,92` pp antara Kepulauan Riau (`91,32%`) dan Papua Pegunungan (`15,40%`).
- Dari sisi demografi dan pendidikan, `88,16%` pengguna internet berpendidikan SMA ke bawah; komposisi generasi didominasi Gen Z (`32,65%`), Milenial (`30,45%`), dan Gen X (`19,19%`); serta tujuan utama meliputi pencarian informasi/berita (`79,65%`), belanja daring (`26,73%`), dan *e-banking* (`15,11%`).
- **Batasan:** Tingginya akses ponsel tidak sama dengan literasi digital maupun kemampuan menavigasi prosedur hukum.

---

## 4. Audit Kompleksitas Prosedur (9 Skenario, 19 Langkah)

Audit struktur prosedur dilakukan langsung terhadap `19` langkah terverifikasi pada [data/processed/official_procedure_registry.csv](../data/processed/official_procedure_registry.csv) dan dirinci dalam [data/analysis/procedure_complexity_matrix.xlsx](../data/analysis/procedure_complexity_matrix.xlsx). Seluruh tujuh dimensi struktural ditampilkan dalam **nilai asli** tanpa agregasi skor komposit tak terkalibrasi, sedangkan profil risiko dipisahkan agar tidak terjadi penghitungan ganda.

![Audit Kompleksitas Prosedur](../assets/figures/procedure-complexity.png)

Empat pola friksi struktural yang teridentifikasi:
1. **Beban bukti tinggi dalam waktu singkat:** Pelaporan penipuan IASC (`ISS-UANG-01`) memerlukan `8` kelengkapan bukti, aturan `1` formulir untuk `1` rekening penipu, dan pelaporan paralel ke kepolisian (LP) untuk jalur pidana.
2. **Fragmentasi kanal layanan:** Sengketa belanja daring (`ISS-KON-01`) tersebar di `6` kanal resmi (pusat resolusi platform, WA PKTN `0853-1111-1010`, email, telepon, SIMPKTN, ODR) dan beririsan dengan kewenangan OJK/BI/IASC bila menyangkut sistem pembayaran. Layanan JKN non-darurat (`ISS-KES-02`) memiliki `5` kanal berbeda.
3. **Pengecualian kritis yang rawan salah tafsir:** IGD JKN (`ISS-KES-01`) memiliki `4` pengecualian utama (hak langsung IGD tanpa rujukan, transfer pasca-stabil di RS non-mitra, kriteria DPJP, dan `21` kategori layanan tidak dijamin). Pencatatan Akta Kelahiran (`ISS-ADM-02`) memiliki 2 jalur pengecualian SPTJM.
4. **Variasi implementasi daerah & hambatan akses:** Layanan Dukcapil (`ISS-ADM-01/02`) berbiaya Rp0 secara nasional, tetapi antrean dan aplikasi daring berbeda per kabupaten/kota; Dukcapil juga memperingatkan bahaya mengunggah foto KTP/KK/NIK di media sosial.

Tiga langkah — `ISS-PEK-01` langkah 1–2 (`Pekerjaan`) dan `ISS-TRN-01` langkah 1 (`Transportasi`) — dikunci dengan status **`NEEDS_EXPERT_REVIEW`** dan tidak dijadikan panduan final.

---

## 5. Triangulasi Bukti

![Peta Triangulasi Bukti](../assets/figures/evidence-triangulation.png)

Dari 10 klaim yang ditriangulasi pada [data/analysis/evidence_triangulation_matrix.xlsx](../data/analysis/evidence_triangulation_matrix.xlsx):
- **`SUPPORTED BY MULTIPLE SOURCES` (`3` isu):** Penipuan transaksi IASC (`TRI-01`), sengketa PUJK berizin (`TRI-02`), dan sengketa belanja daring PKTN (`TRI-03`) didukung oleh dua pilar resmi independen (statistik + prosedur), namun belum ditriangulasi dengan pengalaman pengguna.
- **`SUPPORTED BY ONE SOURCE` (`3` isu):** Prosedur JKN (`TRI-04`), prosedur Dukcapil (`TRI-05`), dan konteks digital BPS (`TRI-06`).
- **`INSUFFICIENT EVIDENCE` (`2` isu):** PHK/JKP (`TRI-07`) dan kecelakaan lalu lintas (`TRI-08`).
- **`HYPOTHESIS` (`1` klaim):** Dugaan celah pemahaman pengguna (`Perceived > Objective`) dan hambatan `K1–K6` (`TRI-09`).
- **`CONTRADICTED` (`1` temuan QA terselesaikan):** Typo narasi hal. 89 (`98,841`) vs tabel resmi (`89,248%`) pada LKIP Kemenhub 2025 (`TRI-10`).

---

## 6. Penilaian Prioritas MVP (Provisional — Matriks Kualitatif)

Setelah audit Phase B, skor komposit numerik tak terkalibrasi yang sempat muncul pada draf awal dihapus karena dimensi *Frequency* pengalaman pengguna masih belum diukur (`n = 0`). Sebagai gantinya, seleksi kandidat MVP menggunakan **matriks kualitatif multi-kriteria** ([data/analysis/mvp_prioritization_matrix.xlsx](../data/analysis/mvp_prioritization_matrix.xlsx)) yang memisahkan secara eksplisit bukti statistik, status gerbang verifikasi prosedur, beban struktural asli, profil risiko, dan frekuensi pengguna.

![Matriks Prioritas MVP Kualitatif](../assets/figures/mvp-prioritization.png)

- **Tier 1 — Kandidat Utama MVP (Provisional):**
  1. **`ISS-UANG-01` (Uang & Transaksi — Penipuan Transaksi / IASC + LP):** Bukti resmi ganda terkuat, prosedur `VERIFIED`, beban bukti tertinggi (`8` item), dan risiko kehilangan dana sangat cepat.
  2. **`ISS-KES-01` (Kesehatan — Gawat Darurat IGD JKN-KIS):** Risiko keselamatan jiwa tertinggi dengan pengecualian krusial hak IGD tanpa rujukan; wajib dilengkapi banner darurat PSC 119 dan disclaimer non-diagnosis medis.
  3. **`ISS-KON-01` (Konsumen & Jasa — Sengketa Belanja Daring / PMSE):** Bukti resmi ganda, prosedur `VERIFIED` penuh tanpa kendala timeout portal, fragmentasi `6` kanal, serta memperluas cakupan ke kategori ketiga.
- **Tier 2 — Kandidat Pendamping:** `ISS-UANG-02` (tepat sebagai sub-alur pendamping `ISS-UANG-01` dalam kategori sama, dengan catatan timeout portal `kontak157.ojk.go.id`), `ISS-KES-02`, `ISS-ADM-01` (prosedur kuat dan gratis, namun tanpa statistik pengaduan rinci Dukcapil), dan `ISS-ADM-02`.
- **Tier 3 — Ditunda (*Governance Gate*):** `ISS-PEK-01` dan `ISS-TRN-01` ditunda dari rilis panduan final hingga audit naskah lengkap regulasi dan sumber primer selesai.

---

## 7. Implikasi Riset ke Desain Produk (*Research-to-Design*)

Ketertelusuran dari temuan resmi ke fitur BEKAL terdokumentasi di [data/analysis/research_to_design_traceability.xlsx](../data/analysis/research_to_design_traceability.xlsx). Garis putus-putus kuning menandai fitur yang masih berstatus hipotesis dan wajib diuji melalui wawancara serta *usability testing*.

![Alur Research-to-Design Traceability](../assets/figures/research-to-design.png)

| Jalur | Bukti Dasar | Fitur BEKAL | Status Validasi Pengguna |
| :--- | :--- | :--- | :--- |
| `R2D-01` | Celah pemulihan dana IASC & syarat 8 bukti + LP paralel | *Emergency First-Steps Card* & *Interactive Evidence Checklist* | Menunggu uji skenario `SCEN-01` & usability |
| `R2D-02` | Risiko keselamatan IGD JKN & 21 kategori pengecualian | *Safety-First Emergency Banner (PSC 119 / IGD)* & *Pengecualian Accordion* | Menunggu uji skenario `SCEN-03` & uji salinan keselamatan |
| `R2D-03` | BPS 2025: `99,08%` ponsel, `88,16%` SMA ke bawah, gap desa `12,58` pp | Struktur 6-Komponen *Action Guide Mobile-First*, *Plain-Language Copy*, & *Offline Cache* | Menunggu uji pre/post skenario lintas segmen usia |
| `R2D-04` | PDF BPJS 2022 vs Perpres 59/2024, PP 6/2025, `kontak157` timeout, Korlantas SSL | *Verified Source & Freshness Badge*, *Regional Scope Tag*, & tombol *Lapor Info Berubah* | Menunggu evaluasi kepercayaan rujukan |
| `R2D-05` | Variasi loket Disdukcapil Kab/Kota & larangan unggah NIK/KK di medsos | *Regional Variation Callout* & *Privacy Warning Box* | Menunggu uji skenario `SCEN-02` |
| `R2D-06` | 6 kanal PKTN & irisan kewenangan OJK/BI/IASC | *Tanya BEKAL* (*Guided Triage* berbasis panduan terverifikasi, bukan chatbot bebas) | **Hipotesis** — wajib uji wawancara & tugas pemetaan kanal |
| `R2D-07` | 3–4 titik keputusan & 2–4 pengecualian per skenario | *Conditional Applicability Cards* | **Hipotesis** — ditunda hingga bukti kode `K3` terkumpul |

---

## 8. Status Riset Primer dan Tahap Lanjutan

Validasi kebutuhan pengguna **belum selesai** karena pengumpulan data lapangan belum dilakukan (`survei n = 0`, `wawancara n = 0`, `observasi manual YouTube n = 0`). Seluruh instrumen siap pakai telah disiapkan di `data/instruments/`:
- Kuesioner survei berbasis skenario (`n = 100–150`, *purposive/quota sampling* pada segmen hipotesis usia `18–35` dan `36–55` tahun, memisahkan *Perceived Understanding*, *Objective Understanding*, dan *Action Confidence*).
- Bank 4 skenario objektif terverifikasi ([data/instruments/scenario_assessment.xlsx](../data/instruments/scenario_assessment.xlsx)).
- Panduan wawancara mendalam (`n = 6–8`) dan protokol observasi manual YouTube `@hanifproduktif` (maksimal 12 video dan ~20 komentar teranonimisasi per video tanpa scraping otomatis).

Rincian keterbatasan dan kerangka tata kelola konten dibahas pada [limitations_and_governance.md](limitations_and_governance.md), sementara seluruh rujukan terverifikasi tersentralisasi di [references.md](references.md).
