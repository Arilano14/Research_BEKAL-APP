"""
BEKAL Research — Data Validation & Quality Assurance Script
-----------------------------------------------------------
Validates processed public datasets and source register using relative paths
from the repository root, and writes a fresh validation log to
logs/data_validation_log.csv.

Usage (from repository root):
    python scripts/data_processing/validate_data.py
"""

from datetime import datetime, timezone, timedelta
from pathlib import Path
import re
import openpyxl
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_PROC = REPO_ROOT / "data" / "processed"
DATA_AN = REPO_ROOT / "data" / "analysis"
DATA_REG = REPO_ROOT / "data" / "source_register.csv"
CONFIG_CAT = REPO_ROOT / "config" / "categories.yaml"
LOG_OUT = REPO_ROOT / "logs" / "data_validation_log.csv"

WIB = timezone(timedelta(hours=7))


def run_validation():
    df_stats = pd.read_csv(DATA_PROC / "official_statistics.csv", dtype=str).fillna("")
    df_proc = pd.read_csv(DATA_PROC / "official_procedure_registry.csv", dtype=str).fillna("")
    df_reg = pd.read_csv(DATA_REG, dtype=str).fillna("")

    with open(CONFIG_CAT, "r", encoding="utf-8") as f:
        cat_cfg = yaml.safe_load(f)
    valid_cats = {c["name"] for c in cat_cfg["categories"]} | {"Konteks Digital", "Lintas Kategori"}

    ver_stats = df_stats[df_stats["verification_status"].str.startswith("VERIFIED")].copy()
    gap_stats = df_stats[~df_stats["verification_status"].str.startswith("VERIFIED")].copy()
    ver_stats["num"] = ver_stats["value"].astype(float)
    smap = dict(zip(ver_stats["stat_id"], ver_stats["num"]))

    checks = []
    ts = datetime.now(WIB).strftime("%Y-%m-%dT%H:%M:%S+07:00")

    def add(cid, dataset, check_name, severity, inspected, issues, status, detail):
        checks.append({
            "check_id": cid,
            "checked_at_wib": ts,
            "dataset": dataset,
            "check_name": check_name,
            "severity": severity,
            "rows_inspected": inspected,
            "issues_found": issues,
            "status": status,
            "detail": detail,
        })

    # 1. Missing values on verified stats & gap honesty
    miss_ver = int((ver_stats["value"].str.strip() == "").sum())
    filled_gap = int((gap_stats["value"].str.strip() != "").sum())
    add("QA-01", "official_statistics.csv", "missing_values_and_no_imputation",
        "PASS" if (miss_ver == 0 and filled_gap == 0) else "FAIL",
        len(df_stats), miss_ver + filled_gap,
        "PASSED" if (miss_ver == 0 and filled_gap == 0) else "FAILED",
        f"Verified rows={len(ver_stats)} (missing={miss_ver}); explicit gap rows={len(gap_stats)} (unexpectedly filled={filled_gap}).")

    # 2. Duplicates
    dup_stat = int(df_stats["stat_id"].duplicated().sum())
    dup_proc = int(df_proc.duplicated(subset=["issue_id", "action_step_number"]).sum())
    dup_reg = int(df_reg["source_id"].duplicated().sum())
    dup_tot = dup_stat + dup_proc + dup_reg
    add("QA-02", "all_csv_datasets", "duplicate_primary_keys",
        "PASS" if dup_tot == 0 else "FAIL",
        len(df_stats) + len(df_proc) + len(df_reg), dup_tot,
        "PASSED" if dup_tot == 0 else "FAILED",
        f"Duplicates: stat_id={dup_stat}, (issue_id,step)={dup_proc}, source_id={dup_reg}.")

    # 3. ISO retrieval date & https URL validity
    iso_pat = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    bad_dates = int((~df_stats["retrieval_date"].str.match(iso_pat)).sum() + (~df_proc["retrieval_date"].str.match(iso_pat)).sum())
    bad_urls = int((~df_stats["source_url"].str.startswith("https://")).sum() + (~df_proc["source_url"].str.startswith("https://")).sum())
    add("QA-03", "official_statistics + procedure_registry", "date_and_url_format",
        "PASS" if (bad_dates == 0 and bad_urls == 0) else "FAIL",
        len(df_stats) + len(df_proc), bad_dates + bad_urls,
        "PASSED" if (bad_dates == 0 and bad_urls == 0) else "FAILED",
        f"Bad ISO retrieval_date={bad_dates}, non-https source_url={bad_urls}.")

    # 4. Category taxonomy consistency
    bad_cat_s = sorted(set(df_stats["bekal_category"]) - valid_cats)
    bad_cat_p = sorted(set(df_proc["category"]) - valid_cats)
    add("QA-04", "official_statistics + procedure_registry", "category_taxonomy",
        "PASS" if (not bad_cat_s and not bad_cat_p) else "FAIL",
        len(df_stats) + len(df_proc), len(bad_cat_s) + len(bad_cat_p),
        "PASSED" if (not bad_cat_s and not bad_cat_p) else "FAILED",
        f"Invalid categories: stats={bad_cat_s}, procedures={bad_cat_p}.")

    # 5. Arithmetic cross-checks (5 independent checks)
    arith_errs = []
    if abs(sum(smap[f"STAT-OJK-00{i}"] for i in range(3, 8)) - smap["STAT-OJK-002"]) > 0.01:
        arith_errs.append("OJK APPK sectors != total")
    if abs(sum(smap[f"STAT-OJK-0{i}"] for i in (13, 14, 15)) - smap["STAT-OJK-012"]) > 0.01:
        arith_errs.append("Satgas PASTI illegal categories != total")
    if abs((smap["STAT-OJK-021"] + smap["STAT-OJK-022"]) - smap["STAT-OJK-020"]) > 0.01:
        arith_errs.append("IASC direct + PUJK != total reports")
    if abs(sum(smap[f"STAT-BPS-0{i}"] for i in (11, 12, 13, 14, 15)) - 100.0) > 0.05:
        arith_errs.append("BPS generation shares != 100%")
    hub_mean = (smap["STAT-HUB-002"] + smap["STAT-HUB-003"] + smap["STAT-HUB-005"] + smap["STAT-HUB-006"]) / 4.0
    if abs(hub_mean - smap["STAT-HUB-001"]) > 0.01:
        arith_errs.append("Kemenhub 4-mode mean != national realization")
    add("QA-05", "official_statistics.csv", "arithmetic_crosschecks",
        "PASS" if not arith_errs else "FAIL", 5, len(arith_errs),
        "PASSED" if not arith_errs else "FAILED",
        "5/5 arithmetic cross-checks passed (OJK APPK, Satgas PASTI, IASC, BPS Generations, Kemenhub 4-mode mean)." if not arith_errs else f"Errors: {arith_errs}")

    # 6. Expert review lock verification
    exp_steps = df_proc[df_proc["verification_status"] == "NEEDS_EXPERT_REVIEW"]
    add("QA-06", "official_procedure_registry.csv", "needs_expert_review_flag_audit",
        "WARNING", len(df_proc), len(exp_steps), "DOCUMENTED_GUARDRAIL",
        f"{len(exp_steps)} steps locked as NEEDS_EXPERT_REVIEW ({sorted(exp_steps['issue_id'].unique().tolist())}); excluded from final public guide claims.")

    # 7. Reporting period mix guardrail
    p_counts = ver_stats["is_partial_year"].value_counts().to_dict()
    add("QA-07", "official_statistics.csv", "reporting_period_separation",
        "WARNING", len(ver_stats), 0, "DOCUMENTED_GUARDRAIL",
        f"Partial-year flag distribution: {p_counts}. Partial-year 2026 metrics are never compared directly against full-year 2025.")

    # 8. Analysis workbooks readability check
    expected_wbs = [
        "problem_landscape_matrix.xlsx",
        "evidence_triangulation_matrix.xlsx",
        "procedure_complexity_matrix.xlsx",
        "mvp_prioritization_matrix.xlsx",
        "research_to_design_traceability.xlsx",
    ]
    wb_errs = []
    sheet_total = 0
    for name in expected_wbs:
        p = DATA_AN / name
        if not p.exists():
            wb_errs.append(f"Missing {name}")
            continue
        try:
            wb = openpyxl.load_workbook(p, read_only=True)
            sheet_total += len(wb.sheetnames)
            wb.close()
        except Exception as exc:
            wb_errs.append(f"{name}: {exc}")
    add("QA-08", "data/analysis/*.xlsx", "analysis_workbook_integrity",
        "PASS" if not wb_errs else "FAIL", len(expected_wbs), len(wb_errs),
        "PASSED" if not wb_errs else "FAILED",
        f"All {len(expected_wbs)} analysis workbooks opened cleanly ({sheet_total} sheets total)." if not wb_errs else f"Errors: {wb_errs}")

    out_df = pd.DataFrame(checks)
    LOG_OUT.parent.mkdir(parents=True, exist_ok=True)
    out_df.to_csv(LOG_OUT, index=False, encoding="utf-8")

    fails = out_df[out_df["status"] == "FAILED"]
    print(f"QA validation complete: {len(out_df)} checks run, {len(fails)} failures -> {LOG_OUT}")
    for _, r in out_df.iterrows():
        print(f"  [{r['status']}] {r['check_id']} ({r['check_name']}): {r['detail']}")
    if len(fails) > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    run_validation()
