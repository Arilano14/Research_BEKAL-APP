# Protokol Observasi Manual Terstruktur — YouTube `@hanifproduktif` (Sumber A)

- **Status:** `PENDING_MANUAL_OBSERVATION` (Belum dilakukan scraping otomatis; tidak menggunakan YouTube API key pada tahap ini sesuai arahan tim).
- **Kelas Validitas:** `C - Exploratory social source` (**BUKAN** otoritas hukum atau prosedur final; tidak boleh digeneralisasi menjadi prevalensi masyarakat Indonesia).
- **Kanal Target:** `https://www.youtube.com/@hanifproduktif`
- **Periode Target Video:** 12 bulan sebelum tanggal observasi (`2025-12-22` s.d. `2026-12-22`).

---

## 1. Aturan Kepatuhan & Etika

1. **Dilarang keras** menjalankan crawler/scraper otomatis terhadap halaman web atau komentar YouTube (melanggar `robots.txt` dan YouTube Terms of Service).
2. **Dilarang keras** mencatat atau menyimpan data identitas komentator:
   - Username / handle (`@...`),
   - Foto profil / channel URL komentator,
   - Nama pribadi, nomor HP, nomor rekening, NIK, atau alamat spesifik yang muncul dalam teks komentar (ganti dengan `[NAMA]`, `[NOMOR]`, `[BANK/INSTANSI]` jika ada).
3. **Dilarang keras** mengisi komentar fiktif/dummy atau memperkirakan angka views/likes/durasi yang tidak teramati langsung.

---

## 2. Prosedur Seleksi Video (Target Maks. 12 Video)

1. Buka `https://www.youtube.com/@hanifproduktif/videos` dan `https://www.youtube.com/@hanifproduktif/shorts` di browser secara manual.
2. Pilih maksimal **12 video** yang terbit dalam 12 bulan terakhir (idealnya 2 video per kategori BEKAL jika tersedia; **jangan memaksakan kuota** bila suatu kategori tidak memiliki konten relevan).
3. **Kriteria Inklusi Video:**
   - Membahas situasi sehari-hari WNI,
   - Relevan dengan salah satu dari 6 kategori BEKAL (`Administrasi`, `Uang & Transaksi`, `Kesehatan`, `Pekerjaan`, `Transportasi`, `Konsumen & Jasa`),
   - Memuat penjelasan hak, pilihan, prosedur, atau langkah tindakan,
   - Memiliki komentar publik yang relevan,
   - Tidak duplikatif dengan video terpilih lainnya.
4. **Verifikasi Manual Shorts:** Pastikan kolom `is_short_verified` diisi `True` hanya jika video benar-benar muncul pada tab Shorts / URL `/shorts/<video_id>`, bukan semata-mata karena durasi `< 60 detik`.
5. Catat metadata observasi ke [youtube_videos.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_videos.csv) dengan `source_method = manual_observation` dan `captured_at` (format ISO `YYYY-MM-DD`).

---

## 3. Prosedur Seleksi & Anonimisasi Komentar (Maks. 20 Komentar/Video, Total Maks. 240)

1. Untuk setiap video terpilih, urutkan komentar berdasarkan **Terbaru (*Newest first*)** — **JANGAN** hanya mengambil komentar teratas (*Top comments* / likes tertinggi).
2. Catat jumlah total komentar yang diperiksa pada kolom `researcher_note` / log observasi.
3. Pilih hingga **15 komentar terbaru yang relevan** (memuat pertanyaan prosedur, pengalaman pribadi, koreksi/sanggahan, kondisi khusus, permintaan sumber, atau kebingungan/ketidakpastian).
4. Tambahkan maksimal **5 komentar tambahan** yang mewakili pertanyaan atau pengalaman penting yang belum terwakili pada 15 komentar pertama.
5. Anonimkan teks komentar (hapus nama orang/identitas sensitif; beri referensi acak anonim `CMT-<video_seq>-<01..20>` tanpa menyimpan username) dan simpan ke [youtube_comments_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_comments_anonymized.csv).
6. Lakukan **pilot coding** pada 2–3 video terlebih dahulu menggunakan kode `K1–K6` dan tipe komentar pada [coding_framework.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/coding_framework.yaml) sebelum mengklasifikasikan seluruh sampel.
