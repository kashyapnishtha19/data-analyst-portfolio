# 06. Sales Overview Dashboard

**Domain:** Executive Retail BI &nbsp;|&nbsp; **Tools:** Power BI, SQL, Excel, Tableau, Python &nbsp;|&nbsp; **Records:** 2,800

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/sales_overview.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Executive US regional sales & profitability dashboard tracking revenue, profit margin, discounts, customer segments, shipping modes, and category mix.

## Verified KPIs (Computed from CSV)
- **Total Sales:** `$1.92M` (Gross revenue)
- **Total Profit:** `$193.3K` (Net contribution)
- **Profit Margin:** `10.1%` (Profit / Sales)
- **Units Sold:** `7,835` (Items shipped)

## Key Analytical Insights
- Total revenue is $1.92M with $193.3K net profit (10.1% margin).
- West leads regional sales; Technology delivers the highest absolute profit.
- 469 discounted orders (16.8%) resulted in negative profit margins.
- Average order discount is 9.2%.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 5 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/sales_overview.csv`](data/sales_overview.csv) — Full clean dataset (2,800 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `order_id` | `str` | `SO-20001` |
| `order_date` | `str` | `2025-02-04` |
| `year` | `int64` | `2025` |
| `month` | `str` | `Feb` |
| `region` | `str` | `East` |
| `state` | `str` | `Ohio` |
| `segment` | `str` | `Consumer` |
| `ship_mode` | `str` | `Standard Class` |
| `category` | `str` | `Office Supplies` |
| `sub_category` | `str` | `Binders` |
| `quantity` | `int64` | `6` |
| `discount` | `float64` | `0.0` |
| `sales` | `float64` | `845.78` |
| `profit` | `float64` | `209.09` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/sales_overview.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
