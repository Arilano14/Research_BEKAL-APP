# BEKAL — Everyday Situational Action Guide

**Evidence-based UX research on everyday problem-solving and procedural understanding in Indonesia.**

Repository ini memuat paket riset berbasis bukti, dataset olahan terverifikasi, analisis prosedur, dan visualisasi untuk pengembangan produk digital **BEKAL** (`#life-hack hidupnya orang WNI`) sebagai lampiran proposal kompetisi UI/UX nasional. Seluruh angka dan prosedur ditelusuri langsung ke dokumen resmi lembaga berwenang per tanggal cutoff **22 Desember 2026**, dengan pemisahan ketat antara bukti resmi yang sudah terverifikasi dan riset primer pengguna yang masih menjadi tahap berikutnya.

---

## Research Overview

Riset ini dirancang untuk memetakan masalah sehari-hari masyarakat Indonesia, menilai kompleksitas prosedur layanan publik dan transaksi, serta menyusun dasar prioritas fitur MVP bagi BEKAL. Kajian mencakup enam kategori baku:

1. **Administrasi** (KTP-el, Kartu Keluarga, Akta Kelahiran, pengaduan Adminduk).
2. **Uang & Transaksi** (penipuan transaksi, sengketa PUJK berizin, aktivitas keuangan ilegal).
3. **Kesehatan** (gawat darurat IGD JKN-KIS, alur rujukan berjenjang, kendala layanan RS).
4. **Pekerjaan** (PHK, perselisihan hubungan industrial, klaim JKP).
5. **Transportasi** (penanganan kecelakaan lalu lintas dan keselamatan lintas moda).
6. **Konsumen & Jasa** (sengketa transaksi belanja daring/PMSE).

Sumber data dipisahkan menurut kelas validitas: **Kelas A** (regulasi aktif, Susenas BPS 2024–2025, dan prosedur resmi lembaga), **Kelas B** (siaran pers OJK, Satgas PASTI, Kemendag, dan LKIP Kemenhub 2025), **Kelas C** (observasi eksplorasi media sosial — belum dikumpulkan), dan **Kelas D** (survei dan wawancara primer BEKAL — belum dikumpulkan).

---

## Key Findings

- **Pengaduan resmi terkonsentrasi pada transaksi keuangan dan belanja daring:** Pada periode parsial `1 Jan–16 Nov 2026`, OJK APPK mencatat `110.345` pengaduan PUJK berizin yang `96,60%`-nya berasal dari *Fintech* (`44,86%`), Perbankan (`31,12%`), dan Pembiayaan (`20,62%`) (`OJK SP 247`). Pada periode `1 Jan–30 Nov 2026`, Satgas PASTI menerima `48.047` pengaduan entitas ilegal (`89,97%` pinjol ilegal) dan Kemendag menerima `3.207` pengaduan konsumen dengan `89,8%` terkait transaksi daring (`OJK SP 22`; `Kemendag SP 17 Des 2026`).
- **Penanganan penipuan transaksi menuntut kelengkapan bukti dan pelaporan paralel dalam waktu sempit:** Secara kumulatif `22 Nov 2024–30 Nov 2026`, IASC menerima `780.706` laporan yang melibatkan `1.583.947` rekening (`~2,03` rekening per laporan — laporan tidak sama dengan jumlah korban unik), memblokir `Rp950,98 miliar`, dan mengembalikan `Rp210,89 miliar` dari 24 bank (`22,18%` terhadap dana diblokir, bukan terhadap total kerugian korban yang tidak dipublikasikan) (`OJK SP 22` & `SP 247`).
- **Konteks akses digital Indonesia didominasi ponsel dan pendidikan SMA ke bawah:** Data Susenas BPS 2025 (Kelas A) menunjukkan `77,63%` penduduk usia 5+ mengakses internet, dengan `99,08%` melalui telepon seluler (kepemilikan komputer rumah tangga `19,94%`), `88,16%` berpendidikan SMA ke bawah, serta selisih perkotaan–perdesaan `12,58` pp (`82,72%` vs `70,14%`). Akses internet tidak diartikan sebagai literasi prosedur.
- **Audit 19 langkah prosedur mengungkap fragmentasi kanal dan risiko informasi usang:** Prosedur resmi menuntut hingga `8` kelengkapan bukti (`ISS-UANG-01`), hingga `6` kanal paralel (`ISS-KON-01`), dan `2–4` pengecualian krusial per skenario. Audit langsung juga menemukan PDF panduan BPJS bertanggal `2022-03-08` di tengah berlakunya Perpres No. 59 Tahun 2024, portal `kontak157.ojk.go.id` timeout, dan `korlantas.polri.go.id` gagal SSL.
- **Tiga kandidat MVP provisional terpilih sambil menunggu validasi pengguna primer:** Berdasarkan matriks kualitatif multi-kriteria dan *Governance Gate*, kandidat Tier 1 provisional adalah `ISS-UANG-01` (penipuan transaksi/IASC), `ISS-KES-01` (IGD JKN-KIS), dan `ISS-KON-01` (sengketa belanja daring/PMSE). Riset primer (`survei n = 100–150` dan `wawancara n = 6–8`) masih menjadi tahap berikutnya untuk memvalidasi pengalaman dan celah pemahaman pengguna.

Selengkapnya: [docs/research_report.md](docs/research_report.md).

---

## Research Visuals

### 1. Problem Landscape & Evidence Coverage
![Problem Landscape](assets/figures/problem-landscape.png)
*Cakupan bukti resmi lengkap tersedia pada kategori Uang & Transaksi serta Konsumen & Jasa; jumlah langkah audit (`n = 19`) bukan ukuran prevalensi nasional.*

### 2. Official Statistics Overview (Separated by Definition and Period)
![Official Evidence Overview](assets/figures/official-evidence-overview.png)
*Enam panel statistik resmi dipisahkan menurut satuan, kelas validitas, dan periode cakupan (parsial 2026 tidak dibandingkan langsung dengan tahun penuh 2025).*

### 3. Procedure Complexity Audit (Raw Structural Metrics)
![Procedure Complexity](assets/figures/procedure-complexity.png)
*Audit 9 skenario (`19` langkah) menampilkan tujuh indikator struktural asli dan profil risiko secara terpisah, disertai penandaan tegas pada skenario `NEEDS_EXPERT_REVIEW`.*

### 4. Evidence Triangulation Map
![Evidence Triangulation](assets/figures/evidence-triangulation.png)
*Tiga isu didukung multi-sumber resmi (statistik + prosedur), sementara klaim celah pemahaman pengguna (`TRI-09`) tetap berstatus hipotesis hingga survei primer dijalankan.*

### 5. Provisional MVP Prioritization Matrix (Qualitative)
![MVP Prioritization](assets/figures/mvp-prioritization.png)
*Seleksi MVP menggunakan matriks kualitatif multi-kriteria (tanpa skor komposit tak terkalibrasi) karena frekuensi pengalaman pengguna masih menunggu survei aktual (`n = 0`).*

---

## Methodology

Riset mengikuti alur berpagar: (1) *source audit* terhadap legalitas akses (`robots.txt`, SSL, login gate) dan kebaruan dokumen, (2) pengumpulan dokumen publik resmi tanpa scraping paksa maupun bypass, (3) ekstraksi verbatim dan validasi kualitas otomatis (`5/5` uji silang aritmetika, nol imputasi), (4) audit prosedur dan triangulasi lintas kelas validitas, serta (5) penyusunan matriks prioritas kualitatif setelah penghapusan skor numerik tak terkalibrasi. Rincian metode dan panduan reproduksi tersedia di [docs/methodology.md](docs/methodology.md).

---

## Research Outputs

| Output | File |
| :--- | :--- |
| Research Report | [docs/research_report.md](docs/research_report.md) |
| Methodology | [docs/methodology.md](docs/methodology.md) |
| Data Appendix | [docs/data_appendix.md](docs/data_appendix.md) |
| Limitations & Governance | [docs/limitations_and_governance.md](docs/limitations_and_governance.md) |
| References (APA 7) | [docs/references.md](docs/references.md) |
| Visualization Audit | [docs/visualization_audit.md](docs/visualization_audit.md) |
| Repository Audit | [docs/repository_audit.md](docs/repository_audit.md) |
| Source Register | [data/source_register.csv](data/source_register.csv) |
| Data Dictionary | [data/data_dictionary.md](data/data_dictionary.md) |
| Competition Appendix Package (ZIP) | [release/BEKAL_Research_Appendix.zip](release/BEKAL_Research_Appendix.zip) |

---

## Data Availability

- **Tersedia dan dapat diunduh langsung di repository:** Dataset olahan terverifikasi ([data/processed/official_statistics.csv](data/processed/official_statistics.csv), [data/processed/official_procedure_registry.csv](data/processed/official_procedure_registry.csv)), 5 workbook analisis (`data/analysis/`), instrumen riset lapangan (`data/instruments/`), dan log audit (`logs/`).
- **Dirujuk ke sumber asli (tidak didistribusikan ulang):** 24 berkas mentah PDF/HTML pihak ketiga (`~54 MB`, seperti publikasi penuh BPS, LKIP Kemenhub, panduan BPJS, dan siaran pers OJK/Kemendag) disimpan secara lokal untuk audit dan dirujuk melalui URL resmi serta checksum SHA-256 pada [data/source_register.csv](data/source_register.csv).
- **Belum tersedia / membutuhkan akses manual:** Dataset XLSX Satu Data Kemnaker dan PDF Laporan BPJS/Kemenkes 2025 (portal SPA), statistik pengaduan rinci Dukcapil 2025–2026 (`DATA_NOT_FOUND`), data Korlantas/IRSMS (gagal SSL / login), observasi manual YouTube (`n = 0`), serta data survei dan wawancara primer (`n = 0`).

---

## Research Limitations

- **Validasi pengguna primer belum dilaksanakan (`n = 0`):** Pengalaman nyata pengguna, kesenjangan pemahaman, dan kecocokan fitur *Tanya BEKAL* masih perlu diuji melalui survei skenario (`n = 100–150`) dan wawancara (`n = 6–8`).
- **Tiga langkah prosedur berstatus `NEEDS_EXPERT_REVIEW`:** Skenario `ISS-PEK-01` (2 langkah: UU 2/2004, PP 35/2021, PP 6/2025) dan `ISS-TRN-01` (1 langkah: detail LP dan Jasa Raharja) dikunci dari rilis panduan final hingga audit pasal lengkap selesai.
- **Ketersediaan data tidak seragam antar kategori dan periode:** Sebagian statistik resmi merupakan periode parsial 2026 (OJK, Kemendag) dan hanya mencerminkan kasus terlapor ke instansi, bukan prevalensi nasional.
- **Observasi media sosial bersifat eksploratif:** Protokol observasi manual `@hanifproduktif` (ketika dilaksanakan) hanya merupakan sampel non-probabilitas satu kanal dan tidak merepresentasikan masyarakat Indonesia.

Rincian lengkap dan tata kelola konten: [docs/limitations_and_governance.md](docs/limitations_and_governance.md).

---

## Repository Structure

```text
├── README.md
├── requirements.txt
├── assets/figures/       # 7 visualisasi final (5 tersemat di README, 2 pendukung laporan)
├── config/               # Taksonomi 6 kategori, codebook K1-K6, & konfigurasi riset
├── data/
│   ├── README.md         # Panduan isi direktori data & kebijakan arsip mentah lokal
│   ├── processed/        # Dataset statistik & prosedur resmi terverifikasi (CSV)
│   ├── analysis/         # 5 matriks analisis terintegrasi (XLSX)
│   ├── instruments/      # Instrumen survei, wawancara, bank skenario, & protokol manual
│   ├── source_register.csv
│   └── data_dictionary.md
├── docs/                 # Laporan riset, metodologi, lampiran, batasan, audit, & referensi
├── logs/                 # Log retrieval, ekstraksi, validasi QA, dan error teknis
└── scripts/              # Skrip validasi, pembuatan matriks, & visualisasi (relative path)
```

---

## References

Seluruh rujukan resmi terverifikasi dalam format APA 7 tersedia di [docs/references.md](docs/references.md).

---

## Usage & Attribution

Repository ini disusun untuk dokumentasi riset akademik dan lampiran evaluasi kompetisi UI/UX BEKAL. Seluruh data statistik, peraturan perundang-undangan, siaran pers, dan pedoman layanan yang dirujuk tetap menjadi hak milik serta berada di bawah ketentuan lembaga penerbit aslinya (OJK, BPS, Kementerian Perdagangan, Kementerian Perhubungan, Kementerian Dalam Negeri, BPJS Kesehatan, Kementerian Kesehatan, dan instansi terkait). Pengguna yang memanfaatkan ulang tabel olahan atau analisis wajib mempertahankan sitasi sumber asli, periode data, dan catatan keterbatasan metodologisnya.
