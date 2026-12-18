# 12. Meta (Facebook & Instagram) Ad Performance

**Domain:** Digital Marketing &nbsp;|&nbsp; **Tools:** Power BI, SQL, Excel, Python &nbsp;|&nbsp; **Records:** 2,200

> **Note on Data:** This project uses a realistic **synthetic sample dataset** (`data/meta_ads.csv`) modeled after the business problem and KPIs covered in the *Data Tutorials* portfolio project series.

## Business Problem
Paid social marketing dashboard tracking Meta ad spend, impressions, clicks, CTR, CPC, conversions, attributed revenue, and ROAS across Facebook and Instagram.

## Verified KPIs (Computed from CSV)
- **Total Ad Spend:** `$742.5K` (Media investment)
- **Attributed Revenue:** `$4.28M` (Conversion value)
- **ROAS:** `5.76` (Return on ad spend (x))
- **CTR:** `1.7%` (Clicks / Impressions)
- **Avg CPC:** `$0.46` (Cost per click)

## Key Analytical Insights
- Overall ROAS is 5.76x ($4.28M revenue on $742.5K ad spend).
- Blended CTR is 1.74% with average CPC of $0.46.
- Facebook delivers the stronger ROAS; Reels is the top-converting creative format.
- Generated 56,123 conversions across 92.3M impressions.

## Deliverables
- [`dashboard.html`](dashboard.html) — Interactive offline BI dashboard (cross-filtering, hover tooltips, sortable table, CSV export)
- [`workbook.xlsx`](workbook.xlsx) — Formatted Excel workbook with Executive Summary, KPI cards, native Excel charts, and Raw Data tab
- [`sql/analysis_queries.sql`](sql/analysis_queries.sql) — 4 SQLite-verified SQL analysis queries (KPIs, CTEs, window functions, rankings)
- [`analysis.py`](analysis.py) — Standalone Python EDA script
- [`dax_and_tableau.md`](dax_and_tableau.md) — Copy-paste Power BI DAX measures, Tableau calculated fields, and visual layout guide
- [`data/meta_ads.csv`](data/meta_ads.csv) — Full clean dataset (2,200 rows)

## Dataset Schema
| Column | Type | Sample Value |
|---|---|---|
| `ad_id` | `str` | `AD-90001` |
| `date` | `str` | `2025-03-12` |
| `month` | `str` | `Mar` |
| `platform` | `str` | `Instagram` |
| `ad_format` | `str` | `Reels` |
| `objective` | `str` | `Lead Generation` |
| `age_audience` | `str` | `35-44` |
| `country` | `str` | `United States` |
| `spend` | `float64` | `127.22` |
| `impressions` | `int64` | `13682` |
| `clicks` | `int64` | `271` |
| `conversions` | `int64` | `5` |
| `revenue` | `float64` | `252.34` |

## Quick Start
1. Open `dashboard.html` directly in any browser (no server required).
2. Open `workbook.xlsx` in Excel or LibreOffice.
3. Run `python analysis.py` for quick terminal EDA.
4. Load `data/meta_ads.csv` into Power BI Desktop / Tableau Desktop and paste measures from `dax_and_tableau.md`.
