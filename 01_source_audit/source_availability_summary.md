# Ringkasan Audit Ketersediaan Sumber (Phase 1 — Source Audit)

- **Produk:** BEKAL (*Everyday Situational Action Guide* — `#life-hack hidupnya orang WNI`)
- **Tanggal Eksekusi & Cutoff Audit (*Retrieval Date*):** 22 Desember 2026 (`2026-12-22`, WIB)
- **Status Fase:** `PHASE 1 — SOURCE AUDIT` (Belum dilakukan pengumpulan data mentah massal, scraping, maupun pemodelan temuan riset)
- **Berkas Utama Terkait:**
  - [source_availability_audit.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/01_source_audit/source_availability_audit.xlsx)
  - [source_priority_matrix.png](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/01_source_audit/source_priority_matrix.png)
  - [sources.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/sources.yaml)
  - [retrieval_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/retrieval_log.csv) & [error_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/error_log.csv)

---

## 1. Ringkasan Eksekutif Audit

**FACT:** Pada 22 Desember 2026, seluruh 11 sumber target (dipecah menjadi 19 sub-sumber operasional berdasarkan perbedaan status akses/format, ditambah 1 entri placeholder riset primer `SRC-12`, total **20 entri**) telah diaudit melalui pengujian HTTP/HTTPS langsung, pemeriksaan `robots.txt`, pemeriksaan status login/API, serta verifikasi metadata dokumen resmi.

Distribusi status ketersediaan dari **20 entri** (19 sub-sumber eksternal + 1 placeholder riset primer):

| Status Ketersediaan | Jumlah Entri | Kode Sumber |
| :--- | :---: | :--- |
| **Tersedia** | 7 | `SRC-02A`, `SRC-02B`, `SRC-03B`, `SRC-05A`, `SRC-08`, `SRC-09A`, `SRC-11A` |
| **Tersedia Sebagian** | 6 | `SRC-03A`, `SRC-04A`, `SRC-04B`, `SRC-06`, `SRC-07`, `SRC-09B` |
| **Perlu Izin** | 3 | `SRC-01` (YouTube API Key), `SRC-10B` (IRSMS Login), `SRC-11B` (BPS WebAPI Key) |
| **Tidak Dapat Diakses** | 2 | `SRC-02C` (Kontak 157 Timeout), `SRC-10A` (Korlantas SSL Error) |
| **Tidak Ditemukan** | 2 | `SRC-05B` (Statistik Pengaduan Rinci Dukcapil 2025–2026 `DATA NOT FOUND`), `SRC-12` (Riset Primer BEKAL — belum dikumpulkan) |

*Komposisi kelas validitas (n = 20 entri): Kelas A = 13 entri, Kelas B = 5 entri, Kelas C = 1 entri, Kelas D = 1 entri.*

---

## 2. Tabel Ringkas Ketersediaan Data (11 Sumber Target + Riset Primer)

Semua tanggal dipisahkan menjadi **Publication Date**, **Data Coverage Period**, dan **Retrieval Date (`2026-12-22`)**. Kelas validitas **A–E** tidak dicampur.

| ID | Sumber & Instansi | Kelas | Kategori BEKAL | Periode Data (*Coverage*) | Tgl Publikasi | Format | Unduh / Tanpa Login | Status |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **SRC-01** | YouTube `@hanifproduktif` (Muhammad Hanif / YouTube) | **C** | Lintas 6 Kategori | Target 12 bln terakhir (Des 2025–Des 2026); belum diambil | Berkelanjutan (aktif 2026) | API JSON / Manual | Tidak tanpa API Key / Sebagian | **Perlu Izin** |
| **SRC-02A** | OJK — Siaran Pers RDKB Nov 2026 (`SP 247`) & APPK | **B** | Uang & Transaksi | 1 Jan–16 Nov 2026 (APPK, **PARSIAL 2026**); 1 Jan–30 Nov 2026 (Satgas PASTI, **PARSIAL 2026**) | `2026-12-08` | HTML, PDF | Ya (PDF langsung) / Ya | **Tersedia** |
| **SRC-02B** | OJK — Siaran Pers Satgas PASTI (`SP 22`) & Portal IASC / SIPASTI | **B** | Uang & Transaksi | Satgas PASTI: Jan–Nov 2026 (**PARSIAL**); IASC: kumulatif 22 Nov 2024–30 Nov 2026 | `2026-12-17` (`SP 22`), `2026-12-02` (`SP 20`) | HTML, PDF | Ya (PDF langsung) / Ya | **Tersedia** |
| **SRC-02C** | OJK — Portal APPK / Kontak 157 (`kontak157.ojk.go.id`) | **A** | Uang & Transaksi | Tidak dapat diverifikasi (`ConnectTimeout`) | N/A | HTML (portal) | Tidak / N/A | **Tidak Dapat Diakses** |
| **SRC-03A** | Kemendag — Siaran Pers Pengaduan Konsumen PKTN | **B** | Konsumen & Jasa | Jan–Nov 2026 (**PARSIAL 11 bln 2026**) | `2026-12-17` | HTML, PDF* | Ya (Manual; `robots.txt` blokir crawler `/*.pdf$`) / Ya | **Tersedia Sebagian** |
| **SRC-03B** | Kemendag — Portal PKTN (SIMPKTN, ODR, Konsultasi Online) | **A** | Konsumen & Jasa | Berlaku 2026 | Tidak tercantum | HTML | Tidak (halaman kanal/prosedur) / Ya | **Tersedia** |
| **SRC-04A** | Satu Data Kemnaker — Perselisihan Mediator HI (`ID 4096/4099`, `3020`, `3893`) | **A** | Pekerjaan | Okt 2026 (`4096/4099`, bulanan/**PARSIAL**); seri 2025 (`3020/3893`) wajib cek di browser SPA | SPA (terindeks akhir 2026) | React SPA, XLSX, PDF | Perlu verifikasi unduh via browser / Perlu verifikasi SSO | **Tersedia Sebagian** |
| **SRC-04B** | Satu Data Kemnaker — Tenaga Kerja Ter-PHK JKP (`ID 4115`) | **A** | Pekerjaan | Jan–Nov 2026 (**PARSIAL 11 bln 2026**, dinamis 6 bln) | SPA (terindeks Des 2026) | React SPA, XLSX, PDF | Perlu verifikasi unduh via browser / Perlu verifikasi SSO | **Tersedia Sebagian** |
| **SRC-05A** | Dukcapil Kemendagri — Prosedur Layanan KTP-el, KK, Akta, Pengaduan | **A** | Administrasi | Berlaku 2026 (silang Permendagri) | Tidak tercantum | HTML | Tidak (teks prosedur) / Ya | **Tersedia** |
| **SRC-05B** | Dukcapil Kemendagri — Statistik Pengaduan Rinci (KTP/KK/Akta/Hilang) | **B** | Administrasi | **2025–2026: DATA NOT FOUND** (hanya artikel Halo Dukcapil kumulatif 2017–2024) | `2024-09-05` (artikel lama) | HTML (narasi lama) | Tidak / Ya | **Tidak Ditemukan** |
| **SRC-06** | SP4N-LAPOR! — Dashboard Statistik `[BETA]` (`s4p4n.lapor.go.id`) | **A** | Lintas Kategori *(bukan Dukcapil)* | Berjalan s.d. `2026-12-22 00:32 WIB` (filter periode cek di Phase 2) | Pembaruan berkala (`2026-12-22`) | HTML (grafik JS `[BETA]`) | Tidak tanpa login (ekspor Excel dilaporkan butuh akun) / Sebagian | **Tersedia Sebagian** |
| **SRC-07** | BPJS Kesehatan — Hak/Kewajiban, Prosedur JKN, & Statistik Peserta | **A** | Kesehatan | Prosedur: 2026; Statistik peserta (terindeks Public Expose): akhir 2025 | Sitemap `2024-02-12`; Public Expose `2026` | PDF, HTML (SPA `#/...`) | Sebagian (PDF Hak & Kewajiban langsung; PDF Laporan perlu telusur SPA) / Ya | **Tersedia Sebagian** |
| **SRC-08** | Kemenkes — Profil Kesehatan Indonesia 2025 & Regulasi JDIH | **A** | Kesehatan | Tahun penuh 2025 (Profil 2025); Regulasi JDIH (cek status berlaku) | `2026-09-01` (Profil 2025) | PDF, HTML | Ya (bebas login) / Ya | **Tersedia** |
| **SRC-09A** | Kemenhub — PPID LKIP Kemenhub Tahun 2025 | **B** | Transportasi | Tahun penuh 2025 | `2026-08-31` | PDF (5,86 MB) | Ya (langsung HTTP 200) / Ya | **Tersedia** |
| **SRC-09B** | Kemenhub — Portal Data Sektoral HUBNET | **A** | Transportasi | Contoh ID 1103: `2024` (cek ketersediaan 2025–2026) | `2024-07-16` (ID 1103) | HTML (repositori) | Perlu verifikasi (menu Login ada) / Sebagian | **Tersedia Sebagian** |
| **SRC-10A** | Korlantas Polri — Situs Utama & `/statistik-laka/` | **A** | Transportasi | Tidak dapat diverifikasi (`SSLCertVerificationError`) | N/A | HTML (gagal SSL) | Tidak / Gagal SSL | **Tidak Dapat Diakses** |
| **SRC-10B** | Korlantas Polri — IRSMS (`irsms.korlantas.polri.go.id`) | **A** | Transportasi | Terproteksi login (`/login`) | N/A | Web App Login-Gated | Tidak / Tidak (Wajib Login) | **Perlu Izin** |
| **SRC-11A** | BPS — Statistik Telekomunikasi Indonesia 2025 (& 2024) | **A** | Konteks Digital | Tahun penuh 2025 (Susenas/Podes 2025) | `2026-08-31` (edisi 2025) | PDF, HTML | Ya (`webapi.bps.go.id/download.php`, bebas login) / Ya | **Tersedia** |
| **SRC-11B** | BPS — WebAPI (`webapi.bps.go.id`) | **A** | Konteks Digital | Multi-tahun s.d. 2026 | Berkelanjutan | API (JSON) | Ya dengan API Key / Tidak (butuh `BPS_API_KEY`) | **Perlu Izin** |
| **SRC-12** | Riset Primer Tim BEKAL (Survei & Wawancara) | **D** | Lintas 6 Kategori | Belum dilaksanakan | Belum tersedia | CSV, XLSX, MD (template) | Internal (menunggu pengumpulan nyata) | **Tidak Ditemukan** |

---

## 3. Klasifikasi Temuan Audit Berdasarkan Ketersediaan & Format

### 3.1 Data Paling Aktual yang Ditemukan (Cutoff 22 Desember 2026)
- **OJK Satgas PASTI & IASC (`SP 22/STPASTI/XII/2026`)**: terbit **17 Desember 2026**, mencakup data Satgas PASTI **Januari–November 2026 (parsial)** dan capaian kumulatif IASC **22 November 2024–30 November 2026**.
- **Kemendag Ditjen PKTN Siaran Pers**: terbit **17 Desember 2026 (20:00 WIB)**, mencakup **Januari–November 2026 (parsial 11 bulan)** — 3.207 pengaduan konsumen (89,8% transaksi daring).
- **OJK RDKB November 2026 (`SP 247/DKPU/OJK/XII/2026`)**: terbit **8 Desember 2026**, mencakup layanan & pengaduan APPK **1 Januari–16 November 2026 (parsial)**.
- **SP4N-LAPOR! Dashboard `[BETA]` (`s4p4n.lapor.go.id`)**: pembaruan sistem tercatat **22 Desember 2026, 00:32:23 WIB**.
- **Satu Data Kemnaker**: dataset Mediator HI **Oktober 2026** (`ID 4096/4099`) dan PHK JKP **Januari–November 2026** (`ID 4115`, dinamis hingga 6 bulan pasca-PHK).
- **Data Tahunan Penuh 2025 Terbaru** (aman untuk baseline tahunan penuh tanpa bias parsial):
  - **Kemenkes — Profil Kesehatan Indonesia 2025**: terbit **1 September 2026**.
  - **BPS — Statistik Telekomunikasi Indonesia 2025**: terbit **31 Agustus 2026**.
  - **Kemenhub — LKIP Kemenhub 2025**: diunggah/terbit **31 Agustus 2026**.

> [!IMPORTANT]
> **Aturan Kebaruan Data:** Seluruh statistik parsial tahun berjalan 2026 (OJK APPK s.d. 16 Nov 2026, Satgas PASTI s.d. 30 Nov 2026, Kemendag Jan–Nov 2026, Kemnaker Okt 2026 / Jan–Nov 2026) **dilarang dibandingkan secara langsung** dengan angka satu tahun penuh 2025 tanpa penyelarasan periode atau catatan eksplisit.

### 3.2 Data yang Dapat Diunduh Langsung Tanpa Login
1. **OJK RDKB Nov 2026 PDF (`SP 247`)** — HTTP 200 langsung.
2. **OJK Satgas PASTI & IASC PDF (`SP 22`, 17 Des 2026)** — HTTP 200 langsung.
3. **BPS Statistik Telekomunikasi Indonesia 2025 PDF** — tautan `webapi.bps.go.id/download.php` terbuka tanpa login.
4. **Kemenhub LKIP 2025 PDF (5,86 MB)** — HTTP 200 langsung di `ppid.dephub.go.id`.
5. **Kemenkes Profil Kesehatan Indonesia 2025 & JDIH PDF** — tombol unduh publik & PDF JDIH HTTP 200 tanpa login.
6. **BPJS Kesehatan PDF Hak & Kewajiban Peserta** — HTTP 200 langsung (`uploads/information/...pdf`).
7. **Kemendag Siaran Pers 17 Des 2026 PDF** — tautan publik tersedia untuk unduh **manual** via browser, **TIDAK** untuk crawler otomatis (`robots.txt` melarang `/*.pdf$`).

### 3.3 Data yang Hanya Tersedia dalam Laporan / Narasi / SPA / Dashboard
- **OJK (APPK, Satgas PASTI, IASC)** & **Kemendag (PKTN)**: statistik berada di dalam teks/PDF siaran pers (bukan dataset mentah CSV/XLSX); tidak tersedia rincian lengkap per sub-masalah di luar yang disebutkan narasi.
- **Satu Data Kemnaker (`4096`, `4099`, `3020`, `3893`, `4115`)**: file `.xlsx`/`.pdf` terindeks di portal, namun situs berupa **Client-Side React SPA** sehingga perlu dibuka di browser (atau verifikasi manual) untuk mengonfirmasi judul seri 2025 penuh, memeriksa apakah bebas SSO, dan mengunduh file `.xlsx`.
- **BPJS Kesehatan**: portal utama berupa **SPA hash-routing (`#/...`)** sehingga dokumen PDF *Laporan Pengelolaan Program / Public Expose 2025* perlu diambil melalui penelusuran menu Informasi Publik di browser.
- **SP4N-LAPOR! (`s4p4n.lapor.go.id/statistik/*`)**: data tampil dalam grafik interaktif HTML/JS `[BETA]` tanpa tombol ekspor spreadsheet publik tanpa login (`www.lapor.go.id/statistik` sendiri mengembalikan HTTP 404).
- **Kemenhub HUBNET**: repositori menampilkan deskripsi dataset dan tombol `Login`; tautan unduhan file tidak terekspos di HTML statis.

### 3.4 Data yang Tidak Ditemukan (`DATA NOT FOUND`)
1. **Statistik Pengaduan Rinci Dukcapil 2025–2026 (`SRC-05B`)**: Tidak ditemukan statistik publik terbaru yang merinci pengaduan KTP-el, KK, Akta, perubahan data, dan dokumen hilang. Yang ditemukan hanya statistik demografi penduduk (`/statistik_kependudukan_provinsi`) dan artikel berita historis Halo Dukcapil tertanggal **5 September 2024** (angka kumulatif 7 tahun `>7,8 juta tiket` tanpa rincian jenis dokumen). **Jangan digantikan dengan angka agregat SP4N-LAPOR!.**
2. **Data Riset Primer BEKAL (`SRC-12`)**: Belum ada data survei maupun wawancara aktual (dilarang membuat responden sintetis/dummy).

### 3.5 Data yang Tidak Dapat Diakses / Kendala Teknis
1. **`korlantas.polri.go.id` & `/statistik-laka/` (`SRC-10A`)**: Gagal diakses aman karena `SSLCertVerificationError`. (`eppid.polri.go.id/news/detail/8792` juga intermiten: HTTP 200 lalu `ConnectTimeout`).
2. **`kontak157.ojk.go.id` (`SRC-02C`)**: `ConnectTimeout` pada pengujian 22 Desember 2026.
3. **`menpan.go.id` (rilis SP4N-LAPOR! 2025)**: `SSLCertVerificationError`.
4. **`dukcapil.kemendagri.go.id/page/read/akta-kelahiran`** & **`ppid.dephub.go.id/informasi-berkala/index`**: `ConnectTimeout` intermiten (halaman lain di domain yang sama berhasil HTTP 200).
5. **`portaldata.kemenhub.go.id`**: `NameResolutionError` (domain tidak aktif; portal aktif adalah `hubnet.dephub.go.id`).
6. **Chrome DevTools (`localhost`)**: Tidak tersambung (`DevToolsActivePort` tidak ditemukan) sehingga audit render browser SPA belum dapat dijalankan otomatis.

### 3.6 Data yang Membutuhkan Izin / Kredensial / Kebijakan Khusus
1. **YouTube `@hanifproduktif` (`SRC-01`)**: `robots.txt` YouTube melarang `/api/`, `/comment`, `/feeds/videos.xml`, `/get_video_info` dan ToS melarang scraping HTML. Akses sah memerlukan **`YOUTUBE_API_KEY`** (YouTube Data API v3, dengan kepatuhan aturan refresh/hapus maks. 30 hari kalender) ATAU **observasi manual terstruktur** oleh peneliti tanpa crawler.
2. **Korlantas IRSMS (`SRC-10B`)**: Wajib login (`https://irsms.korlantas.polri.go.id/login`); dilarang mencoba masuk/bypass — gunakan alternatif sah (LKIP Kemenhub 2025, BPS, EPPID Polri, & regulasi UU 22/2009 LLAJ).
3. **BPS WebAPI (`SRC-11B`)**: Memerlukan pendaftaran akun developer & **`BPS_API_KEY`** (opsional karena PDF publikasi BPS sudah bebas diunduh di `SRC-11A`).
4. **Kemendag `*.pdf` (`SRC-03A`)**: `robots.txt` domain utama melarang crawler otomatis pada `/*.pdf$`; ambil teks dari halaman HTML resmi atau unduh PDF secara manual oleh pengguna.

---

## 4. Rekomendasi Sumber Prioritas & Rencana Phase 2 (Data Collection)

### Prioritas Utama (P1 — Siap Diambil pada Phase 2)
1. **Uang & Transaksi:** Unduh & ekstrak resmi PDF OJK `SP 247` (RDKB Nov 2026) dan `SP 22` (Satgas PASTI & IASC 17 Des 2026) + dokumentasi alur `iasc.ojk.go.id` + regulasi `POJK 22/2023`.
2. **Konteks Digital:** Unduh PDF BPS *Statistik Telekomunikasi Indonesia 2025* (rilis 31 Agu 2026) + ekstrak tabel indikator akses internet/seluler/wilayah/umur.
3. **Konsumen & Jasa:** Ambil teks HTML resmi Siaran Pers Kemendag 17 Des 2026 (patuh `robots.txt`) + dokumentasi kanal `SIMPKTN`, `ODR`, `Konsultasi Online` + silang UU 8/1999 & PP 80/2019 PMSE.
4. **Kesehatan:** Unduh PDF Kemenkes *Profil Kesehatan Indonesia 2025* (terbit 1 Sep 2026) + PDF Hak & Kewajiban BPJS Kesehatan + verifikasi regulasi terbaru (`Perpres 82/2018` jo. `Perpres 59/2024`, `Permenkes 47/2018`).
5. **Administrasi:** Ambil halaman prosedur resmi Dukcapil (KTP-el, KK, Pengaduan, retry Akta Kelahiran) + silang `Perpres 96/2018` & `Permendagri 108/2019` (sambil menandai statistik pengaduan rinci sebagai `DATA NOT FOUND`).
6. **Transportasi:** Unduh PDF resmi *LKIP Kemenhub 2025* (31 Agu 2026) + regulasi LLAJ (`UU 22/2009`) & santunan kecelakaan resmi sebagai alternatif sah untuk Korlantas/IRSMS.
7. **Pekerjaan (via Browser/Manual):** Unduh file `.xlsx` resmi Satu Data Kemnaker (`ID 4096/4099` Mediator Okt 2026, `ID 4115` PHK Jan–Nov 2026, dan verifikasi seri tahunan 2025 `3020`/`3893`).
8. **Eksplorasi YouTube (`SRC-01`) & Instrumen Primer (`SRC-12`):** Menunggu keputusan pengguna terkait penyediaan `YOUTUBE_API_KEY` vs observasi manual, serta penyusunan instrumen survei/wawancara & template kosong pada Phase 2.
