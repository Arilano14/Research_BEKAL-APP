"""
BEKAL Research — Manual Kemnaker XLSX Structure Inspector
---------------------------------------------------------
Inspects manually downloaded Satu Data Kemnaker .xlsx files placed under
internal_raw_data/kemnaker/ before any statistical extraction.

Usage (from repository root):
    python scripts/data_processing/inspect_kemnaker_xlsx.py
"""

from pathlib import Path
import openpyxl
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
KEMNAKER_DIR = REPO_ROOT / "internal_raw_data" / "kemnaker"


def inspect_xlsx_files():
    xlsx_files = sorted(KEMNAKER_DIR.glob("*.xlsx")) if KEMNAKER_DIR.exists() else []
    if not xlsx_files:
        print("Status: PENDING MANUAL DOWNLOAD (0 .xlsx files in internal_raw_data/kemnaker/).")
        print("See data/instruments/kemnaker_spa_download_guide.md for manual SPA download steps.")
        return

    for fpath in xlsx_files:
        wb = openpyxl.load_workbook(fpath, data_only=True)
        print(f"\n=== {fpath.name} ({fpath.stat().st_size:,} bytes) ===")
        for sheet in wb.sheetnames:
            df = pd.read_excel(fpath, sheet_name=sheet)
            print(f"  Sheet '{sheet}': {len(df)} rows x {len(df.columns)} cols | Columns: {list(df.columns)}")
            print(f"  Null counts: {df.isna().sum().to_dict()}")


if __name__ == "__main__":
    inspect_xlsx_files()
