# Instrumen Survei Eksploratif BEKAL (Berbasis Skenario)

- **Status Instrumen:** `READY_FOR_FIELD_COLLECTION` (Belum ada responden aktual; dilarang mengisi data sintetis/dummy).
- **Metode Sampling:** *Purposive / Quota Sampling* (Target eksploratif: `n = 100–150` responden; **bukan** sampel representatif nasional Indonesia).
- **Hipotesis Rekrutmen Operasional:**
  - *Primary:* dewasa mandiri usia `18–35` tahun.
  - *Secondary:* individu usia `36–55` tahun yang mengelola kebutuhan pribadi/keluarga.
- **Prinsip Privasi:** Tidak mengumpulkan nama lengkap, NIK, nomor HP, email, alamat rinci, atau informasi identitas pribadi (*PII*).

---

## Bagian 0 — Persetujuan (*Informed Consent*)
- **Q0.1:** Apakah Anda bersedia berpartisipasi secara sukarela dalam survei riset akademik pengembangan produk digital BEKAL (anonim, tanpa penyimpanan identitas pribadi)? `[Ya / Tidak — jika Tidak, akhiri survei]`

## Bagian 1 — Profil Responden (Secukupnya, Tanpa PII)
- **Q1.1 Rentang Usia:** `18–24` | `25–30` | `31–35` | `36–45` | `46–55` | `>55` | `<18`
- **Q1.2 Provinsi Domisili & Tipe Wilayah:** Pilihan Provinsi + `Perkotaan (Kota)` / `Kabupaten / Pinggiran` / `Perdesaan`
- **Q1.3 Pendidikan Terakhir:** `SMA/SMK atau sederajat` | `Diploma (D1–D3)` | `Sarjana (S1/D4)` | `Pascasarjana (S2/S3)` | `Lainnya`
- **Q1.4 Status Pekerjaan:** `Mahasiswa` | `Karyawan Swasta` | `ASN/BUMN` | `Wiraswasta/Pekerja Lepas` | `Ibu/Bapak Rumah Tangga` | `Sedang Mencari Kerja` | `Lainnya`
- **Q1.5 Pengelolaan Kebutuhan:** Apakah Anda mengelola urusan administrasi/keuangan/kesehatan untuk `Diri sendiri saja` | `Diri sendiri & anggota keluarga` | `Sebagian besar masih dibantu keluarga`?
- **Q1.6 Kenyamanan Menggunakan Layanan Digital (Skala 1–5):** `1 = Sangat tidak nyaman` s.d. `5 = Sangat nyaman`

## Bagian 2 — Pengalaman Masalah (Enam Kategori BEKAL)
Untuk setiap kategori berikut — **(1) Administrasi**, **(2) Uang & Transaksi**, **(3) Kesehatan**, **(4) Pekerjaan**, **(5) Transportasi**, **(6) Konsumen & Jasa** — tanyakan:
- **Q2.1:** Apakah Anda pernah mengalami kendala/situasi sulit dalam 24 bulan terakhir? `[Pernah (<6 bulan lalu) / Pernah (6–24 bulan lalu) / Pernah (>24 bulan lalu) / Tidak pernah]`
- **Q2.2:** Untuk masalah **terakhir** yang Anda alami, masuk kategori mana? `[Pilih 1 dari 6 kategori]`
- **Q2.3:** Apakah masalah tersebut berhasil terselesaikan? `[Ya, tuntas / Sebagian / Masih proses / Tidak terselesaikan / Menyerah]`
- **Q2.4:** Dari mana Anda pertama kali mencari informasi penyelesaian? `[Mesin pencari Google / Media sosial (YouTube, TikTok, IG, X) / Situs resmi instansi / Bertanya keluarga-teman / Datang langsung ke loket / Call center resmi / Lainnya]`
- **Q2.5:** Apakah Anda membutuhkan bantuan orang lain untuk menyelesaikan/memahami langkahnya? `[Ya / Tidak]`
- **Q2.6:** Apa kesulitan terbesar saat mencari atau memverifikasi informasi? *(Boleh pilih lebih dari satu)* `[Tidak tahu mulai dari mana / Syarat dokumen berbeda antar sumber / Sulit membedakan info resmi vs lama / Tidak tahu kanal pengaduan resmi / Khawatir dipersulit atau salah langkah / Informasi terlalu berbelit]`

## Bagian 3 — Pemisahan Ukuran Pemahaman (*Perceived* & *Action Confidence*)
> **Catatan Metodologis:** Skor di Bagian 3A (*Perceived Understanding*) dan Bagian 3B (*Action Confidence*) **dipisahkan secara ketat** dari skor objektif di Bagian 4 (*Objective Understanding*).

### 3A. *Perceived Understanding* (Skala Likert 1–5: `1 = Sangat tidak paham` s.d. `5 = Sangat paham`)
1. **Situation Awareness (`perceived_situation_1to5`):** Saya dapat mengenali jenis masalah dan potensi risiko awalnya ketika menghadapi kendala layanan/transaksi sehari-hari.
2. **Rights & Options Awareness (`perceived_rights_1to5`):** Saya mengetahui hak, pilihan penyelesaian, dan batasan saya dalam situasi tersebut.
3. **Procedural Understanding (`perceived_procedure_1to5`):** Saya mengetahui urutan langkah dan dokumen/bukti yang perlu disiapkan.
4. **Action & Verification (`perceived_verification_1to5`):** Saya tahu cara memastikan informasi prosedur masih berlaku dan merujuk ke kanal resmi yang tepat.

### 3B. *Action Confidence* (Skala Likert 1–5: `1 = Sangat tidak yakin` s.d. `5 = Sangat yakin`)
- **Q3.5 (`action_confidence_1to5`):** Jika masalah serupa terjadi hari ini, seberapa yakin Anda dapat langsung mengambil langkah awal yang tepat tanpa takut salah?

## Bagian 4 — *Objective Understanding* (4 Skenario Berbasis Prosedur Terverifikasi)
> **Aturan Kunci Jawaban:** Seluruh kunci jawaban dan penjelasan diverifikasi terhadap [official_procedure_registry.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/official_procedure_registry.csv) dan dikemas lengkap dalam `scenario_assessment.xlsx` beserta nomor regulasi, URL resmi, dan tanggal verifikasi (`2026-12-22`).

1. **Skenario 1 (Uang & Transaksi — Penipuan Transaksi / Salah Transfer ke Rekening Penipu):** Menilai pemahaman langkah pelaporan cepat pemblokiran rekening ke bank terkait & **IASC (`iasc.ojk.go.id`)** serta bahaya mentransfer balik ke rekening berbeda tanpa verifikasi bank.
2. **Skenario 2 (Administrasi — Kehilangan KTP-el):** Menilai pemahaman persyaratan sah penggantian KTP-el hilang (Surat Keterangan Kehilangan dari Kepolisian + KK), instansi berwenang (Dinas Dukcapil), dan biaya resmi (**GRATIS** sesuai Perpres 96/2018 & portal resmi Dukcapil).
3. **Skenario 3 (Kesehatan — Kondisi Gawat Darurat Peserta JKN):** Menilai pemahaman pengecualian sistem rujukan berjenjang pada kondisi gawat darurat medis (langsung ke IGD rumah sakit terdekat tanpa surat rujukan FKTP; layanan pra-rumah sakit PSC 119).
4. **Skenario 4 (Pekerjaan — PHK & Perselisihan Hak):** Menilai pemahaman tahapan awal penyelesaian perselisihan hubungan industrial (perundingan bipartit wajib terlebih dahulu sebelum pencatatan mediasi di Disnaker sesuai UU No. 2/2004, serta batas waktu & hak klaim JKP sesuai PP 37/2021 jo. PP 6/2025).
