"""
BEKAL Research — Kemnaker / Public XLSX Structural Inspector
------------------------------------------------------------
Inspects any manually downloaded .xlsx files placed under 02_raw_data/kemnaker/
BEFORE analysis: verifies sheet names, header rows, column names, dtypes,
missing values, row counts, and notes on monthly vs cumulative definitions.
Never fabricates data when files are absent.
"""

import csv
import datetime
from pathlib import Path

import openpyxl
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
KEMNAKER_DIR = BASE_DIR / "02_raw_data" / "kemnaker"
EXTRACTION_LOG = BASE_DIR / "08_logs" / "extraction_log.csv"
SUMMARY_MD = KEMNAKER_DIR / "xlsx_inspection_report.md"


def inspect_xlsx_file(path: Path) -> list[dict]:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    reports = []
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        preview_rows = []
        for idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            preview_rows.append(row)
            if idx >= 15:
                break
        df = pd.read_excel(path, sheet_name=sheet_name)
        reports.append({
            "file": path.name,
            "sheet": sheet_name,
            "rows": int(df.shape[0]),
            "cols": int(df.shape[1]),
            "columns": [str(c) for c in df.columns.tolist()],
            "dtypes": {str(k): str(v) for k, v in df.dtypes.items()},
            "missing_counts": {str(k): int(v) for k, v in df.isna().sum().items()},
            "top_rows_preview": preview_rows[:6],
        })
    wb.close()
    return reports


def main():
    now_str = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S+07:00")
    xlsx_files = sorted(KEMNAKER_DIR.glob("*.xlsx"))
    if not xlsx_files:
        msg = (
            "Belum ada file .xlsx Satu Data Kemnaker pada 02_raw_data/kemnaker/. "
            "Status: NEEDS_MANUAL_DOWNLOAD_SPA (lihat MANUAL_SPA_DOWNLOAD_GUIDE.md)."
        )
        print(msg)
        SUMMARY_MD.write_text(
            f"# Inspeksi XLSX Satu Data Kemnaker\n\n- **Tanggal Cek:** {now_str}\n- **Status:** `NEEDS_MANUAL_DOWNLOAD_SPA`\n- **Keterangan:** {msg}\n",
            encoding="utf-8",
        )
        return

    lines = [f"# Inspeksi Struktur File XLSX Satu Data Kemnaker\n\n- **Tanggal Inspeksi:** {now_str}\n"]
    log_rows = []
    seq = 500
    for xf in xlsx_files:
        reps = inspect_xlsx_file(xf)
        lines.append(f"\n## File: `{xf.name}`\n")
        for rep in reps:
            seq += 1
            lines.append(f"### Sheet: `{rep['sheet']}`")
            lines.append(f"- Dimensi terbaca pandas: **{rep['rows']} baris × {rep['cols']} kolom**")
            lines.append(f"- Kolom: `{rep['columns']}`")
            lines.append(f"- Tipe data: `{rep['dtypes']}`")
            lines.append(f"- Missing values per kolom: `{rep['missing_counts']}`\n")
            log_rows.append([
                f"EXT-{seq:03d}", now_str, "PHASE_2_XLSX_INSPECTION", "SRC-04A/B",
                f"02_raw_data/kemnaker/{xf.name}", "02_raw_data/kemnaker/xlsx_inspection_report.md",
                "openpyxl+pandas structural inspection", rep["rows"], "INSPECTED",
                f"Sheet={rep['sheet']}; cols={rep['cols']}; missing_total={sum(rep['missing_counts'].values())}"
            ])

    SUMMARY_MD.write_text("\n".join(lines), encoding="utf-8")
    with open(EXTRACTION_LOG, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(log_rows)
    print(f"Inspection complete for {len(xlsx_files)} XLSX file(s) -> {SUMMARY_MD}")


if __name__ == "__main__":
    main()
