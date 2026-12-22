# Keterbatasan Data, Bias Sumber, & Risiko Interpretasi (Bagian I)

- **Tanggal Audit:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Rujukan QA:** [data_quality_report.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/06_reports/data_quality_report.md), [error_log.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/08_logs/error_log.csv)

---

## 1. Status Data yang Belum Tersedia (Tidak Diimputasi)

| Kelompok Gap | Status | Cakupan yang Hilang | Dampak terhadap Kesimpulan |
| :--- | :---: | :--- | :--- |
| **Survei Primer BEKAL (`n = 0`)** | `PENDING DATA` | Pengalaman aktual responden, `Perceived` vs `Objective` vs `Action Confidence`, serta dimensi `Frequency` MVP. | Validasi kebutuhan pengguna **belum selesai**; peringkat MVP bersifat **provisional**; Visual 6 tidak dibuat. |
| **Wawancara Mendalam (`n = 0`)** | `PENDING DATA` | Hambatan pencarian/verifikasi informasi (`RQ5`) & umpan balik kualitatif atas *Tanya BEKAL*. | Kebutuhan fitur triage kontekstual masih berstatus **HYPOTHESIS**. |
| **Observasi Manual YouTube `@hanifproduktif` (`n = 0`)** | `PENDING DATA` | Maks. `12` video & `~240` komentar teranonimisasi untuk coding `K1–K6`. | Pola pertanyaan audiens & pengecualian (`K3`) belum teramati; Visual 3–4 tidak dibuat. |
| **Satu Data Kemnaker (`XLSX`)** | `NEEDS_MANUAL_DOWNLOAD_SPA` | Dataset Mediator HI (`ID 4096/4099`, `3020/3893`) & PHK JKP (`ID 4115`). | Kategori **Pekerjaan** belum memiliki statistik resmi Kelas A di tabel terproses. |
| **BPJS Kesehatan & Kemenkes `2025` (`PDF`)** | `NEEDS_MANUAL_DOWNLOAD_SPA` | Laporan Pengelolaan Program BPJS 2025 (SPA) & Profil Kesehatan Kemenkes 2025 (`s.kemkes.go.id` timeout). | Kategori **Kesehatan** saat ini bertumpu pada 1 pilar (prosedur/regulasi). |
| **Statistik Pengaduan Rinci Dukcapil `2025–2026`** | `DATA_NOT_FOUND` | Rincian pengaduan KTP-el, KK, Akta, dokumen hilang. | Tidak boleh disubstitusi dengan agregat SP4N-LAPOR!; kategori **Administrasi** hanya memiliki 1 pilar resmi. |
| **Korlantas Polri / IRSMS & SP4N-LAPOR! Ekspor** | `NEEDS_ACCESS` | `korlantas.polri.go.id` (`SSLError`), `irsms` (wajib login), `eppid` (`Invalid Date` SPA kosong), `s4p4n` (grafik AJAX tanpa tabel statis), `menpan.go.id` (`SSLError`). | Rincian kecelakaan jalan raya tingkat mikro & prosedur LP/Jasa Raharja belum terverifikasi penuh. |

---

## 2. Tiga Langkah Prosedur `NEEDS_EXPERT_REVIEW` (Dilarang Jadi Konten Final)

Sesuai standar integritas dan keselamatan BEKAL, 3 dari 19 langkah prosedur **dikunci** dan **tidak boleh dipublikasikan sebagai panduan final**:
1. **`ISS-PEK-01` Langkah 1 (`Pekerjaan` — Perundingan Bipartit):** URL `UU 2/2004` & `PP 35/2021` terverifikasi HTTP 200, namun naskah PDF pasal lengkap terkait batas waktu 30 hari kerja & formula pesangon belum diunduh/diaudit.
2. **`ISS-PEK-01` Langkah 2 (`Pekerjaan` — Mediasi Disnaker & Klaim JKP):** `PP No. 6 Tahun 2025` (berlaku `2025-02-07`) mengubah ketentuan `PP 37/2021` terkait syarat iuran & kedaluwarsa klaim JKP; naskah PDF pasal lengkap wajib diaudit agar tidak mengutip aturan lama.
3. **`ISS-TRN-01` Langkah 1 (`Transportasi` — Kecelakaan Lalu Lintas):** Prinsip darurat `119/110` & `UU 22/2009` teridentifikasi, tetapi rincian pembuatan Laporan Polisi (LP) dan klaim santunan Jasa Raharja belum terverifikasi sumber primer Korlantas.

---

## 3. Bias Sumber & Perbedaan Cakupan Periode

1. **Bias Pelaporan Lembaga (*Reporting Bias*):** Statistik OJK APPK (`110.345`), Satgas PASTI (`48.047`), IASC (`780.706`), dan Kemendag (`3.207`) hanya mencatat **kasus yang dilaporkan ke kanal resmi**, bukan seluruh kejadian di masyarakat (*under-reporting* pada warga yang tidak melapor, sekaligus potensi pelaporan berulang di lebih dari satu kanal).
2. **Ketidaksebandingan Periode (*Period Mismatch*):**
   - Data OJK & Kemendag mencakup **periode parsial 2026** (bahkan di dalam 1 dokumen `OJK SP 247` terdapat 4 tanggal cutoff berbeda: `6 Nov`, `16 Nov`, `23 Nov`, dan `30 Nov 2026`).
   - Data BPS & Kemenhub mencakup **tahun penuh 2025**.
   - Data IASC mencakup **kumulatif 24 bulan (`22 Nov 2024–30 Nov 2026`)**.
   - Membandingkan angka-angka ini secara langsung sebagai perbandingan tahunan adalah **keliru secara metodologis**.
3. **Keterbatasan Sampling Non-Probabilitas (Saat Data YouTube & Survei Masuk Nanti):**
   - Komentar YouTube `@hanifproduktif` mencerminkan audiens satu kanal edukasi digital yang aktif berkomentar, **bukan** masyarakat Indonesia.
   - Survei BEKAL (`n = 100–150`, *purposive/quota sampling*) bersifat eksploratif dan **tidak** dapat digeneralisasi sebagai prevalensi nasional.

---

## 4. Risiko Perubahan Regulasi & Keusangan Dokumen

- **Dokumen Resmi Berusia Lama:** PDF *Panduan Layanan JKN-KIS* yang tersedia di situs resmi BPJS Kesehatan memiliki metadata pembuatan `2022-03-08`, sedangkan pemerintah telah menerbitkan `Perpres No. 59 Tahun 2024` (pengaturan KRIS). Seluruh ketentuan kelas rawat & selisih tarif poli eksekutif (`Rp400.000/episode` di PDF 2022) ditandai `VERIFIED_WITH_NOTE` hingga diverifikasi terhadap aturan 2026.
- **Kegagalan Infrastruktur Kanal Resmi:** Timeout pada `kontak157.ojk.go.id` dan `SSLError` pada `korlantas.polri.go.id` per `2026-12-22` membuktikan tautan pemerintah dapat tidak stabil sewaktu-waktu.
- **Kesalahan Tik dalam Dokumen Sumber Resmi:** Terbukti pada LKIP Kemenhub 2025 hal. 89 (`98,841` vs tabel resmi `89,248%`), menegaskan bahwa ekstraksi data resmi wajib selalu disertai *arithmetic cross-check*.

---

## 5. Daftar Risiko Interpretasi yang Dilarang dalam Proposal Lomba

Tim BEKAL **dilarang keras** menuliskan klaim berikut dalam deck atau proposal:
1. ❌ *"Sebanyak 780.706 masyarakat Indonesia menjadi korban penipuan."* → **Benar:** `780.706` adalah jumlah **laporan** yang masuk ke IASC (melibatkan `1.583.947` rekening; `1` laporan rata-rata `2,03` rekening; laporan ≠ korban unik).
2. ❌ *"Tingginya 110.345 pengaduan APPK membuktikan masyarakat tidak memahami prosedur."* → **Benar:** Angka pengaduan menunjukkan volume sengketa/keluhan tercatat, **bukan** skor pemahaman prosedur.
3. ❌ *"Karena 77,63% penduduk sudah mengakses internet, masyarakat siap memakai aplikasi panduan birokrasi."* → **Benar:** Akses internet (terutama ponsel `99,08%`) **tidak** sama dengan literasi digital maupun pemahaman prosedur hukum.
4. ❌ *"Kebutuhan pengguna BEKAL telah tervalidasi penuh."* → **Benar:** Bukti masalah resmi dan kompleksitas prosedur telah terverifikasi, **tetapi validasi empiris kebutuhan dan pemahaman pengguna menunggu hasil survei (`n = 100–150`) dan wawancara (`n = 6–8`).**
