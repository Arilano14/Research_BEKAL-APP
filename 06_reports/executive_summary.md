# Executive Summary — BEKAL Research & Data Intelligence

- **Produk:** **BEKAL** (*Everyday Situational Action Guide* — `#life-hack hidupnya orang WNI`)
- **Tanggal Cutoff & Verifikasi:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Cakupan Fase Selesai:** Phase 1 (*Source Audit*) s.d. Phase 6 (*Final Report* berbasis batch sumber publik terverifikasi)
- **Status Validasi Pengguna Primer:** **BELUM SELESAI** (`Survei n = 0`, `Wawancara n = 0`, `Observasi Manual YouTube n = 0` — instrumen siap pakai; tidak ada data sintetis/dummy)

---

## 1. Tujuan & Posisi Riset

Riset ini membangun fondasi bukti yang dapat diaudit untuk menjawab **8 Pertanyaan Penelitian (`RQ1–RQ8`)** guna mendukung perancangan produk digital **BEKAL** bagi kompetisi UI/UX tingkat nasional. BEKAL diposisikan sebagai **Everyday Situational Action Guide** lintas **6 kategori baku** (*Administrasi, Uang & Transaksi, Kesehatan, Pekerjaan, Transportasi, Konsumen & Jasa*) yang menyajikan panduan tindakan terstruktur 6 komponen (*Situasi, Hak & Pilihan, Langkah Penyelesaian, Persiapan, Perhatian, Rujukan*), **bukan** aplikasi hukum semata, *super-app* pemerintah, atau *chatbot* umum.

Seluruh laporan ini membedakan secara ketat antara **FACT**, **OBSERVATION**, **FINDING**, **INTERPRETATION**, **HYPOTHESIS**, dan **RECOMMENDATION**, serta memisahkan lima kelas validitas sumber (**Kelas A–E**) tanpa pernah menyamaratakan bobot pembuktian.

---

## 2. Ringkasan Metode & Ketersediaan Sumber

- **FACT (Audit & Pengumpulan Sumber):** Dari `20` entri audit sumber (`11` sumber target dipecah menjadi `19` sub-sumber operasional + `1` riset primer `SRC-12`), berhasil dikumpulkan **`24` berkas mentah resmi** (PDF & HTML) ke `02_raw_data/` dengan `checksum SHA-256` lengkap (`0` kegagalan pada batch prioritas publik).
- **FACT (Data Terproses & QA):** Dihasilkan **`53` indikator statistik resmi terverifikasi** (`+ 7` baris gap eksplisit tanpa imputasi) di [official_statistics.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/official_statistics.csv) dan **`19` langkah prosedural lintas `9` skenario** di [official_procedure_registry.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/official_procedure_registry.csv). Seluruh dataset lulus **13 pengujian QA** dan **5/5 uji silang aritmetika** ([data_quality_report.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/06_reports/data_quality_report.md)).
- **OBSERVATION (Kekosongan Data Jujur):** Tiga kelompok sumber masih berstatus `PENDING` / `DATA NOT FOUND` / `NEEDS_ACCESS`: (1) Riset primer BEKAL (`n = 0`), (2) Observasi manual YouTube `@hanifproduktif` (`n = 0`), serta (3) Unduhan manual SPA Kemnaker (`XLSX`), BPJS/Kemenkes `2025` (`PDF`), statistik rinci Dukcapil (`DATA NOT FOUND`), dan Korlantas/IRSMS (`SSLError` / login-gated).

---

## 3. Temuan Utama yang Didukung Data Terverifikasi

### A. Beban Masalah Transaksi Keuangan & Belanja Daring (Kelas Validitas B)
- **FACT (OJK APPK — Parsial `2026-01-01` s.d. `2026-11-16`):** Dari `692.469` permintaan layanan, tercatat `110.345` pengaduan PUJK berizin (`92,98%` selesai via IDR; `12.063` sengketa masuk LAPS SJK per `2026-11-30`).
- **FINDING:** Tiga sektor menyumbang **`96,60%`** pengaduan APPK: Fintech `44,86%` (`49.497`), Perbankan `31,12%` (`34.343`), dan Pembiayaan `20,62%` (`22.748`).
- **FACT (OJK Satgas PASTI — Parsial `2026-01-01` s.d. `2026-11-30`):** Diterima `48.047` pengaduan entitas ilegal (`89,97%` pinjol ilegal). Untuk komparasi tahunan penuh yang sebanding, penutupan entitas ilegal turun `-19,23%` dari `3.240` (2024) menjadi `2.617` (2025); angka parsial 2026 (`1.529`) tidak dibandingkan langsung.
- **FINDING (IASC — Kumulatif `2024-11-22` s.d. `2026-11-30`):** Dari `780.706` laporan penipuan (`1.583.947` rekening terlapor; rata-rata `2,03` rekening/laporan — membuktikan *laporan ≠ rekening ≠ korban unik*), `792.397` rekening (`50,03%`) diblokir dengan total dana terblokir `Rp950,98 miliar`, namun dana yang telah kembali ke korban baru `Rp210,89 miliar` (**`22,18%`** dari dana terblokir).
- **FACT (Kemendag Ditjen PKTN — Parsial `2026-01-01` s.d. `2026-11-30`):** Dari `3.207` pengaduan konsumen, **`89,8%`** berkaitan dengan transaksi daring (`PMSE`).

### B. Konteks Akses Digital Nasional (Kelas Validitas A — BPS Susenas 2025)
- **FACT:** Penetrasi internet penduduk usia 5+ tahun meningkat dari `72,78%` (2024) menjadi **`77,63%`** (2025).
- **FINDING:** **`99,08%`** pengguna internet mengakses melalui telepon seluler (kepemilikan komputer rumah tangga hanya `19,94%`), **`88,16%`** berpendidikan SMA ke bawah, masih terdapat kesenjangan perkotaan vs perdesaan **`12,58` pp** (`82,72%` vs `70,14%`) serta kesenjangan antarprovinsi `75,92` pp (Kepulauan Riau `91,32%` vs Papua Pegunungan `15,40%`), dan `79,65%` memanfaatkan internet untuk mencari informasi/berita.
- **INTERPRETATION:** Data Kelas A BPS menguatkan kebutuhan desain **mobile-first, ringan untuk jaringan terbatas, dan bahasa lugas (*plain-language*)**, namun tingginya akses internet **tidak** berarti tingginya kemampuan memahami prosedur hukum/birokrasi.

### C. Kompleksitas Struktural Prosedur & Tata Kelola Kebenaran
- **FINDING:** Audit `19` langkah (`9` skenario) pada [procedure_complexity_matrix.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/procedure_complexity_matrix.xlsx) menunjukkan beban prosedural tertinggi ada pada `ISS-UANG-01` (skor struktural internal **`4,10/5`**; `8` item bukti, pelaporan paralel IASC + Laporan Polisi), `ISS-PEK-01` (`4,00/5`; `4` pihak lintas instansi — *belum final*), dan `ISS-KON-01` (`3,73/5`; `6` kanal resmi paralel + kendala yurisdiksi OTA asing).
- **OBSERVATION (Risiko Tata Kelola Nyata):** Ditemukan dokumen resmi berusia lama (PDF Panduan BPJS bertanggal pembuatan `2022-03-08` di tengah berlakunya `Perpres 59/2024`), perubahan regulasi JKP (`PP 6/2025` mengubah `PP 37/2021`), portal resmi `kontak157.ojk.go.id` mengalami `ConnectTimeout`, situs `korlantas.polri.go.id` gagal SSL, dan salah ketik internal pada LKIP Kemenhub 2025 hal. 89 (`98,841` vs tabel resmi `89,248%`). Temuan ini menjadi bukti langsung mengapa setiap Action Guide BEKAL wajib menampilkan **sumber rujukan, tanggal verifikasi, cakupan daerah, dan kanal alternatif**.

---

## 4. Status Kesenjangan Pengguna (*User Understanding Gap*)

- **HYPOTHESIS (Belum Tervalidasi Empiris):** Celah antara *Perceived Understanding*, *Objective Understanding*, dan *Action Confidence* serta kode hambatan `K1–K6` **belum diukur** karena data survei (`n = 0`), wawancara (`n = 0`), dan observasi manual YouTube (`n = 0`) belum dikumpulkan.
- Validasi kebutuhan pengguna dinyatakan **BELUM SELESAI**. Instrumen siap lapangan (kuesioner survei, bank `4` skenario objektif terverifikasi, panduan wawancara, dan protokol observasi manual YouTube) telah disiapkan di `02_raw_data/primary_research/` dan `02_raw_data/youtube/`.

---

## 5. Rekomendasi MVP Provisional (Berbasis Kekuatan Bukti)

Dengan menjaga kolom **Frequency = `PENDING SURVEY`** (tanpa proksi views YouTube maupun jumlah pengaduan) dan mengunci skenario `NEEDS_EXPERT_REVIEW` pada *Governance Gate* (`skor = 0,00`), rekomendasi MVP **provisional** adalah:

| Tier Provisional | Issue ID | Skenario | Diff | Risk | Evid | Skor Provisional | Alasan Utama |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Tier 1 (#1)** | `ISS-UANG-01` | Penipuan Transaksi Keuangan (IASC + LP) | `4,10` | `5` | `4,5` | **`4,58`** | Bukti resmi ganda terkuat (`VERIFIED`); risiko kerugian cepat & rasio pengembalian dana baru `22,18%`. |
| **Tier 1 (#2)** | `ISS-KES-01` | Pelayanan Gawat Darurat (IGD) JKN-KIS | `3,26` | `5` | `3,2` | **`3,94`** | Risiko keselamatan jiwa tertinggi (`5/5`) + `21` pengecualian krusial; wajib banner PSC 119 & disclaimer non-diagnosis. |
| **Tier 1 (#3)** | `ISS-KON-01` | Sengketa Belanja Daring / PMSE (PKTN) | `3,73` | `3` | `4,2` | **`3,58`** | Cakupan kategori ke-3 berstatus `VERIFIED` penuh dengan bukti resmi ganda (`3.207` aduan, `89,8%` daring, `6` kanal). |
| **Tier 2 (Pendamping)** | `ISS-UANG-02`, `ISS-KES-02`, `ISS-ADM-01`, `ISS-ADM-02` | Sengketa PUJK, Rujukan RS, KTP-el Hilang, Akta Lahir | `2,93–3,58` | `3–4` | `3,0–4,0` | `3,06–3,68` | Layak sebagai sub-alur pendamping (`ISS-UANG-02` skor `3,68` mendampingi `ISS-UANG-01`; `ISS-ADM-01` kuat secara prosedur namun statistik Dukcapil `DATA NOT FOUND`). |
| **Tier 3 (TUNDA)** | `ISS-PEK-01`, `ISS-TRN-01` | PHK/JKP (`2` langkah) & Kecelakaan Lalu Lintas (`1` langkah) | `4,00` / `2,65` | `4` / `5` | `1,8` | **`0,00` (Locked)** | **DILARANG menjadi konten final** karena berstatus `NEEDS_EXPERT_REVIEW` hingga naskah pasal `PP 6/2025`, `UU 2/2004`, `PP 35/2021`, XLSX Kemnaker, dan prosedur LP/Jasa Raharja selesai diaudit. |

---

## 6. Daftar Bukti Wajib Dilengkapi Sebelum Proposal Final

Lihat rencana rinci pada [additional_data_collection_plan.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/04_analysis/additional_data_collection_plan.md):
1. **Riset Primer BEKAL:** Jalankan survei (`n = 100–150`) & wawancara (`n = 6–8`) untuk mengisi `user_understanding_gap.xlsx`, kolom `Frequency` MVP, dan Visual 6.
2. **Observasi Manual YouTube `@hanifproduktif`:** Maksimal `12` video (12 bulan terakhir) & `~20` komentar relevan/video teranonimisasi untuk coding `K1–K6` dan Visual 3–4.
3. **Unduhan Manual SPA & Audit Pasal:** XLSX Satu Data Kemnaker (`ID 4096/4099`, `3020/3893`, `4115`), PDF Laporan BPJS & Profil Kemenkes `2025`, serta audit pasal lengkap untuk `3` langkah `NEEDS_EXPERT_REVIEW`.
