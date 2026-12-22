"""
BEKAL Research & Data Intelligence — Phase 4: Primary Survey & Interview Analyzer
---------------------------------------------------------------------------------
Generates 04_analysis/user_understanding_gap.xlsx (Master Prompt Section 8.3).
When 03_processed_data/survey_data.csv has 0 rows (current state: PENDING PRIMARY DATA),
builds a formula-ready structured workbook explicitly stamped PENDING DATA (n = 0)
with zero synthetic/dummy respondent data, confirming that user-need validation is
NOT YET COMPLETED.
"""

from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
SURVEY_CSV = BASE_DIR / "03_processed_data" / "survey_data.csv"
INTV_CSV = BASE_DIR / "03_processed_data" / "interview_notes_anonymized.csv"
OUT_XLSX = BASE_DIR / "04_analysis" / "user_understanding_gap.xlsx"


def run():
    df_s = pd.read_csv(SURVEY_CSV, dtype=str).fillna("")
    df_i = pd.read_csv(INTV_CSV, dtype=str).fillna("")
    n_s, n_i = len(df_s), len(df_i)

    wb = openpyxl.Workbook()
    NAVY = "1B365D"
    SLATE = "334E68"
    AMBER_BG = "FEF3C7"
    AMBER_TXT = "92400E"
    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # Sheet 1: Status & Methodological Guardrail
    ws1 = wb.active
    ws1.title = "01_Status_And_Methodology"
    ws1.merge_cells("A1:D1")
    ws1["A1"] = "BEKAL PHASE 4 — USER UNDERSTANDING GAP ANALYSIS (STATUS: PENDING ACTUAL PRIMARY DATA)"
    ws1["A1"].font = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
    ws1["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws1["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws1.row_dimensions[1].height = 28

    ws1.merge_cells("A2:D2")
    ws1["A2"] = f"PERINGATAN EPISTEMIK: Responden survei aktual n = {n_s}; wawancara aktual n = {n_i}. Validasi kebutuhan & celah pemahaman pengguna BELUM SELESAI hingga data lapangan nyata dianalisis. Dilarang membuat data dummy."
    ws1["A2"].font = Font(name="Segoe UI", size=10, bold=True, color=AMBER_TXT)
    ws1["A2"].fill = PatternFill("solid", fgColor=AMBER_BG)
    ws1["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=True)
    ws1.row_dimensions[2].height = 30

    meta_rows = [
        ("Status Pengumpulan Survei (Target n = 100-150)", f"PENDING DATA (n = {n_s})", "03_processed_data/survey_data.csv", "Purposive/quota sampling (non-representatif nasional)."),
        ("Status Pengumpulan Wawancara (Target n = 6-8)", f"PENDING DATA (n = {n_i})", "03_processed_data/interview_notes_anonymized.csv", "Wawancara mendalam 30-45 menit teranonimisasi."),
        ("Kesiapan Instrumen & Bank Skenario", "READY FOR FIELD", "02_raw_data/primary_research/scenario_assessment.xlsx", "4 skenario objektif telah diverifikasi kunci jawabannya terhadap prosedur resmi 2026-12-22."),
        ("Aturan Pemisahan 3 Ukuran (Section 6.4)", "WAJIB TERPISAH", "Perceived vs Objective vs Action Confidence", "Tidak boleh menggabungkan skor persepsi diri, skor kebenaran objektif, dan keyakinan bertindak menjadi 1 angka tanpa dasar metodologis."),
        ("Status Hipotesis Target Usia (18-35 & 36-55)", "HYPOTHESIS (BELUM DIUJI)", "config/research_config.yaml", "Rentang usia merupakan hipotesis rekrutmen operasional, bukan temuan empiris."),
    ]
    headers1 = ["Komponen Riset Primer", "Status Aktual", "Rujukan Berkas", "Catatan Metodologis"]
    widths1 = [34, 26, 44, 56]
    ws1.row_dimensions[4].height = 26
    for ci, (h, w) in enumerate(zip(headers1, widths1), start=1):
        c = ws1.cell(row=4, column=ci, value=h)
        c.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=SLATE)
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border
        ws1.column_dimensions[get_column_letter(ci)].width = w
    for idx, r in enumerate(meta_rows, start=5):
        for ci, val in enumerate(r, start=1):
            c = ws1.cell(row=idx, column=ci, value=val)
            c.font = Font(name="Segoe UI", size=10, bold=(ci <= 2), color="111827")
            c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            c.border = border
            if ci == 2 and "PENDING" in val:
                c.fill = PatternFill("solid", fgColor=AMBER_BG)
                c.font = Font(name="Segoe UI", size=10, bold=True, color=AMBER_TXT)
        ws1.row_dimensions[idx].height = 36

    # Sheet 2: Dimension Comparison Template (4 Dimensions x 3 Measures)
    ws2 = wb.create_sheet("02_Gap_By_Dimension")
    ws2.merge_cells("A1:G1")
    ws2["A1"] = "PERBANDINGAN PERCEIVED VS OBJECTIVE UNDERSTANDING VS ACTION CONFIDENCE (PER DIMENSI — PENDING DATA)"
    ws2["A1"].font = Font(name="Segoe UI", size=11.5, bold=True, color="FFFFFF")
    ws2["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws2["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws2.row_dimensions[1].height = 26

    h2 = ["Dimensi Pemahaman", "n Aktual", "Perceived Understanding (Mean 1-5)", "Objective Understanding (% Benar Skenario)", "Action Confidence (Mean 1-5)", "Indikasi Gap (Perceived vs Objective)", "Status Data"]
    w2 = [28, 12, 24, 24, 22, 34, 18]
    ws2.row_dimensions[3].height = 30
    for ci, (h, w) in enumerate(zip(h2, w2), start=1):
        c = ws2.cell(row=3, column=ci, value=h)
        c.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=SLATE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border
        ws2.column_dimensions[get_column_letter(ci)].width = w

    dims = [
        "1. Situation Awareness",
        "2. Rights & Options Awareness",
        "3. Procedural Understanding",
        "4. Action & Verification",
    ]
    for idx, dname in enumerate(dims, start=4):
        vals = [
            dname, n_s,
            "PENDING DATA" if n_s == 0 else "",
            "PENDING DATA" if n_s == 0 else "",
            "PENDING DATA" if n_s == 0 else "",
            "Belum dapat dihitung (menunggu n >= 100 responden aktual)" if n_s == 0 else "",
            "PENDING DATA" if n_s == 0 else "READY",
        ]
        for ci, v in enumerate(vals, start=1):
            c = ws2.cell(row=idx, column=ci, value=v)
            c.font = Font(name="Segoe UI", size=10, bold=(ci == 1), color=AMBER_TXT if v == "PENDING DATA" else "1F2937")
            c.alignment = Alignment(horizontal="center" if ci in (2, 3, 4, 5, 7) else "left", vertical="center", wrap_text=True)
            c.border = border
            if v == "PENDING DATA":
                c.fill = PatternFill("solid", fgColor=AMBER_BG)
        ws2.row_dimensions[idx].height = 30

    # Sheet 3: Category & Segment Template
    ws3 = wb.create_sheet("03_Gap_By_Category_And_Group")
    ws3.merge_cells("A1:G1")
    ws3["A1"] = "PENGALAMAN MASALAH & CELAH PEMAHAMAN PER KATEGORI BEKAL DAN KELOMPOK USIA (PENDING DATA)"
    ws3["A1"].font = Font(name="Segoe UI", size=11.5, bold=True, color="FFFFFF")
    ws3["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws3["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws3.row_dimensions[1].height = 26

    h3 = ["Kategori BEKAL / Segmen", "n Responden Mengalami", "% Sampel Mengalami (Frequency)", "% Terselesaikan", "Mean Perceived (1-5)", "Objective Skenario (% Benar)", "Status"]
    w3 = [28, 18, 22, 16, 18, 20, 16]
    ws3.row_dimensions[3].height = 30
    for ci, (h, w) in enumerate(zip(h3, w3), start=1):
        c = ws3.cell(row=3, column=ci, value=h)
        c.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=SLATE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border
        ws3.column_dimensions[get_column_letter(ci)].width = w

    rows3 = [
        "Administrasi", "Uang & Transaksi", "Kesehatan", "Pekerjaan", "Transportasi", "Konsumen & Jasa",
        "Segmen Usia 18–35 (Hipotesis Primary)", "Segmen Usia 36–55 (Hipotesis Secondary)"
    ]
    for idx, label in enumerate(rows3, start=4):
        vals = [label, 0, "PENDING DATA", "PENDING DATA", "PENDING DATA", "PENDING DATA", "PENDING DATA"]
        for ci, v in enumerate(vals, start=1):
            c = ws3.cell(row=idx, column=ci, value=v)
            c.font = Font(name="Segoe UI", size=10, bold=(ci == 1), color=AMBER_TXT if v == "PENDING DATA" else "1F2937")
            c.alignment = Alignment(horizontal="center" if ci > 1 else "left", vertical="center", wrap_text=True)
            c.border = border
            if v == "PENDING DATA":
                c.fill = PatternFill("solid", fgColor=AMBER_BG)
        ws3.row_dimensions[idx].height = 28

    wb.save(OUT_XLSX)
    print(f"Generated {OUT_XLSX} (actual survey n={n_s}, interviews n={n_i})")


if __name__ == "__main__":
    run()
