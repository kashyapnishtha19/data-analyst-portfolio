# 07. Hospital Emergency Room Analysis

**Domain:** Healthcare &nbsp;|&nbsp; **Tools:** Power BI, DAX, Excel, SQL, Python &nbsp;|&nbsp; **Records:** 2,800

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/er_visits.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Healthcare operations dashboard monitoring ER patient flow, wait times, 30-minute SLA timeliness, admission rates, demographics, and satisfaction scores.

## Verified KPIs (Computed from CSV)
- **Total ER Visits:** `2,800` (Patients recorded)
- **Avg Wait Time (min):** `36.6` (Target <= 30 min)
- **Seen Within 30 Min:** `42.8%` (SLA timeliness)
- **Admission Rate:** `46.3%` (Admitted patients)
- **Avg Satisfaction:** `7.17` (Scale: 1 to 10)

## Key Analytical Insights
- Average ER wait time is 36.6 min; 42.8% of patients were seen within the 30-min SLA.
- Overall admission rate is 46.3% across 2,800 emergency room visits.
- Average patient satisfaction score is 7.17 / 10 (inversely correlated with wait time).
- General Practice receives the most referrals; Cardiology has the longest average wait time.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 5 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/er_visits.csv`](data/er_visits.csv) — Full clean dataset (2,800 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `patient_id` | `str` | `ER-40001` |
| `visit_date` | `str` | `2025-02-08` |
| `month` | `str` | `Feb` |
| `day_name` | `str` | `Sat` |
| `arrival_hour` | `int64` | `21` |
| `gender` | `str` | `Male` |
| `age_group` | `str` | `18-34` |
| `race` | `str` | `Hispanic` |
| `department_referral` | `str` | `General Practice` |
| `admission_status` | `str` | `Not Admitted` |
| `is_admitted` | `int64` | `0` |
| `wait_time_min` | `int64` | `23` |
| `seen_within_30m` | `int64` | `1` |
| `satisfaction_score` | `float64` | `9.0` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/er_visits.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
