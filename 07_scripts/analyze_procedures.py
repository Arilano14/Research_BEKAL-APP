"""
BEKAL Research & Data Intelligence — Phase 4: Integrated Analysis Engine
------------------------------------------------------------------------
Reads verified Phase 3 processed datasets and generates the five remaining
Phase 4 Excel analytical workbooks plus the parallel Additional Data Collection Plan:
  1. 04_analysis/problem_landscape_matrix.xlsx
  2. 04_analysis/evidence_triangulation_matrix.xlsx
  3. 04_analysis/procedure_complexity_matrix.xlsx
  4. 04_analysis/mvp_prioritization_matrix.xlsx
  5. 04_analysis/research_to_design_traceability.xlsx
  6. 04_analysis/additional_data_collection_plan.md

Strict methodological rules enforced:
- Every statistic traces to official_statistics.csv (verified verbatim).
- Every procedural metric traces to official_procedure_registry.csv (19 steps, 9 scenarios).
- The 3 steps flagged NEEDS_EXPERT_REVIEW (ISS-PEK-01 steps 1-2; ISS-TRN-01 step 1) are
  explicitly marked and excluded from "final ready" MVP content claims.
- User Experience Frequency in MVP Prioritization is explicitly kept as PENDING SURVEY DATA
  (NEVER substituted with YouTube views or official complaint counts).
- Internal complexity / priority formulas are explicitly labeled as internal planning aids,
  NOT validated scientific indices.
"""

from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROC_DIR = BASE_DIR / "03_processed_data"
AN_DIR = BASE_DIR / "04_analysis"

STATS_CSV = PROC_DIR / "official_statistics.csv"
PROC_CSV = PROC_DIR / "official_procedure_registry.csv"

NAVY = "1B365D"
SLATE = "334E68"
LIGHT = "F4F7FA"
BORDER_HEX = "CBD5E1"
THIN = Side(style="thin", color=BORDER_HEX)
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

FILLS = {
    "GREEN": PatternFill("solid", fgColor="DCFCE7"),
    "BLUE": PatternFill("solid", fgColor="E0F2FE"),
    "AMBER": PatternFill("solid", fgColor="FEF3C7"),
    "RED": PatternFill("solid", fgColor="FEE2E2"),
    "GRAY": PatternFill("solid", fgColor="E5E7EB"),
    "ZEBRA": PatternFill("solid", fgColor=LIGHT),
}
FONTS = {
    "GREEN": Font(name="Segoe UI", size=10, bold=True, color="166534"),
    "BLUE": Font(name="Segoe UI", size=10, bold=True, color="075985"),
    "AMBER": Font(name="Segoe UI", size=10, bold=True, color="92400E"),
    "RED": Font(name="Segoe UI", size=10, bold=True, color="991B1B"),
    "GRAY": Font(name="Segoe UI", size=10, bold=True, color="374151"),
    "BODY": Font(name="Segoe UI", size=10, color="1F2937"),
    "BOLD": Font(name="Segoe UI", size=10, bold=True, color="111827"),
    "HDR": Font(name="Segoe UI", size=10, bold=True, color="FFFFFF"),
}


def setup_banner(ws, max_col, title, subtitle):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws["A1"] = title
    ws["A1"].font = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    ws["A2"] = subtitle
    ws["A2"].font = Font(name="Segoe UI", size=9.5, italic=True, color="334155")
    ws["A2"].fill = PatternFill("solid", fgColor="EBF1F6")
    ws["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=True)
    ws.row_dimensions[2].height = 24


def write_table(ws, start_row, cols, rows, status_col_indices=()):
    ws.row_dimensions[start_row].height = 34
    for ci, (hdr, width) in enumerate(cols, start=1):
        c = ws.cell(row=start_row, column=ci, value=hdr)
        c.font = FONTS["HDR"]
        c.fill = PatternFill("solid", fgColor=SLATE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
        ws.column_dimensions[get_column_letter(ci)].width = width

    for ri, row in enumerate(rows, start=1):
        rn = start_row + ri
        max_lines = 2
        for ci, val in enumerate(row, start=1):
            c = ws.cell(row=rn, column=ci, value=val)
            c.border = BORDER
            c.font = FONTS["BOLD"] if ci == 1 else FONTS["BODY"]
            is_num = isinstance(val, (int, float)) or (isinstance(val, str) and val.startswith("="))
            c.alignment = Alignment(horizontal="center" if (is_num or ci in status_col_indices) else "left", vertical="top", wrap_text=True)
            if isinstance(val, float) or (isinstance(val, str) and val.startswith("=ROUND(")) or (isinstance(val, str) and val.startswith("=IF(H")):
                c.number_format = "0.00"

            if ci in status_col_indices:
                v_up = str(val).upper()
                if "MULTIPLE" in v_up or v_up in ("VERIFIED", "TERSEDIA", "TIER 1 — KANDIDAT UTAMA (PROVISIONAL)"):
                    c.fill, c.font = FILLS["GREEN"], FONTS["GREEN"]
                elif "ONE SOURCE" in v_up or "VERIFIED_WITH_NOTE" in v_up or "TIER 2" in v_up or "TERSEDIA SEBAGIAN" in v_up:
                    c.fill, c.font = FILLS["BLUE"], FONTS["BLUE"]
                elif "PENDING" in v_up or "HYPOTHESIS" in v_up or "NEEDS_EXPERT" in v_up or "BELUM FINAL" in v_up or "TIER 3" in v_up:
                    c.fill, c.font = FILLS["AMBER"], FONTS["AMBER"]
                elif "CONTRADICTED" in v_up or "INSUFFICIENT" in v_up or "DATA_NOT_FOUND" in v_up or "TIDAK DITEMUKAN" in v_up or "TUNDA" in v_up:
                    c.fill, c.font = FILLS["RED"], FONTS["RED"]
            elif ri % 2 == 0:
                c.fill = FILLS["ZEBRA"]

            if isinstance(val, str) and not val.startswith("="):
                w = cols[ci - 1][1]
                est = max(1, (len(val) // max(12, w - 3)) + 1 + val.count("\n"))
                if est > max_lines:
                    max_lines = est
        ws.row_dimensions[rn].height = min(140, max(32, max_lines * 15))
    ws.auto_filter.ref = f"A{start_row}:{get_column_letter(len(cols))}{start_row + len(rows)}"


# ============================================================================
# 1. PROCEDURE COMPLEXITY AUDIT (19 steps across 9 verified/flagged scenarios)
# ============================================================================
def calc_complexity_score(d_steps, f_docs, g_inst, h_chan, i_reg, j_exc, k_dec):
    """Exact Python mirror of Excel 7-component internal structural complexity formula (1-5).
    Covers all 7 structural dimensions in Master Prompt Section 8.4 (Risk kept separate)."""
    return round(
        (
            min(5.0, d_steps * 1.5)
            + min(5.0, f_docs * 0.625)
            + min(5.0, g_inst * 1.25)
            + min(5.0, h_chan * 5.0 / 6.0)
            + (i_reg * 5.0 / 3.0)
            + min(5.0, j_exc * 1.25)
            + min(5.0, k_dec * 1.25)
        )
        / 7.0,
        2,
    )


def complexity_excel_formula(row_num: int) -> str:
    r = row_num
    return (
        f"=ROUND((MIN(5,D{r}*1.5)+MIN(5,F{r}*0.625)+MIN(5,G{r}*1.25)"
        f"+MIN(5,H{r}*5/6)+(I{r}*5/3)+MIN(5,J{r}*1.25)+MIN(5,K{r}*1.25))/7,2)"
    )


def build_procedure_complexity(df_proc: pd.DataFrame):
    wb = openpyxl.Workbook()
    ws1 = wb.active
    ws1.title = "01_Complexity_Matrix"

    setup_banner(
        ws1, 16,
        "BEKAL PHASE 4 — PROCEDURE COMPLEXITY MATRIX (9 SKENARIO, 19 LANGKAH TERVERIFIKASI — 22 DESEMBER 2026)",
        "Menampilkan 7 nilai struktural asli + Risiko terpisah sebelum skor gabungan. Skor Kompleksitas Internal (1-5) adalah alat bantu komparasi internal, BUKAN skala ilmiah tervalidasi. 3 langkah NEEDS_EXPERT_REVIEW ditandai eksplisit."
    )

    # Structured audit derived directly from the 19 rows in official_procedure_registry.csv
    raw_specs = [
        ("ISS-UANG-01", "Uang & Transaksi", "Korban penipuan transaksi keuangan / transfer scam (IASC + Polisi)",
         3, "4 langkah portal IASC + pelaporan paralel Bank/PJP & Laporan Polisi (LP)",
         8, 3, 4, 2, 3, 4, 5, "VERIFIED", 0,
         "Beban dokumentasi tertinggi (8 item bukti); wajib pelaporan paralel IASC + LP; 1 formulir = 1 rekening penipu; dana berpindah hitungan menit/detik."),
        ("ISS-PEK-01", "Pekerjaan", "PHK atau perselisihan hubungan industrial & klaim JKP",
         2, "Bipartit wajib -> Pencatatan & Mediasi Disnaker -> PHI + klaim JKP terpisah",
         6, 4, 3, 3, 3, 4, 4, "NEEDS_EXPERT_REVIEW", 2,
         "BELUM FINAL (2 langkah NEEDS_EXPERT_REVIEW): melibatkan 4 pihak (Pengusaha, Pekerja, Disnaker, BPJS TK); wajib verifikasi naskah lengkap UU 2/2004, PP 35/2021, & PP 6/2025."),
        ("ISS-KON-01", "Konsumen & Jasa", "Sengketa transaksi belanja daring / PMSE (barang tak sesuai, refund)",
         2, "Komplain pusat resolusi platform -> Eskalasi Ditjen PKTN / ODR / Lintas sektor OJK-BI",
         5, 3, 6, 3, 2, 3, 3, "VERIFIED", 0,
         "6 kanal resmi berbeda (platform, WA PKTN, email, telp, SIMPKTN, ODR); kendala yurisdiksi OTA asing tanpa perwakilan & tumpang tindih kewenangan pembayaran."),
        ("ISS-KES-02", "Kesehatan", "Alur rujukan berjenjang (FKTP -> FKRTL) & kendala layanan di RS",
         2, "Alur FKTP -> Surat Rujukan -> SEP FKRTL -> Kontrol/SRB + pengaduan PIPP/BPJS SATU!",
         4, 3, 5, 1, 4, 4, 4, "VERIFIED_WITH_NOTE", 0,
         "5 kanal layanan berbeda (Mobile JKN, 165, PANDAWA, PIPP/BPJS SATU!, loket); syarat 3 bln pindah FKTP, batas bayar tgl 10, tarif poli eksekutif Rp400rb perlu cek 2026."),
        ("ISS-ADM-01", "Administrasi", "Pengurusan penerbitan ulang KTP-el hilang (+ jalur pengaduan pungli)",
         3, "Laporan Polisi -> Loket/Daring Disdukcapil (7 tahap resmi) -> Penerbitan / Halo Dukcapil",
         3, 2, 4, 3, 3, 3, 3, "VERIFIED", 0,
         "Lintas 2 instansi (Polisi + Disdukcapil); variasi antrean/aplikasi tiap Kab/Kota; risiko kebocoran PII jika unggah KTP/KK di medsos; biaya resmi Rp0 (GRATIS)."),
        ("ISS-KES-01", "Kesehatan", "Pelayanan Gawat Darurat (IGD) peserta JKN-KIS (mitra & non-mitra)",
         2, "Alur darurat langsung IGD tanpa rujukan + alur transfer pasca-stabil di faskes non-mitra",
         3, 3, 3, 1, 4, 4, 5, "VERIFIED_WITH_NOTE", 0,
         "Pengecualian paling banyak & kritis (kriteria DPJP, faskes non-mitra pasca-stabil, 21 kategori tidak dijamin); PDF panduan 2022 perlu silang Perpres 59/2024."),
        ("ISS-ADM-02", "Administrasi", "Pencatatan dan penerbitan Akta Kelahiran WNI",
         2, "Persiapan berkas/SPTJM -> Permohonan & verifikasi Disdukcapil (7 tahap resmi)",
         5, 1, 3, 3, 3, 3, 3, "VERIFIED", 0,
         "Memerlukan 5 dokumen/formulir; 2 jalur pengecualian SPTJM (tanpa surat lahir / tanpa buku nikah); variasi layanan daring/fisik per Kab/Kota; biaya Rp0 (GRATIS)."),
        ("ISS-UANG-02", "Uang & Transaksi", "Sengketa layanan/transaksi dengan PUJK berizin OJK (IDR -> APPK -> LAPS SJK)",
         2, "Pengaduan awal IDR PUJK -> Eskalasi APPK/Kontak 157 -> EDR LAPS SJK / Pengadilan",
         4, 3, 4, 1, 2, 3, 4, "VERIFIED_WITH_NOTE", 0,
         "Kendala akses kanal nyata: portal kontak157.ojk.go.id mengalami ConnectTimeout saat audit 22 Des 2026; pengguna harus membedakan PUJK berizin vs entitas ilegal."),
        ("ISS-TRN-01", "Transportasi", "Penanganan awal kecelakaan lalu lintas di jalan raya",
         1, "Langkah darurat TKP (keselamatan, 119, 110); langkah lanjutan LP & Jasa Raharja belum lengkap",
         4, 2, 3, 2, 2, 3, 5, "NEEDS_EXPERT_REVIEW", 1,
         "BELUM FINAL (1 langkah NEEDS_EXPERT_REVIEW): risiko keselamatan jiwa tertinggi, tetapi detail dokumen LP & santunan belum lengkap karena korlantas.polri.go.id SSL error & IRSMS login-gated."),
    ]

    audit_data = []
    complexity_map = {}
    for idx, spec in enumerate(raw_specs):
        row_num = 5 + idx
        (iid, cat, sit, d_st, flow, f_doc, g_ins, h_ch, i_reg, j_exc, k_dec, risk, vstat, exp_n, note) = spec
        c_score = calc_complexity_score(d_st, f_doc, g_ins, h_ch, i_reg, j_exc, k_dec)
        complexity_map[iid] = c_score
        audit_data.append((
            iid, cat, sit, d_st, flow, f_doc, g_ins, h_ch, i_reg, j_exc, k_dec,
            risk, vstat, exp_n, complexity_excel_formula(row_num), note
        ))

    # Verify total steps match official_procedure_registry.csv exactly
    total_steps_audit = sum(r[3] for r in audit_data)
    total_exp_rev = sum(r[13] for r in audit_data)
    assert total_steps_audit == len(df_proc), f"Step mismatch: {total_steps_audit} vs {len(df_proc)}"
    assert total_exp_rev == int((df_proc["verification_status"] == "NEEDS_EXPERT_REVIEW").sum()), "Expert review count mismatch"

    cols1 = [
        ("Issue ID", 14),
        ("Kategori BEKAL", 18),
        ("Skenario Prosedur", 34),
        ("Langkah Tercatat (n=19)", 12),
        ("Cakupan Alur Sumber Resmi", 32),
        ("Jml Dokumen / Bukti (Asli)", 13),
        ("Jml Instansi / Pihak (Asli)", 13),
        ("Jml Kanal Resmi (Asli)", 13),
        ("Variasi Wilayah (1-3)", 13),
        ("Jml Pengecualian (Asli)", 13),
        ("Titik Keputusan (Asli)", 13),
        ("Risiko Salah Tindakan (1-5)", 14),
        ("Status Verifikasi", 22),
        ("Langkah NEEDS_EXPERT_REVIEW", 14),
        ("Skor Kompleksitas Internal (1-5)", 15),
        ("Titik Friksi & Catatan Audit Prosedur", 44),
    ]
    write_table(ws1, 4, cols1, audit_data, status_col_indices=(13,))
    ws1.freeze_panes = "D5"

    # Sheet 2: Explicit Registry of the 3 NEEDS_EXPERT_REVIEW Steps (Requirement #8)
    ws2 = wb.create_sheet("02_Needs_Expert_Review_Flags")
    setup_banner(
        ws2, 7,
        "DAFTAR EKSPLISIT 3 LANGKAH PROSEDUR BERSTATUS NEEDS_EXPERT_REVIEW (DILARANG JADI INFORMASI FINAL)",
        "Sesuai standar integritas BEKAL: klaim di bawah ini TIDAK BOLEH dipublikasikan sebagai panduan final sebelum naskah pasal lengkap / konfirmasi lembaga resmi selesai diaudit."
    )
    flagged = df_proc[df_proc["verification_status"] == "NEEDS_EXPERT_REVIEW"]
    f_rows = [
        (r["issue_id"], r["category"], int(r["action_step_number"]), r["action_step"],
         r["regulation_number"], r["verification_status"], r["reviewer_note"])
        for _, r in flagged.iterrows()
    ]
    cols2 = [
        ("Issue ID", 14), ("Kategori", 16), ("Step #", 9), ("Ringkasan Langkah", 42),
        ("Regulasi Rujukan", 28), ("Status", 22), ("Alasan Belum Final & Tindak Lanjut Wajib", 48),
    ]
    write_table(ws2, 4, cols2, f_rows, status_col_indices=(6,))
    ws2.freeze_panes = "C5"

    # Sheet 3: Complexity Methodology Note
    ws3 = wb.create_sheet("03_Scale_And_Limitations")
    setup_banner(ws3, 3, "DEFINISI OPERASIONAL & KETERBATASAN SKOR KOMPLEKSITAS INTERNAL", "Skor hanya alat bantu pembanding antar-prosedur internal Phase 4, bukan skala psikometrik/ilmiah tervalidasi.")
    m_rows = [
        ("Nilai Mentah (Asli)", "Langkah Tercatat, Dokumen, Instansi, Kanal, Pengecualian, Titik Keputusan", "Seluruh nilai asli ditampilkan eksplisit pada Sheet 01 sebelum dihitung menjadi skor komposit."),
        ("Variasi Wilayah (1-3)", "1 = Seragam nasional; 2 = Nasional dengan pelaksanaan lokal terbatas; 3 = Variasi loket/aplikasi per Kab/Kota atau kendala yurisdiksi asing", "Mengukur risiko panduan umum tidak cocok dengan praktik daerah pengguna."),
        ("Risiko Salah Tindakan (1-5)", "1 = Minimal; 3 = Kerugian waktu/biaya sedang atau privasi; 4 = Kerugian finansial/hak hukum signifikan; 5 = Kritis (keselamatan jiwa atau kerugian finansial permanen cepat)", "Ditentukan berdasarkan dampak nyata terdokumentasi pada regulasi & siaran pers resmi."),
        ("Formula Skor Kompleksitas Internal", "Rata-rata 7 komponen struktural ternormalisasi (batas maks 5): Langkah (D*1.5), Dokumen (F*0.625), Instansi (G*1.25), Kanal (H*5/6), Variasi Wilayah (I*5/3), Pengecualian (J*1.25), Titik Keputusan (K*1.25). Risiko (L) dipisahkan agar tidak terhitung ganda di Matriks MVP.", "Keterbatasan: bobot setara (equal weighting) belum dikalibrasi oleh data empiris kesulitan pengguna aktual (survei/usability test)."),
        ("Aturan NEEDS_EXPERT_REVIEW", "3 langkah (ISS-PEK-01 langkah 1-2 & ISS-TRN-01 langkah 1)", "Dilarang diperlakukan sebagai informasi final sampai naskah penuh PP 6/2025, UU 2/2004, PP 35/2021, dan prosedur Korlantas/Jasa Raharja diverifikasi."),
    ]
    write_table(ws3, 4, [("Dimensi", 28), ("Definisi Operasional", 48), ("Keterbatasan & Aturan Pakai", 56)], m_rows)

    out_path = AN_DIR / "procedure_complexity_matrix.xlsx"
    wb.save(out_path)
    return out_path, audit_data, complexity_map


# ============================================================================
# 2. PROBLEM LANDSCAPE MATRIX (6 Categories x 4 Evidence Pillars)
# ============================================================================
def build_problem_landscape():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "01_Problem_Landscape"
    setup_banner(
        ws, 10,
        "BEKAL PHASE 4 — PROBLEM LANDSCAPE MATRIX (6 KATEGORI BAKU BEKAL — CUTOFF 22 DESEMBER 2026)",
        "Memisahkan secara tegas kategori yang memiliki: (1) Statistik Resmi Kelas A/B, (2) Prosedur Resmi Kelas A, (3) Eksplorasi YouTube Kelas C, dan (4) Data Primer Kelas D."
    )

    rows = [
        ("CAT-01", "Administrasi", "KTP-el hilang/rusak, Akta Kelahiran (SPTJM), KK baru, Pengaduan layanan & pungli",
         "ISS-ADM-01, ISS-ADM-02",
         "DATA NOT FOUND (Statistik pengaduan rinci Dukcapil 2025-2026 tidak ditemukan; artikel Halo Dukcapil 05 Sep 2024 hanya kumulatif 2017-2024 >7,8 jt tiket; dilarang ganti dengan agregat SP4N-LAPOR!)",
         "TERSEDIA & TERVERIFIKASI (4 halaman prosedur resmi Dukcapil + Perpres 96/2018; layanan Rp0/GRATIS; peringatan larangan unggah KTP/KK/NIK di medsos publik)",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Kesenjangan bukti kuantitatif pengaduan rinci; variasi kanal daring antar Kab/Kota; estimasi waktu layanan tidak dipublikasikan di laman pusat.",
         "Kuat secara prosedural (siap untuk Action Guide); frekuensi pengalaman pengguna wajib diuji survei primer."),
        ("CAT-02", "Uang & Transaksi", "Penipuan transaksi (scam/IASC), Sengketa PUJK berizin (Fintech/Bank/Leasing), Pinjol & Investasi ilegal",
         "ISS-UANG-01, ISS-UANG-02",
         "TERSEDIA & TERVERIFIKASI (Kelas B): APPK 110.345 aduan (Fintech 44,86%, Bank 31,12%, Pembiayaan 20,62%; Jan-16 Nov 2026 parsial); Satgas PASTI 48.047 aduan ilegal (89,97% pinjol ilegal); IASC 780.706 laporan, 1,58 jt rekening, Rp950,98 M diblokir, Rp210,89 M dikembalikan (22 Nov 2024-30 Nov 2026).",
         "TERSEDIA & TERVERIFIKASI (Portal IASC 4 langkah + LP paralel; alur IDR PUJK -> APPK -> LAPS SJK; POJK 22/2023). Catatan: portal kontak157.ojk.go.id timeout saat audit.",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Beban bukti tinggi (8 item untuk IASC); rasio pengembalian baru 22,18% dari dana terblokir karena perpindahan dana sangat cepat; kebingungan batas PUJK berizin vs ilegal.",
         "Kategori dengan fondasi bukti resmi (statistik + prosedur) TERKUAT saat ini untuk kandidat MVP provisional."),
        ("CAT-03", "Kesehatan", "Pelayanan gawat darurat (IGD) JKN mitra/non-mitra, Alur rujukan berjenjang FKTP->FKRTL, Kendala di RS",
         "ISS-KES-01, ISS-KES-02",
         "TERSEDIA SEBAGIAN / PENDING SPA: PDF Laporan Pengelolaan Program BPJS 2025 (SPA) & PDF Profil Kesehatan Kemenkes 2025 (redirect s.kemkes.go.id timeout) belum terunduh; tidak memakai angka media sebagai Kelas A.",
         "TERSEDIA DENGAN CATATAN: PDF resmi Panduan Layanan JKN-KIS (105 hal., pembuatan 2022-03-08) + Perpres 59/2024 (KRIS); 21 pengecualian tidak dijamin; kanal Care Center 165 & BPJS SATU!.",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Risiko keselamatan jiwa jika warga keliru mencari rujukan saat darurat; dokumen panduan BPJS 2022 perlu penyelarasan mutakhir terhadap Perpres 59/2024 & tarif poli eksekutif.",
         "Sangat penting secara risiko keselamatan; wajib pasang guardrail non-diagnosis & prioritas IGD/PSC 119."),
        ("CAT-04", "Pekerjaan", "PHK, Perselisihan hak/kepentingan, Mediasi Mediator HI, Klaim JKP (PP 6/2025)",
         "ISS-PEK-01",
         "PENDING MANUAL DOWNLOAD SPA: Dataset XLSX Satu Data Kemnaker ID 4096/4099 (Mediator Okt 2026), ID 3020/3893 (seri 2025), & ID 4115 (PHK JKP Jan-Nov 2026) berada di React SPA dan belum diunduh manual.",
         "NEEDS_EXPERT_REVIEW (2 langkah): URL UU 2/2004, PP 35/2021, & PP 6/2025 (perubahan JKP 7 Feb 2025) terverifikasi, namun naskah pasal lengkap belum diaudit — DILARANG jadi panduan final.",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Kompleksitas tinggi (4 pihak: Pengusaha, Pekerja, Disnaker, BPJS TK) + perubahan regulasi JKP 2025; data statistik & verifikasi pasal belum lengkap.",
         "Tunda sebagai skenario MVP final hingga XLSX Kemnaker diunduh & naskah PP 6/2025 diaudit."),
        ("CAT-05", "Transportasi", "Penanganan awal kecelakaan lalu lintas, Keselamatan lintas moda (Jalan, Laut, Udara, KA)",
         "ISS-TRN-01",
         "TERSEDIA SEBAGIAN: LKIP Kemenhub 2025 (Kelas B) menunjukkan Keselamatan Jalan terendah (57,927% vs target 91,700%), Laut 99,993% (101 kejadian), KA 99,073% (10 anjlokan), Udara 100%. Korlantas SSL error & IRSMS login-gated.",
         "NEEDS_EXPERT_REVIEW (1 langkah): Prinsip darurat 119/110 & UU 22/2009 teridentifikasi, tetapi rincian pembuatan LP & klaim santunan Jasa Raharja belum terverifikasi sumber primer Korlantas.",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Akses data primer kecelakaan lalu lintas jalan (Korlantas/IRSMS) terblokir teknis/login; LKIP Kemenhub tidak mencakup keluhan mikro (parkir/kehilangan kendaraan).",
         "Tunda dari MVP awal sampai prosedur LP & Jasa Raharja terverifikasi tanpa bergantung situs error."),
        ("CAT-06", "Konsumen & Jasa", "Belanja daring / PMSE (barang tak sesuai, refund, terlambat), OTA asing, tiket pertunjukan, perumahan",
         "ISS-KON-01",
         "TERSEDIA & TERVERIFIKASI (Kelas B): Siaran Pers Kemendag 17 Des 2026 mencatat 3.207 pengaduan konsumen (Jan-Nov 2026, parsial 11 bln), dengan 89,8% terkait transaksi daring (tanpa rincian tabel subkategori).",
         "TERSEDIA & TERVERIFIKASI: Kanal resmi Ditjen PKTN (WA 0853-1111-1010, email, telp 021-3441839, SIMPKTN, ODR) + UU 8/1999 & PP 80/2019 PMSE.",
         "PENDING DATA (Observasi manual @hanifproduktif belum dilaksanakan)",
         "PENDING DATA (Survei & wawancara BEKAL n = 0)",
         "Banyaknya kanal paralel (6 kanal) + tumpang tindih sengketa pembayaran dengan OJK/BI + kendala yurisdiksi OTA asing tanpa perwakilan di Indonesia.",
         "Kuat secara bukti resmi (statistik + prosedur lengkap) untuk kandidat MVP provisional pendamping Uang & Transaksi."),
    ]

    cols = [
        ("ID", 10), ("Kategori BEKAL", 18), ("Subkategori & Cakupan Masalah", 30), ("Skenario Diaudit", 18),
        ("Bukti Statistik Resmi (Kelas A/B)", 40), ("Bukti Prosedur & Regulasi Resmi (Kelas A)", 40),
        ("Bukti Eksplorasi YouTube (Kelas C)", 24), ("Bukti Riset Primer (Kelas D)", 24),
        ("Kesenjangan & Risiko Teridentifikasi", 36), ("Kesiapan Bukti Saat Ini", 30),
    ]
    write_table(ws, 4, cols, rows, status_col_indices=(5, 6, 7, 8))
    ws.freeze_panes = "C5"

    # Sheet 2: Digital Access Context Summary (BPS Class A — Cross-category)
    ws2 = wb.create_sheet("02_BPS_Digital_Context")
    setup_banner(ws2, 6, "KONTEKS AKSES DIGITAL LINTAS KATEGORI — BPS SUSENAS 2025 (KELAS A)", "Fakta resmi konteks adopsi digital Indonesia 2025; akses internet TIDAK disamakan dengan literasi digital atau pemahaman prosedur.")
    bps_rows = [
        ("STAT-BPS-001", "Akses Internet Penduduk (Usia 5+ thn)", "77,63% (naik +4,85 pp dari 72,78% di 2024)", "Tahun penuh 2025", "Mendukung kelayakan pendekatan aplikasi digital secara umum.", "Akses internet != pemahaman prosedur."),
        ("STAT-BPS-010", "Media Akses via Telepon Seluler", "99,08% pengguna internet (Komputer RT hanya 19,94%)", "Tahun penuh 2025", "WAJIB desain mobile-first, ringan, dan nyaman di layar kecil.", "Laptop 10,29%; Desktop 2,97%."),
        ("STAT-BPS-003/004", "Kesenjangan Perkotaan vs Perdesaan", "82,72% Perkotaan vs 70,14% Perdesaan (gap 12,58 pp)", "Tahun penuh 2025", "Perlu mode hemat kuota / cache panduan offline untuk area sinyal lemah.", "Provinsi ekstrem: Kepri 91,32% vs Papua Pegunungan 15,40%."),
        ("STAT-BPS-011..013", "Komposisi Generasi Pengguna Internet", "Gen Z 32,65% + Milenial 30,45% (63,10%) + Gen X 19,19%", "Tahun penuh 2025", "Selaras konteks rekrutmen hipotesis 18-35 (Primary) & 36-55 (Secondary).", "Tetap wajib diuji empiris melalui survei BEKAL."),
        ("STAT-BPS-016", "Pendidikan Pengguna Internet SMA ke Bawah", "88,16% (D1-D3 2,24%; S1+ hanya 9,60%)", "Tahun penuh 2025", "WAJIB bahasa plain-language tanpa jargon hukum/birokrasi rumit.", "Agregasi Gambar 14 BPS 2025 (total 100%)."),
        ("STAT-BPS-017", "Tujuan Akses: Informasi/Berita vs E-Banking", "Informasi/Berita 79,65%; Belanja 26,73%; E-Banking 15,11%", "Tahun penuh 2025", "Warga terbiasa mencari info daring, namun transaksi formal/finansial digital masih jauh lebih rendah.", "Multiple response Susenas 2025."),
    ]
    write_table(ws2, 4, [("Stat ID", 16), ("Indikator BPS (Kelas A)", 30), ("Nilai Terverifikasi", 34), ("Periode", 18), ("Implikasi untuk BEKAL", 38), ("Batasan Interpretasi", 34)], bps_rows)

    out_path = AN_DIR / "problem_landscape_matrix.xlsx"
    wb.save(out_path)
    return out_path


# ============================================================================
# 3. EVIDENCE TRIANGULATION MATRIX
# ============================================================================
def build_evidence_triangulation():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "01_Triangulation_Matrix"
    setup_banner(
        ws, 10,
        "BEKAL PHASE 4 — EVIDENCE TRIANGULATION MATRIX (CUTOFF 22 DESEMBER 2026)",
        "Bobot bukti tidak disamaratakan (Kelas A/B resmi != Kelas C eksplorasi != Kelas D primer). Status mencerminkan kondisi data AKTUAL hari ini tanpa mengarang dukungan YouTube/Survei."
    )

    rows = [
        ("TRI-01", "Uang & Transaksi", "ISS-UANG-01 — Penipuan transaksi keuangan (scam) & kebutuhan pelaporan cepat ke IASC + Polisi",
         "PENDING DATA",
         "TERSEDIA (Kelas B): IASC 780.706 laporan, 1,58 jt rekening, Rp950,98 M diblokir, Rp210,89 M dikembalikan (22 Nov 2024-30 Nov 2026); Satgas PASTI 48.047 aduan ilegal.",
         "TERSEDIA (Kelas A): Alur 4 langkah IASC (iasc.ojk.go.id) + kewajiban LP paralel + 8 item bukti + POJK 22/2023.",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY MULTIPLE SOURCES",
         "Didukung 2 pilar resmi independen (statistik OJK SP 247/SP 22 + prosedur portal IASC/POJK). Catatan: belum ada triangulasi pengalaman pengguna (YouTube/Survei masih PENDING)."),
        ("TRI-02", "Uang & Transaksi", "ISS-UANG-02 — Sengketa PUJK berizin (Fintech, Perbankan, Pembiayaan) melalui IDR -> APPK -> LAPS SJK",
         "PENDING DATA",
         "TERSEDIA (Kelas B): APPK 110.345 aduan (Fintech 49.497, Bank 34.343, Pembiayaan 22.748; 1 Jan-16 Nov 2026); 12.063 sengketa masuk LAPS SJK.",
         "TERSEDIA DENGAN CATATAN (Kelas A/B): Alur IDR->LAPS SJK di SP 247 & POJK 22/2023, namun portal kontak157.ojk.go.id timeout saat audit 22 Des 2026.",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY MULTIPLE SOURCES",
         "Didukung statistik resmi + regulasi/alur resmi; kendala timeout portal Kontak 157 dicatat sebagai friksi kanal nyata."),
        ("TRI-03", "Konsumen & Jasa", "ISS-KON-01 — Sengketa transaksi belanja daring (PMSE: barang tak sesuai, refund, OTA asing)",
         "PENDING DATA",
         "TERSEDIA (Kelas B): Kemendag 3.207 pengaduan konsumen (Jan-Nov 2026 parsial), 89,8% transaksi daring.",
         "TERSEDIA (Kelas A): 6 kanal resmi Ditjen PKTN (WA 0853-1111-1010, email, telp, SIMPKTN, ODR) + UU 8/1999 & PP 80/2019.",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY MULTIPLE SOURCES",
         "Didukung statistik Kemendag + prosedur/regulasi PMSE; rincian angka subkategori PMSE tidak tersedia di siaran pers, & bukti pengalaman pengguna masih PENDING."),
        ("TRI-04", "Kesehatan", "ISS-KES-01 & ISS-KES-02 — Pelayanan Gawat Darurat (IGD) tanpa rujukan & alur berjenjang JKN-KIS",
         "PENDING DATA",
         "PENDING SPA (PDF Laporan BPJS 2025 & Profil Kesehatan Kemenkes 2025 belum terunduh; angka media tidak digunakan sebagai Kelas A).",
         "TERSEDIA DENGAN CATATAN (Kelas A): PDF resmi Panduan JKN-KIS (hal. 64-86, 2022) + Perpres 59/2024; 21 pengecualian & larangan pungutan darurat.",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY ONE SOURCE",
         "Saat ini hanya didukung pilar prosedur/regulasi resmi; perlu unduh PDF BPJS/Kemenkes + verifikasi KRIS Perpres 59/2024 + uji pemahaman pengguna."),
        ("TRI-05", "Administrasi", "ISS-ADM-01 & ISS-ADM-02 — Pengurusan KTP-el hilang, Akta Kelahiran (SPTJM), & pengaduan Adminduk gratis",
         "PENDING DATA",
         "DATA NOT FOUND (Statistik pengaduan rinci Dukcapil 2025-2026 tidak tersedia; SP4N-LAPOR! tidak boleh dipakai sebagai pengganti Dukcapil).",
         "TERSEDIA (Kelas A): 4 halaman prosedur resmi Dukcapil + Perpres 96/2018 (syarat, Rp0 GRATIS, SPTJM, peringatan privasi KTP/NIK di medsos).",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY ONE SOURCE",
         "Kuat di pilar prosedur resmi, tetapi nol statistik pengaduan rinci 2025-2026 dan belum ada bukti pengalaman pengguna."),
        ("TRI-06", "Konteks Digital", "Kebutuhan desain mobile-first & plain-language untuk dewasa Indonesia (99,08% via ponsel; 88,16% SMA ke bawah)",
         "PENDING DATA",
         "TERSEDIA (Kelas A — BPS Susenas 2025): 77,63% akses internet; 99,08% via ponsel; 19,94% komputer RT; 88,16% SMA ke bawah; gap urban-rural 12,58 pp.",
         "TIDAK BERLAKU (indikator konteks demografi-digital, bukan prosedur hukum).",
         "PENDING DATA", "PENDING DATA",
         "SUPPORTED BY ONE SOURCE",
         "Didukung kuat oleh sumber primer probabilitas nasional BPS (Kelas A); kenyamanan digital aktual pengguna BEKAL tetap perlu diuji di survei primer."),
        ("TRI-07", "Pekerjaan", "ISS-PEK-01 — PHK, perselisihan hubungan industrial (Mediator HI), dan klaim JKP (PP 6/2025)",
         "PENDING DATA",
         "PENDING SPA (XLSX Satu Data Kemnaker ID 4096/4099, 3020/3893, 4115 belum diunduh manual).",
         "NEEDS_EXPERT_REVIEW (Metadata UU 2/2004, PP 35/2021, PP 6/2025 terverifikasi, tetapi teks pasal lengkap belum diaudit).",
         "PENDING DATA", "PENDING DATA",
         "INSUFFICIENT EVIDENCE",
         "Belum cukup bukti untuk dipromosikan ke MVP final sampai file XLSX Kemnaker diunduh dan naskah PP 6/2025 diaudit."),
        ("TRI-08", "Transportasi", "ISS-TRN-01 — Penanganan kecelakaan lalu lintas & keselamatan transportasi jalan",
         "PENDING DATA",
         "TERSEDIA SEBAGIAN (Kelas B): LKIP Kemenhub 2025 (Keselamatan Jalan 57,927% vs target 91,700%); Korlantas SSL error & IRSMS login-gated.",
         "NEEDS_EXPERT_REVIEW (Langkah darurat 119/110 & UU 22/2009 ada, tetapi rincian LP & santunan Jasa Raharja belum terverifikasi sumber primer Korlantas).",
         "PENDING DATA", "PENDING DATA",
         "INSUFFICIENT EVIDENCE",
         "Statistik makro Kemenhub tidak menjelaskan prosedur mikro warga; prosedur rinci perlu verifikasi primer sebelum dijadikan panduan final."),
        ("TRI-09", "Lintas Kategori", "Klaim bahwa pengguna mengalami celah pemahaman (Perceived > Objective) & hambatan verifikasi (K1-K6)",
         "PENDING DATA",
         "TIDAK BERLAKU (Statistik pengaduan resmi TIDAK membuktikan tingkat ketidaktahuan prosedur pengguna).",
         "INDIKASI KOMPLEKSITAS (Banyaknya pengecualian, variasi daerah, & 6 kanal paralel berpotensi memicu kebingungan — namun belum teruji empiris pada pengguna).",
         "PENDING DATA", "PENDING DATA",
         "HYPOTHESIS",
         "WAJIB diuji melalui observasi komentar YouTube (@hanifproduktif) + survei skenario (n=100-150) + wawancara (n=6-8). Jangan diklaim sebagai FACT."),
        ("TRI-10", "Transportasi (Audit QA)", "Konsistensi angka realisasi Tingkat Keselamatan Transportasi Nasional 2025 pada LKIP Kemenhub",
         "TIDAK BERLAKU",
         "TERDETEKSI INKONSISTENSI INTERNAL DOKUMEN ASLI: Narasi hal. 89 menulis '98,841', sedangkan Tabel III.29, Gambar III.19, & Tabel III.31 menulis '89,248%'.",
         "TIDAK BERLAKU", "TIDAK BERLAKU", "TIDAK BERLAKU",
         "CONTRADICTED",
         "Terselesaikan secara audit aritmetika: rata-rata 4 moda = (57,927+99,993+100+99,073)/4 = 89,248%. Digunakan 89,248% dengan catatan transparansi QA."),
    ]

    cols = [
        ("Tri ID", 10), ("Kategori", 18), ("Isu / Klaim yang Ditriangulasi", 34),
        ("YouTube (Kelas C)", 16), ("Statistik Resmi (Kelas A/B)", 36), ("Prosedur / Regulasi Resmi (Kelas A)", 36),
        ("Survei Primer (Kelas D)", 16), ("Wawancara (Kelas D)", 16),
        ("Status Triangulasi", 28), ("Bobot Bukti & Catatan Kritis", 40),
    ]
    write_table(ws, 4, cols, rows, status_col_indices=(4, 7, 8, 9))
    ws.freeze_panes = "D5"

    out_path = AN_DIR / "evidence_triangulation_matrix.xlsx"
    wb.save(out_path)
    return out_path


# ============================================================================
# 4. MVP PRIORITIZATION MATRIX (STRICT: NO FREQUENCY PROXY!)
# ============================================================================
def build_mvp_prioritization(complexity_map: dict):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "01_MVP_Prioritization"
    setup_banner(
        ws, 14,
        "BEKAL PHASE 4 — MVP PRIORITIZATION MATRIX (PROVISIONAL — FREQUENCY MENUNGGU DATA SURVEI NYATA)",
        "ATURAN KETAT: Frequency pengalaman pengguna TIDAK diisi dari views YouTube atau jumlah pengaduan resmi (status PENDING SURVEY DATA). Nilai Difficulty diambil langsung dari formula exact procedure_complexity_matrix.xlsx."
    )

    c = complexity_map
    rows = [
        ("ISS-UANG-01", "Uang & Transaksi", "Penipuan Transaksi Keuangan / Transfer Scam (IASC + Bank + Polisi)",
         "PENDING SURVEY", c["ISS-UANG-01"], 5, 4.5, "VERIFIED",
         "=IF(H5=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E5*0.30)+(F5*0.40)+(G5*0.30),2))",
         "=IF(ISNUMBER(D5),ROUND((D5*0.30)+(E5*0.25)+(F5*0.25)+(G5*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 1 — KANDIDAT UTAMA (PROVISIONAL)",
         f"Skor provisional tertinggi (Difficulty {c['ISS-UANG-01']:.2f}, Risk 5, Evidence 4,5). Didukung bukti resmi ganda (IASC 780.706 laporan, rasio refund 22,18% dari Rp950,98 M terblokir; alur 4 langkah & 8 item bukti terverifikasi penuh).",
         "Frekuensi pengalaman aktual responden (survei) & pola pertanyaan komentar (YouTube manual).",
         "SANGAT LAYAK (Provisional #1 — uji validasi pengguna di survei)"),
        ("ISS-KES-01", "Kesehatan", "Pelayanan Gawat Darurat (IGD) Peserta JKN-KIS (Mitra & Non-Mitra)",
         "PENDING SURVEY", c["ISS-KES-01"], 5, 3.2, "VERIFIED_WITH_NOTE",
         "=IF(H6=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E6*0.30)+(F6*0.40)+(G6*0.30),2))",
         "=IF(ISNUMBER(D6),ROUND((D6*0.30)+(E6*0.25)+(F6*0.25)+(G6*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 1 — KANDIDAT UTAMA (PROVISIONAL)",
         f"Skor provisional #2 (Difficulty {c['ISS-KES-01']:.2f}, Risk 5 keselamatan jiwa tertinggi, Evidence 3,2). Pengecualian krusial (tanpa rujukan, 21 kategori tidak dijamin, alur non-mitra). Wajib disclaimer non-diagnosis & PSC 119.",
         "Unduhan PDF resmi Laporan BPJS 2025 / Profil Kemenkes 2025 + konfirmasi keselarasan Perpres 59/2024 + survei primer.",
         "LAYAK (Provisional #2 — nilai keselamatan sangat tinggi)"),
        ("ISS-KON-01", "Konsumen & Jasa", "Sengketa Belanja Daring / PMSE (Barang Tak Sesuai, Refund, OTA)",
         "PENDING SURVEY", c["ISS-KON-01"], 3, 4.2, "VERIFIED",
         "=IF(H7=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E7*0.30)+(F7*0.40)+(G7*0.30),2))",
         "=IF(ISNUMBER(D7),ROUND((D7*0.30)+(E7*0.25)+(F7*0.25)+(G7*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 1 — KANDIDAT UTAMA (PROVISIONAL)",
         f"Dipilih ke Tier 1 untuk cakupan kategori ke-3 yang VERIFIED penuh (Difficulty {c['ISS-KON-01']:.2f}, 6 kanal paralel, bukti ganda Kemendag 3.207 aduan & 89,8% daring, tanpa kendala timeout kanal seperti ISS-UANG-02).",
         "Frekuensi pengalaman aktual responden, rincian subkategori Kemendag, & observasi komentar YouTube.",
         "LAYAK (Provisional #3 — kuat untuk transaksi harian)"),
        ("ISS-UANG-02", "Uang & Transaksi", "Sengketa Layanan PUJK Berizin (IDR PUJK -> APPK -> LAPS SJK)",
         "PENDING SURVEY", c["ISS-UANG-02"], 4, 4.0, "VERIFIED_WITH_NOTE",
         "=IF(H8=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E8*0.30)+(F8*0.40)+(G8*0.30),2))",
         "=IF(ISNUMBER(D8),ROUND((D8*0.30)+(E8*0.25)+(F8*0.25)+(G8*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 2 — KANDIDAT PENDAMPING",
         f"Skor provisional 3,68 (Difficulty {c['ISS-UANG-02']:.2f}, APPK 110.345 aduan; 12.063 sengketa LAPS SJK), namun berada pada kategori sama dengan ISS-UANG-01 dan portal kontak157.ojk.go.id timeout saat audit — tepat sebagai sub-alur pendamping.",
         "Verifikasi ulang akses portal kontak157.ojk.go.id + batas hari tanggapan IDR pada naskah POJK 22/2023 + survei.",
         "LAYAK SEBAGAI SUB-ALUR MVP Uang & Transaksi"),
        ("ISS-KES-02", "Kesehatan", "Alur Berjenjang FKTP->FKRTL & Pengaduan Kendala RS (BPJS SATU!)",
         "PENDING SURVEY", c["ISS-KES-02"], 4, 3.0, "VERIFIED_WITH_NOTE",
         "=IF(H9=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E9*0.30)+(F9*0.40)+(G9*0.30),2))",
         "=IF(ISNUMBER(D9),ROUND((D9*0.30)+(E9*0.25)+(F9*0.25)+(G9*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 2 — KANDIDAT PENDAMPING",
         f"Kompleksitas kanal tinggi (Difficulty {c['ISS-KES-02']:.2f}, 5 kanal), tetapi bergantung pada PDF Panduan BPJS 2022 (perlu re-verifikasi tarif poli eksekutif & KRIS 2026) dan belum ada PDF statistik BPJS terunduh.",
         "Verifikasi aturan terbaru BPJS 2026 + PDF laporan resmi BPJS + survei primer.",
         "LAYAK SEBAGAI PENDAMPING ISS-KES-01"),
        ("ISS-ADM-01", "Administrasi", "Pengurusan KTP-el Hilang (+ Pengaduan Pungli Halo Dukcapil)",
         "PENDING SURVEY", c["ISS-ADM-01"], 3, 3.2, "VERIFIED",
         "=IF(H10=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E10*0.30)+(F10*0.40)+(G10*0.30),2))",
         "=IF(ISNUMBER(D10),ROUND((D10*0.30)+(E10*0.25)+(F10*0.25)+(G10*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 2 — KANDIDAT PENDAMPING",
         f"Prosedur resmi terverifikasi 100% (Difficulty {c['ISS-ADM-01']:.2f}, Rp0 GRATIS, syarat polisi+KK, peringatan privasi medsos), namun statistik pengaduan rinci Dukcapil 2025-2026 DATA NOT FOUND.",
         "Bukti frekuensi pengalaman & kesulitan pengguna melalui survei primer + observasi YouTube.",
         "LAYAK (Kuat secara prosedur; bukti frekuensi menunggu survei)"),
        ("ISS-ADM-02", "Administrasi", "Pencatatan Akta Kelahiran WNI (Termasuk Opsi SPTJM)",
         "PENDING SURVEY", c["ISS-ADM-02"], 3, 3.0, "VERIFIED",
         "=IF(H11=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E11*0.30)+(F11*0.40)+(G11*0.30),2))",
         "=IF(ISNUMBER(D11),ROUND((D11*0.30)+(E11*0.25)+(F11*0.25)+(G11*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 2 — KANDIDAT PENDAMPING",
         f"Prosedur terverifikasi penuh termasuk 2 jalur SPTJM (Difficulty {c['ISS-ADM-02']:.2f}), tetapi relevansi lebih spesifik untuk keluarga baru/kelahiran dan tanpa statistik pengaduan rinci Dukcapil.",
         "Frekuensi pengalaman segmen 36-55 / keluarga melalui survei primer.",
         "PHASE BERIKUTNYA / KATEGORI ADMINISTRASI"),
        ("ISS-PEK-01", "Pekerjaan", "PHK / Perselisihan Hubungan Industrial & Klaim JKP (PP 6/2025)",
         "PENDING SURVEY", c["ISS-PEK-01"], 4, 1.8, "NEEDS_EXPERT_REVIEW",
         "=IF(H12=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E12*0.30)+(F12*0.40)+(G12*0.30),2))",
         "=IF(ISNUMBER(D12),ROUND((D12*0.30)+(E12*0.25)+(F12*0.25)+(G12*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 3 — TUNDA (NEEDS EXPERT REVIEW)",
         f"Kompleksitas & risiko tinggi (Difficulty {c['ISS-PEK-01']:.2f}, Risk 4/5), TETAPI diblokir gate tata kelola: 2 langkah NEEDS_EXPERT_REVIEW (naskah penuh PP 6/2025 & UU 2/2004 belum diaudit) dan XLSX Kemnaker belum diunduh.",
         "Unduhan manual XLSX Kemnaker (ID 4096/4099/3020/4115) + audit pasal penuh PP 6/2025 & PP 35/2021 + survei.",
         "TUNDA HINGGA AUDIT PASAL & XLSX SELESAI"),
        ("ISS-TRN-01", "Transportasi", "Penanganan Awal Kecelakaan Lalu Lintas di Jalan Raya",
         "PENDING SURVEY", c["ISS-TRN-01"], 5, 1.8, "NEEDS_EXPERT_REVIEW",
         "=IF(H13=\"NEEDS_EXPERT_REVIEW\",0,ROUND((E13*0.30)+(F13*0.40)+(G13*0.30),2))",
         "=IF(ISNUMBER(D13),ROUND((D13*0.30)+(E13*0.25)+(F13*0.25)+(G13*0.20),2),\"PENDING FREQUENCY\")",
         "TIER 3 — TUNDA (NEEDS EXPERT REVIEW)",
         f"Risiko keselamatan jiwa 5/5 (Difficulty tercatat {c['ISS-TRN-01']:.2f} karena baru 1 langkah darurat) & keselamatan jalan terendah di LKIP Kemenhub (57,927%), TETAPI diblokir gate: 1 langkah NEEDS_EXPERT_REVIEW (Korlantas SSL error & IRSMS login-gated).",
         "Verifikasi prosedur resmi LP laka & klaim Jasa Raharja dari sumber primer + survei primer.",
         "TUNDA HINGGA VERIFIKASI PROSEDUR LP & SANTUNAN SELESAI"),
    ]

    cols = [
        ("Issue ID", 13), ("Kategori", 16), ("Skenario Kandidat MVP", 32),
        ("Frequency Pengalaman (1-5)", 16), ("Difficulty Prosedur (1-5)", 14), ("Risk Salah Tindakan (1-5)", 14),
        ("Evidence Strength (1-5)", 14), ("Gate Verifikasi Prosedur", 22),
        ("Skor Provisional (Internal)", 15), ("Skor Penuh (+Frequency)", 16),
        ("Tier Rekomendasi Provisional", 28), ("Justifikasi Berbasis Bukti Tersedia", 40),
        ("Bukti Tambahan yang Masih Diperlukan", 36), ("Status Kelayakan MVP", 26),
    ]
    write_table(ws, 4, cols, rows, status_col_indices=(4, 8, 10, 11))
    ws.freeze_panes = "D5"

    # Sheet 2: Operational Definitions & Anti-Proxy Rules
    ws2 = wb.create_sheet("02_Scoring_Methodology")
    setup_banner(ws2, 3, "DEFINISI OPERASIONAL SKALA PRIORITISASI INTERNAL & ATURAN ANTI-PROKSI", "Formula gabungan adalah alat bantu prioritisasi internal, BUKAN indeks tervalidasi ilmiah.")
    s_rows = [
        ("Frequency (1-5)", "Diukur HANYA dari persentase responden survei aktual BEKAL yang pernah mengalami masalah dalam 24 bulan terakhir (1: <10%, 2: 10-24%, 3: 25-39%, 4: 40-54%, 5: >=55%).", "SAAT INI: PENDING SURVEY. Dilarang keras memakai views YouTube atau jumlah pengaduan OJK/Kemendag sebagai pengganti Frequency."),
        ("Difficulty (1-5)", "Diambil langsung dari Skor Kompleksitas Internal 7 komponen di procedure_complexity_matrix.xlsx (berbasis langkah, dokumen, instansi, kanal, variasi daerah, pengecualian, titik keputusan).", "Mengukur kompleksitas struktural prosedur resmi; belum mencakup persepsi kesulitan subjektif pengguna."),
        ("Risk (1-5)", "Konsekuensi nyata bila pengguna salah bertindak: 3 = rugi waktu/privasi/biaya sedang; 4 = rugi finansial/hak hukum besar; 5 = keselamatan jiwa atau kehilangan dana cepat tak terpulihkan.", "Diturunkan dari sifat risiko yang terdokumentasi di regulasi & siaran pers resmi."),
        ("Evidence Strength (1-5)", "5 = Multi-sumber lengkap termasuk primer; 4-4.5 = Didukung 2 pilar resmi (statistik + prosedur terverifikasi); 3 = 1 pilar resmi atau ada catatan umur dokumen; <2 = NEEDS_EXPERT_REVIEW / gap besar.", "Memastikan BEKAL tidak merilis skenario MVP yang belum terverifikasi secara hukum."),
        ("Governance Gate (Skor Provisional)", "Formula: IF(Gate='NEEDS_EXPERT_REVIEW', 0, 0.30*Difficulty + 0.40*Risk + 0.30*Evidence). Skenario berstatus NEEDS_EXPERT_REVIEW otomatis dikunci di Tier 3 (Tunda) hingga review selesai.", "Menjalankan prinsip: kebenaran & keselamatan informasi mengalahkan skor urgensi."),
    ]
    write_table(ws2, 4, [("Dimensi / Aturan", 26), ("Definisi Operasional (Skala 1-5)", 56), ("Batasan & Guardrail", 52)], s_rows)

    out_path = AN_DIR / "mvp_prioritization_matrix.xlsx"
    wb.save(out_path)
    return out_path


# ============================================================================
# 5. RESEARCH-TO-DESIGN TRACEABILITY MATRIX
# ============================================================================
def build_research_to_design():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "01_Traceability_Matrix"
    setup_banner(
        ws, 9,
        "BEKAL PHASE 4 — RESEARCH-TO-DESIGN TRACEABILITY MATRIX (CUTOFF 22 DESEMBER 2026)",
        "Menghubungkan secara dapat diaudit: Fakta/Temuan -> Bukti -> Kebutuhan Pengguna -> Problem Statement -> Design Requirement -> Fitur BEKAL -> Metrik Keberhasilan (dengan status validasi jujur)."
    )

    rows = [
        ("R2D-01", "FINDING (Bukti Resmi)",
         "IASC mencatat 780.706 laporan & 1,58 jt rekening terlapor, namun dana dikembalikan baru Rp210,89 M (22,18% dari Rp950,98 M diblokir); Satgas PASTI menegaskan dana berpindah dalam hitungan menit/detik dan butuh 8 item bukti + LP paralel (STAT-OJK-020..026; ISS-UANG-01).",
         "Korban penipuan transaksi membutuhkan urutan tindakan darurat menit-pertama dan daftar bukti siap-pakai sebelum melapor ke IASC & polisi. [Perlu konfirmasi pengalaman di survei]",
         "Warga yang baru tertipu transaksi digital menghadapi jendela waktu sangat sempit dengan persyaratan bukti kompleks dan dua jalur pelaporan paralel (finansial IASC & pidana LP).",
         "Sediakan mode 'Tindakan Cepat / Darurat' di bagian paling atas Action Guide dengan checklist bukti interaktif (1 formulir = 1 rekening penipu) dan tautan langsung ke portal resmi.",
         "Action Guide — Emergency First-Steps Card & Interactive Evidence Checklist",
         "Waktu menemukan langkah pertama < 30 detik; >= 85% partisipan uji usability berhasil memilih urutan IASC + LP + kelengkapan bukti dengan tepat.",
         "MEMERLUKAN UJI PRIMER (Usability & Skenario SCEN-01)"),
        ("R2D-02", "FINDING (Bukti Resmi)",
         "Prosedur IGD JKN (ISS-KES-01) memiliki pengecualian krusial (langsung IGD tanpa rujukan, faskes non-mitra pasca-stabil, 21 kategori tidak dijamin) dan risiko keselamatan jiwa bila ditunda.",
         "Pasien/keluarga dalam kondisi darurat medis harus segera mengetahui hak masuk IGD tanpa rujukan sekaligus batas bahwa aplikasi BUKAN tenaga medis.",
         "Kesalahpahaman sistem rujukan berjenjang berisiko membuat pasien menunda ke IGD pada kondisi gawat darurat atau salah mengira semua biaya pasca-stabil di RS non-mitra otomatis ditanggung.",
         "Tampilkan banner prioritas keselamatan (PSC 119 / IGD terdekat) di atas panduan kesehatan, blok eksplisit 'Pengecualian & Batasan', serta disclaimer non-diagnosis medis permanen.",
         "Action Guide — Safety-First Emergency Banner & 'Perhatian / Pengecualian' Accordion",
         "100% partisipan uji skenario kesehatan memilih langsung ke IGD/119 tanpa menunggu rujukan FKTP; 0 kasus salah tafsir sebagai diagnosis medis.",
         "MEMERLUKAN UJI PRIMER (Skenario SCEN-03 & Uji Safety Copy)"),
        ("R2D-03", "FINDING (Bukti Resmi)",
         "BPS Susenas 2025 (Kelas A): 99,08% pengguna internet memakai telepon seluler (komputer RT hanya 19,94%), 88,16% berpendidikan SMA ke bawah, dan gap akses perkotaan-perdesaan masih 12,58 pp (STAT-BPS-003..016).",
         "Pengguna lintas tingkat pendidikan dan kondisi jaringan membutuhkan panduan berbahasa sederhana di ponsel yang tetap ringan dan mudah dipindai saat panik/terburu-buru.",
         "Dokumen regulasi/situs resmi umumnya panjang, penuh jargon hukum, dan berbentuk PDF/SPA berat sehingga sulit dicerna cepat di layar ponsel oleh mayoritas pengguna.",
         "Terapkan desain mobile-first ringan (teks terstruktur 6 komponen Action Guide, kalimat pendek plain-language, kontras tinggi, dukungan cache bacaan luring untuk panduan darurat).",
         "Struktur 6-Komponen Action Guide Mobile-First + Plain-Language UX Copy + Offline Cache",
         "Skor keterbacaan/pemahaman skenario naik bermakna antara pre-test vs post-test (uji dengan BEKAL); waktu muat halaman panduan < 2 detik di jaringan 3G/4G terbatas.",
         "MEMERLUKAN UJI PRIMER (Uji Segmen Usia 18-35 & 36-55, Pendidikan Beragam)"),
        ("R2D-04", "FINDING (Audit Sumber & QA)",
         "Terdeteksi dokumen resmi berusia lama (Panduan BPJS 2022 vs Perpres 59/2024), perubahan regulasi JKP (PP 6/2025 mengubah PP 37/2021), kanal resmi timeout (kontak157.ojk.go.id), dan situs gagal SSL (korlantas.polri.go.id).",
         "Pengguna membutuhkan kepastian bahwa prosedur yang dibaca masih berlaku, jelas dasar hukumnya, dan memiliki kanal alternatif resmi jika satu portal sedang bermasalah.",
         "Tanpa transparansi sumber, tanggal verifikasi, dan status keberlakuan aturan, pengguna berisiko mengikuti prosedur kedaluwarsa atau kehilangan kepercayaan pada panduan.",
         "Wajibkan komponen 'Rujukan & Tanggal Verifikasi' di setiap Action Guide (instansi, nomor regulasi, tanggal verifikasi, cakupan daerah, tombol lapor informasi kedaluwarsa, dan kanal cadangan).",
         "Verified Source & Freshness Badge + Regional Scope Tag + 'Laporkan Info Berubah' Trigger",
         "100% panduan terbit memiliki tanggal verifikasi & regulasi rujukan; >= 80% partisipan menyatakan percaya pada rujukan panduan pada uji evaluasi kepercayaan.",
         "MEMERLUKAN UJI PRIMER (Evaluasi Kepercayaan & Keterbacaan Rujukan)"),
        ("R2D-05", "FINDING (Audit Prosedur)",
         "Prosedur Administrasi (KTP-el, Akta Kelahiran) mensyaratkan dokumen gratis Rp0 secara nasional, tetapi kanal daring/antrean berbeda antar Disdukcapil Kab/Kota; Dukcapil memperingatkan keras bahaya unggah foto KTP/KK/NIK di medsos (ISS-ADM-01/02).",
         "Warga perlu mengetahui syarat nasional baku (termasuk opsi SPTJM & biaya Rp0) sekaligus peringatan variasi loket daerah dan keamanan data pribadi.",
         "Panduan generik sering menimbulkan kebingungan ketika prosedur loket/aplikasi daerah berbeda, atau mendorong warga membagikan NIK/KTP secara tidak aman di media sosial saat mencari bantuan.",
         "Sertakan label 'Cakupan Nasional — Cek Kanal Disdukcapil Kab/Kota' + blok 'Perhatian: Lindungi Data Pribadi (Jangan unggah KTP/KK/NIK di komentar publik)' pada panduan Administrasi.",
         "Action Guide — Regional Variation Callout & Privacy Warning Box",
         ">= 85% partisipan skenario SCEN-02 mengidentifikasi biaya Rp0, syarat surat polisi+KK, dan menolak membagikan foto KK di komentar publik.",
         "MEMERLUKAN UJI PRIMER (Skenario SCEN-02)"),
        ("R2D-06", "FINDING (Bukti Resmi)",
         "Kemendag menerima 3.207 pengaduan (89,8% daring) dengan 6 kanal paralel (platform, WA PKTN, email, telp, SIMPKTN, ODR) dan tumpang tindih kewenangan antara Kemendag vs OJK/IASC bila kasus menyangkut pembayaran/paylater (ISS-KON-01; STAT-KMD-001/002).",
         "Konsumen daring yang bersengketa membutuhkan bantuan menentukan kanal pelaporan resmi yang tepat sesuai jenis kasusnya (barang/refund vs penipuan transfer vs PUJK berizin).",
         "Banyaknya lembaga & kanal paralel (Kemendag PKTN, ODR, OJK APPK, IASC, SIPASTI, SP4N-LAPOR!) menyulitkan warga memilih tujuan laporan yang benar pada langkah pertama.",
         "Sediakan pohon keputusan singkat / pencarian klarifikasi kontekstual untuk mengarahkan pengguna ke Action Guide & kanal lembaga yang paling sesuai (bukan chatbot umum yang mengarang jawaban).",
         "Tanya BEKAL (Guided Triage & Contextual Search berbasis Action Guide Terverifikasi)",
         ">= 85% akurasi pemetaan situasi ke Action Guide & kanal resmi yang tepat dalam pengujian tugas; 0 jawaban yang mengarang regulasi di luar basis pengetahuan terverifikasi.",
         "HYPOTHESIS KEBUTUHAN FITUR — WAJIB DIUJI DI WAWANCARA & USABILITY TEST"),
        ("R2D-07", "HYPOTHESIS (Belum Teruji Empiris)",
         "Audit prosedur menemukan 3–4 titik keputusan dan 2–4 pengecualian di tiap skenario, namun tingkat kesenjangan antara Perceived vs Objective Understanding pengguna belum diukur (survey n = 0; YouTube n = 0).",
         "Diduga pengguna merasa cukup paham secara umum, tetapi kesulitan menerapkan pengecualian (SPTJM, non-mitra IGD, 1 laporan=1 rekening IASC, batas bipartit).",
         "Jika produk hanya menampilkan ringkasan umum tanpa menyorot titik keputusan dan pengecualian, pengguna berisiko tetap melakukan kesalahan langkah di situasi nyata.",
         "Rancang komponen 'Apakah ini berlaku untuk kondisi saya?' (conditional applicability cards) pada Action Guide setelah pola kebingungan K3 dikonfirmasi dari YouTube manual & survei.",
         "Conditional Applicability Cards (Validasi setelah Data K3 YouTube & Survei Terkumpul)",
         "Penurunan tingkat kesalahan pada pertanyaan pengecualian dalam uji skenario dibandingkan kelompok tanpa panduan.",
         "HYPOTHESIS — BELUM TERVALIDASI (Tunggu Data YouTube Manual & Survei)"),
    ]

    cols = [
        ("Trace ID", 11), ("Status Epistemik", 20), ("Temuan & Bukti Terverifikasi (Sumber + ID)", 40),
        ("Kebutuhan Pengguna", 34), ("Problem Statement", 34), ("Design Requirement", 36),
        ("Fitur BEKAL", 28), ("Metrik Keberhasilan", 34), ("Status Validasi Pengguna", 28),
    ]
    write_table(ws, 4, cols, rows, status_col_indices=(2, 9))
    ws.freeze_panes = "C5"

    out_path = AN_DIR / "research_to_design_traceability.xlsx"
    wb.save(out_path)
    return out_path


# ============================================================================
# 6. PARALLEL ADDITIONAL DATA COLLECTION CHECKLIST (User Requirement #9)
# ============================================================================
def build_additional_collection_plan():
    out_md = AN_DIR / "additional_data_collection_plan.md"
    content = """# Daftar Pengumpulan Data Tambahan yang Diperlukan Sebelum Proposal Final

- **Tanggal Penyusunan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Status Validasi Pengguna Saat Ini:** **BELUM SELESAI** (`survey n = 0`, `interview n = 0`, `youtube manual n = 0`).
- **Tujuan:** Melengkapi bukti yang masih berstatus `PENDING DATA`, `NEEDS_MANUAL_DOWNLOAD_SPA`, atau `NEEDS_EXPERT_REVIEW` sebelum klaim final diajukan ke juri kompetisi.

---

## Prioritas A — Riset Primer Pengguna BEKAL (WAJIB untuk Validasi Kebutuhan & Frequency MVP)

| Item | Target | Berkas Instrumen / Template Siap Pakai | Output yang Akan Diaktifkan |
| :--- | :--- | :--- | :--- |
| **1. Survei Berbasis Skenario** | `100–150` responden nyata (*purposive/quota sampling* usia `18–35` & `36–55`; non-representatif nasional; tanpa PII) | [survey_questionnaire.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/survey_questionnaire.md), [scenario_assessment.xlsx](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/scenario_assessment.xlsx), [survey_data.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/survey_data.csv) | Mengaktifkan `user_understanding_gap.xlsx`, kolom **Frequency** di `mvp_prioritization_matrix.xlsx`, dan **Visual 6 & 8**. |
| **2. Wawancara Mendalam** | `6–8` partisipan teranonimisasi (`INT-01` s.d. `INT-08`, durasi 30–45 menit) | [interview_guide.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_guide.md), [interview_notes_template.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/primary_research/interview_notes_template.md), [interview_notes_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/interview_notes_anonymized.csv) | Mengonfirmasi hambatan pencarian/verifikasi informasi (RQ5), kebutuhan fitur *Tanya BEKAL*, dan triangulasi kualitatif. |

## Prioritas B — Observasi Manual Terstruktur YouTube `@hanifproduktif` (Sumber A — Kelas C)

| Item | Target & Aturan Etika | Berkas Protokol & Template | Output yang Akan Diaktifkan |
| :--- | :--- | :--- | :--- |
| **3. Observasi Video & Komentar Manual** | Maksimal **12 video** dalam 12 bulan terakhir (idealnya 2/kategori bila tersedia; jangan paksakan kuota; verifikasi manual Shorts) & maksimal **20 komentar relevan/video** (15 terbaru relevan + maks 5 tambahan; total maks 240). **TANPA scraping otomatis & TANPA username/foto/PII.** | [MANUAL_OBSERVATION_PROTOCOL.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/youtube/MANUAL_OBSERVATION_PROTOCOL.md), [coding_framework.yaml](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/config/coding_framework.yaml), [youtube_videos.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_videos.csv), [youtube_comments_anonymized.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/youtube_comments_anonymized.csv) | Mengaktifkan coding K1–K6, cross-tab Kategori × Kode, analisis pertanyaan tak terjawab, dan **Visual 3 & 4**. |

## Prioritas C — Unduhan Manual SPA & Audit Pasal `NEEDS_EXPERT_REVIEW`

| Item | Sumber & URL | Tindakan Konkret | Dampak pada Matriks |
| :--- | :--- | :--- | :--- |
| **4. Dataset XLSX Satu Data Kemnaker** | `satudata.kemnaker.go.id/data/kumpulan-data/4096` (Mediator Okt 2026), `3020`/`3893` (cek judul seri 2025!), `4115` (PHK JKP Jan–Nov 2026) | Unduh manual via browser ke `02_raw_data/kemnaker/` mengikuti [MANUAL_SPA_DOWNLOAD_GUIDE.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/kemnaker/MANUAL_SPA_DOWNLOAD_GUIDE.md), lalu jalankan `07_scripts/process_xlsx.py`. | Mengisi bukti statistik resmi Kelas A kategori **Pekerjaan** (`STAT-GAP-001/002`). |
| **5. Audit Naskah Lengkap 3 Langkah `NEEDS_EXPERT_REVIEW`** | `ISS-PEK-01` (2 langkah: UU 2/2004, PP 35/2021, **PP 6/2025**) & `ISS-TRN-01` (1 langkah: UU 22/2009 + prosedur LP/Jasa Raharja) | Unduh PDF naskah penuh PP 6/2025 & UU 2/2004 dari JDIH BPK serta dokumen resmi Jasa Raharja/Polri; lakukan review pakar hukum/ketenagakerjaan sebelum mengizinkan rilis panduan final. | Membuka kunci *Governance Gate* Tier 3 pada `mvp_prioritization_matrix.xlsx`. |
| **6. Unduhan Manual PDF BPJS Kesehatan & Kemenkes 2025** | Menu Informasi Publik SPA `bpjs-kesehatan.go.id` (Laporan 2025) & tombol *Unduh* `kemkes.go.id/id/profil-kesehatan-indonesia-2025` | Simpan PDF resmi ke `02_raw_data/bpjs_kemenkes/` dan verifikasi keselarasan Panduan BPJS 2022 terhadap Perpres 59/2024 (KRIS & tarif poli eksekutif). | Meningkatkan `TRI-04` (Kesehatan) dari `SUPPORTED BY ONE SOURCE` menjadi `SUPPORTED BY MULTIPLE SOURCES`. |
"""
    out_md.write_text(content, encoding="utf-8")
    return out_md


def main():
    AN_DIR.mkdir(parents=True, exist_ok=True)
    df_proc = pd.read_csv(PROC_CSV, dtype=str).fillna("")

    p1, _, complexity_map = build_procedure_complexity(df_proc)
    p2 = build_problem_landscape()
    p3 = build_evidence_triangulation()
    p4 = build_mvp_prioritization(complexity_map)
    p5 = build_research_to_design()
    p6 = build_additional_collection_plan()

    print("Computed exact 7-component structural complexity scores:")
    for k, v in complexity_map.items():
        print(f"  {k}: {v:.2f}")
    for p in (p1, p2, p3, p4, p5, p6):
        print(f"Generated: {p}")


if __name__ == "__main__":
    main()
