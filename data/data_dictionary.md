# Data Dictionary — BEKAL Research

Dokumen ini mendefinisikan struktur dataset olahan, register sumber, dan matriks analisis yang dipublikasikan pada repository BEKAL Research (tanggal cutoff verifikasi: `2026-12-22`).

---

## 1. `data/processed/official_statistics.csv`

- **Unit analisis:** Satu indikator statistik resmi per periode dan cakupan lembaga (`60` baris total: `52` `VERIFIED`, `1` `VERIFIED_WITH_NOTE`, dan `7` baris penanda kekosongan data tanpa nilai/imputasi).
- **Periode:** Campuran terpisah — Tahun Penuh `2024–2025` (BPS, Kemenhub, seri tahunan Satgas PASTI), Parsial `2026` (OJK APPK s.d. `16 Nov 2026`, Satgas PASTI & Kemendag s.d. `30 Nov 2026`), dan Kumulatif `22 Nov 2024–30 Nov 2026` (IASC).

| Kolom | Tipe | Definisi | Aturan Nilai Kosong & Catatan |
| :--- | :--- | :--- | :--- |
| `stat_id` | string | Pengenal unik indikator (`STAT-OJK-*`, `STAT-KMD-*`, `STAT-HUB-*`, `STAT-BPS-*`, `STAT-GAP-*`). | Wajib terisi, unik. |
| `source_id` | string | Kode sub-sumber audit awal (`SRC-02A` s.d. `SRC-11A`). | Terpetakan ke `data/source_register.csv`. |
| `validity_tier` | string | Kelas validitas sumber (`A - Primary official source` atau `B - Official secondary source`). | Kelas A dan B tidak dicampur dalam interpretasi. |
| `institution` | string | Nama lembaga resmi pemilik data. | Wajib terisi. |
| `bekal_category` | string | Salah satu dari 6 kategori BEKAL atau `Konteks Digital` / `Lintas Kategori`. | Konsisten dengan `config/categories.yaml`. |
| `indicator_group` | string | Kelompok tematik indikator (mis. `APPK Pengaduan`, `IASC Penipuan`, `Akses Digital`). | Mengelompokkan definisi yang sejenis. |
| `indicator_name` | string | Nama indikator sesuai dokumen asli. | Wajib terisi. |
| `value` | float / blank | Nilai numerik terverifikasi verbatim dari dokumen mentah. | Sengaja kosong pada `7` baris `STAT-GAP-*` (tanpa imputasi). |
| `unit` | string | Satuan baku (`pengaduan`, `layanan`, `laporan`, `rekening`, `miliar Rp`, `entitas`, `kejadian`, `sengketa`, `nomor telepon`, `persen`). | Satuan berbeda tidak digabung dalam satu sumbu grafik. |
| `denominator_or_base` | string | Penyebut atau basis penghitungan indikator. | Wajib dicantumkan agar persentase tidak menyesatkan. |
| `data_coverage_period` | string | Rentang waktu cakupan angka. | Memisahkan cutoff berbeda dalam dokumen yang sama. |
| `is_partial_year` | string | Penanda periode (`Tidak (Tahun Penuh ...)`, `Ya (Parsial 2026)`, `Kumulatif Multi-Tahun`, `Tidak Tersedia`). | Data parsial 2026 tidak dibandingkan langsung dengan tahun penuh 2025. |
| `publication_date` | date / text | Tanggal publikasi resmi dokumen sumber (`YYYY-MM-DD`). | Terpisah dari tanggal cakupan & akses. |
| `retrieval_date` | date | Tanggal pengumpulan/verifikasi (`2026-12-22`). | Format ISO `YYYY-MM-DD`. |
| `definition_and_scope` | string | Definisi indikator dan batasan interpretasi. | Menegaskan pemisahan `APPK != Satgas PASTI != IASC != korban unik`. |
| `source_document` | string | Nama dokumen dan nomor halaman sumber. | Memudahkan audit ulang dokumen asli. |
| `source_url` | URL | Tautan resmi dokumen/halaman sumber (`https://`). | Terverifikasi HTTP 200 saat pengambilan. |
| `raw_file_path` | string | Lokasi arsip mentah internal (`internal_raw_data/...`). | Disimpan lokal untuk audit; tidak diunggah ulang ke GitHub publik. |
| `verification_status` | enum | `VERIFIED`, `VERIFIED_WITH_NOTE`, `NEEDS_MANUAL_DOWNLOAD_SPA`, `NEEDS_ACCESS`, atau `DATA_NOT_FOUND`. | `VERIFIED_WITH_NOTE` mencatat koreksi audit typo narasi LKIP Kemenhub hal. 89 (`98,841` vs tabel `89,248%`). |
| `methodology_note` | string | Catatan uji aritmetika atau batasan khusus indikator. | Mencatat larangan perbandingan tidak setara. |

---

## 2. `data/processed/official_procedure_registry.csv`

- **Unit analisis:** Satu langkah prosedur operasional resmi (`19` baris pada `9` skenario lintas `6` kategori BEKAL).
- **Status verifikasi:** `11` `VERIFIED`, `5` `VERIFIED_WITH_NOTE`, dan `3` `NEEDS_EXPERT_REVIEW` (`ISS-PEK-01` langkah 1–2; `ISS-TRN-01` langkah 1).

| Kelompok Kolom | Kolom | Definisi & Aturan Cleaning |
| :--- | :--- | :--- |
| Identifikasi | `issue_id`, `category`, `situation`, `action_step_number` | Kode skenario unik, 6 kategori baku BEKAL, deskripsi situasi, dan nomor urut langkah (integer). |
| Substansi Panduan | `right_or_option`, `action_step`, `required_document`, `responsible_institution`, `official_channel` | Hak/pilihan, langkah tindakan, syarat dokumen/bukti, instansi berwenang, dan kanal resmi (utama & cadangan). |
| Parameter Layanan | `fee_if_published`, `processing_time_if_published`, `exception`, `geographic_scope` | Biaya & estimasi waktu diisi eksplisit *"Tidak dinyatakan pada sumber"* bila tidak dipublikasikan; syarat pengecualian & variasi daerah tidak boleh dihilangkan. |
| Ketertelusuran | `source_title`, `source_url`, `regulation_number`, `effective_date`, `source_publication_date`, `retrieval_date`, `last_verified_date`, `verification_status`, `reviewer_note` | Jejak regulasi & tanggal verifikasi penuh. Baris `NEEDS_EXPERT_REVIEW` dilarang dijadikan konten final. |

---

## 3. `data/source_register.csv`

- **Unit analisis:** Satu sumber utama atau kelompok dokumen sumber (`16` entri) yang mencakup seluruh sumber terpakai dan sumber tertunda/terblokir.
- **Kolom (`15` kolom):** `source_id`, `institution`, `title`, `url`, `document_type`, `publication_date`, `data_period`, `retrieval_date`, `data_scope`, `indicator`, `unit`, `local_file`, `access_method`, `verification_status`, `publication_permission_note`.

---

## 4. Matriks Analisis (`data/analysis/*.xlsx`)

| Berkas | Unit Analisis | Isi Utama | Catatan Metodologis |
| :--- | :--- | :--- | :--- |
| `problem_landscape_matrix.xlsx` | 6 kategori BEKAL + 6 indikator konteks BPS | Pemetaan ketersediaan statistik resmi, prosedur resmi, eksplorasi YouTube, riset primer, & kesenjangan tiap kategori. | Memisahkan kelas validitas `A/B`, `C`, dan `D`. |
| `evidence_triangulation_matrix.xlsx` | 10 klaim/isu (`TRI-01..10`) | Triangulasi lintas 5 pilar bukti dengan status `SUPPORTED BY MULTIPLE SOURCES`, `SUPPORTED BY ONE SOURCE`, `INSUFFICIENT EVIDENCE`, `HYPOTHESIS`, atau `CONTRADICTED`. | Bobot bukti antar-pilar tidak disamaratakan. |
| `procedure_complexity_matrix.xlsx` | 9 skenario (`19` langkah) + sheet khusus 3 langkah `NEEDS_EXPERT_REVIEW` | Nilai mentah 7 variabel struktural (*langkah tercatat, dokumen, instansi, kanal, variasi wilayah, pengecualian, titik keputusan*) dan profil risiko terpisah. | Tidak memakai indeks komposit numerik tak terkalibrasi; memakai profil kualitatif berbasis angka mentah. |
| `mvp_prioritization_matrix.xlsx` | 9 skenario kandidat MVP | Matriks prioritas kualitatif multi-kriteria (kekuatan bukti statistik, status gate prosedur, beban struktural, profil risiko, `Frequency = Belum Diukur`). | Skor komposit numerik lama dihapus pada audit Phase B; keputusan bersifat **provisional** sampai data survei terkumpul. |
| `research_to_design_traceability.xlsx` | 7 jalur desain (`R2D-01..07`) | Pemetaan *Temuan/Bukti → Kebutuhan Pengguna → Problem Statement → Design Requirement → Fitur BEKAL → Metrik Keberhasilan → Status Validasi*. | Memisahkan fitur berbasis bukti resmi (`R2D-01..05`) dari hipotesis fitur (`R2D-06..07`). |

---

## 5. Dataset Belum Tersedia (*Pending* — Tidak Dibuat Berkas Kosong)

Dataset berikut belum dipublikasikan di `data/processed/` karena pengumpulan nyata belum dilakukan (`n = 0`):
- **Observasi Manual YouTube `@hanifproduktif`** (protokol & kode `K1–K6` tersedia di `data/instruments/youtube_observation_protocol.md` & `config/coding_framework.yaml`).
- **Survei Primer & Wawancara BEKAL** (instrumen & bank 4 skenario terverifikasi tersedia di `data/instruments/`).
- **Dataset XLSX Satu Data Kemnaker** (panduan unduh manual di `data/instruments/kemnaker_spa_download_guide.md`).
