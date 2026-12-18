# 04. Coffee Shop Sales Analysis

**Domain:** Retail & F&B &nbsp;|&nbsp; **Tools:** MySQL, Power BI, Excel, Python &nbsp;|&nbsp; **Records:** 3,000

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/coffee_sales.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Multi-store cafe analytics covering peak rush hours, weekday patterns, store location revenue, and product category performance (H1 2025).

## Verified KPIs (Computed from CSV)
- **Total Sales:** `$18.3K` (Gross cafe revenue)
- **Total Orders:** `3,000` (Receipts processed)
- **Total Quantity:** `4,151` (Units sold)
- **Avg Ticket Size:** `$6.10` (Spend per receipt)

## Key Analytical Insights
- Generated $18,294.00 across 3,000 transactions (4,151 items sold).
- Lower Manhattan is the top-performing store location.
- Morning rush peaks at 8:00; busiest weekday by revenue is Sat.
- Coffee Beans drives the largest revenue share among product categories.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 6 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/coffee_sales.csv`](data/coffee_sales.csv) — Full clean dataset (3,000 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `transaction_id` | `int64` | `80001` |
| `transaction_date` | `str` | `2025-05-08` |
| `month` | `str` | `May` |
| `day_name` | `str` | `Thu` |
| `hour` | `int64` | `7` |
| `store_location` | `str` | `Hell's Kitchen` |
| `product_category` | `str` | `Coffee` |
| `product_type` | `str` | `Drip Coffee` |
| `unit_price` | `float64` | `2.75` |
| `transaction_qty` | `int64` | `1` |
| `total_bill` | `float64` | `2.75` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/coffee_sales.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
