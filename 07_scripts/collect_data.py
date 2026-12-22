"""
BEKAL Research & Data Intelligence — Phase 2: Legal Public Data Collector
-------------------------------------------------------------------------
Collects ONLY verified, publicly accessible Priority-1 sources without login,
strictly complying with robots.txt, platform Terms of Service, and SSL security.

Rules enforced:
- NO automated scraping of YouTube pages (observasi manual terstruktur only)
- NO automated download of www.kemendag.go.id/*.pdf (explicitly Disallow in robots.txt)
- NO SSL verification bypass (verify=True strictly enforced)
- NO login bypass (IRSMS / BPS WebAPI / SSO-gated portals skipped & logged as NEEDS ACCESS)
- Saves raw artifacts separately under 02_raw_data/<source>/
- Logs every retrieval attempt into 08_logs/retrieval_log.csv, 08_logs/error_log.csv,
  and 02_raw_data/raw_manifest.csv with URL, doc name, publication date, coverage period,
  retrieval timestamp, SHA-256 checksum, and compliance note.
"""

import csv
import datetime
import hashlib
import re
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "02_raw_data"
LOG_DIR = BASE_DIR / "08_logs"
MANIFEST_CSV = RAW_DIR / "raw_manifest.csv"
RETRIEVAL_LOG = LOG_DIR / "retrieval_log.csv"
ERROR_LOG = LOG_DIR / "error_log.csv"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept-Language": "id-ID,id;q=0.9,en;q=0.8",
}

# Verified Priority-1 public collection targets
TARGETS = [
    # ---------------- OJK (SRC-02A, SRC-02B) ----------------
    {
        "doc_id": "RAW-OJK-01",
        "source_id": "SRC-02A",
        "folder": "ojk",
        "filename": "ojk_sp247_rdkb_nov2026.pdf",
        "doc_name": "Siaran Pers OJK SP 247/DKPU/OJK/XII/2026 — RDK Bulanan November 2026 (PDF Resmi)",
        "url": "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Documents/Pages/RDKB-November-2026/SP%20247%20Sektor%20Jasa%20Keuangan%20Terjaga%20Stabil%2c%20Penegakan%20Integritas%20Sektor%20Jasa%20Keuangan%20Dilakukan%20Secara%20Konsisten.pdf",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-12-08",
        "coverage_period": "APPK: 2026-01-01 s.d. 2026-11-16 (PARSIAL 2026); Satgas PASTI: 2026-01-01 s.d. 2026-11-30 (PARSIAL 2026)",
        "method": "Direct official PDF download (HTTP GET, no login, robots.txt 404)",
    },
    {
        "doc_id": "RAW-OJK-02",
        "source_id": "SRC-02A",
        "folder": "ojk",
        "filename": "ojk_sp247_rdkb_nov2026.html",
        "doc_name": "Halaman Siaran Pers OJK RDKB November 2026 (HTML)",
        "url": "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/RDKB-November-2026.aspx",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-12-08",
        "coverage_period": "APPK: 2026-01-01 s.d. 2026-11-16 (PARSIAL 2026)",
        "method": "Direct official HTML capture (verifikasi silang PDF)",
    },
    {
        "doc_id": "RAW-OJK-03",
        "source_id": "SRC-02B",
        "folder": "ojk",
        "filename": "ojk_sp22_satgas_pasti_iasc_17des2026.pdf",
        "doc_name": "Siaran Pers Satgas PASTI SP 22/STPASTI/XII/2026 — Pencegahan Aktivitas Keuangan Ilegal & Penipuan Digital / IASC (PDF Resmi)",
        "url": "https://www.ojk.go.id/id/berita-dan-kegiatan/info-terkini/Documents/Pages/Satgas-Pasti-Perkuat-Pencegahan-dan-Percepat-Penanganan-Aktivitas-Keuangan-Ilegal-Serta-Penipuan-Digital/Satgas%20PASTI%20Perkuat%20Pencegahan%20dan%20Percepat%20Penanganan%20Aktivitas%20Keuangan%20Ilegal%20Serta%20Penipuan%20Digital.pdf",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-12-17",
        "coverage_period": "Satgas PASTI: Jan-Nov 2026 (PARSIAL); IASC: kumulatif 2024-11-22 s.d. 2026-11-30",
        "method": "Direct official PDF download (HTTP GET, no login)",
    },
    {
        "doc_id": "RAW-OJK-04",
        "source_id": "SRC-02B",
        "folder": "ojk",
        "filename": "ojk_sp20_satgas_pasti_2des2026.html",
        "doc_name": "Siaran Pers Satgas PASTI SP 20/STPASTI/XI/2026 (2 Desember 2026, HTML)",
        "url": "https://ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-PASTI-Perkuat-Pemberantasan-Aktivitas-Keuangan-Ilegal,-23-Pergadaian-Ilegal-Dihentikan.aspx",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-12-02",
        "coverage_period": "Satgas PASTI & IASC s.d. 31 Oktober 2026 (PARSIAL 2026)",
        "method": "Direct official HTML capture",
    },
    {
        "doc_id": "RAW-OJK-05",
        "source_id": "SRC-02B",
        "folder": "ojk",
        "filename": "ojk_iasc_portal.html",
        "doc_name": "Portal Resmi Indonesia Anti-Scam Centre (iasc.ojk.go.id) — Alur Pelaporan",
        "url": "https://iasc.ojk.go.id/",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026 (portal aktif)",
        "coverage_period": "Prosedur berlaku per 2026-12-22",
        "method": "Direct official HTML capture (prosedur pelaporan)",
    },
    # ---------------- KEMENDAG (SRC-03A, SRC-03B — PATUHI robots.txt, JANGAN UNDUH *.pdf) ----------------
    {
        "doc_id": "RAW-KMD-01",
        "source_id": "SRC-03A",
        "folder": "kemendag",
        "filename": "kemendag_sp_pengaduan_konsumen_17des2026.html",
        "doc_name": "Siaran Pers Kemendag — Koordinasi Lintas Sektor Penanganan Pengaduan Konsumen (HTML; patuh robots.txt tanpa crawl *.pdf)",
        "url": "https://www.kemendag.go.id/berita/siaran-pers/kemendag-perkuat-koordinasi-lintas-sektor-untuk-tingkatkan-efektivitas-penanganan-pengaduan-konsumen",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-12-17",
        "coverage_period": "Januari - November 2026 (PARSIAL 11 bulan 2026)",
        "method": "Direct official HTML capture (patuh robots.txt Disallow: /*.pdf$)",
    },
    {
        "doc_id": "RAW-KMD-02",
        "source_id": "SRC-03B",
        "folder": "kemendag",
        "filename": "ditjenpktn_konsultasi_online.html",
        "doc_name": "Ditjen PKTN Kemendag — Halaman Kanal Konsultasi & Pengaduan Online",
        "url": "https://ditjenpktn.kemendag.go.id/konsultasi-online",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026 (halaman layanan aktif)",
        "coverage_period": "Kanal & jam layanan berlaku per 2026-12-22",
        "method": "Direct official HTML capture",
    },
    {
        "doc_id": "RAW-KMD-03",
        "source_id": "SRC-03B",
        "folder": "kemendag",
        "filename": "kemendag_odr_home.html",
        "doc_name": "Portal ODR Kemendag (Online Dispute Resolution)",
        "url": "https://odr.kemendag.go.id/",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026 (portal aktif)",
        "coverage_period": "Kanal penyelesaian sengketa berlaku per 2026-12-22",
        "method": "Direct official HTML capture",
    },
    # ---------------- DUKCAPIL & SP4N-LAPOR! (SRC-05A, SRC-06) ----------------
    {
        "doc_id": "RAW-DUK-01",
        "source_id": "SRC-05A",
        "folder": "dukcapil_sp4n",
        "filename": "dukcapil_prosedur_ktp_el.html",
        "doc_name": "Ditjen Dukcapil Kemendagri — Prosedur & Persyaratan KTP-el (Baru/Hilang/Rusak)",
        "url": "https://dukcapil.kemendagri.go.id/page/read/ktp-el",
        "validity_tier": "A - Primary official source",
        "publication_date": "Tidak tercantum di halaman",
        "coverage_period": "Prosedur berlaku per 2026-12-22 (silang Perpres 96/2018)",
        "method": "Direct official HTML capture (robots.txt Disallow: kosong)",
    },
    {
        "doc_id": "RAW-DUK-02",
        "source_id": "SRC-05A",
        "folder": "dukcapil_sp4n",
        "filename": "dukcapil_prosedur_kk_baru.html",
        "doc_name": "Ditjen Dukcapil Kemendagri — Prosedur Penerbitan Kartu Keluarga Baru",
        "url": "https://dukcapil.kemendagri.go.id/page/read/penerbitan-kartu-keluarga-baru-karena-membentuk-keluarga-baru",
        "validity_tier": "A - Primary official source",
        "publication_date": "Tidak tercantum di halaman",
        "coverage_period": "Prosedur berlaku per 2026-12-22",
        "method": "Direct official HTML capture",
    },
    {
        "doc_id": "RAW-DUK-03",
        "source_id": "SRC-05A",
        "folder": "dukcapil_sp4n",
        "filename": "dukcapil_prosedur_pengaduan.html",
        "doc_name": "Ditjen Dukcapil Kemendagri — Kanal & Prosedur Pengaduan Layanan Adminduk",
        "url": "https://dukcapil.kemendagri.go.id/page/read/pengaduan",
        "validity_tier": "A - Primary official source",
        "publication_date": "Tidak tercantum di halaman",
        "coverage_period": "Kanal pengaduan berlaku per 2026-12-22",
        "method": "Direct official HTML capture",
    },
    {
        "doc_id": "RAW-DUK-04",
        "source_id": "SRC-05A",
        "folder": "dukcapil_sp4n",
        "filename": "dukcapil_prosedur_akta_kelahiran.html",
        "doc_name": "Ditjen Dukcapil Kemendagri — Prosedur Akta Kelahiran (Retry dari timeout Phase 1)",
        "url": "https://dukcapil.kemendagri.go.id/page/read/akta-kelahiran",
        "validity_tier": "A - Primary official source",
        "publication_date": "Tidak tercantum di halaman",
        "coverage_period": "Prosedur berlaku per 2026-12-22",
        "method": "Direct official HTML capture (retry terbatas)",
    },
    {
        "doc_id": "RAW-LAP-01",
        "source_id": "SRC-06",
        "folder": "dukcapil_sp4n",
        "filename": "sp4n_lapor_statistik_sumber.html",
        "doc_name": "SP4N-LAPOR! Dashboard Statistik [BETA] — Sumber Laporan (JANGAN disamakan dengan Dukcapil)",
        "url": "https://s4p4n.lapor.go.id/statistik/sumber-laporan",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026-12-22 (pembaruan sistem)",
        "coverage_period": "Berjalan s.d. 2026-12-22 00:32 WIB (cek filter grafik)",
        "method": "Direct official HTML capture (dashboard publik tanpa login)",
    },
    {
        "doc_id": "RAW-LAP-02",
        "source_id": "SRC-06",
        "folder": "dukcapil_sp4n",
        "filename": "sp4n_lapor_statistik_klasifikasi.html",
        "doc_name": "SP4N-LAPOR! Dashboard Statistik [BETA] — Klasifikasi Laporan",
        "url": "https://s4p4n.lapor.go.id/statistik/klasifikasi-laporan",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026-12-22 (pembaruan sistem)",
        "coverage_period": "Berjalan s.d. 2026-12-22",
        "method": "Direct official HTML capture",
    },
    {
        "doc_id": "RAW-LAP-03",
        "source_id": "SRC-06",
        "folder": "dukcapil_sp4n",
        "filename": "sp4n_lapor_statistik_top10_kl.html",
        "doc_name": "SP4N-LAPOR! Dashboard Statistik [BETA] — Top 10 Kementerian/Lembaga",
        "url": "https://s4p4n.lapor.go.id/statistik/top-ten-kementerian-lembaga",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026-12-22 (pembaruan sistem)",
        "coverage_period": "Berjalan s.d. 2026-12-22",
        "method": "Direct official HTML capture",
    },
    # ---------------- BPJS KESEHATAN & KEMENKES (SRC-07, SRC-08) ----------------
    {
        "doc_id": "RAW-BPJ-01",
        "source_id": "SRC-07",
        "folder": "bpjs_kemenkes",
        "filename": "bpjs_hak_kewajiban_peserta.pdf",
        "doc_name": "BPJS Kesehatan — Dokumen Resmi Hak & Kewajiban Peserta JKN (PDF)",
        "url": "https://www.bpjs-kesehatan.go.id/uploads/information/4bd28c6ea8f022040f6eb93cfcd6e723.pdf",
        "validity_tier": "A - Primary official source",
        "publication_date": "Cek metadata internal PDF",
        "coverage_period": "Ketentuan kepesertaan JKN berlaku (silang Perpres 59/2024)",
        "method": "Direct official PDF download (robots.txt Allow: /)",
    },
    {
        "doc_id": "RAW-KES-01",
        "source_id": "SRC-08",
        "folder": "bpjs_kemenkes",
        "filename": "kemenkes_profil_kesehatan_2025_page.html",
        "doc_name": "Kemenkes RI — Halaman Publikasi Profil Kesehatan Indonesia 2025",
        "url": "https://kemkes.go.id/id/profil-kesehatan-indonesia-2025",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026-09-01",
        "coverage_period": "Tahun penuh 2025",
        "method": "Direct official HTML capture + resolve direct PDF download link",
        "discover_pdf": ("kemenkes_profil_kesehatan_2025.pdf", "RAW-KES-02"),
    },
    {
        "doc_id": "RAW-KES-03",
        "source_id": "SRC-08",
        "folder": "bpjs_kemenkes",
        "filename": "jdih_kemkes_permenkes_28_2014.pdf",
        "doc_name": "JDIH Kemenkes — Permenkes No. 28 Tahun 2014 tentang Pedoman Pelaksanaan Program JKN",
        "url": "https://jdih.kemkes.go.id/storage/documents/pdfs/2014permenkes028.pdf",
        "validity_tier": "A - Primary official source",
        "publication_date": "2014-06-11",
        "coverage_period": "Regulasi historis/pedoman JKN (wajib verifikasi perubahan pada Perpres 82/2018 & 59/2024)",
        "method": "Direct official JDIH PDF download",
    },
    # ---------------- KEMENHUB & TRANSPORTASI (SRC-09A, SRC-10A alt) ----------------
    {
        "doc_id": "RAW-HUB-01",
        "source_id": "SRC-09A",
        "folder": "transportasi",
        "filename": "kemenhub_lkip_2025.pdf",
        "doc_name": "PPID Kementerian Perhubungan — Laporan Kinerja (LKIP) Kemenhub Tahun 2025 (PDF)",
        "url": "https://ppid.dephub.go.id/fileupload/informasi-berkala/20260831135142.LKIP_Kemenhub_2025.pdf",
        "validity_tier": "B - Official secondary source",
        "publication_date": "2026-08-31",
        "coverage_period": "Tahun penuh 2025 (Januari - Desember 2025)",
        "method": "Direct official PDF download (5,86 MB, tanpa login)",
    },
    {
        "doc_id": "RAW-POL-01",
        "source_id": "SRC-10A",
        "folder": "transportasi",
        "filename": "eppid_polri_laka_2025.html",
        "doc_name": "EPPID Polri — Rilis Resmi Statistik Kecelakaan Lalu Lintas 2025 (Alternatif sah atas SSL error korlantas.polri.go.id)",
        "url": "https://eppid.polri.go.id/news/detail/8792",
        "validity_tier": "B - Official secondary source",
        "publication_date": "Cek tanggal artikel",
        "coverage_period": "2025 (verifikasi isi artikel)",
        "method": "Direct official HTML capture (tanpa bypass SSL)",
    },
    # ---------------- BPS (SRC-11A) ----------------
    {
        "doc_id": "RAW-BPS-01",
        "source_id": "SRC-11A",
        "folder": "bps",
        "filename": "bps_statistik_telekomunikasi_2025_page.html",
        "doc_name": "BPS — Halaman Publikasi Statistik Telekomunikasi Indonesia 2025",
        "url": "https://www.bps.go.id/id/publication/2026/08/31/49c6f2edbe4fdc176175d833/statistik-telekomunikasi-indonesia-2025.html",
        "validity_tier": "A - Primary official source",
        "publication_date": "2026-08-31",
        "coverage_period": "Tahun penuh 2025 (Susenas/Podes 2025)",
        "method": "Direct official HTML capture + resolve direct PDF download URL",
        "discover_bps_pdf": ("bps_statistik_telekomunikasi_2025.pdf", "RAW-BPS-02"),
    },
    {
        "doc_id": "RAW-BPS-03",
        "source_id": "SRC-11A",
        "folder": "bps",
        "filename": "bps_statistik_telekomunikasi_2024_page.html",
        "doc_name": "BPS — Halaman Publikasi Statistik Telekomunikasi Indonesia 2024 (Pembanding Tahunan Penuh 2024)",
        "url": "https://www.bps.go.id/id/publication/2025/08/29/beaa2be400eda6ce6c636ef8/statistik-telekomunikasi-indonesia-2024.html",
        "validity_tier": "A - Primary official source",
        "publication_date": "2025-08-29",
        "coverage_period": "Tahun penuh 2024 (Susenas/Podes 2024)",
        "method": "Direct official HTML capture + resolve direct PDF download URL",
        "discover_bps_pdf": ("bps_statistik_telekomunikasi_2024.pdf", "RAW-BPS-04"),
    },
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def download_file(url: str, dest: Path, timeout=(10, 45)):
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True, stream=True, verify=True)
    r.raise_for_status()
    total = 0
    with open(dest, "wb") as f:
        for chunk in r.iter_content(chunk_size=65536):
            if chunk:
                f.write(chunk)
                total += len(chunk)
    ct = r.headers.get("Content-Type", "").split(";")[0].strip()
    return r.status_code, r.url, ct, total


def append_csv(path: Path, header: list, rows: list):
    exists = path.exists() and path.stat().st_size > 0
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not exists:
            w.writerow(header)
        w.writerows(rows)


def main():
    now_str = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S+07:00")
    manifest_rows = []
    log_rows = []
    err_rows = []

    log_seq = 100
    err_seq = 100

    for item in TARGETS:
        log_seq += 1
        dest = RAW_DIR / item["folder"] / item["filename"]
        print(f"[{item['doc_id']}] Fetching {item['url']} ...", flush=True)
        try:
            st, final_u, ct, size = download_file(item["url"], dest)
            checksum = sha256_file(dest)
            rel_path = str(dest.relative_to(BASE_DIR)).replace("\\", "/")
            print(f"   -> OK ({st}, {ct}, {size:,} bytes) saved to {rel_path}", flush=True)

            manifest_rows.append([
                item["doc_id"], item["source_id"], item["doc_name"], item["validity_tier"],
                item["url"], final_u, rel_path, ct, size, checksum,
                item["publication_date"], item["coverage_period"], now_str, item["method"], "COLLECTED"
            ])
            log_rows.append([
                f"LOG-{log_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                item["doc_name"], item["url"], final_u, st, ct, "COLLECTED",
                f"Saved {size} bytes to {rel_path}; SHA256={checksum[:16]}"
            ])

            # Optional secondary official PDF resolution from downloaded HTML (BPS & Kemenkes)
            if "discover_bps_pdf" in item and "html" in ct.lower():
                pdf_fname, pdf_doc_id = item["discover_bps_pdf"]
                html_txt = dest.read_text(encoding="utf-8", errors="ignore")
                m = re.search(r'https://webapi\.bps\.go\.id/download\.php\?f=[A-Za-z0-9_\-=%]+', html_txt)
                if m:
                    pdf_url = m.group(0)
                    log_seq += 1
                    pdf_dest = RAW_DIR / item["folder"] / pdf_fname
                    print(f"[{pdf_doc_id}] Fetching resolved BPS PDF ...", flush=True)
                    try:
                        pst, pfin, pct, psize = download_file(pdf_url, pdf_dest, timeout=(10, 60))
                        # Validate PDF signature
                        sig = pdf_dest.read_bytes()[:5]
                        if sig != b"%PDF-":
                            raise ValueError(f"Expected PDF signature, got {sig!r} (CT={pct})")
                        pcs = sha256_file(pdf_dest)
                        prel = str(pdf_dest.relative_to(BASE_DIR)).replace("\\", "/")
                        print(f"   -> OK PDF ({pst}, {psize:,} bytes) saved to {prel}", flush=True)
                        manifest_rows.append([
                            pdf_doc_id, item["source_id"], item["doc_name"].replace("Halaman Publikasi", "Dokumen PDF Resmi"),
                            item["validity_tier"], pdf_url, pfin, prel, pct, psize, pcs,
                            item["publication_date"], item["coverage_period"], now_str,
                            "Direct official BPS download.php PDF (tanpa login)", "COLLECTED"
                        ])
                        log_rows.append([
                            f"LOG-{log_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                            pdf_fname, pdf_url, pfin, pst, pct, "COLLECTED",
                            f"Verified %PDF- signature; {psize} bytes; SHA256={pcs[:16]}"
                        ])
                    except Exception as pe:
                        err_seq += 1
                        print(f"   -> BPS PDF FAILED: {pe}", flush=True)
                        err_rows.append([
                            f"ERR-{err_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                            pdf_fname, pdf_url, "DOWNLOAD_ERROR", str(pe)[:200], "Retry atau unduh manual via bps.go.id"
                        ])
                else:
                    err_seq += 1
                    err_rows.append([
                        f"ERR-{err_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                        pdf_fname, item["url"], "LINK_NOT_FOUND", "Tautan webapi.bps.go.id/download.php tidak ditemukan pada HTML",
                        "Unduh manual dari halaman publikasi BPS"
                    ])

            if "discover_pdf" in item and "html" in ct.lower():
                pdf_fname, pdf_doc_id = item["discover_pdf"]
                html_txt = dest.read_text(encoding="utf-8", errors="ignore")
                # Look for direct download button / PDF link on kemkes page
                m = re.search(r'href=["\']([^"\']+(?:\.pdf|/download/[^"\']+|category-download[^"\']+))["\']', html_txt, re.I)
                # Prefer direct pdf or /download/ over category listing
                cands = re.findall(r'href=["\']([^"\']+)["\'][^>]*>\s*(?:<[^>]+>\s*)*Unduh', html_txt, re.I)
                pdf_url = None
                if cands:
                    pdf_url = urljoin(final_u, cands[0])
                elif m:
                    pdf_url = urljoin(final_u, m.group(1))
                if pdf_url:
                    log_seq += 1
                    pdf_dest = RAW_DIR / item["folder"] / pdf_fname
                    print(f"[{pdf_doc_id}] Fetching resolved Kemenkes download: {pdf_url}", flush=True)
                    try:
                        pst, pfin, pct, psize = download_file(pdf_url, pdf_dest, timeout=(10, 60))
                        sig = pdf_dest.read_bytes()[:5]
                        if sig != b"%PDF-":
                            # Remove non-PDF file to keep raw folder clean
                            pdf_dest.unlink(missing_ok=True)
                            raise ValueError(f"Resolved link returned non-PDF ({pct}, sig={sig!r})")
                        pcs = sha256_file(pdf_dest)
                        prel = str(pdf_dest.relative_to(BASE_DIR)).replace("\\", "/")
                        print(f"   -> OK PDF ({pst}, {psize:,} bytes) saved to {prel}", flush=True)
                        manifest_rows.append([
                            pdf_doc_id, item["source_id"], "Kemenkes RI — Dokumen PDF Profil Kesehatan Indonesia 2025",
                            item["validity_tier"], pdf_url, pfin, prel, pct, psize, pcs,
                            item["publication_date"], item["coverage_period"], now_str,
                            "Direct official Kemenkes PDF download (tanpa login)", "COLLECTED"
                        ])
                        log_rows.append([
                            f"LOG-{log_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                            pdf_fname, pdf_url, pfin, pst, pct, "COLLECTED",
                            f"Verified %PDF- signature; {psize} bytes; SHA256={pcs[:16]}"
                        ])
                    except Exception as pe:
                        err_seq += 1
                        print(f"   -> Kemenkes PDF note: {pe}", flush=True)
                        err_rows.append([
                            f"ERR-{err_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                            pdf_fname, pdf_url, "NON_PDF_OR_ERROR", str(pe)[:200], "Periksa tombol Unduh manual di kemkes.go.id"
                        ])

        except Exception as e:
            err_seq += 1
            print(f"   -> FAILED: {type(e).__name__}: {str(e)[:140]}", flush=True)
            manifest_rows.append([
                item["doc_id"], item["source_id"], item["doc_name"], item["validity_tier"],
                item["url"], "", "", "", 0, "",
                item["publication_date"], item["coverage_period"], now_str, item["method"],
                f"FAILED: {type(e).__name__}"
            ])
            log_rows.append([
                f"LOG-{log_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                item["doc_name"], item["url"], "", "", "", "ERROR",
                f"{type(e).__name__}: {str(e)[:180]}"
            ])
            err_rows.append([
                f"ERR-{err_seq:03d}", now_str, "PHASE_2_DATA_COLLECTION", item["source_id"],
                item["doc_name"], item["url"], "COLLECTION_ERROR", f"{type(e).__name__}: {str(e)[:180]}",
                "Catat sebagai kendala akses; gunakan alternatif resmi terverifikasi."
            ])

    # Write fresh raw_manifest.csv
    with open(MANIFEST_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "doc_id", "source_id", "doc_name", "validity_tier", "requested_url", "final_url",
            "local_raw_path", "content_type", "file_size_bytes", "sha256",
            "publication_date", "coverage_period", "retrieved_at_wib", "collection_method", "status"
        ])
        w.writerows(manifest_rows)

    append_csv(
        RETRIEVAL_LOG,
        ["log_id", "timestamp_wib", "phase", "source_id", "endpoint_label", "requested_url", "final_url", "http_status", "content_type", "audit_result", "notes"],
        log_rows,
    )
    if err_rows:
        append_csv(
            ERROR_LOG,
            ["error_id", "timestamp_wib", "phase", "source_id", "endpoint_label", "url", "issue_category", "details", "recommended_action"],
            err_rows,
        )

    ok_cnt = sum(1 for r in manifest_rows if r[-1] == "COLLECTED")
    fail_cnt = len(manifest_rows) - ok_cnt
    print(f"\nSUMMARY: Collected={ok_cnt}, Failed={fail_cnt}. Manifest -> {MANIFEST_CSV}", flush=True)


if __name__ == "__main__":
    main()
