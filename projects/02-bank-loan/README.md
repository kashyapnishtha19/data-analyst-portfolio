# 02. Bank Loan Analysis

**Domain:** Finance & Banking &nbsp;|&nbsp; **Tools:** SQL, Excel, Power BI, Tableau, Python &nbsp;|&nbsp; **Records:** 3,000

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/bank_loan.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Financial lending portfolio dashboard monitoring loan applications, funded vs. received capital, Good vs. Bad loan health, DTI, and interest rates.

## Verified KPIs (Computed from CSV)
- **Total Applications:** `3,000` (Loan records)
- **Total Funded Amount:** `$38.83M` (Capital disbursed)
- **Total Amount Received:** `$42.62M` (Repayments collected)
- **Good Loan Rate:** `87.4%` (Fully Paid + Current)
- **Avg Interest Rate:** `12.7%` (Across filtered loans)
- **Avg DTI:** `13.4%` (Debt-to-income ratio)

## Key Analytical Insights
- Good loans account for 87.4% of applications; bad (charged-off) loans represent 12.6%.
- Total funded amount is $38.83M vs. $42.62M received back.
- 'Debt Consolidation' is the top borrowing purpose, and CA leads funded volume by state.
- Credit Grade G carries the highest charge-off rate at 33.9%.
- Portfolio average interest rate is 12.68% with average DTI of 13.39%.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 7 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/bank_loan.csv`](data/bank_loan.csv) — Full clean dataset (3,000 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `loan_id` | `int64` | `500001` |
| `issue_date` | `str` | `2025-06-11` |
| `month` | `str` | `Jun` |
| `state` | `str` | `AZ` |
| `purpose` | `str` | `Home Improvement` |
| `home_ownership` | `str` | `RENT` |
| `term` | `str` | `36 months` |
| `grade` | `str` | `D` |
| `emp_length` | `str` | `1-3 years` |
| `loan_status` | `str` | `Fully Paid` |
| `loan_quality` | `str` | `Good Loan` |
| `is_good_loan` | `int64` | `1` |
| `loan_amount` | `int64` | `12900` |
| `total_payment` | `float64` | `15790.18` |
| `int_rate` | `float64` | `13.94` |
| `dti` | `float64` | `7.9` |
| `annual_income` | `int64` | `95733` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/bank_loan.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
