# 10. E-commerce Sales Analysis

**Domain:** E-commerce & D2C &nbsp;|&nbsp; **Tools:** Power BI, SQL, Excel, Python &nbsp;|&nbsp; **Records:** 3,000

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/ecommerce_orders.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Online store analytics tracking gross revenue, net profit, AOV, return rates, payment method adoption, shopping channels, and customer ratings.

## Verified KPIs (Computed from CSV)
- **Gross Revenue:** `$411.8K` (Total order value)
- **Net Profit:** `$60.7K` (After returns & discounts)
- **Avg Order Value:** `$137.28` (Revenue per order)
- **Return Rate:** `9.6%` (Returned orders %)
- **Avg Rating:** `4.04` (Out of 5.0 stars)

## Key Analytical Insights
- Generated $411.8K gross revenue across 3,000 orders from 1,102 unique shoppers.
- Mobile App drives the highest sales volume; Electronics leads category revenue.
- Overall return rate is 9.6% — Fashion records the highest return rate.
- Average customer rating is 4.04 / 5 stars.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 4 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/ecommerce_orders.csv`](data/ecommerce_orders.csv) — Full clean dataset (3,000 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `order_id` | `str` | `EC-60001` |
| `order_date` | `str` | `2025-08-07` |
| `month` | `str` | `Aug` |
| `customer_id` | `str` | `C-1514` |
| `region` | `str` | `North` |
| `channel` | `str` | `Mobile App` |
| `category` | `str` | `Home & Kitchen` |
| `payment_method` | `str` | `Credit Card` |
| `order_status` | `str` | `Delivered` |
| `is_returned` | `int64` | `0` |
| `quantity` | `int64` | `1` |
| `discount_pct` | `float64` | `25.0` |
| `revenue` | `float64` | `44.82` |
| `profit` | `float64` | `6.84` |
| `rating` | `int64` | `3` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/ecommerce_orders.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
