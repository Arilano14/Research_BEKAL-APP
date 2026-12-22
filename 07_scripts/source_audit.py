"""
BEKAL Research & Data Intelligence — Phase 1: Source Availability Audit Generator
-------------------------------------------------------------------------------
Reproducible script that:
1. Reads audited source specifications from config/sources.yaml
2. Optionally re-probes live HTTP/robots.txt endpoints (--live) or uses verified
   2026-12-22 endpoint verification records
3. Writes audit logs to 08_logs/retrieval_log.csv and 08_logs/error_log.csv
4. Generates 01_source_audit/source_availability_audit.xlsx (4 sheets, formatted)
5. Renders 01_source_audit/source_priority_matrix.png (high-DPI, collision-free)

Usage:
    python 07_scripts/source_audit.py
    python 07_scripts/source_audit.py --live
"""

import argparse
import csv
import datetime
import json
import os
import re
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from PIL import Image, ImageDraw, ImageFont
import requests
import yaml


BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config" / "sources.yaml"
AUDIT_DIR = BASE_DIR / "01_source_audit"
LOG_DIR = BASE_DIR / "08_logs"

AUDIT_XLSX = AUDIT_DIR / "source_availability_audit.xlsx"
PRIORITY_PNG = AUDIT_DIR / "source_priority_matrix.png"
RETRIEVAL_LOG = LOG_DIR / "retrieval_log.csv"
ERROR_LOG = LOG_DIR / "error_log.csv"


# Verified live probe evidence captured on 2026-12-22 (WIB)
VERIFIED_ENDPOINTS_2026_12_22 = [
    ("LOG-001", "2026-12-22T12:53:00+07:00", "SRC-01", "YouTube @hanifproduktif", "https://www.youtube.com/@hanifproduktif", "https://www.youtube.com/@hanifproduktif", 200, "text/html", "HTTP 200; robots.txt Disallow: /api/, /comment, /feeds/videos.xml, /get_video_info; YOUTUBE_API_KEY tidak tersedia", "PERLU_IZIN"),
    ("LOG-002", "2026-12-22T12:53:00+07:00", "SRC-02A", "OJK Portal Utama", "https://www.ojk.go.id/", "https://www.ojk.go.id/Default.aspx", 200, "text/html", "HTTP 200; robots.txt 404", "OK"),
    ("LOG-003", "2026-12-22T12:56:00+07:00", "SRC-02A", "OJK RDKB November 2026 (SP 247)", "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/RDKB-November-2026.aspx", "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/RDKB-November-2026.aspx", 200, "text/html", "Terbit 8 Des 2026; Lampiran 1 PDF SP 247 tersedia langsung", "OK"),
    ("LOG-004", "2026-12-22T12:56:00+07:00", "SRC-02B", "OJK Satgas PASTI (SP 22, 17 Des 2026)", "https://www.ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-Pasti-Perkuat-Pencegahan-dan-Percepat-Penanganan-Aktivitas-Keuangan-Ilegal-Serta-Penipuan-Digital.aspx", "https://www.ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-Pasti-Perkuat-Pencegahan-dan-Percepat-Penanganan-Aktivitas-Keuangan-Ilegal-Serta-Penipuan-Digital.aspx", 200, "text/html", "Terbit 17 Des 2026; Lampiran 1 PDF tersedia langsung", "OK"),
    ("LOG-005", "2026-12-22T12:56:00+07:00", "SRC-02B", "OJK Satgas PASTI (SP 20, 2 Des 2026)", "https://ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-PASTI-Perkuat-Pemberantasan-Aktivitas-Keuangan-Ilegal,-23-Pergadaian-Ilegal-Dihentikan.aspx", "https://ojk.go.id/id/berita-dan-kegiatan/info-terkini/Pages/Satgas-PASTI-Perkuat-Pemberantasan-Aktivitas-Keuangan-Ilegal,-23-Pergadaian-Ilegal-Dihentikan.aspx", 200, "text/html", "Terbit 2 Des 2026; data entitas ilegal & IASC", "OK"),
    ("LOG-006", "2026-12-22T12:53:00+07:00", "SRC-02B", "Portal IASC OJK", "https://iasc.ojk.go.id/", "https://iasc.ojk.go.id/", 200, "text/html", "HTTP 200; alur pelaporan 4 langkah terbuka publik; robots.txt 404", "OK"),
    ("LOG-007", "2026-12-22T12:53:00+07:00", "SRC-02B", "Portal SIPASTI OJK", "https://sipasti.ojk.go.id/", "https://sipasti.ojk.go.id/", 200, "text/html", "HTTP 200; portal pelaporan entitas ilegal aktif", "OK"),
    ("LOG-008", "2026-12-22T12:53:00+07:00", "SRC-02C", "Portal APPK / Kontak 157 OJK", "https://kontak157.ojk.go.id/", "", None, "", "ConnectTimeout port 443 saat audit 2026-12-22", "ERROR"),
    ("LOG-009", "2026-12-22T12:53:00+07:00", "SRC-03A", "Kemendag Portal Utama & robots.txt", "https://www.kemendag.go.id/", "https://www.kemendag.go.id/", 200, "text/html", "HTTP 200; robots.txt EKSPLISIT Disallow: /*.pdf$, /*.zip$, /*.pptx$, /*.docx$", "RESTRICTED"),
    ("LOG-010", "2026-12-22T12:58:00+07:00", "SRC-03A", "Kemendag Siaran Pers 17 Des 2026 (3.207 Pengaduan)", "https://www.kemendag.go.id/berita/siaran-pers/kemendag-perkuat-koordinasi-lintas-sektor-untuk-tingkatkan-efektivitas-penanganan-pengaduan-konsumen", "https://www.kemendag.go.id/berita/siaran-pers/kemendag-perkuat-koordinasi-lintas-sektor-untuk-tingkatkan-efektivitas-penanganan-pengaduan-konsumen", 200, "text/html", "Terbit 17 Des 2026 20:00 WIB; terverifikasi 3.207 pengaduan (89,8% daring) Jan-Nov 2026; tautan PDF dilarang crawler oleh robots.txt", "OK"),
    ("LOG-011", "2026-12-22T12:53:00+07:00", "SRC-03B", "Ditjen PKTN / SIMPKTN / ODR", "https://ditjenpktn.kemendag.go.id/konsultasi-online", "https://ditjenpktn.kemendag.go.id/konsultasi-online", 200, "text/html", "HTTP 200 (SIMPKTN & ODR juga HTTP 200); simpktn robots.txt Disallow: /uploads/, /file/", "OK"),
    ("LOG-012", "2026-12-22T12:53:00+07:00", "SRC-04A", "Satu Data Kemnaker Portal & ID 4096/4099/3020", "https://satudata.kemnaker.go.id/data/kumpulan-data/4096", "https://satudata.kemnaker.go.id/data/kumpulan-data/4096", 200, "text/html", "HTTP 200; robots.txt Disallow: (terbuka); Client-Side React SPA (butuh browser/unduh manual verifikasi XLSX); 4099 & 3020 juga HTTP 200", "PARTIAL_SPA"),
    ("LOG-013", "2026-12-22T12:53:00+07:00", "SRC-04B", "Satu Data Kemnaker PHK Jan-Nov 2026 (ID 4115)", "https://satudata.kemnaker.go.id/data/kumpulan-data/4115", "https://satudata.kemnaker.go.id/data/kumpulan-data/4115", 200, "text/html", "HTTP 200; React SPA; perlu verifikasi/unduh XLSX via browser pada Phase 2", "PARTIAL_SPA"),
    ("LOG-014", "2026-12-22T12:53:00+07:00", "SRC-05A", "Dukcapil Portal Utama & Prosedur KTP-el / KK / Pengaduan", "https://dukcapil.kemendagri.go.id/page/read/ktp-el", "https://dukcapil.kemendagri.go.id/page/read/ktp-el", 200, "text/html", "HTTP 200; robots.txt Disallow: (terbuka); /page/read/akta-kelahiran mengalami ConnectTimeout intermiten", "OK"),
    ("LOG-015", "2026-12-22T12:56:00+07:00", "SRC-05A", "Dukcapil Prosedur Akta Kelahiran", "https://dukcapil.kemendagri.go.id/page/read/akta-kelahiran", "", None, "", "ConnectTimeout intermiten pada percobaan 2026-12-22 (retry pada Phase 2)", "ERROR"),
    ("LOG-016", "2026-12-22T12:56:00+07:00", "SRC-05B", "Dukcapil Artikel Historis Halo Dukcapil (Sep 2024)", "https://dukcapil.kemendagri.go.id/ikdnasional/read/kupas-tuntas-kiprah-halo-dukcapil-tujuh-tahun-tangani-7-8-juta-pengaduan-adminduk", "https://dukcapil.kemendagri.go.id/ikdnasional/read/kupas-tuntas-kiprah-halo-dukcapil-tujuh-tahun-tangani-7-8-juta-pengaduan-adminduk", 200, "text/html", "Terbit 05 Sep 2024; hanya angka kumulatif 7 tahun; statistik pengaduan rinci 2025-2026 DATA NOT FOUND", "DATA_NOT_FOUND"),
    ("LOG-017", "2026-12-22T12:53:00+07:00", "SRC-06", "SP4N-LAPOR! URL Statistik Lama", "https://www.lapor.go.id/statistik", "https://lapor.go.id/statistik", 404, "text/html", "HTTP 404 pada domain utama; lapor.go.id/robots.txt ConnectionError", "ERROR"),
    ("LOG-018", "2026-12-22T12:56:00+07:00", "SRC-06", "SP4N-LAPOR! Dashboard Statistik [BETA]", "https://s4p4n.lapor.go.id/statistik/sumber-laporan", "https://s4p4n.lapor.go.id/statistik/sumber-laporan", 200, "text/html", "HTTP 200 tanpa login; update 22/12/2026 00:32:23 WIB; grafik JS interaktif (tanpa ekspor Excel publik)", "PARTIAL_DASHBOARD"),
    ("LOG-019", "2026-12-22T12:56:00+07:00", "SRC-06", "KemenPANRB Rilis SP4N-LAPOR! 2025", "https://menpan.go.id/posts/tingkatkan-kepercayaan-publik-pemerintah-harus-jadi-pendengar-yang-baik", "", None, "", "SSLError (SSLCertVerificationError) pada domain menpan.go.id", "ERROR"),
    ("LOG-020", "2026-12-22T12:56:00+07:00", "SRC-07", "BPJS Kesehatan Portal & PDF Hak Kewajiban", "https://www.bpjs-kesehatan.go.id/uploads/information/4bd28c6ea8f022040f6eb93cfcd6e723.pdf", "https://www.bpjs-kesehatan.go.id/uploads/information/4bd28c6ea8f022040f6eb93cfcd6e723.pdf", 200, "application/pdf", "PDF tersedia langsung HTTP 200; robots.txt Allow: /; situs utama adalah SPA hash-routing (#/...)", "OK"),
    ("LOG-021", "2026-12-22T12:56:00+07:00", "SRC-08", "Kemenkes Profil Kesehatan Indonesia 2025", "https://kemkes.go.id/id/profil-kesehatan-indonesia-2025", "https://kemkes.go.id/id/profil-kesehatan-indonesia-2025", 200, "text/html", "HTTP 200 (di balik Cloudflare, tanpa challenge); terbit 01 Sep 2026; tombol Unduh publik tersedia", "OK"),
    ("LOG-022", "2026-12-22T12:53:00+07:00", "SRC-08", "JDIH Kemenkes Permenkes 28/2014 PDF", "https://jdih.kemkes.go.id/storage/documents/pdfs/2014permenkes028.pdf", "https://jdih.kemkes.go.id/storage/documents/pdfs/2014permenkes028.pdf", 200, "application/pdf", "HTTP 200 PDF; perlu silang dengan regulasi terbaru (Permenkes 47/2018 & Perpres 59/2024)", "OK"),
    ("LOG-023", "2026-12-22T12:56:00+07:00", "SRC-09A", "PPID Kemenhub LKIP 2025 PDF", "https://ppid.dephub.go.id/fileupload/informasi-berkala/20260831135142.LKIP_Kemenhub_2025.pdf", "https://ppid.dephub.go.id/fileupload/informasi-berkala/20260831135142.LKIP_Kemenhub_2025.pdf", 200, "application/pdf", "HTTP 200 PDF 5,86 MB; Last-Modified: 31 Aug 2026 06:52:35 GMT; bebas login", "OK"),
    ("LOG-024", "2026-12-22T12:53:00+07:00", "SRC-09B", "HUBNET Kemenhub (Dataset 1103)", "https://hubnet.dephub.go.id/dataset/content/dataset/1103", "https://hubnet.dephub.go.id/dataset/content/dataset/1103", 200, "text/html", "HTTP 200; contoh dataset bertanggal 16.07.2024; menu Login ada; portaldata.kemenhub.go.id DNS error", "PARTIAL_SPA"),
    ("LOG-025", "2026-12-22T12:53:00+07:00", "SRC-10A", "Korlantas Polri Situs Utama & /statistik-laka/", "https://korlantas.polri.go.id/", "", None, "", "SSLError (SSLCertVerificationError) pada korlantas.polri.go.id", "ERROR"),
    ("LOG-026", "2026-12-22T12:53:00+07:00", "SRC-10B", "Korlantas IRSMS", "https://irsms.korlantas.polri.go.id/", "https://irsms.korlantas.polri.go.id/login", 200, "text/html", "Redirect otomatis ke /login (IRSMS Login); memerlukan kredensial/izin resmi", "LOGIN_REQUIRED"),
    ("LOG-027", "2026-12-22T12:53:00+07:00", "SRC-10A", "EPPID Polri Berita Laka 2025", "https://eppid.polri.go.id/news/detail/8792", "https://eppid.polri.go.id/news/detail/8792", 200, "text/html", "Intermiten: HTTP 200 pada uji-1, ConnectTimeout pada uji-2", "INTERMITTENT"),
    ("LOG-028", "2026-12-22T12:56:00+07:00", "SRC-11A", "BPS Statistik Telekomunikasi Indonesia 2025", "https://www.bps.go.id/id/publication/2026/08/31/49c6f2edbe4fdc176175d833/statistik-telekomunikasi-indonesia-2025.html", "https://www.bps.go.id/id/publication/2026/08/31/49c6f2edbe4fdc176175d833/statistik-telekomunikasi-indonesia-2025.html", 200, "text/html", "HTTP 200 (Cloudflare tanpa challenge); rilis 31 Agu 2026; tautan unduh PDF webapi.bps.go.id/download.php bebas login", "OK"),
    ("LOG-029", "2026-12-22T12:53:00+07:00", "SRC-11B", "BPS WebAPI Portal & Dokumentasi", "https://webapi.bps.go.id/documentation/", "https://webapi.bps.go.id/documentation/", 200, "text/html", "HTTP 200; dokumentasi resmi tersedia; memerlukan BPS_API_KEY (ENV saat ini kosong)", "PERLU_IZIN"),
    ("LOG-030", "2026-12-22T12:53:00+07:00", "ENV", "Chrome DevTools Remote Debugging", "http://localhost:9222", "", None, "", "DevToolsActivePort tidak ditemukan (Chrome remote debugging belum diaktifkan oleh pengguna)", "ERROR"),
]


CATEGORY_COVERAGE = [
    ("CAT-01", "Administrasi", "TIDAK DITEMUKAN (statistik rinci KTP/KK/Akta 2025-2026 tidak tersedia; hanya artikel kumulatif 2024)", "Tersedia (Portal Dukcapil: KTP-el, KK, Akta, Pengaduan + regulasi)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Gunakan prosedur resmi + riset primer; JANGAN ganti statistik Dukcapil dengan agregat SP4N-LAPOR!"),
    ("CAT-02", "Uang & Transaksi", "Tersedia (OJK RDKB Nov 2026 APPK parsial 2026; Satgas PASTI & IASC s.d. Nov 2026 via PDF resmi)", "Tersedia Sebagian (IASC 4 langkah & SIPASTI terbuka; Kontak 157 timeout -> pakai POJK 22/2023)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Bukti resmi paling kuat & aktual (Des 2026); bedakan definisi APPK vs Satgas PASTI vs IASC."),
    ("CAT-03", "Kesehatan", "Tersedia Sebagian (Kemenkes Profil Kesehatan 2025 tersedia; PDF Laporan BPJS 2025 perlu diambil di SPA)", "Tersedia (PDF Hak & Kewajiban BPJS + JDIH Kemenkes; silangkan dengan Perpres 59/2024 & Permenkes 47/2018)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Wajib pasang guardrail keselamatan darurat (IGD/PSC 119); jangan samakan jumlah peserta dengan masalah prosedural."),
    ("CAT-04", "Pekerjaan", "Tersedia Sebagian (Satu Data Kemnaker ID 4096/4099 Mediator Okt 2026 & ID 4115 PHK Jan-Nov 2026; SPA butuh unduh browser)", "Perlu Verifikasi Regulasi (UU PPHI No. 2/2004, UU Cipta Kerja/PP 35/2021, PP JKP pada Phase 2)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Dataset XLSX Kemnaker paling terstruktur (Kelas A); cek apakah angka bulanan vs akumulasi."),
    ("CAT-05", "Transportasi", "Tersedia Sebagian (Kemenhub LKIP 2025 PDF tersedia; Korlantas SSL error & IRSMS login-gated)", "Perlu Alternatif Sah (UU 22/2009 LLAJ, Perpol Laka, Jasa Raharja karena Korlantas SSL error)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Gunakan LKIP Kemenhub 2025 + BPS Statistik Transportasi + regulasi LLAJ; jangan paksakan akses IRSMS."),
    ("CAT-06", "Konsumen & Jasa", "Tersedia Sebagian (Siaran Pers Kemendag 17 Des 2026: 3.207 aduan, 89,8% daring Jan-Nov 2026; tanpa CSV/XLSX rinci)", "Tersedia (Kanal PKTN, SIMPKTN, ODR, WA resmi + UU 8/1999 & PP 80/2019 PMSE)", "Perlu Izin / Manual (YouTube @hanifproduktif)", "Perlu Izin / Manual (YouTube API v3 / Manual)", "Belum Tersedia (Menunggu survei & wawancara tim BEKAL)", "Patuhi robots.txt Kemendag (jangan crawl *.pdf); catat periode parsial 11 bulan 2026."),
]


def load_sources():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_live_check(rows):
    headers = {"User-Agent": "BEKAL-Research-Audit/1.0 (Academic UX Research)"}
    updated = []
    now_iso = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S+07:00")
    for row in rows:
        log_id, _, src_id, label, url, _, _, _, note, _ = row
        if not url.startswith("http") or "localhost" in url:
            updated.append(row)
            continue
        try:
            r = requests.get(url, headers=headers, timeout=(6, 10), allow_redirects=True, stream=True)
            ct = r.headers.get("Content-Type", "").split(";")[0].strip()
            r.close()
            st = "OK" if r.status_code == 200 else "ERROR"
            updated.append((log_id, now_iso, src_id, label, url, r.url, r.status_code, ct, f"Live re-check HTTP {r.status_code} | {note}", st))
        except Exception as e:
            updated.append((log_id, now_iso, src_id, label, url, "", None, "", f"Live re-check error: {type(e).__name__}: {str(e)[:100]}", "ERROR"))
    return updated


def write_logs(endpoint_rows):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(RETRIEVAL_LOG, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "log_id", "timestamp_wib", "phase", "source_id", "endpoint_label",
            "requested_url", "final_url", "http_status", "content_type",
            "audit_result", "notes"
        ])
        for r in endpoint_rows:
            log_id, ts, src_id, label, req_u, fin_u, code, ct, note, status = r
            w.writerow([log_id, ts, "PHASE_1_SOURCE_AUDIT", src_id, label, req_u, fin_u, code if code is not None else "", ct, status, note])

    err_rows = [r for r in endpoint_rows if r[9] in ("ERROR", "LOGIN_REQUIRED", "PERLU_IZIN", "RESTRICTED", "DATA_NOT_FOUND", "INTERMITTENT")]
    with open(ERROR_LOG, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "error_id", "timestamp_wib", "phase", "source_id", "endpoint_label",
            "url", "issue_category", "details", "recommended_action"
        ])
        for idx, r in enumerate(err_rows, start=1):
            _, ts, src_id, label, req_u, _, code, _, note, status = r
            action_map = {
                "ERROR": "Catat gagal akses; jangan bypass keamanan; gunakan alternatif resmi terverifikasi.",
                "LOGIN_REQUIRED": "Jangan bypass login; gunakan data publik alternatif atau izin resmi tertulis.",
                "PERLU_IZIN": "Minta persetujuan & API key resmi dari pengguna atau gunakan metode manual yang sah.",
                "RESTRICTED": "Patuhi robots.txt; ambil hanya halaman HTML yang diizinkan atau unduh manual.",
                "DATA_NOT_FOUND": "Tandai resmi DATA NOT FOUND; jangan substitusi dengan indikator lembaga lain.",
                "INTERMITTENT": "Ulangi akses terbatas saat server stabil di Phase 2.",
            }
            w.writerow([
                f"ERR-{idx:03d}", ts, "PHASE_1_SOURCE_AUDIT", src_id, label,
                req_u, status, note, action_map.get(status, "")
            ])


def build_excel(cfg, endpoint_rows):
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()

    # Palette
    NAVY = "1B365D"
    SLATE = "334E68"
    LIGHT_BG = "F4F7FA"
    BORDER_HEX = "D0D7DE"

    STATUS_FILLS = {
        "Tersedia": PatternFill("solid", fgColor="DCFCE7"),
        "Tersedia Sebagian": PatternFill("solid", fgColor="E0F2FE"),
        "Perlu Izin": PatternFill("solid", fgColor="FEF3C7"),
        "Tidak Dapat Diakses": PatternFill("solid", fgColor="FEE2E2"),
        "Tidak Ditemukan": PatternFill("solid", fgColor="E5E7EB"),
    }
    STATUS_FONTS = {
        "Tersedia": Font(name="Segoe UI", size=10, bold=True, color="166534"),
        "Tersedia Sebagian": Font(name="Segoe UI", size=10, bold=True, color="075985"),
        "Perlu Izin": Font(name="Segoe UI", size=10, bold=True, color="92400E"),
        "Tidak Dapat Diakses": Font(name="Segoe UI", size=10, bold=True, color="991B1B"),
        "Tidak Ditemukan": Font(name="Segoe UI", size=10, bold=True, color="374151"),
    }

    thin_side = Side(style="thin", color=BORDER_HEX)
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    header_fill = PatternFill("solid", fgColor=NAVY)
    header_font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
    body_font = Font(name="Segoe UI", size=10, color="1F2937")
    bold_font = Font(name="Segoe UI", size=10, bold=True, color="111827")
    zebra_fill = PatternFill("solid", fgColor=LIGHT_BG)

    # ---------------- SHEET 1: 01_Source_Audit_Master ----------------
    ws1 = wb.active
    ws1.title = "01_Source_Audit_Master"

    ws1.merge_cells("A1:AB1")
    ws1["A1"] = "BEKAL RESEARCH — PHASE 1: SOURCE AVAILABILITY & VALIDITY AUDIT (CUTOFF: 22 DESEMBER 2026)"
    ws1["A1"].font = Font(name="Segoe UI", size=13, bold=True, color="FFFFFF")
    ws1["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws1["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws1.row_dimensions[1].height = 30

    ws1.merge_cells("A2:AB2")
    ws1["A2"] = "Standar: Tidak ada data fiktif; 3 tanggal dicatat terpisah (Publication Date, Data Coverage Period, Retrieval Date); kelas validitas A-E tidak dicampur; skor prioritas (1-5) adalah alat bantu internal."
    ws1["A2"].font = Font(name="Segoe UI", size=9.5, italic=True, color="334155")
    ws1["A2"].fill = PatternFill("solid", fgColor="EBF1F6")
    ws1["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws1.row_dimensions[2].height = 22

    columns = [
        ("source_id", "ID Sumber", 11),
        ("parent_group", "Kelompok Sumber (1-11 + Primer)", 24),
        ("nama_sumber", "Nama Sumber", 34),
        ("instansi_pemilik", "Instansi / Pemilik Sumber", 28),
        ("kelas_validitas", "Kelas Validitas (A-E)", 26),
        ("kategori_bekal", "Kategori BEKAL", 22),
        ("url_halaman_utama", "URL Halaman Utama", 30),
        ("url_halaman_data_spesifik", "URL Halaman Data Spesifik (Terverifikasi)", 42),
        ("jenis_data_tersedia", "Jenis Data yang Tersedia", 42),
        ("data_coverage_period", "Periode Cakupan Data (Coverage Period)", 30),
        ("publication_date", "Tanggal Publikasi (Publication Date)", 26),
        ("last_updated_date", "Tanggal Pembaruan Terakhir", 24),
        ("retrieval_date", "Tanggal Akses / Audit (Retrieval Date)", 16),
        ("format_data", "Format Data", 20),
        ("dapat_diunduh", "Dapat Diunduh?", 22),
        ("akses_tanpa_login", "Akses Tanpa Login?", 22),
        ("dokumentasi_api", "Dokumentasi API?", 22),
        ("pembatasan_akses", "Pembatasan Akses & Kendala Teknis", 40),
        ("scraping_diizinkan", "Scraping Diizinkan?", 26),
        ("granularity_data", "Granularitas (Agregat vs Individual)", 28),
        ("kelengkapan_metadata", "Kelengkapan Metadata", 32),
        ("potensi_duplikasi", "Potensi Duplikasi", 32),
        ("potensi_bias", "Potensi Bias & Risiko Interpretasi", 38),
        ("kegunaan_untuk_bekal", "Kegunaan untuk BEKAL (RQ1-RQ8)", 34),
        ("status_ketersediaan", "Status Ketersediaan", 20),
        ("prioritas_phase2", "Prioritas Phase 2", 24),
        ("skor_relevansi_validitas", "Skor Relevansi & Validitas (Internal 1-5)", 15),
        ("skor_aksesibilitas_legalitas", "Skor Aksesibilitas & Legalitas (Internal 1-5)", 15),
        ("metode_pengambilan_sah_dan_alternatif", "Metode Pengambilan Sah & Alternatif Phase 2", 44),
    ]
    # Re-merge title rows across 29 cols (A..AC)
    ws1.unmerge_cells("A1:AB1")
    ws1.unmerge_cells("A2:AB2")
    ws1.merge_cells("A1:AC1")
    ws1.merge_cells("A2:AC2")

    header_row = 4
    ws1.row_dimensions[header_row].height = 34
    for col_idx, (_, title, width) in enumerate(columns, start=1):
        c = ws1.cell(row=header_row, column=col_idx, value=title)
        c.font = header_font
        c.fill = header_fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border
        ws1.column_dimensions[get_column_letter(col_idx)].width = width

    sources = cfg["sources"]
    for idx, src in enumerate(sources, start=1):
        r_num = header_row + idx
        is_zebra = (idx % 2 == 0)
        max_lines = 3
        for col_idx, (key, _, width) in enumerate(columns, start=1):
            val = src.get(key, "")
            c = ws1.cell(row=r_num, column=col_idx, value=val)
            c.border = cell_border
            c.font = bold_font if key in ("source_id", "nama_sumber") else body_font
            if isinstance(val, (int, float)):
                c.alignment = Alignment(horizontal="center", vertical="top")
                c.number_format = "0.0"
            elif key in ("source_id", "retrieval_date", "status_ketersediaan"):
                c.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
            else:
                c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)

            if key == "status_ketersediaan" and val in STATUS_FILLS:
                c.fill = STATUS_FILLS[val]
                c.font = STATUS_FONTS[val]
            elif is_zebra:
                c.fill = zebra_fill

            if isinstance(val, str):
                est_lines = max(1, (len(val) // max(12, width - 3)) + 1)
                if est_lines > max_lines:
                    max_lines = est_lines
        ws1.row_dimensions[r_num].height = min(135, max(36, max_lines * 15))

    ws1.freeze_panes = "D5"
    ws1.auto_filter.ref = f"A{header_row}:AC{header_row + len(sources)}"

    # ---------------- SHEET 2: 02_HTTP_Verification_Log ----------------
    ws2 = wb.create_sheet("02_HTTP_Verification_Log")
    ws2.merge_cells("A1:J1")
    ws2["A1"] = "BUKTI VERIFIKASI TEKNIS ENDPOINT (HTTP STATUS, ROBOTS.TXT, SSL, LOGIN GATE — 22 DESEMBER 2026)"
    ws2["A1"].font = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
    ws2["A1"].fill = PatternFill("solid", fgColor=SLATE)
    ws2["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws2.row_dimensions[1].height = 28

    log_cols = [
        ("Log ID", 11),
        ("Timestamp (WIB)", 24),
        ("Source ID", 11),
        ("Label Endpoint", 32),
        ("URL Diuji", 44),
        ("URL Akhir (Redirect)", 44),
        ("HTTP Status", 13),
        ("Content-Type", 18),
        ("Status Audit", 18),
        ("Temuan Teknis & Kebijakan Akses", 50),
    ]
    ws2.row_dimensions[3].height = 28
    for i, (t, w) in enumerate(log_cols, start=1):
        c = ws2.cell(row=3, column=i, value=t)
        c.font = header_font
        c.fill = header_fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border
        ws2.column_dimensions[get_column_letter(i)].width = w

    res_fills = {
        "OK": PatternFill("solid", fgColor="DCFCE7"),
        "PARTIAL_SPA": PatternFill("solid", fgColor="E0F2FE"),
        "PARTIAL_DASHBOARD": PatternFill("solid", fgColor="E0F2FE"),
        "PERLU_IZIN": PatternFill("solid", fgColor="FEF3C7"),
        "LOGIN_REQUIRED": PatternFill("solid", fgColor="FEF3C7"),
        "RESTRICTED": PatternFill("solid", fgColor="FEF3C7"),
        "INTERMITTENT": PatternFill("solid", fgColor="FFEDD5"),
        "ERROR": PatternFill("solid", fgColor="FEE2E2"),
        "DATA_NOT_FOUND": PatternFill("solid", fgColor="E5E7EB"),
    }
    for idx, r in enumerate(endpoint_rows, start=1):
        rn = 3 + idx
        log_id, ts, src_id, label, req_u, fin_u, code, ct, note, status = r
        vals = [log_id, ts, src_id, label, req_u, fin_u, code if code is not None else "N/A", ct or "-", status, note]
        for ci, v in enumerate(vals, start=1):
            c = ws2.cell(row=rn, column=ci, value=v)
            c.font = bold_font if ci in (1, 9) else body_font
            c.border = cell_border
            c.alignment = Alignment(horizontal="center" if ci in (1, 3, 7, 9) else "left", vertical="top", wrap_text=True)
            if ci == 9 and status in res_fills:
                c.fill = res_fills[status]
            elif idx % 2 == 0:
                c.fill = zebra_fill
        ws2.row_dimensions[rn].height = 38
    ws2.freeze_panes = "D4"
    ws2.auto_filter.ref = f"A3:J{3 + len(endpoint_rows)}"

    # ---------------- SHEET 3: 03_Category_Coverage_Map ----------------
    ws3 = wb.create_sheet("03_Category_Coverage_Map")
    ws3.merge_cells("A1:H1")
    ws3["A1"] = "CAKUPAN & KEKOSONGAN BUKTI PER KATEGORI BEKAL (STATUS PHASE 1 — 22 DESEMBER 2026)"
    ws3["A1"].font = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
    ws3["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws3["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws3.row_dimensions[1].height = 28

    cov_cols = [
        ("ID", 10),
        ("Kategori BEKAL", 20),
        ("Statistik Resmi (Kelas A/B)", 36),
        ("Prosedur & Regulasi Resmi (Kelas A)", 36),
        ("Konten Eksplorasi YouTube (Kelas C)", 28),
        ("Komentar Publik Anonim (Kelas C)", 28),
        ("Data Primer Survei/Wawancara (Kelas D)", 28),
        ("Catatan Kritis & Strategi Phase 2", 42),
    ]
    ws3.row_dimensions[3].height = 30
    for i, (t, w) in enumerate(cov_cols, start=1):
        c = ws3.cell(row=3, column=i, value=t)
        c.font = header_font
        c.fill = header_fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border
        ws3.column_dimensions[get_column_letter(i)].width = w

    for idx, row in enumerate(CATEGORY_COVERAGE, start=1):
        rn = 3 + idx
        for ci, val in enumerate(row, start=1):
            c = ws3.cell(row=rn, column=ci, value=val)
            c.font = bold_font if ci in (1, 2) else body_font
            c.border = cell_border
            c.alignment = Alignment(horizontal="center" if ci == 1 else "left", vertical="top", wrap_text=True)
            vlow = str(val).lower()
            if ci in (3, 4, 5, 6, 7):
                if vlow.startswith("tersedia ("):
                    c.fill = STATUS_FILLS["Tersedia"]
                elif vlow.startswith("tersedia sebagian"):
                    c.fill = STATUS_FILLS["Tersedia Sebagian"]
                elif vlow.startswith("perlu "):
                    c.fill = STATUS_FILLS["Perlu Izin"]
                elif vlow.startswith("tidak ditemukan") or vlow.startswith("belum tersedia"):
                    c.fill = STATUS_FILLS["Tidak Ditemukan"]
        ws3.row_dimensions[rn].height = 66
    ws3.freeze_panes = "C4"

    # ---------------- SHEET 4: 04_Methodology_Legend ----------------
    ws4 = wb.create_sheet("04_Methodology_Legend")
    ws4.merge_cells("A1:C1")
    ws4["A1"] = "KLASIFIKASI VALIDITAS SUMBER, STATUS AUDIT, DAN ATURAN KEBARUAN DATA"
    ws4["A1"].font = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
    ws4["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws4["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws4.row_dimensions[1].height = 28

    legend_rows = [
        ("KLASIFIKASI VALIDITAS SUMBER (TIDAK BOLEH DICAMPUR)", "", ""),
        ("A - Primary official source", "Dokumen, dataset, peraturan, atau statistik langsung dari lembaga berwenang.", "Contoh: Dataset XLSX Satu Data Kemnaker, PDF BPS Susenas, Prosedur resmi Dukcapil, Regulasi JDIH."),
        ("B - Official secondary source", "Siaran pers, ringkasan, laporan kinerja, atau publikasi resmi.", "Contoh: Siaran Pers RDKB OJK, Siaran Pers Satgas PASTI, Siaran Pers Kemendag, LKIP Kemenhub 2025."),
        ("C - Exploratory social source", "Konten kreator dan komentar publik untuk menemukan pola isu (BUKAN otoritas hukum/prosedur).", "Contoh: Kanal YouTube @hanifproduktif & komentar teranonimisasi."),
        ("D - Primary research", "Survei dan wawancara aktual yang dikumpulkan langsung oleh tim BEKAL.", "Belum tersedia pada Phase 1; dilarang membuat data sintetis."),
        ("E - Supporting source", "Sumber pendukung untuk konteks (mis. liputan media), BUKAN bukti utama.", "Tidak digunakan sebagai pengganti data resmi Kelas A/B."),
        ("", "", ""),
        ("STATUS KETERSEDIAAN AUDIT", "", ""),
        ("Tersedia", "Halaman & data/dokumen resmi terverifikasi aktif (HTTP 200) dan dapat diakses sesuai kebijakan tanpa izin khusus.", "Siap masuk antrean pengambilan Phase 2."),
        ("Tersedia Sebagian", "Sebagian data tersedia, namun ada keterbatasan (mis. SPA perlu browser, hanya narasi tanpa CSV/XLSX, atau periode parsial).", "Diambil dengan catatan metodologis & batasan cakupan."),
        ("Perlu Izin", "Memerlukan API Key resmi, akun login terotorisasi, atau persetujuan kebijakan platform.", "Membutuhkan persetujuan/kredensial pengguna atau metode alternatif sah."),
        ("Tidak Dapat Diakses", "Gagal diakses secara aman saat audit (mis. SSLCertVerificationError atau ConnectTimeout).", "Jangan bypass keamanan; gunakan alternatif resmi terverifikasi."),
        ("Tidak Ditemukan", "Tidak ditemukan data publik sesuai cakupan yang dicari (DATA NOT FOUND).", "Dilarang mengganti dengan angka indikator lembaga lain."),
        ("", "", ""),
        ("ATURAN KEBARUAN & SKOR PRIORITAS INTERNAL", "", ""),
        ("3 Tanggal Terpisah", "Setiap sumber mencatat Publication Date, Data Coverage Period, dan Retrieval Date secara terpisah.", "Cutoff audit: 2026-12-22 (WIB)."),
        ("Larangan Perbandingan Parsial", "Data parsial 2026 (mis. Jan-Nov 2026 / Okt 2026) dilarang dibandingkan langsung dengan data tahun penuh 2025.", "Tandai eksplisit sebagai periode parsial."),
        ("Skor Prioritas Internal (1-5)", "Skor Relevansi-Validitas & Aksesibilitas-Legalitas pada matriks hanya alat bantu perencanaan internal Phase 1.", "Bukan indeks ilmiah tervalidasi."),
    ]
    ws4.column_dimensions["A"].width = 30
    ws4.column_dimensions["B"].width = 58
    ws4.column_dimensions["C"].width = 52

    for idx, (a, b, c_txt) in enumerate(legend_rows, start=3):
        c1 = ws4.cell(row=idx, column=1, value=a)
        c2 = ws4.cell(row=idx, column=2, value=b)
        c3 = ws4.cell(row=idx, column=3, value=c_txt)
        if b == "" and c_txt == "" and a != "":
            ws4.merge_cells(start_row=idx, start_column=1, end_row=idx, end_column=3)
            c1.font = Font(name="Segoe UI", size=10.5, bold=True, color="FFFFFF")
            c1.fill = PatternFill("solid", fgColor=SLATE)
            c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
            ws4.row_dimensions[idx].height = 24
        elif a != "":
            for ci, cell in enumerate((c1, c2, c3), start=1):
                cell.font = bold_font if ci == 1 else body_font
                cell.border = cell_border
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            if a in STATUS_FILLS:
                c1.fill = STATUS_FILLS[a]
                c1.font = STATUS_FONTS[a]
            ws4.row_dimensions[idx].height = 34
        else:
            ws4.row_dimensions[idx].height = 12

    wb.save(AUDIT_XLSX)


def load_font(bold=False, italic=False, size=24):
    font_dir = Path(r"C:\Windows\Fonts")
    if bold:
        cand = [font_dir / "segoeuib.ttf", font_dir / "arialbd.ttf"]
    elif italic:
        cand = [font_dir / "segoeuii.ttf", font_dir / "ariali.ttf"]
    else:
        cand = [font_dir / "segoeui.ttf", font_dir / "arial.ttf"]
    for p in cand:
        if p.exists():
            return ImageFont.truetype(str(p), size=size)
    return ImageFont.load_default()


def build_priority_matrix_png(cfg):
    """
    Renders a clean, publication-grade 2400x1500 px (supersampled 2x from 4800x3000)
    Source Priority Matrix PNG with zero overlapping labels and clear accessibility.
    """
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    S = 2  # 2x supersampling for crisp anti-aliased lines & typography
    W, H = 2400 * S, 1500 * S
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    # Fonts
    f_title = load_font(bold=True, size=34 * S)
    f_sub = load_font(bold=False, size=20 * S)
    f_sec = load_font(bold=True, size=19 * S)
    f_axis = load_font(bold=True, size=21 * S)
    f_tick = load_font(bold=False, size=18 * S)
    f_quad = load_font(bold=True, size=18 * S)
    f_quad_sub = load_font(bold=False, size=15 * S)
    f_lbl = load_font(bold=True, size=15 * S)
    f_lbl_sub = load_font(bold=False, size=13 * S)
    f_leg = load_font(bold=False, size=17 * S)
    f_leg_b = load_font(bold=True, size=18 * S)
    f_foot = load_font(italic=True, size=15 * S)

    # Header block
    draw.rectangle([0, 0, W, 155 * S], fill="#1B365D")
    draw.text(
        (70 * S, 30 * S),
        "Sebagian Besar Sumber Resmi Siap Diambil pada Phase 2; YouTube, IRSMS, & Dukcapil Butuh Alternatif",
        font=f_title,
        fill="#FFFFFF",
    )
    n_total = len(cfg["sources"])
    n_ext = n_total - 1
    draw.text(
        (70 * S, 88 * S),
        f"Matriks Prioritas Sumber Phase 1 ({n_ext} Sub-Sumber dari 11 Lembaga Target + 1 Placeholder Riset Primer; n = {n_total})  |  Cutoff Audit: 22 Desember 2026 (WIB)",
        font=f_sub,
        fill="#CBD5E1",
    )

    # Plot bounding box
    px0, py0 = 180 * S, 235 * S
    px1, py1 = 1750 * S, 1260 * S
    pw, ph = px1 - px0, py1 - py0

    # Coordinate transform: X in [0.5, 5.4], Y in [1.4, 5.72]
    xmin, xmax = 0.5, 5.4
    ymin, ymax = 1.4, 5.72

    def to_xy(xv, yv):
        x = px0 + (xv - xmin) / (xmax - xmin) * pw
        y = py1 - (yv - ymin) / (ymax - ymin) * ph
        return int(round(x)), int(round(y))

    qx, qy = to_xy(3.3, 3.6)

    # Quadrant subtle fills
    draw.rectangle([qx, py0, px1, qy], fill="#F0FDF4")     # Top-Right: P1 Ready
    draw.rectangle([px0, py0, qx, qy], fill="#FFFBEB")     # Top-Left: High Value, Needs Permission/Alt
    draw.rectangle([qx, qy, px1, py1], fill="#F8FAFC")     # Bottom-Right: Optional Supporting
    draw.rectangle([px0, qy, qx, py1], fill="#FEF2F2")     # Bottom-Left: Unavailable / Defer

    # Grid lines
    for xv in [1, 2, 3, 4, 5]:
        gx, _ = to_xy(xv, ymin)
        draw.line([(gx, py0), (gx, py1)], fill="#E2E8F0", width=2 * S)
        draw.text((gx - 8 * S, py1 + 16 * S), str(xv), font=f_tick, fill="#475569")
    for yv in [2, 3, 4, 5]:
        _, gy = to_xy(xmin, yv)
        draw.line([(px0, gy), (px1, gy)], fill="#E2E8F0", width=2 * S)
        draw.text((px0 - 38 * S, gy - 12 * S), str(yv), font=f_tick, fill="#475569")

    # Quadrant dividers
    draw.line([(qx, py0), (qx, py1)], fill="#94A3B8", width=3 * S)
    draw.line([(px0, qy), (px1, qy)], fill="#94A3B8", width=3 * S)

    # Plot outer frame
    draw.rectangle([px0, py0, px1, py1], outline="#334155", width=3 * S)

    # Quadrant corner banners
    draw.text((qx + 22 * S, py0 + 18 * S), "KUADRAN I — PRIORITAS UTAMA PHASE 2", font=f_quad, fill="#166534")
    draw.text((qx + 22 * S, py0 + 44 * S), "Validitas tinggi & dapat diakses sah (unduh resmi / HTML)", font=f_quad_sub, fill="#15803D")

    draw.text((px0 + 22 * S, py0 + 18 * S), "KUADRAN II — BERNILAI TINGGI, BUTUH IZIN / ALTERNATIF", font=f_quad, fill="#92400E")
    draw.text((px0 + 22 * S, py0 + 44 * S), "API Key, SPA/browser, atau pengganti regulasi sah", font=f_quad_sub, fill="#B45309")

    draw.text((px0 + 22 * S, py1 - 62 * S), "KUADRAN IV — KENDALA AKSES / DATA TIDAK DITEMUKAN", font=f_quad, fill="#991B1B")
    draw.text((px0 + 22 * S, py1 - 36 * S), "Tandai DATA NOT FOUND atau jangan bypass login/SSL", font=f_quad_sub, fill="#B91C1C")

    draw.text((qx + 22 * S, py1 - 62 * S), "KUADRAN III — PENDUKUNG OPSIONAL", font=f_quad, fill="#475569")
    draw.text((qx + 22 * S, py1 - 36 * S), "Akses terbuka, relevansi sekunder", font=f_quad_sub, fill="#64748B")

    # Axis titles
    draw.text((px0 + pw // 2 - 330 * S, py1 + 60 * S), "Skor Aksesibilitas & Legalitas Pengambilan (Skala Internal 1 – 5)", font=f_axis, fill="#0F172A")
    # Vertical Y axis label via rotated temporary image
    y_lbl_txt = "Skor Relevansi & Validitas Bukti untuk BEKAL (Skala Internal 1 – 5)"
    ytmp = Image.new("RGBA", (900 * S, 60 * S), (255, 255, 255, 0))
    yd = ImageDraw.Draw(ytmp)
    yd.text((10 * S, 10 * S), y_lbl_txt, font=f_axis, fill="#0F172A")
    yrot = ytmp.rotate(90, expand=True)
    img.paste(yrot, (55 * S, py0 + ph // 2 - 430 * S), yrot)

    # Status color palette (colorblind-safe & high contrast)
    STATUS_COLORS = {
        "Tersedia": ("#15803D", "#DCFCE7"),
        "Tersedia Sebagian": ("#0369A1", "#E0F2FE"),
        "Perlu Izin": ("#D97706", "#FEF3C7"),
        "Tidak Dapat Diakses": ("#DC2626", "#FEE2E2"),
        "Tidak Ditemukan": ("#4B5563", "#E5E7EB"),
    }

    # Explicit non-overlapping label anchor coordinates (data-space x, y for top-left of pill)
    # Carefully spaced around dense clusters with clean leader lines so ZERO boxes overlap.
    LABEL_LAYOUT = {
        # Quadrant II & IV (Left side — plenty of open room)
        "SRC-12":  ("SRC-12 Riset Primer BEKAL [D]",       (2.12, 5.06)),
        "SRC-02C": ("SRC-02C Kontak 157 (Timeout) [A]",    (1.62, 4.18)),
        "SRC-10A": ("SRC-10A Korlantas (SSL Err) [A]",     (1.62, 3.86)),
        "SRC-10B": ("SRC-10B Korlantas IRSMS [A]",         (1.12, 3.44)),
        "SRC-01":  ("SRC-01 YouTube @hanif [C]",           (1.66, 3.64)),
        "SRC-09B": ("SRC-09B Kemenhub HUBNET [A]",         (2.94, 3.16)),
        "SRC-05B": ("SRC-05B Dukcapil Stat Rinci [B]",     (1.64, 2.04)),
        "SRC-06":  ("SRC-06 SP4N-LAPOR! [BETA] [A]",       (3.34, 3.74)),

        # Dense cluster A (X=3.0..4.3, Y=4.3..4.5) — fanned cleanly outward
        "SRC-11B": ("SRC-11B BPS WebAPI [A]",              (2.02, 4.44)),
        "SRC-04B": ("SRC-04B Kemnaker PHK/JKP [A]",        (2.44, 4.14)),
        "SRC-03A": ("SRC-03A Kemendag SP PKTN [B]",        (3.46, 4.24)),
        "SRC-03B": ("SRC-03B SIMPKTN/ODR [A]",             (4.46, 4.48)),
        "SRC-09A": ("SRC-09A Kemenhub LKIP 2025 [B]",      (4.32, 3.96)),

        # Dense cluster B (X=3.5..4.9, Y=4.8..5.0) — cleanly tiered below top banner
        "SRC-04A": ("SRC-04A Kemnaker Mediator [A]",       (2.42, 4.84)),
        "SRC-07":  ("SRC-07 BPJS Kesehatan [A]",           (2.84, 5.20)),
        "SRC-05A": ("SRC-05A Dukcapil Prosedur [A]",       (3.52, 4.60)),
        "SRC-08":  ("SRC-08 Kemenkes Profil/JDIH [A]",     (4.44, 4.68)),
        "SRC-02A": ("SRC-02A OJK RDKB/APPK [B]",           (3.78, 5.22)),
        "SRC-02B": ("SRC-02B Satgas PASTI/IASC [B]",       (4.56, 5.14)),
        "SRC-11A": ("SRC-11A BPS Stat Tel 2025 [A]",       (4.52, 4.90)),
    }

    # Slight visual jitter ONLY for exact coordinate ties so both dots remain distinct,
    # while reporting exact values in audit xlsx
    JITTER = {
        "SRC-02A": (-0.05, 0.05),
        "SRC-02B": (0.05, -0.05),
        "SRC-02C": (0.0, 0.06),
        "SRC-10A": (0.0, -0.06),
        "SRC-08":  (0.04, 0.02),
        "SRC-05A": (-0.04, -0.02),
    }

    # First pass: draw connector lines behind pills
    pill_boxes = []
    for src in cfg["sources"]:
        sid = src["source_id"]
        xv = float(src["skor_aksesibilitas_legalitas"])
        yv = float(src["skor_relevansi_validitas"])
        jx, jy = JITTER.get(sid, (0.0, 0.0))
        cx, cy = to_xy(xv + jx, yv + jy)
        status = src["status_ketersediaan"]
        stroke, fill = STATUS_COLORS.get(status, ("#334155", "#F1F5F9"))

        full_txt, (lx_d, ly_d) = LABEL_LAYOUT[sid]
        lx, ly = to_xy(lx_d, ly_d)
        tb = draw.textbbox((0, 0), full_txt, font=f_lbl)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad_x, pad_y = 8 * S, 4 * S
        bx0, by0 = lx, ly - th // 2 - pad_y
        bx1, by1 = lx + tw + 2 * pad_x, by0 + th + 2 * pad_y

        # Clamp inside plot box
        if bx1 > px1 - 10 * S:
            shift = bx1 - (px1 - 10 * S)
            bx0 -= shift
            bx1 -= shift
        if bx0 < px0 + 10 * S:
            shift = (px0 + 10 * S) - bx0
            bx0 += shift
            bx1 += shift

        # Connect dot to nearest edge center of pill
        tx = max(bx0, min(cx, bx1))
        ty = max(by0, min(cy, by1))
        draw.line([(cx, cy), (tx, ty)], fill="#64748B", width=2 * S)
        pill_boxes.append((sid, cx, cy, bx0, by0, bx1, by1, pad_x, pad_y, full_txt, stroke))

    # Second pass: draw label pills cleanly
    for sid, cx, cy, bx0, by0, bx1, by1, pad_x, pad_y, full_txt, stroke in pill_boxes:
        draw.rounded_rectangle(
            [bx0, by0, bx1, by1],
            radius=6 * S,
            fill="#FFFFFF",
            outline=stroke,
            width=2 * S,
        )
        draw.text((bx0 + pad_x, by0 + pad_y - 1 * S), full_txt, font=f_lbl, fill="#0F172A")

    # Third pass: draw dots on top
    for sid, cx, cy, *_rest, stroke in pill_boxes:
        r = 11 * S
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=stroke, outline="#FFFFFF", width=3 * S)

    # ---------------- RIGHT SIDEBAR: LEGEND & SUMMARY ----------------
    sx0 = 1805 * S
    sx1 = 2345 * S
    draw.rounded_rectangle([sx0, py0, sx1, py1], radius=14 * S, fill="#F8FAFC", outline="#CBD5E1", width=2 * S)

    y_cur = py0 + 28 * S
    draw.text((sx0 + 26 * S, y_cur), f"STATUS KETERSEDIAAN (n = {n_total} entri)", font=f_sec, fill="#0F172A")
    y_cur += 44 * S

    # Compute exact counts dynamically from cfg
    counts = {}
    for src in cfg["sources"]:
        st = src["status_ketersediaan"]
        counts[st] = counts.get(st, 0) + 1

    order_status = ["Tersedia", "Tersedia Sebagian", "Perlu Izin", "Tidak Dapat Diakses", "Tidak Ditemukan"]
    for st in order_status:
        stroke, fill = STATUS_COLORS[st]
        cnt = counts.get(st, 0)
        draw.ellipse([sx0 + 30 * S, y_cur + 4 * S, sx0 + 50 * S, y_cur + 24 * S], fill=stroke, outline="#FFFFFF", width=2 * S)
        draw.text((sx0 + 66 * S, y_cur), f"{st} ({cnt})", font=f_leg, fill="#1E293B")
        y_cur += 38 * S

    y_cur += 18 * S
    draw.line([(sx0 + 24 * S, y_cur), (sx1 - 24 * S, y_cur)], fill="#CBD5E1", width=2 * S)
    y_cur += 26 * S

    draw.text((sx0 + 26 * S, y_cur), "KELAS VALIDITAS SUMBER", font=f_sec, fill="#0F172A")
    y_cur += 40 * S
    tiers = [
        ("[A]", "Primary official source (dataset/regulasi)"),
        ("[B]", "Official secondary (siaran pers/LKIP)"),
        ("[C]", "Exploratory social (YouTube — non-hukum)"),
        ("[D]", "Primary research (survei/wawancara BEKAL)"),
    ]
    for code, desc in tiers:
        draw.text((sx0 + 28 * S, y_cur), code, font=f_leg_b, fill="#1B365D")
        draw.text((sx0 + 78 * S, y_cur + 1 * S), desc, font=f_lbl_sub, fill="#334155")
        y_cur += 34 * S

    y_cur += 18 * S
    draw.line([(sx0 + 24 * S, y_cur), (sx1 - 24 * S, y_cur)], fill="#CBD5E1", width=2 * S)
    y_cur += 26 * S

    draw.text((sx0 + 26 * S, y_cur), "RINGKASAN KEPUTUSAN PHASE 2", font=f_sec, fill="#0F172A")
    y_cur += 42 * S
    bullets = [
        "1. Langsung ambil (P1): OJK RDKB/Satgas",
        "   PASTI/IASC, BPS Stat Tel 2025, Kemenhub",
        "   LKIP 2025, Kemenkes Profil 2025, Kemendag",
        "   HTML SP, & Prosedur Dukcapil.",
        "2. Via Browser/Manual: Satu Data Kemnaker",
        "   XLSX (4096, 4115, 3020) & BPJS SPA.",
        "3. Butuh Izin/Key: YouTube Data API v3",
        "   (@hanifproduktif) & BPS WebAPI (opsional).",
        "4. Jangan Paksakan: Korlantas SSL error,",
        "   IRSMS login gate, & Kemendag /*.pdf$ bot.",
        "5. DATA NOT FOUND: Stat pengaduan rinci",
        "   Dukcapil 2025-2026 & Riset Primer BEKAL.",
    ]
    for line in bullets:
        is_head = line[0].isdigit()
        draw.text((sx0 + 26 * S, y_cur), line, font=f_lbl if is_head else f_lbl_sub, fill="#0F172A" if is_head else "#334155")
        y_cur += 28 * S if is_head else 24 * S

    # Footer
    draw.line([(70 * S, 1390 * S), (2345 * S, 1390 * S)], fill="#CBD5E1", width=2 * S)
    draw.text(
        (70 * S, 1408 * S),
        "Sumber: Audit ketersediaan langsung 11 lembaga/kanal target + placeholder riset primer pada 22 Desember 2026 (bekal_research/01_source_audit/source_availability_audit.xlsx).",
        font=f_foot,
        fill="#475569",
    )
    draw.text(
        (70 * S, 1438 * S),
        "Catatan Metodologis: Skor sumbu X & Y (1–5) merupakan alat bantu prioritisasi internal Phase 1, bukan indeks ilmiah tervalidasi. Titik dengan skor sama digeser tipis (±0,05) agar tidak tumpang tindih.",
        font=f_foot,
        fill="#64748B",
    )

    out_img = img.resize((2400, 1500), Image.Resampling.LANCZOS)
    out_img.save(PRIORITY_PNG, format="PNG", optimize=True)


def main():
    parser = argparse.ArgumentParser(description="BEKAL Phase 1 Source Audit Generator")
    parser.add_argument("--live", action="store_true", help="Re-probe HTTP endpoints live before generating outputs")
    args = parser.parse_args()

    cfg = load_sources()
    endpoint_rows = run_live_check(VERIFIED_ENDPOINTS_2026_12_22) if args.live else VERIFIED_ENDPOINTS_2026_12_22

    write_logs(endpoint_rows)
    build_excel(cfg, endpoint_rows)
    build_priority_matrix_png(cfg)

    print(f"Generated: {AUDIT_XLSX}")
    print(f"Generated: {PRIORITY_PNG}")
    print(f"Generated: {RETRIEVAL_LOG}")
    print(f"Generated: {ERROR_LOG}")


if __name__ == "__main__":
    main()
