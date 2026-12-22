"""
BEKAL Research & Data Intelligence — Phase 4: Official Statistics Analyzer
--------------------------------------------------------------------------
Analyzes verified official statistics from 03_processed_data/official_statistics.csv
(OJK, Kemendag, Kemenhub, BPS) while strictly preserving:
- Original definitions, denominators, units, and coverage periods
- Separation of validity tiers (Class A vs Class B)
- Separation of partial-year 2026 vs full-year 2025 vs cumulative multi-year data
- Non-conflation of complaint counts with unique victims or national prevalence

Output:
- 04_analysis/official_statistics_summary.md
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
STATS_CSV = BASE_DIR / "03_processed_data" / "official_statistics.csv"
OUT_MD = BASE_DIR / "04_analysis" / "official_statistics_summary.md"


def load_verified_map():
    df = pd.read_csv(STATS_CSV, dtype=str).fillna("")
    ver = df[df["verification_status"].str.startswith("VERIFIED")].copy()
    ver["num"] = ver["value"].astype(float)
    gaps = df[~df["verification_status"].str.startswith("VERIFIED")].copy()
    smap = dict(zip(ver["stat_id"], ver["num"]))
    return df, ver, gaps, smap


def run():
    df, ver, gaps, m = load_verified_map()

    # Verified computations (100% derived from official_statistics.csv)
    appk_total = m["STAT-OJK-002"]
    appk_serv = m["STAT-OJK-001"]
    appk_complaint_share_of_serv = (appk_total / appk_serv) * 100
    appk_sectors = [
        ("Financial Technology (Fintech)", m["STAT-OJK-003"], m["STAT-OJK-003"] / appk_total * 100),
        ("Perbankan", m["STAT-OJK-004"], m["STAT-OJK-004"] / appk_total * 100),
        ("Perusahaan Pembiayaan", m["STAT-OJK-005"], m["STAT-OJK-005"] / appk_total * 100),
        ("Perasuransian", m["STAT-OJK-006"], m["STAT-OJK-006"] / appk_total * 100),
        ("Pasar Modal & IKNB Lainnya", m["STAT-OJK-007"], m["STAT-OJK-007"] / appk_total * 100),
    ]
    top3_appk_pct = sum(x[2] for x in appk_sectors[:3])

    sp_total = m["STAT-OJK-012"]
    sp_pinjol_pct = m["STAT-OJK-013"] / sp_total * 100
    sp_inv_pct = m["STAT-OJK-014"] / sp_total * 100
    sp_gadai_pct = m["STAT-OJK-015"] / sp_total * 100
    # Full-year 2024 vs 2025 entity enforcement (comparable full years ONLY)
    sp_yoy_24_25 = ((m["STAT-OJK-017"] - m["STAT-OJK-018"]) / m["STAT-OJK-018"]) * 100

    iasc_rep = m["STAT-OJK-020"]
    iasc_via_pujk_pct = m["STAT-OJK-021"] / iasc_rep * 100
    iasc_direct_pct = m["STAT-OJK-022"] / iasc_rep * 100
    iasc_acct_per_rep = m["STAT-OJK-023"] / iasc_rep
    iasc_block_rate_acct = (m["STAT-OJK-024"] / m["STAT-OJK-023"]) * 100
    iasc_refund_vs_blocked = (m["STAT-OJK-026"] / m["STAT-OJK-025"]) * 100

    bps_yoy_net = m["STAT-BPS-001"] - m["STAT-BPS-002"]
    bps_urban_rural_gap = m["STAT-BPS-003"] - m["STAT-BPS-004"]
    bps_prov_gap = m["STAT-BPS-005"] - m["STAT-BPS-006"]
    bps_gen_zm = m["STAT-BPS-011"] + m["STAT-BPS-012"]
    bps_gen_zmx = bps_gen_zm + m["STAT-BPS-013"]

    hub_road_gap_vs_target = m["STAT-HUB-002"] - 91.700

    lines = [
        "# Analisis Statistik Resmi — Phase 4 (OJK, Kemendag, Kemenhub, BPS)",
        "",
        "- **Cutoff & Tanggal Analisis:** 22 Desember 2026 (`2026-12-22`, WIB)",
        f"- **Basis Data:** [official_statistics.csv](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/03_processed_data/official_statistics.csv) (`{len(ver)}` indikator terverifikasi + `{len(gaps)}` indikator gap eksplisit tanpa nilai fiktif).",
        "- **Prinsip Metodologis:** Kelas validitas **A** (BPS Susenas/Podes) dan **B** (Siaran Pers OJK, Kemendag, LKIP Kemenhub) tidak dicampur; periode parsial 2026 tidak dibandingkan langsung dengan tahun penuh 2025; jumlah pengaduan/laporan tidak disamakan dengan jumlah korban unik atau prevalensi nasional.",
        "",
        "---",
        "",
        "## 1. OJK — APPK, Satgas PASTI, & IASC (Kategori: Uang & Transaksi | Kelas Validitas B)",
        "",
        "### A. Layanan & Pengaduan Konsumen PUJK Berizin (APPK — Periode Parsial `2026-01-01` s.d. `2026-11-16`)",
        f"- **FACT:** Dari `{int(appk_serv):,}` permintaan layanan APPK (`STAT-OJK-001`), tercatat **`{int(appk_total):,}` pengaduan** (`{appk_complaint_share_of_serv:.2f}%` dari layanan; `STAT-OJK-002`).",
        f"- **FINDING:** Tiga sektor mendominasi **`{top3_appk_pct:.2f}%`** dari total pengaduan APPK pada periode tersebut:",
    ]
    for name, val, pct in appk_sectors:
        lines.append(f"  - {name}: `{int(val):,}` pengaduan (`{pct:.2f}%`)")
    lines.extend([
        f"- **FACT:** Tingkat penyelesaian melalui *Internal Dispute Resolution* (IDR) PUJK sebesar **`{m['STAT-OJK-008']:.2f}%`** (`7,02%` masih dalam proses). Pada cutoff `2026-11-30`, tercatat **`{int(m['STAT-OJK-010']):,}` sengketa** masuk ke LAPS SJK (EDR), dan pada cutoff `2026-11-06` tercatat penggantian kerugian konsumen sebesar **`Rp{m['STAT-OJK-011']:.2f} miliar`** oleh 176 PUJK.",
        "- **INTERPRETATION:** Tingginya konsentrasi pengaduan pada Fintech, Perbankan, dan Pembiayaan serta adanya `12.063` eskalasi ke LAPS SJK menunjukkan relevansi tinggi panduan alur berjenjang IDR PUJK → APPK → LAPS SJK bagi kategori *Uang & Transaksi*. Namun, angka pengaduan ini **tidak** membuktikan proporsi masyarakat Indonesia yang tidak memahami prosedur.",
        "",
        "### B. Aktivitas Keuangan Ilegal (Satgas PASTI — Periode Parsial `2026-01-01` s.d. `2026-11-30` & Seri Tahunan Penuh 2024–2025)",
        f"- **FACT:** Diterima **`{int(sp_total):,}` pengaduan entitas ilegal** (berbeda definisi dari pengaduan APPK): Pinjol ilegal `{int(m['STAT-OJK-013']):,}` (`{sp_pinjol_pct:.2f}%`), Investasi ilegal `{int(m['STAT-OJK-014']):,}` (`{sp_inv_pct:.2f}%`), dan Gadai ilegal `{int(m['STAT-OJK-015']):,}` (`{sp_gadai_pct:.2f}%`).",
        f"- **FACT (Komparasi Tahunan Penuh yang Sebanding):** Jumlah entitas ilegal dihentikan pada tahun penuh **2024** sebanyak `{int(m['STAT-OJK-018']):,}` dan tahun penuh **2025** sebanyak `{int(m['STAT-OJK-017']):,}` (`{sp_yoy_24_25:+.2f}%` YoY). Pada periode **parsial Jan–30 Nov 2026** tercatat `{int(m['STAT-OJK-016']):,}` entitas (kumulatif 2017–30 Nov 2026: `{int(m['STAT-OJK-019']):,}` entitas) — *tidak dibandingkan langsung dengan 2025 penuh*.",
        "",
        "### C. Penipuan Transaksi Keuangan (IASC — Kumulatif `2024-11-22` s.d. `2026-11-30`)",
        f"- **FACT:** Tercatat **`{int(iasc_rep):,}` laporan penipuan** (`{iasc_direct_pct:.2f}%` langsung oleh korban ke IASC; `{iasc_via_pujk_pct:.2f}%` melalui bank/PJP), melibatkan **`{int(m['STAT-OJK-023']):,}` rekening terlapor** (rata-rata **`{iasc_acct_per_rep:.2f}` rekening per laporan** — membuktikan bahwa jumlah laporan != jumlah rekening != jumlah korban unik) dan `{int(m['STAT-OJK-027']):,}` nomor telepon.",
        f"- **FINDING:** Sebanyak **`{int(m['STAT-OJK-024']):,}` rekening (`{iasc_block_rate_acct:.2f}%`)** berhasil diblokir dengan total dana terblokir **`Rp{m['STAT-OJK-025']:.2f} miliar`**, namun dana yang telah dikembalikan kepada korban baru mencapai **`Rp{m['STAT-OJK-026']:.2f} miliar`** (**`{iasc_refund_vs_blocked:.2f}%`** dari dana terblokir).",
        "- **INTERPRETATION:** Celah antara dana terblokir (`Rp950,98 M`) dan dana dikembalikan (`Rp210,89 M`) serta peringatan resmi Satgas PASTI bahwa dana berpindah dalam hitungan menit/detik memperkuat nilai *Action Guide* darurat finansial yang menekankan **kecepatan pelaporan + kelengkapan bukti sejak menit pertama**.",
        "",
        "---",
        "",
        "## 2. Kemendag Ditjen PKTN (Kategori: Konsumen & Jasa | Kelas Validitas B)",
        "",
        f"- **FACT:** Sepanjang periode parsial **`2026-01-01` s.d. `2026-11-30`**, Direktorat Pemberdayaan Konsumen menerima **`{int(m['STAT-KMD-001']):,}` pengaduan konsumen**, dengan **`{m['STAT-KMD-002']:.1f}%`** berkaitan dengan transaksi daring (`PMSE`).",
        "- **OBSERVATION:** Siaran pers resmi 17 Desember 2026 mengidentifikasi 4 sektor prioritas (PMSE, jasa keuangan & sistem pembayaran, jasa pertunjukan, perumahan) namun tidak memublikasikan rincian angka tabel per sub-sektor.",
        "- **INTERPRETATION:** Dominasi transaksi daring dalam pengaduan yang masuk ke Kemendag mendukung prioritas skenario belanja daring (barang tidak sesuai, refund, keterlambatan) beserta integrasi lintas kanal (PKTN Kemendag vs OJK/IASC bila menyangkut gagal transaksi pembayaran). Proporsi `89,8%` **tidak** digeneralisasi ke sektor konsumen di luar pengaduan Kemendag.",
        "",
        "---",
        "",
        "## 3. Kemenhub — LKIP Tahun 2025 (Kategori: Transportasi | Kelas Validitas B)",
        "",
        f"- **FACT (Tahun Penuh 2025):** Realisasi *Tingkat Keselamatan Transportasi Nasional* sebesar **`{m['STAT-HUB-001']:.3f}%`** (di bawah target PK `97,925%`; capaian `91,139%`). Rincian per moda: **Transportasi Jalan `{m['STAT-HUB-002']:.3f}%`** (target `91,700%`, selisih **`{hub_road_gap_vs_target:.3f}` pp**), Perkeretaapian `{m['STAT-HUB-006']:.3f}%` (`{int(m['STAT-HUB-007'])}` anjlokan dari `1.078.866` perjalanan), Laut `{m['STAT-HUB-003']:.3f}%` (`{int(m['STAT-HUB-004'])}` kejadian dari `1.347.459` SPB: 46 alam, 39 human error, 16 teknis), dan Udara `{m['STAT-HUB-005']:.3f}%` (`0` fatal dari `795.217` departure).",
        "- **OBSERVATION (Guardrail Metodologis):** Sesuai catatan resmi LKIP hal. 88 & 111, indikator 2025 (%) **tidak dapat dibandingkan langsung** dengan tahun 2020–2024 (rasio per 1 juta keberangkatan). Selain itu, statistik kecelakaan Korlantas/IRSMS belum dapat diakses secara sah (`SSLError` / login gate).",
        "- **INTERPRETATION:** Transportasi jalan merupakan subsektor dengan kesenjangan target keselamatan terbesar (`57,927%` vs `91,700%`), namun angka makro keselamatan Kemenhub **bukan** ukuran kebingungan prosedural masyarakat.",
        "",
        "---",
        "",
        "## 4. BPS — Statistik Telekomunikasi Indonesia 2024 & 2025 (Konteks Digital | Kelas Validitas A)",
        "",
        f"- **FACT:** Berdasarkan Susenas 2025 (penduduk usia 5+ tahun), penetrasi internet meningkat **`+{bps_yoy_net:.2f}` pp** dari `{m['STAT-BPS-002']:.2f}%` (2024) menjadi **`{m['STAT-BPS-001']:.2f}%`** (2025), dan tingkat rumah tangga mencapai `{m['STAT-BPS-009']:.2f}%`.",
        f"- **FINDING (Dominasi Mobile-First):** Sebanyak **`{m['STAT-BPS-010']:.2f}%`** pengguna internet mengakses lewat **telepon seluler** (laptop `10,29%`, desktop `2,97%`), sementara hanya **`{m['STAT-BPS-008']:.2f}%`** rumah tangga memiliki komputer.",
        f"- **FINDING (Kesenjangan Wilayah & Provinsi):** Masih terdapat selisih **`{bps_urban_rural_gap:.2f}` pp** antara perkotaan (`{m['STAT-BPS-003']:.2f}%`) dan perdesaan (`{m['STAT-BPS-004']:.2f}%`), serta kesenjangan ekstrem **`{bps_prov_gap:.2f}` pp** antara Kepulauan Riau (`{m['STAT-BPS-005']:.2f}%`) dan Papua Pegunungan (`{m['STAT-BPS-006']:.2f}%`).",
        f"- **FINDING (Demografi & Pendidikan):** Gen Z (`{m['STAT-BPS-011']:.2f}%`) + Milenial (`{m['STAT-BPS-012']:.2f}%`) menyumbang **`{bps_gen_zm:.2f}%`** pengguna internet (ditambah Gen X `{m['STAT-BPS-013']:.2f}%` menjadi **`{bps_gen_zmx:.2f}%`**). Mayoritas pengguna (**`{m['STAT-BPS-016']:.2f}%`**) berpendidikan **SMA ke bawah**, dan **`{m['STAT-BPS-017']:.2f}%`** mengakses internet untuk mencari informasi/berita.",
        "- **INTERPRETATION:** Data Kelas A BPS mendukung arsitektur **mobile-first, ringan untuk jaringan terbatas, dan bahasa lugas non-jargon hukum** (mengingat `88,16%` pengguna internet berpendidikan SMA ke bawah). **PERINGATAN:** Tingginya akses internet (`77,63%`) **tidak** berarti tingginya literasi digital atau kemampuan memahami prosedur birokrasi — hal tersebut tetap merupakan **HYPOTHESIS** yang wajib diuji lewat survei primer.",
        "",
        "---",
        "",
        "## 5. Kekosongan Statistik Resmi yang Belum Tersedia (Tidak Diimputasi)",
        "",
    ])
    for _, r in gaps.iterrows():
        lines.append(f"- `{r['stat_id']}` (**{r['bekal_category']}** — {r['institution']}): `{r['verification_status']}` — {r['definition_and_scope']}")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUT_MD}")


if __name__ == "__main__":
    run()
