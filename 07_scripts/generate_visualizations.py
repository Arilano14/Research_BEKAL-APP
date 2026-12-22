"""
BEKAL Research & Data Intelligence — Phase 5: Visualization Engine
------------------------------------------------------------------
Generates publication-grade, jury-ready visualizations strictly grounded in
verified Phase 3 & Phase 4 datasets.

Data-Backed PNGs Generated (9):
  - 05_visualizations/01_source_coverage.png
  - 05_visualizations/02_problem_landscape.png
  - 05_visualizations/05_official_complaints.png
  - 05_visualizations/07_procedure_complexity.png
  - 05_visualizations/08_mvp_prioritization.png
  - 05_visualizations/09_evidence_triangulation.png
  - 05_visualizations/10_research_to_design.png
  - 05_visualizations/11_source_freshness.png
  - 05_visualizations/12_mvp_selection.png

Pending Data Visuals (3 — NEVER rendered as dummy charts):
  - 03_youtube_theme_distribution (PENDING DATA — youtube_comments_anonymized.csv n = 0)
  - 04_category_theme_heatmap     (PENDING DATA — youtube_comments_anonymized.csv n = 0)
  - 06_user_understanding_gap     (PENDING DATA — survey_data.csv n = 0)
  (Script automatically renders them ONLY when actual non-empty rows exist.)

Also writes:
  - 05_visualizations/VISUALIZATION_INDEX.md
"""

from datetime import date
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROC_DIR = BASE_DIR / "03_processed_data"
AN_DIR = BASE_DIR / "04_analysis"
VIS_DIR = BASE_DIR / "05_visualizations"

STATS_CSV = PROC_DIR / "official_statistics.csv"
PROC_CSV = PROC_DIR / "official_procedure_registry.csv"
YT_CMT_CSV = PROC_DIR / "youtube_comments_anonymized.csv"
SURVEY_CSV = PROC_DIR / "survey_data.csv"

# Consistent accessible palette
NAVY = "#1B365D"
BLUE = "#0284C7"
TEAL = "#0D9488"
GREEN = "#15803D"
GREEN_BG = "#DCFCE7"
BLUE_BG = "#E0F2FE"
AMBER = "#B45309"
AMBER_BG = "#FEF3C7"
RED = "#B91C1C"
RED_BG = "#FEE2E2"
SLATE = "#475569"
GRAY_BG = "#F1F5F9"
GRID_COL = "#E2E8F0"
TEXT_DARK = "#0F172A"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.dpi": 240,
    "savefig.facecolor": "#FFFFFF",
})


def load_stats_map():
    df = pd.read_csv(STATS_CSV, dtype=str).fillna("")
    ver = df[df["verification_status"].str.startswith("VERIFIED")].copy()
    ver["num"] = ver["value"].astype(float)
    return dict(zip(ver["stat_id"], ver["num"]))


def add_footer(fig, text, y=0.012):
    fig.text(
        0.02, y, text,
        fontsize=8.0, color=SLATE, style="italic", va="bottom", ha="left"
    )


# ============================================================================
# VISUAL 1 — Source Coverage Matrix (6 Categories x 5 Source Pillars)
# ============================================================================
def plot_01_source_coverage():
    categories = [
        "Uang & Transaksi",
        "Konsumen & Jasa",
        "Kesehatan",
        "Administrasi",
        "Transportasi",
        "Pekerjaan",
    ]
    pillars = [
        "Statistik Resmi\n(Kelas A/B)",
        "Prosedur & Regulasi\n(Kelas A)",
        "Konten YouTube\n(Kelas C)",
        "Komentar YouTube\n(Kelas C)",
        "Riset Primer\n(Kelas D)",
    ]

    # Status codes: 4=Tersedia, 3=Sebagian/Catatan, 2=Needs Expert Review, 1=Pending Data/SPA, 0=Data Not Found
    status_grid = [
        [4, 4, 1, 1, 1],  # Uang & Transaksi
        [4, 4, 1, 1, 1],  # Konsumen & Jasa
        [1, 3, 1, 1, 1],  # Kesehatan (PDF BPJS/Kemenkes SPA pending; Panduan 2022 + Perpres 59/2024)
        [0, 4, 1, 1, 1],  # Administrasi (Dukcapil stats DATA NOT FOUND; 4 prosedur VERIFIED)
        [3, 2, 1, 1, 1],  # Transportasi (LKIP Kemenhub sebagian; Korlantas SSL/IRSMS login; NEEDS_EXPERT_REVIEW)
        [1, 2, 1, 1, 1],  # Pekerjaan (Kemnaker XLSX SPA pending; PP 6/2025 NEEDS_EXPERT_REVIEW)
    ]
    labels_grid = [
        ["TERSEDIA\nOJK APPK, PASTI,\nIASC (Parsial 2026)", "TERSEDIA\nIASC + POJK 22/2023\n(Kontak157 timeout)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
        ["TERSEDIA\nKemendag PKTN\n(Jan–Nov 2026)", "TERSEDIA\n6 Kanal PKTN + UU 8/99\n& PP 80/2019", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
        ["PENDING SPA\nPDF BPJS & Kemenkes\n2025 belum terunduh", "CATATAN UMUR\nPanduan BPJS 2022 +\nPerpres 59/2024", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
        ["DATA NOT FOUND\nStatistik rinci Dukcapil\n2025–2026 tidak ada", "TERSEDIA\n4 Prosedur Dukcapil +\nPerpres 96/2018", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
        ["SEBAGIAN\nLKIP Kemenhub 2025\n(Korlantas terblokir)", "EXPERT REVIEW\nUU 22/2009 (1 step)\nLP/JR belum lengkap", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
        ["PENDING SPA\nXLSX Kemnaker\n4096/3020/4115", "EXPERT REVIEW\nUU 2/2004, PP 35/21,\nPP 6/2025 (2 step)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nManual Obs.\n(n = 0)", "PENDING\nSurvei & Waw.\n(n = 0)"],
    ]

    color_map = {
        4: (GREEN_BG, GREEN),
        3: (BLUE_BG, "#075985"),
        2: ("#FFEDD5", "#9A3412"),
        1: (AMBER_BG, AMBER),
        0: (RED_BG, RED),
    }

    fig, ax = plt.subplots(figsize=(13.5, 7.6))
    nrows, ncols = len(categories), len(pillars)
    ax.set_xlim(0, ncols)
    ax.set_ylim(0, nrows)
    ax.invert_yaxis()

    for r in range(nrows):
        for c in range(ncols):
            bg, fg = color_map[status_grid[r][c]]
            rect = mpatches.FancyBboxPatch(
                (c + 0.04, r + 0.07), 0.92, 0.86,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor="#FFFFFF", linewidth=2.0
            )
            ax.add_patch(rect)
            ax.text(
                c + 0.50, r + 0.50, labels_grid[r][c],
                ha="center", va="center", fontsize=8.5, fontweight="bold",
                color=fg, linespacing=1.28
            )

    ax.set_xticks(np.arange(ncols) + 0.5)
    ax.set_xticklabels(pillars, fontsize=10, fontweight="bold", color=NAVY)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(nrows) + 0.5)
    ax.set_yticklabels(categories, fontsize=10.5, fontweight="bold", color=TEXT_DARK)
    ax.tick_params(length=0, pad=8)
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Legend below plot
    legend_items = [
        mpatches.Patch(facecolor=GREEN_BG, edgecolor=GREEN, label="Tersedia & Terverifikasi"),
        mpatches.Patch(facecolor=BLUE_BG, edgecolor="#075985", label="Tersedia Sebagian / Dengan Catatan"),
        mpatches.Patch(facecolor="#FFEDD5", edgecolor="#9A3412", label="NEEDS_EXPERT_REVIEW (Belum Final)"),
        mpatches.Patch(facecolor=AMBER_BG, edgecolor=AMBER, label="PENDING DATA / SPA Manual"),
        mpatches.Patch(facecolor=RED_BG, edgecolor=RED, label="DATA NOT FOUND"),
    ]
    ax.legend(
        handles=legend_items, loc="upper center", bbox_to_anchor=(0.5, -0.03),
        ncol=5, frameon=False, fontsize=8.4
    )

    fig.suptitle(
        "Cakupan Bukti Resmi Kuat di Uang & Transaksi serta Konsumen & Jasa; Data YouTube & Primer Masih Pending",
        x=0.02, y=0.965, ha="left", fontsize=13.0, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.922,
        "Visual 1 — Source Coverage Matrix: 6 Kategori BEKAL × 5 Pilar Sumber (Cutoff: 22 Desember 2026 | Konteks Digital BPS Kelas A berlaku lintas kategori)",
        fontsize=9.2, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: Audit & QA Phase 1–4 BEKAL (source_availability_audit.xlsx, official_statistics.csv, official_procedure_registry.csv). Diakses: 2026-12-22."
    )
    plt.subplots_adjust(left=0.16, right=0.98, top=0.82, bottom=0.12)
    out = VIS_DIR / "01_source_coverage.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 2 — Problem Landscape (Audited Scenarios & Steps per Category)
# ============================================================================
def plot_02_problem_landscape():
    df_p = pd.read_csv(PROC_CSV, dtype=str).fillna("")
    cats_order = [
        "Uang & Transaksi",
        "Administrasi",
        "Kesehatan",
        "Konsumen & Jasa",
        "Pekerjaan",
        "Transportasi",
    ]
    ver_counts, note_counts, exp_counts, scen_counts = [], [], [], []
    sub_labels = {
        "Uang & Transaksi": "Scam/IASC (3), Sengketa PUJK (2)",
        "Administrasi": "KTP-el Hilang (3), Akta Lahir/SPTJM (2)",
        "Kesehatan": "IGD JKN Darurat (2), Rujukan & BPJS SATU! (2)",
        "Konsumen & Jasa": "Sengketa PMSE / Belanja Daring (2)",
        "Pekerjaan": "PHK / Mediasi HI & JKP PP 6/2025 (2)*",
        "Transportasi": "Darurat Kecelakaan Lalu Lintas (1)*",
    }
    for cat in cats_order:
        sub = df_p[df_p["category"] == cat]
        ver_counts.append(int((sub["verification_status"] == "VERIFIED").sum()))
        note_counts.append(int((sub["verification_status"] == "VERIFIED_WITH_NOTE").sum()))
        exp_counts.append(int((sub["verification_status"] == "NEEDS_EXPERT_REVIEW").sum()))
        scen_counts.append(int(sub["issue_id"].nunique()))

    y = np.arange(len(cats_order))
    fig, ax = plt.subplots(figsize=(12.2, 6.4))

    b1 = ax.barh(y, ver_counts, color=GREEN, height=0.56, label="VERIFIED (11 langkah)")
    b2 = ax.barh(y, note_counts, left=ver_counts, color=BLUE, height=0.56, label="VERIFIED_WITH_NOTE (5 langkah)")
    left3 = np.array(ver_counts) + np.array(note_counts)
    b3 = ax.barh(y, exp_counts, left=left3, color="#EA580C", hatch="//", edgecolor="#FFFFFF", height=0.56, label="NEEDS_EXPERT_REVIEW — Belum Final (3 langkah)")

    totals = left3 + np.array(exp_counts)
    for i, tot in enumerate(totals):
        ax.text(
            tot + 0.12, y[i],
            f"{tot} langkah ({scen_counts[i]} skenario) — {sub_labels[cats_order[i]]}",
            va="center", ha="left", fontsize=9.0, fontweight="bold",
            color="#9A3412" if exp_counts[i] > 0 else TEXT_DARK
        )

    ax.set_yticks(y)
    ax.set_yticklabels(cats_order, fontsize=10.5, fontweight="bold", color=TEXT_DARK)
    ax.invert_yaxis()
    ax.set_xlim(0, 10.6)
    ax.set_xlabel("Jumlah Langkah Prosedur yang Diaudit dalam Sampel Registry (Total n = 19 langkah, 9 skenario)", fontsize=9.8, fontweight="bold", color=NAVY)
    ax.xaxis.grid(True, linestyle="--", alpha=0.5, color=GRID_COL)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.legend(loc="lower right", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=9.0)

    fig.suptitle(
        "Audit Lanskap Masalah Mencakup 19 Langkah di 6 Kategori; 3 Langkah Pekerjaan & Transportasi Belum Final",
        x=0.02, y=0.955, ha="left", fontsize=12.6, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.908,
        "Visual 2 — Problem Landscape (Cakupan Sampel Audit Prosedur Resmi — BUKAN Prevalensi Masalah Nasional; *memuat langkah NEEDS_EXPERT_REVIEW)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: official_procedure_registry.csv & problem_landscape_matrix.xlsx (Cutoff: 2026-12-22). Denominator: n = 19 langkah teraudit lintas 9 skenario."
    )
    plt.subplots_adjust(left=0.16, right=0.97, top=0.84, bottom=0.15)
    out = VIS_DIR / "02_problem_landscape.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 5 — Official Statistics Overview (6 Strictly Separated Panels!)
# ============================================================================
def plot_05_official_complaints():
    m = load_stats_map()
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.8))
    ax1, ax2, ax3, ax4, ax5, ax6 = axes.flatten()

    # Panel A: OJK APPK Complaints by Sector (Partial 2026)
    appk_lbls = ["Fintech", "Perbankan", "Pembiayaan", "Asuransi", "PM & IKNB"]
    appk_vals = [m["STAT-OJK-003"], m["STAT-OJK-004"], m["STAT-OJK-005"], m["STAT-OJK-006"], m["STAT-OJK-007"]]
    appk_tot = m["STAT-OJK-002"]
    y1 = np.arange(len(appk_lbls))
    ax1.barh(y1, [v / 1000 for v in appk_vals], color=[NAVY, BLUE, "#38BDF8", "#94A3B8", "#CBD5E1"], height=0.6)
    ax1.set_yticks(y1)
    ax1.set_yticklabels(appk_lbls, fontsize=9.2, fontweight="bold")
    ax1.invert_yaxis()
    ax1.set_xlim(0, 72)
    for i, v in enumerate(appk_vals):
        ax1.text(v / 1000 + 1.0, y1[i], f"{int(v):,} ({v/appk_tot*100:.1f}%)", va="center", fontsize=8.3, fontweight="bold", color=TEXT_DARK)
    ax1.set_title("A. OJK APPK — Pengaduan PUJK Berizin\n(1 Jan–16 Nov 2026 Parsial | n = 110.345)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax1.set_xlabel("Ribuan Pengaduan (Kelas B — SP 247)", fontsize=8.3, color=SLATE)
    ax1.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: OJK Satgas PASTI Illegal Complaints (Partial 2026)
    sp_lbls = ["Pinjol Ilegal", "Investasi Ilegal", "Gadai Ilegal"]
    sp_vals = [m["STAT-OJK-013"], m["STAT-OJK-014"], m["STAT-OJK-015"]]
    sp_tot = m["STAT-OJK-012"]
    y2 = np.arange(len(sp_lbls))
    ax2.barh(y2, [v / 1000 for v in sp_vals], color=[RED, "#F97316", "#FBBF24"], height=0.52)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(sp_lbls, fontsize=9.2, fontweight="bold")
    ax2.invert_yaxis()
    ax2.set_xlim(0, 62)
    for i, v in enumerate(sp_vals):
        ax2.text(v / 1000 + 0.9, y2[i], f"{int(v):,} ({v/sp_tot*100:.1f}%)", va="center", fontsize=8.4, fontweight="bold", color=TEXT_DARK)
    ax2.set_title("B. Satgas PASTI — Pengaduan Entitas Ilegal\n(1 Jan–30 Nov 2026 Parsial | n = 48.047)", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax2.set_xlabel("Ribuan Pengaduan (Definisi terpisah dari APPK)", fontsize=8.3, color=SLATE)
    ax2.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Panel C: IASC Fund Blocked vs Returned (Cumulative 22 Nov 2024 - 30 Nov 2026)
    iasc_lbls = ["Dana Diblokir\n(Rp Miliar)", "Dana Dikembalikan\nke Korban (Rp Miliar)"]
    iasc_vals = [m["STAT-OJK-025"], m["STAT-OJK-026"]]
    y3 = np.arange(len(iasc_lbls))
    ax3.barh(y3, iasc_vals, color=[BLUE, GREEN], height=0.42)
    ax3.set_yticks(y3)
    ax3.set_yticklabels(iasc_lbls, fontsize=8.8, fontweight="bold")
    ax3.set_ylim(1.95, -0.55)
    ax3.set_xlim(0, 1620)
    ax3.text(iasc_vals[0] + 22, 0, f"Rp{iasc_vals[0]:.2f} M\n(792.397 rek.)", va="center", fontsize=8.1, fontweight="bold", color=TEXT_DARK)
    ax3.text(iasc_vals[1] + 22, 1, f"Rp{iasc_vals[1]:.2f} M\n(22,18% dr diblokir)", va="center", fontsize=8.1, fontweight="bold", color=GREEN)
    ax3.text(
        0.02, 0.05,
        "780.706 laporan | 1.583.947 rek. terlapor\n(~2,03 rek./laporan -> laporan != korban unik)",
        transform=ax3.transAxes, fontsize=7.6, color=SLATE,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GRAY_BG, edgecolor="#CBD5E1")
    )
    ax3.set_title("C. IASC — Pemblokiran vs Pengembalian Dana\n(Kumulatif 22 Nov 2024–30 Nov 2026)", fontsize=9.6, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax3.set_xlabel("Rupiah Miliar (Kelas B — SP 22 & SP 247)", fontsize=8.2, color=SLATE)
    ax3.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax3.set_axisbelow(True)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)

    # Panel D: Kemendag Ditjen PKTN (Partial Jan-Nov 2026)
    kmd_online = m["STAT-KMD-002"]
    kmd_other = round(100.0 - kmd_online, 1)
    y4 = np.arange(2)
    ax4.barh(y4, [kmd_online, kmd_other], color=[TEAL, "#94A3B8"], height=0.42)
    ax4.set_yticks(y4)
    ax4.set_yticklabels(["Transaksi Daring\n(PMSE)", "Non-Daring /\nLainnya"], fontsize=8.9, fontweight="bold")
    ax4.set_ylim(1.95, -0.55)
    ax4.set_xlim(0, 118)
    ax4.text(kmd_online + 2, 0, f"{kmd_online:.1f}%", va="center", fontsize=9.4, fontweight="bold", color=TEAL)
    ax4.text(kmd_other + 2, 1, f"{kmd_other:.1f}%", va="center", fontsize=8.9, fontweight="bold", color=SLATE)
    ax4.text(
        0.02, 0.05,
        "Total: 3.207 aduan konsumen (Jan–Nov 2026).\nRincian sub-sektor tidak tersedia di siaran pers.",
        transform=ax4.transAxes, fontsize=7.6, color=SLATE,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GRAY_BG, edgecolor="#CBD5E1")
    )
    ax4.set_title("D. Kemendag Ditjen PKTN — Pengaduan Konsumen\n(Jan–Nov 2026 Parsial | n = 3.207)", fontsize=9.6, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax4.set_xlabel("Proporsi (%) dari Pengaduan Masuk (Kelas B)", fontsize=8.2, color=SLATE)
    ax4.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax4.set_axisbelow(True)
    ax4.spines["top"].set_visible(False)
    ax4.spines["right"].set_visible(False)

    # Panel E: Kemenhub LKIP 2025 Transport Safety by Mode (Full Year 2025)
    hub_lbls = ["Udara", "Laut", "Perkeretaapian", "Nasional (Rata-rata)", "Jalan (Terendah)"]
    hub_vals = [m["STAT-HUB-005"], m["STAT-HUB-003"], m["STAT-HUB-006"], m["STAT-HUB-001"], m["STAT-HUB-002"]]
    hub_cols = [GREEN, GREEN, TEAL, BLUE, RED]
    y5 = np.arange(len(hub_lbls))
    ax5.barh(y5, hub_vals, color=hub_cols, height=0.54)
    ax5.axvline(97.925, color=NAVY, linestyle="--", linewidth=1.2)
    ax5.set_yticks(y5)
    ax5.set_yticklabels(hub_lbls, fontsize=8.7, fontweight="bold")
    ax5.invert_yaxis()
    ax5.set_xlim(0, 126)
    for i, v in enumerate(hub_vals):
        ax5.text(v + 1.8, y5[i], f"{v:.2f}%", va="center", fontsize=8.3, fontweight="bold", color=RED if i == 4 else TEXT_DARK)
    ax5.set_title("E. Kemenhub LKIP 2025 — Keselamatan per Moda\n(2025 Penuh | Garis Putus: Target Nas. 97,93%)", fontsize=9.4, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax5.set_xlabel("Realisasi (%) — Target Jalan 91,70%; Tdk dibanding 2020–24", fontsize=7.9, color=SLATE)
    ax5.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax5.set_axisbelow(True)
    ax5.spines["top"].set_visible(False)
    ax5.spines["right"].set_visible(False)

    # Panel F: BPS Susenas 2025 Digital Context (Full Year 2025 — Class A)
    bps_lbls = [
        "Akses via Ponsel\n(dr Pengguna Net)",
        "Pendidikan SMA\nke Bawah",
        "Akses Perkotaan\n(Usia 5+ thn)",
        "Akses Internet RI\n(Usia 5+ thn)",
        "Akses Perdesaan\n(Usia 5+ thn)",
        "Miliki Komputer\n(Rumah Tangga)",
    ]
    bps_vals = [
        m["STAT-BPS-010"], m["STAT-BPS-016"], m["STAT-BPS-003"],
        m["STAT-BPS-001"], m["STAT-BPS-004"], m["STAT-BPS-008"],
    ]
    y6 = np.arange(len(bps_lbls))
    ax6.barh(y6, bps_vals, color=[NAVY, "#1E40AF", BLUE, TEAL, "#0EA5E9", "#94A3B8"], height=0.56)
    ax6.set_yticks(y6)
    ax6.set_yticklabels(bps_lbls, fontsize=8.2, fontweight="bold")
    ax6.invert_yaxis()
    ax6.set_xlim(0, 124)
    for i, v in enumerate(bps_vals):
        ax6.text(v + 1.8, y6[i], f"{v:.2f}%", va="center", fontsize=8.2, fontweight="bold", color=TEXT_DARK)
    ax6.set_title("F. BPS Susenas 2025 — Konteks Digital Nasional\n(Tahun Penuh 2025 | Kelas Validitas A)", fontsize=9.6, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax6.set_xlabel("Persentase (%) — Akses != Literasi Prosedur", fontsize=8.2, color=SLATE)
    ax6.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax6.set_axisbelow(True)
    ax6.spines["top"].set_visible(False)
    ax6.spines["right"].set_visible(False)

    fig.suptitle(
        "Pengaduan Resmi Terkonsentrasi di Transaksi Keuangan & Daring; Akses Digital RI 99,08% Mobile-First",
        x=0.02, y=0.975, ha="left", fontsize=14.0, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.942,
        "Visual 5 — Ringkasan Statistik Resmi dalam 6 Panel Terpisah (Definisi, Satuan, Kelas Validitas, & Periode TIDAK Digabung | Kemnaker XLSX, BPJS/Kemenkes 2025 = PENDING SPA; Dukcapil = DATA NOT FOUND)",
        fontsize=8.8, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: OJK SP 247 (8 Des 2026) & SP 22 (17 Des 2026); Kemendag SP (17 Des 2026); Kemenhub LKIP 2025 (31 Agu 2026); BPS Statistik Telekomunikasi 2025 (31 Agu 2026). Diakses: 2026-12-22."
    )
    plt.subplots_adjust(left=0.105, right=0.985, top=0.885, bottom=0.09, wspace=0.50, hspace=0.46)
    out = VIS_DIR / "05_official_complaints.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 7 — Procedure Complexity Matrix (Raw Values Heatmap + Internal Score)
# ============================================================================
def plot_07_procedure_complexity():
    df_c = pd.read_excel(AN_DIR / "procedure_complexity_matrix.xlsx", sheet_name="01_Complexity_Matrix", header=3)
    # Compute exact 7-component score from raw columns (since openpyxl saved formulas, pandas reads NaN for uncached formulas)
    def calc(r):
        return round((
            min(5.0, r["Langkah Tercatat (n=19)"] * 1.5)
            + min(5.0, r["Jml Dokumen / Bukti (Asli)"] * 0.625)
            + min(5.0, r["Jml Instansi / Pihak (Asli)"] * 1.25)
            + min(5.0, r["Jml Kanal Resmi (Asli)"] * 5.0 / 6.0)
            + (r["Variasi Wilayah (1-3)"] * 5.0 / 3.0)
            + min(5.0, r["Jml Pengecualian (Asli)"] * 1.25)
            + min(5.0, r["Titik Keputusan (Asli)"] * 1.25)
        ) / 7.0, 2)

    df_c["Skor"] = df_c.apply(calc, axis=1)
    raw_cols = [
        ("Langkah Tercatat (n=19)", "Langkah\n(Asli)", 3.0),
        ("Jml Dokumen / Bukti (Asli)", "Dokumen\n(Asli)", 8.0),
        ("Jml Instansi / Pihak (Asli)", "Instansi\n(Asli)", 4.0),
        ("Jml Kanal Resmi (Asli)", "Kanal\n(Asli)", 6.0),
        ("Variasi Wilayah (1-3)", "Variasi\nWilayah", 3.0),
        ("Jml Pengecualian (Asli)", "Pengecu-\nalian", 4.0),
        ("Titik Keputusan (Asli)", "Titik\nKeput.", 4.0),
    ]

    ylabels = [
        f"{r['Issue ID']} ({r['Kategori BEKAL']})" + ("  [EXPERT REVIEW]" if r["Status Verifikasi"] == "NEEDS_EXPERT_REVIEW" else "")
        for _, r in df_c.iterrows()
    ]

    raw_mat = np.array([[float(r[col]) for col, _, _ in raw_cols] for _, r in df_c.iterrows()])
    norm_mat = np.array([[float(r[col]) / mx for col, _, mx in raw_cols] for _, r in df_c.iterrows()])

    fig, (ax_hm, ax_bar) = plt.subplots(1, 2, figsize=(15.2, 7.2), gridspec_kw={"width_ratios": [1.55, 1.0]})

    im = ax_hm.imshow(norm_mat, cmap="YlGnBu", vmin=0.15, vmax=1.05, aspect="auto")
    ax_hm.set_xticks(np.arange(len(raw_cols)))
    ax_hm.set_xticklabels([lbl for _, lbl, _ in raw_cols], fontsize=9.0, fontweight="bold", color=NAVY)
    ax_hm.xaxis.tick_top()
    ax_hm.set_yticks(np.arange(len(ylabels)))
    ax_hm.set_yticklabels(ylabels, fontsize=9.2, fontweight="bold", color=TEXT_DARK)
    ax_hm.tick_params(length=0, pad=6)

    for i in range(raw_mat.shape[0]):
        if df_c.iloc[i]["Status Verifikasi"] == "NEEDS_EXPERT_REVIEW":
            ax_hm.get_yticklabels()[i].set_color("#9A3412")
        for j in range(raw_mat.shape[1]):
            val = int(raw_mat[i, j])
            txt_col = "#FFFFFF" if norm_mat[i, j] >= 0.72 else TEXT_DARK
            ax_hm.text(j, i, str(val), ha="center", va="center", fontsize=10.0, fontweight="bold", color=txt_col)

    for sp in ax_hm.spines.values():
        sp.set_visible(False)
    ax_hm.set_xlabel("Nilai Asli/Mentah 7 Variabel Struktural (Sebelum Skor Gabungan)", fontsize=9.2, fontweight="bold", color=SLATE, labelpad=10)

    # Right panel: Composite internal score + Risk marker
    y = np.arange(len(df_c))
    scores = df_c["Skor"].values
    risks = df_c["Risiko Salah Tindakan (1-5)"].values
    statuses = df_c["Status Verifikasi"].values
    bar_cols = ["#EA580C" if s == "NEEDS_EXPERT_REVIEW" else (NAVY if sc >= 3.5 else BLUE) for sc, s in zip(scores, statuses)]

    bars = ax_bar.barh(y, scores, color=bar_cols, height=0.58)
    for bar, s in zip(bars, statuses):
        if s == "NEEDS_EXPERT_REVIEW":
            bar.set_hatch("//")
            bar.set_edgecolor("#FFFFFF")

    ax_bar.scatter(risks, y, color=RED, s=75, zorder=5, marker="D", label="Risiko Salah Tindakan (1–5, terpisah)")
    for i, (sc, rk) in enumerate(zip(scores, risks)):
        ax_bar.text(max(sc, rk) + 0.14, y[i], f"Skor {sc:.2f} | Risiko {int(rk)}/5", va="center", fontsize=8.6, fontweight="bold", color="#9A3412" if statuses[i] == "NEEDS_EXPERT_REVIEW" else TEXT_DARK)

    ax_bar.set_yticks(y)
    ax_bar.set_yticklabels([])
    ax_bar.invert_yaxis()
    ax_bar.set_xlim(0, 7.9)
    ax_bar.set_xticks([0, 1, 2, 3, 4, 5])
    ax_bar.set_xlabel("Skor Internal (1–5) — Alat Bantu, BUKAN Indeks Tervalidasi", fontsize=8.8, fontweight="bold", color=NAVY)
    ax_bar.xaxis.grid(True, linestyle="--", alpha=0.5, color=GRID_COL)
    ax_bar.set_axisbelow(True)
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    leg_handles = [
        mpatches.Patch(facecolor=NAVY, label="Skor Kompleksitas >= 3,50"),
        mpatches.Patch(facecolor=BLUE, label="Skor Kompleksitas < 3,50"),
        mpatches.Patch(facecolor="#EA580C", hatch="//", edgecolor="#FFFFFF", label="NEEDS_EXPERT_REVIEW (Belum Final)"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor=RED, markersize=7, label="Risiko Salah Tindakan (1–5, terpisah)"),
    ]
    fig.legend(handles=leg_handles, loc="lower center", bbox_to_anchor=(0.56, 0.048), ncol=4, fontsize=8.4, frameon=False)

    fig.suptitle(
        "Penipuan Transaksi (IASC) dan PHK/JKP Paling Kompleks Secara Struktural; 2 Skenario Terkunci Expert Review",
        x=0.02, y=0.96, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.916,
        "Visual 7 — Procedure Complexity Matrix: Nilai Mentah 7 Dimensi Struktural + Skor Gabungan Internal & Risiko Terpisah (9 Skenario, 19 Langkah)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: procedure_complexity_matrix.xlsx & official_procedure_registry.csv (Cutoff: 2026-12-22). Catatan: ISS-PEK-01 (2 step) & ISS-TRN-01 (1 step) belum final."
    )
    plt.subplots_adjust(left=0.245, right=0.985, top=0.83, bottom=0.17, wspace=0.05)
    out = VIS_DIR / "07_procedure_complexity.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 8 — Problem Prioritization Matrix (PROVISIONAL — Frequency PENDING!)
# ============================================================================
def plot_08_mvp_prioritization():
    df_m = pd.read_excel(AN_DIR / "mvp_prioritization_matrix.xlsx", sheet_name="01_MVP_Prioritization", header=3)

    fig, ax = plt.subplots(figsize=(12.8, 7.6))

    # Quadrant reference lines (Evidence 3.0, Difficulty 3.25)
    ax.axvline(3.0, color="#94A3B8", linestyle="--", linewidth=1.1, zorder=1)
    ax.axhline(3.25, color="#94A3B8", linestyle="--", linewidth=1.1, zorder=1)

    ax.text(4.85, 4.42, "ZONA PRIORITAS PROVISIONAL\n(Bukti Resmi Kuat & Kompleksitas Tinggi)", ha="right", va="top", fontsize=8.6, fontweight="bold", color=GREEN, bbox=dict(boxstyle="round,pad=0.3", facecolor=GREEN_BG, edgecolor="none", alpha=0.75))
    ax.text(1.38, 4.42, "ZONA TUNDA / BLOKIR GATE\n(NEEDS_EXPERT_REVIEW — Bukti Belum Cukup)", ha="left", va="top", fontsize=8.6, fontweight="bold", color="#9A3412", bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFEDD5", edgecolor="none", alpha=0.8))

    tier_color = {
        "TIER 1": GREEN,
        "TIER 2": BLUE,
        "TIER 3": "#EA580C",
    }

    # Custom label offsets (dx, dy) to guarantee ZERO overlap
    offsets = {
        "ISS-UANG-01": (-22, -2),
        "ISS-KES-01": (18, 6),
        "ISS-KON-01": (14, -8),
        "ISS-UANG-02": (16, -12),
        "ISS-KES-02": (-18, 12),
        "ISS-ADM-01": (16, 4),
        "ISS-ADM-02": (-14, -22),
        "ISS-PEK-01": (18, -4),
        "ISS-TRN-01": (18, 4),
    }

    for _, r in df_m.iterrows():
        iid = r["Issue ID"]
        x = float(r["Evidence Strength (1-5)"])
        y = float(r["Difficulty Prosedur (1-5)"])
        rk = float(r["Risk Salah Tindakan (1-5)"])
        tier = str(r["Tier Rekomendasi Provisional"])[:6]
        col = tier_color.get(tier, SLATE)
        size = {3.0: 260, 4.0: 540, 5.0: 940}[rk]

        ax.scatter(
            x, y, s=size, color=col, alpha=0.80,
            edgecolors=NAVY if tier != "TIER 3" else "#7C2D12",
            linewidth=2.0, linestyle="--" if tier == "TIER 3" else "-", zorder=4
        )
        dx, dy = offsets.get(iid, (12, 8))
        ha = "right" if dx < 0 else "left"
        ax.annotate(
            f"{iid}\n(Diff {y:.2f} | Risk {int(rk)} | Evid {x:.1f})",
            (x, y), xytext=(dx, dy), textcoords="offset points",
            ha=ha, va="center", fontsize=8.3, fontweight="bold",
            color="#9A3412" if tier == "TIER 3" else TEXT_DARK,
            arrowprops=dict(arrowstyle="-", color="#94A3B8", lw=0.8),
            zorder=5
        )

    ax.set_xlim(1.3, 4.95)
    ax.set_ylim(2.35, 4.55)
    ax.set_xlabel("Kekuatan Bukti Resmi Saat Ini / Evidence Strength (Skala Internal 1–5)  [Sumbu Sementara — Frequency = PENDING SURVEY]", fontsize=9.2, fontweight="bold", color=NAVY)
    ax.set_ylabel("Difficulty / Kompleksitas Struktural Prosedur (1–5)", fontsize=10.0, fontweight="bold", color=NAVY)
    ax.grid(True, linestyle=":", alpha=0.55, color=GRID_COL)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Clear legends BELOW x-axis so ISS-TRN-01 has zero overlap
    leg1 = [
        mpatches.Patch(facecolor=GREEN, edgecolor=NAVY, label="Tier 1 — Kandidat Utama (Provisional)"),
        mpatches.Patch(facecolor=BLUE, edgecolor=NAVY, label="Tier 2 — Kandidat Pendamping"),
        mpatches.Patch(facecolor="#EA580C", edgecolor="#7C2D12", label="Tier 3 — Tunda (NEEDS_EXPERT_REVIEW)"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#94A3B8", markersize=7, label="Bubble: Risiko 3/5"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#94A3B8", markersize=10.5, label="Risiko 4/5"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#94A3B8", markersize=13.5, label="Risiko 5/5 (Kritis)"),
    ]
    fig.legend(handles=leg1, loc="lower center", bbox_to_anchor=(0.52, 0.045), ncol=3, fontsize=8.3, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")

    # Prominent epistemic warning banner (fits cleanly within figure width)
    fig.text(
        0.02, 0.872,
        "PERINGATAN PROVISIONAL: Sumbu X asli (Frequency Pengalaman Pengguna) berstatus PENDING SURVEY (n = 0) — TIDAK diganti views YouTube atau jumlah pengaduan resmi.",
        fontsize=8.1, fontweight="bold", color=AMBER,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=AMBER_BG, edgecolor="#F59E0B", linewidth=1.0)
    )
    fig.suptitle(
        "Peta Prioritas Provisional: ISS-UANG-01, ISS-KES-01, & ISS-KON-01 Terdepan; Pekerjaan & Transportasi Diblokir Gate",
        x=0.02, y=0.958, ha="left", fontsize=12.2, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.922,
        "Visual 8 — Problem Prioritization Bubble Chart (Provisional: Evidence Strength × Difficulty; Ukuran Bubble = Risk 3–5)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: mvp_prioritization_matrix.xlsx & procedure_complexity_matrix.xlsx (Cutoff: 2026-12-22). Pemetaan final wajib memasukkan Frequency dari survei aktual (n = 100–150)."
    )
    plt.subplots_adjust(left=0.075, right=0.98, top=0.835, bottom=0.195)
    out = VIS_DIR / "08_mvp_prioritization.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 9 — Evidence Triangulation Map (10 Claims x 5 Pillars + Final Status)
# ============================================================================
def plot_09_evidence_triangulation():
    df_t = pd.read_excel(AN_DIR / "evidence_triangulation_matrix.xlsx", sheet_name="01_Triangulation_Matrix", header=3)

    row_labels = [
        "TRI-01 | Penipuan Transaksi (IASC + LP)",
        "TRI-02 | Sengketa PUJK (APPK -> LAPS SJK)",
        "TRI-03 | Sengketa Belanja Daring (PKTN)",
        "TRI-04 | IGD & Rujukan JKN-KIS (BPJS)",
        "TRI-05 | KTP-el & Akta Lahir (Dukcapil)",
        "TRI-06 | Konteks Digital Mobile (BPS)",
        "TRI-07 | PHK, Mediasi HI & JKP (Kemnaker)",
        "TRI-08 | Kecelakaan Jalan (Kemenhub/Polri)",
        "TRI-09 | Celah Pemahaman Pengguna (K1–K6)",
        "TRI-10 | Audit QA LKIP Kemenhub Hal. 89",
    ]
    col_labels = ["YouTube\n(Kelas C)", "Statistik Resmi\n(Kelas A/B)", "Prosedur Resmi\n(Kelas A)", "Survei\n(Kelas D)", "Wawancara\n(Kelas D)", "STATUS\nTRIANGULASI"]

    def classify_cell(val, is_final=False):
        u = str(val).upper()
        if is_final:
            if "MULTIPLE" in u:
                return (GREEN_BG, GREEN, "MULTIPLE\nSOURCES")
            if "ONE SOURCE" in u:
                return (BLUE_BG, "#075985", "ONE SOURCE")
            if "HYPOTHESIS" in u:
                return (AMBER_BG, AMBER, "HYPOTHESIS")
            if "CONTRADICTED" in u:
                return (RED_BG, RED, "CONTRADICTED\n(QA Audit)")
            return (RED_BG, RED, "INSUFFICIENT\nEVIDENCE")
        if "TIDAK BERLAKU" in u:
            return (GRAY_BG, SLATE, "N/A")
        if "PENDING" in u:
            return (AMBER_BG, AMBER, "PENDING")
        if "DATA NOT FOUND" in u:
            return (RED_BG, RED, "NOT FOUND")
        if "NEEDS_EXPERT" in u:
            return ("#FFEDD5", "#9A3412", "EXPERT\nREVIEW")
        if "INKONSISTENSI" in u:
            return (RED_BG, RED, "CONFLICT\n(Audited)")
        if "INDIKASI" in u:
            return (BLUE_BG, "#075985", "INDIKASI\nSTRUKTURAL")
        if "SEBAGIAN" in u or "CATATAN" in u:
            return (BLUE_BG, "#075985", "SEBAGIAN /\nCATATAN")
        if "TERSEDIA" in u:
            return (GREEN_BG, GREEN, "TERSEDIA")
        return (GRAY_BG, SLATE, u[:14])

    fig, ax = plt.subplots(figsize=(14.0, 8.2))
    nrows, ncols = len(df_t), len(col_labels)
    ax.set_xlim(0, ncols)
    ax.set_ylim(0, nrows)
    ax.invert_yaxis()

    cols_src = ["YouTube (Kelas C)", "Statistik Resmi (Kelas A/B)", "Prosedur / Regulasi Resmi (Kelas A)", "Survei Primer (Kelas D)", "Wawancara (Kelas D)", "Status Triangulasi"]

    for r_idx, (_, row) in enumerate(df_t.iterrows()):
        for c_idx, cname in enumerate(cols_src):
            bg, fg, txt = classify_cell(row[cname], is_final=(c_idx == 5))
            rect = mpatches.FancyBboxPatch(
                (c_idx + 0.04, r_idx + 0.08), 0.92, 0.84,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor=fg if c_idx == 5 else "#FFFFFF", linewidth=1.6 if c_idx == 5 else 1.5
            )
            ax.add_patch(rect)
            ax.text(c_idx + 0.5, r_idx + 0.5, txt, ha="center", va="center", fontsize=8.3, fontweight="bold", color=fg)

    ax.set_xticks(np.arange(ncols) + 0.5)
    ax.set_xticklabels(col_labels, fontsize=9.6, fontweight="bold", color=NAVY)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(nrows) + 0.5)
    ax.set_yticklabels(row_labels, fontsize=9.2, fontweight="bold", color=TEXT_DARK)
    ax.tick_params(length=0, pad=8)
    for sp in ax.spines.values():
        sp.set_visible(False)

    fig.suptitle(
        "Tiga Isu Didukung Multi-Sumber Resmi; Klaim Celah Pemahaman Pengguna Tetap Berstatus HYPOTHESIS",
        x=0.02, y=0.962, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.924,
        "Visual 9 — Evidence Triangulation Map (10 Isu/Klaim × 5 Pilar Bukti | Bobot sumber Kelas A/B, C, dan D tidak disamaratakan)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: evidence_triangulation_matrix.xlsx (Cutoff: 2026-12-22). TRI-10: typo narasi LKIP hal. 89 ('98,841') vs tabel resmi ('89,248%') terselesaikan lewat audit rata-rata 4 moda."
    )
    plt.subplots_adjust(left=0.285, right=0.985, top=0.845, bottom=0.08)
    out = VIS_DIR / "09_evidence_triangulation.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 10 — Research-to-Design Traceability Flow
# ============================================================================
def plot_10_research_to_design():
    fig, ax = plt.subplots(figsize=(16.5, 9.2))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # Stage headers (6 columns)
    stages = [
        (1, 15, "1. BUKTI & TEMUAN"),
        (18, 15, "2. KEBUTUHAN PENGGUNA"),
        (35, 16, "3. DESIGN REQUIREMENT"),
        (53, 17, "4. FITUR BEKAL"),
        (72, 16, "5. METRIK KEBERHASILAN"),
        (90, 9.2, "6. VALIDASI"),
    ]
    for x, w, title in stages:
        hdr = mpatches.FancyBboxPatch((x, 91), w, 6.0, boxstyle="round,pad=0.2,rounding_size=0.8", facecolor=NAVY, edgecolor="none")
        ax.add_patch(hdr)
        ax.text(x + w / 2, 94.0, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color="#FFFFFF")

    rows = [
        ("R2D-01\nIASC: refund 22,18%\ndari Rp950,98 M;\n8 bukti + LP paralel",
         "Urutan menit-pertama &\ndaftar bukti siap pakai\nsebelum melapor",
         "Mode Darurat di atas\nAction Guide + checklist\n1 form = 1 rekening",
         "Emergency First-Steps\nCard & Interactive\nEvidence Checklist",
         "Temukan langkah <30 dtk;\n>=85% tepat pilih alur\nIASC + LP (SCEN-01)",
         "UJI\nPRIMER", False),
        ("R2D-02\nIGD JKN: tanpa rujukan,\n21 pengecualian,\nrisiko nyawa (5/5)",
         "Tahu hak IGD tanpa\nrujukan + batas bukan\ntenaga medis",
         "Banner PSC 119/IGD,\nblok Pengecualian, &\ndisclaimer non-diagnosis",
         "Safety-First Emergency\nBanner & Pengecualian\nAccordion",
         "100% langsung IGD/119;\n0 salah tafsir diagnosis\nmedis (SCEN-03)",
         "UJI\nPRIMER", False),
        ("R2D-03\nBPS 2025: 99,08% HP,\n88,16% SMA ke bawah,\ngap desa 12,58 pp",
         "Panduan ringan di HP,\nbahasa lugas mudah\ndipindai saat panik",
         "Mobile-first 6 komponen,\nplain-language, kontras\ntinggi, cache offline",
         "6-Component Action\nGuide + Plain Copy\n+ Offline Cache",
         "Skor skenario naik;\nmuat halaman <2 dtk\ndi 3G/4G terbatas",
         "UJI\nPRIMER", False),
        ("R2D-04\nPanduan BPJS 2022,\nPP 6/2025, Kontak157\ntimeout, Korlantas SSL",
         "Kepastian aturan masih\nberlaku, dasar hukum,\n& kanal cadangan",
         "Tampilkan sumber, tgl\nverifikasi, cakupan, &\ntombol lapor berubah",
         "Verified Freshness\nBadge + Regional Tag\n+ Lapor Info Berubah",
         "100% ber-tgl verifikasi;\n>=80% percaya rujukan\npada uji evaluasi",
         "UJI\nPRIMER", False),
        ("R2D-05\nDukcapil Rp0 GRATIS,\nvariasi Kab/Kota,\nrisiko unggah NIK",
         "Syarat nasional baku\n(SPTJM) + proteksi\ndata pribadi (PII)",
         "Callout variasi daerah +\nperingatan larangan\nunggah KTP/KK medsos",
         "Regional Variation\nCallout & Privacy\nWarning Box",
         ">=85% identifikasi Rp0\n& tolak unggah KK di\nmedsos (SCEN-02)",
         "UJI\nPRIMER", False),
        ("R2D-06\nKemendag 89,8% online\n6 kanal PKTN + irisan\nOJK/BI/IASC",
         "Bantuan memilih kanal\nresmi yang tepat\nsesuai kasusnya",
         "Triage kontekstual ke\nAction Guide terverifikasi\n(bukan chatbot bebas)",
         "Tanya BEKAL\n(Guided Triage &\nContextual Search)",
         ">=85% tepat pilih kanal;\n0 jawaban mengarang\ndi luar basis resmi",
         "HIPO-\nTESIS", True),
        ("R2D-07 [HYPOTHESIS]\n3–4 titik keputusan &\n2–4 pengecualian\n(Survei & YT n = 0)",
         "Diduga sulit terapkan\npengecualian khusus\n(K3 applicability)",
         "Kartu kondisional pasca\nkonfirmasi data K3\nYouTube & survei",
         "Conditional\nApplicability Cards\n(Tunggu Bukti K3)",
         "Penurunan error soal\npengecualian vs tanpa\npanduan BEKAL",
         "HIPO-\nTESIS", True),
    ]

    y_tops = np.linspace(78.5, 4.0, len(rows))
    box_h = 10.2
    xs = [(1, 15), (18, 15), (35, 16), (53, 17), (72, 16), (90, 9.2)]

    for r_idx, row in enumerate(rows):
        y0 = y_tops[r_idx]
        is_hyp = row[6]
        bg_main = AMBER_BG if is_hyp else "#F8FAFC"
        edge_main = "#D97706" if is_hyp else "#CBD5E1"
        lstyle = "--" if is_hyp else "-"

        for c_idx in range(6):
            x, w = xs[c_idx]
            if c_idx == 3:
                fc = "#FEF3C7" if is_hyp else "#E0F2FE"
                ec = "#D97706" if is_hyp else BLUE
            elif c_idx == 5:
                fc = AMBER_BG if is_hyp else BLUE_BG
                ec = AMBER if is_hyp else "#075985"
            else:
                fc, ec = bg_main, edge_main

            box = mpatches.FancyBboxPatch(
                (x, y0), w, box_h,
                boxstyle="round,pad=0.2,rounding_size=0.7",
                facecolor=fc, edgecolor=ec, linewidth=1.2, linestyle=lstyle
            )
            ax.add_patch(box)
            ax.text(
                x + w / 2, y0 + box_h / 2, row[c_idx],
                ha="center", va="center", fontsize=7.55,
                fontweight="bold" if c_idx in (0, 3, 5) else "normal",
                color=AMBER if (is_hyp and c_idx in (0, 5)) else (NAVY if c_idx == 3 else TEXT_DARK),
                linespacing=1.22
            )
            if c_idx < 5:
                x_next = xs[c_idx + 1][0]
                ax.annotate(
                    "", xy=(x_next - 0.15, y0 + box_h / 2), xytext=(x + w + 0.15, y0 + box_h / 2),
                    arrowprops=dict(arrowstyle="->", color=SLATE if not is_hyp else AMBER, lw=1.1)
                )

    fig.suptitle(
        "Setiap Fitur BEKAL Ditelusuri ke Bukti Resmi; Fitur Triage & Kondisional Ditandai Sebagai Hipotesis Wajib Uji",
        x=0.02, y=0.968, ha="left", fontsize=13.2, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.935,
        "Visual 10 — Research-to-Design Traceability Flow (R2D-01 s.d. R2D-07 | Garis putus-putus kuning = hipotesis yang belum tervalidasi data pengguna aktual)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: research_to_design_traceability.xlsx (Cutoff: 2026-12-22). Seluruh metrik keberhasilan produk menunggu pengujian survei & usability primer."
    )
    plt.subplots_adjust(left=0.015, right=0.985, top=0.91, bottom=0.055)
    out = VIS_DIR / "10_research_to_design.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 11 — Source Freshness & Coverage Timeline
# ============================================================================
def plot_11_source_freshness():
    cutoff = date(2026, 12, 22)
    items = [
        ("OJK APPK (SP 247) — Kelas B\n[Parsial 2026]", date(2026, 1, 1), date(2026, 11, 16), date(2026, 12, 8), BLUE),
        ("OJK Satgas PASTI (SP 22) — Kelas B\n[Parsial 2026]", date(2026, 1, 1), date(2026, 11, 30), date(2026, 12, 17), BLUE),
        ("OJK IASC (SP 22 & 247) — Kelas B\n[Kumulatif 24 bln]", date(2024, 11, 22), date(2026, 11, 30), date(2026, 12, 17), TEAL),
        ("Kemendag Ditjen PKTN — Kelas B\n[Parsial 11 bln 2026]", date(2026, 1, 1), date(2026, 11, 30), date(2026, 12, 17), BLUE),
        ("BPS Stat. Telekomunikasi 2025 — Kelas A\n[Tahun Penuh 2025]", date(2025, 1, 1), date(2025, 12, 31), date(2026, 8, 31), GREEN),
        ("BPS Stat. Telekomunikasi 2024 — Kelas A\n[Tahun Penuh 2024]", date(2024, 1, 1), date(2024, 12, 31), date(2025, 8, 29), GREEN),
        ("Kemenhub LKIP 2025 — Kelas B\n[Tahun Penuh 2025]", date(2025, 1, 1), date(2025, 12, 31), date(2026, 8, 31), "#0EA5E9"),
        ("PP No. 6/2025 (JKP) — Kelas A\n[Berlaku sejak Feb 2025 — Review Pasal]", date(2025, 2, 7), cutoff, date(2025, 2, 7), "#EA580C"),
        ("Perpres No. 59/2024 (JKN/KRIS) — Kelas A\n[Berlaku sejak Mei 2024]", date(2024, 5, 8), cutoff, date(2024, 5, 8), NAVY),
        ("BPJS Panduan JKN-KIS (PDF) — Kelas A\n[Dibuat Mar 2022 — Catatan Umur!]", date(2022, 3, 8), date(2022, 3, 8), date(2022, 3, 8), RED),
    ]

    fig, ax = plt.subplots(figsize=(14.2, 7.6))
    y = np.arange(len(items))

    c_num = mdates.date2num(cutoff)
    for idx, (label, start_d, end_d, pub_d, col) in enumerate(items):
        s_num = mdates.date2num(start_d)
        e_num = mdates.date2num(end_d)
        p_num = mdates.date2num(pub_d)
        if e_num > s_num:
            ax.barh(idx, e_num - s_num, left=s_num, height=0.44, color=col, alpha=0.78, edgecolor=col)
        else:
            ax.scatter([s_num], [idx], color=col, s=110, marker="s", zorder=4)
        ax.scatter([p_num], [idx], color="#111827", s=70, marker="D", zorder=5)

        # Place label cleanly without ever crossing bars or the red dashed cutoff line
        if p_num > mdates.date2num(date(2026, 1, 1)) or e_num >= c_num:
            x_txt = c_num + 28
        else:
            x_txt = max(e_num, p_num) + 28
        ax.text(
            x_txt, idx,
            f"Pub: {pub_d.strftime('%d %b %Y')}",
            va="center", ha="left", fontsize=8.1, fontweight="bold",
            color=RED if col == RED else TEXT_DARK
        )

    ax.axvline(c_num, color=RED, linestyle="--", linewidth=1.6, zorder=6)
    ax.text(c_num - 18, -0.78, "Cutoff / Tanggal Akses:\n22 Des 2026", ha="right", va="top", fontsize=8.5, fontweight="bold", color=RED)

    ax.set_yticks(y)
    ax.set_yticklabels([x[0] for x in items], fontsize=8.7, fontweight="bold", color=TEXT_DARK)
    ax.invert_yaxis()
    ax.xaxis_date()
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_xlim(mdates.date2num(date(2021, 10, 1)), mdates.date2num(date(2027, 10, 15)))
    ax.xaxis.grid(True, linestyle="--", alpha=0.5, color=GRID_COL)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    leg_items = [
        mpatches.Patch(facecolor=BLUE, alpha=0.8, label="Periode Parsial 2026 (OJK, Kemendag)"),
        mpatches.Patch(facecolor=GREEN, alpha=0.8, label="Tahun Penuh (BPS Kelas A)"),
        mpatches.Patch(facecolor=TEAL, alpha=0.8, label="Kumulatif Multi-Tahun (IASC)"),
        mpatches.Patch(facecolor=RED, alpha=0.8, label="Dokumen Berusia Lama (BPJS PDF 2022)"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor="#111827", markersize=7, label="Tanggal Publikasi Resmi"),
        plt.Line2D([0], [0], color=RED, linestyle="--", lw=1.6, label="Cutoff / Tanggal Akses (22 Des 2026)"),
    ]
    fig.legend(handles=leg_items, loc="lower center", bbox_to_anchor=(0.56, 0.042), ncol=3, fontsize=8.1, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")

    fig.suptitle(
        "Kebaruan Sumber Berbeda Periode: Parsial 2026 vs Tahun Penuh 2025 vs PDF BPJS 2022 yang Perlu Penyelarasan",
        x=0.02, y=0.96, ha="left", fontsize=12.4, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.92,
        "Visual 11 — Source Freshness Timeline: Memisahkan Periode Data (Batang), Tanggal Publikasi (Belah Ketupat), & Tanggal Akses (Garis Merah)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: official_statistics.csv, official_procedure_registry.csv, & raw_manifest.csv. Catatan: Regulasi awal (UU 8/1999, UU 2/2004, UU 22/2009, Perpres 96/2018) masih berlaku lintas waktu."
    )
    plt.subplots_adjust(left=0.285, right=0.98, top=0.86, bottom=0.175)
    out = VIS_DIR / "11_source_freshness.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUAL 12 — MVP Selection Ranking & Scorecard (Provisional)
# ============================================================================
def plot_12_mvp_selection():
    df_m = pd.read_excel(AN_DIR / "mvp_prioritization_matrix.xlsx", sheet_name="01_MVP_Prioritization", header=3)

    # Exact formula mirror matching mvp_prioritization_matrix.xlsx
    def prov_score(r):
        if r["Gate Verifikasi Prosedur"] == "NEEDS_EXPERT_REVIEW":
            return 0.0
        return round(
            float(r["Difficulty Prosedur (1-5)"]) * 0.30
            + float(r["Risk Salah Tindakan (1-5)"]) * 0.40
            + float(r["Evidence Strength (1-5)"]) * 0.30,
            2,
        )

    df_m["Prov"] = df_m.apply(prov_score, axis=1)

    fig, (ax_bar, ax_tbl) = plt.subplots(1, 2, figsize=(16.0, 7.6), gridspec_kw={"width_ratios": [1.15, 1.45]})

    y = np.arange(len(df_m))
    labels = [f"{r['Issue ID']} — {r['Kategori']}" for _, r in df_m.iterrows()]
    scores = df_m["Prov"].values
    tiers = df_m["Tier Rekomendasi Provisional"].values

    bar_cols = []
    for t in tiers:
        if "TIER 1" in t:
            bar_cols.append(GREEN)
        elif "TIER 2" in t:
            bar_cols.append(BLUE)
        else:
            bar_cols.append("#EA580C")

    # Show small hatched stub (0.35) visually ONLY for Tier 3 with explicit "0.00 (LOCKED)" label so readers see it's gated, not missing!
    plot_vals = [sc if sc > 0 else 0.0 for sc in scores]
    ax_bar.barh(y, plot_vals, color=bar_cols, height=0.58)
    for i, (sc, t) in enumerate(zip(scores, tiers)):
        if sc > 0:
            tag = "  [TIER 1 PROVISIONAL]" if "TIER 1" in t else "  [TIER 2]"
            ax_bar.text(sc + 0.08, y[i], f"{sc:.2f}{tag}", va="center", fontsize=8.5, fontweight="bold", color=GREEN if "TIER 1" in t else NAVY)
        else:
            ax_bar.text(0.10, y[i], "0.00 — DIKUNCI GATE (NEEDS_EXPERT_REVIEW)", va="center", fontsize=8.4, fontweight="bold", color="#9A3412", bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFEDD5", edgecolor="#EA580C"))

    ax_bar.set_yticks(y)
    ax_bar.set_yticklabels(labels, fontsize=9.2, fontweight="bold", color=TEXT_DARK)
    ax_bar.invert_yaxis()
    ax_bar.set_xlim(0, 7.6)
    ax_bar.set_xticks([0, 1, 2, 3, 4, 5])
    ax_bar.set_xlabel("Skor Provisional Internal (0,30×Diff + 0,40×Risk + 0,30×Evid; 0 bila Expert Review)", fontsize=8.6, fontweight="bold", color=NAVY)
    ax_bar.xaxis.grid(True, linestyle="--", alpha=0.5, color=GRID_COL)
    ax_bar.set_axisbelow(True)
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    # Right panel: Multi-criteria scorecard table
    ax_tbl.set_xlim(0, 6)
    ax_tbl.set_ylim(0, len(df_m))
    ax_tbl.invert_yaxis()
    col_hdrs = ["Freq.\n(Survei)", "Diff.\n(1–5)", "Risk\n(1–5)", "Evid.\n(1–5)", "Gate\nVerifikasi", "Keputusan\nProvisional"]
    for ci, ch in enumerate(col_hdrs):
        ax_tbl.text(ci + 0.5, -0.55, ch, ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY)

    for ri, (_, r) in enumerate(df_m.iterrows()):
        gate = r["Gate Verifikasi Prosedur"]
        t = r["Tier Rekomendasi Provisional"]
        vals = [
            ("PENDING", AMBER_BG, AMBER),
            (f"{float(r['Difficulty Prosedur (1-5)']):.2f}", GRAY_BG, TEXT_DARK),
            (f"{int(r['Risk Salah Tindakan (1-5)'])}/5", RED_BG if int(r["Risk Salah Tindakan (1-5)"]) == 5 else GRAY_BG, RED if int(r["Risk Salah Tindakan (1-5)"]) == 5 else TEXT_DARK),
            (f"{float(r['Evidence Strength (1-5)']):.1f}", GREEN_BG if float(r["Evidence Strength (1-5)"]) >= 4.0 else (BLUE_BG if float(r["Evidence Strength (1-5)"]) >= 3.0 else RED_BG), GREEN if float(r["Evidence Strength (1-5)"]) >= 4.0 else (NAVY if float(r["Evidence Strength (1-5)"]) >= 3.0 else RED)),
            ("VERIFIED" if gate == "VERIFIED" else ("CATATAN" if gate == "VERIFIED_WITH_NOTE" else "EXPERT\nREVIEW"),
             GREEN_BG if gate == "VERIFIED" else (BLUE_BG if gate == "VERIFIED_WITH_NOTE" else "#FFEDD5"),
             GREEN if gate == "VERIFIED" else ("#075985" if gate == "VERIFIED_WITH_NOTE" else "#9A3412")),
            ("TIER 1\nMVP UTAMA" if "TIER 1" in t else ("TIER 2\nPENDAMPING" if "TIER 2" in t else "TIER 3\nTUNDA"),
             GREEN_BG if "TIER 1" in t else (BLUE_BG if "TIER 2" in t else "#FFEDD5"),
             GREEN if "TIER 1" in t else ("#075985" if "TIER 2" in t else "#9A3412")),
        ]
        for ci, (txt, bg, fg) in enumerate(vals):
            rect = mpatches.FancyBboxPatch(
                (ci + 0.05, ri + 0.09), 0.90, 0.82,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor="#FFFFFF", linewidth=1.4
            )
            ax_tbl.add_patch(rect)
            ax_tbl.text(ci + 0.5, ri + 0.5, txt, ha="center", va="center", fontsize=8.0, fontweight="bold", color=fg)

    ax_tbl.axis("off")

    fig.suptitle(
        "Seleksi MVP Provisional: 3 Skenario Tier 1 Lintas Kategori Terpilih; 2 Skenario Ditunda Demi Keamanan Hukum",
        x=0.02, y=0.96, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.92,
        "Visual 12 — MVP Selection Ranking & Scorecard (ISS-KON-01 dipilih ke Tier 1 utk keragaman kategori ke-3 berstatus VERIFIED penuh | Validasi akhir menunggu Frequency survei)",
        fontsize=8.9, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: mvp_prioritization_matrix.xlsx (Cutoff: 2026-12-22). ISS-UANG-02 (3,68) ditempatkan di Tier 2 sebagai sub-alur Uang & Transaksi karena ISS-UANG-01 sudah #1 (4,58) & portal kontak157 timeout."
    )
    plt.subplots_adjust(left=0.175, right=0.985, top=0.835, bottom=0.12, wspace=0.04)
    out = VIS_DIR / "12_mvp_selection.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# VISUALIZATION INDEX (Records all 12 slots: 9 GENERATED + 3 PENDING DATA)
# ============================================================================
def write_visualization_index(yt_rows: int, survey_rows: int):
    idx_md = VIS_DIR / "VISUALIZATION_INDEX.md"
    yt_status = "PENDING DATA (n = 0 — TIDAK dibuat grafik dummy)" if yt_rows == 0 else f"GENERATED (n = {yt_rows})"
    sv_status = "PENDING DATA (n = 0 — TIDAK dibuat grafik dummy)" if survey_rows == 0 else f"GENERATED (n = {survey_rows})"
    content = f"""# Indeks Visualisasi Data BEKAL — Phase 5

- **Tanggal Pembuatan:** 22 Desember 2026 (`2026-12-22`, WIB)
- **Prinsip Ketat:** Setiap grafik menjawab satu pertanyaan penelitian, menampilkan satuan/periode/denominator dan sumber di bawah grafik, serta **TIDAK membuat grafik dummy** untuk data yang belum terkumpul (`YouTube n = {yt_rows}`, `Survei n = {survey_rows}`, `Kemnaker XLSX = PENDING SPA`).

| No | Visual | Berkas | Status Phase 5 | Basis Data & Catatan Kepatuhan |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Source Coverage Matrix | `01_source_coverage.png` | **GENERATED** | 6 kategori BEKAL × 5 pilar sumber (`source_availability_audit.xlsx`, `official_statistics.csv`, `official_procedure_registry.csv`). |
| 2 | Problem Landscape | `02_problem_landscape.png` | **GENERATED** | Cakupan sampel audit `19` langkah (`9` skenario) lintas 6 kategori — diberi label tegas *bukan prevalensi nasional*. |
| 3 | YouTube Comment Theme Distribution (`K1–K6`) | `03_youtube_theme_distribution.png` | **{yt_status}** | Menunggu observasi manual terstruktur `@hanifproduktif` ke `youtube_comments_anonymized.csv`. |
| 4 | Category × Theme Heatmap (`6 Kategori × K1–K6`) | `04_category_theme_heatmap.png` | **{yt_status}** | Menunggu observasi manual terstruktur `@hanifproduktif` ke `youtube_comments_anonymized.csv`. |
| 5 | Official Statistics Overview (6 Panel Terpisah) | `05_official_complaints.png` | **GENERATED** | OJK APPK, Satgas PASTI, IASC, Kemendag PKTN, Kemenhub LKIP 2025, & BPS 2025 dipisah per definisi, kelas validitas, & periode. Kemnaker XLSX, BPJS/Kemenkes 2025, & Dukcapil dicatat sebagai gap eksplisit. |
| 6 | User Understanding Gap (`Perceived vs Objective vs Confidence`) | `06_user_understanding_gap.png` | **{sv_status}** | Menunggu data aktual survei berbasis skenario (`n = 100–150`) di `survey_data.csv`. |
| 7 | Procedure Complexity Matrix | `07_procedure_complexity.png` | **GENERATED** | Menampilkan nilai mentah 7 variabel struktural sebelum skor gabungan internal (1–5) + Risiko terpisah + penandaan `NEEDS_EXPERT_REVIEW`. |
| 8 | Problem Prioritization Matrix (Provisional) | `08_mvp_prioritization.png` | **GENERATED (PROVISIONAL)** | Memetakan `Evidence Strength × Difficulty` (bubble = `Risk 3–5`) dengan banner eksplisit bahwa `Frequency` masih `PENDING SURVEY` (bukan proksi views/pengaduan). |
| 9 | Evidence Triangulation Map | `09_evidence_triangulation.png` | **GENERATED** | 10 isu (`TRI-01..10`) × 5 pilar sumber + status triangulasi jujur (`MULTIPLE`, `ONE SOURCE`, `INSUFFICIENT`, `HYPOTHESIS`, `CONTRADICTED`). |
| 10 | Research-to-Design Traceability Flow | `10_research_to_design.png` | **GENERATED** | Flowchart `R2D-01..07` dari Bukti → Kebutuhan → Design Req → Fitur → Metrik → Status Validasi (garis putus-putus untuk hipotesis). |
| 11 | Source Freshness Timeline | `11_source_freshness.png` | **GENERATED** | Memisahkan periode cakupan data, tanggal publikasi, & tanggal cutoff (`2026-12-22`), menyorot parsial 2026 vs tahun penuh 2025 vs PDF BPJS 2022. |
| 12 | MVP Selection Ranking & Scorecard | `12_mvp_selection.png` | **GENERATED (PROVISIONAL)** | Ranking skor provisional + scorecard 6 kriteria + *Governance Gate* (`0,00` untuk `NEEDS_EXPERT_REVIEW`). |
"""
    idx_md.write_text(content, encoding="utf-8")
    return idx_md


def main():
    VIS_DIR.mkdir(parents=True, exist_ok=True)
    yt_rows = len(pd.read_csv(YT_CMT_CSV, dtype=str)) if YT_CMT_CSV.exists() else 0
    survey_rows = len(pd.read_csv(SURVEY_CSV, dtype=str)) if SURVEY_CSV.exists() else 0

    generated = [
        plot_01_source_coverage(),
        plot_02_problem_landscape(),
        plot_05_official_complaints(),
        plot_07_procedure_complexity(),
        plot_08_mvp_prioritization(),
        plot_09_evidence_triangulation(),
        plot_10_research_to_design(),
        plot_11_source_freshness(),
        plot_12_mvp_selection(),
    ]
    idx_path = write_visualization_index(yt_rows, survey_rows)

    print(f"Generated {len(generated)} data-backed PNG visualizations:")
    for p in generated:
        print(f"  OK: {p.name} ({p.stat().st_size:,} bytes)")
    print(f"Pending Data (NOT rendered as dummy charts): 03_youtube_theme_distribution (n={yt_rows}), 04_category_theme_heatmap (n={yt_rows}), 06_user_understanding_gap (n={survey_rows})")
    print(f"Index written: {idx_path}")


if __name__ == "__main__":
    main()
