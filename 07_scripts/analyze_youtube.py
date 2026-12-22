"""
BEKAL Research & Data Intelligence — Phase 4: YouTube Exploratory Analyzer
--------------------------------------------------------------------------
Processes 03_processed_data/youtube_videos.csv and youtube_comments_anonymized.csv
when manual observation records have been collected by the team.

If datasets have 0 rows (current status: PENDING MANUAL OBSERVATION), outputs an
explicit PENDING DATA status report and NEVER invents synthetic comments or counts.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
VID_CSV = BASE_DIR / "03_processed_data" / "youtube_videos.csv"
CMT_CSV = BASE_DIR / "03_processed_data" / "youtube_comments_anonymized.csv"
OUT_MD = BASE_DIR / "04_analysis" / "youtube_exploratory_status.md"


def _safe_read_csv(path: Path) -> pd.DataFrame:
    try:
        return pd.read_csv(path, dtype=str).fillna("")
    except pd.errors.EmptyDataError:
        return pd.DataFrame()


def run():
    df_v = _safe_read_csv(VID_CSV)
    df_c = _safe_read_csv(CMT_CSV)

    if len(df_v) == 0 and len(df_c) == 0:
        OUT_MD.write_text(
            "# Analisis Eksplorasi YouTube `@hanifproduktif` (Sumber A — Kelas C)\n\n"
            "- **Status:** `PENDING DATA (n_videos = 0, n_comments = 0)`\n"
            "- **Alasan:** Sesuai persetujuan metodologi, tidak dilakukan scraping otomatis terhadap halaman YouTube dan tidak digunakan YouTube API key pada tahap ini. Pengumpulan menggunakan **observasi manual terstruktur** berdasarkan protokol [MANUAL_OBSERVATION_PROTOCOL.md](file:///c:/Users/Arilano/Downloads/Project%20ARICE/Data%20BEKAL%20APPS/bekal_research/02_raw_data/youtube/MANUAL_OBSERVATION_PROTOCOL.md).\n"
            "- **Guardrail:** Tidak dibuat data dummy. Seluruh tabulasi K1–K6, cross-tab Kategori × Kode, analisis pertanyaan tak terjawab, dan Visual 3–4 berstatus **`PENDING DATA`** hingga hasil observasi manual dimasukkan ke `youtube_videos.csv` dan `youtube_comments_anonymized.csv`.\n"
            "- **Catatan Interpretasi Nantinya:** Setelah terisi, seluruh proporsi wajib menggunakan denominator sampel komentar terpilih (mis. `X dari N komentar yang dianalisis`), **bukan** persentase masyarakat Indonesia.\n",
            encoding="utf-8",
        )
        print(f"YouTube status: PENDING DATA (0 videos, 0 comments) -> {OUT_MD}")
        return

    # Automated analysis path once manual data is populated
    vid_by_cat = df_v["category"].value_counts().to_dict()
    cmt_by_type = df_c["comment_type"].value_counts().to_dict()
    cmt_by_k = df_c["primary_code"].value_counts().to_dict()
    lines = [
        "# Analisis Eksplorasi YouTube `@hanifproduktif` (Sumber A — Kelas C)",
        "",
        f"- **Sampel Dianalisis:** `{len(df_v)}` video terpilih, `{len(df_c)}` komentar teranonimisasi (NON-PROBABILITAS; bukan prevalensi nasional).",
        f"- **Frekuensi Video per Kategori:** `{vid_by_cat}`",
        f"- **Frekuensi Tipe Komentar:** `{cmt_by_type}`",
        f"- **Frekuensi Kode Utama (K1–K6):** `{cmt_by_k}`",
    ]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"YouTube analysis generated ({len(df_v)} videos, {len(df_c)} comments) -> {OUT_MD}")


if __name__ == "__main__":
    run()
