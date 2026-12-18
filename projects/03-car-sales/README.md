# 03. Car Sales Analysis

**Domain:** Automotive & Retail &nbsp;|&nbsp; **Tools:** Power BI, DAX, SQL, Excel, Python &nbsp;|&nbsp; **Records:** 2,600

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/car_sales.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Dealership sales performance dashboard tracking total revenue, average car price, units sold, body-style mix, dealer regions, and YoY monthly trends.

## Verified KPIs (Computed from CSV)
- **Total Sales:** `$94.87M` (Gross vehicle revenue)
- **Cars Sold:** `2,600` (Total units delivered)
- **Average Price:** `$36.5K` (Per vehicle sold)
- **Avg Buyer Income:** `$76.5K` (Customer profile)

## Key Analytical Insights
- Total automotive sales reached $94.87M across 2,600 vehicles sold.
- Average selling price is $36,490 per unit.
- Ford leads brand revenue; SUV is the highest-grossing body style.
- West is the strongest dealer region by total sales value.
- Automatic transmission represents 74.3% of all vehicle deliveries.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 6 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/car_sales.csv`](data/car_sales.csv) — Full clean dataset (2,600 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `car_id` | `str` | `CAR-10001` |
| `sale_date` | `str` | `2025-02-07` |
| `year` | `int64` | `2025` |
| `month` | `str` | `Feb` |
| `dealer_region` | `str` | `Midwest` |
| `company` | `str` | `Hyundai` |
| `model` | `str` | `Elantra` |
| `body_style` | `str` | `Hardtop` |
| `transmission` | `str` | `Auto` |
| `color` | `str` | `White` |
| `customer_income` | `int64` | `91910` |
| `price` | `int64` | `33400` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/car_sales.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
