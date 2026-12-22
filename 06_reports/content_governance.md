# Kerangka Tata Kelola Konten BEKAL (*Content Governance* — RQ8)

- **Tanggal Penyusunan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Dasar Bukti Audit:** Temuan keusangan dokumen resmi (PDF BPJS `2022-03-08` vs `Perpres 59/2024`), perubahan regulasi JKP (`PP 6/2025`), kegagalan akses portal (`kontak157.ojk.go.id` timeout; `korlantas.polri.go.id` SSL error), kesalahan tik internal LKIP Kemenhub hal. 89 (`98,841` vs `89,248%`), serta 3 langkah `NEEDS_EXPERT_REVIEW`.

---

## 1. Hierarki Sumber yang Dipercaya (Aturan Otoritas Konten)

Setiap klaim prosedural pada Action Guide BEKAL wajib merujuk sumber sesuai hierarki berikut:

| Tingkat | Sumber yang Diizinkan | Peran dalam Konten BEKAL |
| :---: | :--- | :--- |
| **Tier 1 (Wajib — Otoritas Utama)** | Peraturan perundang-undangan aktif (`UU`, `PP`, `Perpres`, `Permen`, `POJK` dari JDIH resmi) & standar pelayanan/portal lembaga berwenang (`Dukcapil`, `OJK/IASC`, `BPJS`, `Kemendag PKTN`, `Kemnaker`). | Satu-satunya sumber yang boleh menentukan hak, kewajiban, syarat, biaya, dan batas waktu resmi. |
| **Tier 2 (Pendukung Resmi)** | Siaran pers resmi, FAQ lembaga, pedoman resmi terbaru, & laporan kinerja resmi (`Kelas B`). | Memperjelas kanal layanan terkini, contoh kasus, dan peringatan resmi (wajib silang bila bertentangan dengan Tier 1). |
| **Tier 3 (DILARANG sebagai Otoritas Prosedur)** | Konten kreator (termasuk YouTube `@hanifproduktif`), media sosial, blog, forum, atau jawaban AI generatif tanpa rujukan. | Hanya digunakan untuk riset eksplorasi tema & bahasa pertanyaan pengguna (`Kelas C`); **tidak pernah** dijadikan dasar kebenaran hukum/prosedur. |

---

## 2. Frekuensi Pembaruan & Masa Berlaku Informasi (*Content TTL*)

| Kategori Risiko Panduan | Contoh Skenario | Siklus Audit Wajib | Masa Berlaku Maksimum (*TTL*) | Pemicu Audit Darurat (*Event-Driven*) |
| :--- | :--- | :---: | :---: | :--- |
| **Kritis — Keselamatan & Darurat Finansial** | `ISS-KES-01` (IGD JKN), `ISS-UANG-01` (IASC), `ISS-TRN-01` (Kecelakaan) | Setiap **3 bulan** (kuartalan) | **90 hari** sejak `last_verified_date` | Terbit Perpres/POJK/Permenkes baru, perubahan nomor darurat/portal, atau laporan eror pengguna. |
| **Tinggi — Regulasi Dinamis & Transaksi** | `ISS-PEK-01` (PHK/JKP), `ISS-UANG-02` (PUJK), `ISS-KON-01` (PMSE) | Setiap **6 bulan** (semesteran) | **180 hari** | Perubahan PP ketenagakerjaan (seperti `PP 6/2025`), perubahan kanal ODR/APPK/PKTN. |
| **Standar — Administrasi Nasional** | `ISS-ADM-01` (KTP-el), `ISS-ADM-02` (Akta Kelahiran) | Setiap **6–12 bulan** | **180–365 hari** | Perubahan Permendagri/Perpres Adminduk atau perubahan kanal pengaduan Halo Dukcapil. |

*Aturan Kedaluwarsa Otomatis:* Jika panduan melewati masa TTL tanpa pembaruan verifikasi, UI BEKAL otomatis menampilkan label kuning **"Perlu Verifikasi Ulang — Terakhir diverifikasi [Tanggal]"** sehingga pengguna tidak pernah membaca informasi lama tanpa peringatan.

---

## 3. Penanggung Jawab Verifikasi & *Release Gate* (`4-Eye Check`)

Setiap Action Guide wajib melewati alur 4 tahap sebelum tayang (*Published*):
1. **Content Researcher:** Menyusun draf 6 komponen + mengisi seluruh 22 kolom metadata di `official_procedure_registry.csv` beserta tautan regulasi primer dan arsip bukti.
2. **Domain / Regulatory Reviewer (Pakar Hukum, Medis, atau Kebijakan sesuai domain):** Memeriksa akurasi syarat, pengecualian, batas waktu, dan tidak adanya penyederhanaan yang menghilangkan syarat penting.
3. **UX Copy & Safety Editor:** Memastikan bahasa lugas (*plain-language* bagi audiens `88,16%` SMA ke bawah), bebas jargon tak dijelaskan, serta memuat guardrail darurat/privasi.
4. **Governance Gatekeeper:**
   - Status `VERIFIED` → **Diizinkan terbit** dengan *Freshness Badge*.
   - Status `VERIFIED_WITH_NOTE` → Diizinkan terbit **hanya jika** catatan batasan/catatan umur dokumen ditampilkan eksplisit kepada pengguna (contoh: `ISS-KES-01` wajib menautkan rujukan `Perpres 59/2024` & disclaimer non-diagnosis).
   - Status `NEEDS_EXPERT_REVIEW` → **DIBLOKIR OTOMATIS dari rilis publik** (seperti diterapkan pada 3 langkah `ISS-PEK-01` dan `ISS-TRN-01` saat ini).

---

## 4. Batasan Wilayah (*Geographic Scope Tagging*)

Karena banyak layanan publik Indonesia diatur secara nasional namun pelaksanaannya bervariasi antar-daerah (contoh: aplikasi daring & antrean Disdukcapil Kab/Kota, mediasi Disnaker setempat), setiap panduan wajib menampilkan salah satu dari 3 label eksplisit:
- **`Nasional — Seragam`** (mis. portal daring IASC nasional).
- **`Nasional — Variasi Implementasi Daerah`** (wajib menyertakan kotak *"Cek kanal resmi Disdukcapil/Disnaker Kab/Kota domisili Anda"*).
- **`Terbatas Yurisdiksi`** (mis. `ISS-KON-01` terkait OTA/pelaku usaha asing tanpa perwakilan di Indonesia).

---

## 5. Mekanisme Koreksi, Sumber Tidak Tersedia, & Konflik Sumber

1. **Mekanisme Koreksi dari Pengguna (*Feedback Loop*):**
   - Setiap Action Guide menyediakan tombol **"Laporkan Info Berubah / Tautan Rusak"** dengan pilihan terstruktur (*aturan berubah, syarat berbeda di daerah saya, tautan/portal mati, salah ketik*).
   - Laporan dengan bukti/tautan resmi masuk antrean triase dalam `<= 3 hari kerja` (atau `<= 24 jam` untuk kategori Kritis Keselamatan/Darurat).
2. **Mekanisme Ketika Sumber Tidak Tersedia atau Kanal Mati:**
   - **Dilarang keras mengarang angka biaya, estimasi waktu, atau langkah yang tidak dinyatakan sumber resmi** — tampilkan eksplisit *"Tidak dipublikasikan oleh instansi; konfirmasi langsung ke kanal resmi"*.
   - Sediakan **minimal 2 kanal resmi** (utama + cadangan) di tiap panduan, belajar dari timeout `kontak157.ojk.go.id` (sediakan cadangan telepon Kontak OJK 157 & WA resmi) dan `SSLError` `korlantas.polri.go.id` (sediakan darurat `110` & `119`).
3. **Mekanisme Ketika Dua Sumber Resmi Bertentangan:**
   - Jangan memilih salah satu secara diam-diam.
   - Audit berdasarkan 3 prinsip hukum & QA: **(a) *Lex posterior*** (aturan lebih baru mengalahkan yang lama, mis. `Perpres 59/2024` & `PP 6/2025`), **(b) *Lex superior*** (Perpres/UU mengalahkan brosur/PDF panduan lama seperti PDF BPJS 2022), dan **(c) Verifikasi silang tabel/aritmetika** (seperti penyelesaian konflik LKIP Kemenhub hal. 89).
   - Selama konflik belum terselesaikan secara definitif oleh reviewer ahli, tandai item sebagai **`NEEDS_EXPERT_REVIEW`** dan tahan dari publikasi final.

---

## 6. Guardrail Keselamatan Medis, Hukum, Privasi, & AI (*Tanya BEKAL*)

- **Keselamatan Darurat:** Pada panduan kesehatan & kecelakaan, keselamatan nyawa selalu menempati blok teratas (*Hubungi PSC 119 / Polisi 110 / segera ke IGD terdekat*). BEKAL **bukan** alat diagnosis medis dan **bukan** pengganti dokter atau penasihat hukum resmi.
- **Privasi Data Pribadi (PII):** BEKAL tidak meminta pengguna mengunggah foto KTP, KK, nomor rekening, atau bukti pribadi ke forum publik, serta secara proaktif menampilkan peringatan Dukcapil untuk tidak mengunggah NIK/KTP/KK di media sosial.
- **Batasan AI (*Tanya BEKAL*):** Modul AI dibatasi ketat hanya untuk membantu klarifikasi situasi dan merutekan pengguna ke **Action Guide terverifikasi** (*retrieval-grounded routing*). Jika suatu situasi tidak tersedia dalam basis panduan terverifikasi, *Tanya BEKAL* wajib menjawab jujur bahwa panduan terverifikasi belum tersedia dan hanya menampilkan daftar kanal instansi resmi yang relevan — **dilarang mengarang prosedur**.
