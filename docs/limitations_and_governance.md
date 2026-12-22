# Keterbatasan Riset dan Kerangka Tata Kelola Konten

Dokumen ini merangkum batasan metodologis riset BEKAL per `22 Desember 2026` sekaligus kerangka tata kelola konten (*content governance*, RQ8) untuk memastikan panduan tetap akurat, kontekstual, dan aman.

---

## Bagian I — Keterbatasan Data dan Riset

### 1. Status Validasi Pengguna Primer (`n = 0`)
Pengumpulan data primer belum dilakukan (`survei n = 0`, `wawancara n = 0`, `observasi manual YouTube n = 0`). Konsekuensinya:
- Validasi kebutuhan pengguna dan celah pemahaman (*Perceived* vs *Objective Understanding* vs *Action Confidence*) **belum selesai**.
- Seluruh rekomendasi seleksi MVP tetap **bersifat provisional** karena dimensi *Frequency* pengalaman pengguna belum diukur.
- Fitur *Tanya BEKAL* (`R2D-06`) dan *Conditional Applicability Cards* (`R2D-07`) masih berstatus hipotesis yang memerlukan uji lapangan.

### 2. Kekosongan dan Hambatan Akses Sumber Resmi
- **Satu Data Kemnaker (`NEEDS_MANUAL_DOWNLOAD_SPA`):** Dataset XLSX Mediator HI (`ID 4096/4099`, `3020/3893`) dan PHK JKP (`ID 4115`) berada pada portal React SPA dan belum diunduh manual.
- **BPJS Kesehatan & Kemenkes `2025` (`NEEDS_MANUAL_DOWNLOAD_SPA`):** PDF Laporan Pengelolaan Program BPJS 2025 (SPA) dan Profil Kesehatan Kemenkes 2025 (tautan pengalihan `s.kemkes.go.id` timeout) belum terunduh.
- **Statistik Pengaduan Rinci Dukcapil `2025–2026` (`DATA_NOT_FOUND`):** Tidak ditemukan statistik publik terperinci menurut jenis dokumen (KTP-el, KK, akta). Data agregat SP4N-LAPOR! tidak digunakan sebagai pengganti.
- **Korlantas Polri / IRSMS & Portal Teknis (`NEEDS_ACCESS`):** `korlantas.polri.go.id` dan `menpan.go.id` mengalami `SSLCertVerificationError`; `irsms.korlantas.polri.go.id` mensyaratkan login; `eppid.polri.go.id/news/detail/8792` merender kerangka SPA kosong; `kontak157.ojk.go.id` mengalami `ConnectTimeout` saat audit.

### 3. Tiga Langkah Prosedur `NEEDS_EXPERT_REVIEW` (Dilarang Jadi Panduan Final)
Tiga dari 19 langkah prosedur pada `data/processed/official_procedure_registry.csv` dikunci dan **tidak boleh dipublikasikan sebagai konten final**:
1. **`ISS-PEK-01` Langkah 1 (`Pekerjaan` — Perundingan Bipartit):** Naskah pasal lengkap `UU No. 2 Tahun 2004` dan `PP No. 35 Tahun 2021` (batas waktu dan ketentuan pesangon) belum diaudit secara penuh.
2. **`ISS-PEK-01` Langkah 2 (`Pekerjaan` — Mediasi Disnaker & Klaim JKP):** `PP No. 6 Tahun 2025` (berlaku `7 Februari 2025`) mengubah `PP No. 37 Tahun 2021`; naskah pasal lengkap wajib diaudit agar tidak mengacu ketentuan lama.
3. **`ISS-TRN-01` Langkah 1 (`Transportasi` — Kecelakaan Lalu Lintas):** Prinsip darurat `119/110` dan `UU No. 22 Tahun 2009` teridentifikasi, namun rincian dokumen Laporan Polisi (LP) dan klaim santunan Jasa Raharja belum terverifikasi dari sumber primer Korlantas.

### 4. Bias Sumber, Periode Tidak Setara, dan Batas Interpretasi
- **Bias pelaporan:** Angka OJK (`APPK`, `Satgas PASTI`, `IASC`) dan Kemendag hanya merekam kasus yang dilaporkan ke kanal resmi, bukan prevalensi kejadian di populasi.
- **Perbedaan periode:** Data OJK dan Kemendag bersifat **parsial 2026** (bahkan `OJK SP 247` memuat empat tanggal cutoff berbeda: `6 Nov`, `16 Nov`, `23 Nov`, `30 Nov 2026`), data BPS dan Kemenhub merupakan **tahun penuh 2025**, sedangkan data IASC bersifat **kumulatif 24 bulan**.
- **Dokumen resmi berusia lama & salah ketik sumber:** PDF *Panduan Layanan JKN-KIS* di situs BPJS bertanggal pembuatan `2022-03-08` sehingga perlu penyelarasan terhadap `Perpres No. 59 Tahun 2024` (KRIS dan tarif poli eksekutif). LKIP Kemenhub 2025 juga memiliki salah ketik internal pada narasi hal. 89 (`98,841` vs tabel resmi `89,248%`).
- **Batas interpretasi penyebut:** Rasio `Rp210,89 M / Rp950,98 M` (`22,18%`) pada IASC adalah rasio terhadap *dana terblokir*, bukan peluang keberhasilan korban atau pemulihan total kerugian. Akses internet (`77,63%`) pada BPS 2025 bukan ukuran literasi digital atau pemahaman prosedur.

---

## Bagian II — Kerangka Tata Kelola Konten BEKAL (*Content Governance*)

### 1. Hierarki Sumber Terpercaya
- **Tier 1 (Otoritas Utama):** Peraturan perundang-undangan aktif (`UU`, `PP`, `Perpres`, `POJK` dari JDIH resmi) serta standar pelayanan resmi instansi berwenang (`Dukcapil`, `OJK/IASC`, `BPJS`, `Kemendag PKTN`, `Kemnaker`).
- **Tier 2 (Pendukung Resmi):** Siaran pers resmi, FAQ lembaga, dan laporan kinerja resmi untuk memperjelas kanal terkini dan peringatan operasional.
- **Tier 3 (Dilarang sebagai Otoritas Prosedur):** Konten kreator (termasuk YouTube `@hanifproduktif`), media sosial, blog, forum, atau keluaran AI tanpa rujukan.

### 2. Siklus Audit dan Masa Berlaku Informasi (*Content TTL*)

| Tingkat Risiko Panduan | Contoh Skenario | Siklus Audit Wajib | Masa Berlaku (*TTL*) | Pemicu Audit Darurat |
| :--- | :--- | :---: | :---: | :--- |
| **Kritis (Keselamatan & Darurat Finansial)** | `ISS-KES-01`, `ISS-UANG-01`, `ISS-TRN-01` | Kuartalan | `90 hari` | Terbit Perpres/POJK/Permenkes baru, perubahan nomor darurat, atau laporan error pengguna. |
| **Tinggi (Regulasi Dinamis & Transaksi)** | `ISS-PEK-01`, `ISS-UANG-02`, `ISS-KON-01` | Semesteran | `180 hari` | Perubahan PP ketenagakerjaan (seperti `PP 6/2025`) atau perubahan kanal ODR/APPK/PKTN. |
| **Standar (Administrasi Nasional)** | `ISS-ADM-01`, `ISS-ADM-02` | `6–12 bulan` | `180–365 hari` | Perubahan Permendagri/Perpres Adminduk atau kanal pengaduan Halo Dukcapil. |

Panduan yang melampaui masa TTL tanpa verifikasi ulang otomatis menampilkan penanda peringatan *"Perlu Verifikasi Ulang — Terakhir diverifikasi [Tanggal]"*.

### 3. Alur Verifikasi (*4-Eye Gate*) dan Batasan Wilayah
1. **Penyusunan & Metadata:** Peneliti mengisi 6 komponen *Action Guide* dan 22 kolom metadata di `official_procedure_registry.csv`.
2. **Peninjauan Domain:** Peninjau hukum/medis/kebijakan memverifikasi syarat, pengecualian, dan konsistensi pasal.
3. **Penyuntingan Salinan & Keselamatan:** Memastikan bahasa lugas (*plain-language*) serta kelengkapan peringatan darurat dan privasi.
4. **Gerbang Rilis:** Hanya panduan `VERIFIED` (atau `VERIFIED_WITH_NOTE` dengan catatan transparan di UI) yang dapat terbit; status `NEEDS_EXPERT_REVIEW` diblokir otomatis.
5. **Label Cakupan Wilayah:** Setiap panduan wajib memuat label `Nasional — Seragam`, `Nasional — Variasi Daerah` (dengan arahan mengecek Disdukcapil/Disnaker setempat), atau `Terbatas Yurisdiksi` (seperti OTA asing tanpa perwakilan di Indonesia).

### 4. Mekanisme Koreksi, Sumber Tidak Tersedia, dan Konflik Sumber
- **Koreksi Pengguna:** Tombol *"Laporkan Info Berubah / Tautan Rusak"* pada setiap panduan dengan SLA triase `<= 24 jam` untuk panduan kritis dan `<= 3 hari kerja` untuk panduan lainnya.
- **Sumber Tidak Tersedia / Portal Mati:** Biaya atau estimasi waktu yang tidak diterbitkan sumber tidak boleh diperkirakan; setiap panduan menyediakan minimal dua kanal resmi (utama dan cadangan) untuk mengantisipasi gangguan seperti timeout `kontak157.ojk.go.id`.
- **Konflik Dua Sumber Resmi:** Diselesaikan secara terbuka berdasarkan asas *lex posterior* (aturan lebih baru), *lex superior* (regulasi lebih tinggi mengalahkan PDF panduan lama), dan audit silang angka/tabel. Selama belum tuntas, item dikunci sebagai `NEEDS_EXPERT_REVIEW`.

### 5. Guardrail Medis, Hukum, Privasi, dan AI
- **Keselamatan Medis:** Kondisi gawat darurat selalu menempatkan arahan segera ke IGD/PSC 119 di bagian teratas. BEKAL tidak memberikan diagnosis medis dan tidak menggantikan dokter maupun penasihat hukum resmi.
- **Privasi Data (PII):** BEKAL tidak mengumpulkan atau meminta unggahan foto KTP, KK, NIK, maupun nomor rekening di ruang publik, serta menampilkan peringatan keamanan data pribadi dari Dukcapil.
- **Batasan AI (*Tanya BEKAL*):** Modul AI dibatasi hanya sebagai pencarian klarifikasi dan pemetaan ke *Action Guide* terverifikasi. Bila situasi belum tercakup dalam panduan terverifikasi, sistem wajib menyatakan informasi belum tersedia dan hanya menampilkan kanal instansi resmi relevan.
