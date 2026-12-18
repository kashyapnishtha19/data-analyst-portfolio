# 11. Insurance Risk & Claims Analysis

**Domain:** Insurance & Risk &nbsp;|&nbsp; **Tools:** Power BI, SQL, Excel, Python &nbsp;|&nbsp; **Records:** 2,500

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/insurance_claims.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Underwriting and actuarial dashboard evaluating premiums collected, approved claim payouts, loss ratios, risk tiers, claim frequency, and fraud flags.

## Verified KPIs (Computed from CSV)
- **Total Policies:** `2,500` (Active policies)
- **Total Premiums:** `$5.31M` (Written premium)
- **Claims Paid:** `$3.49M` (Approved payouts)
- **Loss Ratio:** `65.8%` (Claims Paid / Premium)
- **Claim Frequency:** `25.0%` (Policies with claims)

## Key Analytical Insights
- Overall portfolio Loss Ratio is 65.8% ($3.49M paid vs $5.31M premiums).
- Claim frequency across policies is 25.0%.
- Health insurance exhibits the highest loss ratio among policy lines.
- 20 suspicious claims were flagged for fraud investigation.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 4 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/insurance_claims.csv`](data/insurance_claims.csv) — Full clean dataset (2,500 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `policy_id` | `str` | `POL-70001` |
| `policy_date` | `str` | `2025-06-23` |
| `month` | `str` | `Jun` |
| `policy_type` | `str` | `Home` |
| `region` | `str` | `Midwest` |
| `age_band` | `str` | `30-44` |
| `risk_tier` | `str` | `Low` |
| `claim_filed` | `int64` | `1` |
| `claim_status` | `str` | `Rejected` |
| `fraud_flag` | `int64` | `0` |
| `annual_premium` | `float64` | `1933.36` |
| `claim_amount` | `float64` | `4634.63` |
| `claim_paid` | `float64` | `0.0` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/insurance_claims.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
