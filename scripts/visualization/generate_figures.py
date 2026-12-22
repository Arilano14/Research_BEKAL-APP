"""
BEKAL Research — Final Publication Figure Generator
----------------------------------------------------
Generates 7 clean, consistent, publication-grade PNG charts under assets/figures/
strictly from verified processed datasets and audited analytical matrices.

README Embedded Figures (5 — KEEP_AND_EMBED):
  1. assets/figures/problem-landscape.png
  2. assets/figures/official-evidence-overview.png
  3. assets/figures/procedure-complexity.png
  4. assets/figures/evidence-triangulation.png
  5. assets/figures/mvp-prioritization.png

Report Supporting Figures (2 — KEEP_IN_REPORT):
  6. assets/figures/research-to-design.png
  7. assets/figures/source-freshness.png

Usage (from repository root):
    python scripts/visualization/generate_figures.py
"""

import argparse
from datetime import date
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_PROC = REPO_ROOT / "data" / "processed"
DATA_AN = REPO_ROOT / "data" / "analysis"
FIG_DIR = REPO_ROOT / "assets" / "figures"

STATS_CSV = DATA_PROC / "official_statistics.csv"
PROC_CSV = DATA_PROC / "official_procedure_registry.csv"

NAVY = "#1B365D"
BLUE = "#0284C7"
TEAL = "#0D9488"
GREEN = "#15803D"
GREEN_BG = "#DCFCE7"
BLUE_BG = "#E0F2FE"
AMBER = "#B45309"
AMBER_BG = "#FEF3C7"
ORANGE = "#9A3412"
ORANGE_BG = "#FFEDD5"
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
    "savefig.dpi": 220,
    "savefig.facecolor": "#FFFFFF",
})


def load_stats_map():
    df = pd.read_csv(STATS_CSV, dtype=str).fillna("")
    ver = df[df["verification_status"].str.startswith("VERIFIED")].copy()
    ver["num"] = ver["value"].astype(float)
    return dict(zip(ver["stat_id"], ver["num"]))


def add_footer(fig, text, y=0.014):
    fig.text(0.02, y, text, fontsize=7.9, color=SLATE, style="italic", va="bottom", ha="left")


# ============================================================================
# FIGURE 1 — Problem Landscape & Evidence Coverage (KEEP_AND_EMBED)
# ============================================================================
def plot_problem_landscape():
    df_p = pd.read_csv(PROC_CSV, dtype=str).fillna("")
    cats = [
        "Uang & Transaksi",
        "Konsumen & Jasa",
        "Kesehatan",
        "Administrasi",
        "Pekerjaan",
        "Transportasi",
    ]
    pillars = ["Statistik\nResmi (A/B)", "Prosedur\nResmi (A)", "YouTube\n(Kelas C)", "Riset Primer\n(Kelas D)"]

    # Matrix cells: (label, bg, fg)
    cov_cells = [
        [("TERSEDIA\nOJK (Parsial 26)", GREEN_BG, GREEN), ("TERSEDIA\nIASC & POJK", GREEN_BG, GREEN), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
        [("TERSEDIA\nKemendag (26)", GREEN_BG, GREEN), ("TERSEDIA\n6 Kanal PKTN", GREEN_BG, GREEN), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
        [("PENDING SPA\nBPJS/Kemenkes", AMBER_BG, AMBER), ("CATATAN\nPDF 2022/PP 59", BLUE_BG, "#075985"), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
        [("NOT FOUND\nDukcapil 25–26", RED_BG, RED), ("TERSEDIA\n4 Prosedur", GREEN_BG, GREEN), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
        [("PENDING SPA\nXLSX Kemnaker", AMBER_BG, AMBER), ("EXPERT REVIEW\n2 Langkah", ORANGE_BG, ORANGE), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
        [("SEBAGIAN\nLKIP 2025", BLUE_BG, "#075985"), ("EXPERT REVIEW\n1 Langkah", ORANGE_BG, ORANGE), ("PENDING\n(n = 0)", AMBER_BG, AMBER), ("PENDING\n(n = 0)", AMBER_BG, AMBER)],
    ]

    ver_c, note_c, exp_c, sc_c = [], [], [], []
    for cat in cats:
        sub = df_p[df_p["category"] == cat]
        ver_c.append(int((sub["verification_status"] == "VERIFIED").sum()))
        note_c.append(int((sub["verification_status"] == "VERIFIED_WITH_NOTE").sum()))
        exp_c.append(int((sub["verification_status"] == "NEEDS_EXPERT_REVIEW").sum()))
        sc_c.append(int(sub["issue_id"].nunique()))

    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(14.8, 6.8), gridspec_kw={"width_ratios": [1.35, 1.05]})

    # Left: Coverage Matrix
    ax_l.set_xlim(0, 4)
    ax_l.set_ylim(0, len(cats))
    ax_l.invert_yaxis()
    for r in range(len(cats)):
        for c in range(4):
            txt, bg, fg = cov_cells[r][c]
            rect = mpatches.FancyBboxPatch(
                (c + 0.05, r + 0.09), 0.90, 0.82,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor="#FFFFFF", linewidth=1.6
            )
            ax_l.add_patch(rect)
            ax_l.text(c + 0.5, r + 0.5, txt, ha="center", va="center", fontsize=8.1, fontweight="bold", color=fg, linespacing=1.22)
    ax_l.set_xticks(np.arange(4) + 0.5)
    ax_l.set_xticklabels(pillars, fontsize=9.0, fontweight="bold", color=NAVY)
    ax_l.xaxis.tick_top()
    ax_l.set_yticks(np.arange(len(cats)) + 0.5)
    ax_l.set_yticklabels(cats, fontsize=10.0, fontweight="bold", color=TEXT_DARK)
    ax_l.tick_params(length=0, pad=7)
    for sp in ax_l.spines.values():
        sp.set_visible(False)
    ax_l.set_xlabel("A. Cakupan Ketersediaan Bukti per Pilar Sumber", fontsize=9.3, fontweight="bold", color=NAVY, labelpad=10)

    # Right: Audited steps breakdown
    y = np.arange(len(cats)) + 0.5
    ax_r.barh(y, ver_c, color=GREEN, height=0.52, label="VERIFIED (11 langkah)")
    ax_r.barh(y, note_c, left=ver_c, color=BLUE, height=0.52, label="VERIFIED_WITH_NOTE (5 langkah)")
    l3 = np.array(ver_c) + np.array(note_c)
    ax_r.barh(y, exp_c, left=l3, color="#EA580C", hatch="//", edgecolor="#FFFFFF", height=0.52, label="NEEDS_EXPERT_REVIEW (3 langkah)")

    tots = l3 + np.array(exp_c)
    for i, tot in enumerate(tots):
        ax_r.text(
            tot + 0.14, y[i],
            f"{tot} langkah ({sc_c[i]} skenario)",
            va="center", ha="left", fontsize=8.9, fontweight="bold",
            color=ORANGE if exp_c[i] > 0 else TEXT_DARK
        )

    ax_r.set_ylim(len(cats), 0)
    ax_r.set_yticks(y)
    ax_r.set_yticklabels([])
    ax_r.set_xlim(0, 8.2)
    ax_r.set_xticks([0, 1, 2, 3, 4, 5])
    ax_r.set_xlabel("B. Langkah Prosedur Teraudit (n = 19 langkah, 9 skenario — BUKAN Prevalensi)", fontsize=8.8, fontweight="bold", color=NAVY, labelpad=10)
    ax_r.xaxis.grid(True, linestyle="--", alpha=0.5, color=GRID_COL)
    ax_r.set_axisbelow(True)
    ax_r.spines["top"].set_visible(False)
    ax_r.spines["right"].set_visible(False)
    ax_r.legend(loc="lower right", fontsize=8.2, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")

    fig.suptitle(
        "Cakupan Bukti Resmi Kuat di Uang & Transaksi serta Konsumen & Jasa; Data Primer & YouTube Masih Pending",
        x=0.02, y=0.958, ha="left", fontsize=12.6, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.916,
        "Lanskap Masalah & Ketersediaan Bukti pada 6 Kategori BEKAL (Cutoff: 22 Desember 2026 | Konteks Digital BPS Kelas A berlaku lintas kategori)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: data/source_register.csv, data/processed/official_statistics.csv, & official_procedure_registry.csv. Jumlah langkah audit bukan ukuran prevalensi nasional."
    )
    plt.subplots_adjust(left=0.145, right=0.985, top=0.815, bottom=0.14, wspace=0.07)
    out = FIG_DIR / "problem-landscape.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 2 — Official Statistics Overview (6 Separated Panels — KEEP_AND_EMBED)
# ============================================================================
def plot_official_overview():
    m = load_stats_map()
    fig, axes = plt.subplots(2, 3, figsize=(16.2, 9.6))
    ax1, ax2, ax3, ax4, ax5, ax6 = axes.flatten()

    # Panel A: OJK APPK
    appk_lbls = ["Fintech", "Perbankan", "Pembiayaan", "Asuransi", "PM & IKNB"]
    appk_vals = [m["STAT-OJK-003"], m["STAT-OJK-004"], m["STAT-OJK-005"], m["STAT-OJK-006"], m["STAT-OJK-007"]]
    appk_tot = m["STAT-OJK-002"]
    y1 = np.arange(len(appk_lbls))
    ax1.barh(y1, [v / 1000 for v in appk_vals], color=[NAVY, BLUE, "#38BDF8", "#94A3B8", "#CBD5E1"], height=0.58)
    ax1.set_yticks(y1)
    ax1.set_yticklabels(appk_lbls, fontsize=9.0, fontweight="bold")
    ax1.invert_yaxis()
    ax1.set_xlim(0, 74)
    for i, v in enumerate(appk_vals):
        ax1.text(v / 1000 + 1.1, y1[i], f"{int(v):,} ({v/appk_tot*100:.1f}%)", va="center", fontsize=8.2, fontweight="bold", color=TEXT_DARK)
    ax1.set_title("A. OJK APPK — Pengaduan PUJK Berizin\n(1 Jan–16 Nov 2026 Parsial | n = 110.345)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax1.set_xlabel("Ribuan Pengaduan (Kelas B — OJK SP 247)", fontsize=8.1, color=SLATE)
    ax1.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: OJK Satgas PASTI
    sp_lbls = ["Pinjol Ilegal", "Investasi Ilegal", "Gadai Ilegal"]
    sp_vals = [m["STAT-OJK-013"], m["STAT-OJK-014"], m["STAT-OJK-015"]]
    sp_tot = m["STAT-OJK-012"]
    y2 = np.arange(len(sp_lbls))
    ax2.barh(y2, [v / 1000 for v in sp_vals], color=[RED, "#F97316", "#FBBF24"], height=0.50)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(sp_lbls, fontsize=9.0, fontweight="bold")
    ax2.invert_yaxis()
    ax2.set_xlim(0, 64)
    for i, v in enumerate(sp_vals):
        ax2.text(v / 1000 + 0.9, y2[i], f"{int(v):,} ({v/sp_tot*100:.1f}%)", va="center", fontsize=8.2, fontweight="bold", color=TEXT_DARK)
    ax2.set_title("B. Satgas PASTI — Pengaduan Entitas Ilegal\n(1 Jan–30 Nov 2026 Parsial | n = 48.047)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax2.set_xlabel("Ribuan Pengaduan (Terpisah dari APPK)", fontsize=8.1, color=SLATE)
    ax2.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Panel C: IASC (STRICT audited denominator wording!)
    iasc_lbls = ["Dana Diblokir\n(Rp Miliar)", "Dana Dikembalikan\n(Rp Miliar)"]
    iasc_vals = [m["STAT-OJK-025"], m["STAT-OJK-026"]]
    y3 = np.arange(2)
    ax3.barh(y3, iasc_vals, color=[BLUE, GREEN], height=0.40)
    ax3.set_yticks(y3)
    ax3.set_yticklabels(iasc_lbls, fontsize=8.8, fontweight="bold")
    ax3.set_ylim(2.05, -0.55)
    ax3.set_xlim(0, 1680)
    ax3.text(iasc_vals[0] + 24, 0, f"Rp{iasc_vals[0]:.2f} M\n(792.397 rek.)", va="center", fontsize=8.0, fontweight="bold", color=TEXT_DARK)
    ax3.text(iasc_vals[1] + 24, 1, f"Rp{iasc_vals[1]:.2f} M\n(22,18% dr diblokir*)", va="center", fontsize=8.0, fontweight="bold", color=GREEN)
    ax3.text(
        0.02, 0.04,
        "780.706 laporan | 1.583.947 rek. (~2,03 rek./laporan).\n*Rasio thd dana diblokir, BUKAN % total kerugian korban.",
        transform=ax3.transAxes, fontsize=7.4, color=SLATE,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GRAY_BG, edgecolor="#CBD5E1")
    )
    ax3.set_title("C. IASC — Dana Diblokir vs Dikembalikan\n(Kumulatif 22 Nov 2024–30 Nov 2026)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax3.set_xlabel("Rupiah Miliar (Kelas B — SP 22 & SP 247)", fontsize=8.1, color=SLATE)
    ax3.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax3.set_axisbelow(True)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)

    # Panel D: Kemendag PKTN
    kmd_online = m["STAT-KMD-002"]
    kmd_other = round(100.0 - kmd_online, 1)
    y4 = np.arange(2)
    ax4.barh(y4, [kmd_online, kmd_other], color=[TEAL, "#94A3B8"], height=0.40)
    ax4.set_yticks(y4)
    ax4.set_yticklabels(["Transaksi Daring\n(PMSE)", "Non-Daring /\nLainnya"], fontsize=8.8, fontweight="bold")
    ax4.set_ylim(2.05, -0.55)
    ax4.set_xlim(0, 118)
    ax4.text(kmd_online + 2, 0, f"{kmd_online:.1f}%", va="center", fontsize=9.3, fontweight="bold", color=TEAL)
    ax4.text(kmd_other + 2, 1, f"{kmd_other:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=SLATE)
    ax4.text(
        0.02, 0.04,
        "Total: 3.207 aduan konsumen (Jan–Nov 2026).\nRincian sub-sektor tidak dipublikasikan di siaran pers.",
        transform=ax4.transAxes, fontsize=7.5, color=SLATE,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GRAY_BG, edgecolor="#CBD5E1")
    )
    ax4.set_title("D. Kemendag PKTN — Pengaduan Konsumen\n(Jan–Nov 2026 Parsial | n = 3.207)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax4.set_xlabel("Proporsi (%) dari Pengaduan Masuk (Kelas B)", fontsize=8.1, color=SLATE)
    ax4.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax4.set_axisbelow(True)
    ax4.spines["top"].set_visible(False)
    ax4.spines["right"].set_visible(False)

    # Panel E: Kemenhub LKIP 2025
    hub_lbls = ["Udara", "Laut", "Perkeretaapian", "Nasional (Rata-rata)", "Jalan (Terendah)"]
    hub_vals = [m["STAT-HUB-005"], m["STAT-HUB-003"], m["STAT-HUB-006"], m["STAT-HUB-001"], m["STAT-HUB-002"]]
    y5 = np.arange(len(hub_lbls))
    ax5.barh(y5, hub_vals, color=[GREEN, GREEN, TEAL, BLUE, RED], height=0.54)
    ax5.axvline(97.925, color=NAVY, linestyle="--", linewidth=1.2)
    ax5.set_yticks(y5)
    ax5.set_yticklabels(hub_lbls, fontsize=8.6, fontweight="bold")
    ax5.invert_yaxis()
    ax5.set_xlim(0, 128)
    for i, v in enumerate(hub_vals):
        ax5.text(v + 1.8, y5[i], f"{v:.2f}%", va="center", fontsize=8.2, fontweight="bold", color=RED if i == 4 else TEXT_DARK)
    ax5.set_title("E. Kemenhub LKIP 2025 — Keselamatan per Moda\n(2025 Penuh | Garis Putus: Target Nas. 97,93%)", fontsize=9.3, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax5.set_xlabel("Realisasi (%) — Target Jalan 91,70%; Tdk dibanding 2020–24", fontsize=7.8, color=SLATE)
    ax5.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax5.set_axisbelow(True)
    ax5.spines["top"].set_visible(False)
    ax5.spines["right"].set_visible(False)

    # Panel F: BPS Susenas 2025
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
    ax6.set_xlim(0, 126)
    for i, v in enumerate(bps_vals):
        ax6.text(v + 1.8, y6[i], f"{v:.2f}%", va="center", fontsize=8.2, fontweight="bold", color=TEXT_DARK)
    ax6.set_title("F. BPS Susenas 2025 — Konteks Digital Nasional\n(Tahun Penuh 2025 | Kelas Validitas A)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    ax6.set_xlabel("Persentase (%) — Akses != Literasi Prosedur", fontsize=8.1, color=SLATE)
    ax6.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax6.set_axisbelow(True)
    ax6.spines["top"].set_visible(False)
    ax6.spines["right"].set_visible(False)

    fig.suptitle(
        "Pengaduan Resmi Terkonsentrasi di Transaksi Keuangan & Daring; Akses Digital RI 99,08% via Ponsel",
        x=0.02, y=0.974, ha="left", fontsize=13.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.942,
        "Ringkasan Statistik Resmi dalam 6 Panel Terpisah (Definisi, Satuan, Kelas Validitas, & Periode Tidak Digabung | Kemnaker, BPJS/Kemenkes 2025 = Pending SPA; Dukcapil = Not Found)",
        fontsize=8.7, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: OJK SP 247 (8 Des 2026) & SP 22 (17 Des 2026); Kemendag SP (17 Des 2026); Kemenhub LKIP 2025 (31 Agu 2026); BPS Statistik Telekomunikasi 2025 (31 Agu 2026). Diakses: 2026-12-22."
    )
    plt.subplots_adjust(left=0.105, right=0.985, top=0.885, bottom=0.09, wspace=0.50, hspace=0.46)
    out = FIG_DIR / "official-evidence-overview.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 3 — Procedure Complexity (Raw Structural Metrics + Risk — KEEP_AND_EMBED)
# ============================================================================
def plot_procedure_complexity():
    df_c = pd.read_excel(DATA_AN / "procedure_complexity_matrix.xlsx", sheet_name="01_Structural_Complexity", header=3)

    # Map regional variation text to 1-3 for heatmap tint only (display exact short label in cell!)
    reg_num_map = {
        "Seragam nasional": (1, "Seragam"),
        "Nasional + LP lokal": (2, "LP Lokal"),
        "Nasional + Unit Laka lokal": (2, "Lokal"),
        "Variasi Disnaker daerah": (3, "Daerah"),
        "Variasi kanal Kab/Kota": (3, "Kab/Kota"),
        "Kendala yurisdiksi OTA asing": (3, "Yurisdiksi"),
    }

    raw_specs = [
        ("Langkah Tercatat (n=19)", "Langkah\nTercatat", 3.0),
        ("Dokumen / Bukti", "Dokumen /\nBukti", 8.0),
        ("Instansi / Pihak", "Instansi /\nPihak", 4.0),
        ("Kanal Resmi", "Kanal\nResmi", 6.0),
        ("Variasi Wilayah", "Variasi\nWilayah", 3.0),
        ("Pengecualian", "Pengecu-\nalian", 4.0),
        ("Titik Keputusan", "Titik\nKeput.", 4.0),
    ]

    ylabels = [
        f"{r['Issue ID']} ({r['Kategori BEKAL']})" + ("  [EXPERT REVIEW]" if r["Status Gate"] == "NEEDS_EXPERT_REVIEW" else "")
        for _, r in df_c.iterrows()
    ]

    norm_mat = np.zeros((len(df_c), len(raw_specs)))
    cell_txts = []
    for i, (_, r) in enumerate(df_c.iterrows()):
        row_t = []
        for j, (col, _, mx) in enumerate(raw_specs):
            if col == "Variasi Wilayah":
                v_num, v_lbl = reg_num_map.get(str(r[col]), (2, str(r[col])[:8]))
                norm_mat[i, j] = v_num / mx
                row_t.append(v_lbl)
            else:
                v = float(r[col])
                norm_mat[i, j] = v / mx
                row_t.append(str(int(v)))
        cell_txts.append(row_t)

    fig, (ax_hm, ax_prof) = plt.subplots(1, 2, figsize=(15.4, 7.2), gridspec_kw={"width_ratios": [1.55, 1.05]})

    ax_hm.imshow(norm_mat, cmap="YlGnBu", vmin=0.15, vmax=1.08, aspect="auto")
    ax_hm.set_xticks(np.arange(len(raw_specs)))
    ax_hm.set_xticklabels([s[1] for s in raw_specs], fontsize=8.9, fontweight="bold", color=NAVY)
    ax_hm.xaxis.tick_top()
    ax_hm.set_yticks(np.arange(len(ylabels)))
    ax_hm.set_yticklabels(ylabels, fontsize=9.0, fontweight="bold", color=TEXT_DARK)
    ax_hm.tick_params(length=0, pad=6)

    for i in range(len(df_c)):
        if df_c.iloc[i]["Status Gate"] == "NEEDS_EXPERT_REVIEW":
            ax_hm.get_yticklabels()[i].set_color(ORANGE)
        for j in range(len(raw_specs)):
            txt_col = "#FFFFFF" if norm_mat[i, j] >= 0.72 else TEXT_DARK
            fsize = 8.4 if j == 4 else 10.0
            ax_hm.text(j, i, cell_txts[i][j], ha="center", va="center", fontsize=fsize, fontweight="bold", color=txt_col)
    for sp in ax_hm.spines.values():
        sp.set_visible(False)
    ax_hm.set_xlabel("Nilai Asli 7 Dimensi Struktural (Tanpa Skor Komposit Tak Terkalibrasi)", fontsize=9.0, fontweight="bold", color=NAVY, labelpad=10)

    # Right panel: Structured Qualitative Complexity Profile, Risk Profile, and Verification Gate
    ax_prof.set_xlim(0, 3)
    ax_prof.set_ylim(0, len(df_c))
    ax_prof.invert_yaxis()
    p_hdrs = ["Profil\nKompleksitas", "Profil Risiko\nSalah Tindakan", "Status Gate\nVerifikasi"]
    for ci, ch in enumerate(p_hdrs):
        ax_prof.text(ci + 0.5, -0.52, ch, ha="center", va="center", fontsize=8.9, fontweight="bold", color=NAVY)

    for i, (_, r) in enumerate(df_c.iterrows()):
        comp = str(r["Profil Kompleksitas"])
        risk = str(r["Profil Risiko"])
        gate = str(r["Status Gate"])

        c_bg, c_fg = (ORANGE_BG, ORANGE) if comp == "Belum Lengkap" else ((RED_BG, RED) if comp == "Tinggi" else (BLUE_BG, "#075985"))
        r_short = "KRITIS\n" + risk.split("(")[1].rstrip(")") if "Kritis" in risk else ("TINGGI\n" + risk.split("(")[1].rstrip(")") if "Tinggi" in risk else "SEDANG\n" + risk.split("(")[1].rstrip(")"))
        r_bg, r_fg = (RED_BG, RED) if "Kritis" in risk else ((AMBER_BG, AMBER) if "Tinggi" in risk else (GRAY_BG, SLATE))
        g_txt, g_bg, g_fg = (
            ("VERIFIED", GREEN_BG, GREEN) if gate == "VERIFIED"
            else (("VERIFIED\n(CATATAN)", BLUE_BG, "#075985") if gate == "VERIFIED_WITH_NOTE" else ("NEEDS EXPERT\nREVIEW", ORANGE_BG, ORANGE))
        )

        for ci, (txt, bg, fg) in enumerate([(comp, c_bg, c_fg), (r_short, r_bg, r_fg), (g_txt, g_bg, g_fg)]):
            rect = mpatches.FancyBboxPatch(
                (ci + 0.05, i + 0.09), 0.90, 0.82,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor="#FFFFFF", linewidth=1.5
            )
            ax_prof.add_patch(rect)
            ax_prof.text(ci + 0.5, i + 0.5, txt, ha="center", va="center", fontsize=7.9, fontweight="bold", color=fg, linespacing=1.18)

    ax_prof.axis("off")

    fig.suptitle(
        "Beban Bukti Tertinggi di Penipuan IASC (8 Bukti) & Fragmentasi Kanal di Belanja Daring (6 Kanal)",
        x=0.02, y=0.96, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.916,
        "Audit Kompleksitas Prosedur (9 Skenario, 19 Langkah): Nilai Struktural Asli, Profil Risiko Terpisah, & Status Verifikasi",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: data/analysis/procedure_complexity_matrix.xlsx & official_procedure_registry.csv (Cutoff: 2026-12-22). ISS-PEK-01 (2 langkah) & ISS-TRN-01 (1 langkah) belum final."
    )
    plt.subplots_adjust(left=0.255, right=0.985, top=0.825, bottom=0.11, wspace=0.04)
    out = FIG_DIR / "procedure-complexity.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 4 — Evidence Triangulation Map (KEEP_AND_EMBED)
# ============================================================================
def plot_evidence_triangulation():
    df_t = pd.read_excel(DATA_AN / "evidence_triangulation_matrix.xlsx", sheet_name="01_Triangulation_Matrix", header=3)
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
    cols_src = ["YouTube (C)", "Statistik Resmi (A/B)", "Prosedur Resmi (A)", "Survei (D)", "Wawancara (D)", "Status Triangulasi"]

    def classify(val, is_final=False):
        u = str(val).upper()
        if is_final:
            if "MULTIPLE" in u:
                return (GREEN_BG, GREEN, "MULTIPLE\nSOURCES")
            if "ONE SOURCE" in u:
                return (BLUE_BG, "#075985", "ONE SOURCE")
            if "HYPOTHESIS" in u:
                return (AMBER_BG, AMBER, "HYPOTHESIS")
            if "CONTRADICTED" in u:
                return (RED_BG, RED, "CONTRADICTED\n(Audit QA)")
            return (RED_BG, RED, "INSUFFICIENT\nEVIDENCE")
        if "TIDAK BERLAKU" in u:
            return (GRAY_BG, SLATE, "N/A")
        if "PENDING" in u:
            return (AMBER_BG, AMBER, "PENDING")
        if "NOT FOUND" in u:
            return (RED_BG, RED, "NOT FOUND")
        if "NEEDS_EXPERT" in u:
            return (ORANGE_BG, ORANGE, "EXPERT\nREVIEW")
        if "INKONSISTENSI" in u:
            return (RED_BG, RED, "CONFLICT\n(Audited)")
        if "INDIKASI" in u:
            return (BLUE_BG, "#075985", "INDIKASI\nSTRUKTURAL")
        if "SEBAGIAN" in u or "CATATAN" in u:
            return (BLUE_BG, "#075985", "SEBAGIAN /\nCATATAN")
        return (GREEN_BG, GREEN, "TERSEDIA")

    fig, ax = plt.subplots(figsize=(14.0, 8.0))
    nrows, ncols = len(df_t), len(col_labels)
    ax.set_xlim(0, ncols)
    ax.set_ylim(0, nrows)
    ax.invert_yaxis()

    for r_idx, (_, row) in enumerate(df_t.iterrows()):
        for c_idx, cname in enumerate(cols_src):
            bg, fg, txt = classify(row[cname], is_final=(c_idx == 5))
            rect = mpatches.FancyBboxPatch(
                (c_idx + 0.04, r_idx + 0.08), 0.92, 0.84,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor=fg if c_idx == 5 else "#FFFFFF", linewidth=1.6 if c_idx == 5 else 1.5
            )
            ax.add_patch(rect)
            ax.text(c_idx + 0.5, r_idx + 0.5, txt, ha="center", va="center", fontsize=8.3, fontweight="bold", color=fg)

    ax.set_xticks(np.arange(ncols) + 0.5)
    ax.set_xticklabels(col_labels, fontsize=9.5, fontweight="bold", color=NAVY)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(nrows) + 0.5)
    ax.set_yticklabels(row_labels, fontsize=9.2, fontweight="bold", color=TEXT_DARK)
    ax.tick_params(length=0, pad=8)
    for sp in ax.spines.values():
        sp.set_visible(False)

    fig.suptitle(
        "Tiga Isu Didukung Multi-Sumber Resmi; Klaim Celah Pemahaman Pengguna Tetap Berstatus Hipotesis",
        x=0.02, y=0.962, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.924,
        "Peta Triangulasi Bukti (10 Isu × 5 Pilar Sumber | Bobot Kelas A/B, C, dan D tidak disamaratakan; Cutoff: 22 Desember 2026)",
        fontsize=9.0, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: data/analysis/evidence_triangulation_matrix.xlsx. TRI-10: typo narasi LKIP hal. 89 ('98,841') vs tabel resmi ('89,248%') terselesaikan lewat rata-rata 4 moda."
    )
    plt.subplots_adjust(left=0.285, right=0.985, top=0.845, bottom=0.08)
    out = FIG_DIR / "evidence-triangulation.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 5 — Qualitative MVP Prioritization Matrix (KEEP_AND_EMBED)
# Replaces uncalibrated numeric scores (4.58/3.94/3.58) per Phase B audit!
# ============================================================================
def plot_mvp_prioritization():
    df_m = pd.read_excel(DATA_AN / "mvp_prioritization_matrix.xlsx", sheet_name="01_Qualitative_MVP_Matrix", header=3)

    fig, ax = plt.subplots(figsize=(15.4, 7.9))
    nrows, ncols = len(df_m), 6
    ax.set_xlim(0, ncols)
    ax.set_ylim(0, nrows)
    ax.invert_yaxis()

    col_hdrs = [
        "Bukti Statistik\nResmi (A/B)",
        "Gate Verifikasi\nProsedur (A)",
        "Beban Struktural\n(Nilai Asli)",
        "Profil Risiko\nSalah Tindakan",
        "Frekuensi Pengguna\n(Survei Primer)",
        "KEPUTUSAN MVP\n(PROVISIONAL)",
    ]
    short_names = {
        "ISS-UANG-01": "Penipuan Transaksi (IASC + LP)",
        "ISS-KES-01": "Gawat Darurat IGD JKN-KIS",
        "ISS-KON-01": "Sengketa Belanja Daring (PMSE)",
        "ISS-UANG-02": "Sengketa PUJK (APPK / LAPS SJK)",
        "ISS-KES-02": "Rujukan Berjenjang & Kendala RS",
        "ISS-ADM-01": "KTP-el Hilang (+ Halo Dukcapil)",
        "ISS-ADM-02": "Akta Kelahiran (Opsi SPTJM)",
        "ISS-PEK-01": "PHK / Mediasi HI & Klaim JKP",
        "ISS-TRN-01": "Penanganan Kecelakaan Jalan",
    }
    row_lbls = [f"{r['Issue ID']} — {r['Kategori']}\n{short_names.get(r['Issue ID'], r['Skenario Kandidat MVP'])}" for _, r in df_m.iterrows()]

    def stat_badge(s):
        u = str(s).upper()
        if u.startswith("KUAT"):
            return ("KUAT\n(Terverifikasi)", GREEN_BG, GREEN)
        if u.startswith("SEBAGIAN"):
            return ("SEBAGIAN\n(LKIP 2025)", BLUE_BG, "#075985")
        if "NOT FOUND" in u:
            return ("NOT FOUND\n(Dukcapil)", RED_BG, RED)
        return ("PENDING SPA\n(Belum Unduh)", AMBER_BG, AMBER)

    def gate_badge(s):
        if s == "VERIFIED":
            return ("VERIFIED", GREEN_BG, GREEN)
        if s == "VERIFIED_WITH_NOTE":
            return ("VERIFIED\n(CATATAN)", BLUE_BG, "#075985")
        return ("EXPERT REVIEW\n(DIBLOKIR)", ORANGE_BG, ORANGE)

    def struct_badge(s):
        t = str(s)
        if t.startswith("Tinggi"):
            return ("TINGGI\n" + t.split("(")[1].split(",")[0].rstrip(")"), RED_BG, RED)
        if t.startswith("Sedang-Tinggi"):
            return ("SEDANG-TINGGI\n" + t.split("(")[1].split(",")[0].rstrip(")"), AMBER_BG, AMBER)
        if t.startswith("Belum"):
            return ("BELUM LENGKAP\n(1 langkah)", ORANGE_BG, ORANGE)
        return ("SEDANG\n" + t.split("(")[1].split(",")[0].rstrip(")"), BLUE_BG, "#075985")

    def risk_badge(s):
        t = str(s)
        sub = t.split("(")[1].rstrip(")") if "(" in t else ""
        if "menit/detik" in sub:
            sub = "dana cepat hilang"
        if "Kritis" in t:
            return (f"KRITIS\n({sub})", RED_BG, RED)
        if "Tinggi" in t:
            return (f"TINGGI\n({sub})", AMBER_BG, AMBER)
        return (f"SEDANG\n({sub})", GRAY_BG, SLATE)

    def tier_badge(s):
        if "TIER 1" in s:
            return ("TIER 1\nKANDIDAT UTAMA", GREEN_BG, GREEN)
        if "TIER 2" in s:
            return ("TIER 2\nPENDAMPING", BLUE_BG, "#075985")
        return ("TIER 3\nTUNDA (GATE)", ORANGE_BG, ORANGE)

    for ri, (_, r) in enumerate(df_m.iterrows()):
        cells = [
            stat_badge(r["Kekuatan Bukti Statistik"]),
            gate_badge(r["Gate Verifikasi Prosedur"]),
            struct_badge(r["Beban Struktural (Asli)"]),
            risk_badge(r["Profil Risiko"]),
            ("BELUM DIUKUR\n(Survei n = 0)", AMBER_BG, AMBER),
            tier_badge(r["Keputusan Provisional"]),
        ]
        for ci, (txt, bg, fg) in enumerate(cells):
            rect = mpatches.FancyBboxPatch(
                (ci + 0.04, ri + 0.08), 0.92, 0.84,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=bg, edgecolor=fg if ci == 5 else "#FFFFFF",
                linewidth=1.7 if ci == 5 else 1.5
            )
            ax.add_patch(rect)
            ax.text(ci + 0.5, ri + 0.5, txt, ha="center", va="center", fontsize=8.0, fontweight="bold", color=fg, linespacing=1.2)

    ax.set_xticks(np.arange(ncols) + 0.5)
    ax.set_xticklabels(col_hdrs, fontsize=9.1, fontweight="bold", color=NAVY)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(nrows) + 0.5)
    ax.set_yticklabels(row_lbls, fontsize=8.3, fontweight="bold", color=TEXT_DARK)
    ax.tick_params(length=0, pad=8)
    for sp in ax.spines.values():
        sp.set_visible(False)

    fig.suptitle(
        "Prioritas MVP Provisional: 3 Skenario Tier 1 Lintas Kategori; 2 Skenario Ditunda Demi Akurasi Hukum",
        x=0.02, y=0.962, ha="left", fontsize=12.8, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.924,
        "Matriks Prioritas Kualitatif Multi-Kriteria (Tanpa Skor Komposit Tak Terkalibrasi | Frekuensi Pengalaman Pengguna Menunggu Survei Primer n = 100–150)",
        fontsize=8.9, color=SLATE
    )
    add_footer(
        fig,
        "Sumber: data/analysis/mvp_prioritization_matrix.xlsx (Cutoff: 2026-12-22). ISS-UANG-02 ditempatkan di Tier 2 sebagai sub-alur Uang & Transaksi; ISS-PEK-01 & ISS-TRN-01 dikunci Governance Gate."
    )
    plt.subplots_adjust(left=0.295, right=0.985, top=0.84, bottom=0.075)
    out = FIG_DIR / "mvp-prioritization.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 6 — Research-to-Design Traceability Flow (KEEP_IN_REPORT)
# ============================================================================
def plot_research_to_design():
    fig, ax = plt.subplots(figsize=(16.0, 9.0))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    stages = [
        (1, 15, "1. BUKTI & TEMUAN"),
        (18, 15, "2. KEBUTUHAN PENGGUNA"),
        (35, 16, "3. DESIGN REQUIREMENT"),
        (53, 17, "4. FITUR BEKAL"),
        (72, 16, "5. METRIK UJI"),
        (90, 9.2, "6. VALIDASI"),
    ]
    for x, w, title in stages:
        hdr = mpatches.FancyBboxPatch((x, 91), w, 6.0, boxstyle="round,pad=0.2,rounding_size=0.8", facecolor=NAVY, edgecolor="none")
        ax.add_patch(hdr)
        ax.text(x + w / 2, 94.0, title, ha="center", va="center", fontsize=8.3, fontweight="bold", color="#FFFFFF")

    rows = [
        ("R2D-01\nIASC: Rp210,89 M /\nRp950,98 M diblokir;\n8 bukti + LP paralel",
         "Urutan menit-pertama &\ndaftar bukti siap pakai\nsebelum melapor",
         "Mode Darurat di atas\nAction Guide + checklist\n1 form = 1 rekening",
         "Emergency First-Steps\nCard & Interactive\nEvidence Checklist",
         "Temukan langkah <30 dtk;\n>=85% tepat pilih alur\nIASC + LP (SCEN-01)",
         "UJI\nPRIMER", False),
        ("R2D-02\nIGD JKN: tanpa rujukan,\n21 pengecualian,\nrisiko jiwa (kritis)",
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
        ("R2D-04\nPDF BPJS 2022,\nPP 6/2025, Kontak157\ntimeout, Korlantas SSL",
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
        ("R2D-06 [HIPOTESIS]\nKemendag 89,8% online\n6 kanal PKTN + irisan\nOJK/BI/IASC",
         "Bantuan memilih kanal\nresmi yang tepat\nsesuai kasusnya",
         "Triage kontekstual ke\nAction Guide terverifikasi\n(bukan chatbot bebas)",
         "Tanya BEKAL\n(Guided Triage &\nContextual Search)",
         ">=85% tepat pilih kanal;\n0 jawaban mengarang\ndi luar basis resmi",
         "HIPO-\nTESIS", True),
        ("R2D-07 [HIPOTESIS]\n3–4 titik keputusan &\n2–4 pengecualian\n(Survei & YT n = 0)",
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
                fc, ec = (AMBER_BG, "#D97706") if is_hyp else (BLUE_BG, BLUE)
            elif c_idx == 5:
                fc, ec = (AMBER_BG, AMBER) if is_hyp else (BLUE_BG, "#075985")
            else:
                fc, ec = bg_main, edge_main
            box = mpatches.FancyBboxPatch((x, y0), w, box_h, boxstyle="round,pad=0.2,rounding_size=0.7", facecolor=fc, edgecolor=ec, linewidth=1.2, linestyle=lstyle)
            ax.add_patch(box)
            ax.text(x + w / 2, y0 + box_h / 2, row[c_idx], ha="center", va="center", fontsize=7.55,
                    fontweight="bold" if c_idx in (0, 3, 5) else "normal",
                    color=AMBER if (is_hyp and c_idx in (0, 5)) else (NAVY if c_idx == 3 else TEXT_DARK), linespacing=1.22)
            if c_idx < 5:
                ax.annotate("", xy=(xs[c_idx + 1][0] - 0.15, y0 + box_h / 2), xytext=(x + w + 0.15, y0 + box_h / 2),
                            arrowprops=dict(arrowstyle="->", color=AMBER if is_hyp else SLATE, lw=1.1))

    fig.suptitle(
        "Ketertelusuran Fitur BEKAL ke Bukti Resmi; Fitur Triage & Kondisional Ditandai Sebagai Hipotesis Uji",
        x=0.02, y=0.968, ha="left", fontsize=13.0, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.935,
        "Alur Research-to-Design Traceability (R2D-01 s.d. R2D-07 | Garis putus-putus kuning = hipotesis belum tervalidasi data pengguna aktual)",
        fontsize=9.0, color=SLATE
    )
    add_footer(fig, "Sumber: data/analysis/research_to_design_traceability.xlsx (Cutoff: 2026-12-22). Seluruh metrik keberhasilan menunggu uji primer & usability.")
    plt.subplots_adjust(left=0.015, right=0.985, top=0.91, bottom=0.055)
    out = FIG_DIR / "research-to-design.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ============================================================================
# FIGURE 7 — Source Freshness Timeline (KEEP_IN_REPORT)
# ============================================================================
def plot_source_freshness():
    cutoff = date(2026, 12, 22)
    c_num = mdates.date2num(cutoff)
    items = [
        ("OJK APPK (SP 247) — Kelas B [Parsial 2026]", date(2026, 1, 1), date(2026, 11, 16), date(2026, 12, 8), BLUE),
        ("OJK Satgas PASTI (SP 22) — Kelas B [Parsial 2026]", date(2026, 1, 1), date(2026, 11, 30), date(2026, 12, 17), BLUE),
        ("OJK IASC (SP 22 & 247) — Kelas B [Kumulatif 24 bln]", date(2024, 11, 22), date(2026, 11, 30), date(2026, 12, 17), TEAL),
        ("Kemendag Ditjen PKTN — Kelas B [Parsial 11 bln 2026]", date(2026, 1, 1), date(2026, 11, 30), date(2026, 12, 17), BLUE),
        ("BPS Stat. Telekomunikasi 2025 — Kelas A [Penuh 2025]", date(2025, 1, 1), date(2025, 12, 31), date(2026, 8, 31), GREEN),
        ("BPS Stat. Telekomunikasi 2024 — Kelas A [Penuh 2024]", date(2024, 1, 1), date(2024, 12, 31), date(2025, 8, 29), GREEN),
        ("Kemenhub LKIP 2025 — Kelas B [Penuh 2025]", date(2025, 1, 1), date(2025, 12, 31), date(2026, 8, 31), "#0EA5E9"),
        ("PP No. 6/2025 (JKP) — Kelas A [Review Pasal]", date(2025, 2, 7), cutoff, date(2025, 2, 7), "#EA580C"),
        ("Perpres No. 59/2024 (JKN/KRIS) — Kelas A", date(2024, 5, 8), cutoff, date(2024, 5, 8), NAVY),
        ("BPJS Panduan JKN-KIS (PDF) — Kelas A [Umur 2022!]", date(2022, 3, 8), date(2022, 3, 8), date(2022, 3, 8), RED),
    ]

    fig, ax = plt.subplots(figsize=(14.4, 7.4))
    y = np.arange(len(items))
    for idx, (_, start_d, end_d, pub_d, col) in enumerate(items):
        s_num, e_num, p_num = mdates.date2num(start_d), mdates.date2num(end_d), mdates.date2num(pub_d)
        if e_num > s_num:
            ax.barh(idx, e_num - s_num, left=s_num, height=0.44, color=col, alpha=0.78, edgecolor=col)
        else:
            ax.scatter([s_num], [idx], color=col, s=110, marker="s", zorder=4)
        ax.scatter([p_num], [idx], color="#111827", s=70, marker="D", zorder=5)
        x_txt = c_num + 28 if (p_num > mdates.date2num(date(2026, 1, 1)) or e_num >= c_num) else max(e_num, p_num) + 28
        ax.text(x_txt, idx, f"Pub: {pub_d.strftime('%d %b %Y')}", va="center", ha="left", fontsize=8.1, fontweight="bold", color=RED if col == RED else TEXT_DARK)

    ax.axvline(c_num, color=RED, linestyle="--", linewidth=1.6, zorder=6)
    ax.text(c_num - 18, -0.78, "Cutoff / Tanggal Akses:\n22 Des 2026", ha="right", va="top", fontsize=8.4, fontweight="bold", color=RED)
    ax.set_yticks(y)
    ax.set_yticklabels([x[0] for x in items], fontsize=8.6, fontweight="bold", color=TEXT_DARK)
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
    fig.legend(handles=leg_items, loc="lower center", bbox_to_anchor=(0.58, 0.042), ncol=3, fontsize=8.0, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")

    fig.suptitle(
        "Perbedaan Cakupan Periode Sumber: Parsial 2026, Tahun Penuh 2025, hingga PDF BPJS 2022",
        x=0.02, y=0.96, ha="left", fontsize=12.6, fontweight="bold", color=NAVY
    )
    fig.text(
        0.02, 0.92,
        "Lini Masa Kebaruan Sumber: Memisahkan Periode Cakupan Data (Batang), Tanggal Publikasi (Belah Ketupat), & Tanggal Akses (Garis Merah)",
        fontsize=8.9, color=SLATE
    )
    add_footer(fig, "Sumber: data/source_register.csv & data/processed/official_statistics.csv. Regulasi dasar (UU 8/1999, UU 2/2004, UU 22/2009, Perpres 96/2018) masih berlaku lintas waktu.")
    plt.subplots_adjust(left=0.315, right=0.98, top=0.86, bottom=0.175)
    out = FIG_DIR / "source-freshness.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def main():
    parser = argparse.ArgumentParser(description="Generate BEKAL Research publication figures.")
    parser.add_argument(
        "--only",
        choices=["landscape", "official", "complexity", "triangulation", "mvp", "traceability", "freshness"],
        help="Render only a single figure instead of all 7 figures.",
    )
    args = parser.parse_args()

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    builders = {
        "landscape": plot_problem_landscape,
        "official": plot_official_overview,
        "complexity": plot_procedure_complexity,
        "triangulation": plot_evidence_triangulation,
        "mvp": plot_mvp_prioritization,
        "traceability": plot_research_to_design,
        "freshness": plot_source_freshness,
    }
    selected = [args.only] if args.only else list(builders.keys())
    figs = [builders[k]() for k in selected]
    print(f"Generated {len(figs)} publication figure(s) in assets/figures/:")
    for p in figs:
        print(f"  OK: {p.relative_to(REPO_ROOT)} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
