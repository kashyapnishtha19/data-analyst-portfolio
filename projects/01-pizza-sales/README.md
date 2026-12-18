# 01. Pizza Sales Analysis

**Domain:** Retail & F&B &nbsp;|&nbsp; **Tools:** SQL, Excel, Power BI, Tableau, Python &nbsp;|&nbsp; **Records:** 2,800

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/pizza_sales.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
End-to-end restaurant sales analysis covering KPI tracking, peak-hour demand, category and size revenue mix, and best/worst-selling pizzas.

## Verified KPIs (Computed from CSV)
- **Total Revenue:** `$67.6K` (Gross pizza sales)
- **Average Order Value:** `$54.85` (Revenue per distinct order)
- **Total Pizzas Sold:** `4,064` (Sum of unit quantities)
- **Total Orders:** `1,233` (Distinct order IDs)

## Key Analytical Insights
- Average Order Value (AOV) is $54.85 across 1,233 unique orders.
- Chicken leads revenue at 28.5% of total sales.
- Size 'L' generates the largest share of pizza revenue.
- Best-selling menu item by revenue is California Chicken Pizza.
- Peak ordering hour is 13:00; busiest weekday is Tue.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 8 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/pizza_sales.csv`](data/pizza_sales.csv) — Full clean dataset (2,800 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `pizza_id` | `int64` | `1` |
| `order_id` | `int64` | `10001` |
| `order_date` | `str` | `2025-04-24` |
| `month` | `str` | `Apr` |
| `day_name` | `str` | `Thu` |
| `order_hour` | `int64` | `20` |
| `pizza_name` | `str` | `Spinach & Feta Pizza` |
| `pizza_category` | `str` | `Veggie` |
| `pizza_size` | `str` | `M` |
| `quantity` | `int64` | `1` |
| `unit_price` | `float64` | `16.0` |
| `total_price` | `float64` | `16.0` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/pizza_sales.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
