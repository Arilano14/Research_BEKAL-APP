# Panduan Pemeriksaan & Unduhan Manual SPA — Satu Data Kemnaker & BPJS Kesehatan

- **Status Saat Ini:** `NEEDS_MANUAL_DOWNLOAD_SPA` (Situs menggunakan Client-Side SPA React/Angular dan Chrome remote debugging tidak diaktifkan sesuai persetujuan).
- **Aturan Integritas:** Jangan membuat angka perkiraan. Setelah file `.xlsx` / `.pdf` resmi diunduh manual oleh tim ke folder `internal_raw_data/`, jalankan `scripts/data_processing/inspect_kemnaker_xlsx.py` untuk inspeksi struktur sheet, header, periode, nilai kosong, dan definisi indikator sebelum dianalisis.

---

## 1. Satu Data Kemnaker (`internal_raw_data/kemnaker/`)

Buka halaman berikut di browser, periksa judul & definisi indikator pada tab deskripsi/metadata, lalu unduh file `.xlsx` (dan `.pdf` bila tersedia) tanpa mengubah isi file mentah:

| Target Dataset | URL Halaman Resmi | Nama File Disarankan di `internal_raw_data/kemnaker/` | Hal Wajib Diverifikasi Saat Unduh |
| :--- | :--- | :--- | :--- |
| **Perselisihan Ditangani & Diselesaikan Mediator (Okt 2026)** | `https://satudata.kemnaker.go.id/data/kumpulan-data/4096` (dan cek `4099`) | `kemnaker_mediator_okt2026_id4096.xlsx` | Cek apakah angka bulanan (Oktober saja) atau kumulatif Jan–Okt 2026; cek apakah bebas login atau butuh SSO. |
| **Perselisihan Ditangani & Diselesaikan Mediator (Tahunan 2025)** | `https://satudata.kemnaker.go.id/data/kumpulan-data/3020` (verifikasi judul! Jika ID 3020 ternyata dataset lain, cari di katalog dengan kata kunci *"Perselisihan yang Ditangani dan Diselesaikan oleh Mediator 2025"* dan cek juga `3893`) | `kemnaker_mediator_2025_verified.xlsx` | **PENTING:** Pada audit Phase 1, pencarian web mengindikasikan ID `3020` mungkin berkaitan dengan data pencari kerja regional. Wajib konfirmasi judul persis pada halaman SPA! |
| **Tenaga Kerja Ter-PHK Sistem JKP (Jan–Nov 2026)** | `https://satudata.kemnaker.go.id/data/kumpulan-data/4115` | `kemnaker_phk_jkp_jan_nov2026_id4115.xlsx` | Catat catatan metodologi: angka 6 bulan terakhir dinamis karena batas klaim JKP 6 bulan; ini periode **parsial 11 bulan 2026**. |

## 2. BPJS Kesehatan (`internal_raw_data/bpjs_kemenkes/`)

Dokumen PDF Hak & Kewajiban Peserta (`bpjs_hak_kewajiban_peserta.pdf`) sudah berhasil diunduh langsung pada batch sumber publik. Untuk statistik resmi peserta & pemanfaatan JKN 2025:

1. Buka `https://www.bpjs-kesehatan.go.id/` -> menu **Informasi Publik / Transparansi / Publikasi** (atau PPID BPJS Kesehatan).
2. Unduh dokumen resmi **Laporan Keuangan Audited / Laporan Pengelolaan Program / Public Expose 2025** dalam format `.pdf`.
3. Simpan sebagai `internal_raw_data/bpjs_kemenkes/bpjs_laporan_program_2025.pdf` dan catat tanggal publikasi serta URL resminya pada `data/source_register.csv`.

---

## 3. Verifikasi Otomatis Setelah File Diletakkan

Setelah file `.xlsx` Kemnaker disimpan di `internal_raw_data/kemnaker/`, jalankan:

```powershell
python .\scripts\data_processing\inspect_kemnaker_xlsx.py
```

Skrip akan memeriksa seluruh nama sheet, baris header, tipe data kolom, nilai kosong (`NaN`), dan mengekspor ringkasan audit struktur sheet ke `logs/extraction_log.csv` tanpa mengasumsikan apakah angka bersifat bulanan atau kumulatif.
